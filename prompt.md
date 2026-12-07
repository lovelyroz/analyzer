# Task: Complete the shared BANK Excel template integration — code-side work only

Repository: `D:\winprojects\analyzer`  
Branch: `master`

## 1. First, inspect the current workspace

- Inspect `git status` and preserve all existing user changes.
- Confirm the latest shared BANK implementation is present, including:
  - `TemplateCatalogRepository` industry-scoped BANK resolution.
  - The cross-bank regression test in `src/tests/test_template_catalog_repository.py`:
    `test_all_bank_companies_resolve_the_same_industry_template_version`
- Do not reset, discard, overwrite, or revert any existing changes.
- If the latest implementation is missing, report that clearly and do not recreate work blindly.

## 2. Objective

Inspect the complete technical path from approved shared BANK template resolution to actual Excel extraction.

Trace and review these components as needed:

- `src/ingestion/excel/template_repository.py`
- `src/ingestion/excel/adapter.py`
- `src/ingestion/excel/deterministic_matcher.py`
- `src/ingestion/excel/template_lifecycle.py`
- `src/models/template_catalog.py`
- `src/ingestion/canonical_writer.py`
- Relevant tests for these components.

Determine whether the same approved INDUSTRY-scoped BANK template version is actually used throughout the extraction path, rather than only in the catalog repository.

## 3. Mandatory business rules — do not reconsider

These decisions are final:

1. All BANK companies use ONE common approved Excel extraction template for each report type.
2. A bank must not receive its own separate template.
3. The approved template's existing structure, cell ranges, colors, extraction rules and instructions must not be redesigned or redefined.
4. Do not recolor or re-annotate workbooks.
5. Do not introduce per-company fallback when resolving BANK templates.
6. Company identity and source provenance remain company-specific; template ownership is industry-scoped.
7. Non-BANK industries are outside the current scope.
8. If a workbook genuinely cannot be handled by the approved common BANK template, report the exact mismatch. Do not silently modify the template.

## 4. Implementation work

Inspect the actual call chain and fix any clearly demonstrated code-level gaps so that:

- BANK company identity is resolved correctly.
- The report type selects the appropriate shared BANK template.
- Only the exact active approved template version is used.
- The deterministic matcher and Excel adapter consume that resolved version consistently.
- No legacy company-scoped template is accidentally selected for a BANK company.
- No implicit fallback, guessed mapping, or unapproved extraction rule is introduced.
- Template/version/hash identity remains consistent through extraction and canonical writing.
- Errors are explicit and fail-closed when the required approved template or definition is missing.

Add focused regression tests for any code changes. Also inspect whether the existing cross-bank test adequately proves that two distinct BANK companies resolve to the same approved template version. Do not duplicate that test unnecessarily.

## 5. Constraints

- Do not run tests, scripts, linters, migrations, the application, or database operations. The owner runs tests locally.
- Do not modify the operational database or execute any migration.
- Do not fabricate an approved template definition or approval record.
- The actual owner-approved Excel workbook is not available in this task. Do not infer its cell coordinates, ranges, headers, or colors.
- Do not change the approved template's business semantics.
- Do not modify protected project documents, including:
  `WORKFLOW_RULES.md`, `index.md`, `reply.md`, `zErrors.md`, `temp.md`, and the master working packets.
- Do not create a new architecture or redesign unrelated modules.
- Do not ask the owner to repeat decisions already documented in the repository.

## 6. Expected deliverables

Implement only changes supported by the existing code and documented contracts.

At completion, provide a concise report containing:

1. Actual extraction call chain discovered.
2. Concrete gaps found, with file paths and relevant functions.
3. Files changed and the reason for each change.
4. Regression tests added or updated (not executed).
5. Any remaining blocker that genuinely requires the owner-approved Excel workbook.
6. Explicit confirmation that no tests, migrations, scripts, application runs, or database operations were executed.

Do not claim the integration is production-ready unless the actual approved workbook has been validated through the complete extraction path.