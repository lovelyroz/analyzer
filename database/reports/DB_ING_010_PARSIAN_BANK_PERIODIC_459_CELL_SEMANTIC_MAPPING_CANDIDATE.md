# DB-ING-010 — Parsian BANK Periodic 459-Cell Semantic Mapping Candidate

**Status:** Evidence-linked proposal; not approved, not executable, and not a canonical Metric Catalog  
**Date:** 2026-12-07  
**Source Workbook:** `excel/parsian_periodic.xlsx`  
**Source SHA-256:** `55266751a5ae60666ebce05f1ed4ee1c4df94a4f78fa0c764aa4a0dc4325db85`  
**Worksheet:** `Recovered_Sheet1`  
**Machine-readable output:** `database/reports/parsian_bank_periodic_cell_semantic_mapping_candidate.json`  
**Input evidence:** DB-ING-007 JSON and DB-ING-009 row semantic proposal

## 1. Purpose

This artifact expands the DB-ING-009 row-semantic proposal into one record for each of the 459 currently owned gray cells. Each record preserves the original value, coordinate, owner, row-axis path and column-header path, and adds conservative classifications for measure kind/unit, row role, temporal role/period and value role.

The output is a mapping *candidate*. It does not create canonical Metric IDs, approve the Template, register a TemplateVersion, or authorize ingestion. All unresolved or candidate classifications must remain blocked from executable mapping until supported by a reviewed semantic decision.

## 2. Coverage and classification counts

| Dimension | Count |
|---|---:|
| Source gray-owned cells represented | 459 |
| Raw blank cells preserved | 89 |
| Measure kind/unit MAPPED | 231 |
| Measure kind/unit CANDIDATE | 228 |
| Measure kind/unit UNCLASSIFIED | 0 |
| Row role MAPPED | 246 |
| Row role CANDIDATE | 213 |
| Temporal role/period MAPPED | 348 |
| Temporal role/period CANDIDATE | 9 |
| Temporal role/period UNCLASSIFIED | 102 |
| Fully classified across measure + row + temporal dimensions | 227 |
| Candidate/unclassified across at least one dimension | 232 |
| Canonical Metric IDs assigned | 0 |

These counts describe evidence classification, not ingestion readiness. A cell may have an explicitly known unit but still lack a complete row or temporal mapping.

## 3. Table coverage

| Table | Cells | Fully classified | Candidate / unresolved |
|---|---:|---:|---:|
| T01 | 56 | 1 | 55 |
| T02 | 12 | 0 | 12 |
| T03 | 70 | 0 | 70 |
| T04 | 143 | 143 | 0 |
| T05 | 66 | 1 | 65 |
| T06 | 48 | 48 | 0 |
| T07 | 7 | 7 | 0 |
| T08 | 4 | 4 | 0 |
| T09 | 6 | 6 | 0 |
| T10 | 18 | 0 | 18 |
| T11 | 3 | 0 | 3 |
| T12 | 12 | 12 | 0 |
| T13 | 3 | 0 | 3 |
| T14 | 2 | 0 | 2 |
| T15 | 1 | 0 | 1 |
| T16 | 3 | 0 | 3 |
| T17 | 5 | 5 | 0 |
| **Total** | **459** | **227** | **232** |

"Fully classified" means only that the candidate contains a non-ambiguous value-kind/unit, row-role and temporal classification under the stated rules. It does not mean that the cell has a canonical metric mapping or has passed business approval.

## 4. Important semantic rules represented

