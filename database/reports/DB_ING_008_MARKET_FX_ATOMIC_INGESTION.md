# DB-ING-008 — Market/FX Atomic Ingestion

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