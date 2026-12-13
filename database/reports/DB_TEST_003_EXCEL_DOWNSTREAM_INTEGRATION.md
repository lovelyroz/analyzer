# DB-TEST-003 - Excel integration and downstream contracts

## Prompt 13 integration increment (2026-12-06)

Task 019 remains **PARTIAL**. Added `src/tests/test_excel_canonical_ingestion_integration.py`. It runs the real in-process Reader, deterministic Matcher, adapter candidate builder, canonical admission, and the real `ApprovalGate` wrapper. The database-backed template repository is replaced at its existing injection point by a controlled resolver. The gate's shared `resolve_plan_approvals` database lookup is replaced by a narrow session/resolver double; therefore live approval catalog behavior remains unverified.

The new integration cases cover a `CANONICAL_PLAN_READY` result with source/template/fact provenance continuity and a literal zero, while preventing any call to `write_canonical_plan`. Failure cases cover unreadable workbooks, missing and ambiguous templates, candidate rejection, incomplete selections, malformed and mismatched artifact hashes, unsupported report type, and approval rejection. Each asserts status/diagnostics and absence of partial submissions or a plan on failure. This proves only the pure plan boundary; it does not prove persistence.

No production module, ORM model, schema, migration, database file, or master task register was changed. Tests were not run.

## Task 015 source-level audit

`CanonicalPersistencePlan` and `PlannedFact` use external string identities and preserve both a `Decimal` source value and an integer projection. The canonical ORM models use database integer foreign keys and persist canonical Jalali date components; the Writer resolves external bindings before writing the canonical tables. Separately, the legacy `FinancialPeriod` uses Gregorian `Date` columns and an `is_ytd` flag, and `NormalizedFinancialFact` stores `Numeric(30,4)` values behind that legacy period model. No source bridge from a canonical plan into the legacy normalized-fact contract was found, so equivalence between those read models is not established.

`CanonicalPersistencePlan.physical_persistence_compatible` defaults to `True`, but this source review did not inspect or operate a database and cannot substantiate physical compatibility. Task 015 remains **PARTIAL**; no physical-persistence compatibility is claimed.

Status: `PARTIAL` (owner tests accepted)

## Integration path exercised

The integration tests call the public `adapt_excel_source()` interface with in-memory synthetic XLSX bytes. That function invokes the actual `read_excel_source()` reader, `match_template()` with a synthetic `TemplateVersion`, candidate construction and submission, and, when explicitly requested, `prepare_canonical_batch()`. These fixtures demonstrate the code path only; they are not production template or mapping approvals.

## Coverage added and strengthened

Two new test functions were added to `src/tests/test_excel_adapter.py`:

- `test_instant_period_and_exact_decimal_survive_the_full_chain` exercises an explicitly selected INSTANT Jalali period and verifies its type, equal start/end, absent duration basis, source coordinate on the candidate, and exact `Decimal` retained in the plan.
- `test_duplicate_and_conflicting_facts_keep_all_or_nothing_admission_semantics` verifies that identical same-identity facts collapse with `duplicate_count == 1`, while differing values for the same identity return `INTRA_BATCH_CONFLICT` and no partial plan or submissions.

Existing full-chain cases were strengthened:

- The successful admission case asserts explicit company, report type/version, metric, unit, currency, scale, period mapping, exact source decimal, the plan's integer projection, Jalali period identity, duration basis, source artifact hash, template identity/hash, extraction owner, approval references, and the execution-disabled/non-persistence-compatible plan flags.
- The YTD/STANDALONE multi-period case asserts both distinct period identities, explicit bases, exact source decimals, integer values, and source coordinates.
- Fingerprint rejection now uses a separately generated workbook with changed source content and the original expected hash.
- Selection validation now covers an explicitly unapproved currency mapping.
- The partially invalid owned unit is exercised with admission requested and verifies deterministic diagnostics, no submissions, and no plan.

Existing adapter tests continue to cover blank versus reported zero versus approved ZERO_FALLBACK, formula rejection, unapproved templates, wrong worksheet identity, missing and ambiguous selections, and deterministic fail-closed behavior. No existing assertions were weakened.

## Downstream contracts and concrete blocker

The chain genuinely exercises the reader observation contract, approved structural matcher, candidate/submission DTOs, and the pure all-or-nothing admission plan. It verifies period identity as `(temporal_type, Jalali start, Jalali end)`, explicit `duration_basis`, metric identity, source units/currency/scale, source `Decimal`, and the plan's separate rounded integer projection.

