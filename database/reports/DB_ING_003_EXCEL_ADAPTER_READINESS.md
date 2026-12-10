# DB-ING-003 â€” Excel adapter readiness increment

**Task:** 016  
**Status:** PARTIAL  
**Date:** 2026-11-20

## Scope and architecture

Added `src/ingestion/excel/adapter.py` as a narrow orchestration boundary over the existing Reader, `TemplateVersion`/`match_template`, candidate builder, and canonical admission functions. It introduces no competing observation or candidate DTO and performs no persistence, transaction, commit, archive, or logging operation.

The caller supplies an XLSX bytes/path source, an explicit versioned template, a complete coordinate-to-`CanonicalInputSpec` mapping for observed cells in template-owned extraction ranges, optional coordinate-bound ZERO_FALLBACK rules, optional expected artifact hash, and optionally an explicit revision context. The adapter:

1. Reads using `read_excel_source()` and returns reader contract/read failures as stable code-only diagnostics.
2. Runs the real deterministic matcher and stops unless it returns exact `MATCHED`; unapproved templates, source/worksheet mismatches, and structural failures cannot proceed.
3. Checks the optional expected source SHA-256 and retains the exact observed fingerprint, worksheet, coordinate, literal-value kind/text and the full `WorkbookObservation` plus match table/header coordinate context in the result.
4. Builds only the caller-selected coordinates. Each observed cell inside an owned extraction range without a selection rejects the complete unit. Selections outside owned ranges, duplicate/invalid coordinates, ambiguous owners, missing approvals, and invalid semantic/temporal specifications also reject the complete unit. There is no semantic inference, fuzzy match, positional metric selection, or silent omission.
5. Uses `build_candidate_submission()` for source values and explicit fallback rules. BLANK, actual reported zero, and approved ZERO_FALLBACK remain distinct; formula/error cells retain the Reader's rejection behavior.
6. Returns candidate submissions without admission by default. It calls `prepare_canonical_batch()` only when `admit=True` and a caller-supplied `RevisionContext` is present. Any builder or admission diagnostic yields an empty submission result, so no partial batch escapes.

Diagnostics are immutable records sorted/deduplicated by code, worksheet, coordinate, and identity. They contain no cell values or financial payloads. The returned `observation` intentionally retains source literals for the caller; the adapter itself does not log them.

## API and stable diagnostic families

Public entry point: `adapt_excel_source(...) -> ExcelAdapterResult`. Results retain the observation, match result, complete submissions (only on full success), optional non-executable admission plan, deterministic diagnostics, and an `accepted` flag.

Adapter-level codes include source/template/selection input failures; expected or matcher source-hash mismatch; coordinate and ownership ambiguity; `IN_SCOPE_SELECTION_MISSING`; `SELECTION_OUTSIDE_OWNED_RANGE`; missing fallback/OTHER approval association; `CANDIDATES_EMPTY`; `REVISION_CONTEXT_REQUIRED`; and `CANDIDATE_BUILD_INPUT_INVALID`. Reader and matcher codes are passed through as codes and coordinates. Existing `CandidateValidationError` and `AdmissionRejected` codes are preserved. Diagnostics never include source text or numeric values.

## Synthetic coverage and owner commands

Added `src/tests/test_excel_adapter.py` for valid read â†’ approved match â†’ explicit candidate build; optional admission; unapproved template; worksheet and expected-source-hash mismatch; missing/ambiguous semantics and temporal selection; exact source/template/worksheet/coordinate/header provenance; formula rejection; blank without fallback; approved ZERO_FALLBACK; actual zero; unknown in-scope data; whole-unit rejection; and deterministic diagnostic ordering.

Tests were **not run**, as PROMPT.md assigns them to the owner. Adapter/regression command for owner execution:

```powershell
.\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_task016_20261120 src/tests/test_excel_adapter.py src/tests/test_excel_canonical_input.py src/tests/test_excel_template_matching.py src/tests/test_canonical_ingestion_admission.py
```

Separate prior owner acceptance recorded for the Task 014/015 focused suite (it does not cover this new adapter):

```powershell
.\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_task015_20261120 src/tests/test_canonical_ingestion_admission.py src/tests/test_excel_canonical_input.py
```

Owner-reported result: **36 passed in 1.61s**. This is owner-run evidence for the existing Task 014/015 boundaries, not a test run by the agent and not adapter acceptance.

## Limitations and remaining work

