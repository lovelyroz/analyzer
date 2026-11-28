# DB-IMPL-003 — Canonical Share History Design Assessment

**Date:** 2026-11-29  
**Status:** Design assessment complete; implementation remains open.  
**Scope:** Design only. No source, ORM, migration, database, or test changes were made; no tests or database were run.

## Findings

DB-IMPL-002 added an explicit canonical Stage 5 read path, but it intentionally has no share-history input. In `generate_forecast()`, canonical mode sets weighted shares to `None` and rejects the legacy `share_count` override. The default legacy path still calls `load_share_history()` and feeds `ShareCountHistory` and `CorporateAction` to `build_weighted_average_shares()`. That separation must remain: a canonical forecast must never obtain share inputs from those legacy tables or combine canonical financial facts with legacy shares.

The legacy models provide `ShareCountHistory(company_id, effective_date, shares_outstanding, capital, source)` and `CorporateAction(company_id, announcement_date, effective_date, action_type, old_share_count, new_share_count, ratio, source)`. The history uniqueness key is company/effective date; action uniqueness is company/effective date/type. Neither model carries report publication time, source revision identity, or row-level provenance. `capital` and `source` are not used to calculate weighted shares.

The current query filters both tables by effective date at `normalize_datetime(cutoff).date()`. It additionally excludes actions announced after that date, while a NULL announcement date passes the query. The builder then:

- sorts observations and uses the latest eligible observation as the starting count;
- ignores actions effective after cutoff and actions effective on/before the latest observation, since the latter are presumed reflected in that observation;
- recognizes `CAPITAL_INCREASE`, `CAPITAL_DECREASE`, `STOCK_SPLIT`, `SPLIT`, `REVERSE_SPLIT`, and `SHARE_CONSOLIDATION`;
- resolves an action from `new_share_count` first, or from the old/new ratio, or from a positive explicit ratio applied to the current count; unresolved actions are skipped with a note;
- weights each resulting count by elapsed days in half-open segments `[segment_start, next_start)`, over `[window_start, cutoff)`. The default start is the first observation. It returns no result for missing history or an empty window.

Same-date action ordering has no tie-breaker, so multiple effective actions can be order-sensitive. The canonical design must reject ambiguous same-date chains or define and approve a stable event order; database row order must not decide the result. The builder accepts numeric values and casts counts to integers, which can truncate fractional input. Canonical ingestion should validate integral source counts before persistence. Its legacy builder also does not reject negative counts, while this proposed canonical contract rejects them as invalid; this is an intentional canonical input-validation rule and must not change the existing legacy path. Preserve the distinction between absent history and an explicit zero observation; do not turn missing into zero.

## Recommended model

Use dedicated canonical share-domain entities, linked to the existing `CanonicalReportVersion`, rather than encoding corporate-action attributes as financial metrics. The report version supplies the existing company/report identity, publication datetime, source/revision identity, artifact hash, and supersession lineage. Row-level provenance should link each assertion to its exact report version and source coordinate/token, using the project's established provenance and approval references.

Proposed logical entities and fields (physical names/types are implementation choices subject to the existing architecture and owner approvals):

| Entity | Proposed fields and constraints |
|---|---|
| Share count observation | `share_observation_id` PK; `company_id` FK; `report_version_id` FK, required; stable `observation_identity`; `effective_jalali_year/month/day`; `shares_outstanding` signed 64-bit integer, required and nonnegative. Require the report version to belong to the same company (composite FK or equivalent write validation). Enforce `UNIQUE(company_id, observation_identity, report_version_id)` and `UNIQUE(company_id, effective Jalali date, report_version_id)`; reject a conflicting value for the same logical identity across visible revisions unless explicitly superseded. One logical company-total observation per effective date is the V1 scope. Keep zero as an explicit source value; missing is no accepted observation. |
| Corporate action assertion | `corporate_action_id` PK; `company_id` FK; `report_version_id` FK, required; stable `source_action_identity`; `action_type`; nullable announcement Jalali date; required effective Jalali date; nullable nonnegative integer `old_share_count` and `new_share_count`; nullable positive fixed-precision `ratio`; nullable explicit `supersedes_corporate_action_id`. Require the report version to belong to the same company. Enforce `UNIQUE(company_id, source_action_identity, report_version_id)` and `UNIQUE(company_id, effective Jalali date, action_type, report_version_id)`. At least one usable resolution input is required (`new_share_count`, or positive old/new counts, or positive ratio); otherwise retain only as explicitly unusable with provenance and exclude from calculation. |
| Row provenance | Separate one-to-one provenance records for observation and action assertions, each with a required FK to its assertion. Retain source/revision/artifact identity, source row/cell locator when available, original source token/value, ingestion run, and approval references. Never use a row number alone as a durable business identity. |

