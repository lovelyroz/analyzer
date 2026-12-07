# DB-ING-002 — canonical ingestion admission and persistence alignment

**Task:** 015  
**Status:** PARTIAL  
**Date:** 2026-11-20

## Result

Added a pure, deterministic admission boundary in `src/ingestion/canonical_admission.py`. It accepts a complete tuple/list of `CanonicalInputCandidate` submissions plus explicit revision context and immutable snapshots of existing versions/facts. It either returns a frozen logical plan or rejects the complete batch with sorted, stable diagnostics. It has no ORM/session imports and cannot execute persistence. The plan explicitly records `transaction_owner=CALLER`, `atomicity_unit=REPORT_VERSION`, `execution_allowed=False`, and `physical_persistence_compatible=False` (`PHYSICAL_SCHEMA_INCOMPATIBLE`).

Focused synthetic tests were added in `src/tests/test_canonical_ingestion_admission.py`. **Tests were not run**, as PROMPT.md assigns execution to the owner. Owner command:

```powershell
.\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_task015_20261120 src/tests/test_canonical_ingestion_admission.py src/tests/test_excel_canonical_input.py
```

## Implemented behavior

- Admission is all-or-nothing. Missing or malformed context, candidate identity, source value, provenance, approvals or period causes rejection; no candidate is silently omitted.
- Source revision and artifact hash are explicit inputs. Correction identity is explicit through a new version and optional `supersedes_version_id`; neither correction status, publication time, audit state nor revision identity is inferred. Existing versions are only referenced and preserved.
- Fact identity in the logical plan is report-version + temporal period + Metric + dimensions. Identical duplicate submissions collapse deterministically; different payloads at the same identity reject. Replays against supplied existing snapshots are accepted as unchanged only when payload, revision, standard and source identity agree. Conflicts and incomplete replays reject.
- Exact source Decimal is retained, with the logical signed-64-bit integer computed using `ROUND_HALF_UP` and range checked. A source-reported zero remains `SOURCE_REPORTED`. `ZERO_FALLBACK` is a distinct origin and requires a blank source value, exact zero, and a unique explicit approved rule for the candidate Metric. Missing values are never automatically changed to zero.
- An `OTHER_*` Metric requires a unique explicit approved selection whose identity exactly matches that Metric. Raw-row and calculated submissions have explicit prohibition codes.
- The plan contains canonical identities, source/revision/artifact and template identities, period and duration basis, unit/currency/scale, value origin, and approval references; it excludes source text and cell/workbook-row observations.
- No connection to the legacy CODAL writer or database is made. This code opens no transaction and performs no commit. A future writer must own the DB-DES-005 `REPORT_VERSION` atomic unit: durable STARTED audit, validate complete batch, atomically write Report/Version/facts/audit COMPLETED, and record FAILED separately after rollback.

## Stable rejection codes

`BATCH_EMPTY`, `BATCH_CONTEXT_INVALID`, `CANDIDATE_TYPE_INVALID`, `RAW_ROW_PROHIBITED`, `CALCULATED_FACT_PROHIBITED`, `IDENTITY_MISSING`, `APPROVAL_REFERENCE_MISSING`, `MAPPING_AMBIGUOUS`, `REPORT_VERSION_MISMATCH`, `COMPANY_MISMATCH`, `SOURCE_ARTIFACT_MISMATCH`, `CANDIDATE_INVALID`, `VALUE_MISSING`, `VALUE_INVALID`, `SOURCE_NUMBER_MISMATCH`, `SOURCE_FLOAT_PRECISION_UNAVAILABLE`, `ZERO_FALLBACK_INVALID`, `ZERO_FALLBACK_APPROVAL_MISSING`, `OTHER_APPROVAL_MISSING`, `INTEGER_RANGE_EXCEEDED`, `INTRA_BATCH_CONFLICT`, `EXISTING_FACT_CONFLICT`, `EXISTING_VERSION_CONFLICT`, `SOURCE_REVISION_REUSED`, `SUPERSESSION_TARGET_MISSING`, `SUPERSESSION_IDENTITY_INVALID`, and `ZERO_FALLBACK_SOURCE_UNSUPPORTED`.

Diagnostics are deduplicated and sorted by code and identity, so rejection output does not depend on candidate ordering. Duplicate economic payloads now collapse only when complete plan provenance also matches: template ID/version/hash, source label/header identities and their approval references, extraction owner, and all other identity/reference pairs. Different provenance rejects with `DUPLICATE_PROVENANCE_CONFLICT`; no first-candidate provenance is selected or merged away. Existing-fact replay equality includes the same provenance.

Additional stable codes for this correction: `DUPLICATE_PROVENANCE_CONFLICT` at the batch boundary and `ZERO_FALLBACK_APPROVAL_INVALID` at the candidate builder boundary.

