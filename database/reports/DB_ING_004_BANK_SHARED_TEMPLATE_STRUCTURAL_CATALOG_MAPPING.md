# DB-ING-004 — BANK Shared Excel Template: Structural Catalog Mapping

Status: STRUCTURAL CANDIDATE MAPPED — NOT REGISTERED / NOT APPROVED  
Date: 2026-12-07  
Scope: One shared periodic-report template for all BANK companies  
Source workbook: `excel/parsian_periodic.xlsx`  
Source SHA-256: `55266751a5ae60666ebce05f1ed4ee1c4df94a4f78fa0c764aa4a0dc4325db85`  
Candidate register: `database/reports/parsian_template_candidate_register.json`  
Structural audit: `database/reports/parsian_template_candidate_audit_current.json`

## 1. Purpose and boundary

This note maps the currently audited Parsian periodic workbook candidate to the existing persistent BANK Template Catalog model. It does not approve the candidate, create a TemplateVersion, execute a database write, or authorize production ingestion.

The BANK scope remains one common approved template per BANK report type, shared by all banks. No per-bank template variants are introduced.

## 2. Verified source identity and structural inventory

The candidate register and current audit identify the same workbook bytes:

- SHA-256: `55266751a5ae60666ebce05f1ed4ee1c4df94a4f78fa0c764aa4a0dc4325db85`
- Worksheet: `Recovered_Sheet1`, ordinal 1
- Used range: `A1:L411`
- Top-level table candidates: 17
- Child partition candidates: 15
- Gray positive cells: 459
- Compressed ownership spans: 60
- Unowned gray cells: 0
- Duplicate ownership records: 0
- Audit findings: 0

Audit checks report all 7 structural checks as true. These are candidate-audit results, not owner approval or later-period acceptance. The audit's explicit approval state remains `CANDIDATE_ONLY_NOT_APPROVED`.

## 3. Top-level TABLE candidate map

| Node | Observed title | Title cell | Bounds | Header candidate | Observed blue header cells |
|---|---|---|---|---|---|
| T01 | صورت سود و زیان | A8 | A10:D42 | A10:D11 | A10, B10, D10, B11, D11 |
| T02 | صورت سود و زیان جامع | A58 | A60:D68 | A60:D61 | A60, B60, D60, B61, D61 |
| T03 | صورت وضعیت مالی | A77 | A79:C119 | A79:C80 | A79, B79, C79, B80, C80 |
| T04 | صورت تغییرات در حقوق مالکانه | A128 | A130:L165 | A130:L130 | A130, B130, C130, D130, E130, F130, G130, H130, I130, J130, K130, L130 |
| T05 | صورت جریان های نقدی | A174 | A176:D213 | A176:D177 | A176, B176, D176, B177, D177 |
| T06 | مانده تسهیلات اعطایی و ذخیره مطالبات مشکوک الوصول: | A236 | A238:I253 | A238:I239 | A238, C238, E238, G238, I238, B239, D239, F239, H239 |
| T07 | مانده سپرده های دریافتی از مشتریان : | A264 | A266:C275 | A266:C267 | A266, B266, C267 |
| T08 | اقلام زیر خط: | A277 | A279:B283 | A279:B279 | A279, B279 |
| T09 | اطلاعات حق الوکاله و کفایت سرمایه | A300 | A302:C308 | A302:C302 | A302, C302 |
| T10 | درآمد حاصل از تسهيلات اعطايي و سپرده گذاري | A311 | A313:D332 | A313:D313 | A313, D313 |
| T11 | خالص سود (زیان) سرمایه گذاری‌ ها | A334 | A336:C339 | A336:C336 | A336, C336 |
| T12 | وضعیت شرکتهای سرمایه پذیر: | A351 | A353:I358 | A353:I354 | A353, G353, G354, H354, I354 |
| T13 | ساير درآمدها و هزینه های عملياتي: | A359 | A361:C367 | A361:C361 | A361, C361 |
| T14 | خالص ساير درآمدها و هزینه ها: | A374 | A376:C378 | A376:C376 | A376, C376 |
| T15 | هزینه های اداری و عمومی: | A384 | A386:C387 | A386:C386 | A386, C386 |
| T16 | هزینه مالی: | A393 | A395:C398 | A395:C395 | A395, C395 |
| T17 | برنامه شرکت در خصوص تقسیم سود | A403 | A404:E405 | A404:E404 | A404, B404, C404, D404, E404 |

