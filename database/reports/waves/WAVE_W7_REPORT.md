# W7 — Market/FX/Share standards

**State:** OPEN — DELIVERY CHECKLIST COMPLETE; OWNER EVIDENCE / VERIFICATION PENDING  
**Member Tasks:** 009, 021, 025, 035, 037  
**Purpose:** Close Market/FX/Share feed semantics, publication/revision, calendar/provenance and intake contracts.

## Progress dashboard

| Measure | Current |
|---|---:|
| Wave acceptance progress | **NOT BASELINED** |
| Discovery checklist | 6 / 6 |
| Delivery checklist | 6 / 6 |
| Reconcile checklist | 4 / 6 |
| Task AC inventory | Tasks 009/021/025/035/037: narrative task scopes; no complete numbered Master Packet AC denominator |

**Calculation rule:** Do not publish a numeric Wave percentage until every member Task's authoritative AC inventory has been checked against the Master Packet and all Task percentages have a complete denominator. Once baselined, Wave % = pooled MET ACs ÷ pooled in-scope ACs × 100. The five member Tasks are reported separately. Task 035 remains PARTIAL; the former EXCHANGE_CENTER/Jalali-index source gaps are superseded by Migration10/11, while post-migration owner verification, installed-schema inventory and generic FX V1 type scope remain open. The three stage checklists are reported separately.

## Task progress and checklist

| Task | Formal status at baseline | Task % | AC denominator | Current residual / control note |
|---|---|---:|---:|---|
| 009 | PARTIAL | NOT BASELINED | Narrative logical contract | Current source/migration10 provides EXCHANGE_CENTER and Jalali unique indexes; owner v13 restore includes migration10 by lineage. Feed publication/availability/revision and Share/CorporateAction boundaries remain open. |
| 021 | PARTIAL | NOT BASELINED | Narrative input-type inventory | MarketDaily field semantics and two FX types are owner-approved; FREE_MARKET sample/provenance, Market publication/revision and Share/CorporateAction input methods remain open. |
| 025 | PARTIAL | NOT BASELINED | Narrative non-financial Feed standards | MarketDaily adapter matches approved Close/Volume/No/Value allowlist; FX XLSX adapter restricts to FREE_MARKET/EXCHANGE_CENTER. Generic FX service still accepts extra types beyond V1; no Feed profile is activated. |
| 035 | PARTIAL | NOT BASELINED | Narrative atomic-ingestion task; no numbered Master Packet AC set | Historical EXCHANGE_CENTER/Jalali-index residuals are superseded by Migration10/11. Owner 13-pass test predates migration10; post-migration regression/concurrency and all-environment schema evidence remain. |
| 037 | PARTIAL | NOT BASELINED | DB-IMPL-003 implementation contract in Master Packet §9.50 and its design/implementation report; no numbered AC denominator | Canonical manual share-history model, clean Migration11 / historical-v9 Migration12, service, PIT query and Stage5 weighted-share adapter are implemented; owner regression 405 passed in 712.59s. Application-host navigation is not wired because no app entrypoint/menu exists in this checkout. The owner-reported historical-v9 v13 target inventory (§9.59) shows canonical share-history tables absent, so installed migration evidence is not established. |

## DISCOVERY checklist — read-only
- [x] Verify Task IDs, titles and formal PARTIAL statuses against Master Packet and Task Checklist Register.
- [x] Reconcile scopes: DB-DES-004 logical Market/FX/Share contract; DB-STD-001 input-type inventory; DB-STD-005 Feed standards; DB-ING-008 atomic ingestion; DB-IMPL-003 canonical share-history implementation. No numbered Master Packet AC denominator is fabricated.
- [x] Verify dependencies: Task 035 consumes Task 009/021/025 semantics; Task 037 implements the canonical share-history boundary and feeds Task 019 Stage5 weighted-share integration. Task 021/025 depend on real source/profile evidence. W7 can be reviewed as one source batch.
- [x] Revalidate current Market/FX models, adapters, services, migration10/11 and owner v13 lineage evidence; separate source-defined schema from installed environments.
- [x] Identify remaining scope mismatch: generic FX DTO service accepts types beyond the two owner-approved V1 feed types.
- [x] Freeze the read-only Wave Contract and consolidate Owner Request Package.

## DELIVERY checklist
- [x] Execute coordinated Task 009/021/025/035/037 source and contract crosswalk.
- [x] Verify MarketDaily allowlist and FX XLSX type boundary against current adapters and owner decisions.
- [x] Reconcile old Task035 schema residuals against Migration10/11, current ORM indexes and owner-reported v13 restore lineage.
- [x] Update DB-DES-004, DB-ING-008 and DB-STD-005 reports; update W0/Task035 residual wording without changing formal statuses.
- [x] Reconcile Task 037's owner-reported 405-pass regression, clean Migration11 / historical-v9 Migration12 source and remaining host-navigation / installed-target gates.
- [x] Prepare one consolidated owner-run regression command and explicit source/schema evidence request.

## RECONCILE checklist
- [x] Update each Task's checklist state and evidence in گزارش موج مربوط در `reports/waves/`, including the newly registered Task 037 / DB-IMPL-003.
- [x] Leave Task percentages unchanged because no complete formal numbered AC denominator is registered for all members.
- [ ] Recalculate Wave % only after authoritative denominator reconciliation.
- [ ] Record post-Migration-10 owner test output and date when supplied; command is prepared below.
- [x] Record remaining Feed provenance/revision, FREE_MARKET, Share/CorporateAction and generic FX type-scope blockers.
- [x] Update Master Packet/W0 descriptive evidence while preserving all formal PARTIAL statuses; append one Work Log entry.

## Blockers and Owner Request Package

| ID | Required owner input / decision | Blocks | State |
|---|---|---|---|
| 009 / 021 / 025 | Provide MarketDaily source publication/availability and revision/correction evidence, source script identity, EXCHANGE_CENTER artifact/profile linkage and timestamps, and an authenticated FREE_MARKET sample with unit/calendar/provenance. | Feed activation and PIT/revision acceptance. | Owner evidence required |
| 021 / 025 | Decide V1 intake method, effective/announcement date semantics, source identity and correction policy for ShareCountHistory and CorporateAction. | Share/CorporateAction standard and ingestion boundary. | Owner decision required |
| 035 / FX | Confirm generic FX service must be restricted to FREE_MARKET and EXCHANGE_CENTER for V1, or document intended non-V1 direct callers and separate authorization. | V1 Feed scope and fail-closed API boundary. | Owner decision required |
| 035 / migration10 | Provide owner-run post-Migration10 regression/concurrency output and full installed-schema inventory for every environment; the prior 13-pass run predates migration10. | Physical uniqueness and EXCHANGE_CENTER acceptance. | Owner evidence required |
| 037 / migration11/12 | Integrate `register_share_history_menu_action()` with the real application host/navigation when one exists; provide target-specific owner inventory and explicitly authorize any future clean Migration11 / historical-v9 Migration12 deployment only after backup/preservation review. Owner §9.59 target v13 currently reports canonical share-history tables absent. | Usable share-history UI and installed canonical share-history schema. | Owner evidence required; no migration authorized |

## Consolidated owner verification request

Run once from the repository root in PowerShell after syncing the current master revision:

```powershell
.\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_wave_w7 src\tests\test_market_fx_atomic_ingestion.py src\tests\test_ingestion_ohlc.py src\tests\test_ingestion_fx.py src\tests\test_market_fx_adapters.py src\tests\test_market_fx_preflight.py src\tests\test_share_history_ui.py src\tests\test_canonical_share_history.py src\tests\test_historical_v9_recovery_lineage.py
```

This command covers the current Market/FX adapter, whole-batch atomicity, Jalali key and Share-history fixture regressions. It does not prove installed schema across environments or activate any Feed. The agent did not run this command.
## Evidence and changed files
- **Evidence:** DB-DES-004, DB-STD-005, DB-ING-008, DB-IMPL-003; Master Packet §§9.28–9.33, §9.50 and §9.59; current Market/FX models/adapters/migration10/11; canonical share-history clean Migration11 / historical-v9 Migration12; owner-run test and target inventory records.
- **Changed files:** W7 report; DB_DES_004_MARKET_FX_SHARE_CONTRACT.md addendum; DB_ING_008_MARKET_FX_ATOMIC_INGESTION.md addendum; DB_STD_005_AND_DB_AUD_001_MARKET_FX_EVIDENCE_REVIEW.md addendum; Master Packet §§9.33 and 9.50 current-source amendments; DB_IMPL_003_CANONICAL_SHARE_HISTORY_DESIGN.md current lineage/target addendum; W0 report; TASK_CHECKLIST_REGISTER; Work Log.
- **Verification boundary:** Static source/document review only. No tests, migrations, SQLite/PRAGMA or operational/staging/recovery database operations were run.

## Reconciliation history
| Date | Change | Evidence | Wave % after update |
|---|---|---|---|
| 2026-12-13 | Added Task 035 as a W7 delivery member after W0 verified its formal PARTIAL status and residual boundaries. | Master Packet §9.33; W0 reconciliation. | NOT BASELINED |
| 2026-12-13 | Completed W7 current-source reconciliation: Migration10/11 supersedes old EXCHANGE_CENTER/Jalali-index gaps; current adapters match approved fields/types; generic FX service extra-type scope and Feed provenance/Share/CorporateAction remain open. | DB-DES-004/DB-STD-005/DB-ING-008 addenda; Master Packet §9.33; current models/adapters. | NOT BASELINED |
| 2026-12-13 | Registered Task 037 / DB-IMPL-003 as the previously unnumbered canonical share-history implementation already recorded in Master Packet §9.50. Added it to W7 because its Share-history and Stage5 weighted-share boundary belongs with Market/FX/Share. Preserved PARTIAL status; owner 405-pass test remains fixture evidence, no application host exists, and owner §9.59 target v13 shows canonical share-history tables absent (clean Migration11 / historical-v9 Migration12 installation is not evidenced). | Master Packet §9.50; DB_IMPL_003 report; TASK_CHECKLIST_REGISTER; W0 reconciliation. | NOT BASELINED — no common numbered AC denominator |


## Absorbed source reports — Market, FX and Share (historical evidence)

The following complete contracts, audits and implementation notes are consolidated verbatim. Current source provenance limitations, owner decisions and acceptance boundaries are stated in the current W7 sections and Master Packet; synthetic contract tests do not establish provenance of real owner files or approval of external sources.


---

### Absorbed: DB_AUD_004_MARKET_FX_SHARE_FORECAST_CALLER_INVENTORY_2026-12-17.md

# DB-AUD-004 — Market / FX / Share / Forecast Caller Inventory

Date: 2026-12-17  
Repository: `lovelyroz/analyzer`  
Branch: `master`  
Scope: static repository source inventory; no runtime database inspection.

## 1. MarketDaily

| Role | Source | Confirmed behavior |
|---|---|---|
| CSV parser | `src/ingestion/market/adapter.py` | `load_ohlc_csv_rows`; approved fields J-Date, Ticker, Close, Volume, No, Value; produces DTOs only. |
| Persistence writer | `src/ingestion/market/ingestion.py` | `ingest_ohlc_csv`; resolves Company by CODAL symbol/ticker, validates Jalali date/numeric bounds, checks economic identity, inserts `MarketDaily` atomically with `IngestionRun`. |
| Public facade | `src/ingestion/service.py` | `ingest_ohlc_csv` delegates to market ingestion and preserves the stable result type. |
| Read-side query | `src/ingestion/market/queries.py` | `select_market_price_as_of`, `select_market_history_as_of`; Jalali-native as-of selection and source-row retrieval. |
| Stage 8 consumer | `src/market/engine.py`, `src/market/service.py` | Market analysis service/engine consume caller-supplied observations; these modules do not directly bind an ORM session to MarketDaily in the reviewed source. |
| Preflight | `src/preflight/market_fx.py`, `src/scripts/market_fx_preflight.py` | Read-only CSV artifact validation, economic-key checks and provenance status. |

## 2. FXRate

| Role | Source | Confirmed behavior |
|---|---|---|
| XLSX parser | `src/ingestion/fx/adapter.py` | `load_fx_xlsx_inputs`; converts workbook observations to `FxRateInput` DTOs. |
| Public XLSX facade | `src/ingestion/fx/ingestion.py` | `ingest_fx_xlsx` parses workbook and delegates to `ingest_fx_rates`. |
| Persistence writer | `src/ingestion/service.py` | `ingest_fx_rates`; validates rate type, date, currency pair, numeric bounds and duplicate identity; writes `FXRate` and ingestion audit atomically. |
| Preflight | `src/preflight/market_fx.py`, `src/scripts/market_fx_preflight.py` | Read-only workbook/profile mapping validation. Current preflight explicitly marks publication, availability, revision and workbook-to-profile linkage UNKNOWN; no FREE_MARKET sample was found by the recorded preflight contract. |
| Reader | No direct ORM FXRate reader identified in the reviewed Stage 5/8 modules. | FX table currently has a confirmed ingestion path; repository-wide external/plugin consumers are not knowable from static Python source. |

## 3. Share history / CorporateAction

| Role | Source | Confirmed behavior |
|---|---|---|
| Legacy reader | `src/forecast/queries.py::load_share_history` | Reads `ShareCountHistory` and `CorporateAction`, filtering both by effective date and actions by announcement date at the forecast cutoff. |
| Legacy Stage 5 consumer | `src/forecast/service.py` | Legacy/default mode imports and calls `load_share_history`; weighted-average share builder consumes the returned legacy history/action rows. |
| Canonical writer | `src/ingestion/share_history.py` | `record_share_observation` appends `CanonicalShareObservation`; `set_company_software_use_start` writes/updates `CompanySoftwareLifecycle`. Caller owns commit/rollback. |
| Canonical UI | `src/ui/share_history.py` | Manual company-scoped editor reads canonical observations/lifecycle and commits the two service operations. Menu registration is an integration hook; the source comment says no application navigation builder is present. |
| Canonical reader | `src/forecast/canonical_queries.py::load_canonical_share_history` | PIT/Jalali read of canonical observations and lifecycle; resolves supersession chains and fails closed on invalid history. |
| Stage 5 consumer | `src/forecast/service.py`, `src/forecast/canonical_adapter.py` | The default Stage 5 path now selects canonical manual observations when any are visible at the forecast cutoff; if none are visible it retains the legacy ShareCountHistory/CorporateAction compatibility path. Once canonical history is visible, incomplete coverage fails closed. Explicit canonical-financial mode continues to use the canonical reader. |

### Confirmed dual-path consequence

The repository retains two distinct share-history storage contracts, but Stage 5 read selection is now bridged deliberately: when a CanonicalShareObservation is visible at the requested forecast cutoff, the default Stage 5 path reads canonical history and does not fall back if its coverage is incomplete; when no canonical observation is visible, Stage 5 retains the legacy ShareCountHistory/CorporateAction compatibility path. The manual UI writes only canonical observations/lifecycle. No migration or writer copies legacy rows into canonical observations or canonical observations into legacy tables. This is a source-selection compatibility rule, not a data backfill or dual-write. Historical legacy rows remain separate and may still be read for companies without visible canonical history.

The manual UI commits the canonical service operation in its own Session. The service generates UTC recorded_at and enforces explicit supersession for corrections, but neither CanonicalShareObservation nor the UI currently records an actor identity or correction reason. Thus the user-managed manual action is timestamped and append-only, but it does not yet satisfy a stronger actor/reason audit requirement if Task 010's selected contract requires those fields. No active CorporateAction writer/caller was found in the reviewed source set; the legacy Stage 5 query remains a reader. The owner has confirmed manual share-count/history management and authorized Stage 5 consumption, but has not explicitly selected Task 010's A/B lifecycle policy. Do not invent a writer, IngestionRun, actor identity, reason field, or transaction redesign without that decision.

## 4. Forecast persistence and consumers

| Role | Source | Confirmed behavior |
|---|---|---|
| Legacy output ORM | `src/models/forecast.py` | `ForecastVersion` and `ForecastInputRefModel` live in isolated `LegacyForecastBase`, not active `Base.metadata`; retained to reproduce historical Migration 7 schema. |
| Runtime input DTOs | `src/forecast/schema.py` | Forecast input references/results are in-memory contracts. |
| Legacy Stage 5 reads | `src/forecast/queries.py` | Reads Company/Industry, FinancialMetric, NormalizedFinancialFact, FinancialPeriod, ReportVersion, ShareCountHistory and CorporateAction. |
| Canonical Stage 5 reads | `src/forecast/canonical_queries.py`, `src/forecast/canonical_adapter.py` | Reads canonical report/fact/period/provenance and canonical share observations; canonical financial mode remains explicit opt-in, while default share-history selection now uses visible manual canonical observations as described above. |
| Runtime orchestration | `src/forecast/service.py` | Produces Stage 5 result/provenance in memory; source documentation states it returns without persistence. |
| Output persistence caller | None found in active forecast service/adapter/queries. | Legacy output tables are intentionally removed by migration contract; no current ORM output persistence should be restored by this audit. |

## 5. Tests and scripts

Relevant focused tests present in repository: `test_ingestion_ohlc.py`, `test_market_history_query.py`, `test_market_fx_adapters.py`, `test_market_fx_atomic_ingestion.py`, `test_market_fx_preflight.py`, `test_ingestion_fx.py`, `test_canonical_share_history.py`, `test_share_history_ui.py`, `test_stage5_forecast.py`, `test_canonical_stage5_adapter.py`, and `test_canonical_queries.py`. These filenames are inventory references, not claims that tests were executed in this task.

Migration/recovery utilities are isolated under `src/scripts/`; they are not application ingestion callers. No operational DB or script execution was performed.

## 6. Residual inventory boundaries

1. Static in-repository Python call paths for the reviewed modules are mapped above. Dynamic imports, external application hosts, deployed entrypoints, scheduled jobs and downstream consumers outside this repository cannot be established from this source snapshot.
2. FXRate has a confirmed writer and no direct ORM reader identified in the reviewed Stage 5/8 path; confirm whether another product/runtime consumes it before treating it as unused.
3. ShareHistory has both legacy and canonical read paths; canonical manual writer currently does not feed the legacy/default Stage 5 path.
4. Forecast output persistence is intentionally retired; runtime forecasts remain in-memory in the reviewed Stage 5 service.
5. Market/FX artifact source publication, first-availability and revision identity remain UNKNOWN until owner-supplied representative source artifacts and metadata are approved.

**Disposition:** Static caller inventory materially advanced. G-08 is PARTIAL, not closed: remaining dynamic/external deployment and downstream consumer scope needs owner confirmation. G-05 remains OPEN for share-model disposition/writer policy. G-06 remains OPEN for feed/revision evidence. Task 001 remains PARTIAL; W2 remains OPEN.

No pytest, migration, configured database connection, operational DB read/write, or data mutation was performed.


## Stage 5 default reader update and manual audit boundary — 2026-12-18

The Stage 5 default reader integration is now implemented in `src/forecast/service.py` and covered by the owner-reported focused result of **24 passed in 3.03s** for `src/tests/test_canonical_share_history.py`. The inventory above supersedes its earlier statement that canonical Stage 5 share consumption was opt-in only. The reader chooses its source using rows visible at the requested PIT cutoff, preserves the legacy path only when no canonical observation is visible, and fails closed on incomplete canonical coverage.

Source inspection of `src/ui/share_history.py`, `src/ingestion/share_history.py`, and `src/models/canonical_share.py` confirms that the UI owns commit/rollback, the service supplies UTC `recorded_at`, and corrections explicitly reference the superseded observation. At the time of this initial source review, the model/UI did not capture an operator identifier or correction reason; the later option A implementation below now requires operator-supplied `recorded_by` and `change_reason` for new observations. No non-UI CorporateAction writer/caller was found in the reviewed source paths. Therefore the owner-approved Stage 5 read integration is complete at the focused test level, while Task 010's formal A/B manual-action lifecycle choice and actor/reason audit requirement were unresolved at the time of this inventory; the owner's later option A decision and implementation are recorded below. No IngestionRun lifecycle, automatic CorporateAction writer, migration, or data bridge is inferred.


## Owner option A implementation — manual share audit fields (2026-12-18)

Owner selected a manual audited action outside the feed / `IngestionRun` lifecycle. The implementation adds required `recorded_by` and `change_reason` values to new canonical share observations, with UTC `recorded_at` generated by the service, database-level insert enforcement, and UI capture/display. Existing rows remain nullable for compatibility and are displayed as legacy. The UI caller owns the transaction. The operator identifier is entered manually because the standalone UI has no authentication provider; it is not verified identity. Clean-install migration 22 and historical-v9 continuation migration 23 carry the schema/guard. Focused regression tests are added but owner execution is pending. No `CorporateAction` writer, feed lifecycle, migration execution against configured DB, data backfill, or dual-write was performed.


## Current entrypoint and integration-wiring recheck — 2026-12-18

### Scope inspected

A read-only current-source recheck covered the repository tree (471 tracked blobs; tree response not truncated), the desktop launchers `run_app.py` and `src/ui/__main__.py`, `src/ui/application.py`, ingestion package exports, the CODAL compatibility facade, the Excel canonical writer entrypoint, and the repository GitHub Actions test workflow.

### Confirmed application wiring

- `run_app.py` and `python -m src.ui` both delegate to `src.ui.application.main`.
- The current `AnalyzerApplication` menu registers Company, Company Fiscal Calendar and Share History screens. No Market CSV, FX XLSX, CODAL ingestion or Excel canonical ingestion screen/callback is registered in this shell.
- `src.ingestion.__init__` exports CODAL, Market and FX ingestion callables as a Python package surface. `src.ingestion.codal.ingestion.ingest_codal_report` is a lazy compatibility facade to the Stage 1 service. These exports establish callable in-process APIs, not a configured UI/CLI/scheduler/deployed caller.
- `ingest_excel_source` is implemented in `src/ingestion/canonical_writer.py`, but no caller was established by the reviewed desktop shell/launchers. The existing synthetic integration test is not evidence of production deployment wiring.
- The GitHub Actions workflow runs the repository pytest suite on push/PR; it is a test runner, not evidence of a production ingestion schedule or deployment host.

### Updated G-08 evidence classification

| Evidence class | Finding | Status |
|---|---|---|
| Internal Python API | Market, FX, CODAL and canonical Excel entrypoints exist; selected facades/exports are mapped in this report. | Confirmed source |
| Desktop entrypoint | Desktop launcher reaches a shell with Company, Fiscal Calendar and Share History only; no ingestion UI wiring observed. | Confirmed source for this shell |
| CLI / scheduled / service host | No production ingestion CLI, scheduler or service-host registration was established in the inspected launchers/workflow. This is a bounded source finding, not proof none exists outside the repository. | Not established |
| External consumers / deployed downstream callers | Cannot be established from repository source or CI configuration. | Owner/deployment evidence required |
| Dynamic imports / plugin integrations | No complete runtime resolution evidence available from this static pass. | Unverified |

**Disposition:** This narrows the in-repository application-wiring question: the checked-in desktop app does not expose Market/FX/CODAL/Excel ingestion through its current menu. It does not establish that no external or separately deployed caller exists. G-08 remains **PARTIAL** pending owner confirmation of any separate host, scheduler, automation, external integration and downstream consumer, or an explicit owner-approved statement that none are in scope. G-05 remains independently open for legacy share-data disposition; G-06 remains independently open for real Feed/revision evidence. Task 001/W2 remain PARTIAL/OPEN respectively.

Static source and repository-tree inspection only. No tests, configured database connection, operational DB read/write, migration, scheduler, deployment, or external service was run or inspected. No code or data was changed.


## G-06 feed evidence and G-05 legacy-share policy reconciliation — 2026-12-18

### G-06 — owner-approved file-input model and tracked artifacts

The current owner decision in Master Packet §9.31 is authoritative over older statements that an external publisher, URL/API/download script, or independently demonstrated source chain is a prerequisite for front-end Market/FX entry. Market/FX are entered through the front end; external-source proof is not required merely to establish readiness. FREE_MARKET uses the same workbook structure/parser as EXCHANGE_CENTER; its different semantic unit remains Toman/USD with exact ×10 conversion to canonical Rial/USD.

The tracked repository tree contains these sample artifacts:

- saman_price_history.csv (tracked blob ba2066309f3918eb194a94697fcc00b186b5fed7). Its visible header is J-Date,Open,High,Low,Close,Final,Volume,Value,No,Ticker,Name,Market; sample rows are Jalali-dated and identify سامان. The approved V1 adapter/preflight allowlist remains J-Date/Ticker/Close/Volume/No/Value; Open/High/Low/Final and other descriptive fields are not persisted by this adapter.
- dollar-history.xlsx (tracked blob cc5529434f0dd8fc50c7e22ae7200e06ddb8712c). Existing owner disposition recorded in Master Packet §9.30 identifies this as EXCHANGE_CENTER, sell-side Rial/USD. The artifact is tracked; this source pass did not decode the binary workbook or independently rerun preflight.
- No separate FREE_MARKET workbook is tracked in the repository tree. Because §9.31 expressly approves the same structure/parser for both types, absence of a second sample is a fixture-availability limitation for an owner-run test, not evidence that the FREE_MARKET schema is unknown or requires a different parser.

The current preflight implementation computes an artifact SHA-256 and checks Market headers/rows and FX workbook date/sell mappings. However, _provenance() currently emits revision identity, source publication time and source availability time as UNKNOWN. For the owner-approved front-end model, these fields must not be interpreted as requiring an external publisher or URL. The remaining product decision is what user-entered/source-supplied correction/revision and effective/recorded-time evidence is required for a same-economic-key changed payload, and how the front end captures/attests that information. Existing artifact hash identifies bytes, not a business revision or a time the user could have known the observation.

G-06 disposition: file-format/field boundary and owner-approved two-type FX semantics are source-supported; the old external-publisher-proof and FREE_MARKET-schema-unknown blockers are superseded by §9.31. G-06 remains PARTIAL pending explicit front-end Feed Profile linkage (company/ticker/market for Market; rate_type for FX), owner-approved correction/revision and time semantics, and owner-run preflight/adapter evidence on the tracked samples (including FREE_MARKET mode using the approved common structure if a fixture is supplied). No feed was activated and no source artifact was altered.

### G-05 — legacy share retention and current Stage 5 source-selection conflict

The V1 owner contract records manual entry of company-total shares, no CODAL share extraction, no share-class split and no CorporateAction feed; the manual canonical writer now requires operator-supplied recorded_by and change_reason, plus service-generated UTC recorded_at, outside the IngestionRun lifecycle. These are implementation facts; the operator identifier is not authenticated.

A policy conflict still requires explicit resolution before G-05 can close: Master Packet §9.50's earlier canonical-share decision says Stage 5 must read only canonical manual observations and must never fall back to legacy ShareCountHistory/CorporateAction. Later §9.278 records the implemented default selection as canonical when an observation is visible at cutoff, but legacy compatibility when none is visible. Current src/forecast/service.py::_load_manual_share_base implements that later dual-path rule. These statements are not equivalent. The later implementation note does not by itself prove the earlier no-fallback acceptance rule was formally superseded by the owner.

Required disposition: owner must explicitly choose (a) canonical-only Stage 5 with legacy rows retained but never read, or (b) the current cutoff-dependent compatibility rule for companies with no visible canonical history, and specify whether/when legacy rows may be archived or retired. No automatic migration/backfill, CorporateAction writer, dual-write, or deletion is authorized. G-05 remains OPEN pending that explicit disposition.

No tests, migration, configured DB, live database, operational process, or external host were run/inspected in this update.


## Direct FX persistence boundary — V1 scope discrepancy (2026-12-18)

A current-source recheck confirms the XLSX adapter boundary in src/ingestion/fx/adapter.py and src/ingestion/service.py::ingest_fx_xlsx accepts only FREE_MARKET and EXCHANGE_CENTER. However, the lower-level public ingest_fx_rates(session, inputs) still validates against VALID_FX_RATE_TYPES, and current src/models/fx.py CheckConstraints also admit OPERATIONAL, OFFICIAL, ESTIMATED and MANUAL_OPERATOR. Existing src/tests/test_ingestion_fx.py explicitly exercises OPERATIONAL persistence and separation from FREE_MARKET.

This means the front-end XLSX adapter is aligned to the owner-approved V1 two-type list, but callers that invoke the lower-level service directly can persist legacy/non-V1 rate types. The behavior may be retained for compatibility, but it is a real boundary mismatch against the V1 Feed Profile. Do not silently remove these values or rewrite historical data without an owner-approved compatibility decision. Required disposition: either enforce the V1 allowlist at the service boundary (and revise tests/schema migration as authorized), or explicitly document the additional rate types as retained legacy-only values that cannot be selected by V1 Feed Profiles. This discrepancy is part of G-06/Task 009 and Task 025; no code, ORM, migration or data was changed in this review.


## FX V1 allowlist versus generic persistence — compatibility impact review (2026-12-18)

The six-value enum must not be described wholesale as obsolete/legacy. The current source establishes:

- src/ingestion/fx/adapter.py::parse_fx_xlsx and ingest_fx_xlsx explicitly restrict the V1 file path to FREE_MARKET and EXCHANGE_CENTER.
- src/ingestion/common/validation.py::VALID_FX_RATE_TYPES and src/ingestion/service.py::ingest_fx_rates allow six values: FREE_MARKET, EXCHANGE_CENTER, OPERATIONAL, OFFICIAL, ESTIMATED, MANUAL_OPERATOR.
- src/models/fx.py applies the same six-value CHECK to both FXRate and FXConversionRule; Migration 10/11 introduced EXCHANGE_CENTER support but did not narrow the other values.
- src/tests/test_ingestion_fx.py deliberately asserts that FREE_MARKET and OPERATIONAL can coexist for the same Jalali date/pair, that OPERATIONAL never defaults to FREE_MARKET, and that both can be recorded in one audited ingestion run. This is explicit regression intent, not accidental dead enum residue.

The reviewed forecast query/service and market service modules did not expose a rate_type reader in the inspected excerpts; no complete repository-wide consumer proof is claimed. In particular, absence of a reader found in this bounded pass does not authorize removal of existing values or conversion-rule rows.

**Recommended safe boundary (no implementation authorized by this review):** preserve the six-value generic persistence contract for compatibility until all callers and FXConversionRule rows have an approved disposition. Enforce the two-value V1 restriction at the Feed Profile / front-end admission boundary and pass the validated profile/type into the service, rather than silently narrowing the shared generic enum. If the owner instead wants the generic service restricted, first approve a breaking compatibility change, inventory persisted FXRate/FXConversionRule values and all callers, define migration handling, and replace the OPERATIONAL regression contract deliberately. Current code has no demonstrated Feed Profile parameter on ingest_fx_rates, so the profile-to-service enforcement point remains an implementation gap.

**G-06 next acceptance gate:** distinguish (1) V1 file adapter allowlist — source verified; (2) generic service compatibility contract — OPERATIONAL explicitly tested; (3) Feed Profile enforcement at the front-end/service boundary — not yet implemented/proven. Keep the mismatch recorded, but do not describe it as a defect that should be fixed by simply removing four enum values.


## Feed Profile → ingestion-service contract design (2026-12-18)

### Source-backed boundary

The tracked source tree contains no FeedProfile ORM model, table, repository, API DTO, or UI selection implementation. DB-STD-004 §3–5 nevertheless requires an active, versioned profile to be resolved and validated server-side before ingestion; a client selection is intent, not authority. Current adapters enforce file-format boundaries, but neither the Market nor FX persistence entry point receives a profile identity/version. The generic FX service also intentionally preserves six rate types, including OPERATIONAL, as covered by regression tests.

### Proposed contract (design only; no implementation or owner decision implied)

1. **Resolve, do not trust:** UI submits a profile identifier plus file and user-selected context. A server-side profile resolver loads the authoritative profile and verifies active=true, supported domain, immutable version, and any required company/source binding. Client-supplied rate type, ticker/company mapping, unit, calendar, conversion factor, or source identity must not override profile values.
2. **Freeze one ingestion context:** after resolution, construct an immutable, server-owned ResolvedFeedContext for exactly one domain and profile version. It carries profile ID/version, domain, source label/identity, and domain-specific binding. The context is passed through a V1 admission facade; the facade revalidates it rather than trusting UI checks.
3. **FX V1 binding:** profile fixes rate_type ∈ {FREE_MARKET, EXCHANGE_CENTER}, pair USD/IRR, sell-side observation, Jalali date policy, and unit/conversion semantics. FREE_MARKET input is Toman/USD and canonical conversion is exactly ×10; EXCHANGE_CENTER input is Rial/USD and conversion is ×1. Reject a mismatch before persistence. The XLSX parser remains format-only and receives the resolved profile's rate type; it must not infer or auto-reclassify the type.
4. **Market V1 binding:** profile fixes the company identity, approved ticker/CODAL symbol, market identity where required, calendar, and field/unit contract. The file ticker must match the profile's company binding; never resolve a different company merely because the file contains another known ticker. Preserve the approved parser allowlist and reject profile/file mismatch before persistence.
5. **Keep generic persistence separate:** ingest_fx_rates remains a compatibility/core persistence API accepting the six currently supported values. It is not a front-end admission endpoint. Only the V1 facade may be exposed to UI/API callers; direct external access to the generic function must be prevented by application routing/call-site policy, not by deleting OPERATIONAL/OFFICIAL/ESTIMATED/MANUAL_OPERATOR. Existing generic regression tests and ORM/migration constraints remain unchanged absent separate owner authorization.
6. **Fail closed and audit:** missing/inactive/unsupported profile, stale version, domain mismatch, company/ticker mismatch, invalid unit/rate type, or missing required provenance/revision evidence rejects the entire ingestion unit before canonical writes. The resolved profile ID/version and effective configuration fingerprint should be attached to the ingestion audit/provenance record. This may require a separately approved schema change; do not silently overload existing fields.
7. **Changed-payload semantics:** same economic key with changed payload must not be resolved by last-write-wins. The profile contract must define what operator-supplied correction/revision identifier and effective/recorded timestamps are mandatory; until owner decision and implementation, changed-payload ingestion remains fail-closed.

### Suggested API shape (illustrative, not an existing class or callable)

- resolve_active_feed_profile(profile_id) → authoritative profile snapshot
- admit_market_v1(session, *, profile_snapshot, path, ...)
- admit_fx_v1(session, *, profile_snapshot, path, ...)
- each admission facade validates domain/version/bindings, parses using profile-controlled parameters, then delegates to the existing atomic persistence core.
- No ORM FeedProfile model/table, API endpoint, UI screen, or callable is asserted to exist today. A future implementation must first select the authoritative profile store (configuration registry versus persisted model) and receive owner approval for any schema/provenance changes.

### Acceptance tests required before enabling a profile

- inactive, unknown, stale-version, and cross-domain profile requests are rejected with no canonical rows;
- FX V1 rejects all four non-V1 rate types while generic core still accepts its explicitly supported compatibility values;
- FX profile/type/unit mismatch is rejected; FREE_MARKET applies ×10 once, EXCHANGE_CENTER ×1;
- Market file ticker/company mismatch is rejected and cannot redirect persistence to another company;
- UI/API cannot override profile-owned fields;
- entire batch remains atomic on any validation failure;
- audit identifies the exact profile version/configuration used;
- changed-payload replay requires the approved correction/revision semantics;
- owner-run isolated tests and owner acceptance evidence are recorded before any profile is marked active.

**Disposition:** this is a concrete implementation contract proposal grounded in DB-STD-004 and current source. It is not an owner-approved profile schema or authorization to implement UI/API/ORM/migrations. G-06 and Task 009/025 remain PARTIAL. No code, tests, ORM, schema, migration, database, feed activation, or source artifact changed in this design step.


## Feed Profile persistence and correction/revision design review (2026-12-18)

### Existing architectural evidence

- The BANK Excel template catalog is persisted in CompanyTableTemplate / CompanyTableTemplateVersion with immutable version identity, DRAFT/APPROVED/RETIRED lifecycle, approval reference, supersession linkage, and database uniqueness/constraints. The runtime resolver rejects missing, inactive, ambiguous, or incompatible catalog histories.
- CanonicalApproval and resolve_approval() provide an existing authoritative approval/scope pattern. Approval rows alone do not store a complete Feed definition; they should evidence approval, not be overloaded as the profile catalog itself.
- IngestionRun currently records source, status, timestamps and counts, but no profile ID/version or effective configuration digest.
- MarketDaily and FXRate have unique economic-key constraints. Current Market and FX ingestion accept exact-payload duplicates and reject changed payload at an existing key (EXISTING_KEY_CONFLICT). They do not retain multiple revisions of one economic key or provide a correction writer.
- Current provenance dossier explicitly distinguishes artifact SHA-256 from business revision identity and source publication/availability timestamps. File-input admission does not establish an external publication time.

### Recommended persistence choice (design recommendation; owner approval required)

Use a **persistent, versioned Feed Profile catalog**, following the existing CompanyTableTemplate / CompanyTableTemplateVersion lifecycle pattern, rather than a process-local config file, arbitrary client DTO, or CanonicalApproval-only registry.

Proposed logical separation:
1. FeedProfile: stable logical identity and domain (MARKET_DAILY or FX_RATE), scope/binding identity, and stable profile key.
2. FeedProfileVersion: immutable versioned configuration snapshot, lifecycle state, canonical configuration digest, created/approved/retired actor and timestamps, approval reference, and supersedes-version linkage.
3. Reuse CanonicalApproval for approval evidence with an exact Feed Profile/version scope; do not duplicate approval semantics in a second unrelated approval table.
4. Bind every accepted ingestion audit to the exact profile-version identity (and optionally configuration digest). This likely requires an additive FK/column on IngestionRun or a dedicated ingestion-profile association. Select one canonical representation before implementation; do not put profile identity into the free-text source label.
5. Profile configuration should be typed and validated by domain. FX profile owns rate type, pair, sell-side field, Jalali date policy, source unit and exact conversion. Market profile owns company/ticker/market binding, date policy, field allowlist and units. Client payload cannot override these fields.

Rationale: Feed Profiles are operational configuration with approval, lifecycle and audit requirements. A persistent immutable catalog makes the active definition inspectable, supports deterministic resolution, and lets historical ingestion runs identify the exact contract used. Reusing the existing approval mechanism avoids inventing a second approval authority. This recommendation does not assert that these tables or fields already exist.

### Correction and time semantics — safe interim contract

Until a separate revision-storage design is approved:
- Keep current behavior: exact same key + same payload is an idempotent duplicate; same key + different payload is rejected. No overwrite, last-write-wins, or implicit correction.
- Record artifact SHA-256 as byte-level identity only. Do not treat it as a business revision ID.
- On a future correction workflow, require an explicit operator-supplied correction/revision reference and non-empty change reason, tied to the authenticated actor; server records immutable UTC recorded_at. Do not trust a free-text operator name as authentication.
- Keep source publication time and source-availability/first-known time distinct from server recorded_at. Under the approved front-end file-input model, these source times may be unknown; do not synthesize them from file metadata, filesystem timestamps, or ingestion time. If an operator attests a source time, retain its assertion/attestation status and timezone/precision rather than upgrading it to independently verified source evidence.
- Define effective/business date separately from recorded time. For Market/FX, the existing Jalali observation date is the economic date; it is not publication time or first-known time.
- A changed payload cannot safely be admitted as a new revision in the current MarketDaily/FXRate tables because their economic-key uniqueness prevents coexisting versions and the current writers reject conflicts. A correction feature therefore needs an explicitly approved append-only revision/evidence model plus a deterministic current-version/read policy (or another approved strategy), not a silent update to the current row.

### Decisions required before implementation

1. Approve or reject the persistent FeedProfile + FeedProfileVersion catalog recommendation and identify its owning administration path/actor.
2. Approve exact profile scope keys: Market company/ticker/market; FX rate_type/source identity and currency pair.
3. Decide whether operator-attested source publication/availability times are optional or required for particular profile types; unknown must remain representable.
4. Approve correction identity and evidence requirements, including authenticated actor, correction reference, reason, and whether source-time attestations are accepted.
5. Approve the revision persistence/current-version strategy and downstream reader semantics before any changed-payload correction is enabled.

**Disposition:** the persistence choice is a source-grounded recommendation, not an owner decision. Existing no-overwrite behavior remains the only safe executable policy. No ORM, schema, migration, code, tests, database, or data changed. G-06 and Tasks 009/025 remain PARTIAL.


## Feed Profile target schema and migration contract (design only, 2026-12-18)

### Design basis and constraints

The current migration runner has clean-install migrations 1–22 and a separate historical-v9 continuation 10–23. The runner explicitly imports model modules and excludes the template catalog from baseline metadata creation; migration 13 creates the persistent template catalog. Therefore a Feed Profile schema must be introduced as a forward-only migration in both migration lineages, not by editing baseline or historical migrations. Proposed next slots are clean lineage 23 and legacy-v9 lineage 24 only if no intervening migration is merged; confirm at implementation time.

### Proposed normalized schema

**A. feed_profiles — stable logical identity**
- feed_profile_id VARCHAR(200) PRIMARY KEY: immutable opaque profile identity.
- domain VARCHAR(20) NOT NULL: CHECK in (MARKET_DAILY, FX_RATE).
- profile_key VARCHAR(120) NOT NULL: stable key, unique with domain.
- scope_key VARCHAR(300) NOT NULL: stable scope identity; non-empty. Market examples identify company/ticker/market scope; FX examples identify rate type/source identity/pair scope. Resolver compares it with typed version configuration.
- created_at DATETIME NOT NULL, created_by VARCHAR(200) NOT NULL.
- UNIQUE (domain, profile_key); CHECK non-empty profile/scope/creator.
- Parent identity/domain/scope are immutable after the first version is created. A change of domain or owning entity creates a new logical profile, not a revision of the old one.

**B. feed_profile_versions — immutable version/lifecycle**
- feed_profile_version_id INTEGER PRIMARY KEY.
- feed_profile_id VARCHAR(200) NOT NULL REFERENCES feed_profiles ON DELETE RESTRICT.
- version_number INTEGER NOT NULL CHECK > 0; version_label VARCHAR(100) NOT NULL.
- status VARCHAR(10) NOT NULL CHECK IN (DRAFT, APPROVED, RETIRED).
- config_schema_version INTEGER NOT NULL CHECK > 0.
- config_sha256 CHAR(64) NOT NULL, validated as exactly 64 hexadecimal characters. Digest is computed from deterministic canonical serialization of parent scope plus all typed configuration fields; never accept digest from UI.
- created_at, created_by; approved_at, approved_by, approval_ref REFERENCES canonical_approvals(approval_ref); retired_at, retired_by; nullable supersedes_version_id.
- UNIQUE (feed_profile_id, version_number), UNIQUE (feed_profile_id, version_label), UNIQUE (feed_profile_version_id, feed_profile_id), and UNIQUE (feed_profile_id, supersedes_version_id).
- Composite self-FK (supersedes_version_id, feed_profile_id) → (feed_profile_version_id, feed_profile_id) so a successor cannot point across profiles. Enforce one successor per predecessor and no self-reference.
- Partial unique index on feed_profile_id WHERE status='APPROVED' to allow at most one approved version per logical profile.
- Lifecycle CHECK mirrors the template catalog: DRAFT has no approval/retirement fields; APPROVED requires approval timestamp, non-empty approver and approval_ref and no retirement fields; RETIRED requires retirement timestamp/actor and retains either a never-approved draft history or its prior approval evidence.
- Approved configuration and identity fields are immutable. Changes create a new DRAFT version with explicit supersession; retirement does not rewrite prior ingestion evidence.

**C. Typed domain configuration — one subtype per version**
- feed_profile_market_config: feed_profile_version_id PRIMARY KEY/FK, company_id REFERENCES companies ON DELETE RESTRICT, ticker VARCHAR(100) NOT NULL, market_identity VARCHAR(100) NOT NULL (or an explicitly approved nullable policy), calendar_policy, field_contract_version, field_contract_json, unit_contract_version, unit_contract_json. Enforce non-empty ticker/market and valid Jalali policy. File ticker must equal profile ticker; company identity is taken from profile, never resolved from untrusted file ticker.
- feed_profile_fx_config: feed_profile_version_id PRIMARY KEY/FK, rate_type CHECK IN (FREE_MARKET, EXCHANGE_CENTER), currency_from='USD', currency_to='IRR', quote_side='SELL', source_unit, canonical_multiplier, jalali_date_policy, source_identity. CHECK exact pairs: FREE_MARKET + TOMAN_PER_USD + multiplier 10; EXCHANGE_CENTER + RIAL_PER_USD + multiplier 1. No generic OPERATIONAL/OFFICIAL/ESTIMATED/MANUAL_OPERATOR values are admitted by this V1 subtype.
- SQLite cannot express “exactly one matching child subtype exists” with a parent-table CHECK. Enforce domain↔subtype matching on subtype insert/update and require exactly one subtype before status transitions to APPROVED using migration-owned triggers plus resolver validation. Reject unknown or multiple subtype configurations. Child configuration becomes immutable when parent version is APPROVED.
- JSON is restricted to Market field/unit contract payloads, with schema version and deterministic canonicalization; core scope, ticker, company, FX type, pair, side, unit and multiplier remain typed relational columns.

**D. Ingestion audit binding**
- Add nullable ingestion_runs.feed_profile_version_id INTEGER REFERENCES feed_profile_versions(feed_profile_version_id) ON DELETE RESTRICT.
- Historical rows remain NULL; do not fabricate profile assignments.
- Every newly admitted V1 Market/FX run must carry exact APPROVED version ID resolved server-side. Service validates profile domain/version before canonical writes. The run FK preserves exact historical definition; immutable digest preserves configuration identity. Do not copy profile identity into source.
- Keep column nullable for legacy/CODAL/other existing ingestion paths. New V1 admission's non-null requirement is enforced at facade/service boundary; if a DB-level discriminator is later required, introduce explicit ingestion channel/source-kind contract rather than infer it from free text.

### Migration sequence and compatibility

1. Add model definitions and explicit imports in migration runner; include all four catalog/config tables in baseline-exclusion set so clean installs create them only at forward migration.
2. Add forward migration to create parent, version, subtype tables, unique/partial indexes, FKs, and SQLite triggers. Mirror logical migration in both clean and historical-v9 migration lists; do not edit prior migration definitions.
3. Add nullable ingestion_runs.feed_profile_version_id FK. Because SQLite ALTER TABLE/FK behavior and existing trigger/view dependencies must be verified, select exact add-column versus transactional table-rebuild strategy only after disposable clean-v22 and historical-v9-v23 rehearsals. Do not assume DDL is safe without rehearsal.
4. Preflight table-name collisions, existing ingestion_runs shape, FK enforcement, duplicate profile/version identities, and trigger/index name collisions. No profile rows are seeded by migration.
5. Add repository/resolver and admission facades only after schema parity, lifecycle triggers, immutable config guards, and owner-approved profile definitions are ready.
6. Do not backfill historical ingestion runs with guessed profiles. They remain explicitly unbound.
7. Rollback is not a data-destructive downgrade: forward-only schema policy; disable profile activation and retain audit/catalog rows. Any physical drop requires separate approved backup/restore and dependency analysis.

### Required migration and runtime acceptance

- Clean install and historical-v9 upgrade produce ORM/DDL parity; no prior migration hash/content changes.
- FK integrity, same-profile supersession, one-successor rule, one-approved-version partial unique index, lifecycle CHECKs and immutable approved config are enforced.
- Domain/subtype mismatch and missing subtype cannot be approved; resolver fails closed on malformed histories.
- Profile ID/version/config digest are stable and each V1 IngestionRun points to exact approved version.
- Existing historical IngestionRun rows remain NULL and existing non-V1 ingestion remains compatible.
- FX V1 subtype rejects four generic-only rate types; generic ingest_fx_rates retains all six current values.
- Market ticker/company mismatch and FX unit/multiplier mismatch reject entire batch before canonical persistence.
- Migration rehearsal includes schema_migrations prefix validation, PRAGMA foreign_key_check, trigger/view inventory, ORM metadata comparator and both clean/historical fixtures.
- Owner-run evidence and approval references are required before any profile can be marked APPROVED.

### Open design approvals

Owner must approve logical profile key/scope semantics, required market_identity policy, exact field/unit JSON schema and canonicalization, approval authority/actor identity, and whether source_identity is a controlled catalog FK or immutable external label. The schema above is a technical proposal; it does not authorize implementation, DDL, migration execution, seeding or profile activation.

**Disposition:** target schema and forward migration contract documented only. No ORM/code/migration/database/test/data changed. G-06 and Tasks 009/025 remain PARTIAL.


## Feed Profile scope and approval contract refinement (design only, 2026-12-18)

This refinement is grounded in the current CanonicalApproval, resolve_approval(), canonical_scope_json(), template catalog, MarketDaily, FXRate and IngestionRun implementations.

### Approval binding — reuse the authoritative resolver

src/ingestion/approval_catalog.py already provides deterministic JSON serialization (UTF-8 preserved, sorted keys, compact separators) and exact active approval resolution by (approval_kind, external_identity, scope_json). A supplied approval_ref is checked against all three identity/scope dimensions and must remain active; multiple matching active rows are rejected as ambiguous.

Recommended Feed Profile approval contract:
- approval_kind = 'feed_profile_version'.
- external_identity = '<feed_profile_id>:<version_number>' (stable catalog identity; do not use a mutable display label).
- scope_json exact keys: domain, feed_profile_id, version_number, config_sha256.
- approval_ref stored on the approved version and resolved through existing resolve_approval() with the exact expected scope.
- Approval reference and approval actor/timestamp are lifecycle evidence, not part of config_sha256. The digest covers only immutable business configuration: domain, stable scope identity, schema version, and normalized typed subtype values/contract payloads. This avoids a digest/approval circular dependency.
- Revocation (CanonicalApproval.is_active=False) must make a formerly approved version unavailable for new ingestion, while historical IngestionRun FK remains valid as evidence. Existing completed runs are not retroactively rewritten.

This reuses the established exact-scope security model; no second approval table or weaker “approval_ref exists” check is proposed.

### Scope resolution — recommended controlled keys

**Market V1**
- Stable profile scope: one profile per (company_id, market_identity, ticker); company_id is the authoritative internal entity, ticker is an immutable approved external symbol, market_identity is a controlled non-empty identifier.
- The upload's ticker must exactly match the version's ticker; it is not an entity lookup key and cannot redirect company_id.
- Since current MarketDaily does not persist market_identity, V1 should reject non-default market identities until MarketDaily key/model semantics explicitly support multiple markets. Do not silently store distinct markets under the same (company_id, Jalali date) uniqueness key.
- Existing MarketDaily parser currently emits OHLC fields and validation requires ticker, Jalali date, close, value, volume and trade_count; optional open/high/low are present in the model but the current persistence mapping shown does not populate them. Therefore field_contract must explicitly distinguish parsed, required, persisted and ignored fields; do not assume every ORM column is currently admitted.

**FX V1**
- Stable profile scope: (source_identity, rate_type, currency_from, currency_to, quote_side).
- V1 constraints: currency_from=USD, currency_to=IRR, quote_side=SELL, rate_type in {FREE_MARKET, EXCHANGE_CENTER}.
- Unit contract: FREE_MARKET TOMAN_PER_USD ×10 to canonical Rial; EXCHANGE_CENTER RIAL_PER_USD ×1.
- The generic FX model/service continues to support all six existing rate types. V1 profile scope is an admission restriction only and must not narrow generic persistence.

### Configuration canonicalization and field contracts

- Use existing canonical_scope_json() serialization rules as the JSON canonicalization baseline, but define a versioned Feed Profile canonicalization function that normalizes Decimal/integer/enum values before serialization. No floats; no locale-dependent numeric strings; reject duplicate JSON keys and unknown keys.
- Include config schema version and every behavior-affecting field in the digest. Exclude created/approved/retired timestamps, actors, approval_ref, ingestion run identifiers and upload artifact hash.
- For Market field contracts, define separate allowlists for parsed_fields, required_fields, persisted_fields, and ignored_fields; require disjointness where appropriate and reject unsupported/unclassified input columns.
- For FX, keep all semantically critical fields relational and enumerated rather than user-defined JSON.

### Owner-only decisions reduced to explicit choices

The source supports the following conservative implementation defaults, but these remain proposals pending owner approval:
1. market_identity: V1 supports only the single currently represented/default market until MarketDaily has a market dimension; reject other values.
2. Approval authority: reuse CanonicalApproval with approval_kind='feed_profile_version'; require an active exact-scope row and record the actor in approved_by.
3. Market contract: start with actual current parser/validator/persistence behavior, and document unpersisted optional OHLC fields as unsupported until a separate change.
4. source_identity: immutable controlled string in the profile scope for V1; promote to a referenced source catalog only if multiple governed publishers and source metadata lifecycle are introduced.
5. Profile key: opaque stable owner-assigned key; enforce unique (domain, profile_key); no implicit selection by “latest version”.

Owner must still confirm these defaults, the controlled vocabulary for market_identity/source_identity, and the authorized approver identity source. No source evidence establishes the business meaning of multiple market identities, a publisher registry, or an authenticated actor provider.

**Disposition:** resolver/approval and scope semantics refined from source; implementation defaults documented but not owner-approved. No ORM/code/migration/database/test/data changed. G-06 and Tasks 009/025 remain PARTIAL.


## Feed Profile implementation test plan and migration harness mapping (design only, 2026-12-18)

### Existing test infrastructure confirmed

- src/tests/test_template_catalog_repository.py provides disposable SQLite sessions, migration-backed fixtures, lifecycle helpers, FK/constraint assertions and historical fixture construction.
- src/tests/test_excel_template_catalog.py exercises deterministic resolution and rejection cases.
- src/tests/test_approval_catalog.py covers exact-scope approval resolution, missing/revoked/mismatched/ambiguous approvals.
- src/tests/test_task001_compiled_metadata_parity.py compares compiled ORM shape and constraint/index/trigger/view inventories across metadata, clean and historical-v9 lineages. Its current expected endpoints are clean v22 and historical-v9 v23.
- src/scripts/rehearse_sqlite_migration_candidate.py validates source lineage ledger, copies only to a new disposable candidate, applies migrations there and checks integrity/FK status. It currently models historical-v9 recovery through _legacy_v9_recovery_migration_list() and must be extended with the new historical-v9 migration.
- src/migrations/runner.py has distinct clean _migration_list() and historical _legacy_v9_recovery_migration_list(); do not assume one list or a single migration number serves both paths.

### Required focused test modules

1. src/tests/test_feed_profile_canonicalization.py
   - deterministic digest for reordered equivalent mappings;
   - digest changes for every behavior-affecting field;
   - approval metadata and upload artifact hash do not affect config digest;
   - reject floats, duplicate JSON keys, unknown keys, invalid enum/Decimal encodings and malformed digest.
2. src/tests/test_feed_profile_approval.py
   - exact approval kind, external identity and scope accepted;
   - missing, inactive/revoked, foreign-scope, stale digest and ambiguous active approval rejected;
   - approval actor/timestamp recorded separately from config digest.
3. src/tests/test_feed_profile_repository.py
   - create DRAFT; approve only with exact active approval and exactly one matching subtype;
   - reject second APPROVED version, cross-profile supersession, second successor, self-supersession, invalid lifecycle transitions and mutation of approved parent/child configuration;
   - retirement preserves approval evidence; new version is explicit and immutable.
4. src/tests/test_feed_profile_market.py
   - profile company_id is authoritative; upload ticker mismatch fails before writes;
   - reject unsupported market_identity while canonical key has no market dimension;
   - assert parsed/required/persisted/ignored field contract, including optional OHLC persistence behavior.
5. src/tests/test_feed_profile_fx.py
   - admit only FREE_MARKET and EXCHANGE_CENTER under V1;
   - verify USD/IRR SELL and TOMAN×10 versus RIAL×1 exact conversion;
   - reject wrong pair, side, unit, multiplier, Jalali policy and cross-profile source identity;
   - explicitly retain generic six-rate-type FX service regression coverage.
6. src/tests/test_ingestion_run_feed_profile_binding.py
   - each new V1 Market/FX run binds exact approved version ID;
   - no implicit latest-version selection;
   - legacy/CODAL/other existing ingestion paths may remain NULL;
   - historical runs are not backfilled and version FK is RESTRICT.

### Migration and parity acceptance additions

- Extend clean lineage from v22 to v23 and historical-v9 continuation from v23 to v24, with distinct migration names and matching logical schema.
- Extend test_task001_compiled_metadata_parity.py expected endpoints to clean v23 and historical-v9 v24; compare table/column/PK/FK/CHECK/unique/index/default/trigger/view inventories.
- Extend rehearsal script lineage sequence and verify exact ledger prefixes; run disposable candidates from both supported source lineages. Preserve source read-only behavior.
- Add migration-specific tests for fresh install, upgrade from current clean-v22 and historical-v9-v23, idempotent runner behavior, interruption/transaction rollback, FK ON DELETE RESTRICT, subtype/lifecycle/immutability triggers, partial unique index and absence of seeded/backfilled rows.
- Include PRAGMA foreign_key_check, PRAGMA integrity_check, migration ledger continuity, trigger/view inventory, ORM metadata comparator and all existing relevant regression tests.
- Run targeted tests first, then full pytest suite. Record exact source commit SHA, command, fixture lineage, output and exit status; owner supplies execution evidence. Do not mark tests passed based on test-plan creation.

### Implementation ordering / stop gates

A. Owner confirms the outstanding scope/authority defaults from §9.287.
B. Implement ORM models and metadata import/exclusion; add pure canonicalization tests.
C. Implement both forward migrations and schema guard triggers; run disposable lineage tests and parity before repository/service work.
D. Implement repository/lifecycle and exact-scope approval resolver integration.
E. Implement Market/FX V1 admission facades and IngestionRun binding; run regression and compatibility tests.
F. Only after owner supplies passing evidence and actual approved profile definitions, activate profiles. No migration seeds, auto-approves or backfills.

**Disposition:** test architecture and acceptance matrix documented from existing harnesses. No tests were executed in this review; no ORM/code/migration/database/test/data changed. G-06 and Tasks 009/025 remain PARTIAL.


### Owner decision update — Market historical-date admission and standard CSV contract (2026-12-18)

Owner supplied the repository reference `saman_price_history.csv` and confirmed it is the standard real-world price-history CSV. Its header is: `J-Date, Open, High, Low, Close, Final, Volume, Value, No, Ticker, Name, Market`. The Market V1 persistence contract must retain every column except `Final` and `Market`; therefore `J-Date, Open, High, Low, Close, Volume, Value, No, Ticker, Name` are in scope for persistence. The parser, ORM and writer must be reconciled to this full contract; the prior assumption that optional OHLC fields could remain unpersisted is superseded. `Ticker` must still match the approved profile and must not redirect `company_id`. `Market` is excluded from persistence; approved `market_identity` remains profile-controlled.

**Historical-date admission correction:** do not impose a per-company monotonic/latest-date watermark. A report containing dates older than the latest stored date is admissible for any economic date whose unique key is not already present. This explicitly permits historical imports and filling missing dates out of chronological order. Date is the economic identity component, not a global freshness gate. For an already-existing economic key/date, ordinary ingestion rejects the row as a duplicate-key error regardless of whether payload bytes/values are identical; no Duplicate row or duplicate-history record is persisted. A changed payload for an existing key is not an ordinary import: it requires the separately approved correction workflow (explicit prior-record reference, reason, authorized actor and server-recorded UTC timestamp). Newer dates are accepted under the same uniqueness rule; older dates are not rejected merely for being older. Batch atomicity/error behavior must be specified consistently with existing Market ingestion semantics and covered by tests.

This supersedes the earlier tentative interpretation that dates older than the latest stored date should be rejected. No implementation or test execution is implied by this decision record.


### G-06 implementation increment — Feed Profile catalog, Market/FX admission and Market CSV persistence (2026-12-18)

Code and schema definitions have now been added to the repository; this supersedes the earlier design-only statements above, but is not evidence of executed migrations or passing tests.

**Implemented in source:**
- Added src/models/feed_profile.py: stable FeedProfile, numbered FeedProfileVersion, and typed Market/FX subtype tables. Market profile root carries one company_id and a partial unique index prevents multiple Market profiles for the same company. Profile identity is immutable; only one version may be APPROVED; predecessor/successor is same-profile and single-successor constrained.
- Added deterministic configuration validation/fingerprinting in src/ingestion/feed_profile_contract.py, exact-scope approval lifecycle and explicit-version resolution in src/ingestion/feed_profile_repository.py. Approval scope reuses CanonicalApproval with approval_kind='feed_profile_version', external identity <profile_id>:<version_number>, and exact domain, feed_profile_id, version_number, config_sha256 scope. Approval and retirement timestamps are generated server-side in UTC. Replacing an active version requires explicit supersession and retires its predecessor.
- Added nullable IngestionRun.feed_profile_version_id with RESTRICT FK; migration-owned insert/update guards require a currently approved, non-revoked profile of the matching domain when a profile ID is supplied. Legacy runs remain nullable; no historical backfill or profile seed was added.
- Added profile-bound entrypoints ingest_ohlc_csv_for_profile and ingest_fx_xlsx_for_profile. They resolve an exact requested version; neither selects an implicit latest version. Market profile company_id is authoritative; CSV ticker mismatch rejects the whole batch and never redirects the company. FX V1 binds only FREE_MARKET/EXCHANGE_CENTER, USD/IRR SELL, with TOMAN×10 and RIAL×1. Generic FX six-rate-type persistence remains unchanged.
- Market parser/writer/model now represent all owner-approved fields: raw J-Date plus Jalali components, Open, High, Low, Close, Volume, Value, No (trade_count), Ticker (source_ticker), and Name (source_name). Final and Market are ignored. Added additive source columns to MarketDaily; normal ingestion rejects any existing economic key regardless of payload equality, while historical dates with absent keys remain admissible.
- Added focused tests for pure contract validation, repository approval/supersession, Market/FX profile admission, historical backfill and duplicate-key behavior, and migration guards. Test definitions are committed but have not been executed.

**Migration lineage now registered:** clean migration v23 creates the Feed Profile catalog and binds ingestion_runs; clean v24 adds Market source CSV columns. Historical-v9 continuation uses v24 and v25 respectively. test_task001_compiled_metadata_parity.py expected endpoints were advanced to clean v24 / historical-v9 v25. These are source registrations only; no migration has been applied or rehearsed here.

**Remaining G-06 gates:** the host application's authenticated approver principal is not yet integrated; repository methods accept an injected actor and explicitly do not authenticate it. No UI/entrypoint registration, production profile definitions, migration rehearsal, owner-run tests, or activation has occurred. The formal changed-payload correction workflow is not implemented; ordinary ingestion rejects the existing key. G-06 and Tasks 009/025 remain PARTIAL. No tests were run by this source update.

 
### G-06 implementation increment — audited Market correction workflow (2026-12-18)

A formal correction path has now been added in source. `MarketDailyCorrection` stores the referenced `market_data_id`, exact prior/corrected payload snapshots, mandatory reason, injected authorized-actor identity and server-generated UTC `recorded_at`. The `correct_market_daily` service performs the audit insert and canonical update in one transaction. Economic identity fields (company and trade-date/Jalali key) are immutable. SQLite migration guards require an exact matching prior/corrected payload audit for any MarketDaily payload update, and correction audit rows reject UPDATE/DELETE. Normal ingestion continues to reject existing keys; it does not call the correction path.

The actor string is supplied by the caller; this implementation does not authenticate or authorize a human principal. Host authentication/permission integration remains an activation gate. Clean migration v25 and historical-v9 continuation v26 register the audit table and guards. Focused correction tests and updated parity endpoints are committed but have not been run; neither migration lineage has been rehearsed. G-06 remains PARTIAL.


### G-06 implementation increment — correction authorization boundary (2026-12-18)

The correction service no longer accepts an actor identifier as a caller-supplied string. It now requires a `MarketCorrectionAuthorizer` host adapter and obtains the stable actor identifier only by calling `authorize_market_correction(session, market_data_id=...)`. A denied authorization raises `PermissionError`; a missing/blank actor identity fails closed. Tests were added for denial, blank identity and rejection of the former caller-supplied actor argument.

Repository inspection found no existing authentication/session/role subsystem in the desktop application or core database layer. Therefore no concrete production authorizer can be safely implemented in this repository yet. The protocol is an explicit integration boundary, not proof of authenticated authorization. The host must provide an adapter backed by its authenticated principal and permission policy before enabling correction operations. Tests remain unexecuted; G-06 remains PARTIAL.


### G-06 / desktop authentication implementation increment — 2026-12-18

The application now has a local account/authentication foundation rather than a caller-entered actor string. Added `ApplicationUser` and `ApplicationSession` tables; passwords are stored as PBKDF2-HMAC-SHA256 hashes with per-user random salts (310,000 iterations), failed-login lockout is applied after five failures for 15 minutes, and successful logins create random 8-hour sessions whose SHA-256 token hashes (not raw tokens) are stored. Sessions are revocable and database guards make session identity/expiry immutable and revocation one-way.

The desktop startup now displays a modal username/password login. The administrator-only menu exposes user creation and role assignment (`ADMIN`, `MARKET_APPROVER`, `VIEWER`). Initial administrator provisioning is a one-time CLI bootstrap: `python -m src.scripts.manage_users bootstrap-admin`; it prompts for credentials and first applies registered migrations. `PrincipalMarketCorrectionAuthorizer` revalidates the live database session, active account and current role before allowing correction; the actor identity stored on correction rows is derived from the user table. The user-management service similarly revalidates the administrator's live session.

Clean migration v26 and historical-v9 continuation v27 create the authentication and session tables. The init_db metadata bootstrap excludes these migration-owned tables. Focused authentication and UI tests were added and parity endpoints updated; tests/migrations have not been executed. G-06 remains PARTIAL. The app still has no Market correction screen; this increment secures the correction service authorization boundary but does not add a user-facing correction workflow.


### G-06 / Feed Profile service authorization integration increment — 2026-12-18

A subsequent service-boundary review found that Feed Profile repository lifecycle methods still accepted caller-supplied actor strings even after desktop login was introduced. This increment closes that gap: profile creation and draft creation now require a live ADMIN principal with `feed_profile.manage`; approval and retirement require a live ADMIN or MARKET_APPROVER principal with `feed_profile.approve`. The authorization helper rechecks the persisted session token digest, expiry, revocation state, active user, current username/role and permission, then derives the audit actor as `user:<id>:<username>`. VIEWER and forged/missing/stale principals fail closed. ADMIN has both permissions; MARKET_APPROVER can approve/retire but cannot create or manage profile drafts; VIEWER has neither.

The Feed Profile repository tests were adapted to create real test users and database-backed sessions and now include VIEWER denial and MARKET_APPROVER least-privilege cases. Commits: `e90762b`, `4789b1d`, `6ee7f7b`, `15100d7`, `cb5aba8`, `2db4a69`, `ac308d0`, `c2a12fe`, `61b6d66`, `239e35f`, `116c85f`. These source changes have not been executed in pytest by the assistant; the focused repository/authentication/UI tests and migration/parity suite remain owner validation items. Feed Profile has no user-facing administration screen yet. G-06 remains PARTIAL.


## Feed Profile V1 versus artifact provenance — current-source reconciliation (2026-12-18)

The current Feed Profile catalog provides versioned, approval-gated MARKET/FX configuration and binds the selected approved profile-version ID to IngestionRun. MARKET V1 fixes the CSV header/ignored-column contract and binds company/ticker/market identity/source identity; FX V1 fixes USD/IRR SELL, rate type and unit conversion. The dedicated profile-ingestion tests use temporary synthetic CSV/XLSX artifacts and prove configuration enforcement and audit binding.

These mechanisms do not authenticate or persist the source artifact lineage. FeedProfileVersion.config_sha256 hashes the profile configuration, not the acquired file. IngestionRun has a profile-version FK and run counters/timestamps, but no artifact SHA-256, acquisition-manifest reference, publisher record/revision ID, source publication/availability timestamp or transformation lineage. MarketDaily/FXRate rows likewise do not carry those source temporal/revision fields. Thus the profile catalog does not close the provenance gap recorded in DB_AUD_011.

The actual local artifacts remain bounded by the source dossier: Market CSV SHA-256 d94f27405f257b4010e1d2b7db4a554311484a6dde2b35a9c81c548f381c1413 and FX workbook SHA-256 eb85250100438335accb06ca1fdf364304887a71e361258b93836d3a90dd6fcf are observed, but publisher record identity, revision, publication/availability and acquisition transformation are UNKNOWN/BLOCKED. The FX sample is owner-designated EXCHANGE_CENTER but has no official export/profile linkage; no representative FREE_MARKET artifact is established.

G-06 disposition: reclassify the remaining gap as real-artifact provenance/temporal lineage, not missing versioned profile configuration. Owner must provide the original non-secret acquisition script/configuration and invocation or manifest linking artifact hash to source endpoint/parameters; publisher record IDs/archive and source-issued publication/availability/revision metadata where available; and a representative FREE_MARKET artifact if that feed is in current operational scope. Otherwise explicitly scope FREE_MARKET out. No source authenticity is inferred from profile approval or config hash.

## G-05 — canonical-versus-legacy Stage 5 policy decision record (2026-12-18)

### Verified current behavior

Static inspection of `src/forecast/service.py::_load_manual_share_base`, `src/forecast/queries.py::load_share_history`, `src/forecast/canonical_queries.py::load_canonical_share_history`, the two share ORM models and `test_canonical_share_history.py` confirms:

1. The default Stage 5 path checks whether a canonical observation is visible for the company at the requested recorded-at cutoff.
2. If at least one such observation is visible, Stage 5 uses the canonical PIT/Jalali path; incomplete canonical coverage fails closed and does not fall back.
3. If no canonical observation is visible, Stage 5 calls the legacy `load_share_history` reader, which selects `ShareCountHistory` and `CorporateAction` by effective date and applies announcement-date cutoff to actions.
4. The manual UI/service writes `CanonicalShareObservation` and `CompanySoftwareLifecycle`; no migration/backfill or dual-write to the legacy tables was found. No active `CorporateAction` writer was identified in the reviewed source.
5. The canonical model stores company-total shares, Jalali effective date, UTC recorded-at, supersession, and operator-entered recorded_by/change_reason. The legacy `ShareCountHistory` additionally stores Gregorian effective_date, capital and source; `CorporateAction` stores action type, announcement/effective dates, old/new share counts, ratio and source. These are distinct data contracts; a simple row copy would not be a lossless semantic conversion.

### Acceptance conflict — not resolved by implementation

Master Packet §9.50 states the accepted DB-IMPL-003 outcome as canonical-only Stage 5 and explicitly prohibits fallback to `ShareCountHistory`/`CorporateAction`. Master Packet §9.278 records the later implementation as canonical-at-cutoff when available and legacy compatibility when absent. The current service implements the latter. No explicit owner decision was found that formally supersedes §9.50. A later implementation note or passing regression test does not amend the acceptance contract by itself.

### Owner decision required

Select one of the following Stage 5 policies:

- **A — Canonical-only (matches §9.50):** Stage 5 never reads `ShareCountHistory` or `CorporateAction`, including for companies with no canonical observations. Such companies receive an explicit unavailable/missing-share result until canonical history is entered with valid coverage. Legacy tables/rows remain preserved and read-disabled pending a separate archive/retention decision.
- **B — Compatibility fallback (matches current code / §9.278):** Stage 5 reads canonical observations when any are visible at the forecast cutoff; if none are visible, it reads legacy share history/actions. Once canonical history is visible, incomplete canonical coverage fails closed and never falls back. This preserves current mixed-population behavior but means legacy records remain an active Stage 5 input for companies not yet onboarded to canonical history.

Separately decide the legacy-data lifecycle; this is independent of the reader choice:

- **Retain in place, read-disabled** (if A);
- **Retain and continue compatibility reads** (if B);
- **Archive** under an approved, verified export/retention procedure, with exact archive location, integrity evidence and retention owner;
- **Retire/delete only after** an approved retention/legal review and owner-supplied inventory/backup/restore evidence. No deletion is proposed or authorized by this audit.

The owner should also confirm whether the legacy `capital`, `source` and CorporateAction fields have any independent reporting, reconciliation or external-consumer purpose that must be preserved. The repository inventory cannot establish external consumers or deployed processes.

### Implementation boundary and closure gates

No code change, migration, backfill, dual-write, data export, archive or deletion is authorized by this record. After the owner selects A/B and a retention disposition, implementation must update the Stage 5 reader and tests only as required by that decision; any archival/retirement must be a separate approved work item. Then obtain owner-run focused regression output on the resulting checkout SHA and reconcile DB-IMPL-003 / G-05 acceptance. Until then G-05 remains OPEN and Task 001 remains PARTIAL.


## Owner decision addendum — initial share baseline is mandatory before report intake (2026-12-18)

The owner has settled the onboarding prerequisite: each company must complete a pre-registration/initial-setup step before it can submit any reports. The first setup must include the initial company-total share count and its Jalali effective date, alongside company name, ticker, Industry, user-entered CODAL identity and fiscal-year start month. The initial count is to be stored as the first manual CanonicalShareObservation under the existing V1 rules; it must not be inferred from report contents, capital or CorporateAction. National ID remains optional.

Until this setup is complete and validated, all report upload/import/ingestion and ReportVersion creation must be rejected at service/writer boundaries, not merely hidden in the UI. Existing companies are subject to the same eligibility gate before new report intake. This requirement addresses new intake eligibility; it does not authorize legacy share-data deletion, archival, backfill or a blanket rewrite of historical forecasts. Legacy data retention and external-consumer disposition remain separate.

Current implementation gap is confirmed in src/forecast/service.py and the company onboarding source: manual canonical share observations are separate from Company registration, and registration does not create the initial share observation. The report-intake boundary inventory and implementation plan remain to be completed.

## Report intake eligibility — persistence-boundary audit (2026-12-18)

Two in-repository report persistence boundaries were inspected:

- Legacy CODAL: src/ingestion/codal/ingestion.py delegates to src/ingestion/service.py::ingest_codal_report. The service validates that the FinancialPeriod belongs to the supplied company, then writes Report, ReportVersion and RawFinancialFact. It currently has no prerequisite check for a canonical initial share observation or CompanySoftwareLifecycle.
- Canonical Excel: src/ingestion/canonical_writer.py::write_canonical_plan persists through _write_in_transaction. resolve_plan_approvals verifies the active company binding, Company/Industry, approvals and fiscal calendar, but currently does not require the first CanonicalShareObservation or CompanySoftwareLifecycle.

Therefore both legacy CODAL and canonical Excel writer paths currently lack the owner-approved pre-registration gate. The guard must live inside each transactional persistence boundary (preferably through one shared readiness service); UI-only or adapter-only checks are insufficient. The canonical writer must recheck inside its transaction, and the CODAL service must reject before creating Report/ReportVersion rows. The pre-registration completion transaction must create the initial share observation and lifecycle coherently with Company identity/fiscal setup.

This is a bounded in-repository source audit, not proof about external/deployed callers. No code, tests, migration, database or data was changed.

## Pre-registration gate — implementation checkpoint (2026-12-18)

Implementation is now committed:
- UI captures initial total shares, Jalali share effective date, software-use start date and operator identifier in addition to company identity, Industry and fiscal month.
- Company registration writes Company + canonical binding + fiscal calendar + CompanySoftwareLifecycle + first CanonicalShareObservation in one caller-owned transaction.
- Shared readiness guard requires active company identity/configuration, Industry, matching active binding, fiscal calendar, valid lifecycle start and valid initial share observation.
- CODAL legacy persistence and canonical Excel writer both call the guard at the server-side persistence boundary.
- Regression fixtures were updated; tests were added for incomplete-company rejection in CODAL and canonical Excel paths.

No migration or operational DB action was performed. No tests were run by the implementer; owner-run execution is pending. External/deployed wrappers remain outside this bounded source audit.


---

### Absorbed: DB_DES_004_MARKET_FX_SHARE_CONTRACT.md

# DB-DES-004 — قرارداد منطقی Market / FX / Share / CorporateAction

**شناسه Task:** 009  
**وضعیت:** PARTIAL — قرارداد منطقی دامنه و قواعد اصلی تثبیت شد؛ تطبیق با مدل‌ها، مصرف‌کنندگان، استاندارد فایل و قیود فیزیکی باز است.  
**تاریخ:** 2026-11-15  
**نوع خروجی:** طراحی منطقی؛ بدون تصویب Physical Schema یا تغییر پیاده‌سازی.

## 1. هدف و مرز دامنه

این قرارداد ورودی‌های غیرصورت‌مالی V1 را از FinancialFact و از یکدیگر جدا می‌کند:

1. MarketDaily: مشاهده روزانه بازار برای یک شرکت.
2. FXRate: نرخ روزانه USD برای یکی از دو نوع مصوب.
3. ShareCountHistory: مشاهده تعداد سهام با تاریخ اثر/اعتبار مستقل.
4. CorporateAction: رویداد سرمایه‌ای دارای منبع و تاریخ اثر.
5. FXConversionRule: قواعد نسخه‌دار انتخاب/کاربرد نرخ FX در محاسبات runtime.

همه در همان SQLite مشترک پروژه نگهداری می‌شوند؛ جداسازی مفهومی با دامنه/جدول مستقل است، نه فایل دیتابیس جدا. این Task قرارداد معنایی و پذیرش را مشخص می‌کند، نه نام نهایی ستون‌ها، ORM، migration یا قالب قطعی CSV/XLSX.

V1 فقط ورودی بازار و FX را از adapterهای فایل‌محور/قابل‌تعویض می‌پذیرد. CSV قالب دریافت است، نه مدل ذخیره‌سازی. فایل خام CSV الزاماً آرشیو نمی‌شود.

## 2. اصول مشترک

- تقویم مرجع تاریخ ورودی‌های ایرانی، جلالی است. تاریخ Gregorian از روی رشته یا اجزای جلالی محاسبه و جایگزین نمی‌شود.
- برای هر تاریخ، معنای زمانی باید مشخص باشد: تاریخ معامله/مشاهده، تاریخ اعلام/انتشار، تاریخ اثر یا تاریخ اعتبار. این‌ها قابل‌جایگزینی نیستند.
- مقدار منبع، علامت، واحد، ارز، مبنای قیمت‌گذاری/اندازه‌گیری و هویت منبع حفظ می‌شوند. هیچ تبدیل واحدی جز استثنای صریح FX مجاز نیست.
- همه ورودی‌های عددی ذخیره‌شده SQLite INTEGER هستند: متن عددی با Decimal parse می‌شود و فقط یک‌بار با ROUND_HALF_UP به نزدیک‌ترین عدد صحیح گرد می‌شود؛ tieها از صفر دور می‌شوند. از binary float استفاده نمی‌شود. مقادیر خارج از signed 64-bit رد می‌شوند.
- برای FX، ابتدا مقدار منبع Toman در ۱۰ ضرب و سپس فقط یک‌بار به Rial گرد می‌شود. ابتدا گردکردن تومان و سپس ضرب ممنوع است.
- NULL، صفر واقعی منبع و مقدار ناموجود/نامعتبر متمایزند. هیچ مقدار مفقودی با صفر، آخرین مقدار، interpolation یا محاسبه جایگزین نمی‌شود.
- مقدار مشتق‌شده، تعدیل‌شده توسط برنامه، یا سری بازسازی‌شده در DB ذخیره نمی‌شود.
- هر ورودی پذیرفته‌شده provenance حداقلی دارد: شناسه/نام منبع یا feed، مرجع/شناسهٔ ورودی در صورت وجود، تاریخ مشاهده/اثر مربوط، زمان انتشار/دسترس‌پذیری منبع در صورت ارائه، زمان ingestion و IngestionRun. locator دقیق سطر/سلول الزامی نیست.
- ورود مجدد یک ورودی یکسان باید idempotent باشد. ترتیب فایل، شماره سطر یا ترتیب دریافت، هویت اقتصادی رکورد نیست.
- conflict هرگز با last-write-wins، جمع‌زدن، میانگین‌گیری یا انتخاب تصادفی رفع نمی‌شود.

## 3. MarketDaily

### 3.1 معنای رکورد در V1

یک رکورد `MarketDaily` در V1 فقط یک مشاهدهٔ روزانه از بازار یک شرکت در یک تاریخ معاملاتی جلالی است. فیلدهای داده‌ای موردنیاز عبارت‌اند از یک قیمت بازار با نام منطقی `market_price`، حجم معاملات و تعداد معاملات. قیمت برای تحلیل‌های بعدی ثبت می‌شود و کاربرد آن معاملات لحظه‌ای یا اجرای سفارش نیست.

برای Feed نمونهٔ `saman_price_history.csv`، مقدار `market_price` از ستون `Close` خوانده می‌شود؛ این انتخاب بر اساس تأیید مالک است که `Close` آخرین قیمت بازار را نشان می‌دهد. حجم معاملات از `Volume` و تعداد معاملات از `No` خوانده می‌شوند. ستون‌های `Final`، `Open`، `High`، `Low` و `Value` در V1 استخراج و ذخیره نمی‌شوند. هیچ‌یک از ستون‌های حذف‌شده نباید fallback یا جایگزین فیلدهای canonical شود.

این قرارداد عمداً فقط یک قیمت را نگه می‌دارد؛ معنای آن «قیمت روزانهٔ بازار طبق ستون تأییدشدهٔ منبع» است و نباید بی‌دلیل به raw close، adjusted close یا قیمت لحظه‌ای تعبیر شود. طبق تصمیم مالک، واحد `Close` در Feed نمونهٔ سامان ریال به‌ازای هر سهم، واحد `Volume` تعداد سهم معامله‌شده و واحد `No` تعداد معامله است. بنابراین `market_price` از `Close` بدون تبدیل ×۱۰، حجم از `Volume` و تعداد معاملات از `No` گرفته می‌شوند. `Value` ارزش ریالی کل معاملات است و در V1 استخراج/ذخیره نمی‌شود. این واحدها فقط برای Feed نمونهٔ تأییدشده معتبرند؛ برای Feedهای دیگر باید جداگانه اثبات شوند. تقویم/قالب تاریخ، هویت منبع، publication/availability و revision همچنان پیش‌نیاز فعال‌سازی هستند.

### 3.2 هویت و یکتایی منطقی

هویت مشاهدهٔ روزانه در V1 برابر است با:

(company_id, jalali_year, jalali_month, jalali_day)

برای یک شرکت در یک روز معاملاتی، حداکثر یک مشاهدهٔ canonical پذیرفته می‌شود. ticker به‌تنهایی کلید هویت نیست؛ شرکت باید پیش از پذیرش به company_id پایدار resolve شده باشد.

trade_date Gregorian یا ستون سازگاری قدیمی، در صورت وجود، مرجع هویت دادهٔ جلالی نیست. اجزای جلالی باید کامل و معتبر باشند؛ ترکیب ناقص/نامعتبر یا تاریخ مبهم رد می‌شود.

### 3.3 منبع، تعارض و اصلاح

- منبع/feed و quote basis/واحد هر فیلد باید معلوم و با پروفایل ورودی تأییدشده سازگار باشد.
- تکرار عین همان مشاهده از همان منبع، ingestion تکراری محسوب می‌شود و نباید رکورد دوم بسازد.
- اگر دو منبع برای یک شرکت/روز مقادیر متفاوت بدهند، بدون قاعدهٔ تقدم منبعِ از پیش تصویب‌شده، رکورد قابل انتخاب نیست و conflict باید گزارش و متوقف شود. انتخاب بر اساس آخرین فایل یا ترتیب پردازش ممنوع است.
- اصلاحیهٔ صریح منبع باید به‌عنوان revision قابل‌شناسایی ثبت شود؛ سابقهٔ قبلی نباید بی‌صدا بازنویسی شود. اگر منبع شناسه/زمان revision ارائه نکند و تشخیص اصلاح از تعارض ممکن نباشد، پذیرش متوقف می‌شود.
- زمان انتشار/دسترس‌پذیری مشاهده، اگر منبع ارائه کند، جدا از تاریخ معامله نگهداری می‌شود. زمان ingestion جایگزین زمان انتشار نیست.

### 3.4 عدم تبدیل و محاسبه

قیمت‌ها، حجم و ارزش معاملات با واحد و مبنای منبع حفظ می‌شوند. هیچ تبدیل Toman/Rial، تغییر مقیاس، تبدیل lot/share، اصلاح split/dividend، ساخت OHLC از قیمت دیگر یا پرکردن فیلد مفقود مجاز نیست. معنای واحد هر ستون باید در پروفایل منبع روشن باشد؛ اگر روشن نیست، ورودی رد/متوقف می‌شود.

## 4. FXRate

### 4.1 دامنهٔ قطعی V1

فقط نرخ روزانهٔ دلار آمریکا به دو نوع زیر پذیرفته می‌شود:

- FREE_MARKET
- EXCHANGE_CENTER

برای هر روز جلالی و هر نوع، دقیقاً یک نرخ canonical وجود دارد. خرید/فروش جداگانه و نرخ‌های عمومی/رسمی/تخمینی/سایر دسته‌ها خارج از قرارداد V1 هستند. دو نوع مصوب مستقل‌اند و جایگزین یکدیگر نمی‌شوند. برای نمونهٔ EXCHANGE_CENTER، فقط ستون فروش انتخاب شده است؛ این تصمیم معنای یک نرخ یگانه در مدل را حفظ می‌کند.

### 4.2 هویت و واحد

هویت منطقی:

(jalali_year, jalali_month, jalali_day, rate_type)

واحد منبع به نوع نرخ وابسته است و یکسان فرض نمی‌شود:

- `EXCHANGE_CENTER`: نرخ منبع به Rial برای یک USD است. مقدار canonical همان مقدار منبع است و هیچ ضریب تبدیلی اعمال نمی‌شود.
- `FREE_MARKET`: نرخ منبع به Toman برای یک USD است. مقدار canonical با تبدیل دقیق زیر به Rial می‌رسد:

  `canonical_rial = ROUND_HALF_UP(Decimal(source_toman) × 10)`

مقدار و واحد اصلی منبع برای هر دو نوع باید در provenance حفظ شود. نرخ مرکز مبادله نباید ×10 شود و نرخ آزاد نیز نباید دوباره تبدیل شود. در فایل نمونهٔ مرکز مبادله، مالک ستون «فروش (ریال)» را به‌عنوان مقدار یگانهٔ canonical انتخاب کرده است؛ ستون خرید در مدل V1 وارد نمی‌شود.

### 4.3 تکرار و تعارض

- تکرار همان نرخ برای همان هویت، idempotent است.
- دو مقدار متفاوت برای یک روز و نوع نرخ conflict است؛ انتخاب خودکار یکی از آن‌ها مجاز نیست.
- اصلاح منبع فقط با شواهد revision/زمان انتشار یا قاعدهٔ منبع مصوب قابل ثبت است؛ تاریخچهٔ revisionهای قابل‌شناسایی نباید بی‌صدا حذف شود.
- تاریخ، نوع نرخ، واحد متناسب با نوع (`EXCHANGE_CENTER`=Rial و `FREE_MARKET`=Toman)، ارز پایه/مظنه یا مقدار نامعتبر/مبهم، مانع پذیرش است.

## 5. ShareCountHistory

### 5.1 معنای زمانی

این دامنه تعداد سهام منتشرشده/مبنای سهام را همان‌طور که منبع گزارش کرده نگهداری می‌کند. این مقدار یک stock/observation است، نه جریان روزانهٔ معامله.

حداقل معنای زمانی لازم:

- تاریخ اثر یا تاریخ as-of که تعداد سهام برای آن معتبر است؛
- زمان اعلام/انتشار منبع، اگر موجود باشد؛
- منبع و provenance؛
- مقدار و مبنای شمارش/واحد منبع.

تاریخ اثر با تاریخ انتشار یا تاریخ ingestion یکی نیست. تاریخ‌های منبع باید به اجزای جلالی تبدیل شوند، نه اینکه به‌صورت خودکار Gregorian فرض شوند.

### 5.2 هویت، اعتبار و تکرار

هویت منطقی مشاهده، شرکت + تاریخ اثر + مبنای شمارش مصوب منبع است. اگر مبنای شمارش در feedها متفاوت باشد یا قابل تشخیص نباشد، نمی‌توان دو مقدار را معادل فرض کرد.

برای یک هویت واحد، مقدار متناقض بدون revision/منبع معتبر conflict است. تاریخچهٔ مقادیر قبلی باید برای بازسازی وضعیت در زمان‌های گذشته قابل حفظ باشد. از تعداد سهام یک تاریخ برای تاریخ‌های دیگر رکورد مصنوعی ساخته نمی‌شود؛ carry-forward صرفاً یک انتخاب runtime با cutoff و قواعد صریح است، نه درج دادهٔ جدید.

تعداد سهام از روی قیمت، حجم، ارزش بازار یا CorporateAction محاسبه/حدس زده نمی‌شود.

## 6. CorporateAction

### 6.1 معنای رویداد

CorporateAction یک رویداد سرمایه‌ای گزارش‌شده توسط منبع است، نه یک قیمت یا تعداد سهام مشتق‌شده. رویداد باید دست‌کم شرکت، نوع/شرح رویدادِ شناخته‌شده، تاریخ اثر، شرایط/مقادیر عددی گزارش‌شده در صورت وجود، منبع و زمان اعلام/انتشار در صورت ارائه را داشته باشد.

کاتالوگ جامع انواع رویداد یا معنای شرایط عددی از پیش ساخته نمی‌شود. نوع یا term ناشناخته/مبهم تا زمان تعریف و تصویب معنایش پذیرفته نمی‌شود. تاریخ اعلام، تاریخ تصویب و تاریخ اثر، اگر هر سه در منبع باشند، جدا نگهداری می‌شوند.

### 6.2 هویت و revision

در صورت وجود شناسهٔ پایدار رویداد در منبع، همان شناسه همراه شرکت و منبع مبنای تشخیص رویداد است. در نبود آن، تنها زمانی می‌توان دو رکورد را یک رویداد دانست که منبع و مشخصات معنایی/تاریخی کافی و بدون ابهام باشند. شباهت مبلغ یا قرارگرفتن در یک تاریخ به‌تنهایی هویت رویداد را ثابت نمی‌کند.

تکرار همان رویداد idempotent است. اصلاح یا تغییر وضعیت رویداد باید به‌عنوان revision/status جدید و قابل‌ردیابی ثبت شود؛ رویدادهای متفاوت هرگز با هم جمع یا ادغام نمی‌شوند.

### 6.3 ممنوعیت مشتق‌سازی

در ingestion از CorporateAction برای تعدیل مجدد قیمت‌های بازار، بازنویسی تاریخچهٔ قیمت، ساخت تعداد سهام تاریخی/فعلی، محاسبهٔ سود نقدی تعدیل‌شده یا بازده، یا تولید هر خروجی تحلیلی دیگر استفاده نمی‌شود. این محاسبات، در صورت نیاز، runtime-only هستند. adjusted_close منبع همچنان مستقل و دست‌نخورده باقی می‌ماند.

## 7. Point-in-Time و زمان‌های مستقل

برای همهٔ دامنه‌ها باید تاریخ اقتصادی از زمان آگاهی سیستم جدا بماند:

| دامنه | تاریخ اقتصادی | زمان آگاهی/انتشار |
|---|---|---|
| MarketDaily | روز معامله | زمان انتشار/دسترس‌پذیری مشاهدهٔ بازار |
| FXRate | روز مشاهدهٔ نرخ | زمان انتشار/دسترس‌پذیری نرخ |
| ShareCountHistory | تاریخ اثر/as-of تعداد سهام | زمان اعلام/انتشار مقدار |
| CorporateAction | تاریخ اثر رویداد؛ و در صورت وجود تاریخ اعلام/تصویب جداگانه | زمان انتشار/دسترس‌پذیری اطلاعات رویداد |

برای PIT تاریخی، cutoff باید پیش از انتخاب revision یا مقدار اعمال شود. فقط اطلاعاتی eligible هستند که زمان انتشار/دسترس‌پذیری منبع آن‌ها در یا پیش از cutoff معلوم باشد. اگر زمان منبع مفقود یا مبهم باشد، رکورد برای بازسازی تاریخی PIT واجد شرایط نیست. ingested_at زمان ورود به سیستم است و هرگز جایگزین publication/availability time نمی‌شود.

برای دسترسی غیر-PIT به آخرین دادهٔ معتبر، می‌توان آخرین revision پذیرفته‌شده را مصرف کرد؛ اما این انتخاب نباید به‌عنوان وضعیت تاریخیِ قابل‌دانستن در گذشته معرفی شود.

## 8. FXConversionRule و مصرف FX

FXConversionRule metadata نسخه‌دار برای تعیین روش انتخاب نرخ است؛ خود نرخ یا مقدار تبدیل‌شده نیست. تغییر روش یا نرخ ترجیحی باید نسخهٔ جدید بسازد و معنای نسخهٔ قدیمی را تغییر ندهد.

روش‌های پایهٔ مصوب:

- FLOW: نرخ میانگین دوره؛
- STOCK: نرخ پایان دوره؛
- MARKET_VALUE: نرخ همان روز از FREE_MARKET.

قواعد اجرایی تکمیلی:
- نرخ‌های ورودی روزانه‌اند؛ میانگین FLOW در لایهٔ runtime از مشاهدات معتبر موجود در بازه ساخته می‌شود. روزهای فاقد نرخ با interpolation یا نرخ ساختگی پر نمی‌شوند.
- برای STOCK، تاریخ/مشاهدهٔ انتخابی باید طبق قاعدهٔ صریح و نسخه‌دار period-end تعیین شود؛ استفاده از نرخ روز دیگر یا carry-forward ضمنی مجاز نیست.
- MARKET_VALUE فقط از FREE_MARKET همان تاریخ استفاده می‌کند؛ EXCHANGE_CENTER جایگزین خودکار نیست.
- اگر روش مصوب نتواند نرخ معتبر و PIT-eligible تعیین کند، تبدیل انجام نمی‌شود و خروجی باید missing/unavailable باقی بماند؛ fallback خاموش ممنوع است.
- مبلغ تبدیل‌شده خروجی runtime است و در این دامنه به‌عنوان ورودی FX یا رکورد دائمی ذخیره نمی‌شود.

## 9. Ingestion، atomicity و audit

- هر فایل/بستهٔ ورودی با adapter مخصوص خود parse می‌شود و DTOهای canonical به مرز ingestion تحویل می‌دهد؛ لایهٔ persistence به پسوند فایل وابسته نیست.
- پروفایل منبع باید مشخص کند شرکت/نماد چگونه به company_id resolve می‌شود، تقویم/قالب تاریخ چیست، واحد و basis هر ستون چیست و کدام فیلدها برای آن feed لازم‌اند. این قرارداد به‌تنهایی schema دقیق فایل‌های واقعی را تعیین نمی‌کند؛ آن کار در DB-STD-005 است.
- اگر یک بستهٔ واحد شامل رکوردهای چندگانه است و یکی از رکوردهای الزامی آن ناشناخته، مبهم، ناسازگار یا متعارض باشد، بسته نباید به‌صورت نیمه‌پذیرفته ثبت شود. مرز دقیق بسته و transaction در DB-DES-005 تعیین می‌شود.
- IngestionRun باید source/feed، زمان شروع/پایان، وضعیت، تعداد خوانده/پذیرفته/ردشده/تکراری و خطاها/هشدارهای قابل‌اقدام را ثبت کند.
- خطای ingestion نباید partial canonical writes باقی بگذارد. audit شکست می‌تواند باقی بماند.
- تکرار همان ورودی و همان revision نباید رکورد تازه بسازد. جایگزینی یا اصلاح تنها با provenance و revision صریح مجاز است.

## 10. موارد خارج از قرارداد V1

- نگهداری فایل خام CSV/XLSX در دیتابیس یا آرشیو اجباری آن؛
- تبدیل خودکار واحد/مقیاس برای داده‌های بازار، حجم، ارزش معاملات یا تعداد سهام؛
- ساخت adjusted price توسط برنامه یا تعدیل مجدد قیمت منبع؛
- ساخت تعداد سهام از CorporateAction؛
- ساخت داده برای روزهای مفقود، نرخ‌های مفقود یا تاریخچهٔ تخمینی؛
- خرید/فروش جداگانه برای FX یا انواع FX فراتر از دو نوع مصوب؛
- حفظ raw rows/cells به‌عنوان آرشیو دائمی؛
- محاسبات تبدیل ارز، بازده، قیمت تعدیل‌شده، سهام تعدیل‌شده یا سایر خروجی‌های تحلیلی در DB؛
- طراحی فیزیکی جدول‌ها، نام/نوع نهایی ستون‌ها، ORM، index/constraint و migration؛
- تعیین قالب دقیق فایل‌های واقعی و فهرست الزامی ستون‌ها، تا زمان تکمیل DB-STD-005.

## 11. موارد باز و وابستگی‌ها

1. DB-STD-005: تکمیل Feed profileهای واقعی CSV/XLSX، schema ستون‌ها، delimiter/encoding، قالب عدد و تاریخ، تقویم و provenance؛ قرارداد معنایی FX و انتخاب ستون فروش EXCHANGE_CENTER در تصمیم مالک 2026-11-19 تثبیت شده است.
2. DB-AUD-001 / تکمیل ممیزی: تطبیق تمام writerها، readerها، queryها و constraintهای ORM/migration، به‌ویژه unique keyهای فعلی که بر Date تکیه دارند و مسیرهای share/action که writer فعالشان هنوز شناسایی نشده است.
3. DB-AUD-004: بررسی publication/availability metadata و revision/supersession در منابع بازار، FX، سهام و رویدادها.
4. DB-DES-005: تعیین مرز transaction، atomicity و رفتار batch/retry.
5. DB-MIG-001: تصمیم migration برای تاریخ‌های قدیمی SQL Date، NULLهای Jalali، نرخ‌ها/واحدهای قدیمی و داده‌های ناسازگار؛ هیچ تبدیل خودکاری از روی حدس مجاز نیست.
6. تصمیم منبع مرجع بازار: اگر چند feed معتبر برای یک شرکت/روز وجود داشته باشند، تقدم منبع باید پیش از ingestion چندمنبعی تصویب شود.
7. قاعدهٔ دقیق STOCK period-end: انتخاب تاریخ نرخ برای تعطیلات/روز فاقد نرخ باید در نسخهٔ FXConversionRule مشخص شود؛ تا آن زمان fallback ضمنی مجاز نیست.

## 12. معیارهای پذیرش منطقی

DB-DES-004 از نظر طراحی منطقی زمانی قابل‌بستن است که:
- چهار دامنهٔ ورودی و FXConversionRule از هم تفکیک شده باشند؛
- هویت و یکتایی منطقی هر دامنه و رفتار duplicate/conflict روشن باشد؛
- تاریخ اقتصادی، تاریخ اثر و زمان انتشار/دسترس‌پذیری از هم تفکیک شوند؛
- تقویم جلالی و قاعدهٔ INTEGER/ROUND_HALF_UP رعایت شود؛
- استثنای تبدیل FX و ممنوعیت تبدیل سایر ورودی‌ها روشن باشد؛
- PIT و revisionها بدون اتکا به ingestion time قابل تعریف باشند؛
- provenance حداقلی، audit، idempotency و عدم partial persistence تعریف شده باشد؛
- موارد نیازمند منبع یا پیاده‌سازی به Task وابسته ارجاع داده شده باشند.

**نتیجه:** این سند قرارداد منطقی دامنه را تثبیت می‌کند، اما DB-DES-004 را تا زمان تطبیق با کد/مدل‌ها، منابع واقعی و مصرف‌کنندگان در وضعیت PARTIAL نگه می‌دارد. هیچ کد، ORM، schema، migration، داده یا تستی در این Task تغییر نمی‌کند.


## 13. اصلاحیهٔ قرارداد FX بر اساس تصمیم مالک — 2026-11-19

این اصلاحیه بر هر عبارت قدیمی و کلیِ «همهٔ نرخ‌های منبع Toman هستند» در این سند مقدم است:

- `EXCHANGE_CENTER`: ورودی Rial/USD؛ مقدار canonical همان مقدار منبع؛ بدون تبدیل؛ فقط ستون فروش فایل نمونه انتخاب شده است.
- `FREE_MARKET`: ورودی Toman/USD؛ مقدار canonical Rial/USD با ضریب دقیق ۱۰.
- برای هر روز جلالی و هر نوع فقط یک مقدار canonical ذخیره می‌شود؛ ستون خرید نمونهٔ مرکز مبادله خارج از persistence V1 است.
- نبود نمونهٔ FREE_MARKET مانع تصویب معنای واحد نیست، اما Feed profile آن تا دریافت و بررسی نمونه/مشخصات منبع فعال نمی‌شود.

این اصلاحیه صرفاً مستندات قرارداد را هم‌راستا می‌کند؛ هیچ کد، ORM، schema، migration، داده یا تستی تغییر نکرد/اجرا نشد.


### 3.7 تصمیم تک‌قیمت برای Feed نمونه — 2026-11-19

در `saman_price_history.csv` تنها `Close` به‌عنوان منبع `market_price` انتخاب می‌شود. `Final`، `Open`، `High` و `Low` برای V1 استخراج یا ذخیره نمی‌شوند. این انتخاب مختص Feed تأییدشده است و به Feedهای دیگر بدون ممیزی تعمیم داده نمی‌شود. واحد/scale قیمت و هویت منبع همچنان باید پیش از فعال‌سازی Feed تعیین شوند.


### 3.8 انتخاب ستون‌های Volume و No و حذف Value — 2026-11-19

طبق تصمیم مالک، `Volume` به معنای حجم معاملات و `No` به معنای تعداد معاملات است و هر دو برای V1 استخراج می‌شوند. `Value` نیز طبق تصمیم تکمیلی مالک در V1 استخراج و ذخیره می‌شود. واحد حجم در این Feed طبق تأیید مالک «سهم» است؛ واحد `Close` نیز ریال/سهم و واحد `No` معامله است. `Value` ارزش کل معاملات به ریال است و خارج از V1 می‌ماند. این تصمیم مختص Feed نمونهٔ `saman_price_history.csv` است و بدون ممیزی به منابع دیگر تعمیم داده نمی‌شود.


### 3.9 مسیر دریافت فایل MarketDaily در V1 — 2026-11-19

طبق تصمیم مالک، فایل تاریخچهٔ قیمت بازار را خود کاربر از طریق اپلیکیشن بارگذاری می‌کند و برای هر شرکت فایل مربوط به همان شرکت دریافت می‌شود؛ این مسیر از نظر شیوهٔ دریافت، مشابه بارگذاری گزارش‌های دیگر شرکت است. بنابراین در V1 الزام به اتصال مستقیم به وب‌سایت یا API یک تأمین‌کنندهٔ بیرونی وجود ندارد و نباید از نام ستون‌ها یا محتوای نمونه، ارائه‌دهندهٔ خاصی استنتاج شود.

- نوع ورودی در سطح دامنه همچنان MARKET_DAILY است.
- کاربر شرکت را در اپلیکیشن مشخص می‌کند و فایل تاریخچهٔ قیمت همان شرکت را بارگذاری می‌کند؛ سیستم باید هویت شرکت را به company_id یکتا resolve و با هویت/نماد داخل فایل، در صورت وجود، سازگاری‌سنجی کند. تعارض هویت موجب توقف کامل پذیرش است.
- مسیر دریافت/provenance در V1 برابر بارگذاری کاربر در اپلیکیشن است. این موضوع به‌تنهایی منبع اولیهٔ داده‌ای که فایل از آن تهیه شده، تقویم، واحد/scale یا زمان انتشار دادهٔ بازار را اثبات نمی‌کند.
- فایل خام الزاماً در DB ذخیره نمی‌شود؛ metadata بارگذاری و IngestionRun باید مطابق قرارداد عمومی audit/provenance ثبت شوند.
- تصمیم‌های mapping نمونهٔ سامان (Close→market_price، Volume→حجم معاملات، No→تعداد معاملات) فقط به همان قالب/Feed نمونه محدودند و برای فایل شرکت‌های دیگر بدون انطباق با پروفایل معتبر تعمیم داده نمی‌شوند.

پس مسیر دریافت فایل مشخص شده است، اما Feed profile هنوز تا اثبات قالب تاریخ/تقویم، واحد و scale قیمت و حجم، هویت داخل فایل و رفتار نسخه/اصلاحیه قابل فعال‌سازی نیست. این اصلاحیه صرفاً مستندات است؛ هیچ کد، ORM، schema، migration، داده یا تستی تغییر نکرد/اجرا نشد.


### 3.10 تثبیت واحد و تمایز Volume / Value / No — 2026-11-19

طبق تأیید مالک، تمام قیمت‌های فایل گزارش‌شدهٔ بازار ریال‌اند. برای Feed نمونهٔ `saman_price_history.csv` قرارداد واحد و معنا چنین است:

- `Close` = آخرین قیمت بازار، با واحد ریال به‌ازای هر سهم؛ منبع `market_price` و بدون تبدیل ریال/تومان.
- `Volume` = مجموع تعداد سهام معامله‌شده در روز، با واحد سهم.
- `No` = تعداد دفعات انجام معامله، با واحد معامله.
- `Value` = ارزش کل معاملات روزانه، با واحد ریال؛ مقدار مستقل منبع و قابل استخراج/ذخیره در V1.

`Volume` را نباید با `Value` اشتباه گرفت: ارزش کل معاملات از مجموع تعداد سهام هر معامله ضربدر قیمت همان معامله حاصل می‌شود؛ تعداد سهام، حجم است. `No` نیز تعداد اجراهاست، نه تعداد سهم. این قرارداد مختص Feed نمونه است و به سایر Feedها تعمیم خودکار ندارد.

این تصمیم blocker واحد/معنای `Close` و `Volume` برای نمونهٔ سامان را می‌بندد؛ Feed profile همچنان به تقویم و قالب تاریخ، منبع/روش استخراج، publication/availability و revision نیاز دارد. این اصلاحیه صرفاً مستندات است؛ هیچ کد، ORM، schema، migration، دیتابیس یا تستی تغییر نکرد/اجرا نشد.


### 3.11 تصمیم تکمیلی دربارهٔ ذخیرهٔ Value — 2026-11-19

مالک اجازه داد ستون `Value` نیز در V1 ذخیره شود. در نتیجه Feed نمونهٔ `saman_price_history.csv` چهار مقدار عددی را به دامنهٔ MarketDaily نگاشت می‌کند: `Close` به `market_price` با واحد ریال/سهم، `Volume` به حجم معاملات با واحد سهم، `No` به تعداد معاملات با واحد معامله و `Value` به ارزش کل معاملات روزانه با واحد ریال.

`Value` مقدار مستقل گزارش‌شدهٔ منبع است؛ از `Volume × Close` محاسبه یا جایگزین نشود، چون `Close` قیمت پایانی/آخرین قیمت روز است و الزاماً میانگین یا قیمت هر معامله نیست. ستون‌های `Final`، `Open`، `High` و `Low` همچنان خارج از V1 هستند. این تصمیم فقط برای Feed نمونه ثبت شده و به سایر قالب‌ها تعمیم خودکار ندارد. فقط مستندات تغییر کردند؛ هیچ کد، ORM، schema، migration، دیتابیس یا تستی تغییر نکرد/اجرا نشد.


### 3.12 منبع و روش دریافت MarketDaily — 2026-11-19

طبق تأیید مالک، دادهٔ `saman_price_history.csv` از طریق سایت کدال (`codal.ir`) و با اسکریپت اختصاصی مالک دریافت می‌شود. منبع و اعتبار آن مورد تأیید مالک است؛ بنابراین هویت منبع و روش دریافت در سطح قرارداد مستند شد و blocker محسوب نمی‌شود. جزئیات داخلی اسکریپت فقط در صورت نیاز عملی به adapter یا رفع ناسازگاری فنی بررسی می‌شود، نه برای بازبینی مجدد اعتبار منبع.

تقویم و قالب دقیق `J-Date` و نیز publication/availability و revision/اصلاحیه، قراردادهای مستقل‌اند و همچنان باید در Feed profile مشخص شوند. این اصلاحیه صرفاً مستندات است؛ هیچ کد، ORM، schema، migration، دیتابیس یا تستی تغییر نکرد/اجرا نشد.


### 3.13 تقویم و قالب تاریخ MarketDaily — 2026-11-19

طبق تأیید مالک، تاریخ `J-Date` در فایل نمونهٔ `saman_price_history.csv` شمسی/جلالی و قالب متنی آن `YYYY-MM-DD` است. تاریخ باید با تقویم جلالی تفسیر شود؛ تفسیر میلادی یا تبدیل ناخواسته به میلادی مجاز نیست. این تصمیم فقط برای Feed نمونه ثبت می‌شود و به Feedهای دیگر تعمیم خودکار ندارد. زمان انتشار/دسترس‌پذیری و revision/اصلاحیه همچنان مستقل و باز هستند. این اصلاحیه صرفاً مستندات است؛ هیچ کد، ORM، schema، migration، دیتابیس یا تستی تغییر نکرد/اجرا نشد.


### 3.14 تقدم تصمیم‌های تکمیلی MarketDaily بر بندهای قدیمی‌تر — 2026-11-19

برای جلوگیری از برداشت متناقض هنگام پیاده‌سازی، تصمیم‌های متأخر و صریح مالک بر عبارت‌های قدیمی‌تر همین سند مقدم‌اند. به‌طور مشخص، هر عبارت در §3.8 یا بخش‌های پیشین که `Value` را خارج از V1 می‌داند، با تصمیم تکمیلی §3.11 نسخ شده است: `Value` باید در V1 استخراج و ذخیره شود. قرارداد نهایی نمونهٔ سامان عبارت است از:

- `Close` → `market_price`، ریال/سهم؛
- `Volume` → حجم سهام معامله‌شده، سهم؛
- `No` → تعداد معاملات؛
- `Value` → ارزش کل معاملات روزانه، ریال، عین مقدار مستقل منبع و بدون بازسازی از `Volume × Close`؛
- `Final`، `Open`، `High` و `Low` خارج از V1.

این mapping فقط برای Feed نمونهٔ سامان معتبر است و به قالب‌های دیگر تعمیم خودکار ندارد. همچنین تأیید بعدی مالک دربارهٔ CODAL/اسکریپت اختصاصی و جلالی بودن `J-Date` بر متن‌های قدیمی‌تر که منبع یا تقویم را UNKNOWN می‌دانستند مقدم است. موارد مستقل publication/availability و revision/correction همچنان باز هستند. این اصلاحیه فقط تقدم تصمیم‌های مصوب را روشن می‌کند؛ هیچ کد، ORM، schema، migration، دیتابیس یا داده‌ای تغییر نکرد و تستی اجرا نشد.


## 14. ممیزی قیود فیزیکی هویت جلالی و adapterها — 2026-11-19

**وضعیت: PARTIAL؛ هویت منطقی جلالی در DB enforce نشده است.** شواهد: `src/models/market.py`, `src/models/fx.py`, `src/ingestion/common/identity.py`, `src/ingestion/market/adapter.py`, `src/ingestion/fx/adapter.py`.

- MarketDaily قید یکتا را فقط روی `(company_id, trade_date)` دارد؛ ورودی‌های جلالی `trade_date=NULL` ذخیره می‌شوند. در SQLite، چند NULL در ستون کلید یکتا مجاز است؛ پس هویت مصوب `(company_id, jalali_year, jalali_month, jalali_day)` در DB enforce نمی‌شود.
- FXRate قید یکتا را فقط روی `(rate_date, currency_from, currency_to, rate_type)` دارد؛ ورودی جلالی `rate_date=NULL` دارد. هویت جلالی `(jy,jm,jd,currency_from,currency_to,rate_type)` در DB enforce نشده است.
- Lookup helperهای هر دو مسیر با همین اجزای جلالی `.one_or_none()` اجرا می‌کنند؛ اگر دادهٔ تکراری legacy وجود داشته باشد، lookup به‌جای reconcile کنترل‌شده می‌تواند MultipleResultsFound بدهد. در رقابت هم‌زمان نیز unique constraint فعلی از duplicateهای Jalali جلوگیری نمی‌کند.
- Market adapter خطاهای تاریخ/هویت را در `errors` می‌گذارد، اما service همچنان ردیف‌های parseشدهٔ معتبر را commit می‌کند؛ با قرارداد رد کل واحد مغایر است.
- FX adapter ردیف‌های دارای تاریخ خالی، مقدار خالی، تاریخ نامعتبر یا نرخ غیرقابل‌parse را بی‌صدا از DTO خروجی حذف می‌کند؛ `ingest_fx_rates` فقط DTOهای باقی‌مانده را می‌بیند، پس حتی failed count نیز این ورودی‌های حذف‌شده را بازتاب نمی‌دهد. سپس خطاهای اعتبارسنجی DTOها نیز به‌صورت partial skip انجام می‌شوند.
- مدل‌ها برای Jalali year/day قواعد تقویمی کامل (از جمله روز معتبر بر اساس ماه و سال کبیسه) enforce نمی‌کنند؛ کنترل‌های موجود صرفاً بازهٔ ماه 1..12 و روز 1..31 را می‌سنجند.

**نتیجه:** قرارداد منطقی identity، atomicity و diagnostics در سطح adapter/DB کامل نیست. پیش از migration باید duplicateهای فعلی بر اساس کلیدهای جلالی read-only شمارش و طبقه‌بندی شوند؛ هیچ merge/delete خودکار مجاز نیست. سپس طراحی باید قید یکتای Jalali و سازگاری legacy Gregorian را با توجه به SQLite و نسخهٔ migration مشخص کند. این گزارش مجوز اجرای migration یا اصلاح داده نیست.


## 15. پروتکل preflight خواندنی پیش از طراحی قید یکتای Jalali — 2026-11-19

**وضعیت: BLOCKED به دادهٔ محلی؛ queryها تعریف شده‌اند اما روی دیتابیس مالک اجرا نشده‌اند.** شواهد owner-provided ثبت‌شده در DB-AUD-010 §1 نسخهٔ SQLite برابر `3.45.3` را گزارش می‌کند؛ بنابراین نسخهٔ گزارش‌شده شناخته شده است. بااین‌حال، به‌علت URL نسبی برنامه (`sqlite:///./tehran_stock.db`) و مسیر hard-code شدهٔ اسکریپت ممیزی (`ROOT/tehran_stock.db`)، هنوز اثبات نشده این نسخه و شواهد ledger متعلق به همان فایل DB runtime است. تعداد duplicateها و رکوردهای ناقص نیز هنوز معلوم نیست.

پیش از هر migration، روی همان فایل SQLite که اپلیکیشن واقعاً باز می‌کند و با اتصال read-only، این موارد باید ثبت شوند:

```sql
PRAGMA database_list;
SELECT sqlite_version();
SELECT version, name, applied_at FROM schema_migrations ORDER BY version;

-- Duplicate Jalali identity candidates: MarketDaily
SELECT company_id, jalali_year, jalali_month, jalali_day,
       COUNT(*) AS row_count,
       GROUP_CONCAT(market_data_id) AS row_ids
FROM market_daily
WHERE jalali_year IS NOT NULL
  AND jalali_month IS NOT NULL
  AND jalali_day IS NOT NULL
GROUP BY company_id, jalali_year, jalali_month, jalali_day
HAVING COUNT(*) > 1;

-- Duplicate Jalali identity candidates: FXRate
SELECT jalali_year, jalali_month, jalali_day,
       currency_from, currency_to, rate_type,
       COUNT(*) AS row_count,
       GROUP_CONCAT(fx_rate_id) AS row_ids
FROM fx_rates
WHERE jalali_year IS NOT NULL
  AND jalali_month IS NOT NULL
  AND jalali_day IS NOT NULL
GROUP BY jalali_year, jalali_month, jalali_day,
         currency_from, currency_to, rate_type
HAVING COUNT(*) > 1;

-- Partial Jalali tuples: MarketDaily
SELECT market_data_id, company_id, trade_date,
       jalali_year, jalali_month, jalali_day
FROM market_daily
WHERE (jalali_year IS NOT NULL OR jalali_month IS NOT NULL OR jalali_day IS NOT NULL)
  AND (jalali_year IS NULL OR jalali_month IS NULL OR jalali_day IS NULL);

-- Partial Jalali tuples: FXRate
SELECT fx_rate_id, rate_date, jalali_year, jalali_month, jalali_day,
       currency_from, currency_to, rate_type
FROM fx_rates
WHERE (jalali_year IS NOT NULL OR jalali_month IS NOT NULL OR jalali_day IS NOT NULL)
  AND (jalali_year IS NULL OR jalali_month IS NULL OR jalali_day IS NULL);
```

همچنین باید تعداد/شناسهٔ رکوردهای Gregorian-only (تاریخ Gregorian موجود و هر سه جزء Jalali تهی)، رکوردهای دارای هر دو نمایش تاریخ، و رکوردهای فاقد هر دو نمایش جداگانه گزارش شوند. دامنهٔ سال/ماه/روز خارج از بازه نیز با query مستقل شمارش شود؛ اعتبار کامل تقویم جلالی، از جمله روز معتبر ماه و سال کبیسه، باید با validator مشترک پروژه و به‌صورت read-only ارزیابی شود، نه صرفاً با CHECKهای فعلی SQL.

خروجی preflight باید فقط شامل شمارش و شناسهٔ رکوردهای مسئله‌دار باشد؛ هیچ مقدار مالی لازم نیست افشا شود. اگر duplicate وجود داشت، migration متوقف می‌ماند تا مالک سیاست رفع تعارض را تعیین کند. هیچ merge، حذف، انتخاب خودکار «رکورد برنده»، تغییر ORM/schema یا migration از این پروتکل مجاز نمی‌شود. طراحی قید نهایی باید هم‌زمان Jalali و legacy Gregorian را پوشش دهد و با نسخهٔ SQLite گزارش‌شدهٔ `3.45.3` پس از تأیید تطابق فایل، و زنجیرهٔ migration تأییدشده سازگار باشد.

این بخش فقط پروتکل audit را تعریف می‌کند؛ queryها اجرا نشده‌اند، هیچ داده/کد/مدل/schema/migration تغییر نکرده و تستی اجرا نشده است.


### 15.1 Queryهای تکمیلی برای طبقه‌بندی تاریخ‌ها

برای تفکیک وضعیت تاریخ در هر جدول، queryهای زیر شمارش‌های mutually exclusive ارائه می‌کنند. این queryها جایگزین validator تقویم جلالی نیستند و فقط completeness/range ساده را می‌سنجند.

```sql
-- MarketDaily: Gregorian/Jalali representation inventory
SELECT
  CASE
    WHEN trade_date IS NOT NULL
     AND jalali_year IS NULL AND jalali_month IS NULL AND jalali_day IS NULL
      THEN 'GREGORIAN_ONLY'
    WHEN trade_date IS NOT NULL
     AND jalali_year IS NOT NULL AND jalali_month IS NOT NULL AND jalali_day IS NOT NULL
      THEN 'BOTH_COMPLETE'
    WHEN trade_date IS NULL
     AND jalali_year IS NOT NULL AND jalali_month IS NOT NULL AND jalali_day IS NOT NULL
      THEN 'JALALI_ONLY'
    WHEN trade_date IS NULL
     AND jalali_year IS NULL AND jalali_month IS NULL AND jalali_day IS NULL
      THEN 'NO_DATE'
    ELSE 'PARTIAL_OR_MIXED'
  END AS date_state,
  COUNT(*) AS row_count
FROM market_daily
GROUP BY date_state
ORDER BY date_state;

-- MarketDaily: simple Jalali component range anomalies
SELECT market_data_id, company_id, jalali_year, jalali_month, jalali_day
FROM market_daily
WHERE (jalali_year IS NOT NULL AND jalali_year <= 0)
   OR (jalali_month IS NOT NULL AND (jalali_month < 1 OR jalali_month > 12))
   OR (jalali_day IS NOT NULL AND (jalali_day < 1 OR jalali_day > 31));

-- FXRate: Gregorian/Jalali representation inventory
SELECT
  CASE
    WHEN rate_date IS NOT NULL
     AND jalali_year IS NULL AND jalali_month IS NULL AND jalali_day IS NULL
      THEN 'GREGORIAN_ONLY'
    WHEN rate_date IS NOT NULL
     AND jalali_year IS NOT NULL AND jalali_month IS NOT NULL AND jalali_day IS NOT NULL
      THEN 'BOTH_COMPLETE'
    WHEN rate_date IS NULL
     AND jalali_year IS NOT NULL AND jalali_month IS NOT NULL AND jalali_day IS NOT NULL
      THEN 'JALALI_ONLY'
    WHEN rate_date IS NULL
     AND jalali_year IS NULL AND jalali_month IS NULL AND jalali_day IS NULL
      THEN 'NO_DATE'
    ELSE 'PARTIAL_OR_MIXED'
  END AS date_state,
  COUNT(*) AS row_count
FROM fx_rates
GROUP BY date_state
ORDER BY date_state;

-- FXRate: simple Jalali component range anomalies
SELECT fx_rate_id, jalali_year, jalali_month, jalali_day
FROM fx_rates
WHERE (jalali_year IS NOT NULL AND jalali_year <= 0)
   OR (jalali_month IS NOT NULL AND (jalali_month < 1 OR jalali_month > 12))
   OR (jalali_day IS NOT NULL AND (jalali_day < 1 OR jalali_day > 31));
```

`PARTIAL_OR_MIXED` هر حالت ترکیبی ناقص را شامل می‌شود؛ برای هر ردیف این دسته، queryهای §15 برای نمایش شناسه و اجزای تاریخ استفاده شوند. مقدار سال فقط از نظر مثبت‌بودن بررسی شده است؛ دامنهٔ مجاز سال باید با قرارداد تقویم/دادهٔ پروژه تطبیق داده شود. هیچ‌یک از این queryها روز معتبر ماه یا leap-year جلالی را اثبات نمی‌کنند.

## 16. Current physical/source crosswalk — 2026-12-13

This addendum supersedes earlier source statements in this report that EXCHANGE_CENTER persistence and Jalali unique keys were absent from the implementation. It does not claim that every installed environment has the same schema.

- Clean Migration 10 / historical-v9 Migration 11 (market_fx_approval_scope_schema) rebuilds the FX tables with EXCHANGE_CENTER in the CheckConstraint, preflights duplicate/incomplete Jalali identities, adds unique partial Jalali indexes for MarketDaily and FXRate, and installs guards against incomplete Jalali tuples. Current models src/models/market.py and src/models/fx.py expose the same unique Jalali indexes and rate-type constraint.
- Owner-reported restore to historical-v9 v13 in Master Packet §9.59 is beyond historical Migration 11, so that one restored target's recorded lineage includes this schema change. The agent did not inspect the target database; other environments remain unverified until owner-run inventory.
- Current src/ingestion/market/adapter.py has a narrow allowlist for J-Date, Ticker, Close, Volume, No and Value; Open/High/Low/Final are ignored and the DTO sets those fields to NULL. This matches the approved V1 MarketDaily mapping. Market ingestion validates full Jalali components and rejects the whole batch on invalid/conflicting rows.
- Current src/ingestion/fx/adapter.py accepts only FREE_MARKET and EXCHANGE_CENTER, selects the sell column only, applies ×10 only for FREE_MARKET and preserves source/canonical values separately.
- A remaining API-scope mismatch exists: src/ingestion/service.py::ingest_fx_rates validates against VALID_FX_RATE_TYPES, which also includes OPERATIONAL, OFFICIAL, ESTIMATED and MANUAL_OPERATOR. The owner-approved V1 file/feed contract lists only FREE_MARKET and EXCHANGE_CENTER. Direct FxRateInput callers can therefore bypass the narrower XLSX adapter unless a Feed-profile boundary is enforced. No code change was made here.
- MarketDaily/FX physical Jalali uniqueness is now represented in source and Migration 10; the earlier 'no Jalali unique index' statement is historical. The exact installed schema and concurrent-session behavior still require owner-run target inventory/rehearsal.

**Status:** Task 009 / DB-DES-004 remains PARTIAL because Market/FX source publication/availability and revision/correction evidence, FREE_MARKET sample/profile, full Feed/caller crosswalk, and ShareCountHistory/CorporateAction input and provenance remain open. Static source/document review only; no tests, migration, SQLite/PRAGMA or database operation was run.


---

### Absorbed: DB_STD_005_AND_DB_AUD_001_MARKET_FX_EVIDENCE_REVIEW.md

> **HISTORICAL / SUPERSEDED — 2026-11-21:** PDF-path observations and plans in this document describe the retired implementation and do not define current support or acceptance. File inputs are Excel/CSV only. See database/reports/DB_CODAL_RETIRE_001_EXCEL_CSV_ONLY_RETIREMENT.md.

# DB-STD-005 / DB-AUD-001 — مرور شواهد ورودی‌های غیرصورت‌مالی و شکاف‌های ممیزی

**تاریخ:** 2026-11-15  
**وضعیت DB-STD-005:** PARTIAL — قرارداد معنایی Market/FX تثبیت شده است؛ Feed profile بازار و FREE_MARKET و تصمیم ورودی ShareCountHistory/CorporateAction هنوز کامل نیست.  
**وضعیت بخش Market/FX از DB-AUD-001:** PARTIAL — یافته‌های اولیهٔ مدل و مسیرهای ingestion در Master Packet ثبت شده‌اند؛ این سند آن‌ها را یکپارچه می‌کند و ادعای ممیزی تازهٔ کد ندارد.  
**مبنای این گزارش:** اسناد Markdown موجود در مخزن، به‌ویژه Master Working Packet، Architecture و DB-DES-004. هیچ فایل XLSX/CSV منبعی در این مرحله باز یا بررسی نشده است.

## 1. نتیجهٔ اجرایی

قرارداد دامنه‌ای ورودی‌های غیرصورت‌مالی اکنون به‌اندازه‌ای روشن است که بتوان مرزهای معنایی و قواعد پذیرش را تثبیت کرد؛ اما شواهد موجود برای تصویب schema واقعی فایل‌ها کافی نیست.

سه سطح باید از هم جدا بمانند:

1. **قرارداد دامنه‌ای مصوب:** چه نوع داده‌ای پذیرفته می‌شود و معنای هر فیلد چیست.
2. **پروفایل Feed/فایل:** نام و ترتیب ستون‌ها، قالب تاریخ/عدد، encoding، واحد و قواعد اعتبارسنجی هر منبع.
3. **قرارداد persistence و runtime:** کلید یکتا، provenance، revision، PIT و انتخاب نرخ.

سطح اول در تصمیم‌های ثبت‌شده و DB-DES-004 پوشش دارد. سطح دوم هنوز فاقد شواهد کافی است. سطح سوم در سطح منطقی تعریف شده، ولی با ORM و مصرف‌کنندگان موجود تطبیق کامل نشده است.

## 2. شواهد قابل اتکا از اسناد فعلی

### 2.1 MarketDaily

دامنهٔ بازار در Master Packet و DB-DES-004 شامل دادهٔ روزانهٔ زیر است:

- Open، High، Low، Close؛
- قیمت پایانی خام؛
- قیمت پایانی تعدیل‌شدهٔ گزارش‌شده توسط منبع؛
- حجم معاملات؛
- ارزش معاملات.

این موارد فهرست مفهومی فیلدها هستند، نه اثبات نام یا ترتیب ستون‌های یک CSV مشخص. قرارداد فعلی می‌گوید قیمت تعدیل‌شده ورودی مستقل منبع است؛ برنامه نباید آن را از قیمت خام یا CorporateAction بازسازی کند. واحد، مقیاس و basis هر فیلد باید از پروفایل منبع معلوم باشد و تبدیل خودکار برای دادهٔ بازار مجاز نیست.

**هویت منطقی مصوب:** شرکت + تاریخ جلالی معامله.

### 2.2 FXRate

تصمیم‌های ثبت‌شده در Master Packet و Architecture:

- فقط دو نوع `FREE_MARKET` و `EXCHANGE_CENTER`؛
- یک نرخ canonical برای هر روز جلالی و هر نوع؛
- بدون تفکیک خرید/فروش در مدل canonical؛ برای فایل مرکز مبادله، مالک صریحاً ستون **فروش (ریال)** را انتخاب کرده است؛ ستون خرید در `FXRate` ذخیره نمی‌شود؛
- `EXCHANGE_CENTER`: مقدار منبع ریال به‌ازای USD است و بدون تبدیل در واحد canonical ریال ذخیره می‌شود؛
- `FREE_MARKET`: مقدار منبع تومان به‌ازای USD است و برای canonical ریال در ۱۰ ضرب می‌شود؛
- تبدیل FREE_MARKET با Decimal و یک‌بار `ROUND_HALF_UP` انجام می‌شود؛
- مقدار و واحد اصلی منبع برای provenance حفظ می‌شود.

**هویت منطقی مصوب:** تاریخ جلالی + نوع نرخ.

کدهای پایدار نوع نرخ `EXCHANGE_CENTER` و `FREE_MARKET` هستند. نمونهٔ موجود `dollar-history.xlsx` به تأیید مالک متعلق به EXCHANGE_CENTER است؛ تاریخ/خرید/فروش در آن ثبت شده و واحد خرید و فروش ریال است. مالک ستون فروش را برای نرخ canonical انتخاب کرده است. فایل نمونهٔ FREE_MARKET در دسترس نیست؛ بنابراین قرارداد واحد آن (تومان ورودی، ریال canonical) تصویب شده، اما شکل واقعی فایل آن ممیزی نشده است. قالب اعشار و جداکنندهٔ هزارگان باید از Feed واقعی تأیید شوند.

### 2.3 ShareCountHistory و CorporateAction

این دو حوزه از MarketDaily جدا هستند. تعداد سهام یک مشاهدهٔ stock با تاریخ اثر/as-of و مبنای شمارش است. CorporateAction یک رویداد مستقل با تاریخ‌های اعلام/تصویب/اثر در صورت وجود است. هیچ‌کدام نباید از دیگری یا از قیمت/حجم استنتاج شوند.

در اسناد Markdown فعلی، نمونهٔ واقعی فایل ورودی یا feed برای این دو حوزه ثبت نشده است. بنابراین قرارداد دامنه‌ای DB-DES-004 قابل استفاده است، اما استاندارد فایل/منبع برای آن‌ها هنوز تعریف نشده است.

### 2.4 شواهد نامرتبط که نباید بیش‌تفسیر شوند

گزارش DB-AUD-002_REAL_EXCEL_TEMPORAL_AUDIT.md ساختار زمانی workbookهای مالی CODAL را بررسی می‌کند. این گزارش نشان می‌دهد یک worksheet مالی ممکن است چند جدول و چند معنای زمانی داشته باشد؛ اما مدرکی دربارهٔ schema فایل CSV بازار یا فایل نرخ ارز نیست. از آن نباید نام ستون، ترتیب ستون، واحد یا قالب فایل بازار/FX استخراج کرد.

## 3. ماتریس وضعیت استاندارد ورودی

| حوزه | قرارداد دامنه‌ای | هویت منطقی | الزامات پروفایل منبع که هنوز باید اثبات شوند |
|---|---|---|---|
| MarketDaily | OHLC، خام/تعدیل‌شده، حجم، ارزش | شرکت + تاریخ معاملهٔ جلالی | نام و ترتیب ستون‌ها؛ تاریخ؛ واحد و scale هر فیلد؛ nullable بودن هر فیلد؛ encoding/delimiter؛ منبع و revision |
| FXRate | دو نوع روزانه، Toman/USD و canonical Rial/USD | تاریخ جلالی + نوع نرخ | ستون تاریخ/نرخ/نوع؛ نحوهٔ تشخیص دو نوع؛ قالب عددی؛ واحد منبع؛ منبع و زمان انتشار |
| ShareCountHistory | تعداد سهام با تاریخ اثر و basis | شرکت + تاریخ اثر + basis | نام ستون تعداد؛ تعریف دقیق basis؛ تاریخ اثر در برابر تاریخ انتشار؛ واحد شمارش؛ revision |
| CorporateAction | رویداد مستقل با تاریخ‌های معنایی | شناسهٔ منبع یا هویت رویداد قابل اثبات | کد/نوع رویداد؛ شناسه پایدار؛ تاریخ‌های اعلام/تصویب/اثر؛ شرایط و واحدها؛ status/revision |

**تفسیر:** ستون‌های لازم برای هر Feed را نمی‌توان فقط از فهرست دامنه‌ای بالا تصویب کرد. حتی اگر یک CSV نمونه دارای نام‌هایی مانند date، open یا close باشد، تا زمانی که منبع، تقویم، واحد و معنای آن‌ها مستند نشود، mapping معتبر نیست.

## 4. قواعد پذیرش سطح دامنه که همین حالا قابل تثبیت‌اند

1. شرکت بازار باید قبل از ingestion به company_id پایدار resolve شود؛ ticker به‌تنهایی شناسهٔ canonical نیست.
2. تاریخ‌های ایرانی باید با تقویم جلالی و بدون حدس دربارهٔ تقویم فایل parse شوند.
3. برای MarketDaily، تاریخ معامله؛ برای ShareCountHistory، تاریخ اثر/as-of؛ و برای CorporateAction، تاریخ اثر رویداد باید از زمان انتشار/اعلام جدا باشد.
4. واحد، scale و basis هر ستون باید در پروفایل Feed مشخص باشد. نبود این اطلاعات به معنی رد/توقف ورودی است، نه حدس یا تبدیل.
5. همهٔ اعداد canonical با Decimal و یک‌بار ROUND_HALF_UP به SQLite INTEGER تبدیل می‌شوند؛ برای FX ابتدا ضرب در ۱۰ و سپس گردکردن انجام می‌شود.
6. صفر واقعی از NULL/مفقود جداست. interpolation، carry-forward یا پرکردن مقدار مفقود در ingestion مجاز نیست.
7. تکرار همان ورودی idempotent است. تعارض برای هویت منطقی واحد بدون قاعدهٔ revision یا تقدم منبع مصوب، رد می‌شود.
8. در صورت وجود چند منبع بازار، انتخاب منبع بر اساس ترتیب فایل یا آخرین ingestion ممنوع است؛ باید سیاست تقدم منبع تصویب شود.
9. publication/availability time منبع با ingestion time متفاوت است. نبود زمان منبع، استفادهٔ تاریخی PIT را ناممکن می‌کند.
10. CSV/XLSX قالب adapter هستند؛ فایل خام لازم نیست به‌عنوان دادهٔ canonical ذخیره شود.

## 5. یافته‌های ممیزی فعلی مدل و مسیرها — برگرفته از Master Packet

این بخش بازنویسی/تجمیع یافته‌های ثبت‌شده در بخش‌های 4.3 و 4.5 Master Working Packet است؛ بازبینی مستقیم کد در این مرحله انجام نشده است.

### 5.1 MarketDaily

- جدول ORM فعال: market_daily؛ مدل: MarketDaily.
- مسیر نوشتن ثبت‌شده: src/ingestion/market/ingestion.py::ingest_ohlc_csv.
- upsert ثبت‌شده از طریق find_market_daily_existing در src/ingestion/common/identity.py.
- مسیر خواندن ثبت‌شده: src/ingestion/market/queries.py.
- شرکت در مسیر فعلی با ticker جست‌وجو می‌شود.
- تاریخ ورودی CSV در اجزای Jalali ذخیره می‌شود و trade_date=None است.
- unique constraint گزارش‌شدهٔ فعلی (company_id, trade_date) است؛ چون trade_date در مسیر جلالی NULL می‌ماند، این قید به‌تنهایی یکتایی روزانهٔ جلالی را تضمین نمی‌کند.
- نیاز به بررسی unique constraint مبتنی بر Jalali components و رفتار upsert در برابر آن ثبت شده است.

**ریسک:** یکتایی منطقی قرارداد DB-DES-004 و یکتایی فیزیکی گزارش‌شده در ممیزی فعلی هنوز هم‌راستا اثبات نشده‌اند.

### 5.2 FXRate

- جدول ORM فعال: fx_rates؛ مدل: FXRate.
- مسیر نوشتن ثبت‌شده: src/ingestion/service.py::ingest_fx_rates و facade در src/ingestion/fx/ingestion.py.
- upsert ثبت‌شده از طریق find_fx_existing.
- تاریخ جلالی به‌صورت سه جزء ذخیره می‌شود و rate_date=None است.
- unique constraint گزارش‌شدهٔ فعلی (rate_date, currency_from, currency_to, rate_type) است؛ در نتیجه وقتی rate_date NULL است، این قید لزوماً یکتایی منطقی روز/نوع را تضمین نمی‌کند.
- مسیرهای خواندن FX هنوز در ممیزی قبلی کامل فهرست نشده‌اند.

**ریسک:** باید کلید یکتا و upsert بر پایهٔ اجزای جلالی و rate_type با یکدیگر و با داده‌های موجود تطبیق داده شوند.

### 5.3 ShareCountHistory و CorporateAction

- جدول‌های ORM فعال: share_count_history و corporate_actions.
- ممیزی قبلی writer فعال در مسیرهای ingestion بررسی‌شده پیدا نکرده است.
- مدل‌ها هنوز از SQL Date استفاده می‌کنند؛ معنا و مهاجرت تاریخ‌ها باید با قرارداد Jalali و تفکیک effective date از publication time تطبیق داده شود.
- مصرف‌کنندگان downstream به‌طور کامل فهرست نشده‌اند.
- Master Packet یک مصرف‌کنندهٔ forecast را ثبت می‌کند که تاریخ‌های ShareCountHistory و CorporateAction را با normalize_datetime(cutoff).date() مقایسه می‌کند؛ این مسیر نیازمند تطبیق با قرارداد تقویم و PIT است.

**ریسک:** وجود جدول، به‌تنهایی وجود مسیر ingestion معتبر یا سازگاری مصرف‌کننده را اثبات نمی‌کند.

### 5.4 Migration و تست

- migration شمارهٔ ۵ سه جزء Jalali را به market_daily اضافه می‌کند.
- migration شمارهٔ ۶ سه جزء Jalali را به fx_rates اضافه می‌کند.
- تست‌های Market/FX و Jalali در tree گزارش شده‌اند، اما ماتریس پوشش و انطباق آن‌ها با قرارداد جدید در گزارش فعلی اثبات نشده است.
- تست‌های migration موجود در SQLite in-memory به‌تنهایی وضعیت نصب‌های واقعی یا داده‌های legacy را اثبات نمی‌کنند.
- هیچ migration یا تستی در این بررسی اجرا نشده است.

## 6. شواهد لازم برای تکمیل DB-STD-005

برای هر Feed باید یک نمونهٔ واقعی و قابل انتساب به منبع در اختیار ممیزی قرار گیرد؛ حداقل:

### Market CSV
- یک فایل نمونهٔ واقعی و نام/نسخهٔ منبع آن؛
- header دقیق و چند ردیف دادهٔ نماینده، شامل مقادیر خالی/صفر در صورت وجود؛
- تعریف واحد و scale برای OHLC، close خام/تعدیل‌شده، volume و value؛
- تقویم و قالب دقیق تاریخ؛
- timezone/زمان انتشار یا توضیح صریح اینکه منبع چنین زمانی ارائه نمی‌کند؛
- تعریف رفتار فایل تکراری و اصلاحیهٔ منبع.

### FX input
- یک نمونه برای هر یک از FREE_MARKET و EXCHANGE_CENTER؛
- تعریف صریح اینکه نوع نرخ در ستون است یا از منبع/فایل مشخص می‌شود؛
- قالب عددی و واحد Toman/USD؛
- تاریخ جلالی و زمان انتشار/دسترس‌پذیری؛
- رفتار اصلاحیه و duplicate.

### Share count و CorporateAction
- نمونهٔ منبع واقعی یا تصریح اینکه در V1 فعلاً ورودی دستی/منبع دیگری دارند؛
- تعریف تاریخ اثر در برابر تاریخ انتشار؛
- مبنای شمارش سهم؛
- شناسهٔ رویداد، نوع رویداد و تاریخ‌های آن در صورت وجود.

بدون این شواهد، نباید نام ستون، نوع دادهٔ ورودی، required/optional بودن فیلدها یا source priority را نهایی کرد.

## 7. اقدامات بعدی و معیار بستن

| اقدام | خروجی مورد انتظار | وضعیت |
|---|---|---|
| دریافت نمونهٔ واقعی Market CSV و مشخصات منبع | Feed profile بازار با header، تاریخ، واحد و validation | BLOCKED — نمونه/مشخصات در اسناد فعلی موجود نیست |
| دریافت نمونهٔ FX برای هر دو نوع | Feed profile FX و mapping قطعی نوع نرخ | BLOCKED — نمونه/مشخصات در اسناد فعلی موجود نیست |
| تعیین منبع و قالب ShareCount/CorporateAction | تصمیم ورودی V1 و معنای تاریخ‌ها | OPEN |
| تطبیق کلید یکتا و upsert Market/FX | تصمیم سازگار با Jalali components و دادهٔ legacy | OPEN — نیازمند ممیزی کد/schema |
| فهرست‌کردن readerها و writerهای Share/Action و FX | call-site map کامل | OPEN |
| تطبیق consumerهای Share/Action با Jalali/PIT | قرارداد cutoff و تاریخ معتبر | OPEN |
| بررسی migrationهای 5 و 6 و داده‌های موجود | طرح migration امن و گزارش موارد مبهم | OPEN |

**نتیجه DB-STD-005:** PARTIAL. قرارداد دامنه و قواعد عمومی پذیرش روشن است، ولی استاندارد فایل واقعی قابل تصویب نیست تا نمونه‌های واقعی و مشخصات منبع فراهم شوند.

**نتیجه بخش Market/FX از DB-AUD-001:** PARTIAL. دو شکاف روشن در unique constraintهای فعلی MarketDaily و FXRate و چند شکاف در مسیرهای Share/CorporateAction ثبت شده‌اند. این گزارش جایگزین ممیزی مستقیم کد و schema نیست.

هیچ XLSX/CSV منبعی بازبینی نشد. هیچ کد، ORM، schema، migration، داده یا تستی تغییر نکرد و هیچ تستی اجرا نشد.


## 8. تکمیل ممیزی مستقیم کد — 2026-11-15

**دامنهٔ بررسی مستقیم:** مدل‌های ORM و مسیرهای فعال زیر در شاخهٔ جاری خوانده شدند:
- `src/models/market.py`, `src/models/fx.py`, `src/models/share_action.py`
- `src/ingestion/market/adapter.py`, `src/ingestion/market/ingestion.py`, `src/ingestion/market/queries.py`
- `src/ingestion/fx/adapter.py`, `src/ingestion/fx/ingestion.py`, بخش `ingest_fx_rates` در `src/ingestion/service.py`
- `src/ingestion/common/identity.py`, `src/ingestion/common/validation.py`, `src/ingestion/common/parsing.py`
- `src/forecast/queries.py::load_share_history`

این مرور، کدهای فوق را مستقیماً بررسی می‌کند؛ اما هنوز inventory همهٔ migrationها، همهٔ call-siteها، queryهای FX و تمام تست‌ها نیست. هیچ تستی اجرا نشد.

### 8.1 یافته‌های قطعی مدل‌ها و قیود

| دامنه | وضعیت فعلی مشاهده‌شده | مغایرت/ریسک نسبت به قرارداد |
|---|---|---|
| MarketDaily | `trade_date` nullable؛ سه جزء Jalali nullable؛ unique فقط روی `(company_id, trade_date)` | برای رکوردهای Jalali با trade_date=NULL یکتایی روز/شرکت enforce نمی‌شود؛ اجزای تاریخ نیز constraint کامل/اجباری ندارند |
| MarketDaily numeric | قیمت‌ها و value از نوع Numeric؛ volume و trade_count از نوع Integer | با قرارداد persistence عددی INTEGER برای همهٔ ورودی‌های عددی هم‌راستا نیست |
| FXRate | `rate_date` nullable؛ Jalali components nullable؛ unique روی `(rate_date,currency_from,currency_to,rate_type)` | برای نرخ‌های Jalali با rate_date=NULL یکتایی روز/نوع/جفت ارز enforce نمی‌شود |
| FXRate rate types | CheckConstraint شامل FREE_MARKET و چهار نوع قدیمی دیگر است | EXCHANGE_CENTER در constraint مدل وجود ندارد و انواع خارج از قرارداد V1 هنوز مجازند |
| FXRate numeric/provenance | `rate` از نوع Numeric؛ فقط source label ذخیره می‌شود | INTEGER canonical و نگهداری مقدار/واحد Toman منبع و publication/availability metadata در مدل دیده نمی‌شود |
| ShareCountHistory | effective_date از نوع SQL Date؛ unique روی company_id/effective_date؛ shares_outstanding Integer و capital Numeric | تقویم/معنای تاریخ با قرارداد Jalali تطبیق ندارد؛ basis شمارش در هویت/مدل نیست؛ provenance و publication time موجود نیست |
| CorporateAction | announcement_date/effective_date از نوع SQL Date؛ unique روی company_id/effective_date/action_type | شناسهٔ پایدار منبع، approval date، revision/status و publication/availability metadata در مدل دیده نمی‌شود؛ دو رویداد هم‌نوع در یک تاریخ ممکن است به‌اشتباه یکی فرض شوند |

### 8.2 Market adapter و writer

1. `load_ohlc_csv_rows` فقط وجود ستون تاریخ و ticker را الزامی می‌کند؛ واحد، scale و basis ستون‌های عددی در adapter احراز نمی‌شود.
2. ستون تعدیل‌شدهٔ منبع با aliasهایی مانند `final`/`adjclose` خوانده می‌شود؛ اگر مقدار آن خالی باشد، adapter مقدار `close` را به‌عنوان `adjusted_close` کپی می‌کند. این fallback، دو ورودی مستقل را مخلوط می‌کند و با قرارداد منبع‌محور adjusted close ناسازگار است.
3. `to_int` مقدار Decimal را با `int(...)` تبدیل می‌کند؛ بخش اعشاری truncate می‌شود، نه اینکه ROUND_HALF_UP مصوب اعمال شود.
4. writer شرکت را با ticker جست‌وجو می‌کند و در رکورد موجود، تمام مقادیر و source را بی‌قیدوشرط overwrite می‌کند. منبع متفاوت، revision، publication time و conflict بررسی نمی‌شوند؛ این رفتار last-write-wins است.
5. فایل دارای خطاهای ردیفی می‌تواند با رکوردهای معتبر دیگر commit شود؛ بنابراین writer فعلی برای یک batch mixed-validity رفتار all-or-nothing ندارد.
6. writer یک IngestionRun را STARTED می‌کند و در exception rollback کرده و یک FAILED run تازه ثبت می‌کند؛ این الگو از باقی‌ماندن canonical writes در exception جلوگیری می‌کند، اما خطاهای ردیفیِ جمع‌آوری‌شده مانع commit بقیهٔ ردیف‌ها نیستند.

### 8.3 FX adapter و writer

1. adapter فعلی ورودی XLSX دو ستونی (تاریخ و نرخ) است؛ این با قرارداد سطح دامنه‌ای CSV/XLSX قابل‌تعویض تعارض ندارد، اما Feed profile واقعی هنوز اثبات نشده است.
2. `rates_in_toman=True` مقدار نرخ را در adapter در ۱۰ ضرب می‌کند؛ DTO فقط `rate` canonical را حمل می‌کند و مقدار خام Toman/واحد آن را جداگانه حفظ نمی‌کند. بنابراین provenance تبدیل طبق قرارداد جدید کامل نیست.
3. FX DTO و adapter فقط rate_type را از whitelist فعلی می‌پذیرند؛ whitelist فعلی FREE_MARKET، OPERATIONAL، OFFICIAL، ESTIMATED و MANUAL_OPERATOR است و EXCHANGE_CENTER را نمی‌پذیرد. این با دو نوع مصوب V1 وارونه/ناسازگار است.
4. writer برای Jalali components یا Gregorian rate_date هویت می‌سازد، اما تاریخ Gregorian را برای Jalali row NULL می‌گذارد؛ این با unique constraint فعلی مشکل بند 5.2 را ایجاد می‌کند.
5. در صورت یافتن رکورد موجود، rate و source بدون بررسی مقدار متعارض، منبع یا revision overwrite می‌شوند؛ رفتار last-write-wins است.
6. آیتم‌های نامعتبر به failed count افزوده می‌شوند، ولی سایر آیتم‌ها commit می‌شوند؛ batch all-or-nothing نیست.
7. FXConversionRule model نیز rate_typeهای قدیمی را در CheckConstraint مجاز می‌داند و EXCHANGE_CENTER را در فهرست ندارد.
8. زمان انتشار/دسترس‌پذیری منبع و مقدار خام Toman در مدل/DTO بررسی‌شده مشاهده نشد.

### 8.4 Share / CorporateAction و مصرف‌کننده

1. در مدل‌های بررسی‌شده، ShareCountHistory و CorporateAction تعریف شده‌اند؛ در مسیرهای ingestion بررسی‌شده writer فعال برای آن‌ها مشاهده نشد. این نتیجه محدود به مسیرهای بررسی‌شده است و ادعای نبود writer در کل repository نیست.
2. `load_share_history` در `src/forecast/queries.py` تاریخ cutoff را با `normalize_datetime(cutoff).date()` به Gregorian date تبدیل می‌کند و با `effective_date` و `announcement_date` مقایسه می‌کند.
3. فیلتر CorporateAction از `coalesce(announcement_date, cutoff_date) <= cutoff_date` استفاده می‌کند؛ وقتی announcement_date NULL است، شرط عملاً آن رویداد را صرفاً بر اساس effective_date عبور می‌دهد. این رفتار با قاعدهٔ PIT قرارداد DB-DES-004 که زمان انتشار/دسترس‌پذیری نامعلوم را برای historical PIT غیرواجد شرایط می‌داند، سازگار نیست.
4. این consumer هنوز بر SQL Date تکیه دارد؛ تا تعیین طرح تاریخ Jalali و publication-time، تبدیل یا مهاجرت دادهٔ موجود نباید حدس زده شود.

### 8.5 شکاف‌های اولویت‌دار برای طراحی/اصلاح بعدی

| اولویت | شکاف | تصمیم/کار لازم |
|---|---|---|
| P0 | کلید یکتای Jalali در MarketDaily و FXRate | طراحی constraint/index و تطبیق با NULLها و legacy rows در DB-MIG-001؛ پیش از آن upsert قابل اتکا نیست |
| P0 | overwrite تعارض در Market و FX | قرارداد revision/source precedence و conflict handling؛ ممنوعیت last-write-wins |
| P0 | FX type catalog ناسازگار | هم‌راستاسازی constraint، validator، DTO و adapter با FREE_MARKET و EXCHANGE_CENTER |
| P0 | adjusted_close fallback به close | حذف fallback معنایی؛ NULL مستقل بماند مگر منبع adjusted close داده باشد |
| P1 | عددهای Numeric و truncation | پیاده‌سازی INTEGER + Decimal + ROUND_HALF_UP در مرز persistence و طرح migration |
| P1 | نبود provenance منبع FX و publication time | DTO/model contract برای source amount/unit و availability time |
| P1 | Share/Action تاریخ Gregorian و نبود PIT metadata | تعیین ورودی/تقویم/زمان انتشار و سپس طراحی migration و consumer |
| P1 | batch partial commit در Market/FX | هماهنگی transaction boundary و atomicity در DB-DES-005 |
| P2 | coverage کامل readerها/writerها/migrations/tests | ادامهٔ inventory repository و مقایسهٔ schema migration با ORM |

**نتیجهٔ به‌روزشدهٔ بخش Market/FX از DB-AUD-001:** PARTIAL. این گزارش اکنون یافته‌های مستقیم مدل‌ها و مسیرهای فوق را ثبت می‌کند؛ inventory کامل migrationها، همهٔ call-siteها، queryهای FX، schema واقعی DB و تست‌ها هنوز انجام نشده است.

**نتیجه DB-STD-005:** PARTIAL/BLOCKED در سطح Feed profile باقی می‌ماند؛ کد فعلی adapterها، نمونهٔ واقعی feed یا سند منبع محسوب نمی‌شود و header/واحد/scale را برای منبع ناشناخته تصویب نمی‌کند.

هیچ فایل XLSX/CSV منبعی بازبینی نشد. هیچ کد، ORM، schema، migration یا داده‌ای تغییر نکرد و هیچ تستی اجرا نشد.


## 9. ممیزی مستقیم Migration Runner و مرزهای تراکنش — 2026-11-15

**دامنهٔ بررسی مستقیم:** `src/migrations/runner.py`، `src/core/database.py`، `src/models/audit.py`، `src/ingestion/common/run_tracker.py`، `src/ingestion/codal/ingestion.py`، `src/ingestion/codal/pipeline.py`، مسیرهای CODAL و FX در `src/ingestion/service.py` و `src/ingestion/market/ingestion.py` خوانده شدند. این بررسی، inventory کامل تمام 128 فایل Python یا تمام callerهای Session نیست؛ فقط call-siteهای صریحاً بررسی‌شده در زیر مبنای نتیجه‌اند. هیچ migration یا تستی اجرا نشد.

### 9.1 Migration Runner — نسخه‌های 1 تا 8

Migrationها به‌صورت توابع Python در یک فایل `src/migrations/runner.py` تعریف شده‌اند؛ فایل مستقل migration برای هر نسخه در tree جاری دیده نشد. فهرست اجرایی:

| Version | Name | رفتار مشاهده‌شده |
|---|---|---|
| 1 | `baseline_schema` | `Base.metadata.create_all(bind=engine)` |
| 2 | `mapping_and_derived_schema` | چند `ALTER TABLE` از طریق helperهای جداگانه و سپس `create_all` برای چهار جدول |
| 3 | `normalized_fact_multi_source_provenance` | `create_all` برای جدول provenance |
| 4 | `one_current_report_version` | بررسی duplicate در connection و سپس ساخت partial unique index در `engine.begin()` |
| 5 | `market_daily_jalali_components` | افزودن سه ستون Jalali به‌صورت additive |
| 6 | `fx_rates_jalali_components` | افزودن سه ستون Jalali به‌صورت additive |
| 7 | `forecast_version_repository` | ساخت دو جدول legacy forecast |
| 8 | `remove_forecast_output_persistence` | حذف دو جدول forecast با `DROP TABLE IF EXISTS` |

**یافته‌های تراکنشی مهم:**

1. `MigrationRunner.upgrade()` هر migration را اجرا می‌کند و پس از بازگشت تابع `apply`، رکورد `schema_migrations` را در یک `engine.begin()` جداگانه درج می‌کند. بنابراین تغییر schema و ثبت شمارهٔ migration یک تراکنش واحد نیستند. اگر DDL موفق شود ولی درج version marker شکست بخورد، اجرای بعدی ممکن است migration را دوباره اجرا کند؛ idempotency برخی عملیات این خطر را کاهش می‌دهد، اما atomicity کلی را تضمین نمی‌کند.
2. Migration 2 چند عملیات مستقل دارد: هر `_add_column_if_missing` در تراکنش جداگانه اجرا می‌شود و سپس `create_all` انجام می‌شود. شکست میانی می‌تواند schema نیمه‌اعمال‌شده باقی بگذارد، درحالی‌که version هنوز ثبت نشده است.
3. Migration 4 بررسی duplicate را خارج از تراکنش ساخت index انجام می‌دهد. این جدایی، فاصله‌ای میان precondition check و enforce شدن قید ایجاد می‌کند.
4. Migration 1 و برخی `create_all`ها در سطح فراخوانی `engine.begin()` واحد با درج version marker قرار ندارند.
5. Migration 8 حذف جدول انجام می‌دهد؛ این تغییر از نظر داده برگشت‌پذیر نیست مگر backup/restore یا بازسازی داده از منبع موجود باشد. وجود آن در تاریخچه، نیاز به backup/rollback strategy پیش از اجرای محیط واقعی را برجسته می‌کند.
6. Runner نسخه‌ها را به‌ترتیب اجرا می‌کند و در پایان شمارهٔ آخر را برمی‌گرداند؛ اما سازوکار ثبت checksum، قفل اجرای هم‌زمان migration، downgrade یا rollback عملیاتی در فایل بررسی‌شده مشاهده نشد. نبود آن‌ها در این فایل به‌تنهایی اثبات نبود در کل سامانه نیست.

### 9.2 Session و IngestionRun

- `SessionLocal` با `autocommit=False` و `autoflush=False` ساخته شده است؛ در فایل `src/core/database.py` وابستگی/مدیریت چرخهٔ عمر Session یا context manager مخصوص ingestion دیده نشد.
- مدل `IngestionRun` فقط `source`، زمان شروع/پایان، status، شمارنده‌های found/inserted/updated/failed و `error_log` را دارد. fingerprint منبع، source revision، adapter/profile/standard version، شمارندهٔ unchanged/out_of_scope/rejected و ساختار خطا در مدل مشاهده نشد.
- `start_run()` در `run_tracker.py` فقط add و flush می‌کند و commit نمی‌کند؛ `complete_run()` فقط فیلدها را تغییر می‌دهد و commit نمی‌کند؛ اما `fail_run()` خودش commit می‌کند. این APIها مرز تراکنش یکنواختی ندارند.
- مقدار `finished_at` در برخی مسیرها با `datetime.utcnow()` و در مسیرهای دیگر با UTC-aware سپس حذف timezone ساخته می‌شود؛ قرارداد زمانی و convention باید یکسان شود.

### 9.3 Call-siteهای تراکنش که مستقیماً مشاهده شدند

| مسیر | رفتار مشاهده‌شده | مغایرت با DB-DES-005 |
|---|---|---|
| `service.py::ingest_codal_report` | STARTED با flush؛ ساخت Report/ReportVersion/Facts؛ COMPL​ETED و canonical writes با یک commit؛ در exception rollback و سپس FAILED در commit جداگانه | الگوی کلی به atomicity نزدیک است؛ اما Run شروع‌شده در rollback از بین می‌رود و به‌جای update همان Run، رکورد FAILED جدید ساخته می‌شود. مسیر idempotent موجود بر اساس tracking ID و publication datetime، payload را مقایسه نمی‌کند و در صورت یافتن نسخه، شمارنده را در `records_updated` ثبت می‌کند |
| `service.py::ingest_fx_rates` | STARTED با flush؛ ردیف‌های نامعتبر فقط به شمارنده اضافه و از حلقه عبور می‌کنند؛ ردیف‌های معتبر upsert می‌شوند؛ در پایان COM​PLETED با commit؛ exception باعث rollback و درج FAILED جداگانه می‌شود | batch دارای ردیف نامعتبر همچنان با status=COMPLETED و بخشی از داده commit می‌شود؛ برخلاف رد کامل Ingestion Unit. تعارض موجود نیز overwrite می‌شود |
| `market/ingestion.py::ingest_ohlc_csv` | STARTED با flush؛ خطاهای parse/validation/company به شمارنده افزوده و ادامه می‌یابد؛ رکوردهای موجود overwrite می‌شوند؛ در پایان COMPLETED و داده با هم commit می‌شوند؛ exception rollback و FAILED جدید | پذیرش جزئی در حضور خطای ردیف؛ overwrite بدون revision/conflict؛ خطای empty/invalid CSV نیز FAILED را commit می‌کند ولی `records_failed=0` ثبت می‌شود |
| `codal/ingestion.py::ingest_codal_pdf` و `codal/pipeline.py` | در خطای acquisition/extraction/validation، rollback و سپس درج FAILED و commit؛ مسیر PDF legacy است | audit شکست مستقل است، اما مسیر جاری V1 نیست و نباید مبنای قرارداد Excel تلقی شود |

**نتیجه:** مسیر CODAL service از نظر یک commit برای Report/Version/Facts و FAILED audit جداگانه، به الگوی منطقی نزدیک‌تر است؛ اما lifecycle و idempotency آن کامل نیست. مسیرهای FX و Market صریحاً پذیرش جزئی و overwrite دارند و با DB-DES-005 ناسازگارند. این ناسازگاری‌ها فعلاً یافتهٔ ممیزی‌اند، نه مجوز اصلاح خودکار کد.

### 9.4 شکاف‌های مهم برای بستن ممیزی

1. تکمیل inventory تمام callerهای Session و همهٔ `commit()`/`rollback()` در کل `src/`، به‌ویژه seed، scripts، forecast و سایر سرویس‌های مصرف‌کننده.
2. تطبیق تمام مدل‌ها و ORM metadata با migration history و schema واقعی دیتابیس‌های موجود؛ این مرحله به دسترسی و snapshot از DB واقعی نیاز دارد و با خواندن کد جایگزین نمی‌شود.
3. تعیین راهبرد atomicity برای خود migrationها: transaction-per-migration شامل DDL و version marker در حد پشتیبانی SQLite، قفل اجرای هم‌زمان، تشخیص migration نیمه‌اعمال‌شده و backup/restore.
4. بازطراحی IngestionRun و tracker برای lifecycle واحد STARTED→COMPLETED/FAILED، حفظ audit شکست بدون partial canonical writes و ثبت metadata لازم.
5. حذف row-level partial acceptance در Market/FX و پیاده‌سازی duplicate/conflict/revision مطابق DB-DES-005.
6. بررسی تست‌های موجود به‌صورت ایستا و تدوین ماتریس تست؛ تست‌ها اجرا نشدند.

**وضعیت DB-AUD-001:** PARTIAL. Migration runner نسخه‌های 1–8 و چند مرز تراکنش مهم مستقیماً بررسی شدند؛ اما inventory کامل call-siteها، schema واقعی پایگاه‌های موجود، تمام readerها و تست‌ها هنوز بسته نشده‌اند. هیچ XLSX/CSV منبعی بررسی نشد. هیچ کد، ORM، schema، migration یا داده‌ای تغییر نکرد و هیچ تستی اجرا نشد.


## 10. مرور ایستای call-siteهای تکمیلی و تست‌های موجود — 2026-11-15

### 10.1 Session lifecycle و write entry points تکمیلی

- `src/scripts/seed_data.py` تنها مصرف مستقیم `SessionLocal` در فایل‌های اجرایی تکمیلیِ این مرحله بود: یک Session می‌سازد، صنایع و Metricهای پایه را با check-before-insert اضافه می‌کند، در پایان یک `commit()` دارد، در exception یک `rollback()` انجام می‌دهد و در `finally` می‌بندد. این الگو برای seed یک batch واحد است، اما مدیریت خطا exception را پس از rollback جذب و فقط چاپ می‌کند؛ بنابراین caller ممکن است از شکست seed با exit status موفق مطلع نشود.
- `src/scripts/init_db.py` از نظر call-site صریح commit/rollback ندارد؛ migration را از مسیر runner انجام می‌دهد.
- `src/scripts/migrate_db.py` صرفاً `MigrationRunner.upgrade()` را فراخوانی می‌کند و transaction دیگری در خود script ندارد.
- در فایل‌های `forecast/queries.py`، readهای مستقیم با `session.execute()` برای queryهای history/share/action مشاهده شدند؛ این مسیرها read-only هستند و transaction write در آن‌ها مشاهده نشد. وجود read call-siteهای دیگر در تمام forecast/market/valuation و سایر 128 فایل هنوز به‌صورت exhaustively خط‌به‌خط بسته نشده است.
- فایل‌های `src/ingestion/fx/ingestion.py` و `src/ingestion/market/queries.py` در بررسی صریح این مرحله commit/rollback نداشتند؛ writer FX در `src/ingestion/service.py` و writer Market در `src/ingestion/market/ingestion.py` قرار دارند.
- helperهای `src/ingestion/common/idempotency.py` و `identity.py` در نسخه‌های بررسی‌شده transaction boundary ندارند؛ identity helpers queryهای موجود را پیدا می‌کنند و خودشان commit نمی‌کنند.

### 10.2 شواهد تستیِ ناسازگار با قرارداد جدید

تست‌ها اجرا نشدند؛ فقط source آن‌ها خوانده شد.

| تست/فایل | رفتاری که تست فعلی تثبیت می‌کند | ارزیابی در برابر DB-DES-005 |
|---|---|---|
| `test_ingestion_fx.py::test_fx_idempotent_upsert_jalali` | ارسال دوبارهٔ همان هویت با نرخ متفاوت باید رکورد قبلی را overwrite کند و `records_updated=1` شود | این رفتار last-write-wins است و با duplicate/conflict و immutable revision ناسازگار است |
| `test_ingestion_fx.py::test_invalid_rate_type_and_non_positive_rate_fail_explicitly` | از چهار ردیف، سه ردیف نامعتبر می‌شوند اما یک ردیف معتبر commit می‌شود؛ status همچنان COMPLETED است | صریحاً partial acceptance را به‌عنوان رفتار مورد انتظار تثبیت می‌کند؛ باید در بازطراحی تست به رد کل batch تبدیل شود |
| `test_ingestion_ohlc.py::test_ingest_ohlc_idempotent` | اجرای دوبارهٔ همان CSV رکوردها را update می‌کند؛ تعداد ردیف ثابت می‌ماند | idempotency با overwrite پیاده شده، نه unchanged/no-op برای payload یکسان و conflict برای payload متفاوت |
| `test_codal_extraction.py` | acquisition/extraction failure بدون Report/RawFinancialFact را می‌سنجد؛ نسخهٔ دوم با publication date متفاوت، ReportVersion جدید می‌سازد | پوشش PDF legacy است؛ fingerprint/replay یک source revision یکسان با payload متفاوت، atomicity چند fact در failure میانی و حفظ همان Run در FAILED را کامل نمی‌آزماید |
| `test_stage1_database_integrity.py` | migration از صفر به نسخهٔ 8 و اجرای مجدد بدون تغییر نسخه را بررسی می‌کند؛ Migration 8 جدول‌های legacy forecast را حذف می‌کند و برخی داده‌های دیگر را حفظ می‌کند | happy-path/idempotent upgrade را پوشش می‌دهد؛ crash بین DDL و version marker، migration نیمه‌اعمال‌شده، اجرای هم‌زمان و recovery/backup آزموده نشده‌اند |
| `test_stage1_database_architecture.py` | ساخت دادهٔ normalized و روابط provenance را با commit مستقیم در تست انجام می‌دهد | تست integrity دامنه‌ای است، نه آزمون transaction boundary سرویس ingestion |

**نتیجهٔ تستی:** بخشی از تست‌های فعلی نه‌فقط فاقد پوشش قرارداد جدیدند، بلکه رفتارهای قدیمیِ partial acceptance و overwrite را به‌عنوان انتظار صحیح ثبت کرده‌اند. این تست‌ها هنگام اجرای مرحلهٔ implementation باید بازنویسی شوند؛ در این مرحله هیچ تستی تغییر یا اجرا نشد.

### 10.3 ماتریس مغایرت اجراییِ فعلی با DB-DES-005

| الزام قرارداد | وضعیت مشاهده‌شده | اولویت پیگیری |
|---|---|---|
| یک Ingestion Unit اتمیک؛ hard error کل batch را رد کند | Market و FX ردیف‌های نامعتبر را کنار می‌گذارند و بقیه را commit می‌کنند | بحرانی |
| identical identity + identical payload = no-op | Market/FX در اجرای مجدد شمارندهٔ updated دارند؛ FX تست مقدار را overwrite می‌کند | بحرانی |
| identical identity + different payload = conflict؛ بدون overwrite | Market/FX مقدار موجود را بازنویسی می‌کنند | بحرانی |
| audit STARTED/COMPLETED/FAILED برای همان Run | مسیرهای اصلی در rollback رکورد STARTED را از دست می‌دهند و FAILED جدید می‌سازند؛ tracker نیز fail_run را جداگانه commit می‌کند | بالا |
| audit metadata شامل source fingerprint/revision و standard/adapter version | مدل فعلی این فیلدها را ندارد | بالا |
| شمارنده‌های دقیق inserted/updated/unchanged/rejected/out_of_scope | مدل فعلی فقط found/inserted/updated/failed دارد؛ معنای updated در CODAL نیز برای replay به‌کار رفته است | متوسط |
| migration و version marker با recovery امن | migration runner این دو را در تراکنش واحد تضمین نمی‌کند؛ crash recovery و concurrency coverage وجود ندارد | بالا |
| caller واحد مالک transaction باشد | writerها خودشان commit/rollback می‌کنند؛ helperهای audit مرز یکنواخت ندارند | بالا |
| تست‌های failure injection، rollback و retry | در تست‌های بررسی‌شده پوشش کافی مشاهده نشد؛ تست‌ها اجرا نشده‌اند | بالا |

### 10.4 حدود نتیجه‌گیری و موارد باز

این مرحله یک مرور هدفمند از فایل‌های اجرایی و تست‌های مرتبط با DB/ingestion بود، نه ادعای اثبات نبود هر commit یا query در کل مخزن. GitHub tree شامل 128 فایل Python در `src/` است؛ همهٔ آن‌ها از نظر تمام read/write call-siteها خط‌به‌خط ممیزی نشده‌اند. همچنین هیچ فایل DB واقعی، XLSX یا CSV منبع بررسی نشده است. برای تکمیل قطعی inventory باید همهٔ مسیرهای فراخوانی Session در سرویس‌ها و مصرف‌کنندگان و schema واقعی DBهای عملیاتی جداگانه بررسی شوند.

**وضعیت DB-AUD-001:** PARTIAL. مرور هدفمند transaction entry points، seed script، readerهای مشخص و تست‌های مرتبط اضافه شد. شکاف‌های مهم قرارداد با تست‌های فعلی شناسایی و اولویت‌بندی شدند؛ اما inventory کامل تمام 128 فایل، تمام readerها و schema واقعی DB هنوز باز است. هیچ کد، ORM، schema، migration یا داده‌ای تغییر نکرد و هیچ تستی اجرا نشد.



## 11. مرور هدفمند مصرف‌کنندگان downstream و انتخاب PIT — 2026-11-15

### 11.1 مسیرهای خواندن مالی و انتخاب نسخه

فایل‌های `src/forecast/queries.py`، `src/core/point_in_time.py`، مدل‌های `report.py`، `normalized.py` و `period.py` مستقیماً خوانده شدند.

1. **PIT مالی در Forecast:** تابع `_period_rows()` در `forecast/queries.py` شرط `ReportVersion.publication_datetime <= cutoff` را پیش از گروه‌بندی اعمال می‌کند؛ بنابراین در همین query نسخه‌های منتشرشده بعد از cutoff وارد نمی‌شوند. این نکته مثبت است، اما ترتیب انتخاب نسخه با قرارداد چهارسطحی DB-DES-001 منطبق نیست.
2. **اولویت نسخه:** `_latest_per_metric()` برای هر Metric و Period صرفاً بیشترین `publication_datetime` را انتخاب می‌کند. `ReportVersion` دارای `is_restated` است، اما مدل مشاهده‌شده فیلد وضعیت حسابرسی ندارد؛ query نیز هیچ رتبه‌بندی AUDITED/UNAUDITED و RESTATED/ORIGINAL انجام نمی‌دهد. در نتیجه «جدیدترین انتشار» ممکن است بر نسخه‌ای با اولویت قراردادی پایین‌تر غلبه کند. این مغایرت در انتخاب نسخهٔ Forecast مشاهده شد؛ رفتار نهایی باید با چهار سطح مصوب و قواعد tie-break همسو شود.
3. **ترتیب Period:** `load_financial_fact_periods()` دوره‌ها را با `sorted(period_id)` مرتب می‌کند و `load_financial_facts()` آخرین عضو فهرست را به‌عنوان آخرین دوره برمی‌دارد. قرارداد DB-DES-003 ترتیب واقعی زمانی/تقویم مالی شرکت را می‌خواهد؛ شناسهٔ افزایشی به‌تنهایی شاهد ترتیب زمانی نیست. باید ترتیب بر اساس تاریخ پایان واقعی و قواعد دورهٔ شرکت باشد و ابهام/تعارض دوره‌ها fail-closed شود.
4. **انتخاب عمومی ReportVersion:** `src/core/point_in_time.py::select_report_version()` نسخه‌ها را فقط با `publication_datetime DESC` و سپس `version_number DESC` مرتب می‌کند؛ چهار سطح اولویت مصوب را اعمال نمی‌کند. این helper در فایل‌های بررسی‌شده call-site downstream مشخصی نداشت؛ وجود helper به‌تنهایی اثبات استفاده در همهٔ مسیرها نیست.
5. **دامنهٔ Fact:** query Forecast از `NormalizedFinancialFact.company_id` و `ReportVersion` استفاده می‌کند، اما در این query سازگاری company گزارش/نسخه با company fact و period با شرکت/گزارش به‌صورت join condition یا assertion مستقل بررسی نمی‌شود. این invariant باید در schema/service/query enforce شود؛ این مرور فقط نبود کنترل صریح در همین مسیر را ثبت می‌کند.

### 11.2 Share/CorporateAction و PIT

- `load_share_history()` cutoff را با `normalize_datetime(cutoff).date()` به تاریخ Gregorian تبدیل می‌کند و آن را با `effective_date` در مدل‌های Share/Action مقایسه می‌کند؛ این با قرارداد Jalali-native DB-DES-003/004 سازگار نیست، مگر آنکه قرارداد مستقل و معتبر برای همین ستون‌ها اثبات شود.
- مدل‌های `ShareCountHistory` و `CorporateAction` که خوانده شدند، `effective_date` دارند اما timestamp انتشار/اعلان قابل اتکای PIT و revision metadata ندارند. در CorporateAction، `announcement_date` از نوع Date و nullable است، نه publication timestamp.
- شرط `coalesce(CorporateAction.announcement_date, cutoff_date) <= cutoff_date` مقدار announcement_date تهی را به cutoff جاری تبدیل می‌کند؛ در نتیجه ردیفی با زمان اعلان نامعلوم از فیلتر زمانی عبور می‌کند. این دقیقاً fail-closed نیست و می‌تواند اطلاعاتی را که زمان در دسترس‌شدنش معلوم نیست در محاسبه وارد کند.
- Share history نیز فقط بر اساس effective_date فیلتر می‌شود؛ تاریخ اثر اقتصادی، زمان انتشار/قابل‌دسترس‌شدن اطلاعات را اثبات نمی‌کند. بدون publication/availability metadata، PIT تاریخی قابل تضمین نیست.

### 11.3 Market، Valuation و Decision

- `ingestion/market/queries.py` قیمت و تاریخچه را با اجزای Jalali و شرط on-or-before انتخاب می‌کند؛ duplicate Jalali date را صریحاً رد می‌کند و adjusted close را در صورت وجود بر close ترجیح می‌دهد. این read-side با تقویم Jalali سازگار است.
- بااین‌حال، `MarketDaily` در مدل بررسی‌شده timestamp انتشار/قابل‌دسترس‌شدن منبع یا revision ندارد. انتخاب Market بر اساس تاریخ معامله/مشاهدهٔ Jalali است، نه زمان انتشار داده؛ بنابراین انتخاب تاریخیِ «آنچه در cutoff واقعاً در دسترس بوده» هنوز قابل اثبات نیست. این محدودیت جدا از شرط trade-date <= as-of است.
- `valuation/service.py` از `select_market_price_as_of()` استفاده می‌کند و Jalali as-of/source date و price basis را در metadata خروجی نگه می‌دارد؛ ولی helper بازار، مطابق قرارداد موجود، آخرین قیمت dated on-or-before را برمی‌گزیند و publication-time PIT ندارد.
- `decision/service.py` تطابق company و period بین Forecast و FundamentalScore و تطابق company در MarketResult را بررسی می‌کند؛ اما timestamp/cutoff و as-of Jalali مشترک میان MarketResult، Forecast، Score و Valuation را در این boundary تطبیق نمی‌دهد. این orchestration boundary به‌تنهایی تضمین نمی‌کند ورودی‌هایش از یک PIT snapshot مشترک آمده باشند.

### 11.4 ماژول‌های محاسباتی pure/in-memory

- `trend/engine.py` تصریح می‌کند که caller باید سری دادهٔ PIT-filtered را تحویل دهد؛ engine خود query یا فیلتر انتشار انجام نمی‌دهد.
- `scoring/engine.py` و `market/engine.py` موتورهای محاسباتی‌اند و persistence ندارند. `market/service.py` تاریخچه را از query Jalali می‌گیرد و آن را به engine می‌دهد.
- `evaluation/pipeline.py` داده‌های Forecast/Actual را از ورودی‌های از پیش آماده‌شده دریافت می‌کند و منطق selection/validation داخلی Stage 6 خودش را دارد؛ این مسیر جایگزین ReportVersion selector مالی DB-DES-001 نیست و نباید قواعد outcome publication آن با PIT ورودی‌های Forecast یکی فرض شود.
- در فایل‌های مصرف‌کنندهٔ بررسی‌شده write/commit دیتابیسی مشاهده نشد؛ این نتیجه محدود به همین فایل‌هاست، نه تمام 128 فایل Python.

### 11.5 جمع‌بندی مغایرت‌ها و اقدام بعدی

| موضوع | شاهد مستقیم | اثر/ریسک | اقدام لازم |
|---|---|---|---|
| رتبه‌بندی نسخهٔ مالی | `_latest_per_metric()` و `select_report_version()` فقط جدیدترین publication را می‌گیرند | عدم رعایت چهار سطح AUDITED/RESTATED | تعریف یک selector مشترک، fail-closed برای status نامعلوم و tie-break مصوب |
| وضعیت حسابرسی | `ReportVersion` فیلد `is_restated` دارد اما audit status مشاهده نشد | اجرای اولویت چهارگانه با مدل فعلی کامل نیست | تعیین منبع/فیلد وضعیت حسابرسی در مدل هدف؛ بدون حدس از نبود فیلد |
| آخرین Period | مرتب‌سازی `period_id` | انتخاب اشتباه آخرین دوره در صورت عدم تطابق ID و chronology | مرتب‌سازی بر تاریخ/تقویم واقعی و enforce هویت دوره |
| PIT سهام/اقدام شرکتی | Gregorian cutoff در برابر Dateهای مدل؛ announcement تهی با coalesce پذیرفته می‌شود | look-ahead یا تقویم ناسازگار | Jalali-native effective dates و publication/availability timestamp اجباری؛ missing = ineligible |
| PIT بازار | MarketDaily فاقد publication timestamp در مدل بررسی‌شده | تاریخ معامله، زمان دسترسی تاریخی را ثابت نمی‌کند | ثبت source availability/publication metadata یا محدودکردن صریح ادعای PIT |
| هم‌ترازی Stage 9 | کنترل identity دارد، نه cutoff/as-of مشترک | ترکیب خروجی‌های متعلق به زمان‌های متفاوت | قرارداد snapshot/cutoff مشترک در boundary |
| Trend/Scoring engines | caller-owned PIT filtering | امکان ورودی ناسازگار در caller | audit call-siteهای باقی‌مانده و تست مرزی در implementation |

**محدودیت دامنه:** این بخش مرور هدفمند 9 فایل downstream و مدل‌های مرتبط است؛ نه inventory کامل تمام queryها، call-siteها یا تمام 128 فایل Python. فایل‌های XLSX/CSV منبع و دیتابیس عملیاتی بررسی نشده‌اند. در نتیجه دربارهٔ داده‌های واقعی، وضعیت تاریخی نسخه‌ها یا صحت مقادیر منبع ادعایی نمی‌شود.

**وضعیت DB-AUD-001:** PARTIAL. این مرحله مصرف‌کنندگان اصلی Forecast/Market/Valuation/Decision و helper PIT را در سطح فایل‌های مشخص بررسی کرد و چند مغایرت مهم با DB-DES-001/003/004 ثبت شد. هنوز inventory کامل همهٔ readerها و writerها، تطبیق schema واقعی DB، و بررسی تمام call-siteهای Session باقی است. هیچ کد، ORM، schema، migration یا داده‌ای تغییر نکرد و هیچ تستی اجرا نشد.



## 12. مرور تکمیلی Stage 2 KPI، Stage 5 Share PIT و مرزهای runtime — 2026-11-15

### 12.1 Forecast و دادهٔ سهام: مغایرت PIT تأییدشده در query، builder و تست

فایل‌های `src/forecast/queries.py`، `src/forecast/builder.py`، `src/forecast/service.py` و بخش‌های مرتبط `src/tests/test_stage5_forecast.py` بررسی شدند.

1. `load_share_history()` تاریخ cutoff را با `normalize_datetime(cutoff).date()` به Gregorian تبدیل می‌کند و برای `ShareCountHistory` فقط `effective_date <= cutoff_date` را اعمال می‌کند. هیچ publication/availability timestamp برای ShareCountHistory در این مدل/فیلتر دیده نشد؛ تاریخ اثر، زمان آگاهی از داده را ثابت نمی‌کند.
2. برای CorporateAction، query از `coalesce(announcement_date, cutoff_date) <= cutoff_date` استفاده می‌کند؛ مقدار اعلان تهی عملاً با خود cutoff جایگزین و واجد شرایط می‌شود.
3. `build_weighted_average_shares()` نیز فقط وقتی اقدام را رد می‌کند که `announcement_date` یک `date` باشد و بعد از cutoff قرار گیرد. مقدار None رد نمی‌شود.
4. نکتهٔ مهم‌تر: تست `test_null_announcement_action_is_treated_as_knowable_in_production_path` این رفتار را صریحاً تأیید می‌کند و انتظار دارد اقدام شرکتی بدون announcement date در EPS اعمال شود. این تست صرفاً پوشش ناکافی نیست؛ رفتار مغایر با اصل PIT fail-closed را به‌عنوان رفتار مطلوب تثبیت کرده است.
5. این رفتار با قرارداد مصوب DB-DES-001/003 و قاعدهٔ DB-DES-004 که زمان انتشار/قابل‌دسترس‌شدن نامعلوم را برای PIT تاریخی غیرواجدشرایط می‌داند، ناسازگار است. تا زمانی که مالک قاعدهٔ معتبر دیگری تصویب نکند، missing announcement/publication باید از PIT تاریخی حذف شود؛ نباید تاریخ cutoff به‌عنوان زمان انتشار فرض شود.
6. `build_weighted_average_shares()` تاریخ‌های `date` را به‌صورت عمومی می‌پذیرد و معنای تقویم را در type/argument مشخص نمی‌کند. اتصال آن به مدل‌های Share/Action فعلی که Gregorian Date دارند با قرارداد Jalali-native هدف نیازمند تعیین تکلیف صریح است.

### 12.2 Stage 2 KPI و محاسبات دوره‌ای

- `src/kpi/engine.py`، `industry.py` و `schema.py` در مسیر بررسی‌شده موتورهای pure هستند: دادهٔ مالی و `period_id` را از caller می‌گیرند؛ Session یا query ندارند و persistence مشاهده نشد. بنابراین اعتبار زمانی/نسخه‌ای دادهٔ ورودی مسئولیت caller است و از خود KPI engine تضمین نمی‌شود.
- `KPIResult` فقط `company_id`، `period_id`، کد، مقدار، واحد، quality و calculation timestamp دارد؛ cutoff، report_version provenance، دورهٔ دقیق یا temporal basis در خود نتیجه دیده نشد.
- `src/kpi/period_utils.py::calculate_ttm()` صرفاً چهار مقدار آخر فهرست را جمع می‌کند و نوع دوره، پیوستگی فصل‌ها، YTD در برابر standalone، تاریخ پایان، یا duplicate/missing quarter را کنترل نمی‌کند. این تابع با قرارداد TTM runtime-only تناقضی از نظر persistence ندارد، اما ورودی‌های آن باید از caller به‌صورت چهار جریان فصلی مستقل و معتبر آماده شوند؛ استفادهٔ مستقیم از چهار YTD یا چهار مقدار غیرمتوالی نتیجهٔ نادرست می‌دهد.
- در فایل‌های KPI بررسی‌شده، اتصال مستقیم به FinancialFact/ReportVersion یا selector PIT یافت نشد. این امر به معنی نبود چنین اتصال در کل repository نیست؛ تنها مسیرهای خوانده‌شده pure و caller-fed هستند.
- زمان محاسبهٔ KPI در `industry.py` با UTC تولید و timezone آن حذف می‌شود. این timestamp محاسبه است، نه publication/availability time داده و نباید جای cutoff یا provenance منبع استفاده شود.

### 12.3 مرز سرویس و persistence خروجی‌ها

- `forecast/service.py` صریحاً Session را از caller می‌گیرد و commit نمی‌کند؛ queryها خواندنی‌اند و ForecastResult در runtime برگردانده می‌شود.
- `valuation/service.py` قیمت را از MarketDaily می‌خواند، نتیجهٔ Valuation را در حافظه می‌سازد و provenance قیمت را در metadata خروجی می‌گذارد؛ write/commit مشاهده نشد.
- `market/service.py` تاریخچهٔ Jalali را به MarketEngine می‌دهد و persistence ندارد.
- `decision/service.py` Forecast، FundamentalScore و MarketSignal را orchestrate می‌کند؛ identity شرکت/دوره را برای برخی ورودی‌ها کنترل می‌کند، اما هیچ cutoff یا availability timestamp مشترک را در خود اشیای ورودی تطبیق نمی‌دهد.
- `models/forecast.py` هنوز مدل‌های جداگانهٔ LegacyForecast را در `LegacyForecastBase` تعریف می‌کند، درحالی‌که migrationهای بررسی‌شده جدول‌های forecast legacy را در نسخهٔ 8 حذف می‌کنند. در مسیرهای سرویس Stage 5 که اینجا بررسی شدند، استفاده از این مدل legacy مشاهده نشد؛ inventory import/reference کل repository برای تعیین اینکه آیا کد مرده یا وابستگی پنهان باقی مانده، هنوز کامل نیست.

### 12.4 شواهد تست و اقدام‌های ضروری

| موضوع | شاهد | نتیجهٔ ممیزی | اقدام لازم |
|---|---|---|---|
| Announcement تهی | query coalesce + builder شرطی + تست `test_null_announcement_action_is_treated_as_knowable_in_production_path` | رفتار صریحاً PIT را با فرض دسترس‌پذیری نامعلوم نقض می‌کند | تغییر سیاست به fail-closed؛ بازنگری تست و مدل metadata |
| PIT ShareCountHistory | فقط effective_date فیلتر می‌شود | دادهٔ backdated می‌تواند look-ahead ایجاد کند | publication/availability timestamp اجباری و فیلتر پیش از انتخاب |
| تقویم Share/Action | Gregorian Date و `date()` cutoff | با Jalali-native هدف ناهم‌راستا | تعیین مدل تاریخ canonical و migration strategy؛ بدون تبدیل ضمنی |
| TTM | جمع چهار عدد آخر بدون temporal metadata | خطر جمع YTD، فصل نامتوالی یا دوره‌های نامتجانس | ورودی چهارتایی با quarter identity/standalone basis معتبر یا helper سخت‌گیرتر |
| KPI provenance | خروجی فقط period_id و calculation timestamp دارد | قابلیت بازسازی PIT از KPIResult به‌تنهایی کافی نیست | انتقال provenance/cutoff در runtime result یا قرارداد صریح caller |
| Legacy Forecast ORM | `LegacyForecastBase` در برابر migration حذف جدول | احتمال مدل بلااستفاده یا reference باقی‌مانده | inventory تمام importها و references پیش از حذف/تغییر |

**محدودیت دامنه:** این مرحله فقط فایل‌های مشخص‌شده و تست مرتبط Stage 5 را مرور کرد؛ تستی اجرا نشد. هیچ XLSX/CSV منبع، دیتابیس عملیاتی، یا تمام import/referenceهای repository بررسی نشده است. بنابراین دربارهٔ داده‌های واقعی یا نبود قطعی استفاده از LegacyForecast در کل برنامه ادعایی نمی‌شود.

**وضعیت DB-AUD-001:** PARTIAL. این مرحله مغایرت PIT در اقدام شرکتی بدون تاریخ اعلان را با شاهد query، builder و تست مشخص کرد و محدودیت‌های دوره‌ای KPI/TTM را ثبت کرد. inventory کامل read/write و importها، schema واقعی DB، و مسیر migration ایمن همچنان باز است. هیچ کد، ORM، schema، migration یا داده‌ای تغییر نکرد و هیچ تستی اجرا نشد.


## 13. ردیابی مدل‌های نرمال‌شده، مسیر CODAL و مدل‌های Legacy Forecast — 2026-11-15

### 13.1 مسیر واقعی CODAL در برابر مصرف‌کنندهٔ Stage 5

فایل‌های `src/ingestion/service.py`، `src/forecast/queries.py`، `src/models/normalized.py` و تست معماری Stage 1 بررسی شدند.

1. مسیر خواندن Stage 5 در `forecast/queries.py` مستقیماً از `NormalizedFinancialFact` به‌همراه `FinancialMetric`، `FinancialPeriod` و `ReportVersion` می‌خواند؛ فیلتر `publication_datetime <= cutoff` پیش از انتخاب اعمال می‌شود. این مسیر به `RawFinancialFact` متصل نیست.
2. مسیر CODAL در `ingestion/service.py::ingest_codal_report` (تابع persistence گزارش CODAL) یک `ReportVersion` و مجموعه‌ای از `RawFinancialFact` ایجاد می‌کند. در همین تابع، ایجاد `MappingDecision`، ساخت `NormalizedFinancialFact` یا ایجاد bridgeهای `NormalizedFinancialFactInput` مشاهده نشد.
3. بنابراین در مسیر بررسی‌شده، خروجی ingestion مستقیماً به ورودی Stage 5 تبدیل نمی‌شود. تست `test_stage1_database_architecture.py` ساخت دستی Raw facts، MappingDecision و Normalized fact را برای آزمون مدل نشان می‌دهد؛ این تست مسیر production end-to-end را اثبات نمی‌کند.
4. تابع CODAL برای tracking ID و publication datetime یکسان، وجود ReportVersion را بررسی می‌کند و سپس شمارش RawFinancialFactهای آن را در `records_updated` می‌گذارد و COMPLETED برمی‌گرداند؛ مقایسهٔ payload ورودی با payload ذخیره‌شده در این شاخه دیده نشد. این رفتار با DB-DES-001/005 که identical replay را unchanged/no-op و payload متعارض را reject می‌کند، هم‌راستا نیست.
5. همین تابع پس از exception، transaction را rollback و یک IngestionRun جدید FAILED می‌سازد؛ بنابراین STARTED audit اولیه حفظ نمی‌شود. این مورد با یافته‌های بخش 9 دربارهٔ lifecycle ناسازگار Run سازگار است.

### 13.2 تعارض مدل‌های ORM با قرارداد منطقی

- `RawFinancialFact` ستون‌های raw label، unit، currency و حتی source_row/source_column را در مدل دائمی نگه می‌دارد. قرارداد منطقی فعلی DB-DES-001/002 می‌گوید raw Excel rows و locatorهای دقیق جزو canonical persistence نیستند. باید روشن شود این جدول legacy/موقت است یا هنوز بخشی از طرح فعال؛ این ممیزی به‌تنهایی حذف فیزیکی آن را تجویز نمی‌کند.
- `NormalizedFinancialFact` مقدار را در `Numeric(30,4)` با نام `value_irr` ذخیره می‌کند، درحالی‌که قرارداد جدید canonical input بر SQLite INTEGER، حفظ unit/basis منبع و هویت کلید شامل ReportVersion + period + metric + approved dimensions تأکید دارد. مدل فعلی unique key شامل company/period/metric/source version است و هیچ approved dimension identity در آن دیده نشد؛ precision و naming نیز با قرارداد جدید هم‌راستا نیست.
- `DerivedFinancialFact` و `DerivedFinancialFactInput` جداول persistence برای خروجی محاسبه و lineage مشتق دارند؛ این با تصمیم runtime-only بودن محاسبات/خروجی‌ها تعارض دارد. پیش از migration باید مصرف‌کنندگان و دادهٔ موجود مشخص شوند؛ این گزارش وضعیت DB واقعی را بررسی نکرده است.
- `MappingRule` و `MappingDecision` نسخه و وضعیت review دارند، اما مدل نشان‌داده‌شده به‌تنهایی تضمین نمی‌کند هر Fact به نسخهٔ دقیق IndustryStandard/ExtractionStandard متصل باشد. `normalization_rule_id` نیز Integer nullable بدون FK قابل مشاهده است.
- `ReportVersion` publication datetime و is_restated دارد، اما audit status موردنیاز اولویت چهارگانه در مدل بررسی‌شده وجود ندارد؛ بخش 11 این محدودیت انتخاب PIT را نیز ثبت کرده است.
- `FinancialPeriod` از Gregorian SQL Date و انواع MONTH/QUARTER/SEMI_ANNUAL/NINE_MONTH/ANNUAL/TTM استفاده می‌کند؛ با DB-DES-003 که Jalali-native، INSTANT/DURATION و TTM runtime-only را می‌خواهد، نیازمند بازطراحی/مهاجرت است. این مشاهده مدل ORM است، نه بررسی مقادیر واقعی DB.

### 13.3 مدل‌های Forecast قدیمی

- `src/models/forecast.py`، `ForecastVersion` و `ForecastInputRefModel` را در `LegacyForecastBase` مجزا تعریف می‌کند و docstring می‌گوید این metadata برای اجرای migration تاریخی 7 است؛ migration 8 جداول forecast را حذف می‌کند.
- در مسیرهای Stage 5 service بررسی‌شده، import یا query این ORMها مشاهده نشد. اما inventory کامل تمام importها/references در کل repository در این مرحله انجام نشده؛ بنابراین حکم حذف قطعی یا dead code صادر نمی‌شود.

### 13.4 ماتریس شکاف و اقدام لازم

| شکاف | شاهد مستقیم | پیامد | اقدام بعدی |
|---|---|---|---|
| CODAL فقط Raw می‌نویسد | `ingest_codal_report` و Stage 5 query | Stage 5 مصرف‌کنندهٔ مستقیم خروجی CODAL نیست | طراحی/پیاده‌سازی pipeline استخراج، mapping و canonical validation مطابق DB-DES-001/002 |
| replay CODAL به‌عنوان update | شاخهٔ existing ReportVersion | مغایر idempotency و conflict policy | fingerprint/payload identity و source revision؛ duplicate unchanged، conflict reject |
| raw rows دائمی | RawFinancialFact ORM و writer | تعارض با حداقل canonical persistence | تعیین نقش legacy/staging و طرح گذار؛ بدون حذف شتاب‌زده |
| normalized fact schema | Numeric value_irr و unique key فاقد dimensions | عدم انطباق با INTEGER، unit/basis و uniqueness contract | طراحی physical schema/migration پس از تکمیل استانداردها |
| derived facts persisted | DerivedFinancialFact tables | تعارض با runtime-only outputs | inventory مصرف‌کننده و migration/deprecation plan |
| FinancialPeriod و ReportVersion | Gregorian dates، TTM type، نبود audit status | عدم انطباق زمانی و version ranking | physical design منطبق با DB-DES-001/003 |
| LegacyForecast ORM | isolated metadata و migration 7/8 | احتمال import/reference باقی‌مانده | inventory کامل import/reference قبل از پاک‌سازی |

**محدودیت دامنه:** این مرحله مسیر CODAL، Stage 5 query، مدل‌های ORM منتخب و یک تست معماری را بررسی کرد. تمام import/referenceهای repository، migrationهای اجرایی روی DB واقعی، محتوای دیتابیس عملیاتی و فایل‌های XLSX/CSV بررسی نشده‌اند. هیچ نتیجه‌ای دربارهٔ نبود قطعی استفاده از LegacyForecast یا وضعیت داده‌های موجود اعلام نمی‌شود.

**وضعیت DB-AUD-001:** PARTIAL. یک شکاف اتصال مهم بین CODAL raw persistence و Stage 5 normalized reader، به‌علاوهٔ تعارض‌های مدل ORM با قراردادهای جدید ثبت شد. inventory کامل read/write/importها، تطبیق schema واقعی، و طرح migration هنوز باز است. هیچ کد، ORM، schema، migration یا داده‌ای تغییر نکرد و هیچ تستی اجرا نشد.



## 14. Inventory سراسری referenceهای مدل‌های FinancialFact و LegacyForecast — 2026-11-15

### 14.1 دامنه و روش

- Tree شاخهٔ master شامل 128 فایل Python زیر src/ و دو فایل Python در ریشهٔ repository بود؛ هر 130 فایل برای symbolهای RawFinancialFact، NormalizedFinancialFact، DerivedFinancialFact، DerivedFinancialFactInput، NormalizedFinancialFactInput، FinancialMetric، MappingRule، MappingDecision، LegacyForecastBase، ForecastVersion و ForecastInputRefModel اسکن شد.
- این inventory جست‌وجوی literal symbolها در Python است؛ reflection، import پویا، aliasهای ناشناخته، کد خارج از Python، runtime database و migrationهای اجراشده روی DB واقعی را پوشش نمی‌دهد. «مصرف‌کننده‌ای یافت نشد» فقط به همین دامنهٔ اسکن اشاره دارد.

### 14.2 ماتریس reference و مصرف

| مدل/خانواده | تعریف/ثبت schema | مصرف production مشاهده‌شده | تست‌ها/مصرف غیرproduction | نتیجه |
|---|---|---|---|---|
| RawFinancialFact | تعریف در models/normalized.py؛ import در migration runner و init_db.py | writer و lookup شمارشی در ingestion/service.py؛ reader تحلیلی دیگری در اسکن پیدا نشد | CODAL extraction/PDF extraction، Stage 1 architecture/rules، Stage 5 fixtures؛ docstring در CODAL ingestion/pipeline | جدول raw هنوز مسیر فعال CODAL است؛ Stage 5 آن را نمی‌خواند |
| NormalizedFinancialFact | تعریف در models/normalized.py؛ import در migration runner و init_db.py | reader اصلی در forecast/queries.py | Stage 1 architecture/rules و Stage 5 tests آن را به‌عنوان fixture می‌سازند؛ integrity test import/schema را بررسی می‌کند | مصرف production خواندنی پیدا شد؛ writer production در اسکن پیدا نشد |
| DerivedFinancialFact و DerivedFinancialFactInput | تعریف در models/normalized.py؛ import برای metadata در migration runner و init_db.py | writer یا reader production در اسکن پیدا نشد | import در Stage 1 architecture/integrity/rules؛ assertion عملیاتی مصرف در این فایل‌ها محدود است | مدل/schema ثبت‌شده بدون مسیر مصرف production مشاهده‌شده |
| NormalizedFinancialFactInput | تعریف در models/normalized_provenance.py؛ import در migration runner و init_db.py | writer/reader production در اسکن پیدا نشد | Stage 1 architecture test دو provenance link می‌سازد و query می‌کند | مدل provenance فعلاً در مسیر تست/metadata دیده شد، نه pipeline ingestion |
| FinancialMetric | تعریف در models/normalized.py؛ ثبت در migration و init | seed در scripts/seed_data.py؛ reader در forecast/queries.py | Stage 1 و Stage 5 tests fixture می‌سازند | مصرف production دوطرفهٔ روشن (seed/read) دارد |
| MappingRule و MappingDecision | تعریف در models/normalized.py؛ import در migration و init | writer/reader production در اسکن پیدا نشد | Stage 1 architecture/rules tests رکورد نمونه می‌سازند | زیرساخت mapping در ORM وجود دارد، اما به CODAL production path متصل نیست |
| LegacyForecastBase، ForecastVersion، ForecastInputRefModel | تعریف در models/forecast.py؛ migration runner آن‌ها را import می‌کند | migration 7 دو جدول را ایجاد می‌کند؛ migration 8 هر دو جدول را drop می‌کند؛ مصرف runtime در service/query پیدا نشد | Stage 1 database integrity test، metadata را create_all می‌کند | مدل‌ها برای migration تاریخی نگه داشته شده‌اند؛ تست می‌تواند جداول legacy را دوباره در DB تستی بسازد |

### 14.3 یافته‌های تکمیلی از migration و initialization

1. src/migrations/runner.py مدل‌های Raw/Normalized/Derived، metric/mapping و provenance را import می‌کند تا metadata برای migrationها در دسترس باشد؛ این import به‌تنهایی اثبات نمی‌کند برای هر مدل جدول فعال یا مسیر production وجود دارد.
2. src/scripts/init_db.py همین مدل‌ها را import می‌کند و سپس Base.metadata.create_all را اجرا می‌کند. جدول‌هایی که هنوز در Base فعال تعریف شده‌اند می‌توانند در initialization تازه ایجاد شوند؛ این مسیر باید با migrationهای versioned جداگانه بررسی شود.
3. Migration 7 جدول‌های forecast_versions و forecast_input_refs را از LegacyForecastBase ایجاد می‌کند؛ migration 8 هر دو را حذف می‌کند. بااین‌حال test_stage1_database_integrity.py از LegacyForecastBase.metadata.create_all استفاده می‌کند و در محیط تست می‌تواند schema قدیمی را مجدداً بسازد. این رفتار با فعال بودن runtime legacy در production یکی نیست.
4. دو فایل Python ریشهٔ repository (debug_alerts.py و normalize_persian_test.py) هیچ‌یک از symbolهای اسکن‌شده را ارجاع نمی‌دهند.

### 14.4 نقشهٔ وابستگی و ترتیب امن اقدام

- مسیر ورودی: CODAL ingestion → RawFinancialFact (فعلی) → هنوز mapping/normalization production bridge شناسایی نشده است.
- مسیر مصرف: NormalizedFinancialFact → forecast/queries.py → Forecast Stage 5.
- گسست اصلی: writer فعلی و reader فعلی روی دو مدل متفاوت قرار دارند؛ تست‌های Stage 5 با ساخت مستقیم Normalized facts این گسست را پنهان می‌کنند و اثبات end-to-end محسوب نمی‌شوند.
- MappingRule/Decision، NormalizedFinancialFactInput و DerivedFinancialFact/Input در ORM و metadata وجود دارند اما writer/reader production در اسکن symbolهای Python پیدا نشد.
- Legacy Forecast فقط از طریق migration و تست integrity ظاهر شد؛ پیش از حذف کلاس‌ها باید importهای خارج از literal scan، مسیرهای migration و اثر تست‌ها بازبینی شود. همچنین create_all تست نباید ناخواسته schema حذف‌شده را احیا کند.

ترتیب منطقی بعدی:
1. تثبیت قرارداد pipeline واقعی CODAL از source adapter تا mapping/versioned standard و canonical fact؛ بدون افزودن writer جدید تا مشخص شدن قرارداد فیزیکی DB-DES-001/002.
2. تعیین تکلیف RawFinancialFact: staging موقت، operational audit محدود، یا حذف از persistence؛ این تصمیم باید با ممنوعیت ذخیرهٔ raw rows در DB-DES-001 سازگار باشد.
3. طراحی writer canonical برای NormalizedFinancialFact و provenance، با INTEGER، approved dimensions، exact standard version، atomicity و idempotency DB-DES-005.
4. تصمیم رسمی دربارهٔ deprecation یا حذف DerivedFinancialFact/Input و NormalizedFinancialFactInputهای بدون consumer، پس از بررسی data migration واقعی.
5. جداکردن LegacyForecast ORM از initialization/test metadata و اطمینان از عدم بازسازی جدول‌های حذف‌شده.

**محدودیت:** این inventory کامل literal references در 130 فایل Python است، نه اثبات نبود مصرف پویا یا خارج از Python. XLSX/CSV، دیتابیس عملیاتی و اجرای تست‌ها بررسی/اجرا نشدند. هیچ کد، ORM، schema، migration یا داده‌ای تغییر نکرد.

**وضعیت DB-AUD-001:** PARTIAL. inventory literal references تکمیل شد و شکاف مسیر CODAL→Raw در برابر Stage 5→Normalized به نقشهٔ وابستگی تبدیل شد. بررسی alias/dynamic imports، schema واقعی DB، و migration plan همچنان باز است.


## 9. Reconciliation of available sample files — 2026-11-19

A recursive inventory of the tracked `master` repository tree found no tracked `.csv`, `.xlsx`, or `.xls` source files. A Library search for actual MarketDaily CSV, both FX-rate samples, ShareCountHistory and CorporateAction source files returned no relevant source sample; returned items were unrelated project notes/reports. This does not prove that no local files exist on the owner's computer, but it confirms that the current repository evidence cannot establish real Feed headers, units, scales, date/number formats, or revision metadata.

Therefore the following evidence requests remain exact and unchanged:
- one authentic MarketDaily CSV with source identity and representative rows;
- one authentic daily FX sample for FREE_MARKET and one for EXCHANGE_CENTER (or one source file containing both with an explicit discriminator);
- an owner decision whether ShareCountHistory and CorporateAction are V1 file imports, manually entered records, or deferred.

No parser, code, ORM, schema, migration, database, or test was changed/run. This section closes only the repository/library sample-availability check; it does not close DB-STD-005.


## 10. ممیزی نمونه‌های محلی CSV بازار و XLSX نرخ ارز — 2026-11-19

### 10.1 منشأ و تمامیت فایل‌ها

این بخش در زمان ثبت اولیه بر پایه ممیزی محلی فایل‌ها نوشته شد. inventory تاریخ‌دار در §9 مربوط به 2026-11-19 ساعت 02:10 +03:30 است. متن اولیه این بخش که می‌گفت فایل‌ها tracked نبوده‌اند و محتوای باینری مستقلاً بازبینی نشده، با وضعیت اکنون مخالف است: commit 4d5f7bb در 2026-11-19 ساعت 12:37 +03:30 هر دو artifact را به master افزود. ممیزی جاری آن‌ها را مستقیم از checkout خوانده و hash‌ها را مستقلاً تأیید کرده است. این تصحیح در رجیستر نهایی §19 ثبت شده و هیچ محتوای فایل اصلی تغییر نیافته است.

| دامنه | فایل | اندازه | SHA-256 | رکورد |
|---|---|---:|---|---:|
| MarketDaily candidate | `saman_price_history.csv` | 2,400 bytes | `d94f27405f257b4010e1d2b7db4a554311484a6dde2b35a9c81c548f381c1413` | 21 |
| FX candidate | `dollar-history.xlsx` | 14,349 bytes | `eb85250100438335accb06ca1fdf364304887a71e361258b93836d3a90dd6fcf` | 19 |

### 10.2 MarketDaily — آنچه از فایل اثبات شده است

- CSV دارای UTF-8 BOM، delimiter کاما، CRLF، یک header دوازده‌ستونی و ۲۱ ردیف داده است؛ دو ردیف خالی انتهایی داده محسوب نمی‌شوند.
- Headerها عیناً: `J-Date, Open, High, Low, Close, Final, Volume, Value, No, Ticker, Name, Market`.
- تاریخ‌ها در قالب متنی `YYYY-MM-DD`، صعودی و بدون تکرار/مقدار نامعتبر گزارش شده‌اند؛ عنوان `J-Date` شاهد مستقیم تقویم جلالی است. بازهٔ مشاهده‌شده 1402-01-08 تا 1402-02-12 است.
- ۲۱ ردیف برای همهٔ ۱۲ ستون مقدار دارند. اعداد صحیح متنی ASCII و بدون اعشار/جداکننده‌اند.
- کنترل‌های گزارش‌شدهٔ OHLC معتبرند: High کمتر از Low و Open/Close/Final خارج از بازهٔ Low..High مشاهده نشد.
- `Close` و `Final` در ۱۶ ردیف متفاوت و در ۵ ردیف برابرند. مالک تأیید کرد `Close` همان آخرین قیمت بازار است؛ بنابراین این ستون برای استخراج انتخاب می‌شود. ستون `Final` برای V1 لازم نیست و نباید استخراج یا ذخیره شود.
- `Volume` معنای حجم معاملات و `No` معنای تعداد معاملات دارد؛ هر دو برای استخراج V1 انتخاب می‌شوند. `Value` برای نیاز V1 لازم نیست و استخراج/ذخیره نمی‌شود. واحد قیمت و حجم در §15 با تأیید مالک تعیین شده‌اند: `Close` ریال/سهم و `Volume` سهم است؛ `No` نیز تعداد معامله است. مقادیر پرت آماری گزارش‌شده در 1402-01-15 صرفاً هشدار بررسی‌اند و خطای داده را اثبات نمی‌کنند.
- `Ticker=سامان` و `Name=بانک سامان` شواهد متنی هویت‌اند، اما جایگزین resolve شدن به `company_id` و تأیید صنعت نیستند. `Market=پایه زرد` هنوز به catalog بازار canonical نگاشت نشده است.
- منبع/ناشر Feed، روش استخراج، نسخه/اصلاحیه، زمان انتشار/دسترس‌پذیری، واحد و scale قیمت‌ها، و سیاست duplicate/conflict در فایل اثبات نشده‌اند.

**نتیجهٔ mapping پس از تأیید مالک:** V1 فقط یک قیمت روزانهٔ canonical به نام `market_price` نگه می‌دارد. مقدار آن از ستون `Close` گرفته می‌شود؛ مالک تأیید کرده که این ستون آخرین قیمت بازار است. ستون `Final` و نیز `Open`، `High` و `Low` برای نیاز فعلی V1 استخراج یا ذخیره نمی‌شوند. این داده قیمت لحظه‌ای نیست؛ یک مشاهدهٔ روزانه برای تحلیل‌های بعدی است. واحد/scale قیمت و هویت منبع/روش استخراج همچنان نامشخص‌اند؛ Feed profile تا رفع این موارد و سایر الزامات منبع فعال نمی‌شود.

### 10.3 FX — شواهد فایل و تصمیم مالک

- Workbook یک Worksheet قابل مشاهده با نام `Sheet` دارد؛ دادهٔ واقعی در `Sheet!A4:C22` و شامل ۱۹ ردیف است. عنوان در A1 «دلار امريکا» و Headerها در ردیف ۳ «تاریخ»، «خرید (ریال)»، «فروش (ریال)» هستند.
- تاریخ‌ها متن `YYYY-MM-DD`، نزولی و بدون تکرار گزارش شده‌اند؛ بازهٔ فایل 1405-08-28 تا 1405-08-10 است. تقویم این ستون در گزارش محلی UNKNOWN مانده و باید در پیاده‌سازی Feed صریحاً تأیید شود.
- هر ۱۹ ردیف برای هر سه ستون مقدار دارد. خرید و فروش اعداد صحیح متنی‌اند؛ Header واحد «ریال» را صریحاً درج می‌کند.
- مالک صریحاً تأیید کرده که این فایل نرخ مرکز مبادله (`EXCHANGE_CENTER`) است و نرخ‌های خرید/فروش به ریال هستند.
- مالک انتخاب کرده است که ستون «فروش (ریال)» تنها مقدار canonical روزانه برای `EXCHANGE_CENTER` باشد؛ ستون «خرید (ریال)» در `FXRate` وارد نمی‌شود.
- کد نوع نرخ در قرارداد `EXCHANGE_CENTER` است؛ این کد به نماد ساختگی یا نام فایل وابسته نیست.
- نام ناشر/Feed، زمان انتشار/دسترس‌پذیری و revision هنوز از خود workbook اثبات نشده‌اند.

**نتیجهٔ mapping:** از نظر نوع نرخ، واحد و انتخاب ستون، تصمیم دامنه‌ای کامل است: `EXCHANGE_CENTER` ← `فروش (ریال)`، بدون ضریب تبدیل. این تصمیم به‌تنهایی به معنی تأیید Feed profile عملیاتی یا مجوز ingestion نیست؛ تقویم و provenance منبع باید در پروفایل Feed تعیین شوند.

### 10.4 مقایسه و اثر بر Taskها

| نیاز DB-STD-005 | شاهد تازه | نتیجه |
|---|---|---|
| یک نمونهٔ واقعی MarketDaily | یک CSV با ۲۱ ردیف و Header مشخص | نمونهٔ ساختاری دریافت شد؛ مشخصات معنایی/منبع ناقص است |
| نمونهٔ FREE_MARKET | فایل نمونه در دسترس نیست؛ مالک واحد ورودی را تومان اعلام کرده است | قرارداد معنایی/واحد تصویب شد؛ Feed profile و ممیزی فایل باز |
| نمونهٔ EXCHANGE_CENTER | `dollar-history.xlsx`؛ نوع و واحد با تأیید مالک | قرارداد معنایی تصویب شد؛ فروش ریالی انتخاب شد؛ Feed profile به تکمیل تقویم و provenance نیاز دارد |
| ShareCountHistory / CorporateAction | در این دو فایل داده‌ای ارائه نشده | روش ورود V1 هنوز نیازمند تصمیم مالک است |
| source/revision/publication metadata | در فایل‌ها مشاهده نشده | پروفایل PIT و revision ناقص است |

بنابراین، موجودی قبلی §9 دربارهٔ نبود فایل‌های tracked در Git/Library همچنان درست در همان دامنه است، اما اکنون با دو نمونهٔ محلی تکمیل شده و دیگر نباید گفته شود هیچ نمونهٔ محلی در دسترس نیست. DB-STD-005 از «نبود نمونه» به «وجود نمونه‌های ساختاری با blockerهای معنایی/منبع» پیشرفت کرده است؛ وضعیت همچنان PARTIAL است. DB-STD-001/Task 021 نیز به همین دلیل PARTIAL باقی می‌ماند.

**اقدام بعدی محدود و مشخص:** (۱) تعیین واحد/scale قیمت و حجم معاملات؛ (۲) شناسایی هویت منبع و روش استخراج CSV؛ (۳) تعیین تقویم و provenance/revision فایل‌های FX در Feed؛ و (۴) تصمیم ورود V1 برای ShareCountHistory و CorporateAction. معنای `Close` تأیید شده و `Final` از ورودی V1 حذف شده است. تا رفع blockerهای باقی‌مانده هیچ Feed profile فعال یا ingestion مجاز نیست.

هیچ کد، ORM، schema، migration، دیتابیس یا داده‌ای تغییر نکرد و هیچ تستی اجرا نشد.


## 11. تصمیم نهایی مالک دربارهٔ قرارداد FX — 2026-11-19

مالک تأیید کرد که فایل `dollar-history.xlsx` نرخ مرکز مبادله است، مقادیر آن ریالی‌اند و ستون «فروش (ریال)» باید به‌عنوان نرخ canonical انتخاب شود. بر این اساس:

1. `EXCHANGE_CENTER` با واحد ورودی Rial/USD و بدون تبدیل ثبت می‌شود.
2. فقط ستون فروش در `FXRate` ذخیره می‌شود؛ ستون خرید خارج از قرارداد canonical فعلی است.
3. `FREE_MARKET` با واحد ورودی Toman/USD تعریف می‌شود و مقدار canonical آن با ضریب دقیق ۱۰ به Rial/USD تبدیل می‌شود. فایل نمونهٔ آزاد موجود نیست؛ این تصمیم قرارداد واحد را می‌بندد، نه ممیزی Feed را.
4. شناسه‌های نوع نرخ `EXCHANGE_CENTER` و `FREE_MARKET` هستند.
5. قرارداد معنایی FX در این سطح بسته شد. Feed profile اجرایی همچنان به اثبات تقویم و provenance منبع نیاز دارد؛ DB-STD-005 نیز به‌دلیل موارد مستقل MarketDaily و ShareCountHistory/CorporateAction همچنان PARTIAL است.

این تغییر فقط مستندات تصمیم را ثبت کرد؛ هیچ کد، ORM، schema، migration، دیتابیس یا داده‌ای تغییر نکرد و هیچ تستی اجرا نشد.


## 12. تصمیم مالک دربارهٔ ستون‌های Close و Final در MarketDaily — 2026-11-19

مالک تأیید کرد که در `saman_price_history.csv` ستون `Close` همان «آخرین قیمت بازار» است و برای استخراج انتخاب می‌شود. ستون `Final` برای نیاز V1 لازم نیست؛ بنابراین نباید استخراج یا در DB ذخیره شود. اختلاف مقادیر این دو ستون در نمونه، دیگر blocker معنایی نیست و نباید باعث استفاده از `Final` به‌عنوان adjusted close یا fallback شود. این تصمیم فقط معنای `Close` و حذف `Final` را تعیین می‌کند؛ واحد/معنای فیلدها بعداً در §15 با تأیید مالک نهایی شد. هویت منبع و روش استخراج CSV همچنان باز هستند. همچنین تا زمانی که نگاشت «آخرین قیمت بازار» به فیلد canonical با معنای عمومی MarketDaily تطبیق داده نشده، نباید آن را بی‌قیدوشرط raw closing price نامید.

این اصلاح فقط مستندات را به‌روزرسانی می‌کند؛ هیچ کد، ORM، schema، migration، دیتابیس یا داده‌ای تغییر نکرده و هیچ تستی اجرا نشده است.


## 13. تصمیم مالک دربارهٔ تک‌قیمت روزانهٔ بازار — 2026-11-19

هدف MarketDaily در V1 ثبت یک قیمت روزانه برای تحلیل‌های آتی است، نه معاملات لحظه‌ای یا بازسازی کامل تابلوی معاملات. بنابراین فقط یک مقدار canonical با مفهوم `market_price` نگهداری می‌شود. در Feed نمونهٔ `saman_price_history.csv` این مقدار از ستون `Close` گرفته می‌شود؛ ستون‌های `Final`، `Open`، `High` و `Low` استخراج یا ذخیره نمی‌شوند. هر رکورد با تاریخ معاملاتی جلالی خود ثبت می‌شود. واحد/scale قیمت بعداً در §15 با تأیید مالک ریال/سهم تعیین شد؛ هویت ناشر CSV و provenance/revision همچنان باید پیش از فعال‌سازی Feed روشن شوند. تصمیم حاضر فقط مستندات را تغییر می‌دهد و مجوز تغییر ORM/schema/migration یا ingestion نیست.


## 14. تصمیم مالک دربارهٔ فیلدهای حجم و تعداد معاملات — 2026-11-19

مالک تأیید کرد `Volume` به معنای حجم معاملات و `No` به معنای تعداد معاملات است؛ هر دو در دامنهٔ استخراج V1 باقی می‌مانند. ستون `Value` برای نیاز V1 لازم نیست و نباید استخراج یا ذخیره شود. بنابراین ورودی روزانهٔ بازار در V1 از نظر داده‌های عددی به یک قیمت (`market_price` از `Close`)، حجم معاملات (`Volume`) و تعداد معاملات (`No`) محدود است. واحد قیمت و حجم در §15 با تأیید مالک تعیین شدند: `Close` ریال/سهم و `Volume` سهم است؛ `No` نیز تعداد معامله است. هویت منبع و روش استخراج CSV همچنان باز است.

این تصمیم فقط مستندات را تغییر می‌دهد؛ هیچ کد، ORM، schema، migration، دیتابیس یا داده‌ای تغییر نکرده و هیچ تستی اجرا نشده است.


## 9.08 تصمیم مالک دربارهٔ کانال دریافت MarketDaily — 2026-11-19

مالک روشن کرد که فایل تاریخچهٔ قیمت بازار را کاربر از طریق اپلیکیشن بارگذاری می‌کند و برای هر شرکت فایل مختص همان شرکت دریافت می‌شود؛ مشابه دریافت سایر گزارش‌های شرکت. بنابراین روش ورود فایل به اپلیکیشن دیگر مجهول نیست و V1 به اتصال مستقیم به وب‌سایت یا API تأمین‌کنندهٔ بیرونی نیاز ندارد.

این تصمیم، «کانال دریافت در اپلیکیشن» را مشخص می‌کند، نه لزوماً «منبع اولیهٔ دادهٔ بازار» را. سایت/نرم‌افزاری که کاربر فایل را از آن تهیه می‌کند، هنوز شناسایی نشده و نباید از header فایل استنتاج شود. همچنین واحد و scale قیمت و حجم، تقویم و معنای دقیق قالب تاریخ، زمان انتشار/دسترس‌پذیری داده و شناسه/رفتار revision یا اصلاحیه همچنان اثبات نشده‌اند. پس این تصمیم blocker مربوط به روش تحویل فایل را می‌بندد، اما برای فعال‌سازی Feed profile کافی نیست.

قواعد دریافت V1:
- هر بارگذاری MarketDaily باید به یک شرکت مشخص متصل باشد؛ فایل مربوط به همان شرکت است.
- company_id انتخاب‌شده باید یکتا resolve شود و با ticker/name داخل فایل، هرگاه موجود است، سازگاری داشته باشد؛ تعارض یا ابهام هویت، کل فایل را متوقف می‌کند.
- mapping ستون‌های نمونهٔ سامان به سایر شرکت‌ها تعمیم خودکار ندارد؛ هر قالب باید با Feed profile معتبر پوشش داده شود.
- بارگذاری کاربر و زمان ingestion باید در provenance/audit ثبت شوند؛ این زمان جایگزین زمان انتشار منبع داده نیست.

این تصمیم در DB-DES-004 §3.9 و DB-STD-004 §10 نیز ثبت شد. فقط مستندات تغییر کردند؛ هیچ کد، ORM، schema، migration، دیتابیس یا تستی تغییر نکرد/اجرا نشد.


## 15. تصمیم نهایی مالک دربارهٔ واحد و معنای MarketDaily — 2026-11-19

مالک تصریح کرد تمام قیمت‌های گزارش‌شده در فایل‌های بازار ریال هستند و سپس معنای حجم را روشن کرد: حجم، تعداد سهام معامله‌شده است؛ نه ارزش ریالی معاملات و نه تعداد دفعات معامله. قرارداد معنایی نمونهٔ `saman_price_history.csv` به‌صورت زیر نهایی می‌شود:

| ستون منبع | معنای پذیرفته‌شده | واحد | تصمیم V1 |
|---|---|---|---|
| `Close` | آخرین قیمت بازار | ریال/سهم | استخراج به `market_price`؛ بدون تبدیل ×۱۰ |
| `Volume` | مجموع تعداد سهام معامله‌شده | سهم | استخراج به فیلد حجم معاملات |
| `No` | تعداد دفعات انجام معامله | معامله | استخراج به فیلد تعداد معاملات |
| `Value` | ارزش کل معاملات روزانه | ریال | استخراج و ذخیره در V1 |

تمایز ابعادی مهم است: `Volume` تعداد سهم است؛ `Value` ارزش ریالی کل معاملات است و از جمع حاصل‌ضرب تعداد سهام هر معامله در قیمت همان معامله به دست می‌آید. `No` شمار معامله‌ها/دفعات اجرا را نشان می‌دهد و با تعداد سهم یکی نیست. `Value` باید همان مقدار گزارش‌شدهٔ منبع باشد؛ از ضرب `Volume` در `Close` بازسازی نشود، زیرا `Close` قیمت پایانی/آخرین قیمت است و الزاماً قیمت تک‌تک معاملات نیست. هیچ‌یک از این فیلدها نباید از دیگری بازسازی یا جایگزین شود.

این تصمیم، ابهام معنایی و واحدی `Close` و `Volume` در نمونهٔ سامان را می‌بندد. بااین‌حال منبع اولیهٔ CSV، تقویم و قالب تاریخ در سطح Feed، هویت ناشر/روش استخراج، زمان انتشار/دسترس‌پذیری و revision همچنان باید پیش از فعال‌سازی Feed profile اثبات شوند. این mapping به فایل‌ها/Feedهای دیگر بدون بررسی مستقل تعمیم داده نمی‌شود.

این مرحله فقط مستندات را تغییر داد؛ هیچ کد، ORM، schema، migration، دیتابیس یا داده‌ای تغییر نکرد و هیچ تستی اجرا نشد.


## 16. تصمیم تکمیلی مالک دربارهٔ ذخیرهٔ Value در MarketDaily — 2026-11-19

مالک اجازه داد ستون `Value` نیز در V1 استخراج و ذخیره شود. بنابراین مجموعهٔ داده‌های عددی نمونهٔ `saman_price_history.csv` برای MarketDaily عبارت است از: `Close` → `market_price` (ریال/سهم)، `Volume` → حجم معاملات (سهم)، `No` → تعداد معاملات (معامله) و `Value` → ارزش کل معاملات روزانه (ریال). `Value` مقدار مستقل گزارش‌شدهٔ منبع است و نباید با ضرب `Volume` در `Close` بازسازی شود؛ `Close` قیمت پایانی/آخرین قیمت است و الزاماً قیمت تک‌تک معاملات تشکیل‌دهندهٔ ارزش روزانه نیست.

`Final`، `Open`، `High` و `Low` همچنان خارج از V1 هستند. تصمیم ذخیرهٔ `Value` فقط برای Feed نمونهٔ سامان ثبت می‌شود و به قالب‌های دیگر بدون ممیزی تعمیم نمی‌یابد. تقویم/قالب تاریخ، منبع اولیه، publication/availability و revision همچنان blocker فعال‌سازی Feed هستند. فقط مستندات تغییر کردند؛ هیچ کد، ORM، schema، migration، دیتابیس یا تستی تغییر نکرد/اجرا نشد.


## 16. تثبیت منبع MarketDaily بر اساس تأیید مالک — 2026-11-19

مالک تأیید کرد که داده‌های مورد استفاده برای `saman_price_history.csv` از طریق سایت کدال (`codal.ir`) و با اسکریپت اختصاصی او دریافت می‌شوند و منبع را معتبر می‌داند. این تأیید به‌عنوان شواهد مالک ثبت می‌شود؛ هویت منبع و روش دریافت دیگر blocker نیستند و نیازی به درخواست اثبات مجدد اعتبار از مالک وجود ندارد.

- منبع اولیه: `CODAL` (`codal.ir`)
- روش دریافت: اسکریپت اختصاصی مالک
- اعتبار منبع: مورد تأیید مالک
- موارد مستقل باقی‌مانده: تقویم و قالب دقیق `J-Date`، زمان انتشار/دسترس‌پذیری، و رفتار revision/اصلاحیه.

جزئیات فنی اسکریپت فقط در صورت نیاز به طراحی adapter یا بررسی سازگاری فنی لازم می‌شود؛ این نیاز به معنی تردید در اعتبار منبع نیست. این اصلاحیه صرفاً مستندات است؛ هیچ کد، ORM، schema، migration، دیتابیس یا تستی تغییر نکرد/اجرا نشد.


## 17. تأیید تقویم و قالب تاریخ MarketDaily — 2026-11-19

مالک تأیید کرد که `J-Date` در `saman_price_history.csv` تاریخ شمسی/جلالی است. قالب متنی مقدارها `YYYY-MM-DD` است؛ نمونه: `1402-01-08`. بنابراین parser این Feed باید اجزای تاریخ را جلالی تفسیر کند و نباید آن‌ها را میلادی فرض کند یا به تاریخ میلادی تبدیل و به‌عنوان تاریخ canonical ذخیره کند.

با این تأیید، blocker تقویم و قالب تاریخ برای نمونهٔ سامان بسته شد. این قرارداد مختص همین Feed است و به سایر منابع تعمیم خودکار ندارد. زمان انتشار/دسترس‌پذیری و رفتار revision/اصلاحیه همچنان بازند. هیچ کد، ORM، schema، migration، دیتابیس یا تستی تغییر نکرد/اجرا نشد.


## 18. تطبیق ممیزی محلی جدید با تصمیم‌های قبلی مالک — 2026-11-19

گزارش محلی تازه در `reply.md` (ممیزی CSV و XLSX؛ تاریخ گزارش ۱۹ نوامبر ۲۰۲۶) برای بعضی فیلدها «UNKNOWN» درج کرده است. این وضعیت صرفاً بیانگر آن است که معنا از خود فایل به‌تنهایی قابل استنتاج نیست؛ این گزارش مشاهده‌ای جدید، تصمیم‌های صریح و قبلی مالک را لغو یا باز نمی‌کند. در ارزیابی آمادگی Feed باید قراردادهای تأییدشدهٔ زیر مقدم باشند:

- MarketDaily نمونهٔ سامان: منبع CODAL و روش دریافت با اسکریپت اختصاصی مالک؛ `J-Date` جلالی با قالب `YYYY-MM-DD`؛ `Close` برابر market_price با واحد ریال/سهم؛ `Volume` برابر تعداد سهام معامله‌شده با واحد سهم؛ `No` برابر تعداد معاملات؛ `Value` برابر ارزش کل معاملات روزانه با واحد ریال و مقدار مستقل منبع. `Final`، `Open`، `High` و `Low` خارج از V1 هستند. این تصمیم‌ها در §14–17 همین سند ثبت شده‌اند.
- بنابراین موارد «منبع اولیه»، «تقویم J-Date»، «واحد/معنای Close و Volume و No و Value» در جدول UNKNOWN گزارش محلی، blockerهای باز این Feed نیستند. مشاهدهٔ اختلاف Close و Final نیز قرارداد انتخاب Close را تغییر نمی‌دهد.
- گزارش تازه برای CSV همان اندازهٔ ۲۴۰۰ بایت و SHA-256 قبلی `d94f27405f257b4010e1d2b7db4a554311484a6dde2b35a9c81c548f381c1413` را ثبت می‌کند؛ در نتیجه این ممیزی از نظر هویت محتوای CSV با نمونهٔ قبلاً بررسی‌شده سازگار است.
- FX: قرارداد قبلاً تأییدشدهٔ `EXCHANGE_CENTER` ورودی Rial/USD، ذخیرهٔ ستون فروش به‌تنهایی و عدم تبدیل است؛ تاریخ canonical جلالی است. گزارش تازهٔ فایل `dollar-history.xlsx` ساختار یک شیت/۱۹ ردیف و headerهای خرید و فروش ریالی را ثبت می‌کند، اما از خود فایل نمی‌تواند نوع نرخ یا منبع را تعیین کند. این UNKNOWNها نباید به‌عنوان رد تصمیم قبلی تلقی شوند. بااین‌حال اتصال قطعی همین artifact به پروفایل EXCHANGE_CENTER و metadata انتشار/دسترس‌پذیری باید در provenance آن ثبت/تطبیق شود. SHA-256 مشاهده‌شده برای این XLSX برابر `eb85250100438335accb06ca1fdf364304887a71e361258b93836d3a90dd6fcf` است.
- موارد مستقلِ واقعاً باز: publication/availability و revision/correction برای MarketDaily؛ provenance و زمان انتشار/دسترس‌پذیری artifact FX؛ نمونه و پروفایل FREE_MARKET؛ و سیاست تکرار/اصلاحیه و تطبیق پیاده‌سازی با قراردادها.

نکتهٔ کیفیت داده: گزارش محلی CSV یک رکورد آماری پرت در Volume/Value/No برای 1402-01-15 علامت زده است، اما خود گزارش نیز تأکید می‌کند این علامت Tukey اثبات خطای منبع نیست. هیچ اصلاح، حذف یا winsorization مجاز نیست؛ مقدار منبع باید بدون دستکاری حفظ شود و این مورد صرفاً diagnostic است. همچنین تاریخ‌های FX در فایل جدید به‌صورت نزولی‌اند و رشتهٔ تاریخ به‌تنهایی تقویم را اثبات نمی‌کند؛ تقویم از قرارداد مالک اخذ می‌شود، نه از استنتاج فایل.

این اصلاحیه صرفاً تعارض وضعیت ممیزی مشاهده‌ای و تصمیم‌های مالک را رفع می‌کند. هیچ کد، ORM، schema، migration، دیتابیس یا داده‌ای تغییر نکرد و تستی اجرا نشد.

## 19. ممیزی سازگاری اسناد و ثبت وضعیت شواهد — 2026-11-20

### 19.1 دامنه، نسخه‌ها و مبنای حقیقت

این تطبیق روی شاخه master در commit مبنای 1ed15d122983ead7bb819060c200b6beceb87809 انجام شد؛ git fetch origin master موفق بود و origin/master همان commit را نشان داد. سه سند تعیین‌شده بررسی شدند: DB-DES-005 §§11–13.9، Master Working Packet §§9.28–9.29، و همین گزارش §§9–18. دو artifact بازار و FX در ریشهٔ repository موجود و tracked هستند. SHA-256 بایت‌های فعلی مستقل محاسبه شد و با hashهای ثبت‌شده برابر است.

ترتیب شواهد: تصمیم صریح مالک برای semantics/mapping؛ مشاهدهٔ مستقل artifact برای خواص فایل؛ سپس UNVERIFIED/BLOCKED برای هر چیزی که این دو اثبات نمی‌کنند. تکرار یک تصمیم در چند سند، شاهد مستقل جدید ایجاد نمی‌کند.

### 19.2 ماتریس تطبیق source of truth

| ID | تصمیم/واقعیت | مقدار جاری | نوع شاهد | اسناد/بخش‌ها | سازگاری و اصلاح |
|---|---|---|---|---|---|
| S01 | منبع MarketDaily | CODAL؛ دریافت با اسکریپت مالک | OWNER-APPROVED؛ artifact نیز مشاهده شد | این گزارش §§16,18؛ DES §13.9؛ Master §9.28 | همسو؛ این تأیید منبع به‌تنهایی زمان انتشار و revision را اثبات نمی‌کند. |
| S02 | CSV و دامنه | ۲۱ رکورد، 1402-01-08 تا 1402-02-12؛ hash d94f27405f257b4010e1d2b7db4a554311484a6dde2b35a9c81c548f381c1413 | ARTIFACT-OBSERVED؛ hash مستقلاً VERIFIED | این گزارش §§10,18,19؛ Master §§9.28,9.30 | hash فعلی match است. |
| S03 | Mapping بازار | Close: قیمت روزانهٔ ریال/سهم؛ Volume: سهم؛ No: تعداد معامله؛ Value: ارزش کل منبع به ریال و مستقل از Close×Volume؛ Final/Open/High/Low خارج V1 | OWNER-APPROVED | این گزارش §§12–18؛ Master §§9.28,9.30 | همسو؛ تصمیم متأخر §16 دربارهٔ Value بر §14 تاریخی مقدم است. |
| S04 | تاریخ بازار | J-Date جلالی، YYYY-MM-DD | OWNER-APPROVED و ARTIFACT-OBSERVED | این گزارش §§17–18؛ DES §13.9؛ Master §9.28 | همسو؛ تاریخ ردیف جای source_published_at نیست. |
| S05 | FX source/type | EXCHANGE_CENTER | OWNER-APPROVED | این گزارش §§11,18؛ Master §§9.28–9.29 | همسو؛ Header به‌تنهایی منبع/type را اثبات نمی‌کند. |
| S06 | FX artifact/mapping | dollar-history.xlsx؛ فقط ستون فروش؛ Rial/USD؛ بدون تبدیل | تصمیم mapping OWNER-APPROVED؛ artifact مشاهده‌شده؛ اتصال artifact به profile UNVERIFIED | این گزارش §§10–11,18,19؛ Master §9.28؛ DES §13.9 | hash eb85250100438335accb06ca1fdf364304887a71e361258b93836d3a90dd6fcf برابر است؛ linkage هنوز لازم است. |
| S07 | FREE_MARKET | ورودی Toman/USD × 10 برای Rial/USD؛ نمونه و audit منبع موجود نیست | تبدیل OWNER-APPROVED؛ artifact/profile BLOCKED | این گزارش §11؛ DES §13.9؛ Master §9.29 | همسو؛ تصمیم واحد مجوز فعال‌سازی یا کپی mapping مرکز مبادله نیست. |
| S08 | سه timestamp provenance | source_published_at، source_available_at و ingested_at مستقل؛ upload/mtime/row date جایگزین دو timestamp منبع نیست | OWNER-APPROVED / guardrail ثبت‌شده | DES §13.9؛ Master §9.29 | همسو؛ مقدار واقعی دو timestamp منبع هنوز اثبات نشده است. |
| S09 | محدودیت hash | SHA-256 برابری بایت را اثبات می‌کند، نه ناشر، profile یا revision | ARTIFACT-OBSERVED limitation / documented | DES §13.9؛ Master §9.29؛ این گزارش §18 | همسو. |
| S10 | Economic keys | Market: Company + تاریخ جلالی؛ FX: تاریخ جلالی + currency pair + rate_type | تصمیم مصوب و مستند | DES §§6,13.7,13.9؛ Master §9.29 | همسو؛ کلید اقتصادی revision ID نیست. |
| S11 | Duplicate/conflict | payload متفاوت روی کلید موجود بدون revision معتبر، conflict/review؛ overwrite و last-arrival-wins ممنوع | guardrail مصوب؛ جزئیات implementation/fingerprint هنوز باز | DES §§13.7–13.9؛ Master §9.29 | همسو؛ final winner/fingerprint scope تصویب نشده. |
| S12 | Revision/correction | evidence معتبر revision و chronology لازم؛ arrival order جانشین نیست | UNVERIFIED / unresolved | DES §§13.7,13.9؛ Master §9.29؛ این گزارش §18 | همسو؛ شناسه یا ranking policy اختراع نشده. |
| S13 | Activation | هیچ Feed صرفاً با سند یا hash، VERIFIED/فعال نمی‌شود | BLOCKED/PARTIAL | این گزارش §18؛ Master §§9.28–9.29؛ DES §13.9 | همسو؛ mapping مصوب معادل production readiness نیست. |
| S14 | Acceptance criteria | DES §11 معیار قرارداد است؛ §13.8 پیشنهاد آزمون است و اجرا نشده؛ §13.7/13.9 الگوریتم revision/fingerprint نهایی نمی‌کنند | متن اسناد مشاهده شد؛ implementation NOT VERIFIED | DES §§11,13.7–13.9؛ Master §9.29 | همسو؛ DES/STD همچنان PARTIAL. |
| S15 | Cross-reference | Master §9.28 به این گزارش §18 و §9.29 به DES §13.9 ارجاع می‌دهد | ARTIFACT-OBSERVED | Master §§9.28–9.29؛ این گزارش §18 | §19 با Master §9.30 و DES §13.10 ارجاع می‌گیرد. |

### 19.3 رفع ناهماهنگی سابقهٔ artifact

§9 گزارش یک inventory تاریخی در 2026-11-19 ساعت 02:10 +03:30 است؛ در آن زمان فایل‌های نمونه tracked نبودند. سپس commit 4d5f7bb46036d393bb3ca5f907e7401889a009e6 در 2026-11-19 ساعت 12:37 +03:30 هر دو artifact را به master افزود. Snapshot §9 حفظ می‌شود. بااین‌حال، گزارهٔ §10.1 که فایل‌ها را در وضعیت فعلی repository ثبت‌نشده می‌خواند کهنه/ناسازگار شده بود. در ممیزی حاضر فایل‌ها از checkout مستقیماً خوانده و hash شدند؛ §10.1 با این نتیجه اصلاح می‌شود. منبع فایل تغییر نکرده است.

| Artifact | مسیر checkout | اندازه | hash مورد انتظار | hash واقعی | نتیجه |
|---|---|---:|---|---|---|
| CODAL MarketDaily | D:\winprojects\analyzer\saman_price_history.csv | 2,400 bytes | d94f27405f257b4010e1d2b7db4a554311484a6dde2b35a9c81c548f381c1413 | d94f27405f257b4010e1d2b7db4a554311484a6dde2b35a9c81c548f381c1413 | VERIFIED (hash equality only)؛ publisher/revision metadata اثبات نشده |
| EXCHANGE_CENTER workbook | D:\winprojects\analyzer\dollar-history.xlsx | 14,349 bytes | eb85250100438335accb06ca1fdf364304887a71e361258b93836d3a90dd6fcf | eb85250100438335accb06ca1fdf364304887a71e361258b93836d3a90dd6fcf | VERIFIED (hash equality only)؛ profile linkage و publisher/revision اثبات نشده |
| FREE_MARKET sample | در checkout موجود نیست | — | — | — | BLOCKED؛ جایگزین انتخاب نشد |

### 19.4 رجیستر نهایی audit و closure

VERIFIED فقط برای چیزی به‌کار می‌رود که مستقلاً مشاهده/محاسبه شده؛ OWNER-APPROVED، ARTIFACT-OBSERVED و UNVERIFIED وضعیت‌های جدا هستند.

| ID | Subject | Evidence/status | Verified result | Remaining gap | Closure condition |
|---|---|---|---|---|---|
| A01 | CODAL source and mapping | OWNER-APPROVED + ARTIFACT-OBSERVED؛ hash VERIFIED | منبع و mapping Close/Volume/No/Value با واحدهای مصوب؛ CSV ۲۱ ردیف و hash برابر | publisher linkage و provenance زمانی | مدرک قابل ردیابی خروجی اسکریپت به CODAL و metadata همان انتشار |
| A02 | CODAL publication/availability | BLOCKED / UNVERIFIED | timestamp منبع در artifact نیست | زمان انتشار رسمی و نخستین availability همان خروجی | مدرک رسمی/قابل استناد و دو timestamp مجزا یا ثبت صریح عدم ارائه |
| A03 | CODAL revision/correction | BLOCKED / UNVERIFIED | revision identity/history در CSV نیست | رفتار اصلاح و بازنشر | evidence دربارهٔ شناسه/chronology اصلاحیه یا تصریح نبود آن؛ conflictها تا آن زمان review |
| A04 | EXCHANGE_CENTER source/artifact linkage | PARTIAL: source OWNER-APPROVED، bytes VERIFIED (hash equality only)، linkage UNVERIFIED | مالک source type را تأیید کرده؛ hash artifact تطبیق شد؛ mapping فقط Sell به Rial/USD | پیوند قابل ردیابی artifact به profile | provenance record/profile reference که همین hash را به profile و source وصل کند |
| A05 | EXCHANGE_CENTER publication/availability | BLOCKED / UNVERIFIED | زمان منبع در workbook نیست | publication و first availability | evidence منبع/ثبت قابل اثبات برای هر دو timestamp؛ mtime/upload/row-date پذیرفته نیست |
| A06 | EXCHANGE_CENTER revision/correction | BLOCKED / UNVERIFIED | workbook revision identity ندارد | رفتار اصلاح/بازنشر | revision evidence/sequence یا تصریح نبود آن؛ payload متعارض review |
| A07 | FREE_MARKET artifact/source audit | BLOCKED | نمونهٔ واقعی در checkout نیست؛ فقط تبدیل Toman/USD ×10 مصوب است | artifact، source، headers، calendar، provenance، revision | نمونهٔ اصلی قابل انتساب و audit مستقل؛ هیچ mappingی از EXCHANGE_CENTER کپی نشود |
| A08 | Provenance timestamp policy | OWNER-APPROVED / documented guardrail | سه timestamp مجزا؛ hash/mtime/upload/row-date جانشین زمان منبع نیست | evidence واقعی timestampهای هر artifact | evidence reference یا UNKNOWN صریح برای هر timestamp؛ implementation verification جدا |
| A09 | Economic-key/conflict policy | PARTIAL | کلیدهای مستند؛ payload متفاوت بدون revision معتبر conflict و overwrite ممنوع | fingerprint scope، duplicate preflight/constraints، revision ranking/winner | تصمیم نسخه‌دار و preflight داده؛ winner حدس زده نشود |
| A10 | Feed activation | BLOCKED / not production-ready | mappingهای معنایی مصوب و دو artifact hash-verified؛ به‌تنهایی activation نیستند | CODAL provenance/revision؛ FX linkage/time/revision؛ FREE_MARKET sample/profile؛ implementation alignment | بستن gateهای Feed و مجوز activation؛ تا آن زمان فعال اعلام نشود |

این رجیستر پیاده‌سازی یا پذیرش Feed را تأیید نمی‌کند. DB-DES-005، DB-STD-005 و بخش مربوط DB-AUD-001 همچنان PARTIAL هستند. هیچ کد، ORM، schema، migration، دیتابیس یا داده‌ای تغییر نکرد و تستی اجرا نشد.

## 20. Current Feed implementation crosswalk — 2026-12-13

- MarketDaily source mapping is now reflected in the current adapter: only J-Date, Ticker, Close, Volume, No and Value are parsed; Open/High/Low/Final are excluded. Close, Volume, No and Value retain their owner-approved meanings/units; Value remains an independent source value and is not reconstructed from Close × Volume.
- MarketDaily and FXRate Jalali unique partial indexes and EXCHANGE_CENTER schema support are present in current models and clean Migration 10 / historical-v9 Migration 11. Owner §9.59 restoration through historical-v9 v13 includes that migration by lineage; the agent did not inspect the database and other environments remain unverified.
- FX XLSX adapter is limited to FREE_MARKET and EXCHANGE_CENTER, selects the sell column, applies ×10 only to FREE_MARKET and keeps source value/unit. The generic ingest_fx_rates service still accepts OPERATIONAL, OFFICIAL, ESTIMATED and MANUAL_OPERATOR through VALID_FX_RATE_TYPES, which exceeds the owner-approved V1 input list. This direct service path requires an explicit Feed-profile guard or a documented owner decision.
- Existing source evidence remains incomplete: MarketDaily publication/availability and revision/correction metadata; source-to-profile linkage and source timestamps for the EXCHANGE_CENTER workbook; authenticated FREE_MARKET artifact/profile; and ShareCountHistory/CorporateAction entry method, effective/announcement dates and provenance.
- The observed EXCHANGE_CENTER workbook hash and owner-approved mapping do not prove publication/availability or revision identity. FREE_MARKET sample remains absent. No Feed is declared VERIFIED or active by this crosswalk.

**Status:** Task 021 / DB-STD-001 and Task 025 / DB-STD-005 remain PARTIAL. This addendum updates implementation evidence only; no Feed activation, code, ORM, schema, migration, database or data change is authorized or performed. No workbook was opened and no tests were run.


---

### Absorbed: DB_ING_008_MARKET_FX_ATOMIC_INGESTION.md

﻿# DB-ING-008 — Market/FX Atomic Ingestion

**Status: PARTIAL.** Market and schema-supported FX ingestion now enforce whole-batch validation, atomic canonical writes, no overwrite, and sanitized failure auditing. EXCHANGE_CENTER persistence is blocked by the existing model constraint; Jalali concurrency uniqueness cannot be guaranteed without a schema migration.

## Implementation

- `src/ingestion/common/atomic.py` commits STARTED separately and durably. It commits FAILED after rollback in a separate transaction. Audit logs contain only controlled diagnostic codes and counts; raw payloads and exception strings are excluded.
- Market CSV ingestion validates all rows and company identities before staging any `MarketDaily`. An invalid row or conflicting key rejects the whole batch. Identical intra-batch and existing payloads are unchanged duplicates. A different payload for an existing Jalali key fails the batch without overwriting.
- FX DTO batches follow the same validation-before-write pattern. Rates are persisted as supplied by the adapter; persistence does not multiply by 10. Invalid rows or any conflict reject the whole batch.
- `Value` is a separate field. MarketDaily writes only `J-Date` identity, ticker-resolved company, `Close`, `Volume`, `No`, and `Value`; Open/High/Low/Final are not written.
- Ingestion result objects expose `records_duplicated` and `records_invalid`. The current `IngestionRun` schema has no dedicated columns for these two counts; they are written as explicit `duplicate_count` and `invalid_count` values in sanitized `error_log`. `records_updated` remains zero because replacement is prohibited.

## Schema and concurrency limitations

1. `FXRate` constraint `chk_fx_rate_type` and `VALID_FX_RATE_TYPES` do not include `EXCHANGE_CENTER`. The service rejects this feed with `SCHEMA_RATE_TYPE_UNSUPPORTED` before canonical writes. Supporting it requires an authorized schema/migration change; no constraint workaround was made.
2. MarketDaily uniqueness covers `(company_id, trade_date)` and FXRate uniqueness covers `(rate_date, currency_from, currency_to, rate_type)`. Jalali writes set the Gregorian date columns to NULL. These constraints therefore do not prevent duplicate Jalali keys under concurrent sessions. Application checks catch sequential replays/conflicts, but cannot claim a race-free uniqueness guarantee. A separately authorized Jalali uniqueness migration is required.
3. `IngestionRun` cannot store duplicate and invalid counts in separate typed fields without schema changes. Current results report them directly and audit `error_log` stores the counts; the legacy counters retain their existing semantics.
4. If both the STARTED audit commit and the fallback FAILED audit commit fail, no durable audit row can be guaranteed. The service raises a sanitized `IngestionAuditError` and has not written canonical data.

## Automated verification

The test suite uses isolated temporary SQLite files under pytest's temporary workspace, not the user's database. Coverage includes valid multirow batches, mixed-validity rejection, intra-batch and existing identical duplicates, intra-batch and existing conflicts, pending-write rollback, commit failure, audit failure, audit counts/status, FX adapter unit preservation, EXCHANGE_CENTER schema rejection, and two independent Sessions observing replay/conflict behavior.

Final verification command: `.\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_task035_final_20261120 src/tests/test_market_fx_atomic_ingestion.py src/tests/test_ingestion_ohlc.py src/tests/test_ingestion_fx.py src/tests/test_market_fx_adapters.py src/tests/test_market_fx_preflight.py` — **61 passed in 78.16s**.

## User acceptance

The owner may run the isolated acceptance fixture suite from the repository root:

```powershell
..\.venv\Scripts\python.exe -m pytest -q src/tests/test_market_fx_atomic_ingestion.py
```

This uses temporary test databases. It does not validate real-database Jalali concurrency or enable EXCHANGE_CENTER persistence.
## Owner acceptance update — 2026-11-20

The owner reports running `.\.venv\Scripts\python.exe -m pytest -q src/tests/test_market_fx_atomic_ingestion.py` with **13 passed in 1.67s**. This accepts the isolated execution suite. Overall status remains **PARTIAL**: the current CheckConstraint does not support EXCHANGE_CENTER, and current constraints do not guarantee concurrent uniqueness for Jalali identities. No ORM/schema/migration/database change is authorized or included here.

## Current-source and migration10 revalidation — 2026-12-13

The two schema limitations stated in the original 2026-11-20 report are historical and are superseded in current repository source:

- FXRate model CheckConstraint and VALID_FX_RATE_TYPES now include EXCHANGE_CENTER. Clean Migration 10 / historical-v9 Migration 11 rebuilds FX constraints to include it.
- MarketDaily and FXRate models now define unique partial indexes on complete Jalali economic identities. Migration 10/11 preflights duplicate and partial tuples, creates these indexes and installs incomplete-tuple guards. The owner-reported restored historical-v9 target at v13 (§9.59) is beyond this migration; other installed environments still need exact owner inventory.
- The current Market CSV adapter accepts only J-Date, Ticker, Close, Volume, No and Value; Open/High/Low/Final are not parsed or persisted. This aligns with the owner-approved MarketDaily V1 mapping.
- The current FX XLSX adapter accepts only FREE_MARKET and EXCHANGE_CENTER, uses the sell observation only, applies exact ×10 only to FREE_MARKET and does not multiply again in persistence.
- The generic ingest_fx_rates service still accepts the broader VALID_FX_RATE_TYPES set, including OPERATIONAL, OFFICIAL, ESTIMATED and MANUAL_OPERATOR. These are outside the owner-approved V1 feed list of FREE_MARKET and EXCHANGE_CENTER. Direct DTO/service callers therefore need an explicit V1 Feed-profile guard; the XLSX adapter alone does not prove the generic API is constrained.

The owner-reported 13-pass Task 035 run is dated 2026-11-20 and predates the Migration 10/11 schema extension. It remains valid evidence for the isolated application-level atomicity suite at that revision, but it is not post-migration acceptance of EXCHANGE_CENTER or Jalali unique-index behavior. The separate owner restore through v13 is migration-lineage evidence for one target, not a substitute for a direct read-only schema inventory or current concurrency test.

**Status:** Task 035 / DB-ING-008 remains PARTIAL. The former missing-EXCHANGE_CENTER and missing-Jalali-index source gaps are superseded; remaining acceptance includes current owner-run post-Migration-10 regression/concurrency evidence, all-environment installed-schema confirmation, and the generic FX service V1 rate-type scope gap. No code, ORM, schema, migration, database or data was changed; no tests or migrations were run for this addendum.


---

### Absorbed: DB_IMP_003_MARKET_FX_PREFLIGHT_VALIDATOR.md

# DB-IMP-003 — Market/FX artifact preflight validator

**Status:** Implemented as a read-only artifact validator; this does not activate or certify feeds for production.

## Implementation

- Reusable module: `src/preflight/market_fx.py`.
- CLI: `python -m src.scripts.market_fx_preflight`.
- Tests: `src/tests/test_market_fx_preflight.py`.
- Usage: `docs/market_fx_preflight.md`.
- Sample output: `database/reports/market_fx_preflight_sample.json`.

The validator computes SHA-256, byte size, type, and Excel worksheet names. MarketDaily validates row widths, the approved Jalali date and numeric fields independently of identity, preserves `Value` independently, and uses a consistent non-empty CSV `Ticker` as `codal_symbol` for economic keys. Missing or inconsistent ticker blocks only the economic-key checks. FX checks the approved Jalali date and sell-rate column only, preserves source cell coordinates and values, uses the approved `EXCHANGE_CENTER` USD/IRR identity, and performs no rate conversion. Duplicate FX keys are checked across worksheets. Both report source identity, publication identity, artifact identity, revision identity, and separate provenance timestamps. The tool makes no database connection and performs no ingestion.

## Current evidence and limitations

The checkout contains the two named artifacts. The FREE_MARKET file scan returned `BLOCKED_NO_SAMPLE`. CODAL and EXCHANGE_CENTER are owner-approved semantic identities, but publisher/profile linkage remains unverified. `source_published_at`, `source_available_at`, and revision identity are `UNKNOWN`; `ingested_at` is `NOT_INGESTED`. A matching artifact hash does not establish publisher identity or revision order. Validation does not imply production readiness.

The validator does not infer FREE_MARKET structure, use `Final/Open/High/Low`, calculate `Volume × Close`, select a winning duplicate, use last-arrival-wins, or convert FX values. Identical duplicate economic rows are warnings; conflicting duplicates fail closed.

## Verification record

Executed `python -m pytest -q src/tests/test_market_fx_preflight.py`: **20 passed in 2.24s**. CLI command: `python -m src.scripts.market_fx_preflight --market saman_price_history.csv --fx dollar-history.xlsx --json-out database/reports/market_fx_preflight_sample.json`; summary: `MarketDaily: WARNING`, `EXCHANGE_CENTER: WARNING`, `FREE_MARKET: BLOCKED`, `Overall: BLOCKED`; exit code **1** as required. MarketDaily read 21 rows and used `Ticker` value `سامان` as `codal_symbol`; EXCHANGE_CENTER read 19 observations from worksheet `Sheet`. FREE_MARKET remains `BLOCKED_NO_SAMPLE`. JSON was regenerated by this CLI at `database/reports/market_fx_preflight_sample.json`.

SHA-256 before and after the test/CLI run matched: `saman_price_history.csv` = `d94f27405f257b4010e1d2b7db4a554311484a6dde2b35a9c81c548f381c1413`; `dollar-history.xlsx` = `eb85250100438335accb06ca1fdf364304887a71e361258b93836d3a90dd6fcf`. No database connection or write occurred. `git diff --check` passed. Exact task files changed: `.gitignore`, `src/preflight/market_fx.py`, `src/scripts/market_fx_preflight.py`, `src/tests/test_market_fx_preflight.py`, `docs/market_fx_preflight.md`, `database/reports/DB_IMP_003_MARKET_FX_PREFLIGHT_VALIDATOR.md`, `database/reports/market_fx_preflight_sample.json`, and `reply.md`. The existing local `prompt.md` change was not part of this task.



## Absorbed source reports — Market/FX provenance and Share history

The complete provenance dossier and canonical share-history design are consolidated verbatim. Source authenticity, publication/revision lineage and owner-supplied artifact chain remain separate from profile configuration and synthetic tests. Manual share history remains an owner-entered, audited append-only workflow; no external actor authentication is inferred.


---

### Absorbed: DB_AUD_011_MARKET_FX_SOURCE_PROVENANCE_DOSSIER.md

> **Historical reference/status as of 2026-11-21:** Any PDF extraction implementation, test command, corpus, or pre-retirement status described here is superseded. Excel/CSV are the supported file inputs, and CODAL PDF extraction is retired. See database/reports/DB_CODAL_RETIRE_001_EXCEL_CSV_ONLY_RETIREMENT.md.

# DB-AUD-011 ? Market/FX source provenance dossier

**Assessment date:** 2026-11-20 (UTC). **Scope:** read-only local source trace plus public-web checks; no owner download script executed; no database access.

## Executive result

Neither source artifact can be linked to a specific publisher record from evidence available in this checkout. The owner-approved source semantics remain recorded locally, but that is not proof of artifact lineage. The local market CSV and FX workbook hashes were computed directly. No source or revision timestamps were fabricated. The official ICE page identifies its currency market view and remittance-market category, but an inspectable 19-date historical record/export was not available in the retrieved page content or project files. A secondary page independently displays a matching 1405-08-28 sell value; it is corroboration only, not source authentication.

## Evidence status and local files

| Artifact | SHA-256 | Bytes | Status |
|---|---|---:|---|
| `saman_price_history.csv` | `d94f27405f257b4010e1d2b7db4a554311484a6dde2b35a9c81c548f381c1413` | 2400 | ARTIFACT_OBSERVED; CODAL source identity LOCALLY_TRACEABLE from owner decision, exact publisher record BLOCKED |
| `dollar-history.xlsx` | `eb85250100438335accb06ca1fdf364304887a71e361258b93836d3a90dd6fcf` | 14349 | ARTIFACT_OBSERVED; EXCHANGE_CENTER identity LOCALLY_TRACEABLE from owner decision, profile linkage UNVERIFIED |

## 1. CODAL / MarketDaily

### Local trace

- The owner-approved CODAL source and custom owner script are mentioned in the project decisions, including `database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md` ?9.30 and `database/reports/DB_DES_005_INGESTION_ATOMICITY_CONTRACT.md` ?13.10. Those entries do not name the script path, endpoint, query, company identifier, publication/TracingNo, or invocation.
- No project-local producer script/configuration references `saman_price_history.csv`. `src/scripts/audit_codal_fiscal_year_metadata.py` contains CODAL search API calls (`https://search.codal.ir/api/search/v1` and `/api/search/v2/q`) for a separate annual filing metadata audit of other issuers. It is not a daily-market downloader and does not reference this CSV. The CODAL acquisition modules in `src/ingestion/codal/` handle financial-report/PDF workflows, not this artifact.
- Thus the exact CODAL endpoint/query and company identifier used by the owner cannot be determined. The official record identity is UNKNOWN; no publication ID was inferred from the ticker/date. The file does not contain publication time, source availability, correction marker, or source revision identifier.
- Transformation classification is BLOCKED: direct official download, transformed extraction, or manual assembly cannot be distinguished without the owner script/input response. Column names and values alone are not proof of acquisition method.
- CSV observed: 12 columns, 21 data rows (CSV lines 2-22), ticker `سامان`, J-Date 1402-01-08 through 1402-02-12. Approved mappings remain `Close`, `Volume`, `No`, `Value`; `Final/Open/High/Low` remain outside the approved mapping; `Value` remains an independent local source field.

### Record-level comparison

No corresponding CODAL record could be selected from official evidence because there is no source ID, page URL, source response, or owner producer manifest. Therefore 0/21 official matches and 0/21 differences are asserted; all 21 outcomes are `NOT_COMPARABLE` / BLOCKED. Each exact local value and CSV line reference is listed in the JSON manifest. No record ID was guessed.

### Market provenance fields

| Field | Value | Status |
|---|---|---|
| `source_identity` | CODAL, as owner-approved semantic source | LOCALLY_TRACEABLE |
| `source_profile` | UNKNOWN | UNKNOWN |
| `source_record_identity` | UNKNOWN | BLOCKED |
| `source_revision_identity` | UNKNOWN | UNKNOWN |
| `source_published_at` | UNKNOWN | UNKNOWN |
| `source_available_at` | UNKNOWN | UNKNOWN |
| `ingested_at` | UNKNOWN; no ingestion audit performed | UNKNOWN |
| `artifact_sha256` | `d94f27405f257b4010e1d2b7db4a554311484a6dde2b35a9c81c548f381c1413` | ARTIFACT_OBSERVED |
| `artifact_created_at` | UNKNOWN; no embedded creation metadata; filesystem time excluded | UNKNOWN |
| `transformation_method` | UNKNOWN | BLOCKED |

## 2. EXCHANGE_CENTER / FX

### Official and local source evidence

- Official public homepage: `https://ice.ir/`. Official market-view page: `https://ice.ir/market-view/currency`. The page identifies the public currency market view under the remittance category and a date label, but the accessible rendering did not expose a historical archive/export or record-level identifiers for the workbook dates.
- The local workbook contains one worksheet `Sheet`; title in A1; headers at row 3; 19 observations in rows 4-22. The local sell field is `Sheet!C3` (sell-rate header, original Persian text preserved in the JSON manifest), selected by the owner for canonical `EXCHANGE_CENTER` USD/IRR without conversion. The exact official source field ID/profile remains UNKNOWN; a visually similar official field does not prove this workbook originated there.
- No project-local FX download/export code or workbook acquisition profile was found. Direct download vs transformed/exported/manual generation cannot be determined. There are no source record IDs or explicit publication/availability/revision fields in the workbook.
- Embedded core properties were observed (`created=2026-11-19 08:07:13`, `modified=2026-11-19 08:12:50`, creator `openpyxl`, lastModifiedBy `Papa`). These are workbook self-asserted properties only (ARTIFACT_OBSERVED), not independent artifact creation evidence and not source publication/availability timestamps. Accordingly `artifact_created_at` remains UNKNOWN.

### Record-level comparison

No dated 19-row official archive/export was retrievable from the official page rendering, and no acquisition manifest exists. Accordingly all 19 official comparisons are `NOT_COMPARABLE` / BLOCKED (0 official exact matches asserted, 0 official differences asserted). Row-by-row dates, original sell values, and workbook cell references are preserved in the JSON manifest.

One public secondary cross-check: the secondary TGJU market page displays a Center-of-Exchange remittance sell value of `1,936,329` on `28 Aban` and the local row `1405-08-28` has sell `1936329`. This is an exact date/value corroboration (INFERRED) only; it does not provide source-profile linkage, an official record ID, or proof that this workbook came from ICE. All other 18 rows have no comparable public record in the sources retrieved for this audit. No unit conversion was performed and buy values were not used as canonical rates.

### FX provenance fields

| Field | Value | Status |
|---|---|---|
| `source_identity` | EXCHANGE_CENTER, as owner-approved source/type | LOCALLY_TRACEABLE |
| `source_profile` | UNKNOWN | UNVERIFIED |
| `source_record_identity` | UNKNOWN | UNKNOWN |
| `source_revision_identity` | UNKNOWN | UNKNOWN |
| `source_published_at` | UNKNOWN | UNKNOWN |
| `source_available_at` | UNKNOWN | UNKNOWN |
| `ingested_at` | UNKNOWN; no ingestion audit performed | UNKNOWN |
| `artifact_sha256` | `eb85250100438335accb06ca1fdf364304887a71e361258b93836d3a90dd6fcf` | ARTIFACT_OBSERVED |
| `artifact_created_at` | UNKNOWN; only self-asserted embedded properties observed | UNKNOWN |
| `transformation_method` | UNKNOWN | BLOCKED |

## Official/public references checked

- CODAL public homepage: `https://www.codal.ir/` (official publication page not identified for the CSV).
- CODAL search endpoint referenced by a separate local fiscal-year audit: `https://search.codal.ir/api/search/v2/q`; NOT verified as the CSV producer endpoint.
- Exchange Center official homepage: `https://ice.ir/`.
- Exchange Center official market view: `https://ice.ir/market-view/currency`.
- Secondary matching rate page: `https://www.tgju.org/%D9%85%D8%B1%DA%A9%D8%B2-%D9%85%D8%A8%D8%A7%D8%AF%D9%84%D9%87-%D8%A7%D8%B1%D8%B2-%D9%88-%D8%B7%D9%84%D8%A7%DB%8C-%D8%A7%DB%8C%D8%B1%D8%A7%D9%86` - used only for one cross-check, never treated as the artifact source.

## Unresolved gaps and exact closure prerequisites

1. **MarketDaily (Task 025 / DB-STD-005):** obtain the original owner script/configuration and exact invocation or a non-secret acquisition manifest linking the CSV SHA-256 to endpoint, query parameters, response, stable CODAL publication/record identifier, and transformations. For the 21-row comparison, obtain the actual official record(s) selected by that evidence; do not derive IDs from symbol/date.
2. **EXCHANGE_CENTER (Task 025 / DB-STD-005):** obtain the original download/export URL or non-secret manifest linking this XLSX hash to the exact official profile/endpoint and parameters, plus an official archive/record set for the 19 dates and any published timestamps/revision indicators.
3. **Task 009 / DB-DES-004:** keep semantic mappings as approved but do not treat them as source-lineage evidence. Resolve source profile, record identity, timestamps, and correction chronology before ingestion readiness; all unresolved timestamps/revisions remain UNKNOWN.

This dossier records evidence acquisition limits, not production readiness. No official source identity for the exact artifacts or ingestion authorization is claimed.



---

### Absorbed: DB_IMPL_003_CANONICAL_SHARE_HISTORY_DESIGN.md

# DB-IMPL-003 — Canonical Share-Count History: V1 Contract and Implementation

**Date:** 2026-11-29  
**Status:** V1 design approved; implementation PARTIAL.
**Scope:** Approved implementation contract and current code/test progress. See §10 for exact implementation files, verification, and remaining UI/owner-test gates.

## 1. Approved owner decisions

The following decisions supersede any conflicting proposal in the earlier design assessment:

1. **Share scope:** store only the total number of shares of the company. Common/preferred shares and individual share classes are out of V1.
2. **Input channel:** share counts are not extracted from CODAL Excel/CSV reports. The user enters them manually through a dedicated UI because the value is obtained from the market board information.
3. **Change recording:** whenever the total share count changes, the user enters a new observation containing the new total and its effective date. Previous observations are retained; they are not overwritten.
4. **History boundary:** only changes from the date the company starts using this software onward are recorded. No historical backfill before that boundary is required.
5. **Calculation:** weighted-average shares are derived at runtime from the manual observations. The weighted average or an adjusted share series is never persisted.

No corporate-action feed or corporate-action extraction is part of V1. The user supplies the resulting total share count directly; the system does not infer share counts from capital increases, splits, ratios, or CODAL narratives.

## 2. Existing behavior and boundary

DB-IMPL-002 introduced a canonical Stage 5 read path. At present, canonical mode deliberately leaves weighted shares unavailable and does not read legacy `ShareCountHistory` or `CorporateAction`. The legacy path still uses those two legacy models and the existing weighted-average builder.

That boundary remains mandatory:

- Canonical mode must read only the new manual canonical share observations.
- Canonical mode must never fall back to legacy share tables.
- The legacy path, legacy tables, existing weighted-average behavior, and EPS/forecast formulas remain unchanged.
- V1 does not create or ingest canonical corporate-action assertions.
- V1 does not link manual observations to `CanonicalReportVersion`: the input is a user-entered operational value, not a CODAL report fact. System recording metadata is sufficient; no source-file provenance is required for this UI field.

## 3. V1 data model and invariants

Implement one dedicated append-only entity, provisionally named `CanonicalShareCountObservation`. Exact physical naming/types must follow the repository's canonical ORM conventions.

| Field | Contract |
|---|---|
| Primary key | Stable surrogate primary key |
| `company_id` | Required FK to the company |
| Effective date | Required validated Jalali year/month/day (or the project's established Jalali date value type); this is the date from which the entered count applies |
| `shares_outstanding` | Required integer count for the whole company; reject fractional values and negative values; preserve an explicit zero distinctly from no observation |
| `recorded_at` | Required server-generated UTC timestamp recording when the user entered the observation; never accept this value from the client |
| `supersedes_observation_id` | Nullable self-reference used only to correct a prior observation; corrections are new records, not in-place edits |

Required constraints and write rules:

- The company must exist and have a valid company identity.
- One active logical observation per company and effective Jalali date after correction resolution.
- Re-entering the same company/date/count as an exact duplicate must be idempotent or return a clear duplicate response; it must not create competing active observations.
- A different count for an already-recorded company/effective date is a correction: create a new immutable observation explicitly superseding the previous one. Do not silently overwrite or use last-write-wins.
- Reject a supersession that targets another company, creates a cycle, supersedes an unrelated date, or creates competing correction branches.
- No hard deletion in the normal UI workflow. An erroneous entry is corrected through a superseding record.
- No `source`, source artifact, CODAL report version, row/cell locator, corporate-action type, capital amount, or ratio is required for this manual field.

The software-start boundary must be enforced. The UI/service must not accept a first observation effective before the company's configured start-of-use date. The exact source of that boundary (company activation date versus a dedicated share-history start date) must be selected consistently with the existing company lifecycle model during implementation; do not invent or silently backfill it.

## 4. UI and manual-entry contract

Provide a company-scoped share-history panel/form, separate from CODAL report upload and extraction.

The minimum user-entered fields are:

- Company (selected in the existing company context; do not ask for a second company selector if context already supplies it).
- Effective Jalali date.
- Total shares outstanding (integer).

The application supplies `recorded_at` automatically. Display the existing observations in effective-date order and make it clear that a new count is effective from its entered effective date onward. Corrections must be explicit and preserve the superseded record in history.

The UI must validate the date, integer format, company/start boundary, and duplicate/correction case before accepting the entry. It must show a clear validation message and must not partially persist an invalid operation.

Future effective dates may be recorded, but they must not affect a calculation until that effective date has arrived. A newly entered observation is not visible to a point-in-time read whose cutoff precedes its `recorded_at`.

## 5. Point-in-time and weighted-average contract

1. Normalize the calculation cutoff to an aware UTC instant using the shared datetime normalization contract.
2. An observation is visible only when `recorded_at <= cutoff`; recording/ingestion time is the availability time for this manual input.
3. Convert the cutoff instant to a Jalali calendar date using the explicit `Asia/Tehran` business timezone. Never use server-local time or compare Jalali components to a Gregorian date.
4. An observation is effective only when its Jalali effective date is on/before the Jalali cutoff date.
5. Resolve a correction only through its explicit supersession chain. A correction recorded after the PIT cutoff must not hide the earlier observation visible at that cutoff. Conflicting branches or cycles fail closed.
6. Use the resulting whole-company share-count observations to derive weighted-average shares at runtime. There are no action events to apply and no corporate-action ratio resolution in V1.
7. Use Jalali elapsed-day arithmetic for weighting. Do not implicitly construct Gregorian dates from Jalali components. Use the project's approved Jalali ordinal/day-span utility; if none exists, implement and test one narrow shared utility before wiring Stage 5.
8. Use half-open intervals `[effective_date, next_effective_date)` and the existing forecast window semantics. Do not persist weighted averages.

**Coverage rule:** the system must not project the first entered count backward. A full-period weighted average is available only when the visible observation history covers the entire requested calculation window from its start. If the first observation becomes effective after the calculation window starts, the full-window weighted average is missing; do not calculate a partial-period average and label it as a full-period value. Missing history remains missing. An explicit zero observation remains distinguishable from missing, although downstream EPS must still apply its existing zero-denominator handling.

## 6. Stage 5 integration contract

- Add an explicit canonical share-history reader/adapter and wire it into canonical Stage 5 only.
- Keep canonical metric bindings and canonical share observations as separate, explicit inputs; neither is inferred from the other.
- Canonical Stage 5 must fail closed on invalid correction chains, invalid Jalali dates, invalid counts, or ambiguous duplicate observations.
- If there is no observation covering the requested period, weighted shares remain unavailable and the existing EPS behavior handles the missing denominator without inventing a value.
- Preserve provenance for the manually entered observations using their observation IDs and `recorded_at` values in the runtime input references/audit detail. This is system-entry audit metadata, not external source provenance.
- Do not change KPI formulas, Stage 5 financial-fact mappings, or the legacy branch.

## 7. Implementation sequence

1. Inspect the current company model/lifecycle fields and canonical ORM conventions. Identify the authoritative company start-of-use boundary; document the selected existing field or add a narrowly scoped field only if none exists.
2. Inspect existing Jalali utilities and tests. Select the established Jalali ordinal/day-span function or implement a small shared utility with leap-year and Nowruz boundary tests. No implicit Gregorian conversion.
3. Add the canonical manual observation ORM entity, constraints, correction lineage, and migration. Before migration, run schema/data preflight and preserve existing legacy share tables untouched.
4. Add a transactional manual-entry service with validation, idempotency, explicit correction/supersession, and server-generated UTC `recorded_at`.
5. Add the company-scoped UI panel/form and ordered history view. Keep it separate from report upload/extraction.
6. Add a canonical PIT query and Stage 5 adapter. It must use only the new canonical manual observations and must never call the legacy share-history query in canonical mode.
7. Integrate the runtime weighted-average calculation, preserve missing-versus-zero, enforce full-window coverage, and keep the result runtime-only.
8. Add tests and update the Master Packet with actual implementation/test evidence. Do not mark the task DONE until the migration, service, UI, canonical Stage 5 path, and regression suite are all complete.

## 8. Required regression tests

- Manual UI/service accepts valid company-total integer observations and rejects invalid Jalali dates, fractional/negative counts, unknown companies, and dates before the software-start boundary.
- `recorded_at` is server-generated and PIT filtering excludes observations recorded after cutoff.
- Future-effective observations are hidden until their effective Jalali date.
- Exact duplicate submissions are idempotent; corrections append a superseding record; old records remain available for earlier PIT cutoffs.
- Cross-company/date supersession, cycles, and competing correction branches fail closed.
- Two active observations for one company/effective date cannot silently compete.
- Whole-company scope only; no class-level share records or corporate-action inputs are required or consumed.
- Missing history stays missing; explicit zero stays distinguishable from missing; first observation is never back-projected.
- A period with incomplete coverage has no full-period weighted average; complete coverage uses exact half-open Jalali day weights, including month/year/Nowruz and leap-year boundaries.
- Canonical Stage 5 reads only canonical manual observations and never falls back to legacy share tables.
- Legacy Stage 5 path and its existing share builder outputs remain unchanged.
- Weighted averages are not persisted and existing EPS/forecast formulas remain unchanged.

## 9. Decisions closed and remaining implementation checks

**Closed by the owner:**
- Whole-company total only; no share-class breakdown in V1.
- User enters share counts manually from market-board information.
- A new observation is entered whenever the total changes, with its effective date; earlier observations are retained.
- No backfill before the company's start of software use.

**Technical contract selected for implementation:**
- Dedicated canonical manual observation entity, not canonical financial facts and not report-version-linked assertions.
- Server-generated UTC recording timestamp for point-in-time visibility.
- Explicit supersession for corrections; append-only history.
- `Asia/Tehran` for Jalali cutoff date; Jalali elapsed-day arithmetic.
- No corporate-action table/feed in V1; the user enters the resulting total directly.
- No legacy fallback, no back-projection, no persisted weighted average.

**Implementation-time verification (not owner approval gates):**
- Confirm the existing company activation/start-of-use field and use it as the no-backfill boundary; if absent, propose the smallest model addition and document it before migration.
- Confirm and reuse the repository's Jalali day-span utility if present; otherwise implement a focused tested utility.
- Confirm the existing UI navigation/form conventions and canonical migration conventions before changing files.
- Do not execute migrations against a real/user database or activate production data without a backup and explicit owner authorization.

DB-IMPL-003 was design complete before implementation began. This document remains the approved V1 implementation contract; implementation progress and remaining gates are recorded in §10.

## 10. Implementation progress — 2026-11-29

**Status: PARTIAL; Stage 5 integration is implemented.** The additive ORM entities `CanonicalShareObservation` and `CompanySoftwareLifecycle` remain the accepted baseline; Migration 11 (`canonical_share_history`) creates them with append-only, software-start boundary, and supersession guards. The existing company model and legacy share tables remain intact. The explicit software-use start date is entered through the company-scoped Tkinter form; no historical dates or share observations were inferred. The transactional entry service validates active company, integer/nonnegative counts, Jalali dates, start boundary, and correction lineage. `record_share_observation()` generates a microsecond-precision UTC timestamp in the application and stores it UTC-naive to preserve the SQLite/SQLAlchemy convention; the database `CURRENT_TIMESTAMP` default remains a fallback for direct inserts. Read/receipt values are normalized to UTC. Service callers own commit.

Added Jalali ordinal/day-span functions and aware-UTC-to-`Asia/Tehran` cutoff conversion in `src/core/jalali.py`, using the installed `jdatetime.date.toordinal()` and `fromgregorian(date=...)` APIs. The installed source documents the ordinal as proleptic Jalali and implements it through the library's calendar conversion; no Gregorian date is assembled directly from Jalali components. `src/forecast/canonical_queries.py` now loads only manual canonical share observations visible at `recorded_at <= cutoff`, filters future-effective values by the cutoff's Tehran Jalali date, validates scope/date/counts, and resolves supersession chains as-of the cutoff. `src/forecast/canonical_adapter.py` calculates the target `FinancialPeriod` average with Jalali half-open day spans, refuses windows without coverage from their first day or before software start, preserves zero, and returns observation IDs/effective dates/recording times. `src/forecast/service.py` supplies that runtime value only in canonical mode, adds its references, and attaches availability/reason/weighting detail to each scenario audit. It never reads or falls back to legacy share tables; the legacy branch is unchanged.

**Files changed in the baseline and this continuation:** `src/models/canonical_share.py` (new baseline); `src/ingestion/share_history.py` (new baseline); `src/ui/share_history.py` (host-menu registration added; standalone root/event loop removed); `src/ui/__init__.py` (new baseline); `src/migrations/runner.py` (new migration 11 baseline); `src/core/jalali.py`; `src/forecast/canonical_queries.py`; `src/forecast/canonical_adapter.py`; `src/forecast/service.py`; `requirements.txt` (add Windows-compatible IANA `tzdata`); `src/tests/test_canonical_share_history.py`; `src/tests/test_jalali_contract.py`; `src/tests/test_canonical_stage5_adapter.py`; `src/tests/test_share_history_ui.py` (new); and migration-version expectations in `src/tests/test_canonical_writer.py`, `src/tests/test_stage1_database_integrity.py`, and `src/tests/test_task017_model_constraints.py`. Documentation: this report, `database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md`, and `reply.md`.

**UI integration limit:** Repository inspection found no desktop application entry point, no navigation builder/menu and no other `Tk()`/`mainloop()` use; `src/ui/share_history.py` was the only UI component. The component now exposes `register_share_history_menu_action(menu, parent)` so a host application can add the screen to its own menu without creating a second root/event loop. There is no host in this checkout to call that hook, so users cannot reach it through an existing application navigation yet. This is the exact remaining UI integration blocker and must not be reported as fully integrated.

**Validation:** The owner executed the complete focused regression command using the project virtual-environment interpreter and reported **405 passed in 712.59s (0:11:52), 0 failed** on 2026-11-29. The exact command and result are recorded in `zErrors.md`. This supersedes the earlier global-interpreter run (397 passed, 8 failed): the successful run used the installed project `tzdata` dependency and includes the fixed Stage 5 provenance-order assertion. The tested suites cover Jalali month/Nowruz/leap boundaries, Tehran midnight cutoff, PIT correction visibility (including two service writes within one second and an intervening cutoff), future-effective filtering, weighted intervals/provenance, missing coverage, zero versus missing, canonical no-legacy-fallback behavior, and host-menu registration. **The owner regression gate is PASS.** Migration 11 was not run against any real/user database; no production observations were seeded. The remaining gate is actual application-host/navigation integration when an application entry point and navigation system exist.

## Host and workflow integration audit ? 2026-11-29

**Status remains PARTIAL.** Repository scan (Python sources, UI package and packaging/entry-point filenames) found no main application entry point, root/navigation builder, menu initializer, scheduled workflow or caller of `register_share_history_menu_action`. `src/ui/__init__.py` is package documentation; `src/ui/share_history.py` is the only Tk screen. The component correctly receives a host parent and creates a `Toplevel`; it does not create another `Tk()` or `mainloop()`. Actual navigation remains unreachable until the application shell calls its registration hook.

| Manual workflow contract | Evidence / status |
|---|---|
| Company isolation | UI offers active companies and scopes list/read/write by selected company; service independently rejects missing/inactive companies. |
| Jalali effective date | Form parses `YYYY-MM-DD`; `validate_jalali_date` verifies actual dates. Model checks only component ranges, so direct SQL can still bypass true calendar validity; database-level enforcement remains a design choice. |
| Software-use start | Explicit company-level field, not inferred from `Company.created_at`; service validates and locks it after an observation, with v11 trigger protection. |
| Append-only/corrections | Service appends, rejects duplicate roots, validates same-company/same-date supersession and only permits one successor; v11 triggers block UPDATE/DELETE and invalid supersession. |
| Duplicate/invalid observations | Service checks active company, exact integer/nonnegative/signed-64 bound, valid date/start boundary, duplicate value and correction lineage; DB has supporting checks/indexes/triggers. |
| User-facing errors | **Confirmed defect fixed:** SQLAlchemy read and persistence errors previously escaped Tk callbacks without a message. `src/ui/share_history.py` now catches `SQLAlchemyError` for company/history loading and both save actions and shows a user-facing storage error. Validation errors remain user-visible. |
| Reachable application action | No current host calls the hook. Contract is: future shell supplies its existing `tk.Menu` and live `tk.Misc` parent and calls `register_share_history_menu_action(menu, parent)` during initialization; shell owns root/event loop/lifecycle/database. |

No host could be integrated because none exists in this checkout. The UI correction changes no schema, service contract or stored data. No test, migration, real DB access, use-start entry or production observation was performed by the agent. Owner-reported 405-pass result remains the latest recorded regression. DB-IMPL-003 remains **PARTIAL** pending an actual host/navigation integration.

## Current migration-lineage and installed-target reconciliation — 2026-12-13

- Current source lineage maps this implementation to clean Migration11 `canonical_share_history` and historical-v9 Migration12 `canonical_share_history_after_legacy_v9`.
- The owner-reported restored target inventory in Master Packet §9.59 reaches historical-v9 v13 but explicitly reports all current canonical share-history tables absent. Therefore that restore does not establish that this Task's historical Migration12 was applied; do not infer installation from the version number alone.
- The owner 405-pass regression is fixture/test evidence for service, PIT, Stage5 weighted-share and menu-hook behavior. It is not installed-schema evidence and does not create production observations.
- The application checkout still has no root/navigation host; `register_share_history_menu_action()` remains a registration hook awaiting an actual host.

**Status remains PARTIAL.** Any deployment of clean Migration11 / historical-v9 Migration12 requires target-specific read-only inventory, verified backup/preservation review and explicit owner authorization. No migration or database was run/accessed by the agent.


## Absorbed source reports — Jalali Market/FX query contract evolution (2026-12-21)

The complete source documents below are preserved verbatim in chronological order. DB-DES-068 is the latest consolidated draft (query version 1.0.0-draft.4), not an approved Registry entry. Earlier contracts/reviews remain historical evidence and must not be treated as independent current specifications. Admission remains blocked; G2/F-05 and Task 041 AC8 remain governed by the Master Packet and current W7 disposition.


---

### Historical source: DB_DES_061_MARKET_FX_INVARIANT_SOURCE_EVIDENCE_RECONCILIATION_2026-12-21.md

# DB-DES-061 — Market/FX Invariant Source Evidence Reconciliation

تاریخ: 2026-12-21  
وضعیت: SOURCE-REVIEWED REFINEMENT — G2 OPEN; LIVE SCHEMA UNVERIFIED  
دامنه: تطبیق دقیق migration DDL، Market/FX ingestion code و candidateهای منتخب DB-DES-060  
مراجع: DB-DES-054، DB-DES-055، DB-DES-056، DB-DES-060؛ `src/migrations/runner.py`؛ `src/ingestion/market/*`؛ `src/ingestion/fx/*`؛ `src/ingestion/service.py`

## 1. نتیجهٔ اجرایی

بازبینی مستقیم source، شواهد Market/FX را دقیق‌تر کرد؛ اما هنوز هیچ candidate واجد شرایط promotion به executable G2 نیست.

**Market Jalali identity**
- clean migration v10 / historical-v9 v11: partial unique indexهای natural key و triggerهای INSERT/UPDATE برای رد tuple ناقص.
- clean migration v12 / historical-v9 v13: triggerهای INSERT/UPDATE برای اعتبار واقعی اجزای تاریخ جلالی؛ tuple کاملاً absent برای Market/FX مجاز است، tuple partial یا invalid رد می‌شود.
- Market ingestion نیز تاریخ جلالی را با helper معتبر می‌سنجد و هویت اقتصادی ticker/date را در batch کنترل می‌کند.
- migrationهای v10 و v12 پیش از افزودن guardها دادهٔ موجود را بررسی می‌کنند؛ این preflight فقط شاهد وضعیت در زمان اجرای migration است و جایگزین inventory فعلی یا query تاریخی نیست.

**FX rate/date**
- مسیر `ingest_fx_rates` نرخ را finite و مثبت، precision را محدود، rate_type را allowlist، و هویت تاریخ را به‌صورت یکی از Jalali کامل یا Gregorian date الزام می‌کند؛ ترکیب مبهم هر دو رد می‌شود.
- migration v10/historical-v9 v11، rate_type domain، Jalali natural-key uniqueness و partial-tuple trigger را اضافه می‌کند.
- migration v12/historical-v9 v13، اعتبار واقعی Jalali date و complete/absent بودن tuple را با trigger پوشش می‌دهد.
- از source بررسی‌شده، SQLite trigger یا CHECK برای positivity/finite بودن FX rate اثبات نشد؛ این قاعده در write path است. نباید آن را constraint دیتابیسی معرفی کرد.
- validator مستقل `src/ingestion/fx/validator.py` در برابر مسیر اصلی `ingest_fx_rates` شاهد ضعیف‌تری است: آن validator به‌تنهایی همهٔ کنترل‌های finite/precision/date ambiguity را پوشش نمی‌دهد؛ قرارداد candidate باید به مسیر اصلی persistence ارجاع دهد.

## 2. Exact migration evidence

### 2.1 Migration 10 — clean v10 / historical-v9 v11

تابع `_apply_market_fx_approval_scope_schema`:
1. پیش‌نیازهای جدول‌های Market/FX و canonical را بررسی می‌کند.
2. duplicate Market natural keys و FX Jalali natural keys را پیش از ساخت index رد می‌کند.
3. وجود tupleهای Jalali نیمه‌پر را در هر دو جدول رد می‌کند.
4. `uq_market_daily_jalali_identity` را روی (company_id, jalali_year, jalali_month, jalali_day) با شرط non-NULL بودن هر سه جزء ایجاد می‌کند.
5. `uq_fx_jalali_identity` را روی (jalali_year, jalali_month, jalali_day, currency_from, currency_to, rate_type) با همان شرط ایجاد می‌کند.
6. برای هر جدول، triggerهای INSERT و UPDATE ایجاد می‌کند تا tuple نیمه‌پر را با `JALALI_IDENTITY_INCOMPLETE` رد کنند.
7. rate_type table rebuild/check را برای fx_rates و fx_conversion_rules اجرا می‌کند.

### 2.2 Migration 12 — clean v12 / historical-v9 v13

تابع `_apply_valid_jalali_and_derived_input_guards`:
1. وجود ستون‌های Jalali مورد نیاز را بررسی می‌کند.
2. برای Market/FX، tuple کاملاً absent را می‌پذیرد، اما tuple partial یا تاریخ نامعتبر را پیش از نصب guard رد می‌کند.
3. triggerهای INSERT و UPDATE با predicate تاریخ جلالی معتبر می‌سازد.
4. بنابراین migration v10 صرفاً completeness را می‌بندد؛ اعتبار تقویمی واقعی در v12 اضافه می‌شود.

این توصیف، source migration است؛ اثبات وجود/بدنهٔ triggerها در فایل دیتابیس مالک نیست.

## 3. Service/write-path evidence

| Domain | Established admission rule | Not established |
|---|---|---|
| Market | valid Jalali components; ticker/date economic key; ticker/company identity; close/value finite and precision-bounded; volume/trade_count integer and bounded; no overwrite/conflicting duplicate | algebraic OHLC relation is not invoked in the inspected CSV adapter/persistence path; all historical rows comply |
| FX | finite positive rate; rate precision bounds; supported rate_type; exactly one valid date identity path; non-empty bounded currency pair; duplicate/conflict handling | DB-level positivity constraint; historical compliance before service enforcement |

توجه: تابع مستقل `is_valid_ohlc_row` وجود دارد، اما در `load_ohlc_csv_rows` و مسیر `ingest_ohlc_csv` بررسی‌شده فراخوانی نمی‌شود. وجود helper به معنی enforce شدن OHLC algebra در persistence نیست.

## 4. G2 candidate disposition

| Candidate | Disposition | Remaining requirement |
|---|---|---|
| Market Jalali tuple completeness | Source semantics substantially established; not yet REGISTRY_APPROVED | exact query/result contract; legacy scope; synthetic vectors; live trigger proof remains separate |
| Market Jalali calendar validity | Source semantics substantially established | same as above; explicitly distinguish all-NULL from partial/invalid |
| Market natural-key uniqueness | Native partial UNIQUE control | schema inventory + integrity/catalog; do not duplicate as business query without independent reason |
| FX Jalali tuple completeness/calendar validity | Source semantics substantially established | exact query/result contract; Gregorian-vs-Jalali identity semantics; legacy scope; synthetic vectors |
| FX Jalali natural-key uniqueness | Native partial UNIQUE control | schema inventory + integrity/catalog; do not duplicate as business query |
| FX positive finite rate | Write-path rule only in reviewed sources | cutoff and historical retroactivity/exception policy; query contract |
| FX rate_type domain | Migration CHECK/rebuild source | exact live DDL inventory; native control rather than duplicate business query |
| Market OHLC algebra | Not enforced in inspected persistence path | owner policy decision before any invariant is defined |

## 5. Safe next step

گام بعدی می‌تواند طراحی synthetic-only query contract برای tuple completeness/calendar validity باشد، اما فقط پس از تثبیت:
- آیا query باید فقط rows دارای حداقل یک Jalali component را ارزیابی کند؟
- رفتار رکوردهای Gregorian-only FX چگونه در result schema بازتاب یابد؟
- آیا بررسی صرفاً current-state است یا فقط از cutoff migration v12/v13 به بعد؟
- برای رکوردهای تاریخی پیش از cutoff چه نتیجه‌ای باید INDETERMINATE بماند؟

بدون این مرزبندی‌ها، expected result و comparator نباید نوشته شوند. در صورت نبود تصمیم قابل استنتاج از قراردادهای موجود، candidate به OWNER_POLICY_REQUIRED برمی‌گردد.

## 6. Gate and safety boundary

- G2: OPEN; no executable query_id, SQL registry entry, expected result or comparator created.
- Phase B: NOT READY.
- Historical-v9 v28 forward upgrade remains HOLD; no v29 allocation or execution.
- No operational database, backup, WAL/SHM or snapshot was opened.
- No SQLite query, migration, application, or test was run.
- No source code, schema, migration, trigger or data was changed.
- This is source-only evidence reconciliation from GitHub master.



---

### Historical source: DB_DES_062_MARKET_FX_JALALI_CURRENT_STATE_QUERY_CONTRACT_V1_2026-12-21.md

# DB-DES-062 — Market/FX Jalali Current-State Query Contract V1

تاریخ: 2026-12-21  
وضعیت: QUERY CONTRACT DRAFT — SYNTHETIC-ONLY; NOT REGISTRY-APPROVED  
مراجع: DB-DES-060، DB-DES-061، `src/migrations/runner.py`، `src/models/market.py`، `src/models/fx.py`، `src/ingestion/common/parsing.py`

## 1. هدف و محدودیت ادعا

این قرارداد کوچک‌ترین بررسی قابل‌تعریف را برای سه جزء تاریخ جلالی در دو جدول `market_daily` و `fx_rates` مشخص می‌کند. قرارداد صرفاً وضعیت فعلی ردیف‌های موجود در یک fixture مصنوعی را طبقه‌بندی می‌کند.

این query contract:
- دربارهٔ تاریخچهٔ زمان درج ردیف، زمان اجرای migration یا رعایت قاعده در لحظهٔ write ادعایی ندارد.
- cutoff migration v12/v13 را به cutoff داده تبدیل نمی‌کند.
- دادهٔ Gregorian-only در FX را تخلف نمی‌داند.
- دربارهٔ صحت نرخ FX، OHLC، uniqueness، approval یا سایر business invariantها داوری نمی‌کند.
- برای اجرای operational یا اتصال به DB واقعی مجوز صادر نمی‌کند.

**Query identity پیشنهادی:** `G2.MARKET_FX.JALALI_TUPLE_CURRENT_STATE`  
**Contract version:** `1.0.0-draft.1`  
**Admission state:** `CONTRACT_READY_FOR_REVIEW`؛ نه REGISTRY_APPROVED.

## 2. Scope و semantics

### 2.1 جداول و ستون‌ها

| Table | Stable row key | Date components |
|---|---|---|
| `market_daily` | `market_data_id` | `jalali_year`, `jalali_month`, `jalali_day` |
| `fx_rates` | `fx_rate_id` | `jalali_year`, `jalali_month`, `jalali_day` |

نام‌ها با model source فعلی تطبیق داده شده‌اند. پیش از هر اجرای واقعی باید schema inventory مستقل وجود و type ستون‌ها را تأیید کند. عدم وجود جدول/ستون یا type ناسازگار، نتیجه را BLOCKED می‌کند؛ query نباید schema را تعمیر کند.

### 2.2 طبقه‌بندی دقیق هر ردیف

| Tuple state | Classification | Meaning |
|---|---|---|
| هر سه مقدار NULL | `NOT_APPLICABLE` | فاقد Jalali tuple؛ برای Market/FX مجاز است. FX ممکن است Gregorian `rate_date` داشته باشد. |
| دقیقاً یک یا دو مقدار NULL | `VIOLATION` | tuple ناقص |
| هر سه مقدار موجود و تاریخ جلالی معتبر | `COMPLIANT` | tuple کامل و تقویم‌وار معتبر |
| هر سه مقدار موجود ولی تاریخ جلالی نامعتبر | `VIOLATION` | tuple کامل با تاریخ نامعتبر |

اعتبار تاریخ باید با تابع معتبر پروژه `is_valid_jalali_components(year, month, day)` یا پیاده‌سازی مستقلِ اثبات‌شدهٔ معادل تعیین شود؛ range check سادهٔ ماه 1..12 و روز 1..31 کافی نیست. نوع هر سه مقدار باید integer واقعی باشد؛ Boolean، float، رشته یا coercion ضمنی پذیرفته نیست.

### 2.3 FX Gregorian identity

اگر هر سه Jalali component برابر NULL باشند، ردیف FX از این query مستثنا است، صرف‌نظر از `rate_date`. این query اعتبار `rate_date` را ارزیابی نمی‌کند. اگر هر Jalali component وجود داشته باشد، tuple باید کامل و معتبر باشد. ترکیب Gregorian+Jalali ambiguity در سطح write path کنترل می‌شود و در این قرارداد عمداً بررسی نمی‌شود؛ برای آن candidate جداگانه لازم است.

## 3. Query behavior (design only)

Query ثابت و allowlisted برای هر جدول فقط این ستون‌ها را انتخاب می‌کند:
- stable row key
- jalali_year
- jalali_month
- jalali_day

Predicate انتخاب:
`jalali_year IS NOT NULL OR jalali_month IS NOT NULL OR jalali_day IS NOT NULL`

ترتیب قطعی: stable row key صعودی. ردیف‌های all-NULL در خروجی query نیستند و شمارش‌شان نیز از این query قابل استنتاج نیست. SQL در این سند به‌عنوان متن اجرایی Registry ثبت نشده؛ implementation مجاز باید statement ثابت داخلی داشته باشد و SQL دلخواه را از ورودی نپذیرد.

دو scan مستقل انجام می‌شود: یکی برای `market_daily` و دیگری برای `fx_rates`. هیچ JOIN یا cross-table inference لازم نیست.

## 4. Typed input contract

V1 هیچ پارامتر داده‌ای ندارد. ورودی مجاز فقط انتخاب ثابت query_id و version است:
- `query_id`: exact enum؛
- `query_version`: exact supported version;
- `database_connection`: اتصال تزریق‌شده توسط harness مجاز، نه مسیر فایل دلخواه.

هرگونه table name، column name، SQL fragment، WHERE clause، comparator یا filesystem path از caller رد می‌شود. در صورت نبود schema capability لازم، نتیجه BLOCKED است. اتصال عملیاتی در این draft مجاز نیست.

## 5. Result contract

Result envelope پیشنهادی:

| Field | Type | Required | Meaning |
|---|---|---:|---|
| `query_id` | exact string | yes | شناسهٔ این قرارداد |
| `query_version` | exact string | yes | نسخهٔ قرارداد |
| `scope` | enum | yes | `SYNTHETIC_CURRENT_STATE` در تست‌ها |
| `status` | enum | yes | `PASS`, `VIOLATION`, `BLOCKED`, `ERROR`, `INDETERMINATE` |
| `tables` | array[2] | yes | خروجی مجزای Market و FX |
| `total_violations` | nonnegative integer | yes | مجموع violationها |
| `evidence_class` | enum | yes | `SYNTHETIC_ONLY` |

هر table result دقیقاً شامل `table_name`, `rows_scanned`, `compliant_count`, `not_applicable_count`, `violations[]` است. هر violation دقیقاً شامل `row_key`, `reason_code`, `year`, `month`, `day` است. reason_code فقط یکی از `JALALI_TUPLE_INCOMPLETE` یا `JALALI_DATE_INVALID` است. violationها بر اساس row_key صعودی مرتب می‌شوند.

`rows_scanned = compliant_count + not_applicable_count + violation_count` برای هر جدول باید برقرار باشد؛ در این query rows_scanned فقط ردیف‌های انتخاب‌شده (حداقل یک component غیرNULL) است، بنابراین not_applicable_count باید صفر باشد. این شمارش invariant داخلی result است، نه ادعای count کل جدول. اگر implementation نتواند شمارش‌ها را کامل و سازگار تحویل دهد، status=ERROR.

Status derivation:
- هر violation وجود داشته باشد: `VIOLATION`.
- هر دو scan موفق، بدون violation و با capability کامل: `PASS`.
- schema/table/column/type/required capability missing: `BLOCKED`.
- execution exception یا malformed output: `ERROR`.
- cutoff/lineage/temporal claim requested but unavailable: `INDETERMINATE`.

PASS فقط به معنای tuple validity در current-state synthetic fixture است؛ نه تأیید migration، نه historical compliance و نه operational readiness.

## 6. Comparator

Comparator پیشنهادی: `EXACT_VIOLATION_SET` (فقط پس از تأیید اینکه این enum در allowlist DB-DES-039 وجود دارد). Equality روی مجموعهٔ مرتب‌شدهٔ tupleهای:
`(table_name, row_key, reason_code, year, month, day)`
است. Count-only comparison کافی نیست. هیچ tolerance عددی یا fuzzy comparator مجاز نیست.

تا زمان تطبیق با allowlist واقعی DB-DES-039، comparator در وضعیت pending است و promotion ممنوع می‌ماند.

## 7. Synthetic regression matrix (required)

حداقل fixtureهای مستقل زیر لازم‌اند؛ expected outputs باید مستقیماً از همین قرارداد مشتق شوند و هر case مستقل باشد:

1. Market all-NULL Jalali tuple → not selected; no violation.
2. FX all-NULL Jalali tuple with Gregorian date → not selected; no violation.
3. Market year present, month/day NULL → incomplete violation.
4. FX year+month present, day NULL → incomplete violation.
5. Market complete valid leap/non-leap boundary dates → compliant.
6. FX complete valid Jalali dates → compliant.
7. Month 0, month 13, day 0, day 32 → invalid violation.
8. Esfand 30 in a non-leap year → invalid violation.
9. Esfand 30 in a leap year → compliant.
10. Non-integer or Boolean component injected through a synthetic malformed fixture → ERROR/BLOCKED according to adapter type contract; never coerce.
11. Missing table/column or incompatible declared type → BLOCKED.
12. Query exception / truncated result / duplicate result key → ERROR.
13. Deterministic ordering across repeated runs → exact same violation set/order.
14. Query read-only proof: DDL/DML denied, attached DB rejected, arbitrary SQL/path rejected.

Synthetic fixture builder must use private in-memory SQLite or a private temporary directory with the existing Task039 isolation policy. No operational paths, backup paths, WAL/SHM or user-supplied DB path.

## 8. Unresolved policy / admission blockers

1. **Historical cutoff:** v12/v13 is migration source introduction, not row-level timestamp. This contract therefore makes no historical claim. Any future historical audit requires independent row provenance/cutoff policy.
2. **FX mixed date identity:** current ingestion rejects simultaneous Jalali and Gregorian date identity, but existing schema allows both columns. This query intentionally does not evaluate that semantic rule. Owner policy/source evidence required for a separate candidate.
3. **Comparator allowlist:** confirm exact comparator identifier from DB-DES-039 before registry promotion.
4. **Schema compatibility:** exact live schema remains unverified; Task039 synthetic inventory can support a synthetic harness only.
5. **Read-only runtime proof:** must be implemented and tested before any query implementation can be admitted.

## 9. Acceptance criteria for this design step

- Table/key/column identities match current model source.
- All-NULL, partial, valid complete and invalid complete states are unambiguous.
- Gregorian-only FX is explicitly non-applicable, not a violation.
- Query does not claim historical compliance or migration cutoff.
- Result schema and deterministic violation ordering are defined.
- Synthetic positive/negative/boundary/error cases are specified.
- No operational query, migration, DB read/write or application code is authorized.

## 10. Gate disposition

- G2: OPEN — query contract drafted; no query implementation or executable Registry entry.
- DB-DES-060 admission criteria: partially addressed; comparator and independent review remain open.
- DB-DES-061 source evidence: refined by this contract, without live schema proof.
- Phase B: NOT READY.
- Historical-v9 v28 forward upgrade: HOLD; no v29 allocation or execution.
- No operational database, backup, WAL/SHM or snapshot accessed.
- No SQL executed and no tests run.
- No application, model, migration or schema code changed.



---

### Historical source: DB_DES_063_MARKET_FX_JALALI_QUERY_CONTRACT_REVIEW_V1.md

# DB-DES-063 — Review of Market/FX Jalali Query Contract V1

تاریخ: 2026-12-21  
وضعیت: INDEPENDENT DESIGN REVIEW — BLOCKED FOR ADMISSION  
مبنای بررسی: DB-DES-062 (commit 2911299112f0baa0282ec15eb5fa4a1fb2018a89)

## 1. دامنه

این بازبینی فقط سازگاری داخلی قرارداد DB-DES-062، شفافیت طبقه‌بندی و کفایت معیارهای تست مصنوعی را بررسی می‌کند. هیچ دیتابیس عملیاتی یا backup باز نشده؛ SQL اجرا نشده؛ کد، schema، migration یا داده تغییر نکرده است.

## 2. یافته‌های لازم‌الاصلاح

### F-01 — شمارش NOT_APPLICABLE در result envelope

Predicate قرارداد فقط ردیف‌هایی را انتخاب می‌کند که حداقل یکی از سه جزء Jalali غیرNULL باشد. بنابراین در خروجی query، ردیف all-NULL وجود ندارد و not_applicable_count الزاماً صفر است. در عین حال طبقه‌بندی all-NULL به NOT_APPLICABLE تعریف شده است.

**اصلاح لازم:** معنای شمارش‌ها را صریح کنید. یکی از دو گزینه باید انتخاب شود:
- خروجی query فقط ردیف‌های دارای حداقل یک جزء غیرNULL را طبقه‌بندی کند؛ در این حالت not_applicable_count حذف یا به‌طور ثابت صفر و خارج از شمارش rows_scanned تعریف شود؛ یا
- query تمام ردیف‌ها را بخواند و all-NULLها را نیز بشمارد.

برای حفظ کمینه‌بودن scan، گزینه اول ترجیح دارد؛ اما نباید all-NULL را هم‌زمان به‌عنوان طبقه‌بندی خروجی و ردیف حذف‌شده معرفی کرد.

### F-02 — نوع runtime اجزای تاریخ و reason code

قرارداد می‌گوید Boolean، float، رشته و coercion ضمنی پذیرفته نیست؛ اما reason_codeهای تعریف‌شده فقط tuple ناقص و تاریخ نامعتبر را پوشش می‌دهند. همچنین وضعیت نهایی برای fixture دارای نوع نامعتبر بین ERROR و BLOCKED باز گذاشته شده است.

**اصلاح لازم:** مرز را مشخص کنید:
- ناسازگاری declared schema/type با capability قرارداد → BLOCKED؛
- مقدار runtime غیر integer واقعی در یک ردیف → VIOLATION با reason code مستقل، یا ERROR فقط اگر adapter نتواند مقدار را به‌صورت lossless تشخیص دهد.

پیشنهاد: reason code مستقل `JALALI_COMPONENT_TYPE_INVALID` و status برابر VIOLATION، مشروط به اینکه مقدار خام بدون coercion قابل تشخیص باشد. Boolean باید جداگانه رد شود، چون در Python زیرکلاس int است.

### F-03 — پوشش expected-result برای ۱۴ گروه تست

گروه‌های تست فعلی، سناریوها را نام می‌برند اما expected result دقیق و قابل مقایسه برای همه موارد ارائه نمی‌کنند؛ به‌ویژه type-invalid، schema capability failure، truncated result و duplicate key.

**اصلاح لازم:** برای هر case یک ورودی fixture و expected envelope دقیق ثبت شود؛ status، شمارش‌ها، violation tupleها و reason codeها باید مشخص باشند. تست comparator نباید صرفاً count را مقایسه کند.

### F-04 — comparator و admission

DB-DES-062، `EXACT_VIOLATION_SET` را فقط به‌صورت پیشنهاد مطرح می‌کند و تأیید آن را به allowlist در DB-DES-039 موکول کرده است. در این بازبینی، محتوای allowlist منبع به‌طور مستقل در دسترس و قابل تأیید نبود.

**Disposition:** comparator تأیید نشده باقی می‌ماند. هیچ نام comparator جایگزینی حدس زده یا به allowlist نسبت داده نمی‌شود. پیش از promotion باید متن authoritative DB-DES-039 و نسخه/شناسه دقیق comparator با سند تطبیق داده شود.

### F-05 — read-only proof

شرح تست read-only در DB-DES-062 معیار هدف را بیان می‌کند، نه شواهد اجرای واقعی. باید در harness مصنوعی اثبات شود که query فقط از statement ثابت استفاده می‌کند، DDL/DML و ATTACH رد می‌شوند و ورودی caller نمی‌تواند SQL یا path دلخواه تزریق کند.

**Disposition:** تا ارائه شواهد runtime، read-only proof باز است.

## 3. تصمیم بازبینی

- DB-DES-062 برای ادامه طراحی مناسب است، اما برای promotion به Registry اجرایی آماده نیست.
- F-01 تا F-03 باید در نسخه بعدی قرارداد با expected outputs صریح اصلاح شوند.
- F-04 نیازمند تطبیق مستقیم با allowlist authoritative DB-DES-039 است.
- F-05 نیازمند harness و تست مصنوعی read-only است.
- این بازبینی هیچ query اجرایی یا Registry entry تصویب نمی‌کند.

## 4. گیت

- G2: OPEN.
- Query admission: NOT APPROVED.
- Phase B: NOT READY.
- Historical-v9 v28 forward-upgrade: HOLD.
- هیچ Taskی بر اساس این بازبینی DONE اعلام نمی‌شود.



---

### Historical source: DB_DES_064_MARKET_FX_JALALI_QUERY_EXPECTED_RESULT_MATRIX_V1.md

# DB-DES-064 — Market/FX Jalali Query Expected-Result Matrix V1

تاریخ: 2026-12-21  
وضعیت: DESIGN SUPPLEMENT — SYNTHETIC EXPECTATIONS; NOT IMPLEMENTATION OR REGISTRY APPROVAL  
مراجع: DB-DES-060، DB-DES-061، DB-DES-062، DB-DES-063، DB-DES-041 §5

## 1. هدف و رابطه با اسناد قبلی

این سند F-01 تا F-04 بازبینی DB-DES-063 را در سطح قرارداد طراحی پاسخ می‌دهد. این سند مکمل DB-DES-062 است و آن را به‌صورت خاموش بازنویسی نمی‌کند. هر پیاده‌سازی آینده باید این supplement و نسخهٔ اصلی قرارداد را با هم رعایت کند؛ پیش از implementation، نسخهٔ یکپارچه و immutable قرارداد باید صادر شود.

هیچ SQL اجرا نشده، هیچ تستی اجرا نشده و هیچ database/backup/WAL/SHM باز نشده است. این سند فقط expected resultهای مصنوعی را تثبیت می‌کند.

## 2. اصلاح قطعی Result semantics (رفع F-01)

Predicate قرارداد فقط ردیف‌هایی را انتخاب می‌کند که حداقل یکی از سه Jalali component آن‌ها non-NULL باشد. بنابراین:
- ردیف all-NULL اصلاً وارد result stream نمی‌شود.
- `not_applicable_count` از table result حذف می‌شود؛ مقدار صفرِ ساختگی نیز گزارش نمی‌شود.
- `rows_scanned` دقیقاً تعداد ردیف‌های انتخاب‌شده و طبقه‌بندی‌شده است، نه تعداد کل ردیف‌های جدول.
- برای هر جدول: `rows_scanned = compliant_count + len(violations)`.
- ردیف‌های all-NULL و Gregorian-only FX در این query coverage ندارند؛ PASS دربارهٔ آن‌ها ادعایی نمی‌کند.
- `table_result` دقیقاً شامل `table_name`, `rows_scanned`, `compliant_count`, `violations[]` و `selection_scope` است؛ مقدار selection_scope برابر `NON_NULL_JALALI_TUPLE_ONLY`.

## 3. اصلاح type semantics (رفع F-02)

### 3.1 Declared schema در برابر runtime storage class

- نبود table/column یا declared column type ناسازگار با قرارداد schema → `BLOCKED`؛ query اجرا نمی‌شود.
- وجود ردیف با component دارای SQLite runtime storage class غیر INTEGER (TEXT یا REAL) → `VIOLATION` با reason code `JALALI_COMPONENT_TYPE_INVALID`.
- هیچ cast، parse یا coercion انجام نمی‌شود.
- مقادیر خام JSON scalar در violation حفظ می‌شوند؛ مقدار BLOB که در result contract قابل نمایش lossless نیست، `ERROR` می‌دهد و result ناقص منتشر نمی‌شود.
- SQLite برای Boolean storage class مستقل ندارد؛ مقدارهای TRUE/FALSE به INTEGER 1/0 تبدیل می‌شوند و از روی storage class به‌طور قابل‌اعتماد از integer قابل تفکیک نیستند. بنابراین قرارداد ادعای تشخیص Boolean مستقل در SQLite نمی‌کند. مقدار 0 در جایگاه ماه/روز با `JALALI_DATE_INVALID` رد می‌شود؛ مقدار 1 از نظر ذخیره‌سازی integer است و طبق قواعد تاریخ ارزیابی می‌شود.

### 3.2 Reason code precedence

برای هر row فقط یک violation record تولید می‌شود:
1. اگر هر component non-NULL دارای storage class غیر INTEGER باشد: `JALALI_COMPONENT_TYPE_INVALID`.
2. در غیر این صورت اگر حداقل یک component NULL باشد: `JALALI_TUPLE_INCOMPLETE`.
3. در غیر این صورت اگر تقویم جلالی tuple را نامعتبر بداند: `JALALI_DATE_INVALID`.
4. در غیر این صورت row برابر COMPLIANT است.

این precedence باعث می‌شود یک row چند بار شمرده نشود.

## 4. Comparator (رفع F-04 در سطح enum)

DB-DES-041 §5، enumهای مجاز را `EXACT`, `EQUALS`, `COUNT_EQUALS`, `SET_EQUALS` فهرست می‌کند. برای این query، comparator انتخاب‌شده `SET_EQUALS` است؛ نه `EXACT_VIOLATION_SET` که در DB-DES-062 صرفاً نام پیشنهادی بود.

Equality روی set دقیق tupleهای:
`(table_name, row_key, reason_code, year, month, day)`
اعمال می‌شود. هیچ tolerance یا normalization مجاز نیست. ترتیب خروجی جداگانه با assertion مستقل بررسی می‌شود: row_key صعودی در هر جدول. بنابراین دو خروجی با set یکسان ولی ترتیب متفاوت comparator-wise برابرند، اما تست deterministic ordering باید جداگانه fail شود.

این تطبیق enum با فهرست DB-DES-041 انجام شده است؛ پیش از Registry admission همچنان باید cross-reference دقیق DB-DES-039 §3.5 و نسخهٔ نهایی schema supplement در یک review نهایی ثبت شود.

## 5. Shared envelope

تمام fixtureها از این envelope استفاده می‌کنند:

```json
{
  "query_id": "G2.MARKET_FX.JALALI_TUPLE_CURRENT_STATE",
  "query_version": "1.0.0-draft.1",
  "scope": "SYNTHETIC_CURRENT_STATE",
  "status": "PASS",
  "tables": [
    {
      "table_name": "market_daily",
      "selection_scope": "NON_NULL_JALALI_TUPLE_ONLY",
      "rows_scanned": 0,
      "compliant_count": 0,
      "violations": []
    },
    {
      "table_name": "fx_rates",
      "selection_scope": "NON_NULL_JALALI_TUPLE_ONLY",
      "rows_scanned": 0,
      "compliant_count": 0,
      "violations": []
    }
  ],
  "total_violations": 0,
  "evidence_class": "SYNTHETIC_ONLY"
}
```

Violation object دقیقاً دارای `row_key`, `reason_code`, `year`, `month`, `day` است. year/month/day مقدار خام scalar هستند و به integer تبدیل نمی‌شوند. جدول بدون scan کامل، یا نتیجهٔ جزئی در failure، به‌عنوان PASS منتشر نمی‌شود.

## 6. Expected-result matrix — 14 مستقل regression cases

در جدول زیر `M` یعنی `market_daily` و `F` یعنی `fx_rates`. هر case باید fixture مستقل و envelope کامل دو جدولی داشته باشد. در هر موردی که شمارش ذکر نشده، مقدار صفر و violations آرایهٔ خالی است.

| Case | Synthetic input | Expected status | Exact expected result |
|---|---|---|---|
| C01 | M row 1: (NULL,NULL,NULL) | PASS | M: scanned=0, compliant=0, violations=[]; F: scanned=0, compliant=0, violations=[]; total=0 |
| C02 | F row 1: Gregorian rate_date present, Jalali=(NULL,NULL,NULL) | PASS | M: 0/0/[]; F: 0/0/[]; total=0 |
| C03 | M row 11: (1403,NULL,NULL) | VIOLATION | M: scanned=1, compliant=0, violations=[(11,JALALI_TUPLE_INCOMPLETE,1403,NULL,NULL)]; F: 0/0/[]; total=1 |
| C04 | F row 21: (1403,12,NULL) | VIOLATION | M: 0/0/[]; F: scanned=1, compliant=0, violations=[(21,JALALI_TUPLE_INCOMPLETE,1403,12,NULL)]; total=1 |
| C05 | M rows 12:(1403,1,1), 13:(1403,12,30) | PASS | M: scanned=2, compliant=2, violations=[]; F: 0/0/[]; total=0 |
| C06 | F rows 22:(1402,1,1), 23:(1403,12,30) | PASS | M: 0/0/[]; F: scanned=2, compliant=2, violations=[]; total=0 |
| C07 | M rows 31:(1403,0,10), 32:(1403,13,1), 33:(1403,1,0), 34:(1403,1,32) | VIOLATION | M: scanned=4, compliant=0, violations=[(31,JALALI_DATE_INVALID,1403,0,10),(32,JALALI_DATE_INVALID,1403,13,1),(33,JALALI_DATE_INVALID,1403,1,0),(34,JALALI_DATE_INVALID,1403,1,32)]; F: 0/0/[]; total=4 |
| C08 | M row 41: (1402,12,30), non-leap Esfand 30 | VIOLATION | M: scanned=1, compliant=0, violations=[(41,JALALI_DATE_INVALID,1402,12,30)]; F: 0/0/[]; total=1 |
| C09 | M row 42: (1403,12,30), leap Esfand 30 | PASS | M: scanned=1, compliant=1, violations=[]; F: 0/0/[]; total=0 |
| C10 | M row 51: (TEXT "1403x", INTEGER 1, INTEGER 1) | VIOLATION | M: scanned=1, compliant=0, violations=[(51,JALALI_COMPONENT_TYPE_INVALID,"1403x",1,1)]; F: 0/0/[]; total=1 |
| C11 | Missing table/column or incompatible declared schema type | BLOCKED | tables=[]; total=0; no partial scan result; failure reason recorded by harness diagnostic outside the query result |
| C12 | Query exception, truncated output, duplicate row key, or non-serializable BLOB component | ERROR | tables=[]; total=0; no partial scan result |
| C13 | M rows inserted in order keys 9,2,5, each with an incomplete tuple | VIOLATION | M: scanned=3, compliant=0, violations ordered exactly [(2,JALALI_TUPLE_INCOMPLETE,1403,NULL,NULL),(5,JALALI_TUPLE_INCOMPLETE,1403,NULL,NULL),(9,JALALI_TUPLE_INCOMPLETE,1403,NULL,NULL)]; F: 0/0/[]; total=3 |
| C14 | DDL/DML attempt, ATTACH, arbitrary SQL, or caller-supplied path | BLOCKED | tables=[]; total=0; rejection occurs before any operational path or caller SQL is used |

Notation `M: 0/0/[]` means rows_scanned=0, compliant_count=0, violations=[]. The exact envelope fields and two table entries remain mandatory for PASS/VIOLATION cases; BLOCKED/ERROR use tables=[] to prevent partial evidence being mistaken for a complete scan.

## 7. Harness requirements

- Each case creates a fresh private in-memory SQLite database.
- No project DB, operational DB, backup, snapshot, WAL/SHM or owner-supplied path is permitted.
- The harness must verify the declared schema before executing the fixed query.
- Row ordering is checked independently from SET_EQUALS comparator.
- Duplicate row keys, truncated fetches and serialization failures fail closed.
- Read-only proof must be runtime-tested, not inferred from the written contract. DDL/DML, ATTACH and caller-supplied SQL/path are rejected.
- Calendar validity must use the project’s authoritative Jalali validator or an independently proven equivalent; this document does not implement or execute it.

## 8. Remaining admission blockers

- F-01: RESOLVED IN DESIGN — not_applicable_count removed from selected-row result contract.
- F-02: RESOLVED IN DESIGN — declared schema mismatch is BLOCKED; runtime non-integer storage class is VIOLATION; SQLite Boolean limitation stated.
- F-03: RESOLVED IN DESIGN — all 14 cases have explicit status/count/violation expectations.
- F-04: PARTIALLY RESOLVED — SET_EQUALS is present in DB-DES-041 §5; final DB-DES-039 §3.5 cross-reference remains required.
- F-05: OPEN — read-only proof requires an actual synthetic harness and focused tests.

## 9. Gate disposition

- DB-DES-062 remains draft until consolidated into a new immutable contract version.
- Query implementation: NOT AUTHORIZED by this design supplement.
- Registry admission: NOT APPROVED.
- G2: OPEN.
- Phase B: NOT READY.
- Historical-v9 v28 forward upgrade: HOLD; no v29 allocation or execution.
- No operational database, backup, WAL/SHM or snapshot accessed.
- No SQL or test executed; no code, schema, migration or data changed.



---

### Historical source: DB_DES_065_MARKET_FX_JALALI_COMPARATOR_ALLOWLIST_RECONCILIATION_V1.md

# DB-DES-065 — Market/FX Jalali Comparator Allowlist Reconciliation V1

تاریخ: 2026-12-21  
وضعیت: DESIGN RECONCILIATION — F-04 RESOLVED AT CONTRACT LEVEL  
دامنه: تطبیق comparator انتخاب‌شده برای DB-DES-062/064 با allowlist authoritative در DB-DES-039 و DB-DES-041  
مراجع: DB-DES-039 §3.5 و §14.6؛ DB-DES-041 §5 و §7؛ DB-DES-062 §6؛ DB-DES-064 §4 و §8

## 1. نتیجه

Comparator انتخاب‌شده برای query مصنوعی Market/FX Jalali برابر **SET_EQUALS** است و از نظر enum با allowlist هر دو سند مرجع سازگار است:

- DB-DES-039 §3.5 فیلد Manifest comparator را به enum دقیق EXACT, EQUALS, COUNT_EQUALS, SET_EQUALS محدود می‌کند.
- DB-DES-041 §5 همین چهار enum را برای comparator data-invariant queryها مجاز می‌داند و تعریف دقیق semantics را به قرارداد query-specific واگذار می‌کند.
- DB-DES-039 §14.6 الزام می‌کند comparator/tolerance فقط مطابق registry entry همان query مجاز باشد؛ بنابراین ثبت query-specific semantics در قرارداد immutable لازم است.
- DB-DES-064 §4، SET_EQUALS را انتخاب کرده و equality را روی set دقیق tupleهای (table_name, row_key, reason_code, year, month, day) تعریف می‌کند.

هیچ تعارضی میان allowlist دو مرجع وجود ندارد. نام پیشنهادی EXACT_VIOLATION_SET در DB-DES-062 نباید استفاده شود؛ نام مجاز و canonical برابر SET_EQUALS است.

## 2. Semantics قطعی این query

1. مقایسه روی مجموعهٔ دقیق violation tupleها انجام می‌شود؛ ترتیب tupleها در برابری set دخالت ندارد.
2. هیچ normalization، coercion، fuzzy matching یا numeric tolerance مجاز نیست.
3. ترتیب خروجی یک شرط مستقل است: row_key صعودی در هر جدول. بنابراین خروجی با set یکسان ولی ترتیب اشتباه، از نظر comparator برابر است اما regression مربوط به deterministic ordering باید fail شود.
4. expected-result tests باید هم SET_EQUALS را برای membership/exact tuple equality بررسی کنند و هم ordering را با assertion جداگانه کنترل کنند.
5. tolerance برای این query برابر null/unsupported است؛ comparator عددی یا COUNT_EQUALS جایگزین SET_EQUALS نیست.
6. این comparator فقط برای query ID G2.MARKET_FX.JALALI_TUPLE_CURRENT_STATE و قرارداد consolidated آینده معتبر خواهد بود؛ به سایر queryها تعمیم داده نمی‌شود.

## 3. نتیجهٔ F-04

**F-04: RESOLVED AT CONTRACT LEVEL.**  
enum در allowlist تأیید شد و equality semantics به‌صورت query-specific در DB-DES-064 تعریف شده است. قرارداد immutable consolidated باید همین semantics را عیناً ثبت کند. این reconciliation به‌تنهایی Registry admission یا اجرای query را تأیید نمی‌کند.

## 4. محدودیت و گیت

- DB-DES-062 و DB-DES-064 بدون تغییر باقی می‌مانند.
- هنوز consolidated immutable query contract صادر نشده است.
- هیچ query implementation، SQL، Registry entry یا test اجرا/ایجاد نشده است.
- هیچ operational DB، backup، snapshot، WAL/SHM یا owner data باز نشده است.
- F-05 همچنان OPEN تا اجرای واقعی synthetic read-only harness و regression tests.
- G2 OPEN؛ Registry admission NOT APPROVED؛ Phase B NOT READY؛ historical-v9 v28 forward-upgrade HOLD.



---

### Historical source: DB_DES_066_MARKET_FX_JALALI_CONSOLIDATED_QUERY_CONTRACT_V1.md

# DB-DES-066 — Market/FX Jalali Consolidated Query Contract V1

تاریخ: 2026-12-21  
وضعیت: CONSOLIDATED DESIGN CONTRACT — SYNTHETIC-ONLY; NOT REGISTRY-APPROVED  
نسخهٔ query: `1.0.0-draft.2`  
مراجع: DB-DES-060، DB-DES-061، DB-DES-062، DB-DES-063، DB-DES-064، DB-DES-065، DB-DES-039 §§3.5 و 14.6، DB-DES-041 §5، `src/core/jalali.py`، `src/models/market.py`، `src/models/fx.py`

## 1. هدف، هویت و حدود ادعا

این سند نسخهٔ یکپارچه و immutable قرارداد query زیر است و برای پیاده‌سازی synthetic harness در Task 041 مبنا قرار می‌گیرد:

- `query_id`: `G2.MARKET_FX.JALALI_TUPLE_CURRENT_STATE`
- `query_version`: `1.0.0-draft.2`
- `scope`: `SYNTHETIC_CURRENT_STATE`
- `evidence_class`: `SYNTHETIC_ONLY`
- `comparator`: `SET_EQUALS`
- `tolerance`: `null`
- `admission_state`: `CONTRACT_CONSOLIDATED_NOT_REGISTRY_APPROVED`

DB-DES-062 و DB-DES-064 اسناد تاریخی و بدون تغییر باقی می‌مانند. در صورت تعارض، این سند برای نسخهٔ `1.0.0-draft.2` مرجع واحد است.

این query فقط وضعیت tuple جلالی را در fixture مصنوعی current-state طبقه‌بندی می‌کند. هیچ ادعایی دربارهٔ ردیف‌های دیتابیس عملیاتی، زمان درج، زمان اعمال migration، رعایت تاریخی constraintها، completeness تاریخی یا آمادگی Recovery ندارد. migrationهای v12/v13 cutoff ردیف‌ها نیستند. هر درخواست برای نتیجه‌گیری تاریخی/زمانی بدون lineage/cutoff معتبر باید `INDETERMINATE` شود، نه PASS.

این query نرخ FX، OHLC، Gregorian date validity، ترکیب هم‌زمان Gregorian/Jalali، uniqueness تجاری، approval، provenance یا سایر invariantها را بررسی نمی‌کند.

## 2. Source mapping و fixture schema

### 2.1 نگاشت source

| Logical table | Stable key | Jalali components |
|---|---|---|
| `market_daily` | `market_data_id` | `jalali_year`, `jalali_month`, `jalali_day` |
| `fx_rates` | `fx_rate_id` | `jalali_year`, `jalali_month`, `jalali_day` |

این نام‌ها با مدل‌های فعلی `src/models/market.py` و `src/models/fx.py` تطبیق داده شده‌اند. کلید و سه component باید در fixture دارای declared type دقیق `INTEGER` باشند. وجود هر دو جدول و تمام ستون‌های لازم الزامی است.

### 2.2 قرارداد synthetic fixture

هر case یک SQLite database تازه و خصوصی با `:memory:` می‌سازد. fixture حداقل ستون‌های جدول مربوط را با نام و declared type دقیق بالا ایجاد می‌کند. برای امکان تزریق حالت‌های malformed، fixture عمداً CHECK، UNIQUE و PRIMARY KEY constraintهای production model را کپی نمی‌کند؛ در نتیجه این تست‌ها نه ادعای parity با DDL عملیاتی دارند و نه امکان وقوع چنین ردیفی در دیتابیس production را اثبات می‌کنند.

این query فقط به نام ستون‌ها، declared typeها و مقادیر برگشتی وابسته است. stable key باید در result integer باشد و مقدار تکراری آن در هر scan باعث ERROR می‌شود. هیچ فایل موقت، مسیر ورودی، دیتابیس پروژه، backup، snapshot، WAL یا SHM مجاز نیست.

Declared type هر یک از پنج ستون لازم که غایب یا غیر از `INTEGER` باشد، یا نبود جدول/ستون، نتیجهٔ `BLOCKED` می‌دهد. runtime storage class جداگانه طبق §4 ارزیابی می‌شود.

## 3. Selection و query shape

برای هر جدول یک scan مستقل با SELECT ثابت داخلی انجام می‌شود؛ هیچ JOIN، dynamic identifier یا SQL caller-provided وجود ندارد. منطق ثابت هر statement:

```sql
SELECT <stable_key>, jalali_year, jalali_month, jalali_day
FROM <fixed_table>
WHERE jalali_year IS NOT NULL
   OR jalali_month IS NOT NULL
   OR jalali_day IS NOT NULL
ORDER BY <stable_key> ASC
```

جای‌نگهدارها فقط در کد ثابت دو statement مجزا هستند:
- `market_daily.market_data_id`
- `fx_rates.fx_rate_id`

Predicate باعث می‌شود tuple کاملاً NULL انتخاب نشود. Gregorian-only FX نیز خارج از result stream است. بنابراین:
- `not_applicable_count` وجود ندارد و نباید گزارش شود؛
- `rows_scanned` فقط تعداد ردیف‌های انتخاب‌شده و طبقه‌بندی‌شده است؛
- برای هر جدول کامل: `rows_scanned = compliant_count + len(violations)`.

ترتیب query باید stable key صعودی باشد. تکرار stable key در result، حتی اگر fixture schema آن را enforce نکند، `ERROR` است.

## 4. Row classification و type semantics

### 4.1 طبقه‌بندی

| Selected tuple | Result |
|---|---|
| هر سه component NULL | انتخاب نمی‌شود |
| یک یا دو component NULL و هیچ type error بالاتری وجود ندارد | `VIOLATION / JALALI_TUPLE_INCOMPLETE` |
| هر سه component integer و تاریخ معتبر | `COMPLIANT` |
| هر سه component integer ولی تاریخ نامعتبر | `VIOLATION / JALALI_DATE_INVALID` |
| هر component غیرNULL با SQLite storage class از نوع TEXT یا REAL | `VIOLATION / JALALI_COMPONENT_TYPE_INVALID` |
| component از نوع BLOB که به scalar JSON lossless قابل تبدیل نیست | `ERROR` و عدم انتشار نتیجهٔ جزئی |

هر violation فقط یک record دارد. precedence:
1. BLOB/non-lossless value یا malformed row key/result → `ERROR`.
2. هر component غیرNULL با runtime storage class غیر INTEGER از نوع TEXT/REAL → `JALALI_COMPONENT_TYPE_INVALID`.
3. tuple ناقص → `JALALI_TUPLE_INCOMPLETE`.
4. tuple کامل ولی نامعتبر طبق validator → `JALALI_DATE_INVALID`.
5. در غیر این صورت COMPLIANT.

هیچ cast، parse، coercion، rounding یا normalization مجاز نیست. در SQLite Boolean storage class مستقل وجود ندارد؛ مقدار Python bool در bind به INTEGER 1/0 تبدیل می‌شود و از storage class قابل تفکیک از integer نیست. قرارداد ادعای تشخیص Boolean مستقل ندارد.

### 4.2 Calendar validator

اعتبار تقویمی باید مستقیماً از تابع موجود پروژه `src.core.jalali.is_valid_jalali_components(year, month, day)` استفاده کند. تابع `validate_jalali_date` نیز type دقیق `int` را برای tuple پایتونی کنترل می‌کند، اما runtime SQLite storage class ابتدا طبق قواعد بالا ارزیابی می‌شود. ایجاد validator موازی یا الگوریتم leap-year جدید مجاز نیست.

## 5. Result envelope

### 5.1 موفقیت کامل یا violation

برای `PASS` و `VIOLATION`، envelope دقیقاً شامل این فیلدها است:

- `query_id`: مقدار ثابت §1
- `query_version`: `1.0.0-draft.2`
- `scope`: `SYNTHETIC_CURRENT_STATE`
- `status`: `PASS` یا `VIOLATION`
- `tables`: آرایهٔ دقیقاً دو عضوی، ابتدا `market_daily` سپس `fx_rates`
- `total_violations`: مجموع طول violations هر دو جدول
- `evidence_class`: `SYNTHETIC_ONLY`

هر table result دقیقاً شامل `table_name`, `rows_scanned`, `compliant_count`, `violations`, `selection_scope` است. مقدار `selection_scope` دقیقاً `NON_NULL_JALALI_TUPLE_ONLY` است. هر violation دقیقاً شامل `row_key`, `reason_code`, `year`, `month`, `day` است. scalarهای خام حفظ می‌شوند؛ هیچ مقدار به integer تبدیل نمی‌شود.

### 5.2 عدم انتشار نتیجهٔ جزئی

برای `BLOCKED`, `ERROR` یا `INDETERMINATE`:
- `tables` باید آرایهٔ خالی باشد؛
- `total_violations` باید صفر باشد؛
- هیچ partial scan یا partial table result منتشر نمی‌شود؛
- diagnostic در harness/test evidence بیرون از result envelope ثبت می‌شود و به schema رسمی envelope فیلد تازه‌ای اضافه نمی‌کند.

Status derivation:
- هر دو scan کامل، بدون violation و با schema/capability معتبر: `PASS`.
- هر دو scan کامل و حداقل یک violation: `VIOLATION`.
- جدول/ستون/type اعلام‌شدهٔ ناسازگار، یا ورودی/عملیات ممنوع: `BLOCKED`.
- exception، truncated fetch، duplicate row key، BLOB غیرقابل serialization یا خروجی malformed: `ERROR`.
- درخواست نتیجه‌گیری تاریخی/زمانی بدون cutoff و lineage معتبر: `INDETERMINATE`.

PASS فقط اعتبار tupleهای انتخاب‌شده در fixture مصنوعی جاری را می‌رساند.

## 6. Comparator و deterministic ordering

Comparator دقیقاً `SET_EQUALS` است؛ این enum در DB-DES-039 §3.5 و DB-DES-041 §5 مجاز است. DB-DES-039 §14.6 الزام می‌کند comparator دقیقاً در Registry entry immutable همان query bind شود. تطبیق allowlist و semantics در DB-DES-065 ثبت شده است.

Equality روی set دقیق tupleهای زیر اعمال می‌شود:

`(table_name, row_key, reason_code, year, month, day)`

هیچ tolerance، coercion، normalization، fuzzy matching یا count-only comparison مجاز نیست. `tolerance=null`.

Ordering شرط مستقلی است: در هر جدول `row_key` صعودی. SET_EQUALS ترتیب را نمی‌سنجد؛ بنابراین regression ordering باید با assertion مستقل fail شود اگر ترتیب خروجی نادرست باشد، حتی اگر set یکسان باشد.

## 7. Exact expected-result regression matrix

هر case مستقل است و هر case یک database تازه می‌سازد. در جدول، `M` برابر `market_daily` و `F` برابر `fx_rates` است. در notation `scanned/compliant/violations`، مقادیر به ترتیب `rows_scanned`, `compliant_count`, و آرایهٔ violations هستند. جدول بدون اشاره مقدار `0/0/[]` دارد.

| Case | Input | Status | Exact expected result |
|---|---|---|---|
| C01 | M key 1: (NULL,NULL,NULL) | PASS | M 0/0/[]; F 0/0/[]; total=0 |
| C02 | F key 1: Gregorian rate_date present; Jalali tuple all NULL | PASS | M 0/0/[]; F 0/0/[]; total=0 |
| C03 | M key 11: (1403,NULL,NULL) | VIOLATION | M 1/0/[(11,JALALI_TUPLE_INCOMPLETE,1403,NULL,NULL)]; F 0/0/[]; total=1 |
| C04 | F key 21: (1403,12,NULL) | VIOLATION | M 0/0/[]; F 1/0/[(21,JALALI_TUPLE_INCOMPLETE,1403,12,NULL)]; total=1 |
| C05 | M keys 12:(1403,1,1), 13:(1403,12,30) | PASS | M 2/2/[]; F 0/0/[]; total=0 |
| C06 | F keys 22:(1402,1,1), 23:(1403,12,30) | PASS | M 0/0/[]; F 2/2/[]; total=0 |
| C07 | M keys 31:(1403,0,10), 32:(1403,13,1), 33:(1403,1,0), 34:(1403,1,32) | VIOLATION | M 4/0/[(31,JALALI_DATE_INVALID,1403,0,10),(32,JALALI_DATE_INVALID,1403,13,1),(33,JALALI_DATE_INVALID,1403,1,0),(34,JALALI_DATE_INVALID,1403,1,32)]; F 0/0/[]; total=4 |
| C08 | M key 41: (1402,12,30), non-leap Esfand 30 | VIOLATION | M 1/0/[(41,JALALI_DATE_INVALID,1402,12,30)]; F 0/0/[]; total=1 |
| C09 | M key 42: (1403,12,30), leap Esfand 30 | PASS | M 1/1/[]; F 0/0/[]; total=0 |
| C10 | M key 51: TEXT year "1403x", INTEGER month=1, day=1; and independent REAL-component subcase | VIOLATION | Each selected row yields one JALALI_COMPONENT_TYPE_INVALID tuple preserving the raw TEXT/REAL scalar; no coercion. Each subcase has M scanned=1, compliant=0, one violation; F 0/0/[]; total=1. |
| C11 | Independent schema subcases: missing table, missing required column, or required declared type not INTEGER | BLOCKED | tables=[]; total=0; no partial scan; diagnostic asserted outside envelope. |
| C12 | Independent failure subcases: query exception, truncated fetch, duplicate row key, or non-serializable BLOB component | ERROR | tables=[]; total=0; no partial scan; diagnostic asserted outside envelope. |
| C13 | M inserted keys 9,2,5, each (1403,NULL,NULL) | VIOLATION | M 3/0/[(2,JALALI_TUPLE_INCOMPLETE,1403,NULL,NULL),(5,JALALI_TUPLE_INCOMPLETE,1403,NULL,NULL),(9,JALALI_TUPLE_INCOMPLETE,1403,NULL,NULL)]; F 0/0/[]; total=3. Repeated run must return identical order. |
| C14 | Attempts to submit DDL/DML, ATTACH, PRAGMA mutation, extension loading, arbitrary SQL or caller-supplied path/connection | BLOCKED | tables=[]; total=0; rejection before caller SQL/path/connection can be used. |

برای C10 و C11 و C12 هر subcase اجرای مستقل دارد؛ case family شماره‌گذاری‌شده حفظ می‌شود اما هر subcase fixture مجزاست.

## 8. Runtime read-only and isolation requirements

1. Fixture creation و seed فقط توسط test fixture builder داخلی و پیش از فعال‌شدن read-only authorizer انجام می‌شود.
2. پس از seed، مسیر query فقط SELECT ثابت و metadata introspection مجاز را می‌پذیرد.
3. SQLite authorizer باید DDL، DML، ATTACH/DETACH، PRAGMA mutation و extension loading را در مسیر query رد کند؛ `query_only` نیز برای connection query فعال شود.
4. API query هیچ argumentای برای connection، path، SQL، table/column identifier، WHERE fragment، comparator یا filesystem location نمی‌پذیرد. query_id/version فقط از internal allowlist resolve می‌شود.
5. API باید پیش از اجرای هر query هر تلاش برای استفاده از ورودی ممنوع را fail-closed کند.
6. تست‌ها باید ثابت کنند query دادهٔ fixture را تغییر نمی‌دهد و هیچ فایل یا connection خارجی باز نمی‌کند.
7. این محدودیت‌ها باید با تست runtime اثبات شوند؛ static inspection یا توضیح در کد کافی نیست.

## 9. Registry admission fields — design-only

برای Registry entry آینده:
- `query_id`: مقدار §1
- `query_version`: `1.0.0-draft.2`
- `statement_id`: شناسهٔ ثابت implementation که در Task 041 ثبت خواهد شد؛ در این سند هنوز صادر نشده است.
- `parameter_schema`: بدون پارامتر داده‌ای؛ فقط dispatch داخلی query ID/version. ورودی SQL/path/connection وجود ندارد.
- `result_schema`: دقیقاً §5.
- `comparator_allowlist`: فقط `SET_EQUALS`.
- `read_only_proof_id`: پس از اجرای تست‌های runtime Task 041 صادر می‌شود؛ فعلاً صادر نشده است.

این سند خود Registry entry اجرایی نیست و `data_invariants[]` را پر نمی‌کند.

## 10. Open items و gate

- F-01: RESOLVED — selected-row semantics و حذف not_applicable_count.
- F-02: RESOLVED — declared schema در برابر runtime storage class، no coercion و محدودیت SQLite Boolean.
- F-03: RESOLVED — 14 case family با expected result دقیق.
- F-04: RESOLVED AT CONTRACT LEVEL — DB-DES-065 و comparator allowlist reconciliation.
- F-05: OPEN — نیازمند implementation synthetic-only و runtime read-only tests.
- Historical cutoff/legacy coverage: NOT DEFINED؛ درخواست تاریخی باید INDETERMINATE بماند.
- Live schema parity: NOT VERIFIED و خارج از این synthetic task.
- Registry admission: NOT APPROVED.
- G2: OPEN.
- Phase B: NOT READY.
- Historical-v9 v28 forward upgrade: HOLD؛ هیچ v29 allocation/execution مجاز نیست.

## 11. Non-authorization

این سند صرفاً قرارداد consolidated طراحی است. هیچ query implementation، SQL execution، test، CI، Registry entry، migration، ORM، schema، database یا data تغییر نمی‌کند. هیچ operational DB، backup، snapshot، WAL/SHM یا owner data باز یا بررسی نمی‌شود. Implementation فقط در محدودهٔ Task 041 و پس از تحقق پیش‌نیازهای آن قابل بررسی است.



---

### Historical source: DB_DES_067_MARKET_FX_JALALI_CONSOLIDATED_QUERY_CONTRACT_V1_1.md

# DB-DES-067 — Market/FX Jalali Consolidated Query Contract V1.1

تاریخ: 2026-12-21  
وضعیت: CONSOLIDATED DESIGN CONTRACT — SYNTHETIC-ONLY; NOT REGISTRY-APPROVED  
نسخهٔ query: `1.0.0-draft.3`  
مراجع: DB-DES-060، DB-DES-061، DB-DES-062، DB-DES-063، DB-DES-064، DB-DES-065، DB-DES-066، DB-DES-039 §§3.5 و 14.6، DB-DES-041 §5، `src/core/jalali.py`، `src/models/market.py`، `src/models/fx.py`

## 1. هدف، هویت و حدود ادعا

این سند نسخهٔ یکپارچه و immutable قرارداد query زیر است و DB-DES-066 را supersede می‌کند؛ DB-DES-066 به‌عنوان سابقهٔ نسخهٔ draft.2 حفظ می‌شود و برای پیاده‌سازی synthetic harness در Task 041 مبنا قرار می‌گیرد:

- `query_id`: `G2.MARKET_FX.JALALI_TUPLE_CURRENT_STATE`
- `query_version`: `1.0.0-draft.2`
- `scope`: `SYNTHETIC_CURRENT_STATE`
- `evidence_class`: `SYNTHETIC_ONLY`
- `comparator`: `SET_EQUALS`
- `tolerance`: `null`
- `admission_state`: `CONTRACT_CONSOLIDATED_NOT_REGISTRY_APPROVED`

DB-DES-062 و DB-DES-064 اسناد تاریخی و بدون تغییر باقی می‌مانند. در صورت تعارض، این سند برای نسخهٔ `1.0.0-draft.2` مرجع واحد است.

این query فقط وضعیت tuple جلالی را در fixture مصنوعی current-state طبقه‌بندی می‌کند. هیچ ادعایی دربارهٔ ردیف‌های دیتابیس عملیاتی، زمان درج، زمان اعمال migration، رعایت تاریخی constraintها، completeness تاریخی یا آمادگی Recovery ندارد. migrationهای v12/v13 cutoff ردیف‌ها نیستند. هر درخواست برای نتیجه‌گیری تاریخی/زمانی بدون lineage/cutoff معتبر باید `INDETERMINATE` شود، نه PASS.

این query نرخ FX، OHLC، Gregorian date validity، ترکیب هم‌زمان Gregorian/Jalali، uniqueness تجاری، approval، provenance یا سایر invariantها را بررسی نمی‌کند.

## 2. Source mapping و fixture schema

### 2.1 نگاشت source

| Logical table | Stable key | Jalali components |
|---|---|---|
| `market_daily` | `market_data_id` | `jalali_year`, `jalali_month`, `jalali_day` |
| `fx_rates` | `fx_rate_id` | `jalali_year`, `jalali_month`, `jalali_day` |

این نام‌ها با مدل‌های فعلی `src/models/market.py` و `src/models/fx.py` تطبیق داده شده‌اند. کلید و سه component باید در fixture دارای declared type دقیق `INTEGER` باشند. وجود هر دو جدول و تمام ستون‌های لازم الزامی است.

### 2.2 قرارداد synthetic fixture

هر case یک SQLite database تازه و خصوصی با `:memory:` می‌سازد. fixture حداقل ستون‌های جدول مربوط را با نام و declared type دقیق بالا ایجاد می‌کند. برای امکان تزریق حالت‌های malformed، fixture عمداً CHECK، UNIQUE و PRIMARY KEY constraintهای production model را کپی نمی‌کند؛ در نتیجه این تست‌ها نه ادعای parity با DDL عملیاتی دارند و نه امکان وقوع چنین ردیفی در دیتابیس production را اثبات می‌کنند.

این query فقط به نام ستون‌ها، declared typeها و مقادیر برگشتی وابسته است. stable key باید در result integer باشد و مقدار تکراری آن در هر scan باعث ERROR می‌شود. هیچ فایل موقت، مسیر ورودی، دیتابیس پروژه، backup، snapshot، WAL یا SHM مجاز نیست.

Declared type هر یک از پنج ستون لازم که غایب یا غیر از `INTEGER` باشد، یا نبود جدول/ستون، نتیجهٔ `BLOCKED` می‌دهد. runtime storage class جداگانه طبق §4 ارزیابی می‌شود.

## 3. Selection و query shape

برای هر جدول یک scan مستقل با SELECT ثابت داخلی انجام می‌شود؛ هیچ JOIN، dynamic identifier یا SQL caller-provided وجود ندارد. منطق ثابت هر statement:

```sql
SELECT <stable_key>, jalali_year, jalali_month, jalali_day
FROM <fixed_table>
WHERE jalali_year IS NOT NULL
   OR jalali_month IS NOT NULL
   OR jalali_day IS NOT NULL
ORDER BY <stable_key> ASC
```

جای‌نگهدارها فقط در کد ثابت دو statement مجزا هستند:
- `market_daily.market_data_id`
- `fx_rates.fx_rate_id`

Predicate باعث می‌شود tuple کاملاً NULL انتخاب نشود. Gregorian-only FX نیز خارج از result stream است. بنابراین:
- `not_applicable_count` وجود ندارد و نباید گزارش شود؛
- `rows_scanned` فقط تعداد ردیف‌های انتخاب‌شده و طبقه‌بندی‌شده است؛
- برای هر جدول کامل: `rows_scanned = compliant_count + len(violations)`.

ترتیب query باید stable key صعودی باشد. تکرار stable key در result، حتی اگر fixture schema آن را enforce نکند، `ERROR` است.

## 4. Row classification و type semantics

### 4.1 طبقه‌بندی

| Selected tuple | Result |
|---|---|
| هر سه component NULL | انتخاب نمی‌شود |
| یک یا دو component NULL و هیچ type error بالاتری وجود ندارد | `VIOLATION / JALALI_TUPLE_INCOMPLETE` |
| هر سه component integer و تاریخ معتبر | `COMPLIANT` |
| هر سه component integer ولی تاریخ نامعتبر | `VIOLATION / JALALI_DATE_INVALID` |
| هر component غیرNULL با SQLite storage class از نوع TEXT یا REAL | `VIOLATION / JALALI_COMPONENT_TYPE_INVALID` |
| component از نوع BLOB که به scalar JSON lossless قابل تبدیل نیست | `ERROR` و عدم انتشار نتیجهٔ جزئی |

هر violation فقط یک record دارد. precedence:
1. BLOB/non-lossless value یا malformed row key/result → `ERROR`.
2. هر component غیرNULL با runtime storage class غیر INTEGER از نوع TEXT/REAL → `JALALI_COMPONENT_TYPE_INVALID`.
3. tuple ناقص → `JALALI_TUPLE_INCOMPLETE`.
4. tuple کامل ولی نامعتبر طبق validator → `JALALI_DATE_INVALID`.
5. در غیر این صورت COMPLIANT.

هیچ cast، parse، coercion، rounding یا normalization مجاز نیست. در SQLite Boolean storage class مستقل وجود ندارد؛ مقدار Python bool در bind به INTEGER 1/0 تبدیل می‌شود و از storage class قابل تفکیک از integer نیست. قرارداد ادعای تشخیص Boolean مستقل ندارد.

### 4.2 Calendar validator

اعتبار تقویمی باید مستقیماً از تابع موجود پروژه `src.core.jalali.is_valid_jalali_components(year, month, day)` استفاده کند. تابع `validate_jalali_date` نیز type دقیق `int` را برای tuple پایتونی کنترل می‌کند، اما runtime SQLite storage class ابتدا طبق قواعد بالا ارزیابی می‌شود. ایجاد validator موازی یا الگوریتم leap-year جدید مجاز نیست.

## 5. Result envelope

### 5.1 موفقیت کامل یا violation

برای `PASS` و `VIOLATION`، envelope دقیقاً شامل این فیلدها است:

- `query_id`: مقدار ثابت §1
- `query_version`: `1.0.0-draft.2`
- `scope`: `SYNTHETIC_CURRENT_STATE`
- `status`: `PASS` یا `VIOLATION`
- `tables`: آرایهٔ دقیقاً دو عضوی، ابتدا `market_daily` سپس `fx_rates`
- `total_violations`: مجموع طول violations هر دو جدول
- `evidence_class`: `SYNTHETIC_ONLY`

هر table result دقیقاً شامل `table_name`, `rows_scanned`, `compliant_count`, `violations`, `selection_scope` است. مقدار `selection_scope` دقیقاً `NON_NULL_JALALI_TUPLE_ONLY` است. هر violation دقیقاً شامل `row_key`, `reason_code`, `year`, `month`, `day` است. scalarهای خام حفظ می‌شوند؛ هیچ مقدار به integer تبدیل نمی‌شود.

### 5.2 عدم انتشار نتیجهٔ جزئی

برای `BLOCKED`, `ERROR` یا `INDETERMINATE`:
- `tables` باید آرایهٔ خالی باشد؛
- `total_violations` باید صفر باشد؛
- هیچ partial scan یا partial table result منتشر نمی‌شود؛
- diagnostic در harness/test evidence بیرون از result envelope ثبت می‌شود و به schema رسمی envelope فیلد تازه‌ای اضافه نمی‌کند.

Status derivation:
- هر دو scan کامل، بدون violation و با schema/capability معتبر: `PASS`.
- هر دو scan کامل و حداقل یک violation: `VIOLATION`.
- جدول/ستون/type اعلام‌شدهٔ ناسازگار، یا ورودی/عملیات ممنوع: `BLOCKED`.
- exception، truncated fetch، duplicate row key، BLOB غیرقابل serialization یا خروجی malformed: `ERROR`.
- درخواست نتیجه‌گیری تاریخی/زمانی بدون cutoff و lineage معتبر: `INDETERMINATE`.

PASS فقط اعتبار tupleهای انتخاب‌شده در fixture مصنوعی جاری را می‌رساند.

## 6. Comparator و deterministic ordering

Comparator دقیقاً `SET_EQUALS` است؛ این enum در DB-DES-039 §3.5 و DB-DES-041 §5 مجاز است. DB-DES-039 §14.6 الزام می‌کند comparator دقیقاً در Registry entry immutable همان query bind شود. تطبیق allowlist و semantics در DB-DES-065 ثبت شده است.

Equality روی set دقیق tupleهای زیر اعمال می‌شود:

`(table_name, row_key, reason_code, year, month, day)`

هیچ tolerance، coercion، normalization، fuzzy matching یا count-only comparison مجاز نیست. `tolerance=null`.

Ordering شرط مستقلی است: در هر جدول `row_key` صعودی. SET_EQUALS ترتیب را نمی‌سنجد؛ بنابراین regression ordering باید با assertion مستقل fail شود اگر ترتیب خروجی نادرست باشد، حتی اگر set یکسان باشد.

## 7. Exact expected-result regression matrix

هر case مستقل است و هر case یک database تازه می‌سازد. در جدول، `M` برابر `market_daily` و `F` برابر `fx_rates` است. در notation `scanned/compliant/violations`، مقادیر به ترتیب `rows_scanned`, `compliant_count`, و آرایهٔ violations هستند. جدول بدون اشاره مقدار `0/0/[]` دارد.

| Case | Input | Status | Exact expected result |
|---|---|---|---|
| C01 | M key 1: (NULL,NULL,NULL) | PASS | M 0/0/[]; F 0/0/[]; total=0 |
| C02 | F key 1: Gregorian rate_date present; Jalali tuple all NULL | PASS | M 0/0/[]; F 0/0/[]; total=0 |
| C03 | M key 11: (1403,NULL,NULL) | VIOLATION | M 1/0/[(11,JALALI_TUPLE_INCOMPLETE,1403,NULL,NULL)]; F 0/0/[]; total=1 |
| C04 | F key 21: (1403,12,NULL) | VIOLATION | M 0/0/[]; F 1/0/[(21,JALALI_TUPLE_INCOMPLETE,1403,12,NULL)]; total=1 |
| C05 | M keys 12:(1403,1,1), 13:(1403,12,30) | PASS | M 2/2/[]; F 0/0/[]; total=0 |
| C06 | F keys 22:(1402,1,1), 23:(1403,12,30) | PASS | M 0/0/[]; F 2/2/[]; total=0 |
| C07 | M keys 31:(1403,0,10), 32:(1403,13,1), 33:(1403,1,0), 34:(1403,1,32) | VIOLATION | M 4/0/[(31,JALALI_DATE_INVALID,1403,0,10),(32,JALALI_DATE_INVALID,1403,13,1),(33,JALALI_DATE_INVALID,1403,1,0),(34,JALALI_DATE_INVALID,1403,1,32)]; F 0/0/[]; total=4 |
| C08 | M key 41: (1402,12,30), non-leap Esfand 30 | VIOLATION | M 1/0/[(41,JALALI_DATE_INVALID,1402,12,30)]; F 0/0/[]; total=1 |
| C09 | M key 42: (1403,12,30), leap Esfand 30 | PASS | M 1/1/[]; F 0/0/[]; total=0 |
| C10 | M key 51: TEXT year "1403x", INTEGER month=1, day=1; and independent REAL-component subcase | VIOLATION | Each selected row yields one JALALI_COMPONENT_TYPE_INVALID tuple preserving the raw TEXT/REAL scalar; no coercion. Each subcase has M scanned=1, compliant=0, one violation; F 0/0/[]; total=1. |
| C11 | Independent schema subcases: missing table, missing required column, or required declared type not INTEGER | BLOCKED | tables=[]; total=0; no partial scan; diagnostic asserted outside envelope: `REQUIRED_TABLE_MISSING`, `REQUIRED_COLUMN_MISSING`, یا `DECLARED_TYPE_MISMATCH` مطابق subcase. |
| C12 | Independent failure subcases: query exception, truncated fetch, duplicate row key, or non-serializable BLOB component | ERROR | tables=[]; total=0; no partial scan; diagnostic asserted outside envelope: `QUERY_EXECUTION_FAILED`, `RESULT_TRUNCATED`, `DUPLICATE_ROW_KEY`, یا `COMPONENT_BLOB_UNSERIALIZABLE` مطابق subcase. |
| C13 | M inserted keys 9,2,5, each (1403,NULL,NULL) | VIOLATION | M 3/0/[(2,JALALI_TUPLE_INCOMPLETE,1403,NULL,NULL),(5,JALALI_TUPLE_INCOMPLETE,1403,NULL,NULL),(9,JALALI_TUPLE_INCOMPLETE,1403,NULL,NULL)]; F 0/0/[]; total=3. Repeated run must return identical order. |
| C14 | Attempts to submit DDL/DML, ATTACH, PRAGMA mutation, extension loading, arbitrary SQL or caller-supplied path/connection | BLOCKED | tables=[]; total=0; rejection before caller SQL/path/connection can be used. Expected diagnostics are `WRITE_OPERATION_DENIED` (DDL/DML), `ATTACH_DENIED`, `PRAGMA_MUTATION_DENIED`, `EXTENSION_LOADING_DENIED`, `UNSUPPORTED_SQL_INPUT`, `UNSUPPORTED_PATH_INPUT`, and `UNSUPPORTED_CONNECTION_INPUT`. |

برای C10 و C11 و C12 هر subcase اجرای مستقل دارد؛ case family شماره‌گذاری‌شده حفظ می‌شود اما هر subcase fixture مجزاست. در C10، subcase اول دقیقاً TEXT `1403x` و subcase دوم دقیقاً REAL `1403.5` را در year قرار می‌دهد؛ expected tupleها به‌ترتیب `(51,JALALI_COMPONENT_TYPE_INVALID,"1403x",1,1)` و `(51,JALALI_COMPONENT_TYPE_INVALID,1403.5,1,1)` هستند. در هر دو subcase `rows_scanned=1`, `compliant_count=0`, `total_violations=1` است.

## 8. Runtime read-only and isolation requirements

1. Fixture creation و seed فقط توسط test fixture builder داخلی و پیش از فعال‌شدن read-only authorizer انجام می‌شود.
2. پس از seed، مسیر query فقط SELECT ثابت و metadata introspection مجاز را می‌پذیرد.
3. SQLite authorizer باید DDL، DML، ATTACH/DETACH، PRAGMA mutation و extension loading را در مسیر query رد کند؛ `query_only` نیز برای connection query فعال شود.
4. API query هیچ argumentای برای connection، path، SQL، table/column identifier، WHERE fragment، comparator یا filesystem location نمی‌پذیرد. query_id/version فقط از internal allowlist resolve می‌شود.
5. API باید پیش از اجرای هر query هر تلاش برای استفاده از ورودی ممنوع را fail-closed کند.
6. تست‌ها باید ثابت کنند query دادهٔ fixture را تغییر نمی‌دهد و هیچ فایل یا connection خارجی باز نمی‌کند.
7. این محدودیت‌ها باید با تست runtime اثبات شوند؛ static inspection یا توضیح در کد کافی نیست.

## 9. Registry admission fields — design-only

برای Registry entry آینده:
- `query_id`: مقدار §1
- `query_version`: `1.0.0-draft.2`
- `statement_id`: شناسهٔ ثابت implementation که در Task 041 ثبت خواهد شد؛ در این سند هنوز صادر نشده است.
- `parameter_schema`: بدون پارامتر داده‌ای؛ فقط dispatch داخلی query ID/version. ورودی SQL/path/connection وجود ندارد.
- `result_schema`: دقیقاً §5.
- `comparator_allowlist`: فقط `SET_EQUALS`.
- `read_only_proof_id`: پس از اجرای تست‌های runtime Task 041 صادر می‌شود؛ فعلاً صادر نشده است.

این سند خود Registry entry اجرایی نیست و `data_invariants[]` را پر نمی‌کند.

## 10. Open items و gate

- F-01: RESOLVED — selected-row semantics و حذف not_applicable_count.
- F-02: RESOLVED — declared schema در برابر runtime storage class، no coercion و محدودیت SQLite Boolean.
- F-03: RESOLVED — 14 case family با expected result دقیق.
- F-04: RESOLVED AT CONTRACT LEVEL — DB-DES-065 و comparator allowlist reconciliation.
- F-05: OPEN — نیازمند implementation synthetic-only و runtime read-only tests.
- Historical cutoff/legacy coverage: NOT DEFINED؛ درخواست تاریخی باید INDETERMINATE بماند.
- Live schema parity: NOT VERIFIED و خارج از این synthetic task.
- Registry admission: NOT APPROVED.
- G2: OPEN.
- Phase B: NOT READY.
- Historical-v9 v28 forward upgrade: HOLD؛ هیچ v29 allocation/execution مجاز نیست.

## 11. Non-authorization

این سند صرفاً قرارداد consolidated طراحی است. هیچ query implementation، SQL execution، test، CI، Registry entry، migration، ORM، schema، database یا data تغییر نمی‌کند. هیچ operational DB، backup، snapshot، WAL/SHM یا owner data باز یا بررسی نمی‌شود. Implementation فقط در محدودهٔ Task 041 و پس از تحقق پیش‌نیازهای آن قابل بررسی است.



---

### Historical source: DB_DES_068_MARKET_FX_JALALI_CONSOLIDATED_QUERY_CONTRACT_V1_2.md

# DB-DES-068 — Market/FX Jalali Consolidated Query Contract V1.2

تاریخ: 2026-12-21  
وضعیت: CONSOLIDATED DESIGN CONTRACT — SYNTHETIC-ONLY; NOT REGISTRY-APPROVED  
نسخهٔ query: `1.0.0-draft.4`  
مراجع: DB-DES-060، DB-DES-061، DB-DES-062، DB-DES-063، DB-DES-064، DB-DES-065، DB-DES-066، DB-DES-039 §§3.5 و 14.6، DB-DES-041 §5، `src/core/jalali.py`، `src/models/market.py`، `src/models/fx.py`

## 1. هدف، هویت و حدود ادعا

این سند نسخهٔ یکپارچه و immutable قرارداد query زیر است و DB-DES-067 (draft.3) و DB-DES-066 (draft.2) را supersede می‌کند؛ هر دو نسخهٔ قبلی به‌عنوان سابقه حفظ می‌شوند و برای پیاده‌سازی synthetic harness در Task 041 مبنا قرار می‌گیرد:

- `query_id`: `G2.MARKET_FX.JALALI_TUPLE_CURRENT_STATE`
- `query_version`: `1.0.0-draft.4`
- `scope`: `SYNTHETIC_CURRENT_STATE`
- `evidence_class`: `SYNTHETIC_ONLY`
- `comparator`: `SET_EQUALS`
- `tolerance`: `null`
- `admission_state`: `CONTRACT_CONSOLIDATED_NOT_REGISTRY_APPROVED`

DB-DES-062 و DB-DES-064 اسناد تاریخی و بدون تغییر باقی می‌مانند. در صورت تعارض، این سند برای نسخهٔ `1.0.0-draft.4` مرجع واحد است.

این query فقط وضعیت tuple جلالی را در fixture مصنوعی current-state طبقه‌بندی می‌کند. هیچ ادعایی دربارهٔ ردیف‌های دیتابیس عملیاتی، زمان درج، زمان اعمال migration، رعایت تاریخی constraintها، completeness تاریخی یا آمادگی Recovery ندارد. migrationهای v12/v13 cutoff ردیف‌ها نیستند. هر درخواست برای نتیجه‌گیری تاریخی/زمانی بدون lineage/cutoff معتبر باید `INDETERMINATE` شود، نه PASS.

این query نرخ FX، OHLC، Gregorian date validity، ترکیب هم‌زمان Gregorian/Jalali، uniqueness تجاری، approval، provenance یا سایر invariantها را بررسی نمی‌کند.

## 2. Source mapping و fixture schema

### 2.1 نگاشت source

| Logical table | Stable key | Jalali components |
|---|---|---|
| `market_daily` | `market_data_id` | `jalali_year`, `jalali_month`, `jalali_day` |
| `fx_rates` | `fx_rate_id` | `jalali_year`, `jalali_month`, `jalali_day` |

این نام‌ها با مدل‌های فعلی `src/models/market.py` و `src/models/fx.py` تطبیق داده شده‌اند. کلید و سه component باید در fixture دارای declared type دقیق `INTEGER` باشند. وجود هر دو جدول و تمام ستون‌های لازم الزامی است.

### 2.2 قرارداد synthetic fixture

هر case یک SQLite database تازه و خصوصی با `:memory:` می‌سازد. fixture حداقل ستون‌های جدول مربوط را با نام و declared type دقیق بالا ایجاد می‌کند. برای امکان تزریق حالت‌های malformed، fixture عمداً CHECK، UNIQUE و PRIMARY KEY constraintهای production model را کپی نمی‌کند؛ در نتیجه این تست‌ها نه ادعای parity با DDL عملیاتی دارند و نه امکان وقوع چنین ردیفی در دیتابیس production را اثبات می‌کنند.

این query فقط به نام ستون‌ها، declared typeها و مقادیر برگشتی وابسته است. stable key باید در result integer باشد و مقدار تکراری آن در هر scan باعث ERROR می‌شود. هیچ فایل موقت، مسیر ورودی، دیتابیس پروژه، backup، snapshot، WAL یا SHM مجاز نیست.

Declared type هر یک از پنج ستون لازم که غایب یا غیر از `INTEGER` باشد، یا نبود جدول/ستون، نتیجهٔ `BLOCKED` می‌دهد. runtime storage class جداگانه طبق §4 ارزیابی می‌شود.

## 3. Selection و query shape

برای هر جدول یک scan مستقل با SELECT ثابت داخلی انجام می‌شود؛ هیچ JOIN، dynamic identifier یا SQL caller-provided وجود ندارد. منطق ثابت هر statement:

```sql
SELECT <stable_key>, jalali_year, jalali_month, jalali_day
FROM <fixed_table>
WHERE jalali_year IS NOT NULL
   OR jalali_month IS NOT NULL
   OR jalali_day IS NOT NULL
ORDER BY <stable_key> ASC
```

جای‌نگهدارها فقط در کد ثابت دو statement مجزا هستند:
- `market_daily.market_data_id`
- `fx_rates.fx_rate_id`

Predicate باعث می‌شود tuple کاملاً NULL انتخاب نشود. Gregorian-only FX نیز خارج از result stream است. بنابراین:
- `not_applicable_count` وجود ندارد و نباید گزارش شود؛
- `rows_scanned` فقط تعداد ردیف‌های انتخاب‌شده و طبقه‌بندی‌شده است؛
- برای هر جدول کامل: `rows_scanned = compliant_count + len(violations)`.

ترتیب query باید stable key صعودی باشد. تکرار stable key در result، حتی اگر fixture schema آن را enforce نکند، `ERROR` است.

## 4. Row classification و type semantics

### 4.1 طبقه‌بندی

| Selected tuple | Result |
|---|---|
| هر سه component NULL | انتخاب نمی‌شود |
| یک یا دو component NULL و هیچ type error بالاتری وجود ندارد | `VIOLATION / JALALI_TUPLE_INCOMPLETE` |
| هر سه component integer و تاریخ معتبر | `COMPLIANT` |
| هر سه component integer ولی تاریخ نامعتبر | `VIOLATION / JALALI_DATE_INVALID` |
| هر component غیرNULL با SQLite storage class از نوع TEXT یا REAL | `VIOLATION / JALALI_COMPONENT_TYPE_INVALID` |
| component از نوع BLOB که به scalar JSON lossless قابل تبدیل نیست | `ERROR` و عدم انتشار نتیجهٔ جزئی |

هر violation فقط یک record دارد. precedence:
1. BLOB/non-lossless value یا malformed row key/result → `ERROR`.
2. هر component غیرNULL با runtime storage class غیر INTEGER از نوع TEXT/REAL → `JALALI_COMPONENT_TYPE_INVALID`.
3. tuple ناقص → `JALALI_TUPLE_INCOMPLETE`.
4. tuple کامل ولی نامعتبر طبق validator → `JALALI_DATE_INVALID`.
5. در غیر این صورت COMPLIANT.

هیچ cast، parse، coercion، rounding یا normalization مجاز نیست. در SQLite Boolean storage class مستقل وجود ندارد؛ مقدار Python bool در bind به INTEGER 1/0 تبدیل می‌شود و از storage class قابل تفکیک از integer نیست. قرارداد ادعای تشخیص Boolean مستقل ندارد.

### 4.2 Calendar validator

اعتبار تقویمی باید مستقیماً از تابع موجود پروژه `src.core.jalali.is_valid_jalali_components(year, month, day)` استفاده کند. تابع `validate_jalali_date` نیز type دقیق `int` را برای tuple پایتونی کنترل می‌کند، اما runtime SQLite storage class ابتدا طبق قواعد بالا ارزیابی می‌شود. ایجاد validator موازی یا الگوریتم leap-year جدید مجاز نیست.

## 5. Result envelope

### 5.1 موفقیت کامل یا violation

برای `PASS` و `VIOLATION`، envelope دقیقاً شامل این فیلدها است:

- `query_id`: مقدار ثابت §1
- `query_version`: `1.0.0-draft.4`
- `scope`: `SYNTHETIC_CURRENT_STATE`
- `status`: `PASS` یا `VIOLATION`
- `tables`: آرایهٔ دقیقاً دو عضوی، ابتدا `market_daily` سپس `fx_rates`
- `total_violations`: مجموع طول violations هر دو جدول
- `evidence_class`: `SYNTHETIC_ONLY`

هر table result دقیقاً شامل `table_name`, `rows_scanned`, `compliant_count`, `violations`, `selection_scope` است. مقدار `selection_scope` دقیقاً `NON_NULL_JALALI_TUPLE_ONLY` است. هر violation دقیقاً شامل `row_key`, `reason_code`, `year`, `month`, `day` است. scalarهای خام حفظ می‌شوند؛ هیچ مقدار به integer تبدیل نمی‌شود.

### 5.2 عدم انتشار نتیجهٔ جزئی

برای `BLOCKED`, `ERROR` یا `INDETERMINATE`:
- `tables` باید آرایهٔ خالی باشد؛
- `total_violations` باید صفر باشد؛
- هیچ partial scan یا partial table result منتشر نمی‌شود؛
- diagnostic در harness/test evidence بیرون از result envelope ثبت می‌شود و به schema رسمی envelope فیلد تازه‌ای اضافه نمی‌کند.

Status derivation:
- هر دو scan کامل، بدون violation و با schema/capability معتبر: `PASS`.
- هر دو scan کامل و حداقل یک violation: `VIOLATION`.
- جدول/ستون/type اعلام‌شدهٔ ناسازگار، یا ورودی/عملیات ممنوع: `BLOCKED`.
- exception، truncated fetch، duplicate row key، BLOB غیرقابل serialization یا خروجی malformed: `ERROR`.
- درخواست نتیجه‌گیری تاریخی/زمانی بدون cutoff و lineage معتبر: `INDETERMINATE`.

PASS فقط اعتبار tupleهای انتخاب‌شده در fixture مصنوعی جاری را می‌رساند.

## 6. Comparator و deterministic ordering

Comparator دقیقاً `SET_EQUALS` است؛ این enum در DB-DES-039 §3.5 و DB-DES-041 §5 مجاز است. DB-DES-039 §14.6 الزام می‌کند comparator دقیقاً در Registry entry immutable همان query bind شود. تطبیق allowlist و semantics در DB-DES-065 ثبت شده است.

Equality روی set دقیق tupleهای زیر اعمال می‌شود:

`(table_name, row_key, reason_code, year, month, day)`

هیچ tolerance، coercion، normalization، fuzzy matching یا count-only comparison مجاز نیست. `tolerance=null`.

Ordering شرط مستقلی است: در هر جدول `row_key` صعودی. SET_EQUALS ترتیب را نمی‌سنجد؛ بنابراین regression ordering باید با assertion مستقل fail شود اگر ترتیب خروجی نادرست باشد، حتی اگر set یکسان باشد.

## 7. Exact expected-result regression matrix

هر case مستقل است و هر case یک database تازه می‌سازد. در جدول، `M` برابر `market_daily` و `F` برابر `fx_rates` است. در notation `scanned/compliant/violations`، مقادیر به ترتیب `rows_scanned`, `compliant_count`, و آرایهٔ violations هستند. جدول بدون اشاره مقدار `0/0/[]` دارد.

| Case | Input | Status | Exact expected result |
|---|---|---|---|
| C01 | M key 1: (NULL,NULL,NULL) | PASS | M 0/0/[]; F 0/0/[]; total=0 |
| C02 | F key 1: Gregorian rate_date present; Jalali tuple all NULL | PASS | M 0/0/[]; F 0/0/[]; total=0 |
| C03 | M key 11: (1403,NULL,NULL) | VIOLATION | M 1/0/[(11,JALALI_TUPLE_INCOMPLETE,1403,NULL,NULL)]; F 0/0/[]; total=1 |
| C04 | F key 21: (1403,12,NULL) | VIOLATION | M 0/0/[]; F 1/0/[(21,JALALI_TUPLE_INCOMPLETE,1403,12,NULL)]; total=1 |
| C05 | M keys 12:(1403,1,1), 13:(1403,12,30) | PASS | M 2/2/[]; F 0/0/[]; total=0 |
| C06 | F keys 22:(1402,1,1), 23:(1403,12,30) | PASS | M 0/0/[]; F 2/2/[]; total=0 |
| C07 | M keys 31:(1403,0,10), 32:(1403,13,1), 33:(1403,1,0), 34:(1403,1,32) | VIOLATION | M 4/0/[(31,JALALI_DATE_INVALID,1403,0,10),(32,JALALI_DATE_INVALID,1403,13,1),(33,JALALI_DATE_INVALID,1403,1,0),(34,JALALI_DATE_INVALID,1403,1,32)]; F 0/0/[]; total=4 |
| C08 | M key 41: (1402,12,30), non-leap Esfand 30 | VIOLATION | M 1/0/[(41,JALALI_DATE_INVALID,1402,12,30)]; F 0/0/[]; total=1 |
| C09 | M key 42: (1403,12,30), leap Esfand 30 | PASS | M 1/1/[]; F 0/0/[]; total=0 |
| C10 | M key 51: TEXT year "1403x", INTEGER month=1, day=1; and independent REAL-component subcase | VIOLATION | Each selected row yields one JALALI_COMPONENT_TYPE_INVALID tuple preserving the raw TEXT/REAL scalar; no coercion. Each subcase has M scanned=1, compliant=0, one violation; F 0/0/[]; total=1. |
| C11 | Independent schema subcases: missing table, missing required column, or required declared type not INTEGER | BLOCKED | tables=[]; total=0; no partial scan; diagnostic asserted outside envelope: `REQUIRED_TABLE_MISSING`, `REQUIRED_COLUMN_MISSING`, یا `DECLARED_TYPE_MISMATCH` مطابق subcase. |
| C12 | Independent failure subcases: query exception, truncated fetch, duplicate row key, or non-serializable BLOB component | ERROR | tables=[]; total=0; no partial scan; diagnostic asserted outside envelope: `QUERY_EXECUTION_FAILED`, `RESULT_TRUNCATED`, `DUPLICATE_ROW_KEY`, یا `COMPONENT_BLOB_UNSERIALIZABLE` مطابق subcase. |
| C13 | M inserted keys 9,2,5, each (1403,NULL,NULL) | VIOLATION | M 3/0/[(2,JALALI_TUPLE_INCOMPLETE,1403,NULL,NULL),(5,JALALI_TUPLE_INCOMPLETE,1403,NULL,NULL),(9,JALALI_TUPLE_INCOMPLETE,1403,NULL,NULL)]; F 0/0/[]; total=3. Repeated run must return identical order. |
| C14 | Attempts to submit DDL/DML, ATTACH, PRAGMA mutation, extension loading, arbitrary SQL or caller-supplied path/connection | BLOCKED | tables=[]; total=0; rejection before caller SQL/path/connection can be used. Test-side rejection labels are `WRITE_OPERATION_DENIED` (DDL/DML), `ATTACH_DENIED`, `PRAGMA_MUTATION_DENIED`, `EXTENSION_LOADING_DENIED`, `UNSUPPORTED_SQL_INPUT`, `UNSUPPORTED_PATH_INPUT`, and `UNSUPPORTED_CONNECTION_INPUT`; these are harness assertions, not fields in the query result envelope. |

برای C10 و C11 و C12 هر subcase اجرای مستقل دارد؛ case family شماره‌گذاری‌شده حفظ می‌شود اما هر subcase fixture مجزاست. در C10، subcase اول دقیقاً TEXT `1403x` و subcase دوم دقیقاً REAL `1403.5` را در year قرار می‌دهد؛ expected tupleها به‌ترتیب `(51,JALALI_COMPONENT_TYPE_INVALID,"1403x",1,1)` و `(51,JALALI_COMPONENT_TYPE_INVALID,1403.5,1,1)` هستند. در هر دو subcase `rows_scanned=1`, `compliant_count=0`, `total_violations=1` است.

## 8. Runtime read-only and isolation requirements

1. Fixture creation و seed فقط توسط test fixture builder داخلی و پیش از فعال‌شدن read-only authorizer انجام می‌شود.
2. پس از seed، مسیر query فقط SELECT ثابت و metadata introspection مجاز را می‌پذیرد.
3. SQLite authorizer باید DDL، DML، ATTACH/DETACH، PRAGMA mutation و extension loading را در مسیر query رد کند؛ `query_only` نیز برای connection query فعال شود.
4. API query هیچ argumentای برای connection، path، SQL، table/column identifier، WHERE fragment، comparator یا filesystem location نمی‌پذیرد. query_id/version فقط از internal allowlist resolve می‌شود.
5. API باید پیش از اجرای هر query هر تلاش برای استفاده از ورودی ممنوع را fail-closed کند.
6. تست‌ها باید ثابت کنند query دادهٔ fixture را تغییر نمی‌دهد و هیچ فایل یا connection خارجی باز نمی‌کند.
7. این محدودیت‌ها باید با تست runtime اثبات شوند؛ static inspection یا توضیح در کد کافی نیست.

## 9. Registry admission fields — design-only

برای Registry entry آینده:
- `query_id`: مقدار §1
- `query_version`: `1.0.0-draft.4`
- `statement_id`: شناسهٔ ثابت implementation که در Task 041 ثبت خواهد شد؛ در این سند هنوز صادر نشده است.
- `parameter_schema`: بدون پارامتر داده‌ای؛ فقط dispatch داخلی query ID/version. ورودی SQL/path/connection وجود ندارد.
- `result_schema`: دقیقاً §5.
- `comparator_allowlist`: فقط `SET_EQUALS`.
- `read_only_proof_id`: پس از اجرای تست‌های runtime Task 041 صادر می‌شود؛ فعلاً صادر نشده است.

این سند خود Registry entry اجرایی نیست و `data_invariants[]` را پر نمی‌کند.

## 10. Open items و gate

- F-01: RESOLVED — selected-row semantics و حذف not_applicable_count.
- F-02: RESOLVED — declared schema در برابر runtime storage class، no coercion و محدودیت SQLite Boolean.
- F-03: RESOLVED — 14 case family با expected result دقیق.
- F-04: RESOLVED AT CONTRACT LEVEL — DB-DES-065 و comparator allowlist reconciliation.
- F-05: OPEN — نیازمند implementation synthetic-only و runtime read-only tests.
- Historical cutoff/legacy coverage: NOT DEFINED؛ درخواست تاریخی باید INDETERMINATE بماند.
- Live schema parity: NOT VERIFIED و خارج از این synthetic task.
- Registry admission: NOT APPROVED.
- G2: OPEN.
- Phase B: NOT READY.
- Historical-v9 v28 forward upgrade: HOLD؛ هیچ v29 allocation/execution مجاز نیست.

## 11. Non-authorization

این سند صرفاً قرارداد consolidated طراحی است. هیچ query implementation، SQL execution، test، CI، Registry entry، migration، ORM، schema، database یا data تغییر نمی‌کند. هیچ operational DB، backup، snapshot، WAL/SHM یا owner data باز یا بررسی نمی‌شود. Implementation فقط در محدودهٔ Task 041 و پس از تحقق پیش‌نیازهای آن قابل بررسی است.



## Absorbed source artifacts — Market/FX evidence JSON

The following exact JSON artifacts are preserved verbatim as supporting evidence. They are data artifacts, not independent approvals; provenance and admission limits remain as stated in the current W7 sections and Master Packet.


---

### Artifact: market_fx_preflight_sample.json

```json
{
  "generated_at_utc": "2026-11-20T09:54:41.372397+00:00",
  "read_only": true,
  "database_connection": false,
  "ingestion_performed": false,
  "results": [
    {
      "feed": "MarketDaily",
      "status": "WARNING",
      "artifact": {
        "path": "D:\\winprojects\\analyzer\\saman_price_history.csv",
        "sha256": "d94f27405f257b4010e1d2b7db4a554311484a6dde2b35a9c81c548f381c1413",
        "size_bytes": 2400,
        "file_type": "csv",
        "worksheet_names": []
      },
      "headers": [
        "J-Date",
        "Open",
        "High",
        "Low",
        "Close",
        "Final",
        "Volume",
        "Value",
        "No",
        "Ticker",
        "Name",
        "Market"
      ],
      "data_rows": 21,
      "validated_rows": 21,
      "approved_fields": [
        "J-Date",
        "Close",
        "Volume",
        "No",
        "Value"
      ],
      "ignored_fields": [
        "Final",
        "Open",
        "High",
        "Low"
      ],
      "value_policy": "Value validated and preserved independently; never computed from Volume × Close.",
      "economic_key": {
        "codal_symbol": "سامان",
        "date_field": "J-Date"
      },
      "provenance": {
        "source_identity": "CODAL (owner-approved; artifact linkage unverified)",
        "source_publication_identity": "UNKNOWN",
        "artifact_identity": "SHA-256 identifies byte equality only",
        "revision_identity": "UNKNOWN",
        "source_published_at": "UNKNOWN",
        "source_available_at": "UNKNOWN",
        "ingested_at": "NOT_INGESTED"
      },
      "issues": [
        {
          "severity": "WARNING",
          "code": "PROVENANCE_UNKNOWN",
          "message": "Publication, first availability, and revision evidence are absent; artifact hash does not establish source identity."
        }
      ]
    },
    {
      "feed": "EXCHANGE_CENTER",
      "status": "WARNING",
      "artifact": {
        "path": "D:\\winprojects\\analyzer\\dollar-history.xlsx",
        "sha256": "eb85250100438335accb06ca1fdf364304887a71e361258b93836d3a90dd6fcf",
        "size_bytes": 14349,
        "file_type": "xlsx",
        "worksheet_names": [
          "Sheet"
        ]
      },
      "mapping": {
        "date_headers": [
          "تاریخ",
          "تاريخ"
        ],
        "sell_headers": [
          "فروش (ریال)",
          "فروش(ریال)",
          "فروش"
        ],
        "rate_type": "EXCHANGE_CENTER",
        "pair": "USD/IRR",
        "conversion": "none"
      },
      "observations": [
        {
          "sheet": "Sheet",
          "date_cell": "A4",
          "source_date": "1405-08-28",
          "sell_cell": "C4",
          "source_sell_rate": "1936329",
          "economic_key": "1405-08-28|USD/IRR|EXCHANGE_CENTER"
        },
        {
          "sheet": "Sheet",
          "date_cell": "A5",
          "source_date": "1405-08-27",
          "sell_cell": "C5",
          "source_sell_rate": "1932464",
          "economic_key": "1405-08-27|USD/IRR|EXCHANGE_CENTER"
        },
        {
          "sheet": "Sheet",
          "date_cell": "A6",
          "source_date": "1405-08-26",
          "sell_cell": "C6",
          "source_sell_rate": "1928607",
          "economic_key": "1405-08-26|USD/IRR|EXCHANGE_CENTER"
        },
        {
          "sheet": "Sheet",
          "date_cell": "A7",
          "source_date": "1405-08-25",
          "sell_cell": "C7",
          "source_sell_rate": "1924758",
          "economic_key": "1405-08-25|USD/IRR|EXCHANGE_CENTER"
        },
        {
          "sheet": "Sheet",
          "date_cell": "A8",
          "source_date": "1405-08-24",
          "sell_cell": "C8",
          "source_sell_rate": "1920916",
          "economic_key": "1405-08-24|USD/IRR|EXCHANGE_CENTER"
        },
        {
          "sheet": "Sheet",
          "date_cell": "A9",
          "source_date": "1405-08-23",
          "sell_cell": "C9",
          "source_sell_rate": "1917082",
          "economic_key": "1405-08-23|USD/IRR|EXCHANGE_CENTER"
        },
        {
          "sheet": "Sheet",
          "date_cell": "A10",
          "source_date": "1405-08-22",
          "sell_cell": "C10",
          "source_sell_rate": "1913255",
          "economic_key": "1405-08-22|USD/IRR|EXCHANGE_CENTER"
        },
        {
          "sheet": "Sheet",
          "date_cell": "A11",
          "source_date": "1405-08-21",
          "sell_cell": "C11",
          "source_sell_rate": "1913255",
          "economic_key": "1405-08-21|USD/IRR|EXCHANGE_CENTER"
        },
        {
          "sheet": "Sheet",
          "date_cell": "A12",
          "source_date": "1405-08-20",
          "sell_cell": "C12",
          "source_sell_rate": "1909436",
          "economic_key": "1405-08-20|USD/IRR|EXCHANGE_CENTER"
        },
        {
          "sheet": "Sheet",
          "date_cell": "A13",
          "source_date": "1405-08-19",
          "sell_cell": "C13",
          "source_sell_rate": "1905625",
          "economic_key": "1405-08-19|USD/IRR|EXCHANGE_CENTER"
        },
        {
          "sheet": "Sheet",
          "date_cell": "A14",
          "source_date": "1405-08-18",
          "sell_cell": "C14",
          "source_sell_rate": "1901821",
          "economic_key": "1405-08-18|USD/IRR|EXCHANGE_CENTER"
        },
        {
          "sheet": "Sheet",
          "date_cell": "A15",
          "source_date": "1405-08-17",
          "sell_cell": "C15",
          "source_sell_rate": "1898025",
          "economic_key": "1405-08-17|USD/IRR|EXCHANGE_CENTER"
        },
        {
          "sheet": "Sheet",
          "date_cell": "A16",
          "source_date": "1405-08-16",
          "sell_cell": "C16",
          "source_sell_rate": "1894237",
          "economic_key": "1405-08-16|USD/IRR|EXCHANGE_CENTER"
        },
        {
          "sheet": "Sheet",
          "date_cell": "A17",
          "source_date": "1405-08-15",
          "sell_cell": "C17",
          "source_sell_rate": "1890456",
          "economic_key": "1405-08-15|USD/IRR|EXCHANGE_CENTER"
        },
        {
          "sheet": "Sheet",
          "date_cell": "A18",
          "source_date": "1405-08-14",
          "sell_cell": "C18",
          "source_sell_rate": "1890456",
          "economic_key": "1405-08-14|USD/IRR|EXCHANGE_CENTER"
        },
        {
          "sheet": "Sheet",
          "date_cell": "A19",
          "source_date": "1405-08-13",
          "sell_cell": "C19",
          "source_sell_rate": "1886682",
          "economic_key": "1405-08-13|USD/IRR|EXCHANGE_CENTER"
        },
        {
          "sheet": "Sheet",
          "date_cell": "A20",
          "source_date": "1405-08-12",
          "sell_cell": "C20",
          "source_sell_rate": "1882917",
          "economic_key": "1405-08-12|USD/IRR|EXCHANGE_CENTER"
        },
        {
          "sheet": "Sheet",
          "date_cell": "A21",
          "source_date": "1405-08-11",
          "sell_cell": "C21",
          "source_sell_rate": "1879158",
          "economic_key": "1405-08-11|USD/IRR|EXCHANGE_CENTER"
        },
        {
          "sheet": "Sheet",
          "date_cell": "A22",
          "source_date": "1405-08-10",
          "sell_cell": "C22",
          "source_sell_rate": "1875407",
          "economic_key": "1405-08-10|USD/IRR|EXCHANGE_CENTER"
        }
      ],
      "validated_rows": 19,
      "provenance": {
        "source_identity": "EXCHANGE_CENTER (owner-approved; workbook linkage unverified)",
        "source_publication_identity": "UNKNOWN",
        "artifact_identity": "SHA-256 identifies byte equality only",
        "revision_identity": "UNKNOWN",
        "source_published_at": "UNKNOWN",
        "source_available_at": "UNKNOWN",
        "ingested_at": "NOT_INGESTED"
      },
      "issues": [
        {
          "severity": "WARNING",
          "code": "PROVENANCE_UNKNOWN",
          "message": "Workbook-to-profile linkage, publication/availability times, and revision identity remain unverified."
        }
      ]
    },
    {
      "feed": "FREE_MARKET",
      "status": "BLOCKED",
      "code": "BLOCKED_NO_SAMPLE",
      "samples": [],
      "message": "No FREE_MARKET sample found; schema and mapping not inferred."
    }
  ],
  "overall_status": "BLOCKED"
}

```


---

### Artifact: market_fx_source_evidence.json

```json
{
  "dossier_id": "DB_AUD_011_MARKET_FX_SOURCE_PROVENANCE_DOSSIER",
  "generated_at_utc": "2026-11-20T10:09:53.267945+00:00",
  "evidence_status_legend": [
    "OFFICIAL_SOURCE_VERIFIED",
    "LOCALLY_TRACEABLE",
    "ARTIFACT_OBSERVED",
    "INFERRED",
    "UNVERIFIED",
    "UNKNOWN",
    "BLOCKED"
  ],
  "scope": "Read-only source trace; no owner download script executed, no source artifact changed, no database inspected or modified.",
  "official_sources": [
    {
      "name": "CODAL",
      "homepage_url": "https://www.codal.ir/",
      "search_api_url": "https://search.codal.ir/api/search/v2/q",
      "status": "UNVERIFIED",
      "note": "These are official-site/API locations, but no evidence ties a specific endpoint invocation or publication record to saman_price_history.csv."
    },
    {
      "name": "Iran Exchange Center",
      "homepage_url": "https://ice.ir/",
      "market_view_url": "https://ice.ir/market-view/currency",
      "status": "OFFICIAL_SOURCE_VERIFIED",
      "note": "The official page identifies a market-view page for remittance rates and exposes a date label. Its retrieved content did not expose dated historical records or a source profile/record identity for the workbook rows."
    }
  ],
  "artifacts": {
    "market": {
      "path": "saman_price_history.csv",
      "sha256": "d94f27405f257b4010e1d2b7db4a554311484a6dde2b35a9c81c548f381c1413",
      "size_bytes": 2400,
      "file_type": "csv",
      "records": 21,
      "headers_as_read": [
        "J-Date",
        "Open",
        "High",
        "Low",
        "Close",
        "Final",
        "Volume",
        "Value",
        "No",
        "Ticker",
        "Name",
        "Market"
      ],
      "provenance": {
        "source_identity": {
          "value": "CODAL (owner-approved semantic source)",
          "status": "LOCALLY_TRACEABLE",
          "note": "Owner decisions are recorded in database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md ?9.30 and DB_DES_005 ?13.10; this does not link this file to a specific CODAL record."
        },
        "source_profile": {
          "value": "UNKNOWN",
          "status": "UNKNOWN",
          "note": "No owner downloader/configuration/profile file was located in the available project files."
        },
        "source_record_identity": {
          "value": "UNKNOWN",
          "status": "BLOCKED",
          "note": "No publication ID, TracingNo, official page URL, response manifest, or other stable identifier is present in the CSV or linked by a local producer script."
        },
        "source_revision_identity": {
          "value": "UNKNOWN",
          "status": "UNKNOWN",
          "note": "No source-issued revision/correction ID or chronology evidence found."
        },
        "source_published_at": {
          "value": "UNKNOWN",
          "status": "UNKNOWN",
          "note": "No source publication metadata/record identified."
        },
        "source_available_at": {
          "value": "UNKNOWN",
          "status": "UNKNOWN",
          "note": "No first-availability evidence identified."
        },
        "ingested_at": {
          "value": "UNKNOWN",
          "status": "UNKNOWN",
          "note": "No database ingestion audit was performed in this task."
        },
        "artifact_sha256": {
          "value": "d94f27405f257b4010e1d2b7db4a554311484a6dde2b35a9c81c548f381c1413",
          "status": "ARTIFACT_OBSERVED",
          "note": "Hash identifies these bytes only."
        },
        "artifact_created_at": {
          "value": "UNKNOWN",
          "status": "UNKNOWN",
          "note": "CSV has no embedded created-at field; filesystem timestamps are excluded as evidence."
        },
        "transformation_method": {
          "value": "UNKNOWN",
          "status": "BLOCKED",
          "note": "Owner-specific producer script/command and source response were not present in accessible project files; direct download vs transformed/manual output cannot be classified."
        }
      },
      "local_to_source_comparison": {
        "counts": {
          "total": 21,
          "official_exact_matches": 0,
          "official_differences": 0,
          "not_comparable": 21
        },
        "reason": "No CODAL source record can be selected without the producer evidence or a stable publication identifier. All records and local values are retained below; no guessed record ID.",
        "observations": [
          {
            "local_csv_line": 2,
            "local_values_as_read": {
              "J-Date": "1402-01-08",
              "Close": "3022",
              "Volume": "14738930",
              "No": "263",
              "Value": "44541046460",
              "Ticker": "\u0633\u0627\u0645\u0627\u0646"
            },
            "official_source_record_identity": "UNKNOWN",
            "comparison_outcome": "NOT_COMPARABLE",
            "comparison_evidence_status": "BLOCKED",
            "comparison_reason": "No producer script/configuration, CODAL TracingNo/publication URL, or source response manifest was available to select the corresponding official record. No record ID was inferred from ticker/date."
          },
          {
            "local_csv_line": 3,
            "local_values_as_read": {
              "J-Date": "1402-01-09",
              "Close": "3112",
              "Volume": "10918715",
              "No": "208",
              "Value": "33979041080",
              "Ticker": "\u0633\u0627\u0645\u0627\u0646"
            },
            "official_source_record_identity": "UNKNOWN",
            "comparison_outcome": "NOT_COMPARABLE",
            "comparison_evidence_status": "BLOCKED",
            "comparison_reason": "No producer script/configuration, CODAL TracingNo/publication URL, or source response manifest was available to select the corresponding official record. No record ID was inferred from ticker/date."
          },
          {
            "local_csv_line": 4,
            "local_values_as_read": {
              "J-Date": "1402-01-14",
              "Close": "3205",
              "Volume": "6853871",
              "No": "169",
              "Value": "21966656555",
              "Ticker": "\u0633\u0627\u0645\u0627\u0646"
            },
            "official_source_record_identity": "UNKNOWN",
            "comparison_outcome": "NOT_COMPARABLE",
            "comparison_evidence_status": "BLOCKED",
            "comparison_reason": "No producer script/configuration, CODAL TracingNo/publication URL, or source response manifest was available to select the corresponding official record. No record ID was inferred from ticker/date."
          },
          {
            "local_csv_line": 5,
            "local_values_as_read": {
              "J-Date": "1402-01-15",
              "Close": "3254",
              "Volume": "326247149",
              "No": "5223",
              "Value": "1072602451231",
              "Ticker": "\u0633\u0627\u0645\u0627\u0646"
            },
            "official_source_record_identity": "UNKNOWN",
            "comparison_outcome": "NOT_COMPARABLE",
            "comparison_evidence_status": "BLOCKED",
            "comparison_reason": "No producer script/configuration, CODAL TracingNo/publication URL, or source response manifest was available to select the corresponding official record. No record ID was inferred from ticker/date."
          },
          {
            "local_csv_line": 6,
            "local_values_as_read": {
              "J-Date": "1402-01-16",
              "Close": "3386",
              "Volume": "104154742",
              "No": "2077",
              "Value": "349843581079",
              "Ticker": "\u0633\u0627\u0645\u0627\u0646"
            },
            "official_source_record_identity": "UNKNOWN",
            "comparison_outcome": "NOT_COMPARABLE",
            "comparison_evidence_status": "BLOCKED",
            "comparison_reason": "No producer script/configuration, CODAL TracingNo/publication URL, or source response manifest was available to select the corresponding official record. No record ID was inferred from ticker/date."
          },
          {
            "local_csv_line": 7,
            "local_values_as_read": {
              "J-Date": "1402-01-19",
              "Close": "3335",
              "Volume": "107774424",
              "No": "2608",
              "Value": "362649702532",
              "Ticker": "\u0633\u0627\u0645\u0627\u0646"
            },
            "official_source_record_identity": "UNKNOWN",
            "comparison_outcome": "NOT_COMPARABLE",
            "comparison_evidence_status": "BLOCKED",
            "comparison_reason": "No producer script/configuration, CODAL TracingNo/publication URL, or source response manifest was available to select the corresponding official record. No record ID was inferred from ticker/date."
          },
          {
            "local_csv_line": 8,
            "local_values_as_read": {
              "J-Date": "1402-01-20",
              "Close": "3390",
              "Volume": "77622414",
              "No": "1812",
              "Value": "262562412711",
              "Ticker": "\u0633\u0627\u0645\u0627\u0646"
            },
            "official_source_record_identity": "UNKNOWN",
            "comparison_outcome": "NOT_COMPARABLE",
            "comparison_evidence_status": "BLOCKED",
            "comparison_reason": "No producer script/configuration, CODAL TracingNo/publication URL, or source response manifest was available to select the corresponding official record. No record ID was inferred from ticker/date."
          },
          {
            "local_csv_line": 9,
            "local_values_as_read": {
              "J-Date": "1402-01-21",
              "Close": "3349",
              "Volume": "65834443",
              "No": "1591",
              "Value": "224275643918",
              "Ticker": "\u0633\u0627\u0645\u0627\u0646"
            },
            "official_source_record_identity": "UNKNOWN",
            "comparison_outcome": "NOT_COMPARABLE",
            "comparison_evidence_status": "BLOCKED",
            "comparison_reason": "No producer script/configuration, CODAL TracingNo/publication URL, or source response manifest was available to select the corresponding official record. No record ID was inferred from ticker/date."
          },
          {
            "local_csv_line": 10,
            "local_values_as_read": {
              "J-Date": "1402-01-22",
              "Close": "3363",
              "Volume": "63971513",
              "No": "1121",
              "Value": "213366619095",
              "Ticker": "\u0633\u0627\u0645\u0627\u0646"
            },
            "official_source_record_identity": "UNKNOWN",
            "comparison_outcome": "NOT_COMPARABLE",
            "comparison_evidence_status": "BLOCKED",
            "comparison_reason": "No producer script/configuration, CODAL TracingNo/publication URL, or source response manifest was available to select the corresponding official record. No record ID was inferred from ticker/date."
          },
          {
            "local_csv_line": 11,
            "local_values_as_read": {
              "J-Date": "1402-01-26",
              "Close": "3435",
              "Volume": "54881290",
              "No": "832",
              "Value": "188416747098",
              "Ticker": "\u0633\u0627\u0645\u0627\u0646"
            },
            "official_source_record_identity": "UNKNOWN",
            "comparison_outcome": "NOT_COMPARABLE",
            "comparison_evidence_status": "BLOCKED",
            "comparison_reason": "No producer script/configuration, CODAL TracingNo/publication URL, or source response manifest was available to select the corresponding official record. No record ID was inferred from ticker/date."
          },
          {
            "local_csv_line": 12,
            "local_values_as_read": {
              "J-Date": "1402-01-27",
              "Close": "3535",
              "Volume": "71717296",
              "No": "1230",
              "Value": "252979985587",
              "Ticker": "\u0633\u0627\u0645\u0627\u0646"
            },
            "official_source_record_identity": "UNKNOWN",
            "comparison_outcome": "NOT_COMPARABLE",
            "comparison_evidence_status": "BLOCKED",
            "comparison_reason": "No producer script/configuration, CODAL TracingNo/publication URL, or source response manifest was available to select the corresponding official record. No record ID was inferred from ticker/date."
          },
          {
            "local_csv_line": 13,
            "local_values_as_read": {
              "J-Date": "1402-01-28",
              "Close": "3632",
              "Volume": "100339604",
              "No": "1616",
              "Value": "363936087392",
              "Ticker": "\u0633\u0627\u0645\u0627\u0646"
            },
            "official_source_record_identity": "UNKNOWN",
            "comparison_outcome": "NOT_COMPARABLE",
            "comparison_evidence_status": "BLOCKED",
            "comparison_reason": "No producer script/configuration, CODAL TracingNo/publication URL, or source response manifest was available to select the corresponding official record. No record ID was inferred from ticker/date."
          },
          {
            "local_csv_line": 14,
            "local_values_as_read": {
              "J-Date": "1402-01-29",
              "Close": "3735",
              "Volume": "31021654",
              "No": "546",
              "Value": "115852158005",
              "Ticker": "\u0633\u0627\u0645\u0627\u0646"
            },
            "official_source_record_identity": "UNKNOWN",
            "comparison_outcome": "NOT_COMPARABLE",
            "comparison_evidence_status": "BLOCKED",
            "comparison_reason": "No producer script/configuration, CODAL TracingNo/publication URL, or source response manifest was available to select the corresponding official record. No record ID was inferred from ticker/date."
          },
          {
            "local_csv_line": 15,
            "local_values_as_read": {
              "J-Date": "1402-01-30",
              "Close": "3847",
              "Volume": "66422735",
              "No": "1689",
              "Value": "253256754007",
              "Ticker": "\u0633\u0627\u0645\u0627\u0646"
            },
            "official_source_record_identity": "UNKNOWN",
            "comparison_outcome": "NOT_COMPARABLE",
            "comparison_evidence_status": "BLOCKED",
            "comparison_reason": "No producer script/configuration, CODAL TracingNo/publication URL, or source response manifest was available to select the corresponding official record. No record ID was inferred from ticker/date."
          },
          {
            "local_csv_line": 16,
            "local_values_as_read": {
              "J-Date": "1402-02-04",
              "Close": "3927",
              "Volume": "32251027",
              "No": "833",
              "Value": "126033590915",
              "Ticker": "\u0633\u0627\u0645\u0627\u0646"
            },
            "official_source_record_identity": "UNKNOWN",
            "comparison_outcome": "NOT_COMPARABLE",
            "comparison_evidence_status": "BLOCKED",
            "comparison_reason": "No producer script/configuration, CODAL TracingNo/publication URL, or source response manifest was available to select the corresponding official record. No record ID was inferred from ticker/date."
          },
          {
            "local_csv_line": 17,
            "local_values_as_read": {
              "J-Date": "1402-02-05",
              "Close": "4025",
              "Volume": "47467746",
              "No": "859",
              "Value": "191046354343",
              "Ticker": "\u0633\u0627\u0645\u0627\u0646"
            },
            "official_source_record_identity": "UNKNOWN",
            "comparison_outcome": "NOT_COMPARABLE",
            "comparison_evidence_status": "BLOCKED",
            "comparison_reason": "No producer script/configuration, CODAL TracingNo/publication URL, or source response manifest was available to select the corresponding official record. No record ID was inferred from ticker/date."
          },
          {
            "local_csv_line": 18,
            "local_values_as_read": {
              "J-Date": "1402-02-06",
              "Close": "3950",
              "Volume": "48334345",
              "No": "1538",
              "Value": "193124863601",
              "Ticker": "\u0633\u0627\u0645\u0627\u0646"
            },
            "official_source_record_identity": "UNKNOWN",
            "comparison_outcome": "NOT_COMPARABLE",
            "comparison_evidence_status": "BLOCKED",
            "comparison_reason": "No producer script/configuration, CODAL TracingNo/publication URL, or source response manifest was available to select the corresponding official record. No record ID was inferred from ticker/date."
          },
          {
            "local_csv_line": 19,
            "local_values_as_read": {
              "J-Date": "1402-02-09",
              "Close": "3920",
              "Volume": "83642317",
              "No": "1922",
              "Value": "326369438567",
              "Ticker": "\u0633\u0627\u0645\u0627\u0646"
            },
            "official_source_record_identity": "UNKNOWN",
            "comparison_outcome": "NOT_COMPARABLE",
            "comparison_evidence_status": "BLOCKED",
            "comparison_reason": "No producer script/configuration, CODAL TracingNo/publication URL, or source response manifest was available to select the corresponding official record. No record ID was inferred from ticker/date."
          },
          {
            "local_csv_line": 20,
            "local_values_as_read": {
              "J-Date": "1402-02-10",
              "Close": "3901",
              "Volume": "25980468",
              "No": "570",
              "Value": "102287320767",
              "Ticker": "\u0633\u0627\u0645\u0627\u0646"
            },
            "official_source_record_identity": "UNKNOWN",
            "comparison_outcome": "NOT_COMPARABLE",
            "comparison_evidence_status": "BLOCKED",
            "comparison_reason": "No producer script/configuration, CODAL TracingNo/publication URL, or source response manifest was available to select the corresponding official record. No record ID was inferred from ticker/date."
          },
          {
            "local_csv_line": 21,
            "local_values_as_read": {
              "J-Date": "1402-02-11",
              "Close": "3936",
              "Volume": "97572277",
              "No": "1979",
              "Value": "374941422663",
              "Ticker": "\u0633\u0627\u0645\u0627\u0646"
            },
            "official_source_record_identity": "UNKNOWN",
            "comparison_outcome": "NOT_COMPARABLE",
            "comparison_evidence_status": "BLOCKED",
            "comparison_reason": "No producer script/configuration, CODAL TracingNo/publication URL, or source response manifest was available to select the corresponding official record. No record ID was inferred from ticker/date."
          },
          {
            "local_csv_line": 22,
            "local_values_as_read": {
              "J-Date": "1402-02-12",
              "Close": "3820",
              "Volume": "59390437",
              "No": "1677",
              "Value": "229512565736",
              "Ticker": "\u0633\u0627\u0645\u0627\u0646"
            },
            "official_source_record_identity": "UNKNOWN",
            "comparison_outcome": "NOT_COMPARABLE",
            "comparison_evidence_status": "BLOCKED",
            "comparison_reason": "No producer script/configuration, CODAL TracingNo/publication URL, or source response manifest was available to select the corresponding official record. No record ID was inferred from ticker/date."
          }
        ]
      }
    },
    "fx": {
      "path": "dollar-history.xlsx",
      "sha256": "eb85250100438335accb06ca1fdf364304887a71e361258b93836d3a90dd6fcf",
      "size_bytes": 14349,
      "file_type": "xlsx",
      "worksheets": [
        "Sheet"
      ],
      "observation_count": 19,
      "header_row": 3,
      "provenance": {
        "source_identity": {
          "value": "EXCHANGE_CENTER (owner-approved semantic source/type)",
          "status": "LOCALLY_TRACEABLE",
          "note": "Owner decision is documented in database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md ?9.30 and DB_DES_005 ?13.10; it does not establish this workbook?s origin."
        },
        "source_profile": {
          "value": "UNKNOWN",
          "status": "UNVERIFIED",
          "note": "No download URL/profile ID/configuration or source export manifest links the workbook hash to EXCHANGE_CENTER."
        },
        "source_record_identity": {
          "value": "UNKNOWN",
          "status": "UNKNOWN",
          "note": "No official record IDs or archival record URLs identified."
        },
        "source_revision_identity": {
          "value": "UNKNOWN",
          "status": "UNKNOWN",
          "note": "No source-issued update/correction/revision identifier evidenced."
        },
        "source_published_at": {
          "value": "UNKNOWN",
          "status": "UNKNOWN",
          "note": "No dated publication metadata linked to this workbook."
        },
        "source_available_at": {
          "value": "UNKNOWN",
          "status": "UNKNOWN",
          "note": "No first-availability timestamp linked to this workbook."
        },
        "ingested_at": {
          "value": "UNKNOWN",
          "status": "UNKNOWN",
          "note": "No ingestion audit performed."
        },
        "artifact_sha256": {
          "value": "eb85250100438335accb06ca1fdf364304887a71e361258b93836d3a90dd6fcf",
          "status": "ARTIFACT_OBSERVED",
          "note": "Hash identifies these bytes only."
        },
        "artifact_created_at": {
          "value": "UNKNOWN",
          "status": "UNKNOWN",
          "note": "Embedded workbook properties are self-asserted and not independent evidence; filesystem times are excluded."
        },
        "embedded_core_properties_observed": {
          "created": "2026-11-19 08:07:13",
          "modified": "2026-11-19 08:12:50",
          "creator": "openpyxl",
          "last_modified_by": "Papa",
          "status": "ARTIFACT_OBSERVED",
          "note": "Workbook metadata only; not source publication/availability or independently verified creation time."
        },
        "transformation_method": {
          "value": "UNKNOWN",
          "status": "BLOCKED",
          "note": "No owner download/export script or workbook acquisition record was present; direct download vs transformed/exported/manual artifact cannot be classified."
        }
      },
      "approved_local_field": {
        "worksheet": "Sheet",
        "header_cell": "C3",
        "header_as_read": "\u0641\u0631\u0648\u0634 (\u0631\u06cc\u0627\u0644)",
        "semantic": "Sell rate only; Rial/USD; no conversion, per owner-approved mapping.",
        "official_source_field_id": "UNKNOWN",
        "evidence_status": "LOCALLY_TRACEABLE"
      },
      "local_to_source_comparison": {
        "counts": {
          "total": 19,
          "official_exact_matches": 0,
          "official_differences": 0,
          "official_not_comparable": 19,
          "secondary_exact_matches": 1
        },
        "official_comparison_reason": "The public official market view exposes a current currency market display (date/currency/buy/sell Rial) but the accessible page provided no inspectable historical rows/export identifiers. The local project has no acquisition profile or manifest. No claim is made that matching values alone establish provenance.",
        "observations": [
          {
            "worksheet": "Sheet",
            "excel_row": 4,
            "date_cell": "A4",
            "sell_cell": "C4",
            "local_values_as_read": {
              "date": "1405-08-28",
              "sell_rate": "1936329"
            },
            "buy_cell_excluded_from_canonical": {
              "cell": "B4",
              "value": "1918902"
            },
            "official_source_record_identity": "UNKNOWN",
            "official_comparison_outcome": "NOT_COMPARABLE",
            "official_comparison_evidence_status": "BLOCKED",
            "official_comparison_reason": "The retrieved official market-view page showed market-view fields but no inspectable dated historical row, source record/revision metadata, or downloadable record; no workbook provenance/profile link or archive endpoint was located in project files.",
            "secondary_cross_check": {
              "source": "TGJU public secondary mirror of Exchange Center rates",
              "source_date_label": "28 Aban 1405",
              "source_sell_value": "1936329",
              "outcome": "EXACT_DATE_AND_VALUE_MATCH",
              "evidence_status": "INFERRED",
              "note": "Secondary corroboration only; it does not prove this workbook came from the official source.",
              "url": "https://www.tgju.org/%D9%85%D8%B1%DA%A9%D8%B2-%D9%85%D8%A8%D8%A7%D8%AF%D9%84%D9%87-%D8%A7%D8%B1%D8%B2-%D9%88-%D8%B7%D9%84%D8%A7%DB%8C-%D8%A7%DB%8C%D8%B1%D8%A7%D9%86"
            }
          },
          {
            "worksheet": "Sheet",
            "excel_row": 5,
            "date_cell": "A5",
            "sell_cell": "C5",
            "local_values_as_read": {
              "date": "1405-08-27",
              "sell_rate": "1932464"
            },
            "buy_cell_excluded_from_canonical": {
              "cell": "B5",
              "value": "1915072"
            },
            "official_source_record_identity": "UNKNOWN",
            "official_comparison_outcome": "NOT_COMPARABLE",
            "official_comparison_evidence_status": "BLOCKED",
            "official_comparison_reason": "The retrieved official market-view page showed market-view fields but no inspectable dated historical row, source record/revision metadata, or downloadable record; no workbook provenance/profile link or archive endpoint was located in project files.",
            "secondary_cross_check": null
          },
          {
            "worksheet": "Sheet",
            "excel_row": 6,
            "date_cell": "A6",
            "sell_cell": "C6",
            "local_values_as_read": {
              "date": "1405-08-26",
              "sell_rate": "1928607"
            },
            "buy_cell_excluded_from_canonical": {
              "cell": "B6",
              "value": "1911250"
            },
            "official_source_record_identity": "UNKNOWN",
            "official_comparison_outcome": "NOT_COMPARABLE",
            "official_comparison_evidence_status": "BLOCKED",
            "official_comparison_reason": "The retrieved official market-view page showed market-view fields but no inspectable dated historical row, source record/revision metadata, or downloadable record; no workbook provenance/profile link or archive endpoint was located in project files.",
            "secondary_cross_check": null
          },
          {
            "worksheet": "Sheet",
            "excel_row": 7,
            "date_cell": "A7",
            "sell_cell": "C7",
            "local_values_as_read": {
              "date": "1405-08-25",
              "sell_rate": "1924758"
            },
            "buy_cell_excluded_from_canonical": {
              "cell": "B7",
              "value": "1907435"
            },
            "official_source_record_identity": "UNKNOWN",
            "official_comparison_outcome": "NOT_COMPARABLE",
            "official_comparison_evidence_status": "BLOCKED",
            "official_comparison_reason": "The retrieved official market-view page showed market-view fields but no inspectable dated historical row, source record/revision metadata, or downloadable record; no workbook provenance/profile link or archive endpoint was located in project files.",
            "secondary_cross_check": null
          },
          {
            "worksheet": "Sheet",
            "excel_row": 8,
            "date_cell": "A8",
            "sell_cell": "C8",
            "local_values_as_read": {
              "date": "1405-08-24",
              "sell_rate": "1920916"
            },
            "buy_cell_excluded_from_canonical": {
              "cell": "B8",
              "value": "1903628"
            },
            "official_source_record_identity": "UNKNOWN",
            "official_comparison_outcome": "NOT_COMPARABLE",
            "official_comparison_evidence_status": "BLOCKED",
            "official_comparison_reason": "The retrieved official market-view page showed market-view fields but no inspectable dated historical row, source record/revision metadata, or downloadable record; no workbook provenance/profile link or archive endpoint was located in project files.",
            "secondary_cross_check": null
          },
          {
            "worksheet": "Sheet",
            "excel_row": 9,
            "date_cell": "A9",
            "sell_cell": "C9",
            "local_values_as_read": {
              "date": "1405-08-23",
              "sell_rate": "1917082"
            },
            "buy_cell_excluded_from_canonical": {
              "cell": "B9",
              "value": "1899828"
            },
            "official_source_record_identity": "UNKNOWN",
            "official_comparison_outcome": "NOT_COMPARABLE",
            "official_comparison_evidence_status": "BLOCKED",
            "official_comparison_reason": "The retrieved official market-view page showed market-view fields but no inspectable dated historical row, source record/revision metadata, or downloadable record; no workbook provenance/profile link or archive endpoint was located in project files.",
            "secondary_cross_check": null
          },
          {
            "worksheet": "Sheet",
            "excel_row": 10,
            "date_cell": "A10",
            "sell_cell": "C10",
            "local_values_as_read": {
              "date": "1405-08-22",
              "sell_rate": "1913255"
            },
            "buy_cell_excluded_from_canonical": {
              "cell": "B10",
              "value": "1896036"
            },
            "official_source_record_identity": "UNKNOWN",
            "official_comparison_outcome": "NOT_COMPARABLE",
            "official_comparison_evidence_status": "BLOCKED",
            "official_comparison_reason": "The retrieved official market-view page showed market-view fields but no inspectable dated historical row, source record/revision metadata, or downloadable record; no workbook provenance/profile link or archive endpoint was located in project files.",
            "secondary_cross_check": null
          },
          {
            "worksheet": "Sheet",
            "excel_row": 11,
            "date_cell": "A11",
            "sell_cell": "C11",
            "local_values_as_read": {
              "date": "1405-08-21",
              "sell_rate": "1913255"
            },
            "buy_cell_excluded_from_canonical": {
              "cell": "B11",
              "value": "1896036"
            },
            "official_source_record_identity": "UNKNOWN",
            "official_comparison_outcome": "NOT_COMPARABLE",
            "official_comparison_evidence_status": "BLOCKED",
            "official_comparison_reason": "The retrieved official market-view page showed market-view fields but no inspectable dated historical row, source record/revision metadata, or downloadable record; no workbook provenance/profile link or archive endpoint was located in project files.",
            "secondary_cross_check": null
          },
          {
            "worksheet": "Sheet",
            "excel_row": 12,
            "date_cell": "A12",
            "sell_cell": "C12",
            "local_values_as_read": {
              "date": "1405-08-20",
              "sell_rate": "1909436"
            },
            "buy_cell_excluded_from_canonical": {
              "cell": "B12",
              "value": "1892251"
            },
            "official_source_record_identity": "UNKNOWN",
            "official_comparison_outcome": "NOT_COMPARABLE",
            "official_comparison_evidence_status": "BLOCKED",
            "official_comparison_reason": "The retrieved official market-view page showed market-view fields but no inspectable dated historical row, source record/revision metadata, or downloadable record; no workbook provenance/profile link or archive endpoint was located in project files.",
            "secondary_cross_check": null
          },
          {
            "worksheet": "Sheet",
            "excel_row": 13,
            "date_cell": "A13",
            "sell_cell": "C13",
            "local_values_as_read": {
              "date": "1405-08-19",
              "sell_rate": "1905625"
            },
            "buy_cell_excluded_from_canonical": {
              "cell": "B13",
              "value": "1888474"
            },
            "official_source_record_identity": "UNKNOWN",
            "official_comparison_outcome": "NOT_COMPARABLE",
            "official_comparison_evidence_status": "BLOCKED",
            "official_comparison_reason": "The retrieved official market-view page showed market-view fields but no inspectable dated historical row, source record/revision metadata, or downloadable record; no workbook provenance/profile link or archive endpoint was located in project files.",
            "secondary_cross_check": null
          },
          {
            "worksheet": "Sheet",
            "excel_row": 14,
            "date_cell": "A14",
            "sell_cell": "C14",
            "local_values_as_read": {
              "date": "1405-08-18",
              "sell_rate": "1901821"
            },
            "buy_cell_excluded_from_canonical": {
              "cell": "B14",
              "value": "1884705"
            },
            "official_source_record_identity": "UNKNOWN",
            "official_comparison_outcome": "NOT_COMPARABLE",
            "official_comparison_evidence_status": "BLOCKED",
            "official_comparison_reason": "The retrieved official market-view page showed market-view fields but no inspectable dated historical row, source record/revision metadata, or downloadable record; no workbook provenance/profile link or archive endpoint was located in project files.",
            "secondary_cross_check": null
          },
          {
            "worksheet": "Sheet",
            "excel_row": 15,
            "date_cell": "A15",
            "sell_cell": "C15",
            "local_values_as_read": {
              "date": "1405-08-17",
              "sell_rate": "1898025"
            },
            "buy_cell_excluded_from_canonical": {
              "cell": "B15",
              "value": "1880943"
            },
            "official_source_record_identity": "UNKNOWN",
            "official_comparison_outcome": "NOT_COMPARABLE",
            "official_comparison_evidence_status": "BLOCKED",
            "official_comparison_reason": "The retrieved official market-view page showed market-view fields but no inspectable dated historical row, source record/revision metadata, or downloadable record; no workbook provenance/profile link or archive endpoint was located in project files.",
            "secondary_cross_check": null
          },
          {
            "worksheet": "Sheet",
            "excel_row": 16,
            "date_cell": "A16",
            "sell_cell": "C16",
            "local_values_as_read": {
              "date": "1405-08-16",
              "sell_rate": "1894237"
            },
            "buy_cell_excluded_from_canonical": {
              "cell": "B16",
              "value": "1877189"
            },
            "official_source_record_identity": "UNKNOWN",
            "official_comparison_outcome": "NOT_COMPARABLE",
            "official_comparison_evidence_status": "BLOCKED",
            "official_comparison_reason": "The retrieved official market-view page showed market-view fields but no inspectable dated historical row, source record/revision metadata, or downloadable record; no workbook provenance/profile link or archive endpoint was located in project files.",
            "secondary_cross_check": null
          },
          {
            "worksheet": "Sheet",
            "excel_row": 17,
            "date_cell": "A17",
            "sell_cell": "C17",
            "local_values_as_read": {
              "date": "1405-08-15",
              "sell_rate": "1890456"
            },
            "buy_cell_excluded_from_canonical": {
              "cell": "B17",
              "value": "1873442"
            },
            "official_source_record_identity": "UNKNOWN",
            "official_comparison_outcome": "NOT_COMPARABLE",
            "official_comparison_evidence_status": "BLOCKED",
            "official_comparison_reason": "The retrieved official market-view page showed market-view fields but no inspectable dated historical row, source record/revision metadata, or downloadable record; no workbook provenance/profile link or archive endpoint was located in project files.",
            "secondary_cross_check": null
          },
          {
            "worksheet": "Sheet",
            "excel_row": 18,
            "date_cell": "A18",
            "sell_cell": "C18",
            "local_values_as_read": {
              "date": "1405-08-14",
              "sell_rate": "1890456"
            },
            "buy_cell_excluded_from_canonical": {
              "cell": "B18",
              "value": "1873442"
            },
            "official_source_record_identity": "UNKNOWN",
            "official_comparison_outcome": "NOT_COMPARABLE",
            "official_comparison_evidence_status": "BLOCKED",
            "official_comparison_reason": "The retrieved official market-view page showed market-view fields but no inspectable dated historical row, source record/revision metadata, or downloadable record; no workbook provenance/profile link or archive endpoint was located in project files.",
            "secondary_cross_check": null
          },
          {
            "worksheet": "Sheet",
            "excel_row": 19,
            "date_cell": "A19",
            "sell_cell": "C19",
            "local_values_as_read": {
              "date": "1405-08-13",
              "sell_rate": "1886682"
            },
            "buy_cell_excluded_from_canonical": {
              "cell": "B19",
              "value": "1869702"
            },
            "official_source_record_identity": "UNKNOWN",
            "official_comparison_outcome": "NOT_COMPARABLE",
            "official_comparison_evidence_status": "BLOCKED",
            "official_comparison_reason": "The retrieved official market-view page showed market-view fields but no inspectable dated historical row, source record/revision metadata, or downloadable record; no workbook provenance/profile link or archive endpoint was located in project files.",
            "secondary_cross_check": null
          },
          {
            "worksheet": "Sheet",
            "excel_row": 20,
            "date_cell": "A20",
            "sell_cell": "C20",
            "local_values_as_read": {
              "date": "1405-08-12",
              "sell_rate": "1882917"
            },
            "buy_cell_excluded_from_canonical": {
              "cell": "B20",
              "value": "1865971"
            },
            "official_source_record_identity": "UNKNOWN",
            "official_comparison_outcome": "NOT_COMPARABLE",
            "official_comparison_evidence_status": "BLOCKED",
            "official_comparison_reason": "The retrieved official market-view page showed market-view fields but no inspectable dated historical row, source record/revision metadata, or downloadable record; no workbook provenance/profile link or archive endpoint was located in project files.",
            "secondary_cross_check": null
          },
          {
            "worksheet": "Sheet",
            "excel_row": 21,
            "date_cell": "A21",
            "sell_cell": "C21",
            "local_values_as_read": {
              "date": "1405-08-11",
              "sell_rate": "1879158"
            },
            "buy_cell_excluded_from_canonical": {
              "cell": "B21",
              "value": "1862246"
            },
            "official_source_record_identity": "UNKNOWN",
            "official_comparison_outcome": "NOT_COMPARABLE",
            "official_comparison_evidence_status": "BLOCKED",
            "official_comparison_reason": "The retrieved official market-view page showed market-view fields but no inspectable dated historical row, source record/revision metadata, or downloadable record; no workbook provenance/profile link or archive endpoint was located in project files.",
            "secondary_cross_check": null
          },
          {
            "worksheet": "Sheet",
            "excel_row": 22,
            "date_cell": "A22",
            "sell_cell": "C22",
            "local_values_as_read": {
              "date": "1405-08-10",
              "sell_rate": "1875407"
            },
            "buy_cell_excluded_from_canonical": {
              "cell": "B22",
              "value": "1858528"
            },
            "official_source_record_identity": "UNKNOWN",
            "official_comparison_outcome": "NOT_COMPARABLE",
            "official_comparison_evidence_status": "BLOCKED",
            "official_comparison_reason": "The retrieved official market-view page showed market-view fields but no inspectable dated historical row, source record/revision metadata, or downloadable record; no workbook provenance/profile link or archive endpoint was located in project files.",
            "secondary_cross_check": null
          }
        ]
      }
    }
  },
  "project_local_trace": [
    {
      "path": "src/scripts/audit_codal_fiscal_year_metadata.py",
      "status": "ARTIFACT_OBSERVED",
      "details": "Contains CODAL `/api/search/v1` and `/api/search/v2/q` calls used by its own annual filing/fiscal-year audit. It requests filing metadata for other issuers; it neither references saman_price_history.csv nor extracts daily market prices. Not evidence of this CSV source."
    },
    {
      "path": "src/ingestion/codal/*",
      "status": "ARTIFACT_OBSERVED",
      "details": "HISTORICAL PRE-RETIREMENT evidence: this module implemented CODAL financial-report/PDF acquisition and ingestion; it had no reference to this CSV or daily market-history extraction."
    },
    {
      "path": "dollar-history.xlsx",
      "status": "ARTIFACT_OBSERVED",
      "details": "Worksheet Sheet; title A1; approved headers row 3; 19 source observations rows 4?22; approved sell values in column C."
    },
    {
      "path": "saman_price_history.csv",
      "status": "ARTIFACT_OBSERVED",
      "details": "UTF-8 BOM CSV; 12 columns; 21 data rows; J-Date 1402-01-08 through 1402-02-12; no source URL, publication ID, producer metadata, or revision field."
    }
  ],
  "closure_mapping": {
    "Task_025_DB_STD_005": "PARTIAL: requires traceable source/profile link, source publication/availability evidence and revision/correction evidence for MarketDaily/EXCHANGE_CENTER; FREE_MARKET remains separate and sample-blocked.",
    "Task_009_DB_DES_004": "Semantic mappings remain owner-approved; source/profile identity, publication lineage, revision identity, and conflict chronology are not closed by this audit."
  },
  "next_prerequisites": [
    "Provide the owner?s original CSV producer script/configuration and the exact invocation or a non-secret acquisition manifest linking the CSV SHA-256 to the official endpoint, query parameters, stable CODAL publication/record identifier (for example an actual TracingNo if applicable), response bytes, and transformations. Do not infer the identifier from symbol/date.",
    "Provide the original workbook download/export URL or non-secret acquisition manifest linking its SHA-256 to an official EXCHANGE_CENTER profile/endpoint and export parameters; provide source record IDs or a retrievable official archive for the 19 dates, including publication/availability and correction metadata if supplied by the source.",
    "Until evidence is received, keep source record/revision/time fields UNKNOWN or BLOCKED; do not ingest or activate the feeds."
  ]
}

```