## Correction update — duplicate provenance and ZERO_FALLBACK builder path

`PlannedFact` retains extraction owner and exposes a normalized provenance key. The admission duplicate-collapse path compares both economic payload and that key. Synthetic cases cover a different template hash, a different header approval, a different label approval, and a different extraction owner; each is evaluated in both input orders and expects identical diagnostics. The old identical duplicate and conflicting-value cases remain.

The Excel builder now accepts an optional `zero_fallback_rule`. With no rule, BLANK still fails with `SOURCE_VALUE_MISSING`; a rule must be approved, unique, carry an approval reference, and match the selected Metric. Only then can it produce a candidate whose source kind remains `BLANK`, with no source text/native number and a logical Decimal zero. `build_candidate_submission()` binds that candidate to `ValueOrigin.ZERO_FALLBACK` and the exact rule. Populated cells reject a supplied fallback rule. A builder-to-submission-to-batch synthetic test exercises this full path and checks reported zero remains separate. This is a narrow, backward-compatible extension to the Task 014 builder boundary required to avoid manufacturing source evidence.

## Physical incompatibilities and open work

The logical plan is **not compatible with production persistence on the current ORM/schema**:

1. `NormalizedFinancialFact` uses `value_irr Numeric(30,4)` and a uniqueness key on `(company_id, period_id, metric_id, source_report_version_id)`. It does not represent the plan's canonical signed integer, explicit value origin/state, dimensions in the logical key, source currency/unit/scale, extraction-standard identity, or approval/provenance references. Its current raw/mapping foreign keys are optional and do not provide the required canonical identity.
2. `FinancialPeriod` stores Gregorian `Date` endpoints and period-wide `is_ytd`; it does not encode the Jalali period tuple plus the per-fact temporal type/duration basis required by the plan and DB-DES-011.
3. `ReportVersion` has version/publication/current/restatement/supersedes fields but no explicit source revision identity and source artifact hash to enforce the plan's idempotency boundary. `IngestionRun` does not supply the full required source/standard revision identity either.
4. The existing CODAL ingestion path writes raw financial facts and commits independently; it does not implement this boundary or DB-DES-005's report-version atomicity. It was not modified or invoked.

Accordingly the new plan sets `physical_persistence_compatible=False` and cannot be submitted to an ORM writer. Migration 9 remains unresolved. Open work includes approved physical schema/migration decisions, complete model mapping for these identities/invariants, authenticated approval resolution, writer integration with DB-DES-005 transaction/audit semantics, and owner-run execution of the focused suite. The original admission increment did not modify Task 014; this correction makes only the documented, backward-compatible builder extension for approved BLANK fallback. No Parsian template or production mapping was connected.

## Changed files

- `src/ingestion/canonical_admission.py` — pure admission and logical-plan boundary.
- `src/ingestion/excel/canonical_input.py` — explicit rule-gated BLANK candidate construction.
- `src/tests/test_canonical_ingestion_admission.py` — synthetic focused coverage; not executed.
- `database/reports/DB_ING_002_CANONICAL_INGESTION_ALIGNMENT.md` — this evidence report.
- `database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md` — Task 015 status, dashboard and evidence entry.
- `reply.md` — execution note.

No ORM, schema, migration, database, workbook, unrelated Task 014 behavior or production writer was changed or used. The narrow fallback-gated builder extension is described above.

**Final Task 015 status: PARTIAL.** Evidence: pure non-executable admission plan and synthetic tests added. Remaining: physical schema approval/compatibility, production writer and atomicity integration, and owner-run tests.

Correction update changed six files: `src/ingestion/canonical_admission.py`, `src/ingestion/excel/canonical_input.py`, `src/tests/test_canonical_ingestion_admission.py`, this report, `database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md` (evidence wording only; status/dashboard unchanged), and `reply.md`. Tests were not run.


## Follow-up — canonical writer report-type guard (PROMPT 12, 2026-12-04)

A shared runtime whitelist now defines the two permitted CODAL report types in `src/ingestion/excel/report_types.py`. Canonical admission and canonical writer both consume the same predicate. The writer independently validates the plan envelope and rejects unsupported report types with `REPORT_TYPE_UNSUPPORTED`, rather than relying solely on upstream admission. The new focused contract suite covers this rejection path and confirms the exact two accepted values.

Owner-run command: `python -m pytest src/tests/test_report_type_contract.py -q` — **25 passed in 1.57s**. This is not evidence of production ORM/schema compatibility or REPORT_VERSION transaction atomicity. SQL migration whitelist/trigger declarations are still separately maintained and require explicit parity review and migration-level regression coverage. Task 015 remains **PARTIAL**; no schema, migration, database or production persistence integration was accepted by this follow-up.

## Source and owner-evidence reconciliation — 2026-12-06

