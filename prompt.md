# Stage 7 — S3-A / OD-01: Direct Analysis of the Owner-Confirmed Parsian Workbook

Repository: `lovelyroz/analyzer`  
Branch: `master`  
Authoritative workbook: `excel/parsian_periodic.xlsx`

## Owner clarification

The owner explicitly confirms that `excel/parsian_periodic.xlsx` is the corrected Parsian workbook and the only available revision.

Treat this exact file as the authoritative available sample. Do not request another workbook or block analysis because its hash differs from a historical review note.

The current repository artifact has SHA-256:

`55266751a5ae60666ebce05f1ed4ee1c4df94a4f78fa0c764aa4a0dc4325db85`

A different hash in an older structural-review document is a historical provenance discrepancy, not an active file-replacement requirement.

## Objective

Directly inspect the owner-confirmed XLSX and determine the strongest EPS semantic and temporal contract that the available evidence supports.

This is an evidence and contract-resolution task. Do not start speculative EPS implementation.

## 1. Inspect the actual workbook

Open the exact workbook using the repository's existing Excel-reading dependencies and inspect the actual retained worksheet, not merely Markdown descriptions or old extracted reports.

At minimum inspect:

- Workbook metadata, sheet names, hidden sheets, merged ranges and relevant defined names.
- `A8:A12`
- `A9`
- `A35:A42`
- `B10:B11`
- `C10:C11`
- `D10:D11`
- `A41`, `B41`, `D41`
- Relevant row/column styles, fills, formulas and number formats.

Verify the workbook hash independently.

Reconcile the direct XLSX contents with:

- `database/reports/DB_DES_016_PARSIAN_T01_INCOME_STATEMENT_MAPPING_PROOF.md`
- `database/reports/PARSIAN_PERIODIC_REPORT_3_STRUCTURAL_REVIEW.md`
- Existing Parsian source/report metadata and ingestion evidence.

Distinguish direct workbook observations from historical report claims.

## 2. Resolve EPS semantics

Determine, with evidence, whether A41 represents:

- Basic EPS or diluted EPS.
- Net profit per share or another per-share measure.
- Consolidated or standalone reporting context, if the workbook/report establishes this.
- Rial per share or another unit/scale.

Pay particular attention to the A35 section heading and the A41 row label. Do not infer diluted EPS merely because the model supports it.

Do not infer attributable-profit basis, weighted-average share methodology, or a specific accounting formula unless the source supports it.

For each conclusion, record the exact cell, label, workbook metadata, or supporting source.

## 3. Resolve period semantics

Inspect B and D headers and all available report context.

Determine:

- Exact reporting-period end date.
- Whether the source explicitly identifies the period as YTD, standalone, annual, or another basis.
- Whether B is unaudited.
- Whether D is a restated comparative and audited.
- Whether the workbook establishes the actual period start date.
- Whether any standalone-quarter or TTM value is actually reported.

Do not manufacture standalone or TTM values from period-end labels alone.

If the basis cannot be proven, retain it as unresolved and specify the exact missing source fact.

## 4. Resolve source and version identity

Inspect all available evidence for:

- Company/report identity.
- Source system or CODAL identifier.
- Publication timestamp.
- Report revision identity.
- Audited/restated status.
- Supersession or correction relationships.

Do not treat an audited/restated header as a complete ReportVersion identity.

Separate facts directly present in the workbook from metadata that is absent.

## 5. Contract decision

Produce a field-level decision table:

`Field | Proposed value | Evidence | Confidence | Status`

Include at least:

- Metric identity
- EPS type
- Profit attribution/consolidation basis
- Per-share unit
- Monetary scale applicability
- Temporal type
- Duration basis
- Period interval
- Audit status
- Restatement status
- Source identity
- ReportVersion/publication identity
- TTM treatment

Classify every field as:

- ESTABLISHED
- STRONGLY SUPPORTED
- UNRESOLVED
- NOT APPLICABLE

Then make an OD-01 decision:

- READY: enough evidence exists to define and implement the bounded EPS contract.
- PARTIALLY READY: some fields are established, but indispensable fields remain unresolved.
- DEFER: no defensible contract can be established.

A partially ready result must still preserve every established field so future work does not repeat the analysis.

## 6. Implementation boundary

If the evidence establishes a safe, bounded contract, propose the exact implementation scope and tests.

Do not implement fields whose semantics remain unresolved.

Do not add fabricated canonical facts, source identities, publication timestamps, TTM calculations, or restatement preferences.

Do not modify migrations or production data.

Do not run pytest on the owner's behalf.

If implementation is justified, provide one consolidated owner verification command.

## 7. Management files

Update only:

- `stage7/STAGE7_MASTER_WORKING_PACKET.md`
- `stage7/STAGE7_WAVE_EXECUTION_PLAN_V1.md`
- `stage7/STAGE7_WAVE_REPORT.md`

Preserve historical wave summaries. Do not recreate deleted management files.

Do not request another workbook. Record the owner confirmation and the exact artifact hash.

## 8. Final deliverable

Return:

1. Direct XLSX inspection results.
2. EPS semantic decisions with cell-level evidence.
3. Period and version findings.
4. Field-level contract decision table.
5. OD-01 readiness decision.
6. Exact implementation scope, if justified.
7. Owner test command, if code changed.
8. Remaining blockers.
9. Files changed and verification evidence.

Do not mark S3-A DONE merely because the workbook was inspected. Closure requires the applicable acceptance evidence and owner verification.