No supported production bridge currently accepts `CanonicalPersistencePlan` or `PlannedFact` and writes to the downstream ORM contracts. `src/forecast/queries.py` reads `NormalizedFinancialFact` joined to `FinancialMetric`, `ReportVersion`, and `FinancialPeriod`; `src/models/normalized.py` requires database IDs and stores `value_irr` as `Numeric(30,4)`; `src/models/period.py` stores Gregorian dates and period-wide `is_ytd`. The available `src/ingestion/service.py` is the existing raw-row ingestion path, not a canonical-plan writer. Creating a bridge would exceed this test task's boundaries, so consumer-level period/date, unit conversion, metric-ID mapping, numeric storage, publication, and transaction behavior remain unproven.

Source coordinates are retained on `CanonicalInputCandidate` in each adapter submission. They are not fields on `PlannedFact`, consistent with the current Section 3.11 decision not to require permanent exact cell locators. Therefore the tests assert the coordinate at the candidate/submission boundary and do not claim it is persisted downstream.

Synthetic fixtures do not establish production template approval, authenticated company/report/metric/unit/currency/scale mappings, production period mapping, or an approved extraction standard. Those approvals and the canonical ORM writer remain open blockers. No production approval is inferred by these tests.

## Changed files

- `src/tests/test_excel_adapter.py`
- `database/reports/DB_TEST_003_EXCEL_DOWNSTREAM_INTEGRATION.md` (this report)
- `database/reports/DB_TEST_002_CORRECTION.md` (owner acceptance recorded)
- `database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md` (Sections 9.40, 9.42, and new 9.43)
- `reply.md`

No production module, ORM/model, schema, migration, database, or `WORKFLOW_RULES.md` was changed. The pre-existing workspace modification to `prompt.md` was preserved.

## Static checks and test status

Static AST parsing and inspection of the public call chain and downstream interfaces were performed. The test file has two new test functions; existing functions were extended. `git diff --check` was run. Tests were not run by the agent, as required by `PROMPT.md`.

Owner command:

```powershell
.\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_task019_20261121 src/tests/test_excel_adapter.py src/tests/test_excel_canonical_input.py src/tests/test_excel_template_matching.py src/tests/test_excel_source_reader.py src/tests/test_canonical_ingestion_admission.py src/tests/test_stage6_evaluation_foundation.py src/tests/test_stage6_p25_selection.py
```

Owner acceptance for the command above was reported exactly as:

```text
115 passed in 2.75s
```

Task 019 remains `PARTIAL`: production template and semantic mapping approvals are unavailable, no physical writer connects the plan to downstream ORM models, and compatibility with `NormalizedFinancialFact` / `FinancialPeriod` has not been proven. The owner test result does not resolve those blockers. Dashboard totals were not changed.


## Owner-run focused regression evidence — 2026-12-06

The owner executed:

```powershell
.\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_task019_20261206 src/tests/test_excel_canonical_ingestion_integration.py src/tests/test_excel_adapter.py
```

**Result: 19 passed in 4.06s.** This command includes the new test_excel_canonical_ingestion_integration.py module and the complete test_excel_adapter.py module. It supersedes neither the separately reported historical 115-test command nor the broader acceptance commands; the 19-pass result is a distinct, focused owner-run verification.

The passing tests verify the in-process plan/admission boundary only. They do not exercise live database-backed template or approval catalog resolution, canonical ORM persistence, commit/rollback, or downstream read-model compatibility. Task 019 remains **PARTIAL**.

## Reconciliation with current canonical Writer evidence — 2026-12-06

The earlier statements in this report that no canonical-plan ORM writer exists and that canonical writer/approval resolution remain wholly unimplemented are superseded by current source and owner-run evidence.

`src/tests/test_canonical_writer.py::test_synthetic_xlsx_runs_reader_match_admission_writer_and_readback` calls `ingest_excel_source()` with a synthetic XLSX and an isolated SQLite session factory. The test creates and approves a template through `TemplateCatalogRepository` and `TemplateLifecycleService`, supplies controlled selection approvals, invokes the actual writer, and verifies persisted canonical report-version/template linkage, canonical fact readback, Jalali period, rounded integer value, exact Decimal provenance, and completed ingestion/audit state. The same test module includes a whole-report-version rollback regression. The owner ran the full module with **23 passed in 628.73s**, recorded in Master Packet §9.79.

