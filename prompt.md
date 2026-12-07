# Task: BANK Shared Excel Template — Readiness, Provenance Reconciliation, and Safe Implementation Review

## Project scope
Work exclusively in the local `analyzer` repository.

Current scope is BANK only. All banks must use ONE common, owner-approved Excel extraction template per report type. The approved template's color semantics, geometry, and extraction instructions are settled and must not be redesigned, recolored, or redefined.

Your task is to advance the implementation safely, identify any remaining code-level gaps, and prepare the real-template registration path without inventing or approving template content.

## Mandatory restrictions
1. Do NOT run tests, pytest, scripts, linters, benchmarks, the application, migrations, or database operations. The owner runs tests.
2. Do NOT access, modify, or migrate any operational database.
3. Do NOT create, approve, or register a production TemplateVersion or approval record using candidate-only or unverified workbook artifacts.
4. Do NOT invent workbook geometry, coordinates, color rules, headers, semantic mappings, or approval data.
5. Do NOT change the approved shared BANK template policy.
6. Do NOT create separate templates per bank.
7. Do NOT extend this work to non-BANK industries.
8. Do NOT modify protected files:
   - `WORKFLOW_RULES.md`
   - `index.md`
   - `reply.md`
   - `zErrors.md`
   - `temp.md`
   - `STAGE7_MASTER_WORKING_PACKET.md`
   - `database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md`
   - Task 022/023/024 contract and audit documents.
9. Do NOT run Git commands that change branches, commit, push, or modify remote history. Return changed files in their original repository paths. The owner manages GitHub Desktop.
10. Do not ask the owner to repeat settled decisions. Do not produce another broad design proposal.

## Established implementation and test evidence
The current code already implements the BANK industry-scoped template path:
- `TemplateCatalogRepository.create_draft()` creates/reuses an INDUSTRY-scoped BANK root by report type.
- `resolve()` resolves company identity and BANK industry, then selects the shared industry root; it does not fall back to historical COMPANY-scoped roots.
- `TemplateLifecycleService.approve()` validates the shared industry/report/template/version/hash approval scope.
- `canonical_writer.py` validates the same industry-scoped template identity when persisting the canonical report version.
- Adapter and deterministic matcher preserve the template identity through ingestion.

Owner-reported test evidence on 2026-12-07:
- `test_template_catalog_repository.py`: 21 passed.
- Excel Adapter + Template Matching + Canonical Ingestion Integration: 27 passed.
- Template Catalog + Canonical Input + Observation DTO: 46 passed.
- Full project suite: 2287 passed in 51.32s.
The 94 focused tests are included in the full 2287. Do not rerun tests.

Tasks 016 and 033 remain PARTIAL until an exact owner-approved common BANK template is connected and a real workbook is validated through the adapter/writer path.

## Critical newly identified provenance conflict
Repository documentation contains three different SHA-256 values for the Parsian periodic workbook:

1. `database/reports/PARSIAN_PERIODIC_ANNOTATION_MAP_DRAFT.md`
   - SHA-256: `95f94e739632e48ae6552c562ecbf6c3e8182848718d17977f69bc984a6638b0`
   - Describes one worksheet: `Recovered_Sheet1`.

2. `database/reports/parsian_template_candidate_register.json`
   - SHA-256: `55266751a5ae60666ebce05f1ed4ee1c4df94a4f78fa0c764aa4a0dc4325db85`.

3. `database/reports/parsian_template_candidate_audit_current.json`
   - SHA-256: `55266751a5ae60666ebce05f1ed4ee1c4df94a4f78fa0c764aa4a0dc4325db85`
   - `status` is `REVIEW_READY`, but `approval_status` is explicitly `CANDIDATE_ONLY_NOT_APPROVED`.

4. `database/reports/template_annotation_audit_parsian_final_output.txt`
   - SHA-256: `69186f1ad2b0e481a3588f2731b7027b0a9d9a543d1ca17fd24fc71d8c5aca06`
   - Describes two worksheets, including `Sheet1` and `Recovered_Sheet1`.

The XLSX source is not present in the repository tree. Do not choose any hash by preference or treat `REVIEW_READY` as owner approval. These differences are a provenance blocker, not permission to redesign the template.

## Work to perform

### A. Read-only source and implementation review
Inspect only the files necessary to understand:
- `src/ingestion/excel/template_repository.py`
- `src/ingestion/excel/template_lifecycle.py`
- `src/ingestion/excel/deterministic_matcher.py`
- Excel adapter implementation
- `src/ingestion/canonical_writer.py`
- template catalog models and approval resolution code
- existing template annotation/audit scripts (inspect source only; do not execute)
- relevant tests, especially cross-bank resolution, approval fail-closed behavior, adapter/matcher integration, and writer persistence.
- current candidate JSON/register and Parsian audit documents.

