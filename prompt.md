## Task: DB-ING-007 — Read-only extraction of Parsian BANK periodic row labels and units

Work only in repository `lovelyroz/analyzer`.

### Objective
Create a cell-level evidence package from the current Parsian periodic workbook so the next stage can map row labels, row hierarchy, units and temporal meaning to the approved BANK periodic metric framework.

### Mandatory source identity
- Workbook: `excel/parsian_periodic.xlsx`
- Required SHA-256: `55266751a5ae60666ebce05f1ed4ee1c4df94a4f78fa0c764aa4a0dc4325db85`
- Worksheet: `Recovered_Sheet1`
- Read the workbook without saving or modifying it. Stop if the SHA-256 differs.

### Read these inputs
1. `excel/parsian_periodic.xlsx`
2. `database/reports/parsian_current_workbook_cell_extraction.json`
3. `database/reports/parsian_bank_periodic_template_definition_candidate.json`
4. `database/reports/DB_ING_006_PARSIAN_BANK_PERIODIC_TEMPLATE_DEFINITION.md`
5. `database/dictionaries/header_dictionary.json`
6. `database/reports/BANK_PERIODIC_METRIC_DIMENSION_MAPPING_PROPOSAL.md`
7. `database/reports/DB-STD-002_BANK_quarterly_SAMPLE_REVIEW.md`
8. `database/reports/DB_DES_015_PARSIAN_T03_TOTAL_ASSETS_MAPPING_PROOF.md`
9. `database/reports/DB_DES_016_PARSIAN_T01_INCOME_STATEMENT_MAPPING_PROOF.md`

The two DB-DES proofs are historical design references only. Their workbook hashes do not match the current workbook. Do not reuse their old cell values as current evidence.

### Required extraction
For all 17 tables and their 15 partitions:

1. Extract every non-empty cell in the table bounds, preserving:
   - exact coordinate and raw value;
   - formula and data type;
   - number format;
   - fill/style evidence sufficient to identify the established color role;
   - merged-range relationship, if applicable.
2. Extract all row-description cells, especially yellow row-description cells, and all green subtable markers.
3. Preserve row order and construct literal row-axis paths:
   - parent table title;
   - green partition marker, if present;
   - row-description text;
   - sub-row or indented label, if evidence supports one.
4. Link every one of the 459 gray-positive owned cells to its exact row-label path and column header path.
5. Include the 89 blank gray-positive cells. Preserve them as blank source cells; do not replace their raw values with zero in the evidence artifact. The already-approved interpretation rule remains gray blank = zero.
6. Extract all unit declarations and notes on the worksheet, including notes outside table bounds. Record exact text and coordinates.
7. Distinguish monetary amounts, EPS/share amounts, percentages, rates, counts, dates and non-monetary quantities only when the workbook provides evidence. Do not infer a unit from a number's magnitude.
8. Preserve all exact text. Do not normalize Persian spelling, punctuation, spacing or digits in the raw evidence fields.
9. Record ambiguous labels, merged-label inheritance, totals/subtotals, duplicate presentation of metrics and missing unit evidence as explicit unresolved findings.

### Important project decisions
- Scope is BANK periodic only.
- All banks use the single shared approved BANK extraction template; do not design per-bank templates.
- The 17 standard periodic headers are table identities, not 17 metrics.
- Monetary values in BANK reports use the already-settled million-Rial convention. Do not reopen or ask about this decision. Still record any explicit workbook unit note and preserve exceptions such as EPS in Rial or percentage/rate fields.
- Do not apply the six monthly-report taxonomy groups to periodic reports.
- Do not assign canonical metric IDs or finalize semantic mappings in this extraction task. Produce evidence only.
- Preserve the current candidate status. Tasks 016 and 033 remain PARTIAL.

### Output files
Create exactly these new files:
1. `database/reports/DB_ING_007_PARSIAN_CURRENT_WORKBOOK_ROW_AXIS_AND_UNIT_EXTRACTION.md`
2. `database/reports/parsian_current_workbook_row_axis_and_unit_extraction.json`

The JSON must be valid UTF-8 JSON and include the source SHA-256, worksheet identity, all extracted records, and unresolved findings. The Markdown must summarize coverage and point to the JSON.

### Strict prohibitions
- Do not edit or save the XLSX.
- Do not modify the existing candidate JSON, DB-ING-005, DB-ING-006, dictionary, mapping proposal or any existing contract.
- Do not run the old annotation audit script.
- Do not run tests, application code, migrations, database operations or ingestion.
- Do not commit or push.
- Do not modify `reply.md`, `zErrors.md`, the master working packet or protected project documents.

Return the two output files at the exact paths above and provide a concise completion summary, including the number of row labels, unit notes, linked gray cells and unresolved cases. Do not claim semantic mapping is complete.