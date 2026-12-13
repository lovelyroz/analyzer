> **2026-11-21 reconciliation:** PDF corpus coverage described in historical notes below is retired. The retained CODAL persistence and PIT contracts now use synthetic parsed-row DTOs in src/tests/test_codal_extraction.py. The active owner command below excludes PDF suites. See DB_CODAL_RETIRE_001_EXCEL_CSV_ONLY_RETIREMENT.md.
# DB-TEST-002 — Ingestion and Point-in-Time Test Increment

## Prompt 13 coverage review (2026-12-06)

Task 018 remains **PARTIAL**. No tests were executed for this review. The existing suite contains the coverage below; the new Prompt 13 integration file is listed in DB_TEST_003.

| Requested area | Existing test coverage | Remaining gap |
|---|---|---|
| Period and temporal semantics | `test_excel_canonical_input.py`, `test_excel_adapter.py`, and `test_canonical_writer.py` cover INSTANT/DURATION, YTD/STANDALONE, multiple explicit periods, Jalali validation, monthly/periodic rules, and a non-Farvardin fiscal start. | Fiscal-calendar and persistence-boundary cases use database fixtures and were not executed in this task. The Excel input contract does not select report periods automatically; selections remain explicit inputs. |
| Report-version choice and point-in-time | `test_canonical_writer.py`, `test_codal_extraction.py`, `test_stage6_p25_selection.py`, and `test_stage6_evaluation_foundation.py` cover corrections/supersession, retained versions, publication cutoffs, ordering, and ambiguous ties. | Canonical Excel admission accepts a supplied revision; it does not implement a general current-version selector. Database-backed writer cases were not executed. |
| Source and template identity | `test_sha256_contract.py`, `test_excel_template_matching.py`, `test_excel_canonical_input.py`, and `test_excel_adapter.py` cover digest syntax, source/template fingerprints, version identity, replay, and changed-source rejection. | Live catalog approval inheritance/invalidation remains dependent on database approval resolution. |
| Approval and admission | `test_approval_gate.py`, `test_canonical_ingestion_admission.py`, and `test_canonical_writer.py` cover fail-closed scopes, atomic rejection, controlled report types, and zero-fallback approval. | Full live approval-catalog scope resolution requires database-backed rows and was not exercised here. |
| Numeric behavior | `test_financial_numbers.py`, `test_excel_canonical_input.py`, `test_canonical_ingestion_admission.py`, and `test_canonical_writer.py` cover Decimal precision, digit scripts, parentheses, zero classes, float rejection, integer bounds, and integer-persistence rounding. | Writer boundary cases depend on the existing database fixtures and were not executed. |

The test files cited above already exist in the working tree; this review adds no duplicate unit assertions. Owner execution remains pending. No database compatibility or physical persistence claim is made.

## Status

Task 018 is **PARTIAL**. One new synthetic end-to-end regression now verifies a multi-period workbook through the Excel adapter and canonical admission boundary. This increment reuses focused existing tests for the other required behaviors instead of duplicating their assertions. No tests were run by the agent.

## New coverage

Added `test_multi_period_report_preserves_explicit_ytd_and_standalone_semantics` in `src/tests/test_excel_adapter.py`. It creates a synthetic workbook with two values for one metric, applies explicit selections at two exact coordinates, and submits different Jalali date ranges and duration bases. It asserts the admitted logical plan retains two separate fact identities, the correct YTD and STANDALONE labels, each source coordinate, and both values.

## Existing focused coverage reused

- `test_excel_canonical_input.py` and `test_excel_adapter.py`: explicit INSTANT/DURATION and YTD/STANDALONE semantics, incomplete or ambiguous temporal selections, approved matching, and provenance.
- `test_canonical_ingestion_admission.py`: all-or-nothing batch rejection, identical replay, changed-payload conflict, correction as a new version with prior-version preservation, provenance conflicts, explicit mapping approvals, BLANK/zero/ZERO_FALLBACK distinctions, and raw/calculated record rejection.
- `test_codal_extraction.py`: synthetic parsed-row coverage for ReportVersion chain, replay/idempotency, and publication-time PIT behavior against the existing CODAL persistence path.
- `test_market_fx_atomic_ingestion.py`: atomic multi-row batches, replay/conflict, rollback on commit failure, and audit failure behavior for existing Market/FX writers.
- `test_stage6_p25_selection.py`, `test_stage6_p25_adversarial.py`, and `test_stage6_evaluation_foundation.py`: deterministic publication-order selection, tie handling, future-version exclusion and PIT leakage status.

