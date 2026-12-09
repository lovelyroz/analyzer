# DB-ING-006 — Parsian BANK Periodic Template Definition

Status: **STRUCTURAL DEFINITION BUILT / CANDIDATE ONLY / NOT REGISTERED OR APPROVED**

## 1. Source identity

- Workbook: `excel/parsian_periodic.xlsx`
- SHA-256: `55266751a5ae60666ebce05f1ed4ee1c4df94a4f78fa0c764aa4a0dc4325db85`
- Size: 34450 bytes
- Worksheet: `Recovered_Sheet1`, ordinal 1
- Used range: `A1:L411`
- Read-only source extraction: DB-ING-005 and `parsian_current_workbook_cell_extraction.json`

## 2. Candidate definition artifact

The machine-readable candidate is:

`database/reports/parsian_bank_periodic_template_definition_candidate.json`

It contains the current `TemplateVersion`-compatible structural definition, with provisional identity `BANK_PERIODIC_SHARED` / `CANDIDATE_2026_12_07`. The identity is explicitly provisional; no persistent Catalog root or version was created.

- 17 TABLE nodes
- 15 SUBTABLE nodes
- 94 non-empty header text anchors, preserving literal source values and coordinates
- 60 exact extraction spans, each carrying its owner, source column, inclusive row interval and `BLANK_GRAY_AS_ZERO` policy
- 101 observed merged ranges retained as sidecar evidence, not yet enforced by the current matcher

## 3. Table-level structural inventory

| Node | Title cell | Bounds | Header text cells | Table spans | Children | Child spans |
|---|---|---|---:|---:|---:|---:|
| T01 | A8 | A10:D42 | 7 | 0 | 3 | 6 |
| T02 | A58 | A60:D68 | 7 | 2 | 1 | 2 |
| T03 | A77 | A79:C119 | 5 | 0 | 3 | 6 |
| T04 | A128 | A130:L165 | 12 | 0 | 1 | 11 |
| T05 | A174 | A176:D213 | 7 | 0 | 3 | 6 |
| T06 | A236 | A238:I253 | 13 | 8 | 0 | 0 |
| T07 | A264 | A266:C275 | 4 | 0 | 1 | 1 |
| T08 | A277 | A279:B283 | 2 | 1 | 0 | 0 |
| T09 | A300 | A302:C308 | 3 | 1 | 0 | 0 |
| T10 | A311 | A313:D332 | 4 | 0 | 1 | 1 |
| T11 | A334 | A336:C339 | 3 | 1 | 0 | 0 |
| T12 | A351 | A353:I358 | 10 | 3 | 0 | 0 |
| T13 | A359 | A361:C367 | 3 | 0 | 2 | 3 |
| T14 | A374 | A376:C378 | 3 | 1 | 0 | 0 |
| T15 | A384 | A386:C387 | 3 | 1 | 0 | 0 |
| T16 | A393 | A395:C398 | 3 | 1 | 0 | 0 |
| T17 | A403 | A404:E405 | 5 | 5 | 0 | 0 |

## 4. Partition header binding

All 15 child nodes use `header_inheritance=PARENT`. The evidence check found zero independent blue header cells inside every partition's bounds. The parent table header is therefore the only header definition evidenced inside the current workbook. This resolves the structural binding; it does not assign semantic meanings to columns.

## 5. Extraction-span persistence requirements

The 60 spans are included as explicit proposed `TemplateExtractionSpan` inputs in the candidate JSON. The repository now exposes `add_extraction_spans_for_version()`, which accepts the exact candidate records after a DRAFT has created its node IDs. It requires the version to remain DRAFT, checks the expected batch count, node codes, canonical A1 ranges, value-state policy, per-node order/range uniqueness, BODY/slot containment, same-worksheet overlap, and exact coverage of all BODY-owned cells (excluding explicit EXCLUSION cells) before inserting the batch. It does not commit; the caller owns the transaction. The exact 60 spans must not be replaced by broad rectangular ranges.

The method is covered by a regression that builds the candidate definition, creates an isolated BANK/PERIODIC_FINANCIAL DRAFT in the test database, registers all 60 spans, and compares every persisted tuple against the candidate source. It verifies the version remains DRAFT with no approval reference. This is test-fixture persistence only; no operational Catalog DRAFT has been created. Owner-run verification is pending.

## 6. Known limits and open gates

1. **Semantic mappings:** the 94 literal header anchors and per-column literal paths are not canonical metric assignments. Keep slots `UNCLASSIFIED` until meaning, period, audit/restatement state and unit are evidenced.
2. **Merged geometry:** the candidate now carries exact table-level SHA-256 fingerprints for all 17 table bounds. The matcher compares these optional fingerprints against the Reader's observed merged ranges; the existing nullable `TemplateLayoutNode.structural_fingerprint` field stores each table's fingerprint, so no schema migration is needed. Of the 101 worksheet merged ranges, 18 are inside table bounds and are fingerprinted; 83 are outside table bounds and remain evidence only, not part of table-level matching. The targeted owner-run suite passed 59 tests on 2026-12-09 (§9.150).
3. **Path de-duplication:** the source JSON contains eight repeated merged-anchor records in column paths. De-duplicate identical `(coordinate, text, row)` records before semantic mapping; do not alter the source workbook.
4. **Approval:** candidate is not owner-approved. Do not register as an approved version or create an approval.
5. **Workbook acceptance:** a separate later-period workbook must pass the adapter and canonical writer before production acceptance.

The 89 blank gray-positive owned cells remain governed by the settled rule **gray blank = zero**. They are not extraction ownership gaps.

## 7. Status

- Structural definition in current matcher shape: BUILT as a non-persistent candidate.
- Catalog shared BANK scope: mapped; no database write performed.
- Exact ownership: 459 cells / 60 spans reconciled.
- Header binding: all 15 children PARENT.
- Semantic mapping: OPEN.
- Merged-range matching: implemented as optional exact table-level fingerprint comparison; owner-run regression verification passed in the targeted suite (59 passed, §9.150). The candidate is still not approved.
- Exact extraction-span batch registration: implemented for DRAFT-only Catalog versions; owner-run regression verification passed (60 passed, §9.152). No operational DRAFT has been created.
- Owner approval: OPEN.
- Adapter and canonical-writer validation against a later-period workbook: OPEN.
- Tasks 016 and 033: **PARTIAL**.

Regression tests for exact merged-range matching, changed geometry, boundary-crossing ranges, and repository persistence round-trip passed in the user's targeted run (59 passed). The regression for exact 60-span DRAFT batch registration passed in the user's targeted run (60 passed, §9.152). No script, application, operational database, migration, or ingestion was run.


## 8. Structural table-title crosswalk to BANK periodic dictionary

The 17 source table titles were cross-referenced against `database/dictionaries/header_dictionary.json` version 1.1 (`industry=banking`, `report_type=periodic`). All 17 map to the 17 standard headers. Sixteen match a registered raw alias exactly; T12 (`وضعیت شرکتهای سرمایه پذیر:`) maps after trimming its terminal colon to the registered alias `وضعیت شرکتهای سرمایه پذیر`. The source title is preserved unchanged in the matcher definition; normalization is only used in this sidecar crosswalk.

The complete crosswalk is embedded in `parsian_bank_periodic_template_definition_candidate.json` under `standard_header_mapping`. This is a table-title-to-standard-header mapping only. It does **not** map row labels or numeric columns to canonical metrics, and it does not authorize adding or changing the dictionary.