Store effective and announcement dates as validated Jalali components, consistent with canonical periods and DB-DES-004. Require complete, valid Jalali dates; do not infer a Gregorian date from Jalali components. The company-total share scope is the V1 compatibility target. Multiple share classes or other share scopes require an explicit aggregation contract before they can enter Stage 5. Do not carry `capital` into the new calculation model unless a separate approved consumer requires it.

Use immutable assertions. An identical replay from the same source/revision is idempotent. A changed value for the same identity/revision is a conflict and fails closed; a correction arrives under a new revision/report version and explicitly supersedes the prior assertion. Resolve visible corrections by the approved supersession chain, never last-write-wins, row order, or audit flag alone. Conflicting branches, duplicate logical observations, and unresolved event order are rejected or surfaced as a stable read error rather than silently selected.

## Point-in-time and calculation contract

1. Normalize the caller's cutoff to an aware UTC instant using the shared datetime normalization contract. Only report versions with non-null `publication_datetime <= cutoff` are visible. Ingestion time is not publication time. A report version with missing publication time is ineligible for PIT reads.
2. Effective and announcement dates are Jalali calendar dates and are compared only with a Jalali cutoff date produced by an explicit, approved market-timezone rule. The present legacy `.date()` operation uses the UTC date and does not establish that rule. Before implementation, choose and document the business timezone/cutoff mapping (recommended: explicit `Asia/Tehran`, never server-local time) and test cutoffs around midnight and Nowruz. Do not compare Jalali components with a Gregorian date.
3. A candidate observation must be both published by cutoff and effective on/before the Jalali cutoff. A candidate action must also be published by cutoff, effective on/before cutoff, and, when its announcement date is supplied, announced on/before cutoff. A NULL announcement date does not make an otherwise unpublished version visible; once its report version is visible, it may remain eligible, matching the legacy query's treatment of NULL while gaining publication-based PIT visibility.
4. Select the latest visible assertion along an explicit correction/supersession chain for each stable logical identity. A later correction published after cutoff must not hide the prior visible assertion. Ambiguous corrections fail closed. Whether audited/restated ranking affects share assertions is not established; do not inherit financial-fact ranking without a specific contract.
5. Reproduce the builder's existing inputs and day-weighting semantics: eligible observations, action types and resolution precedence, already-reflected-action rule, default window start at the first observation, and half-open `[start, cutoff)` day counts. Keep the weighted average runtime-only. No weighted average or action-adjusted share series may be persisted. Existing EPS/forecast formulas remain unchanged.

Jalali date subtraction needs a defined elapsed-day operation. The existing builder accepts Python `date`, while canonical date handling explicitly preserves Jalali values and forbids implicit Gregorian construction. Implementation should use an approved Jalali elapsed-day/ordinal utility or a narrowly approved adapter contract, then prove its spans match the legacy calculation for equivalent dates. It must not silently convert canonical dates through local time or guessed Gregorian dates.

## Alternatives