The title strings and coordinates above are source-audit observations. The blue-cell coordinates identify candidate header cells only; their exact cell text has not been transcribed into the persistent matching definition in the current audit artifact.

## 4. SUBTABLE candidate map

| Node | Observed marker text | Marker cell | Bounds | Header policy candidate |
|---|---|---|---|---|
| T01-P01 | عملیات در حال تداوم: | A12 | A12:D31 | PARENT_HEADER_CANDIDATE |
| T01-P02 | عملیات متوقف شده: | A32 | A32:D34 | PARENT_HEADER_CANDIDATE |
| T01-P03 | سود (زیان)پایه هر سهم (ريال) | A35 | A35:D42 | PARENT_HEADER_CANDIDATE |
| T02-P01 | سایر اقلام سود و زیان جامع: | A63 | A63:D68 | PARENT_HEADER_CANDIDATE |
| T03-P01 | دارایی ها | A81 | A81:C94 | PARENT_HEADER_CANDIDATE |
| T03-P02 | حقوق مالکانه | A96 | A96:C107 | PARENT_HEADER_CANDIDATE |
| T03-P03 | بدهی‌ها | A108 | A108:C119 | PARENT_HEADER_CANDIDATE |
| T04-P01 | تغییرات حقوق مالکانه در سال ۱۴۰۳/۰۶/۳۱ | A152 | A152:L165 | PARENT_HEADER_CANDIDATE |
| T05-P01 | جریان­های نقدی حاصل از فعاليت‌هاي عملياتي: | A178 | A178:D181 | PARENT_HEADER_CANDIDATE |
| T05-P02 | فعاليت‌هاي سرمایه‌گذاری | A182 | A182:D190 | PARENT_HEADER_CANDIDATE |
| T05-P03 | فعاليت‌هاي تأمين مالي | A191 | A191:D213 | PARENT_HEADER_CANDIDATE |
| T07-P01 | سپرده های ریالی: | A268 | A268:C275 | PARENT_HEADER_CANDIDATE |
| T10-P01 | درآمد تسهیلات اعطایی: | A314 | A314:D332 | PARENT_HEADER_CANDIDATE |
| T13-P01 | ساير درآمدهاي عملياتي: | A362 | A362:C365 | PARENT_HEADER_CANDIDATE |
| T13-P02 | ساير هزينه هاي عملياتي: | A366 | A366:C367 | PARENT_HEADER_CANDIDATE |

All 15 child candidates currently declare `PARENT_HEADER_CANDIDATE`. The persistent catalog requires an explicit `PARENT` or `INDEPENDENT` binding; this audit supports a candidate mapping to `PARENT`, but it must be checked against the exact workbook header text and cell structure before registration.

## 5. Extraction ownership compression

The audit enumerates 459 individually owned gray-positive cells, each with exactly one owner. Grouping contiguous rows by owner and source column compresses these into 60 deterministic A1 spans. These spans map to `TemplateNodeRange(range_role='BODY')` and then to `TemplateExtractionSpan` only where the runtime's required source-column slots and body bounds are established.

| Owner node | Span count | Contiguous source spans |
|---|---:|---|
| T01-P01 | 2 | B13:B31, D13:D31 |
| T01-P02 | 2 | B33:B34, D33:D34 |
| T01-P03 | 2 | B36:B42, D36:D42 |
| T02 | 2 | B62, D62 |
| T02-P01 | 2 | B64:B68, D64:D68 |
| T03-P01 | 2 | B82:B94, C82:C94 |
| T03-P02 | 2 | B97:B107, C97:C107 |
| T03-P03 | 2 | B109:B119, C109:C119 |
| T04-P01 | 11 | B153:B165, C153:C165, D153:D165, E153:E165, F153:F165, G153:G165, H153:H165, I153:I165, J153:J165, K153:K165, L153:L165 |
| T05-P01 | 2 | B179:B181, D179:D181 |
| T05-P02 | 2 | B183:B190, D183:D190 |
| T05-P03 | 2 | B192:B213, D192:D213 |
| T06 | 8 | C240:C242, C245:C253, E240:E242, E245:E253, G240:G242, G245:G253, I240:I242, I245:I253 |
| T07-P01 | 1 | C269:C275 |
| T08 | 1 | B280:B283 |
| T09 | 1 | C303:C308 |
| T10-P01 | 1 | D315:D332 |
| T11 | 1 | C337:C339 |
| T12 | 3 | G355:G358, H355:H358, I355:I358 |
| T13-P01 | 2 | C363, C365 |
| T13-P02 | 1 | C367 |
| T14 | 1 | C377:C378 |
| T15 | 1 | C387 |
| T16 | 1 | C396:C398 |
| T17 | 5 | A405, B405, C405, D405, E405 |

