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