## Gaps and limits

The canonical Excel admission boundary produces a non-executable plan (`execution_allowed=False`) and has no ORM writer. Therefore this Task cannot test physical canonical Excel commit/rollback or writer audit-state behavior. No approved real Excel template or production semantic mappings are available. The synthetic regression does not establish production mapping correctness. SQLite and test fixtures do not establish production-database concurrency or cross-database behavior.

Task 017 remains **PARTIAL**. Owner-reported acceptance was **23 passed in 76.32s (0:01:16)** for:

```powershell
.\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_task017_20261120 src/tests/test_task017_model_constraints.py src/tests/test_stage1_database_integrity.py
```

Task 017 remains PARTIAL because the FinancialPeriod model has no Jalali constraint, supported-schema coverage is limited, SQLite composite uniqueness has a NULL-related gap, and production/concurrency behavior is not proven.

## Owner command for Task 018

```powershell
.\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_task018_20261121 src/tests/test_excel_adapter.py src/tests/test_excel_canonical_input.py src/tests/test_canonical_ingestion_admission.py src/tests/test_codal_extraction.py src/tests/test_codal_digit_normalization.py src/tests/test_market_fx_atomic_ingestion.py src/tests/test_stage6_p25_selection.py src/tests/test_stage6_p25_adversarial.py src/tests/test_stage6_evaluation_foundation.py
```

## Exact changed files

- `src/tests/test_excel_adapter.py`
- `database/reports/DB_TEST_002_INGESTION_PIT_TESTS.md`
- `database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md`
- `reply.md`


## Owner-run focused regression evidence — 2026-12-06

The owner executed:

```powershell
.\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_task019_20261206 src\tests\test_excel_canonical_ingestion_integration.py src\tests\test_excel_adapter.py
```

**Result: 19 passed in 4.06s.** This is evidence for the selected Excel integration and adapter modules only. It does not constitute execution of the broader Task 018 owner command listed above, nor does it close the full ingestion/PIT coverage matrix. Task 018 remains **PARTIAL**.


## Owner-run broad Task 018 regression evidence — 2026-12-06

The owner executed the full prescribed Task 018 focused-suite command after correcting the two stale `report-periodic` fixtures in `src/tests/test_canonical_ingestion_admission.py` to the controlled `PERIODIC_FINANCIAL` report type:

```powershell
.\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_task018_20261206 src\tests\test_excel_adapter.py src\tests\test_excel_canonical_input.py src\tests\test_canonical_ingestion_admission.py src\tests\test_codal_extraction.py src\tests\test_codal_digit_normalization.py src\tests\test_market_fx_atomic_ingestion.py src\tests\test_stage6_p25_selection.py src\tests\test_stage6_p25_adversarial.py src\tests\test_stage6_evaluation_foundation.py
```

**Owner result: 135 passed in 249.00s (4:09); zero failures.** This is owner-run regression evidence for the nine listed test modules. The two obsolete report-type fixture values were corrected without changing production behavior.

Task 018 remains **PARTIAL**. This run does not close the remaining canonical-writer/database-backed boundary cases or establish live approval-catalog resolution, canonical Excel ORM persistence, or production database behavior. Task 019 remains independently **PARTIAL** for its live catalog, physical writer, transaction, and downstream compatibility blockers. No database or migration operation was performed; tests were run by the owner, not ChatGPT or the Agent.


## Owner-run canonical Writer regression evidence — 2026-12-06

The owner executed the canonical Writer test module after updating its clean-lineage migration-head expectations from version 13 to version 15, matching the current clean migration list. The test-only correction changed four migration-head assertions and the expected applied-version range; no production migration or runtime code was changed.

```powershell
.\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_task018_writer_20261206 src\tests\test_canonical_writer.py
```