This reconciliation supersedes the earlier statements in this report that no canonical ORM writer exists, that the admission plan is execution-disabled, or that the canonical physical schema is absent. Those statements describe an earlier implementation state and are no longer accurate for the current source tree.

Current source evidence:

- `src/ingestion/canonical_writer.py` implements `write_canonical_plan()`. It owns a SQLAlchemy session and `session.begin()` transaction, resolves plan approvals, resolves the approved company/report template version, writes `CanonicalReport`, `CanonicalReportVersion`, `CanonicalFinancialPeriod`, `CanonicalFinancialFact`, `CanonicalFactProvenance`, and completion audit state. Failure handling records a failed ingestion after the write transaction rolls back.
- `src/ingestion/canonical_admission.py` returns a `CanonicalPersistencePlan`; the current dataclass defaults `execution_allowed=True`, `physical_persistence_compatible=True`, and `transaction_owner="WRITER"`. The previous report's execution-disabled/non-compatible description is stale. These flags are declarations in the plan contract, not independent proof of production database compatibility.
- `src/models/canonical.py` declares the canonical Jalali-period, integer-fact, value-state, dimension, report-version, approval, and provenance tables. `src/migrations/runner.py` includes the additive canonical schema path and later template-catalog migrations. This does not imply that a migration was executed against the owner's operational database during this reconciliation.
- `src/tests/test_canonical_writer.py::test_synthetic_xlsx_runs_reader_match_admission_writer_and_readback` exercises a synthetic XLSX through the reader, template catalog/lifecycle, candidate/admission, `ingest_excel_source()`, actual canonical writer, and canonical readback using an isolated temporary SQLite database. Other tests in the module cover approval resolution, replay/conflict, PIT selection, and whole-report-version rollback.
- Owner-run evidence for this module is recorded in Master Packet §9.79: **23 passed in 628.73s**. The broader Task 018 batch in §9.78 returned **135 passed**.

Revised boundary:

- Canonical ORM persistence and report-version transaction behavior are implemented and have focused owner-run evidence against temporary SQLite fixtures; they must not be described as nonexistent.
- This evidence is not acceptance against the owner's operational database, is not a production migration authorization, and does not establish production concurrency or cross-database behavior.
- Synthetic catalog/approval rows prove the resolver and writer path against a test database. They do not prove that approved production BANK templates, semantic mappings, and approval records exist or are correct.
- The canonical Jalali/integer store remains distinct from the legacy `FinancialPeriod` / `NormalizedFinancialFact` read model. No general bridge or downstream semantic equivalence is established by the writer tests.

**Task 015 / DB-ING-002 remains PARTIAL**, but its remaining blockers must now be stated accurately: owner acceptance against the intended operational schema/environment; approved production template and semantic/temporal mapping records; and separately evidenced compatibility or integration for downstream consumers of the legacy read model. No operational database, migration, workbook, or production approval catalog was accessed or changed in this reconciliation. No tests were run by ChatGPT.

## Canonical-to-Forecast consumer boundary — 2026-12-06

Current code evidence distinguishes persistence from consumption:

- The Writer persists canonical integer facts with source unit/currency/scale, value state/origin, Jalali period components, canonical report-version identity, and publication time.
- The Forecast query module still selects legacy normalized `value_irr` values joined to Gregorian `FinancialPeriod` and legacy `ReportVersion`; it does not read canonical tables.
- No direct canonical-to-legacy bridge or approved canonical Forecast read adapter is established by the reviewed source.

This is not evidence that canonical persistence is broken. It is a distinct downstream integration requirement. A bridge must not infer conversion of source-unit integers to IRR, Jalali-to-Gregorian dates, YTD/standalone semantics, dimensions/scenarios, or Forecast provenance keys. Those require an explicit domain contract and approved mappings. Task 015 remains **PARTIAL** for operational schema/environment and production mapping acceptance; downstream consumer integration is tracked separately under Task 019. No code, database, migration, or workbook was changed or inspected operationally.

## Final closure reconciliation — 2026-12-07

**Task 015 / DB-ING-002: DONE (canonical persistence implementation boundary).** This addendum supersedes the historical PARTIAL statements above that predate the canonical Writer and physical canonical models. Current code includes the canonical ORM models, additive migration definitions, executable admission plan, transactional Writer, exact-scope approval resolution, whole-report-version rollback, failure audit, replay/conflict checks, and synthetic XLSX-to-persistence/readback coverage. Owner-run Writer regression evidence is 23 passed (§9.79); the broader owner-run regression is recorded in Master Packet §9.90.

The closure is limited to implementation and isolated-schema/code acceptance. It does **not** claim that an operational migration was executed or that the owner's live database was accepted. Those are tracked by Tasks 012/013. Production Template and semantic/temporal mapping approval remain in Tasks 007/016/033; Canonical Forecast consumption remains in Task 019. No live database or migration was accessed or executed for this closure.
