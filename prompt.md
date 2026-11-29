# DB-IMPL-003 — Complete Canonical Share History Implementation

The owner has run the following test command successfully:

`pytest src/tests/test_canonical_share_history.py src/tests/test_stage1_database_integrity.py src/tests/test_task017_model_constraints.py src/tests/test_canonical_writer.py`

Result: **55 passed in 12.33s**.

The existing model, migration, recording/correction service, and current regression tests are accepted as a working baseline. Continue implementation; do not redo completed work.

## Objective

Complete DB-IMPL-003 end-to-end by implementing:

1. Jalali elapsed-day calculations.
2. Point-in-time (PIT) canonical share-history reading.
3. Runtime weighted-average share calculation.
4. Integration with canonical Stage 5 forecasting.
5. Actual integration of the share-history UI into the application's existing navigation.

## Mandatory owner decisions — do not change

- V1 tracks only the company's total shares. No share classes.
- Share counts are manually entered by the user, not extracted from CODAL files.
- Every change creates a new observation. Never overwrite historical observations.
- History starts on the company's software-use start date. No backfill.
- Weighted-average shares are calculated at runtime and never persisted.
- Corrections are append-only superseding observations.
- No corporate-action feed/table in V1.
- No legacy share-history fallback in canonical mode.
- Preserve the existing legacy forecasting path unchanged.
- Preserve missing versus zero semantics.
- Preserve observation provenance in the Stage 5 result.

## Implementation tasks

### 1. Jalali date arithmetic

Inspect `src/core/jalali.py` and the installed `jdatetime` implementation.

Implement a reliable Jalali day-number / elapsed-day utility. Do not construct Gregorian dates directly from Jalali year/month/day components.

For PIT cutoff conversion:
- Accept an aware UTC timestamp.
- Convert it to `Asia/Tehran`.
- Derive the local Gregorian date.
- Convert that date to Jalali using the supported `jdatetime` API.
- Use consistent, tested half-open interval arithmetic.

Test month boundaries, Nowruz, year boundaries, and leap-year Esfand behavior.

### 2. PIT share-history reader

Implement a canonical reader/adapter that resolves observations as of a supplied cutoff.

It must respect BOTH:
- `recorded_at <= cutoff` (when the observation became known to the system).
- `effective_jalali_date <= cutoff's Tehran-local Jalali date` (when the share count became effective).

A correction recorded after a historical cutoff must not replace the original observation when querying that earlier cutoff.

Resolve supersession chains as-of the requested cutoff, not by simply selecting the current active leaf.

Respect company software-use start date and reject invalid or out-of-scope observations.

### 3. Runtime weighted-average shares

Calculate weighted-average total shares over the requested financial period using Jalali elapsed days.

Rules:
- Use half-open intervals.
- Every day in the requested period must have valid historical coverage.
- Never project an observation backward before its effective date.
- If history begins after the requested period starts, return missing/unavailable, not a partial-period average.
- A valid zero must remain zero; missing history must remain missing.
- Do not persist the calculated average.

Return sufficient provenance to identify the observations and their effective dates/recorded timestamps used in the calculation.

### 4. Stage 5 integration

Inspect and integrate with:
- `src/forecast/canonical_adapter.py`
- `src/forecast/canonical_queries.py`
- `src/forecast/service.py`
- `src/forecast/queries.py`

Use the existing canonical Stage 5 architecture and its PIT cutoff conventions.

Make weighted-average shares available to canonical Stage 5 consumers where appropriate. Do not introduce an implicit legacy fallback, invent metric mappings, or change unrelated forecast formulas.

If a share-history requirement cannot be satisfied, return an explicit unavailable/missing result with provenance/reason rather than fabricating a value.

Keep the existing legacy path unchanged.

### 5. Main application UI integration

Inspect the actual application entry point and existing UI navigation.

`src/ui/share_history.py` currently contains a standalone Tkinter component. A standalone module is not sufficient: users must be able to reach and use the share-history screen through the application's actual UI.

Integrate it using the project's existing UI architecture. Do not create a second disconnected application or an unrelated launcher.

The screen must support:
- Selecting a company.
- Setting the initial software-use start date when appropriate.
- Entering the current total shares and effective Jalali date.
- Recording a correction without overwriting the prior observation.
- Viewing observation history and correction status.

If the existing application architecture genuinely provides no reachable UI integration point, document the exact architectural blocker and implement the closest compatible integration rather than claiming the UI is complete.

### 6. Tests to add

Add focused automated tests covering:

- PIT cutoff visibility.
- A correction becoming visible only after its recorded timestamp.
- Earlier cutoffs still resolving to the original observation.
- Future-effective observations not being used prematurely.
- Tehran timezone date conversion.
- Jalali month/year/Nowruz/leap-year boundaries.
- Correct weighted averages over multiple observation intervals.
- Missing coverage at the beginning of a requested period.
- Zero versus missing semantics.
- Provenance of observations used.
- Canonical Stage 5 does not fall back to legacy share history.
- Existing legacy Stage 5 behavior remains unchanged.

Use isolated test databases and fixtures.

## Scope and safety

- Do not run pytest or any other tests. The owner will run tests locally.
- Do not run migrations against the owner's real database.
- Do not modify or delete real user data.
- Do not change `WORKFLOW_RULES.md`.
- Do not redo the already accepted model, migration, or recording service unless a concrete defect is discovered.
- Do not mark this task DONE merely because code compiles.
- Do not leave Stage 5 or UI integration as documentation-only work.

## Required deliverables

1. Implement the work in the actual source files.
2. Add the missing automated tests, but do not execute them.
3. Update `database/reports/DB_IMPL_003_CANONICAL_SHARE_HISTORY_DESIGN.md` to reflect the actual implementation status.
4. Update `database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md` §9.50 with completed and remaining work.
5. Update `reply.md` with:
   - Exact files changed.
   - What was implemented.
   - What remains incomplete and why.
   - The exact pytest command the owner should run.
   - Any migration or real-database action that would require separate owner authorization.

Do not report success for any feature that is not actually implemented and connected.

Prioritize completing all five implementation areas in this single pass. Avoid unnecessary questions; make technical decisions consistent with the established owner decisions.