No approved production company template, authenticated real semantic mapping catalog, authoritative temporal mapping set, or representative real-workbook end-to-end validation is available. The tests use synthetic in-memory XLSX fixtures and do not establish Parsian or other company-template correctness. Task 015 still lacks an approved compatible physical schema and a production writer implementing DB-DES-005 atomicity. No production ingestion is authorized or connected by this adapter.

Task 014 remains **PARTIAL** (locale parser and authoritative production approval/template resolution remain open). Task 015 remains **PARTIAL** (physical schema/model alignment and atomic writer remain open). Task 016 is **PARTIAL**: the reusable orchestration boundary and synthetic tests are added, while approved production templates/mappings and real workbook validation remain outstanding.

## Exact files changed for this Task 016 increment

- `src/ingestion/excel/adapter.py`
- `src/tests/test_excel_adapter.py`
- `database/reports/DB_ING_003_EXCEL_ADAPTER_READINESS.md`
- `database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md`
- `reply.md`

No Reader, Matcher, Candidate, Admission, ORM, schema, migration, database, workbook, or `WORKFLOW_RULES.md` changes were made for Task 016.

## PROMPT 3 follow-up review â€” 2026-12-02 (superseded by PROMPT 4 below)

The existing Excel Reader, deterministic matcher, candidate builder, admission boundary, adapter, and canonical writer were reviewed as one pipeline. The adapter currently receives `TemplateVersion` directly from its caller. That runtime type has no company or report-type association, and source search found no active-template resolver/catalog. `src/ui` contains only the share-history UI; no application shell/navigation or template-management workflow was found.

DB-DES-008 proposes the relational template catalog and lifecycle but marks itself PROPOSED and does not authorize ORM/migration/runtime implementation. The implementation gap is therefore recorded without inventing a storage or approval policy. The Parsian candidate register is explicitly `CANDIDATE_ONLY_NOT_APPROVED`; existing design and review documents leave full bounds/partition approval and independent-period drift validation open. The agent reviewed these reports/registers but did not directly inspect an XLSX workbook or create a production template/mapping.

Task 016 remains **PARTIAL**. Existing owner-reported test results remain as previously recorded; no tests were run for this review. No code, schema, ORM, migration, workbook, or database was changed.

## PROMPT 4 implementation â€” scoped active-template resolution â€” 2026-12-03

The adapter no longer accepts a bare `TemplateVersion`. Its public entry point now requires a `TemplateCatalogVersion` snapshot and explicit company and report-type identities. It resolves exactly one APPROVED version in that scope before matching, rejects missing/inactive/ambiguous/incompatible catalog states with stable diagnostic codes, and checks every `CanonicalInputSpec` company/report identity against the requested scope. Any mismatch rejects the entire adapter result. `canonical_writer.ingest_excel_source` forwards the same catalog/scope contract and continues to perform its separate database-backed approval validation inside its existing transaction workflow.

The pure resolver in `src/ingestion/excel/template_catalog.py` represents immutable version records with DRAFT, APPROVED and RETIRED states, explicit approval references, unique version identity and an explicit connected supersession chain. A DRAFT cannot be matcher-approved; an APPROVED entry requires matcher approval and an approval reference. This in-memory snapshot does not authenticate that reference or persist lifecycle state; the canonical writer's database approval check remains a separate control.

Focused synthetic regression definitions were added/updated in `src/tests/test_excel_template_catalog.py`, `src/tests/test_excel_adapter.py`, and `src/tests/test_canonical_writer.py`. They cover exact scope resolution, inactive/ambiguous/incompatible states, malformed history, cross-scope semantic selections and writer integration. Tests were not run, as required by PROMPT 4.

Task 016 remains **PARTIAL**. Persistent ORM/schema and management UI depend on unresolved DB-DES-008 choices: report-type catalog/FK target, canonical report-version linkage to a template version, and application shell/lifecycle operator for the UI. The current canonical financial adapter remains XLSX-only; the repository's CSV path covers market OHLC and does not define a financial CSV row, period and provenance contract. No format contract was invented. No approved production template, semantic catalog or representative end-to-end workbook evidence is available, and no production readiness is claimed. Parsian remains `CANDIDATE_ONLY_NOT_APPROVED`.

Files changed for the PROMPT 4 implementation: `src/ingestion/excel/template_catalog.py`, `src/ingestion/excel/adapter.py`, `src/ingestion/canonical_writer.py`, `src/tests/test_excel_template_catalog.py`, `src/tests/test_excel_adapter.py`, and `src/tests/test_canonical_writer.py`, plus this report, DB-ING-006, DB-DES-008 and the Master Packet. No database, migration, workbook, UI, or Git operation was performed.

