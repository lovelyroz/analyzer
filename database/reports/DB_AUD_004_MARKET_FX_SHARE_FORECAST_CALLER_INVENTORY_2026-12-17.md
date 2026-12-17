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
| Canonical Stage 5 consumer | `src/forecast/canonical_adapter.py`, `src/forecast/service.py` | Explicit canonical mode loads canonical share history/weighted shares. It is opt-in via canonical metric bindings; legacy mode remains the default branch. |

### Confirmed dual-path consequence

The repository contains two active read contracts for share history: legacy/default Stage 5 reads `share_count_history` + `corporate_actions`; opt-in canonical Stage 5 reads `canonical_share_observations` + `company_software_lifecycle`. The manual UI writes only the canonical tables. No migration or writer in the reviewed source copies manual canonical observations into the legacy tables or legacy rows into canonical observations. This is a real compatibility/data-lineage gap. Do not silently redirect legacy Stage 5, backfill, drop legacy tables, or dual-write without owner approval and a defined reconciliation policy.

Task 010's choice between manual audited action and ingestion-unit writer, plus any non-UI CorporateAction writer and transaction boundary, remains an owner decision. Static source confirms the manual canonical UI caller; no active CorporateAction writer was found in the reviewed source set.

## 4. Forecast persistence and consumers

| Role | Source | Confirmed behavior |
|---|---|---|
| Legacy output ORM | `src/models/forecast.py` | `ForecastVersion` and `ForecastInputRefModel` live in isolated `LegacyForecastBase`, not active `Base.metadata`; retained to reproduce historical Migration 7 schema. |
| Runtime input DTOs | `src/forecast/schema.py` | Forecast input references/results are in-memory contracts. |
| Legacy Stage 5 reads | `src/forecast/queries.py` | Reads Company/Industry, FinancialMetric, NormalizedFinancialFact, FinancialPeriod, ReportVersion, ShareCountHistory and CorporateAction. |
| Canonical Stage 5 reads | `src/forecast/canonical_queries.py`, `src/forecast/canonical_adapter.py` | Reads canonical report/fact/period/provenance and canonical share observations; canonical mode is explicit opt-in. |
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