Do not dump or copy large files unnecessarily. Follow actual call paths and report exact file/function/line references.

### B. Find the real registration path
Determine exactly how a verified, owner-approved template definition is supposed to enter the system:
- Is there already a supported builder/importer/serializer?
- What input object/schema does `create_draft()` require?
- How are worksheet definitions, table nodes, header bindings, header cells, extraction ranges, partitions, and column slots supplied?
- How is the source workbook SHA verified and carried into the template version?
- How does the lifecycle approval record get created and validated?
- Is there an existing safe way to preview/validate a definition before persistence?
- Which steps are currently missing between a reviewed annotation map and `create_draft()`?

Do not assume that a script or report is a production registration tool. Trace the code.

### C. Review safety and completeness of the registration pipeline
Identify any actual implementation gaps that can be fixed without the real workbook or approval:
- Missing validation of input definition fields.
- Incomplete structural hash or source hash verification.
- Loss of workbook/worksheet identity between annotation, definition, catalog, adapter, and writer.
- Missing deterministic validation before persistence.
- Weak fail-closed handling of duplicate/ambiguous workbook structures.
- Inconsistent approval scope or missing binding checks.
- Accidental ability to use candidate-only data as approved production data.
- Incomplete diagnostics that make a precise mismatch difficult to report.

Only fix a gap if it is demonstrably real in current code and can be addressed without guessing workbook content or changing settled policy. Avoid speculative abstractions and unnecessary refactoring.

### D. Provenance reconciliation
Review the four artifacts and determine:
- Whether their differing hashes correspond to distinct recorded workbook revisions or a documentation inconsistency.
- Whether the two-worksheet versus one-worksheet difference can be explained by the artifacts themselves.
- Whether any file records a reliable relationship between the three hashes.
- Whether the current candidate audit validates the same source revision as its candidate register.
- Whether any artifact is explicitly owner-approved.

Do not claim to identify the current workbook revision because the source XLSX is absent. If the repository cannot establish the relationship, report that limitation precisely.

### E. Prepare a safe registration handoff
If a real registration/import path already exists, document its exact input contract and sequence for the owner, without creating a production template.

If no safe registration path exists, propose the smallest implementation needed, but do not implement a speculative importer without knowing the actual approved definition format.

A useful handoff must specify:
- Required source workbook and its SHA-256.
- Required report type.
- Required worksheet identity and structural definition.
- Required approved table/partition/column definitions.
- Required owner approval scope and exact template/version/hash.
- Required validation and real-workbook acceptance evidence.
- Which artifacts must be reconciled or superseded.

Do not ask the owner for information that is already available in the repository.

### F. Regression test review (inspection only)
Inspect existing tests and report whether they cover:
- Same shared template version resolved by two BANK companies.
- No COMPANY-scoped fallback for BANK.
- Rejection of non-BANK companies.
- Missing or invalid company identity approval.
- Missing or invalid industry/template approval.
- Candidate/draft template cannot be used as approved.
- Source workbook hash mismatch is rejected.
- Structural definition hash mismatch is rejected.
- Workbook/worksheet/table ambiguity fails closed.
- Adapter and writer preserve the exact shared template version identity.
- Failure produces no partial canonical facts.

Do not run or modify tests unless a specific missing test reveals an actual code defect that you can safely fix without executing it. Report any test gap separately from an implementation defect.

## Output requirements
Do not modify `reply.md` or protected documents.

Return a concise but technically precise report containing:

1. **Files inspected** — exact paths.
2. **Registration path** — actual functions and call sequence, or explicit statement that no supported path exists.
3. **Confirmed defects** — only reproducible from source inspection, with exact file/function/line and minimal fix.
4. **Changes made** — exact paths and rationale; no speculative refactors.
5. **Provenance findings** — compare all four artifacts and hashes; do not choose a source revision.
6. **Test coverage gaps** — distinguish missing tests from code defects; tests were not run.
7. **Owner handoff** — the exact minimum evidence/input needed to proceed with real template registration.
8. **Unchanged boundaries** — explicitly confirm no tests/scripts/migrations/database operations were run, no operational DB was accessed, and no template geometry/color/policy was changed.

If no safe code change is justified, do not manufacture one. A rigorous read-only result with an exact next-step handoff is acceptable.

Do not mark Tasks 016 or 033 DONE. Do not change project dashboard percentages or task status.