This evidence means canonical persistence is no longer an unimplemented path. It does not mean the dedicated `test_excel_canonical_ingestion_integration.py` itself reaches the writer: that module intentionally stops at `CANONICAL_PLAN_READY` and substitutes the database-backed template/approval resolver at its injection boundary. The Writer module supplies the separate synthetic XLSX-to-persistence/readback evidence.

Task 019 remains **PARTIAL** for narrower, still-open reasons:
- no approved representative production workbook/template and authenticated production semantic/temporal mapping set has been accepted;
- the canonical Jalali/integer store has not been shown equivalent to or bridged into downstream consumers still reading legacy `FinancialPeriod` and `NormalizedFinancialFact` contracts;
- no owner acceptance against the operational database or production concurrency/cross-database environment is established.

The 23 passing tests use isolated temporary SQLite fixtures. No operational database or migration was accessed or changed in this reconciliation, and no tests were run by ChatGPT.

## Forecast consumer source audit — 2026-12-06

A direct source review confirms a real remaining downstream integration gap; this conclusion is based on executable code, not the older report wording.

- `src/forecast/queries.py` imports and queries only `NormalizedFinancialFact`, `FinancialPeriod`, `FinancialMetric`, and legacy `ReportVersion`. Its PIT filter is `ReportVersion.publication_datetime <= cutoff`, and its emitted provenance source is `normalized_financial_facts`. No query of `CanonicalFinancialFact` or `CanonicalReportVersion` occurs in this module.
- `src/ingestion/canonical_writer.py` writes `CanonicalFinancialFact` and `CanonicalReportVersion`; it does not write `NormalizedFinancialFact` or legacy `FinancialPeriod`. No supported conversion/dual-write path from the canonical Writer to the legacy Forecast read model was found in the reviewed files.
- The schemas are not drop-in interchangeable. Canonical facts store `value_integer`, `value_state`, `value_origin`, `source_unit`, `source_currency`, and `source_scale`; the legacy Forecast query reads `value_irr` (Numeric(30,4)). Canonical periods store Jalali components and `INSTANT/DURATION`; legacy periods expose Gregorian `start_date/end_date`, `period_type`, `fiscal_year`, and `is_ytd`. Canonical report versions have their own integer key and external string identity; legacy report versions have a separate keyspace and publication/version contract.
- Therefore, switching Forecast reads directly to canonical rows or mirroring them into legacy rows would require explicit, approved semantics for unit/currency/scale → IRR, Jalali → Gregorian period projection, temporal/YTD interpretation, scenario and dimension filtering, report-version provenance identity, and quality/value-state eligibility. The current reviewed code does not establish a complete approved mapping for those transformations.

**Engineering disposition:** do not change the Forecast query or add dual writes as a mechanical refactor. The remaining work is a separately specified canonical-to-Forecast read contract, followed by implementation and tests. Until that contract is approved, the existing legacy Forecast path remains the only evidenced production consumer path. Task 019 remains **PARTIAL**. This audit changed documentation only; no tests, database, migrations, or workbooks were accessed or changed.

## Canonical-to-Forecast read contract — 2026-12-06

The proposed logical boundary is now recorded in `database/reports/DB_TEST_003_CANONICAL_FORECAST_READ_CONTRACT.md`. It selects a separate canonical read adapter and preserves the legacy Forecast path until approved BANK metric/unit mappings, temporal and dimension semantics, source-qualified provenance, and all relevant caller assumptions are covered. The contract is proposed only; no production adapter or owner acceptance is claimed. Task 019 remains **PARTIAL**.

## Canonical Forecast as-built audit and gap-closure plan — Task 021/022 (2026-12-06)

The independent read-only Task 021 audit established that the current repository already has an opt-in canonical Forecast path. This corrects earlier sections that described the adapter as absent or the legacy path as the only evidenced consumer path.

Current source path:
- `src/forecast/service.py::generate_forecast` dispatches to the legacy read path by default and to `canonical_adapter.load_stage5_input` when canonical bindings are explicitly supplied.
- The canonical adapter validates BANK scope, approved active metric identity bindings, and the approved fiscal calendar; canonical facts are read from `CanonicalFinancialFact` through `canonical_queries.py`.
- Canonical financial facts are not dual-written to legacy normalized tables, and canonical mode rejects legacy financial fact overrides.
- Canonical weighted shares still use a legacy `FinancialPeriod` row to determine the target period window.