This compression preserves the audited cell ownership exactly; it does not expand ranges to include non-gray cells. The audit confirms no gray-positive cell is unowned or multiply owned.

## 6. Mapping to the existing persistent Catalog

The existing code path already has the required BANK shared-scope primitives:

- Root catalog: `CompanyTableTemplate(scope_type='INDUSTRY', industry_code='BANK', report_type_id=...)`.
- Version identity: `CompanyTableTemplateVersion`, including source workbook SHA-256 and canonical template-definition SHA-256.
- Worksheet identity: `TemplateWorksheet`; current runtime identity strategy is `NAME_AND_ORDINAL`.
- Parent tables and child partitions: `TemplateLayoutNode(node_kind='TABLE'|'SUBTABLE')`.
- Table title and child marker: `title_cell_coordinate/title_text` and `marker_cell_coordinate/marker_text`.
- Header text fingerprint: `TemplateHeaderCell`, with explicit `TemplateHeaderBinding`.
- Candidate body/exclusion ranges: `TemplateNodeRange`.
- Source-column placeholders: `TemplateColumnSlot`; the draft repository currently creates `UNCLASSIFIED` slots from owned-range columns.
- Exact gray-cell ownership: compressed A1 spans, with runtime extraction spans subsequently validated against BODY ranges and source-column slots.

The repository's `create_draft(..., industry_code='BANK')` path creates an INDUSTRY-scoped BANK root/version and persists the normalized worksheet, nodes, header bindings/cells, ranges and unclassified column slots. It does not require a separate template per company. No call to `create_draft` was executed as part of this work.

## 7. Exact blockers before a registerable definition can be built

The current candidate register/audit pair is not yet a complete deterministic matcher definition:

1. **Header text values are missing.** The audit records blue header coordinates and candidate rectangles, but not the exact text value at each required header coordinate. The matcher requires `header_cells=((coordinate, expected_text), ...)`; storing only coordinates is insufficient for a stable header fingerprint.
2. **Header-level semantics are not fully resolved.** Candidate header rectangles include merged/multi-row areas and blank/non-blue positions. The exact ordered header path and level per source column must be read from the workbook, not inferred from fill color alone.
3. **Merged-range structure is recorded in the audit but is not represented in the current `TemplateVersion` matcher dataclasses.** The runtime matcher presently validates worksheet identity, title text, header text cells, and partition marker text; it does not compare a full merged-range fingerprint. Do not claim merged-cell geometry is runtime-enforced until this contract/code gap is closed.
4. **Later-period worksheet identity/drift remains unvalidated.** Current runtime requires exact worksheet name and ordinal. The single sample's `Recovered_Sheet1` identity is not evidence that future workbooks retain that name/ordinal.
5. **Semantic metric/column mapping remains separate.** Auto-created `UNCLASSIFIED` slots are structural placeholders only. They do not assign metric identities, units, temporal bases, or canonical meanings.
6. **Approval evidence remains absent.** `CANDIDATE_ONLY_NOT_APPROVED` cannot be promoted or used by the adapter. A valid BANK industry/report/template/version/hash-scoped approval is required after owner confirmation.

## 8. Required next implementation sequence

