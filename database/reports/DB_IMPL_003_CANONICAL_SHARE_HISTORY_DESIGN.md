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