# PROMPT 3 — BANK Excel Template and Canonical Ingestion Completion

Repository: `lovelyroz/analyzer`

## Tasks
Execute these related tasks as one implementation package:

- Task 014 — DB-ING-001: DTO boundary and period allocation
- Task 015 — DB-ING-002: Canonical persistence admission
- Task 016 — DB-ING-003: Excel ingestion readiness
- Task 033 — DB-ING-006: Company-specific Excel table-layout template
- Relevant BANK-specific portions of DB-TEST-002 and DB-TEST-003

Read the current Master Packet and the latest DB-DES-006, DB-DES-007, DB-DES-009, DB-AUD-007, DB-AUD-008 and Parsian template reports. Resolve actual paths from the repository.

## Binding decisions

1. Excel `.xlsx` and CSV are the supported V1 input formats. PDF extraction is retired and must not be reintroduced.
2. Excel reader uses the approved openpyxl-based literal-value contract. Formula cells are not accepted. Do not parse, normalize, round or reinterpret values inside the reader.
3. The system uses company-specific, report-type-specific extraction templates selected through the UI. Backend behavior must be driven by the selected approved template, not by a universal company-independent table layout.
4. The user must be able to manage company templates through the UI without code changes.
5. No raw workbook archive or permanent raw-row archive is permitted.
6. Parsian periodic workbook conventions already recorded in the project are binding:
   - red table-name marker;
   - blue header cells;
   - yellow description/row-label cells;
   - gray extractable value cells;
   - black and uncolored cells excluded;
   - green sub-table markers;
   - gray blank numeric cells interpreted according to the approved template rule;
   - ordinary borders must not be confused with the table's outer border.
7. The final Parsian production workbook is one worksheet. Do not rely on the deleted test worksheet or create support for it as a production requirement.
8. The approved 17 periodic Standard Headers and the BANK-specific dictionary control which sections are in scope.
9. A report must be admitted as a complete unit. Ambiguity or a material extraction failure cannot result in partial persistence.
10. Period allocation is performed per fact/table/column according to the approved temporal interpretation. Never assign one period to every value in a multi-period workbook merely because it is one file.

## Work to perform

A. Review the existing DTO, reader, detector, matcher, candidate builder, template model and ingestion service. Reuse existing implementations; do not create duplicate readers or parallel template systems.

B. Complete the company-specific template infrastructure:
- template identity and version;
- company and report-type association;
- explicit table bounds and sub-table partitions;
- extraction-cell and exclusion rules;
- header/row/column interpretation;
- temporal mapping;
- template approval/activation lifecycle;
- deterministic matching and rejection on ambiguity;
- template drift detection.

C. Use the Parsian periodic template as the first BANK implementation case. Use only coordinates, boundaries and interpretations that have explicit owner approval or clear recorded evidence. The existing inventory of 17 candidate table bounds and 15 green partitions must not be treated as blanket owner approval if the relevant report explicitly says approval is still pending.

D. Implement the ability to load, validate, select and apply an approved company template without modifying Python code for each new company. The UI must select the company and report type; backend must resolve the correct active template and reject missing, inactive, ambiguous or incompatible templates.

E. Complete the pipeline from Excel Reader through structural extraction, semantic mapping, temporal interpretation, value validation, complete-batch admission and canonical writer. Maintain strict separation between observation, interpretation, admission and persistence.

F. Ensure deterministic behavior:
- identical workbook + identical template version produces identical candidate output;
- changed workbook structure is detected;
- unknown or ambiguous headers do not get fuzzy-mapped;
- unsupported cell types and formulas fail according to the approved reader contract;
- no partial writes occur after a failed admission;
- replay and duplicate handling follow the approved canonical ingestion contract.

G. Add BANK-focused regression tests for the above cases. Do not run the tests.

H. Update implementation reports and Master Packet with completed work and actual remaining blockers.

## Restrictions

- BANK only. Do not build templates or mappings for other industries.
- Do not create a universal template inferred from Parsian.
- Do not invent missing table coordinates, Metric mappings, temporal roles or source identities.
- Do not treat a proposed or provisional mapping as owner-approved.
- Do not alter any actual database or backup.
- Do not run migrations or tests.
- Do not edit `WORKFLOW_RULES.md`, `reply.md`, `zErrors.md` or `temp.md`.
- Do not commit, push or upload files.

## Acceptance criteria

1. One deterministic company-specific template resolution path exists.
2. Parsian periodic template can be represented and validated using explicit approved rules.
3. Unapproved/incomplete template definitions cannot be activated.
4. Excel extraction and canonical admission are connected without bypassing validation.
5. Period allocation is per fact and consistent with BANK YTD rules.
6. Failed admission cannot persist a partial report.
7. No raw workbook or derived analysis output is persisted.
8. BANK-focused regression tests cover the critical paths.

For Tasks 014, 015, 016 and 033, report DONE / PARTIAL / BLOCKED separately. Update the Master Packet only where evidence supports the status change.

Deliver exact changed-file list, implementation summary, remaining owner approvals, and exact PowerShell commands for the owner to run. Never claim test success without owner-provided output.