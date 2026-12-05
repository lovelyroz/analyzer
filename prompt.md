# PROMPT 13 — Complete Canonical Ingestion Test Coverage and Integration Tests

## 1. Objective

Continue the existing `lovelyroz/analyzer` project from its current local working tree.

The previous task completed the contract-level implementation of:

- Task 014 / DB-ING-001: canonical input DTO, financial number parsing, SHA-256 validation, and ApprovalGate.
- Task 016 / DB-ING-003: closed Adapter status vocabulary and explicit acceptance semantics.

However, the previous execution did NOT complete:

- Task 018 / DB-TEST-002: domain-level test coverage.
- Task 019 / DB-TEST-003: integration tests connecting the actual ingestion components.

Your primary objective is to complete as much of Tasks 018 and 019 as can be implemented safely in the existing repository.

Do not repeat completed implementation work. Do not redesign settled contracts.

## 2. Mandatory project constraints

These rules are absolute:

1. Do NOT run tests.
2. Do NOT run migrations.
3. Do NOT execute application scripts or database inspection scripts.
4. Do NOT open, connect to, read, modify, copy, replace, or delete any database file.
5. Do NOT change ORM models, database schemas, migration definitions, or migration history.
6. Do NOT perform Git operations, commits, pushes, resets, merges, or branch changes.
7. Do NOT modify:
   - `WORKFLOW_RULES.md`
   - `index.md`
   - `reply.md`
   - `zErrors.md`
   - `temp.md`
   - `database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md`
   - `STAGE7_MASTER_WORKING_PACKET.md`
8. Do not modify approved business rules or previously settled decisions.
9. Do not claim that a test passed. Tests must be written, not executed.
10. Do not claim physical database persistence compatibility.

You may inspect the full local repository. Do not assume that the previous ZIP contained every required project file.

If an additional file is necessary, inspect it directly from the local repository. Do not ask the owner to prepare another ZIP merely because a dependency was missing from the previous package.

## 3. Preserve completed work

Before changing anything, inspect the current versions of:

- `src/ingestion/common/financial_numbers.py`
- `src/ingestion/common/sha256.py`
- `src/ingestion/excel/approval_gate.py`
- `src/ingestion/excel/adapter.py`
- `src/ingestion/canonical_admission.py`
- `src/ingestion/canonical_writer.py`
- `src/ingestion/excel/canonical_input.py`
- `src/ingestion/excel/deterministic_matcher.py`
- `src/ingestion/excel/template_repository.py`
- `src/ingestion/excel/report_types.py`

Preserve the approved Task 014A contracts:

- Accounting parentheses: one balanced pair around the complete token means negative.
- `(0)` is actual numeric zero.
- Internal whitespace and unapproved invisible characters are rejected.
- Only the explicitly approved edge whitespace characters are trimmed.
- `source_kind` is validated before blank-token handling.
- Actual zero is distinct from `ZERO_FALLBACK`.
- SHA-256 accepts exactly 64 hexadecimal characters, case-insensitively, and uses lowercase canonical representation internally.
- No floating-point conversion or rounding in the numeric parser.

Preserve Task 014B:

- `ApprovalGate` delegates to the existing Writer approval boundary.
- No duplicated approval-scope logic.
- No writes or database mutations by the resolver.

Preserve Task 016:

- The closed eight-status vocabulary.
- Explicit acceptance semantics.
- No inference of acceptance from empty diagnostics.
- No status implying persistence.

Do not replace these implementations with alternative designs.

## 4. Task 018 — Complete domain-level test coverage

Inspect the existing test suite and actual implementation before adding tests.

Create or extend tests to cover the following areas. Reuse existing fixtures and helpers where appropriate. Avoid duplicating equivalent tests.

### A. Period and temporal semantics

Cover:

- Multiple financial periods in one report.
- Monthly versus periodic report behavior.
- Jalali period boundaries.
- INSTANT versus DURATION metrics.
- YTD versus STANDALONE values.
- Fiscal-year boundaries for a company with a non-Farvardin fiscal-year start.
- Correct handling of fiscal-year start and end dates.
- No accidental mixing of monthly, quarterly, and annual periods.
- Correction and supersession relationships.
- Point-in-time behavior: a report must not be available before its publication timestamp.