1. Read exact values from the current XLSX for every table title, marker, and required header coordinate; reconcile the result to the source SHA-256 above.
2. Resolve ordered header paths, merged-cell geometry, and explicit header inheritance from workbook evidence. Preserve the audited 459-cell ownership exactly as 60 spans.
3. Build a pure, deterministic candidate-definition builder that emits the existing `TemplateVersion` shape and validates the source fingerprint. It must not write to the database or approve the candidate.
4. Add or update structural matcher support for the explicitly approved structural fingerprint components that are part of the runtime contract, especially merged geometry if retained as a required condition. Do not use annotation colors or borders at runtime.
5. Complete semantic metric/column mapping as a separate controlled stage; keep structurally known slots `UNCLASSIFIED` until their meaning is evidenced.
6. Only after owner approval, register a DRAFT under the shared BANK periodic catalog root, validate its normalized definition hash, and then use the existing approval lifecycle with the exact BANK/report/template/version/hash scope.
7. Validate an independent later-period workbook through the adapter and canonical writer before declaring the template production-accepted.

## 9. Status

- Structural candidate inventory: MAPPED from the current audit.
- Exact extraction ownership: MAPPED (459 cells / 60 contiguous spans).
- Complete deterministic TemplateVersion definition: BLOCKED by missing exact header text/header paths and the merged-range runtime contract gap.
- Catalog connection: existing shared BANK repository/lifecycle path is present; no current workbook definition has been registered in it.
- Semantic mappings: OPEN.
- Real Workbook adapter/writer acceptance: OPEN.
- Owner approval: OPEN.
- Tasks 016 and 033: remain PARTIAL.

No tests, scripts, application, database, migration, or operational ingestion were run or executed for this report.

## 10. Catalog persistence detail — extraction spans are a separate registration step

A further read of the current repository implementation clarifies an important distinction:

- `create_draft()` persists the TABLE/SUBTABLE nodes, BODY/EXCLUSION ranges, header cells/bindings, and generated `UNCLASSIFIED` column slots.
- It does **not** automatically create `TemplateExtractionSpan` rows.
- The repository exposes `add_extraction_span()`; each proposed span is checked against the node's BODY ranges, effective column slot (including inherited parent slots), and overlapping spans in the same or other nodes on the worksheet/version.
- Therefore the 60 compressed gray-positive ownership spans are suitable candidate inputs for a subsequent explicit `add_extraction_span()` phase, after the DRAFT nodes have been persisted and their node IDs resolved. They must not be treated as already persisted merely because their BODY ranges/column slots are present.
- The same 60 spans must retain the exact owner and source column. No broad rectangular BODY range may be substituted for the exact gray-positive spans.

This separates the two layers correctly: BODY ranges define permitted structural regions; extraction spans define exact row/column extraction ownership and are independently validated by the repository.

No Catalog write or operational database action was performed. This is a code-path clarification only.

## 11. Next blocking input

The next technical input is a read-only cell-level extraction from the exact current workbook bytes (`55266751a5ae60666ebce05f1ed4ee1c4df94a4f78fa0c764aa4a0dc4325db85`): literal values at every title cell, marker cell, observed blue header coordinate, all merged ranges, and the exact gray-positive cell coordinates. The existing Candidate Audit already records many of these coordinates, but it does not contain the expected header text values or a complete ordered header path. The extraction must use the existing workbook directly (read-only; no workbook edits) and emit a reproducible JSON/MD artifact tied to the SHA-256. It must not execute the old audit script or infer values from the stale DB-DES-015/016 proofs.

After that evidence is available, the candidate definition can be built deterministically, including the 60 explicit extraction spans. Merged-range enforcement remains a separate schema/matcher-contract decision and must not be silently omitted if owner-approved as a matching invariant.


## 12. Current-workbook cell extraction reconciliation (DB-ING-005)

The read-only extraction artifacts are tied to the exact current workbook SHA-256 `55266751a5ae60666ebce05f1ed4ee1c4df94a4f78fa0c764aa4a0dc4325db85`:

- `database/reports/DB_ING_005_PARSIAN_CURRENT_WORKBOOK_CELL_EXTRACTION.md`
- `database/reports/parsian_current_workbook_cell_extraction.json`

Reconciliation confirms 17 table nodes, 15 partition nodes, 101 merged ranges, 459 gray-positive owned cells and an exact 60-span match against §5. All 459 ownership records match the gray-positive category; no gray-category mismatch was reported. The 89 blank gray-positive cells are located in T04-P01 (85 cells) and T06 (4 cells). They remain governed by the already-approved rule **gray blank = zero**; they are not ownership gaps and require no new policy decision.