## PROMPT 5 persistent repository connection — 2026-12-03

The adapter now resolves through `TemplateCatalogRepository` bound to the same SQLAlchemy session supplied for the request. The repository loads only the requested BANK company and controlled report type, validates the stored structural hash, materializes matcher definitions from normalized rows, and delegates lifecycle-chain checks to the pure resolver. `TemplateLifecycleService` supports explicit approve/retire transitions and requires an existing, scope-matching `CanonicalApproval`; it does not mint approvals or authenticate the actor string.

`ingest_excel_source` uses this repository and passes the resolved `template_version_id` into the writer. The writer requires an APPROVED catalog row whose company/report/template/version/hash exactly match the extracted plan, then persists the FK on `CanonicalReportVersion`. Historical canonical versions remain NULL because their exact template row cannot be inferred safely. Existing tests were not executed; owner-run acceptance remains required. Task 016 remains PARTIAL pending persistent-flow acceptance, production semantic mappings, and UI/auth integration. Parsian remains `CANDIDATE_ONLY_NOT_APPROVED`.

## Shared BANK Template scope correction — 2026-12-07

The implementation described in PROMPT 5 is persistent but still resolves `CompanyTableTemplate` by `(company_id, report_type_id)`. That is not compliant with the owner's binding clarification that one common BANK template is reused across all banks and no per-bank Template is created.

The next implementation increment must move active BANK Template resolution/approval to industry scope `(industry_code='BANK', report_type_id)`, reuse one exact approved `template_version_id` for multiple BANK companies, preserve company identity separately in the financial report/facts, and keep non-BANK companies rejected. The ORM/migration strategy must preserve historical company-scoped catalog records and report-version foreign keys; no live migration is authorized.

The current adapter, persistent repository, lifecycle service, and Writer integration are meaningful implementation components, but Task 016 remains PARTIAL until the shared-scope path and its owner-run regression are complete. The approved BANK extraction template, its geometry, colors, and instructions are settled and must not be re-audited or re-approved. Task 033 remains PARTIAL only for technical integration of deterministic matching against that shared approved template, owner-run regression, and recording any exact workbook incompatibility (bank, report type, workbook/sheet, cell/range, conflict). Do not create per-bank templates or infer that a mismatch authorizes changing the shared template.

## Shared BANK scope implementation status — 2026-12-07

The industry-scoped BANK catalog path is now implemented in the current codebase:

- TemplateCatalogRepository.create_draft() creates/reuses an INDUSTRY root for industry_code='BANK' and the controlled report type; it does not create a per-bank template.
- TemplateCatalogRepository.resolve() first resolves the incoming company's active identity and BANK industry, then selects the industry-scoped catalog root. Legacy COMPANY-scoped rows are preserved but are not used as a fallback.
- TemplateLifecycleService.approve() validates the BANK industry binding and scopes the template approval to industry, report type, template identity, version, and structural hash.
- canonical_writer.py validates the same industry-scoped template identity when persisting a canonical report version.

A focused regression was added to src/tests/test_template_catalog_repository.py to prove that two distinct BANK company identities resolve to the same approved template_version_id. This newly added test has not yet been owner-run.

The owner-reported full-suite result of 2285 passed predates this additional regression test. It remains valid evidence for the code state tested at that time, but is not evidence that the new test passed.

Remaining blockers are not the shared-scope architecture: the actual owner-approved BANK workbook/template definition and its approval record must be registered, then real workbook ingestion must be validated through the adapter and writer. No workbook was available in the repository during this increment; no template was fabricated, no database or migration was executed, and no test was run by the assistant. Task 016 and Task 033 therefore remain PARTIAL.


## Owner-run BANK shared-template regression acceptance — 2026-12-07

The owner has now run the previously outstanding tests against the current code:

- `src/tests/test_template_catalog_repository.py`: **21 passed in 7.56s**.
- `src/tests/test_excel_adapter.py src/tests/test_excel_template_matching.py src/tests/test_excel_canonical_ingestion_integration.py`: **27 passed in 2.01s**.
- `src/tests/test_excel_template_catalog.py src/tests/test_excel_canonical_input.py src/tests/test_excel_observation_dto.py`: **46 passed in 1.23s**.
- Full project suite: **2287 passed in 51.32s**.