1. **BANK periodic only.** Monthly report taxonomy is not applied.
2. **Monetary unit:** million Rial when a cell is classified as a monetary amount under the workbook's explicit notes and the settled project convention.
3. **EPS:** Rial per share, not scaled by one million.
4. **Rates, ratios and percentages:** kept separate from monetary amounts.
5. **Balances:** T03/T06/T07/T08 use explicit date/balance context for INSTANT candidates.
6. **Flows:** period-ended income/expense/cash-flow tables use DURATION only when the header explicitly supports it.
7. **T04:** all 143 owned cells now have explicit evidence-backed row, column and temporal roles. Rows 153–164 are six-month movements; row 155 is a comprehensive-income subtotal; row 165 is the closing balance at 1403/06/31. Columns B–K identify equity components and L is the total. All are million-Rial monetary measures. Blank source cells remain preserved and are not overwritten.
8. **Comparatives:** explicit restated comparative periods remain distinct observations and are not collapsed into current-period facts.
9. **T17 horizontal layout:** A404:E404 are the five field labels; A405:E405 are their values. A405 is not propagated as a row label for B405:E405. A405:D405 are monetary amounts in million Rial; E405 is a proposed payout percentage. This is a semantic override over the raw DB-ING-007 row-axis artifact, which remains unchanged.
10. **Blanks:** all 89 raw blanks remain explicitly preserved. The settled blank-to-zero rule is applied only by the approved extraction stage; raw evidence is not overwritten.
11. **No double counting:** totals/subtotals and likely summary/detail relationships remain distinct source observations; no automatic aggregation or merging is introduced.
12. **No inferred metrics:** no canonical Metric IDs are assigned.

## 5. Main remaining blockers

- T01/T02/T03/T05 column-to-period and audited/restated interpretation needs full column-path review, including columns that are outside the gray extraction ownership.
- T04 current-period matrix mapping is complete for its 143/143 owned cells. Historical opening/restatement rows are outside the current gray-owned extraction set; this does not claim those historical rows have been mapped.
- T06: all 48 cells are mapped to the four explicit aging buckets at the 1403/06/31 reporting date. The specific-provision coefficient row is percent; other rows are million-Rial amount measures.
- T07: all seven cells are classified as deposit balances at 1403/06/31; totals are not additive with deposit components.
- T08: all four cells are classified as off-balance-sheet commitment/managed-funds observations at 1403/06/31; they are not reclassified as on-balance-sheet assets or liabilities.
- T09: all six cells are classified as six-month values with explicit amount/rate/ratio distinctions.
- T12: all twelve cells are mapped to investee entity rows and explicit ownership percentage, investment cost and investment-income columns. Entity names remain dimensions, not Metrics.
- T06 needs explicit mapping of facility categories, Rial/FX, gross/net/deductions, collateral, provision base, rate and provision amount.
- T07 needs exact separation of deposit balance and average-rate/narrative fields.
- T08 needs confirmation of the exact nature and obligor of off-balance-sheet commitments.
- T09/T10/T11/T12 need per-column measure and period binding; T12 entity names are dimensions, not metrics.
- T13–T16 have date context, but the current header path does not always independently prove duration versus instant.
- T17 has been resolved at the field/value-layout level for the five owned cells; no broader dividend Metric Catalog is inferred.
- The 368 non-empty outside-bounds observations remain context only; they are not added to extraction ownership.
- The 101 merged ranges remain outside the current matcher fingerprint decision.
- A later-period independently authenticated BANK workbook remains necessary for drift and adapter acceptance.

## 6. Acceptance decision

DB-ING-010 establishes a reproducible, evidence-linked **459-cell semantic candidate** and corrects the T17 horizontal field/value interpretation. It is not a completed canonical Metric/Dimension mapping and must not be consumed as an executable ingestion mapping.

The next safe step is a focused semantic review of the unresolved high-impact groups (T04, T06, T07, T08, T12 and comparative/time-role handling), followed by targeted code integration only for fully approved mappings. Keep Task 007 and Task 008 PARTIAL. Keep Task 016 and Task 033 PARTIAL until the separate adapter/catalog/approval/later-period gates are met.

## 7. Sources

- `excel/parsian_periodic.xlsx` — SHA-256 above.
- `database/reports/parsian_current_workbook_row_axis_and_unit_extraction.json` — immutable raw extraction evidence.
- `database/reports/DB_ING_007_PARSIAN_CURRENT_WORKBOOK_ROW_AXIS_AND_UNIT_EXTRACTION.md`.
- `database/reports/DB_ING_009_PARSIAN_CURRENT_WORKBOOK_ROW_SEMANTIC_MAPPING_PROPOSAL.md`.
- `database/reports/parsian_bank_periodic_cell_semantic_mapping_candidate.json` — 459-cell machine-readable proposal.
- `database/reports/DB_ING_004_BANK_SHARED_TEMPLATE_STRUCTURAL_CATALOG_MAPPING.md`.
