

## §9.391 — Partial sourced 1405 equity-market closure ledger (2026-12-27)

### Source findings

- The stock market's extended suspension began on 1404-12-09; trading in shares resumed on 1405-02-29. The dated reopening report is recorded at `https://www.iranintl.com/202605191805`. This is equity-market evidence; it must not be generalized to every commodity or other capital-market instrument.
- The Council-approved market suspension for 1405-04-13, 1405-04-14, and 1405-04-15 is reported at `https://www.tasnimnews.ir/fa/news/1405/04/10/3630449/`.
- The closure of all exchanges on 1405-10-01 following the nationwide closure decree is reported at `https://newsmedia.tasnimnews.ir/fa/news/1405/09/30/3778352/`.
- The 1405-01-08 through 1405-01-11 notice concerned equities and derivatives being suspended while some commodity-backed instruments continued operating; it reinforces that calendar scope must be the equity market, not all instruments. Reference: `https://s4.soumashop.ir/news/6784657/`.

### Implementation

- Added `reviewed_partial_1405_equity_closures()` in `src/ingestion/market/calendar.py`.
- The built-in equity calendar records the 1405-01-01 through 1405-02-28 suspension interval (the market reopening was reported for 1405-02-29), 1405-04-13..15, and 1405-10-01.
- API industry extraction now uses `IranExchangeCalendar.for_equity_market()`, so these individually sourced dates are treated as known non-sessions.
- The 1405 annual coverage flag remains explicitly `complete=False`. Other potential sessions remain calendar-unverified; missing provider rows and zero-trade observations still cannot be promoted to confirmed no-trade. No watermark may advance across unresolved dates.
- Added a regression test for the partial 1405 ledger and the fail-closed behavior on an ordinary date outside the curated closures.

### Limits and verification

- This is a partial ledger, not a complete official annual calendar. The sources include reporting of exchange decisions, not a machine-readable authoritative historical calendar. Do not mark 1405 complete based on these entries.
- CI is running for the new calendar changes; results are pending.
- No live provider request, database migration, or database write was performed.


## §9.392 — Partial 1405 equity calendar CI completion (2026-12-27)

- Latest calendar implementation CI run: GitHub Actions run `52081908655`, run number `5021`, job `161040447549`, conclusion `success`.
- Full test suite: **3,026 passed in 87.03 seconds**. Targeted workflow groups also passed: 14, 204, and 26 tests respectively.
- Tested code head: `f6fd66b2647cb3de13ae0d7c275b0882d28df505`. Subsequent branch-head update was documentation-only; PR #12 head currently advances beyond this tested SHA.
- An earlier intermediate run #5019 had one unrelated existing Excel template matching hash assertion failure (3,024 passed); subsequent full runs #5020 and #5021 passed. Do not treat the transient failure as a current failure.
- The partial 1405 equity closure ledger remains explicitly incomplete. No evidence supports declaring the entire annual exchange calendar complete. The runtime therefore continues to fail closed for unverified sessions.
- No live TSETMC request, real database migration, or database write was performed. PR #12 remains draft, open, and unmerged.


## §9.393 — Final 1405 national-holiday calendar mapped into equity closures (2026-12-27)

- Reviewed the final 1405 national calendar prepared by the Calendar Center of the University of Tehran Institute of Geophysics: `https://www.avazehgostar.com/file/pdf/calendar_1405`.
- Mapped all 26 official national public-holiday dates into the 1405 equity-calendar closure ledger, including dates that overlap the previously recorded extended equity suspension or the Thursday/Friday weekly closure.
- Retained separate provenance for the exceptional 1405-10-01 all-exchanges closure: `https://newsmedia.tasnimnews.ir/fa/news/1405/09/30/3778352/`.
- The annual coverage flag remains `complete=False`. A national holiday calendar does not establish that every extraordinary exchange-specific closure or session change has been captured. No unverified date can be classified as no-trade, and the watermark cannot advance through unresolved sessions.
- Added regression assertions for representative official holidays across the year, including 1405-03-06, 1405-04-03, 1405-06-08, 1405-10-02, 1405-10-16, 1405-11-04, 1405-12-19, and 1405-12-29.
- CI for the final date-list correction is pending at time of this entry. No live provider request, database migration, or database write was performed.


## §9.394 — Owner decision: market-price extraction is calendar-independent (2026-12-27)

### Decision

- Owner explicitly directed that automated market-price extraction must not depend on exchange calendars, weekly closures, public-holiday lists, or ad-hoc closure notices.
- No attempt is made to classify a date with no returned price row as a holiday, non-session, or confirmed no-trade. Missing dates simply have no canonical price row.
- A successful, structurally valid provider response for the requested interval is sufficient to resolve that symbol's acquisition interval. Provider transport errors, invalid/ambiguous responses, and empty/ambiguous responses remain unresolved and enter the existing review workflow.
- Explicit zero-trade observations may be retained by the transport adapter as provider diagnostics, but they do not create synthetic MarketDaily rows.
- No forward-filled prices or synthetic non-session rows are created.
- Per-symbol progress advances only after successful atomic canonical persistence. The industry watermark advances only when every expected active symbol is resolved and persisted. Duplicate-containing batches remain atomically rejected; no upsert/overwrite is allowed.

### Implementation changes on PR #12

- Removed calendar-based daily coverage validation from acquisition.
- Removed the exchange-calendar parameter from industry acquisition and its API route.
- The desktop confirmation now explains that extraction is calendar-independent and dates without returned records remain absent.
- Removed the calendar classifier and its calendar-specific tests; added an acquisition regression test proving that a valid provider response with sparse actual price dates resolves without a calendar.
- Existing provider failures, malformed responses, ambiguous symbols, and empty responses still fail closed into review; this decision does not equate transport failure or ambiguous empty data with a successful response.
- Existing TSETMC request cutoff (Tehran today minus two calendar days), independent per-symbol progress, per-industry watermark, atomic persistence, duplicate rejection, and audited extraction outcomes remain unchanged.

### Verification and operational boundaries

- CI for the calendar-independent change is pending; no passing result is claimed until GitHub Actions completes.
- No live TSETMC request was made. No database migration or database access/write was performed. PR #12 remains draft and unmerged.


## §9.395 — Durable audit of explicit provider-confirmed zero-trade dates (2026-12-27)

- Extended `market_extraction_symbol_results` with `zero_trade_observations_json`; the migration validates this column as part of the five-table extraction schema. The field stores only dates explicitly reported by the provider with zero trades.
- Extraction persistence records these observations in the durable per-symbol run audit independently of canonical price rows. Explicit zero-trade dates do not create synthetic `market_daily` rows, are not forward-filled, and do not imply that any other missing date was a holiday or confirmed no-trade date.
- The authenticated run-detail API exposes `zero_trade_observations`; the desktop extraction result displays the dates per symbol.
- Added persistence, schema, and API regression coverage for explicit zero-trade audit retention and zero canonical rows in that case.
- CI for head `0ff27bf2cc3ad3970573766af214a05d06263779`: **3,019 passed in 82.32 seconds**; all targeted workflow groups and the full suite passed.
- PR #12 remains open, draft, and unmerged. No database migration, local or production database access/write, or live TSETMC request was performed.