The focused groups total 94 passing tests; they are included in the full-suite result and must not be added to it as separate tests. This owner-run evidence validates the current automated regression suite for the shared BANK repository, adapter, matcher, catalog, DTO, and canonical-ingestion paths, including the cross-bank shared-version and missing-company-approval cases.

This does not establish production workbook acceptance: the actual owner-approved BANK workbook/template definition and its approval record still need to be registered/connected, followed by validation of a real workbook through the adapter and writer. No migration or operational database action was performed or authorized. Tasks 016 and 033 remain PARTIAL until that production-template connection and real-workbook validation are evidenced.


## Provenance gate — conflicting Parsian workbook fingerprints (2026-12-07)

A read-only repository review found that the existing Parsian candidate artifacts do not identify one consistent source workbook revision:

- `database/reports/PARSIAN_PERIODIC_ANNOTATION_MAP_DRAFT.md` records source SHA-256 `95f94e739632e48ae6552c562ecbf6c3e8182848718d17977f69bc984a6638b0` and describes one worksheet, `Recovered_Sheet1`.
- `database/reports/parsian_template_candidate_register.json` records source SHA-256 `55266751a5ae60666ebce05f1ed4ee1c4df94a4f78fa0c764aa4a0dc4325db85`.
- `database/reports/parsian_template_candidate_audit_current.json` also records `55266751a5ae60666ebce05f1ed4ee1c4df94a4f78fa0c764aa4a0dc4325db85` and status `REVIEW_READY`, but explicitly retains `CANDIDATE_ONLY_NOT_APPROVED`.
- `database/reports/template_annotation_audit_parsian_final_output.txt` records workbook SHA-256 `69186f1ad2b0e481a3588f2731b7027b0a9d9a543d1ca17fd24fc71d8c5aca06` and describes two worksheets, including `Sheet1` and `Recovered_Sheet1`.

These are materially different fingerprints and workbook observations. The candidate audit's `REVIEW_READY` status means only that its own candidate-register structural checks passed against the workbook revision identified by that audit; it is not owner approval, production-template approval, or proof that the other artifacts refer to the same workbook. The annotation map and register both remain provisional/candidate-only.

The XLSX source itself is not present in the repository tree. Consequently, no current source workbook can be independently fingerprinted or reconciled from repository contents. Do not create a production `TemplateVersion`, approval record, or importer output from these artifacts, and do not select one hash by preference. The approved shared BANK template policy remains unchanged.

**Next acceptance prerequisite:** obtain the exact owner-approved BANK workbook revision used as the common template, fingerprint that file, then reconcile or supersede the stale candidate artifacts against that exact source. Only after the workbook identity and its approved geometry are established should the definition be registered and exercised through the real adapter/writer path. No workbook was modified, no script/test/migration was run, and no operational database was accessed for this review.


## Provenance reconciliation update — workbook now present (2026-12-07)

The prior statement that the XLSX was absent is superseded. The current `master` tree contains `excel/parsian_periodic.xlsx` (34,450 bytes; Git blob `df550e399c86d597665e2d0b17255d9254b218a4`). Its independently computed file SHA-256 is `55266751a5ae60666ebce05f1ed4ee1c4df94a4f78fa0c764aa4a0dc4325db85`, which exactly matches both the current candidate register and candidate audit. The XLSX package contains one worksheet part; the candidate register/audit identify it as `Recovered_Sheet1` at ordinal 1.

This resolves the identity of the workbook currently stored in the repository: it is the `552667…` candidate revision. It does not make that candidate an owner-approved production template. The annotation map and `template_annotation_audit_parsian_final_output.txt` both record `95f94e…`, a different historical revision from the current XLSX. The separate `parsian_periodic_report_3.md` records `69186f…` for an earlier two-worksheet package. None of these historical fingerprints should be silently attributed to the current XLSX. Candidate audit remains `REVIEW_READY` with `CANDIDATE_ONLY_NOT_APPROVED`, so production registration/approval is still blocked pending owner confirmation of the exact template geometry and formal approval. Tasks 016 and 033 remain PARTIAL.

No workbook or operational database was modified; no test, script, or migration was run.

## Structural Catalog mapping follow-up — 2026-12-07

The current Parsian candidate's structural inventory has now been mapped against the existing persistent shared-BANK Catalog entities in `database/reports/DB_ING_004_BANK_SHARED_TEMPLATE_STRUCTURAL_CATALOG_MAPPING.md`.