Task 021 identified these concrete gaps:
1. Exact source unit/currency/scale tuples are validated, but no conversion to the Forecast target unit (IRR) is applied; `value_integer` passes through unchanged.
2. `CanonicalFactAtCutoff` carries `value_state` but not ORM `value_origin`; `ZERO_FALLBACK` can enter the derived numeric quarter path.
3. The canonical version rank uses `canonical_report_version_id` as its final tie-break, contrary to the proposed fail-closed tie policy.
4. Canonical refs carry a source label, canonical version ID, and publication time, but provenance is incomplete; service-derived refs use the legacy `FACT_SOURCE` label even in canonical mode.
5. Legacy period grouping sorts by `period_id`, not chronological `end_date`.
6. Current tests cover DTO/builder behavior and mocked service dispatch, but do not prove the complete database query → adapter → Forecast service path together.

The existing runtime-only additive-YTD-to-standalone-quarter derivation is intentional and covered by tests. The earlier contract's blanket prohibition is narrowed: only the existing explicitly declared additive YTD chain and supported period spans are permitted; no derived values are persisted.

The ordered gap-closure plan and exact file boundaries are in `database/reports/DB_TEST_003_CANONICAL_FORECAST_GAP_CLOSURE_PLAN.md`. No production mappings or business policies are inferred. Task 019 remains **PARTIAL**. No production code, ORM, schema, migration, or database was changed; no tests or scripts were run by ChatGPT.
## Task 023/024 — targeted Forecast gap corrections and owner acceptance (2026-12-06)

Task 023 made the following code corrections:
- Canonical report-version ties that remain equal after business-priority fields now fail closed rather than selecting by surrogate ID.
- Canonical input refs preserve `value_state` and `value_origin`; `ZERO_FALLBACK` is rejected pending an explicit approved policy.
- Canonical-derived Stage 1 refs use `derived_from_canonical_financial_facts`, while legacy provenance remains unchanged.
- Legacy financial period groups sort by chronological `end_date`, using ID only as a deterministic secondary key.

Task 024 corrected the two obsolete canonical-mode test expectations in `src/tests/test_canonical_stage5_adapter.py`. It changed no production code.

The owner ran the following modules together and reported **345 passed in 9.50s**:
`src/tests/test_canonical_writer.py`, `src/tests/test_canonical_stage5_adapter.py`, and `src/tests/test_stage5_forecast.py`.

This is focused regression acceptance for the changes above, not full Task 019 acceptance. Remaining gaps include approved BANK metric-key mappings, source unit/currency/scale conversion to IRR, the canonical weighted-share target-period dependency on legacy `FinancialPeriod`, and a database-backed end-to-end canonical query → adapter → Forecast service test. Task 019 remains **PARTIAL**. No operational database, migration, or production mapping approval is claimed. Tests were run by the owner, not by ChatGPT or the Agent.

## Current-source reconciliation — 2026-12-13 (W8 Discovery)

This addendum supersedes stale statements in earlier sections that say the canonical Stage 5/6 read bridge is absent, that canonical weighted shares still require a legacy FinancialPeriod lookup, or that canonical version ranking still uses a surrogate-ID tie-break. Those statements describe earlier source snapshots.

### Current executable source boundary

- `src/ingestion/excel/reader.py` → deterministic template matcher / adapter → canonical admission and approval gate → `src/ingestion/canonical_writer.py::ingest_excel_source()` now provides the canonical Excel persistence path. The writer persists canonical report versions, Jalali periods, integer facts, provenance and ingestion audit; it does not write legacy `NormalizedFinancialFact` or `FinancialPeriod` rows.
- `src/forecast/service.py::generate_forecast()` preserves legacy behavior when `canonical_metric_bindings` is omitted and explicitly selects `src/forecast/canonical_adapter.py::load_stage5_input()` when bindings are supplied. Canonical mode rejects legacy financial overrides and does not silently fall back.
- Stage 5 canonical reads use `src/forecast/canonical_queries.py::load_canonical_financial_facts()`. The query applies publication-time cutoff before ranking, uses audited/restated/publication priority and raises on unresolved priority ties rather than choosing a surrogate ID. The returned DTO carries both `value_state` and `value_origin`; `ZERO_FALLBACK` is rejected by the Stage 5 adapter pending policy approval.
- Canonical Stage 5 weighted-share calculation now accepts an explicit Jalali target start/end and reads canonical share observations; it no longer requires a legacy `FinancialPeriod` target row. The target range and coverage must be supplied/validated; unavailable coverage remains unavailable rather than inferred.
- Stage 6 has an opt-in canonical adapter in `src/kpi/canonical_adapter.py` with exactly five supported input keys (`nii`, `nim`, `loan_growth`, `deposit_growth`, `npl`). It validates BANK scope, selected metric approvals, explicit temporal/unit/dimension/period bindings and invokes existing KPI formulas unchanged. It does not create a production binding catalog or caller workflow.