**Owner result: 23 passed in 628.73s (10:28), zero failures.** This module includes the synthetic XLSX Reader/Matcher/Admission/Writer/readback path; canonical fact and provenance persistence in its isolated test database; Jalali period and fiscal-calendar validation; monthly versus periodic YTD rules; approved blank-zero fallback; replay/conflict behavior; report-version correction and publication-time PIT selection; audited/unaudited quality ordering; explicit report-type reads; approved calendar/metric bindings; whole-batch rollback; and database fact-identity/value-state constraints. The migration assertions now expect the current clean-lineage head of 15, including the versions 1–15 sequence where applicable.

This is owner-run evidence against the test module's isolated temporary SQLite databases. It is not a migration or schema acceptance run against the owner's operational database, and it does not prove production database concurrency or cross-database behavior. It also does not close the live approval-catalog/template-catalog resolution and production canonical Excel workflow gaps.

Task 018 / DB-TEST-002 remains **PARTIAL**. The 23 passing Writer tests supplement the 135 passing tests recorded above, but the remaining live catalog and production-environment acceptance criteria remain open. Task 019 / DB-TEST-003 and Task 015 / DB-ING-002 remain independently **PARTIAL**; no status upgrade is inferred. The owner ran the tests; neither ChatGPT nor the Agent ran them.

## Canonical Writer evidence reconciliation — 2026-12-06

The owner-run **23 passed** result for `src/tests/test_canonical_writer.py` (Master Packet §9.79) supersedes earlier gap wording that canonical Excel ORM persistence, database-backed approval resolution, or whole-batch writer rollback had not been exercised at all. The module includes a synthetic XLSX → Reader/Matcher/Admission → template catalog/lifecycle approval → canonical Writer → readback path, uses actual approval resolution against seeded temporary SQLite rows, and tests report-version rollback. The broader Task 018 owner run remains **135 passed** across the nine modules listed in §9.78.

The evidence is deliberately bounded: temporary SQLite fixtures only; no owner operational database, production concurrency, cross-database behavior, or approved production workbook/mapping set. Task 018 therefore remains **PARTIAL**, but the remaining gap is production/operational acceptance and representative approved production inputs—not absence of a canonical writer or absence of all database-backed writer tests. No operational database or migration was accessed or changed; no tests were run by ChatGPT.

## Current-source writer and atomicity amendment — 2026-12-13

Earlier sections describe the Excel admission-only boundary before the canonical writer was added. Those statements are historical and are superseded by current source:

- src/ingestion/canonical_writer.py::ingest_excel_source now orchestrates the durable STARTED audit, Excel adapter, template repository, approval gate, admission and transactional writer.
- write_canonical_plan persists canonical ReportVersion, per-fact CanonicalFinancialPeriod, CanonicalFinancialFact and provenance in one transaction; failure rolls back canonical writes and marks the same Run FAILED separately.
- src/tests/test_canonical_writer.py::test_synthetic_xlsx_runs_reader_match_admission_writer_and_readback exercises the complete synthetic path through readback. The separate test_excel_canonical_ingestion_integration.py is intentionally adapter-boundary coverage and stops at CANONICAL_PLAN_READY.
- The owner-run 23-pass canonical Writer result recorded above includes this synthetic path and database-backed temporary SQLite approval/template rows. It does not prove a production UI caller, owner-approved production workbook, live catalog completeness, operational database behavior or production concurrency.
- The owner-run 135-pass Task 018 command includes test_market_fx_atomic_ingestion.py; current Market/FX code now rejects a hard-error batch as a whole and uses a durable STARTED/FAILED audit boundary. The old partial-acceptance description in DB-DES-005 §§13.2–13.4 is superseded by its 2026-12-13 current-service crosswalk.
- Legacy CODAL raw persistence remains distinct and retains its durable-STARTED/replay/late-arrival gaps; this amendment does not close Task 010 or Task 018.

Task 018 remains PARTIAL. This amendment records current source/test evidence only; it does not change Task status or claim new owner execution. No tests, migrations, SQLite/PRAGMA or operational database actions were run by the agent.