The current audit yields 17 top-level table candidates, 15 child partitions, and 459 uniquely owned gray-positive cells compressed without expansion into 60 contiguous A1 ownership spans. The mapping confirms that the existing industry-scoped BANK Catalog and draft repository can represent the shared root, worksheet, TABLE/SUBTABLE nodes, explicit header bindings, BODY/EXCLUSION ranges, and structurally unclassified column slots.

This is not yet a complete registerable `TemplateVersion`: exact expected header text/header paths are absent from the candidate audit, and the current matcher does not enforce a merged-range fingerprint. The 60 spans are a lossless representation of audited cell ownership, not semantic metric mappings. No DRAFT version was inserted, no approval was created, and no database operation was run. The candidate remains `CANDIDATE_ONLY_NOT_APPROVED`; Tasks 016 and 033 remain PARTIAL.

## Extraction-span persistence clarification — 2026-12-07

The current `TemplateCatalogRepository.create_draft()` persists structural BODY ranges and column slots but does not automatically create `TemplateExtractionSpan` rows. The exact 60 candidate gray-positive spans documented in DB-ING-004 therefore require a separate explicit `add_extraction_span()` phase after draft node IDs exist; that API validates BODY containment, effective column-slot ownership, and overlap. The spans must preserve exact cell ownership and must not be replaced with broader rectangular ranges. No Catalog or operational database write was performed.


## Current workbook extraction and repository follow-up

The read-only current Parsian workbook extraction is recorded in DB-ING-005 and reconciled with the 60-span BANK structural mapping. All 15 subtable header bindings are resolved to `PARENT`: none of the 15 child bounds contains an independent blue header cell. The 89 blank gray-positive cells are covered by the existing approved blank-as-zero rule.

A repository defect was identified before Catalog registration: parent column slots were not generated from inherited children when the parent had no directly owned extraction cells. `create_draft()` now creates parent slots from parent-owned columns plus columns owned by `PARENT` children, and a regression test covers child-only ownership. This patch is **not yet test-verified**. Do not mark readiness or Tasks016/033 complete until owner-run tests pass, the 60 extraction spans are validated against the candidate definition, merged-range matching is addressed or explicitly excluded from the approved contract, semantic mappings are complete, and an independent later-period workbook passes adapter and canonical-writer validation. Candidate remains unapproved; no DB write or approval was performed.


## Structural candidate definition assembled

The exact current Parsian workbook evidence has been assembled into a non-persistent `TemplateVersion`-shaped candidate: `database/reports/parsian_bank_periodic_template_definition_candidate.json`, documented in DB-ING-006. It contains 17 table rules, 15 `PARENT` child rules, 94 non-empty header text anchors and 60 exact extraction spans. This is not a Catalog write or approval; identity labels remain provisional. Semantic mapping and merged-range runtime enforcement remain open, and the inherited-parent-slot code patch still requires owner-run tests. Tasks016/033 remain PARTIAL.

## BANK periodic header dictionary crosswalk

The 17 extracted table titles have now been cross-referenced to the version 1.1 BANK periodic header dictionary. All 17 standard headers resolve; 16 are exact raw-alias matches and T12 matches after trimming the terminal colon. The original workbook title text remains unchanged in the structural matcher candidate. This only resolves the table-title taxonomy; row-level metric and data-column semantic mapping remains open.

## Integrated completion-batch revalidation — 2026-12-10

The current status for Task 016 is **PARTIAL (4/7 criteria)**. The existing XLSX implementation provides scoped shared-BANK template resolution, deterministic matching, explicit semantic/temporal selections, exact Decimal candidate construction, all-or-nothing admission, and persistence through the canonical Writer. Owner-run regression evidence is recorded in §9.105, §9.146, §9.150 and §9.152 of the Master Packet; these results validate code paths, not an approved production template or independent source workbook.

The remaining criteria are not closed by the Parsian candidate: its semantic matrix does not contain approved canonical Metric/Dimension identities, no versioned semantic-mapping catalog/approval layer is implemented, the template is still candidate-only, and the current source workbook cannot serve as independent later-period acceptance. The current suite covers a synthetic XLSX path only. The repository has a market OHLC CSV adapter but no canonical financial CSV schema/reader; no sample financial CSV or owner-approved normalized CSV contract was available, so a format-specific mapping has not been invented.

The master packet's former Task 033 register count (5/8) was stale; owner-run 59-test merged-range evidence (§9.150) and 60-span DRAFT registration evidence (§9.152) support 6/8. This report and DB-ING-006 now reflect that current criterion count. No production template was approved, no DRAFT or approval was inserted, and neither Task is ready to mark DONE.