| Option | Assessment |
|---|---|
| Represent shares as `CanonicalFinancialFact` only | An approved integer INSTANT metric can represent a point-in-time share count, but corporate actions are multi-attribute events whose identity, ordering, and correction lineage do not fit a single metric fact. A hybrid reader would split one calculation across unrelated shapes and is not recommended for V1. |
| Dedicated canonical observations and actions referencing `CanonicalReportVersion` | Recommended. Preserves typed event semantics, report-level PIT/version lineage, and row provenance while preventing use of legacy reads. |
| Add publication/version fields to legacy tables or read them in canonical mode | Rejected for this design: it conflates canonical and legacy contracts and violates DB-IMPL-002's no-legacy-read boundary. Legacy behavior is left unchanged. |

## Implementation phases and dependencies

1. **Close contract gates:** approve the share scope/source feed, stable observation and action identities, timezone/cutoff mapping, same-day action ordering, correction semantics, and Jalali elapsed-day rule. No production metric IDs or approvals are inferred here.
2. **Schema and migration design:** add the typed canonical assertion/provenance entities and constraints; design migration and duplicate/conflict preflight separately. Do not migrate or rewrite legacy rows without an approved mapping and reconciliation plan.
3. **Ingestion:** validate company identity, source profile, Jalali dates, integer counts, action values, idempotency, supersession, and provenance. Use the existing ingestion atomicity contract; reject partial/conflicting units and persist source assertions only.
4. **Canonical query/adapter:** add a PIT share reader and explicit canonical Stage 5 binding/opt-in. Feed only canonical observations/actions to the existing weighted-share builder or an explicitly compatible date-span layer. Do not call `load_share_history()` in canonical mode; retain current legacy branch and formula behavior.
5. **Regression and owner validation:** add focused and integration tests, review mappings/approvals and migration preflight, then separately authorize any real-database migration or production activation.

## Required regression tests (not run)

- Canonical opt-in uses only canonical share rows; missing/invalid canonical mapping never falls back to legacy tables. Legacy mode remains on its present query and produces unchanged outputs.
- Missing history yields missing weighted shares/EPS; explicit zero remains zero and is not treated as missing. No older observation is substituted for a visible explicit missing/null assertion if the chosen row representation supports null state.
- Multiple observations and each supported action type preserve counts, action resolution precedence, already-reflected behavior, and exact half-open day weights; verify boundary dates and equivalence to legacy results for Gregorian fixtures.
- Effective-after-cutoff and announcement-after-cutoff actions are excluded. Publication-after-cutoff observations/actions and corrections are invisible; earlier visible assertions remain selected until a superseding revision is published. Test equality at the publication instant and Jalali date boundary under the approved timezone rule.
- NULL announcement behavior is explicit; unknown publication is not visible. Unresolved actions, invalid/negative/fractional counts, invalid Jalali dates, unsupported action types, and ambiguous same-date action chains fail or skip exactly as the approved contract specifies.
- Identical ingestion replay is idempotent. Conflicting duplicate identities, duplicate observations for a company/date, conflicting supersession branches, and stale revisions are rejected without last-write-wins.
- Derived weighted shares are not persisted; existing forecast/EPS formulas remain unchanged and provenance identifies the source versions used.

## Decisions and approval boundary

**Owner/source approval required:** authoritative share feed and its source profile; company-total versus share-class scope; durable source identities when files lack them; publication/revision evidence; whether announcements can be absent; source correction/supersession meaning; approved effective-date cutoff timezone; any same-day multi-action sequence; migration mapping and duplicate reconciliation; activation of production mappings/approvals.

**Technical recommendations made here:** dedicated typed observation/action entities linked to `CanonicalReportVersion`; immutable versioned assertions and fail-closed conflicts; preserve missing versus zero; do not persist derived averages; keep canonical and legacy readers isolated; retain the current builder's resolution and interval semantics; do not use financial-fact quality ranking for share events absent an explicit rule. These recommendations do not authorize implementation or production activation.

DB-IMPL-003 design assessment is complete. Canonical share-history schema, migration, ingestion, reader, adapter, and tests remain unimplemented; DB-IMPL-002 remains PARTIAL and dashboard task counts are unchanged.
