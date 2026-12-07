# DB-ING-007 ? Parsian Current Workbook Row-Axis and Unit Extraction

**Status:** Read-only evidence package; semantic mapping is not complete.

- Workbook SHA-256: `55266751a5ae60666ebce05f1ed4ee1c4df94a4f78fa0c764aa4a0dc4325db85`; size: 34,450 bytes.
- Worksheet: `Recovered_Sheet1`, ordinal 1, used range `A1:L411`.
- Coverage: 17 tables, 15 partitions, 218 row labels (178 yellow), 49 unit/measure note cells.
- Gray cells: 459 linked to row/header evidence; 89 blank raw cells preserved.
- Outside-bounds nonempty cells preserved: 368; unresolved findings: 4.

The workbook was read with openpyxl and never saved. Every nonempty cell in the 17 table bounds is included with its coordinate, raw value, formula/type, number format, fill/style and merged-range relation. Each owned gray cell links to the literal row axis and column header path. Unit hints use workbook text and the settled project convention; numeric magnitude is not used.

The approved interpretation of gray blank as zero remains downstream; the raw cell evidence remains blank. Historical DB-DES-015/016 proof values were not reused. Candidate status is preserved, Tasks 016 and 033 remain PARTIAL, and no canonical metric IDs are assigned.

Complete cell-level records: `database/reports/parsian_current_workbook_row_axis_and_unit_extraction.json`.

## Per-table coverage

| Table | Nonempty cells | Row labels | Gray-owned cells |
|---|---:|---:|---:|
| T01 | 122 | 31 | 56 |
| T02 | 32 | 7 | 12 |
| T03 | 116 | 39 | 70 |
| T04 | 241 | 35 | 143 |
| T05 | 142 | 36 | 66 |
| T06 | 123 | 14 | 48 |
| T07 | 26 | 8 | 7 |
| T08 | 10 | 4 | 4 |
| T09 | 21 | 6 | 6 |
| T10 | 77 | 19 | 18 |
| T11 | 12 | 3 | 3 |
| T12 | 42 | 4 | 12 |
| T13 | 14 | 5 | 3 |
| T14 | 9 | 2 | 2 |
| T15 | 6 | 1 | 1 |
| T16 | 12 | 3 | 3 |
| T17 | 10 | 1 | 5 |

## Open questions

- Missing row/header path links: 0; all coordinates are listed in JSON.
- Ambiguous totals, repeated metrics, row roles and units remain explicit unresolved findings.
- Cells outside the table bounds are retained separately so side material and percentage-change columns are visible without being treated as owned table facts.