### B. Report version selection

Cover:

- Audited versus unaudited.
- Restated versus initial.
- Latest publication as the tie-breaker.
- Retention of all report versions.
- Selection of exactly one current version where required.
- No look-ahead in point-in-time selection.
- Deterministic behavior when publication dates or version metadata are incomplete.
- Explicit rejection of ambiguous or unsupported cases rather than silent selection.

Use the already approved priority rules. Do not invent new priority rules.

### C. Source and template identity

Cover:

- Source artifact identity.
- Source hash validation.
- Same artifact replay.
- Repeated identical ingestion.
- Conflicting replay of an artifact.
- Template identity and version identity.
- A changed template version must not silently inherit approvals from a different version.
- Approval invalidation after relevant scope or identity changes.

### D. Approval and admission

Cover:

- Approval scope mismatch.
- Company, industry, report type, report version, metric, unit, currency, scale, period mapping, source label, source header, dimension, template, scenario, and extraction-standard mismatches where applicable.
- Rejection of incomplete batches.
- Rejection of mixed or inconsistent batches.
- Rejection of unsupported report types.
- Rejection of unapproved ZERO_FALLBACK.
- Actual zero must not require a ZERO_FALLBACK approval.
- A ZERO_FALLBACK value must retain its explicit rule reference.

### E. Numeric behavior

Cover:

- Decimal precision preservation.
- ROUND_HALF_UP behavior at the approved integer-persistence boundary, if that boundary is testable without database access.
- Overflow and invalid numeric rejection where implemented.
- Native integer and Decimal inputs.
- Persian, Arabic-Indic, and ASCII digits.
- Accounting parentheses.
- Negative zero and zero classification.
- Distinction between actual zero and ZERO_FALLBACK.
- Rejection of binary floating-point input.

Do not introduce new numeric policies.

### F. Test quality requirements

- Tests must exercise production functions, not merely reimplement their logic.
- Prefer parameterized tests for equivalent input classes.
- Use deterministic fixtures.
- Avoid broad mocks that make the tested behavior meaningless.
- Do not add tests that only assert private implementation details when a public contract can be tested.
- Keep database-dependent tests clearly separated from pure tests.
- Do not introduce test dependencies that are absent from the project.

At the end, report which requested coverage areas are implemented and which remain blocked, with exact reasons.

## 5. Task 019 — Implement real component integration tests

The objective is to test the actual ingestion components working together, not just isolated mocks.

First inspect the real component interfaces and determine the safest executable integration boundary.

The intended flow is:

`Workbook → Reader → Observation DTO → Deterministic Matcher → Template Resolution → Candidate Builder → Approval Gate → Canonical Admission → Canonical Plan`

### A. Pure integration path

Implement integration tests that exercise the maximum real production path possible without opening or creating a database.

Use actual production implementations for all components that can run without database access.

Use a temporary synthetic `.xlsx` workbook where needed. Do not use any real user workbook or production database.

The tests should cover:

1. Successful workbook observation.
2. Conversion of observations into DTOs.
3. Deterministic candidate matching.
4. Template selection using a controlled, explicitly injected test boundary where the production resolver requires a database.
5. Candidate construction.
6. Approval resolution through the actual ApprovalGate contract, using a controlled in-memory/session test double only where unavoidable.
7. Canonical admission.
8. Canonical plan construction.
9. Provenance consistency across the resulting plan.
10. Rejection of unsupported report types.
11. Rejection of incomplete or inconsistent batches.
12. Rejection of invalid source artifacts and hashes.
13. Rejection of approval-scope mismatches.
14. Preservation of actual zero versus ZERO_FALLBACK.
15. Prevention of raw workbook observations or calculated values from being treated as reported canonical facts.

Do not call a test that only mocks every component an integration test.

### B. Database-dependent boundaries

Some production operations may genuinely require database-backed template or approval catalog resolution.

For those operations:

- Inspect the real interfaces and dependencies.
- Do not create or modify a database.
- Do not use the real project database.
- Do not silently replace the production implementation with a fake and claim full integration.
- If an injectable boundary already exists, use it.
- If a small dependency-injection seam is genuinely necessary, implement the smallest safe change without altering business rules or persistence behavior.
- If a real integration cannot be achieved without database access, test the boundary honestly and document the remaining limitation.

Do not modify ORM models, database schema, or migrations to make tests easier.

### C. Failure-path integration tests

At minimum, cover:

- Workbook rejected by Reader.
- Template not found.
- Ambiguous template.
- Candidate rejected.
- Approval rejected.
- Admission rejected.
- Unsupported report type.
- Invalid source hash.
- Incomplete batch.
- Provenance mismatch.
- A valid plan that is ready but has not been persisted.

Ensure that failure status and diagnostics remain consistent across component boundaries.

### D. Persistence boundary

The integration tests must stop before actual database persistence.

They may inspect the generated canonical plan and its provenance, but must not execute the Writer's database persistence operation.

Explicitly distinguish:

- `CANONICAL_PLAN_READY`
- successful database persistence

These are not equivalent.

## 6. Task 015 — Limited source-level audit only

Perform only a focused source-level review of the relationship between:

- `canonical_admission.py`
- `canonical_writer.py`
- relevant DTO and plan definitions
- the current ORM/model definitions, for read-only inspection only

Identify concrete mismatches that can be established from source code.

Do not modify ORM models, schema, migrations, or databases.

Do not attempt to make physical persistence compatible as part of this task.

Keep Task 015 PARTIAL unless actual physical compatibility is already demonstrably established without database execution.

## 7. Missing modules and repository completeness

The previous report mentioned missing modules in the uploaded working package, including:

- `src/core/database.py`
- `src/models/audit.py`
- `src/models/entity.py`
- `src/models/normalized.py`
- `src/models/template_catalog.py`
- `src/migrations/`

Check whether these files exist in the full local repository.

If they exist, inspect only the modules genuinely needed for Tasks 018 and 019.

If a module is genuinely absent, do not recreate it from assumptions or copy arbitrary files from another project version. Document the exact dependency and why it blocks a test.

## 8. Documentation and task status

Do not edit the protected Master Working Packet or `WORKFLOW_RULES.md`.

You may update only the relevant implementation/test reports if the changes are supported by actual code.

Do not mark Task 018 or Task 019 DONE merely because tests were added.

Use these distinctions:

- Implementation complete: code and tests have been written.
- Owner verification pending: tests have not been run by the owner.
- Database integration blocked: a real database-backed boundary has not been verified.
- Physical persistence compatibility: not established.

Task 018 may be marked implementation-complete only if the requested domain coverage has actually been added or each remaining gap is explicitly justified.

Task 019 may be marked implementation-complete only for the real integration path that has actually been implemented. Any database-dependent steps must remain explicitly identified as unverified.

Do not change the master task register.

## 9. Final deliverable

Return a ZIP named:

`analyzer_canonical_ingestion_tests_completion.zip`

The ZIP must contain ONLY:

- New files.
- Modified files.

Preserve their original relative paths.

Do not include unchanged dependencies, databases, virtual environments, caches, generated artifacts, or the entire repository.

Also provide a concise report in `reply.md` (the owner will review it) containing:

1. Exact changed and added file paths.
2. Task 018 coverage matrix: requested area, tests added/extended, remaining gap.
3. Task 019 integration flow: which real components are connected and which boundaries remain controlled or blocked.
4. Any production-code changes and the technical reason each was necessary.
5. Task 015 source-level findings.
6. Syntax/static checks performed, if any.
7. Explicit confirmation that no tests, migrations, database operations, or Git operations were run.

Do not claim that tests passed.

Do not commit or push.

## 10. Final instruction

Prioritize completing the real test work over writing long reports.

Do not ask the owner to make decisions that are already settled.

If a technical obstacle prevents a complete implementation, implement the safe portion, document the exact obstacle, and continue with the remaining work.

Return the ZIP and the concise report. Do not stop after producing a coverage plan; write the actual tests.