### Current owner evidence and remaining acceptance gaps

- The owner-reported six-suite Stage 5/6/query/writer regression run is 370 passed (DB-IMPL-002 report; duration was truncated in the recorded output). The owner-reported follow-up run of writer + Stage 5 adapter + Stage 5 Forecast suites is 345 passed in 9.50s. These are fixture regression results, not production semantic approval.
- The eight-gap Stage 5/6 code/test subscore in the current gap-closure report is 7/8 (87.5%); it is not Task 019's overall acceptance percentage. The remaining G2 gate is the approved BANK Stage 5 metric meaning/binding package. The same report records that G1 conversion implementation is closed at code/test level, but clean Migration 16 / historical-v9 Migration 17 and installation of the policy marker remain operational gates.
- The canonical path remains opt-in. The current source audit reports no in-repository production caller supplying the Stage 5 bindings and no application-shell caller for the Stage 6 canonical adapter. External callers cannot be ruled out from this checkout.
- Production workbook/template identity, authenticated semantic/temporal approvals and independent later-period acceptance remain open. W5/W6 owner decisions are prerequisites; synthetic XLSX fixtures do not satisfy them.
- No complete database-backed query → adapter → Forecast service acceptance against an installed target is recorded here. The historical Migration 9 conflict and current installed DB lineage remain unresolved.

**Disposition:** Task 019 remains PARTIAL. No metric ID, financial meaning, unit conversion, company binding, approval or production workflow is inferred. No source code, tests, ORM, schema, migration, database or workbook was changed by this reconciliation; no tests were run by the agent.
### Superseding owner evidence and Stage 5/6 gap reconciliation — 2026-12-13

This subsection supersedes the immediately preceding summary where it cites 370/345 as the latest owner evidence or describes the canonical weighted-share path as unresolved.

- Master Packet §§9.89–9.90 and §9.92 record owner-run monetary conversion-policy evidence of 419 and then 420 passed. G1 is closed at code/test level only: the versioned conversion policy and provenance marker are implemented, but clean Migration 16 / historical-v9 Migration 17 have not been applied to installed targets and older facts without the marker remain fail-closed.
- Master Packet §§9.90–9.96 records the BANK Stage 5 fail-closed guard and the 420-pass owner regression. The guard rejects incomplete mappings; it does not approve Metric meaning or create production BANK mappings. G2 remains the outstanding semantic gate.
- Master Packet §9.86 records 366 passed in 13.40s across the four-module Stage 5/canonical-share suite. Canonical weighted-share loading now uses an explicit Jalali target range and canonical share observations; it no longer looks up a legacy `FinancialPeriod` in canonical mode. Missing/invalid/reversed ranges or incomplete coverage remain unavailable/fail-closed.
- The current gap-closure report records 7/8 (87.5%) across its eight named Stage 5/6 code/test gaps. This is a subscore only, not Task 019 completion. G2 remains open; installed Migration 16/17, old-fact marker reconciliation and other operational/production acceptance remain open.
- Task 026's integration evidence includes a temporary-DB canonical query → Stage 5 adapter → `generate_forecast` test, with only the final `ForecastEngine.generate_forecast` boundary stubbed. The owner 366-pass run includes this integration module. This is stronger than a DTO-only test, but remains isolated-fixture evidence and does not prove a production application caller or installed DB workflow.
- The Stage 6 adapter retains its exact five-key contract (`nii`, `nim`, `loan_growth`, `deposit_growth`, `npl`) and invokes existing KPI formulas; no approved production binding package or in-repository application caller has been located.

**Current disposition:** Task 019 remains PARTIAL. The 420-pass G1/G2 guard evidence, 366-pass canonical share/Stage5 integration evidence and 7/8 subscore do not close production G2 semantics, installed Migration 16/17, production callers, workbook/template approvals or global downstream acceptance. No tests, migrations or database operations were run by the agent.