The JSON contains exact title/marker/header cell values and ordered literal header evidence per source column. Header interpretation remains a semantic mapping task, not missing source text. Eight column-path records repeat the same merged anchor twice (T01/A, T02/A, T03/A, T05/A, T06/A, T07/A, T12/A and T12/B). Consumers must de-duplicate identical `(coordinate, text, row)` entries before semantic mapping.

### 12.1 Explicit partition header binding

For each of the 15 partition bounds, the extracted audit-blue header-cell list contains **zero blue header cells inside the partition bounds**. Each partition has its own green marker and extraction body but no independent blue header row. The parent table header is therefore the only evidenced header definition for those children. The structural Catalog binding for all 15 children is **`PARENT`**, not `INDEPENDENT`. This confirms the prior `PARENT_HEADER_CANDIDATE` evidence and resolves the structural inheritance question without assigning metric meanings.

### 12.2 Repository defect found before registration

`create_draft()` previously generated parent `TemplateColumnSlot` rows only from the parent table's own `owned_ranges`. However, `add_extraction_span()` validates an inherited child span against the parent's slots. In this workbook, several parent tables have no parent-owned extraction cells while their `PARENT` children own cells. A draft built from this structure would fail when registering valid child extraction spans.

The repository is patched so parent slots include the union of parent-owned columns and columns from every `PARENT` child-owned range. A regression test was added for the case where the parent owns no extraction cells and only an inherited child owns a column. Changes: `src/ingestion/excel/template_repository.py` and `src/tests/test_template_catalog_repository.py`. **Tests have not been run**; owner-run validation is required.

### 12.3 Remaining structural boundary

Exact merged-range geometry (101 ranges) is extracted, but the current `TemplateVersion`/matcher does not include or compare a merged-range fingerprint. It cannot reject a workbook solely because a merged range changed while its text anchors remain unchanged. Do not claim merged geometry is runtime-enforced, and do not add an unapproved schema migration or operational DB change.

Keep semantic slots `UNCLASSIFIED` until column meaning, period, audit/restatement state and unit are mapped from approved BANK semantics. Candidate-only status remains unchanged; no Catalog write or approval has occurred.

## 13. Updated status

- Current XLSX identity and cell extraction: VERIFIED against source SHA.
- Tables/partitions and 60 extraction spans: EXACTLY RECONCILED.
- All 15 child header bindings: `PARENT`.
- Blank gray-positive values: 89, covered by existing blank-as-zero rule.
- Parent-slot repository defect: PATCHED; regression test added, not yet run.
- Merged-range runtime fingerprint: NOT IMPLEMENTED.
- Semantic mapping: OPEN.
- Catalog registration and approval: NOT PERFORMED; candidate only.
- Independent later-period workbook and adapter/canonical-writer acceptance: OPEN.
- Tasks 016 and 033: PARTIAL.


## 14. Non-persistent TemplateVersion-shaped candidate built

A machine-readable structural definition has now been assembled from DB-ING-005's exact workbook cell evidence and the reconciled 60 spans:

- `database/reports/parsian_bank_periodic_template_definition_candidate.json`
- `database/reports/DB_ING_006_PARSIAN_BANK_PERIODIC_TEMPLATE_DEFINITION.md`

The candidate contains 17 TABLE rules, 15 SUBTABLE rules, 94 non-empty literal header text anchors and 60 explicit extraction-span records. Every child is `PARENT`; each table/child's `owned_ranges` is restricted to its exact owned spans. Header text anchors include all non-empty literal cells within each header candidate rectangle (including non-blue text anchors) so the structural text fingerprint does not silently discard visible header context. The artifact also preserves the 101 observed merged ranges as sidecar evidence.

This is a **non-persistent candidate definition**, not a database DRAFT. Its template ID/version labels are provisional. No `create_draft()`, `add_extraction_span()`, approval, or DB operation was executed. The candidate is ready for deterministic definition diagnostics and then a later authorized draft-registration step, subject to the unresolved merged-range contract and semantic mapping.