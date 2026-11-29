# DB-IMPL-003 — Canonical Share-Count History: Approved V1 Design

**Date:** 2026-11-29  
**Status:** V1 design approved; implementation remains open.  
**Scope:** Design and implementation contract only. No source code, ORM, schema, migration, database, data, or tests were changed/run by this update.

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

**Status: PARTIAL; Stage 5 weighted-share integration is blocked.** Implemented the additive ORM entities `CanonicalShareObservation` and `CompanySoftwareLifecycle`; Migration 11 (`canonical_share_history`) creates them and adds append-only, software-start boundary, and supersession guards. The existing company model and legacy share tables were left intact. The explicit software-use start date is entered through the new standalone, company-scoped Tkinter form; no historical dates or share observations were inferred. The transactional entry service validates active company, integer/nonnegative counts, Jalali dates, start boundary, and correction lineage. The database supplies `recorded_at`; service callers own commit. A focused regression suite was added, and existing migration expectations were advanced to version 11.

**Stage 5 calculation remains unimplemented.** `src/core/jalali.py` validates Jalali dates but has no Jalali day-span/ordinal arithmetic or conversion of a point-in-time cutoff through `Asia/Tehran`. The attempted focused shared-utility change was rejected by automatic approval review because its calendar/timezone boundary behavior had not been demonstrated with compatibility evidence; the accompanying test change depended on that rejected API and was also rejected. No workaround was applied. Consequently, no canonical PIT share reader, weighted-average adapter, audit detail wiring, or canonical Stage 5 integration was added. Canonical Stage 5 continues to leave weighted shares unavailable and does not fall back to legacy tables. This is a material open requirement; do not treat this task as complete.

**Files changed for this implementation:** `src/models/canonical_share.py` (new); `src/ingestion/share_history.py` (new); `src/ui/__init__.py` (new); `src/ui/share_history.py` (new); `src/migrations/runner.py`; `src/tests/test_canonical_share_history.py` (new); and migration-version expectations in `src/tests/test_canonical_writer.py`, `src/tests/test_stage1_database_integrity.py`, and `src/tests/test_task017_model_constraints.py`. Documentation: this report, `database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md`, and `reply.md`.

**Validation:** `py_compile` succeeded for the changed Python modules before this report update. No pytest tests were run, as required by `PROMPT.md`. Migration 11 was not run against any real or user database; its migration behavior is covered by added tests awaiting owner execution. Remaining gates include resolving the Jalali utility approval block, implementing and testing the canonical PIT reader/Stage 5 weighted-average path and complete-window coverage rule, then owner execution of the focused tests and review of migration 11 against target DB lineage. No production observations were seeded.
