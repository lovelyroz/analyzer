# W0 — Inventory and baseline reconciliation

**Purpose:** Reconcile the Master Packet dashboard count with the authoritative Task identities, preserve completed Tasks, and verify Task 035 placement and residual boundaries.

**Wave state:** CLOSED — INVENTORY RECONCILED AFTER OWNER AUTHORIZATION  
**Wave progress:** NOT BASELINED — W0 is an inventory/control wave, not an AC-delivery wave.  
**Master Packet baseline blob:** `ccca33525f1ab75f185d6503e6b5eaecc8ee5e98`

## Verified inventory

| Population | IDs | Count | Disposition |
|---|---|---:|---|
| DONE carry-forward | 006, 014, 015, 018, 024, 028, 029, 030, 031, 032, 034, 038 | 12 | Preserve DONE; no re-execution. |
| PARTIAL active Tasks | 001–005, 007–013, 016–017, 019–023, 025–027, 033, 035–037 | 26 | Assigned to W1–W8; Task 035/037 are W7 and Task 036 is W8. |
| **Master Packet dashboard total** | **001–038** | **38** | All 38 numeric Task identities now reconcile to existing Master Packet task scopes and status evidence. |

**Reconciliation finding:** The two missing numeric identities were not DB-DES-036/037. They were the already documented but unnumbered implementation workstreams: Task 036 = `DB-IMPL-001` (Master Packet §9.45–§9.49; canonical database and Excel Writer) and Task 037 = `DB-IMPL-003` (§9.50; canonical share-count history). Both were already counted as PARTIAL in the 26-task dashboard and in the Migration/physical implementation category. The user authorized correction of missing inventory records; their existing scopes/statuses were registered without inventing a new technical outcome. `DB-DES-036/037` remain design-document identifiers only.

## Task 035 / DB-ING-008 reconciliation

- [x] Verified Task 035 title: Atomic Market/FX ingestion.
- [x] Verified formal status: PARTIAL (Master Packet §9.33).
- [x] Verified existing owner-run focused acceptance: 13 passed on 2026-11-20; this predates Migration10/11 and does not close post-migration owner regression/concurrency or all-environment schema verification.
- [x] Confirmed delivery assignment: W7, alongside Tasks 009, 021, 025 and 037.
- [x] Revalidated the historical residuals against current source: clean Migration 10 / historical-v9 Migration 11 and current models now support `EXCHANGE_CENTER` and unique partial Jalali indexes for MarketDaily/FXRate. Owner §9.59 restore through historical-v9 v13 includes that migration by lineage.
- [x] Recorded the remaining current gaps: generic `ingest_fx_rates` accepts rate types beyond the owner-approved V1 pair; post-Migration-10 Task035 owner regression/concurrency output and all-environment installed-schema inventory are still required. Task 035 remains PARTIAL.
- [x] W0 is preflight only; no Task 035 implementation or schema work is performed here.

## Resolved inventory gap — Task 036 / Task 037

- [x] Rechecked the full Master Packet and identified the two implementation workstreams previously omitted from the numbered Task register: DB-IMPL-001 (§9.45–§9.49) and DB-IMPL-003 (§9.50).
- [x] Matched the two workstreams to the two missing numeric slots in chronological task-registration order: Task 036 = DB-IMPL-001; Task 037 = DB-IMPL-003. Task 038 remains DB-IMPL-002.
- [x] Added Task 036 and Task 037 Outcome/status summaries to the Master Packet task map and detailed checklists to گزارش موج مربوط در `reports/waves/`.
- [x] Assigned Task 036 to W8 and Task 037 to W7 based on their canonical Writer/Forecast and Share-history/feed dependencies.
- [x] Preserved both formal PARTIAL statuses and the existing 12 DONE / 26 PARTIAL / 0 OPEN / 38 total dashboard; the two tasks were already counted in those totals.

## DISCOVERY checklist
- [x] Read the current Master Packet and Task Checklist Register.
- [x] Reconciled the 12 DONE carry-forward Tasks.
- [x] Identified 26 active Task identities and mapped them to W1–W8, including the two previously unnumbered DB-IMPL workstreams.
- [x] Verified Task 035 formal status, title, evidence and residual blockers.
- [x] Distinguished DB-DES-036/037 design documents from the two actual DB-IMPL workstreams.
- [x] Reconciled Task 036 = DB-IMPL-001 and Task 037 = DB-IMPL-003 against Master Packet §§9.45–9.50 and their implementation reports.
- [x] Obtained owner instruction to correct missing inventory records and registered both existing workstreams without changing their Outcomes/statuses.
- [x] Updated Master Packet, Task Checklist Register, Wave Plan and W7/W8 membership; the 38-task inventory is now complete.

## DELIVERY checklist
- [x] No code, migration or database delivery is in scope for W0.
- [x] No operational, persistent, backup, staging or recovery database was accessed.
- [x] No DONE Task was re-executed.
- [x] Task 035 implementation was not moved into W0.

## RECONCILE checklist
- [x] Corrected Task 035 assignment to W7 in the Wave Plan and Task Checklist Register.
- [x] Updated W7 report membership to include Task 035.
- [x] Registered Task 036 / DB-IMPL-001 and Task 037 / DB-IMPL-003 in the Master Packet and Task Checklist Register.
- [x] Updated Wave Plan membership: Task 037 → W7; Task 036 → W8.
- [x] Preserved the formal dashboard at 12 DONE / 26 PARTIAL / 0 OPEN across 38 Tasks; no status or denominator was fabricated or changed.
- [x] Closed W0 after all 38 Task identities were reconciled.

## Blockers and Owner Request Package

| Item | Required owner decision | Impact | State |
|---|---|---|---|
| Task 036/037 registration | Resolved by registering DB-IMPL-001 and DB-IMPL-003 from existing Master Packet implementation sections and reports. | None; inventory gap closed. | CLOSED |
| Task 035 residuals | Owner-run post-Migration-10 regression/concurrency evidence and read-only schema inventory across all environments; confirm generic FX service V1 rate-type scope. The earlier missing-EXCHANGE_CENTER/Jalali-index source residuals are superseded by Migration 10/11. | Remains PARTIAL in W7; no additional schema work is inferred or authorized by W0. | Owner evidence required |

## Evidence
- Initial Master Packet baseline blob SHA: `ccca33525f1ab75f185d6503e6b5eaecc8ee5e98`
- Master Packet §5: Task IDs 001–027 and their Outcomes/status descriptions.
- Master Packet §9.33: Task 035 / DB-ING-008 status and residual boundaries.
- Master Packet §9.220: Task 038 DONE evidence.
- Current Master Packet blob SHA: `8f9a8959a7769e569b9cba73de715ee218bacbb6`.
- Master Packet §§9.45–§9.49 and `reports/DB_IMPL_001_CANONICAL_DATABASE_AND_EXCEL_WRITER.md` — Task 036 source contract/status/evidence.
- Master Packet §9.50 and `reports/DB_IMPL_003_CANONICAL_SHARE_HISTORY_DESIGN.md` — Task 037 source contract/status/evidence.
- `database/reports/DB_DES_036_READ_ONLY_RECOVERY_VERIFIER_AND_SYNTHETIC_FIXTURE_MATRIX.md` and `DB_DES_037_SQLITE_READ_ONLY_VERIFIER_COMPATIBILITY_REVIEW.md` remain design docs only; neither was assigned as a Task.

## Reconciliation history

| Date | Change | Evidence | Result |
|---|---|---|---|
| 2026-12-13 | Reconciled 12 DONE + 26 PARTIAL Task identities. Registered Task 036 = DB-IMPL-001 and Task 037 = DB-IMPL-003 from the existing Master Packet implementation workstreams; assigned them to W8 and W7 respectively. Preserved the 38-task dashboard counts and closed W0 inventory. | Master Packet §§1.1, 5, 9.45–9.50; DB_IMPL_001/003 reports; owner instruction to correct missing records. | W0 CLOSED — all 38 Task identities accounted for. |
| 2026-12-13 | Corrected the W0 Task 035 residual summary after current-source review: Migration 10/11 and current models now support EXCHANGE_CENTER and Jalali unique indexes; the owner-reported v13 restore includes that migration by lineage. Remaining W7 evidence is post-migration owner verification, all-environment schema inventory and generic FX service V1 scope. W0 remains preflight only. | Master Packet §9.33 current-source amendment; src/migrations/runner.py; current Market/FX models and adapters; owner §9.59. | Task 035 remains PARTIAL; no W0 implementation performed. |
| 2026-12-13 | Earlier exact-label search found no `Task 036` / `Task 037` headings and initially treated the two slots as unresolved. This finding was incomplete because it did not correlate the unnumbered DB-IMPL-001 and DB-IMPL-003 implementation workstreams. | `master` tree and full Master Packet scan; later crosswalk to §§9.45–9.50 and the two implementation reports. | SUPERSEDED by the reconciliation above: Task 036 = DB-IMPL-001 and Task 037 = DB-IMPL-003; W0 is CLOSED. |


## Absorbed source reports — Excel DTO and canonical input (historical evidence)

The complete source reports below are retained verbatim in this W0 record. They document completed carry-forward work and historical implementation/test boundaries; current formal status remains controlled by the Master Packet. Later corrections in W0–W8 reports take precedence over older snapshots.


---

### Absorbed: DB_AUD_007_EXCEL_OBSERVATION_DTO_EVIDENCE_FIT.md

# DB-AUD-007 — Excel Observation DTO Evidence-Fit Assessment

**Date:** 2026-11-15  
**Status:** DONE — evidence-fit assessment completed; closure reconciliation and later validation evidence recorded in Section 7.  
**Related contract:** DB-DES-007 — `DB_DES_007_EXCEL_SOURCE_OBSERVATION_DTO_CONTRACT.md`  
**Purpose:** Validate whether the logical DTO contract can preserve the structures and ambiguities already documented for four Excel workbooks, and identify any necessary refinements before selecting a Python library or implementing an adapter.

## 1. Evidence boundary

This assessment uses the transcribed and summarized observations in `database/reports/DB-AUD-002_REAL_EXCEL_TEMPORAL_AUDIT.md`. It does not claim direct access to the XLSX files in this task. The four documented samples are:

- `cheshme.xlsx`: opening/change/closing portfolio blocks, dividend and income tables, dated and undated periods.
- `fzar.xlsx`: monthly activity with multiple grouped measures, YTD, corrections, restated YTD, monthly flow, prior-year YTD, forecast and status descriptors.
- `fzar2.xlsx`: formal statements and appended schedules on one worksheet, with duration and instant statements, comparative dates, restatements, and local dates that differ from workbook-title period context.
- `samanBank.xlsx`: many independent tables on one worksheet, repeated date pairs, balances, six-month flows, average rates, forecasts, and investee metadata.

All four samples were documented as one visible worksheet with no formulas and no Excel structured tables. They do not establish behavior for multi-sheet workbooks, formula caches, hidden sheets, external links, macros, or other Excel features. Those remain implementation test requirements, not observed evidence.

## 2. Evidence-to-DTO fit matrix

| Evidence pattern in DB-AUD-002 | Required DTO capability | DB-DES-007 fit | Assessment / refinement |
|---|---|---|---|
| One worksheet contains many independent tables (`samanBank`, `fzar2`, `cheshme`) | Multiple TableObservation instances per worksheet, each with its own local context | Supported | Table detection must not assume one statement per sheet. |
| Merged and multi-level headers (`cheshme`, `fzar`, `samanBank`) | Preserve individual header fragments, merge anchor/inheritance and axis hierarchy | Supported | Do not irreversibly flatten paths; retain source cell refs transiently. |
| Side-by-side grouped measures and periods (`fzar`, `samanBank`) | Column hierarchy with separate group and leaf observations | Supported, needs explicit axis grouping | A leaf column may inherit a group label but also carry its own measure label. |
| Adjustment block next to restated value block (`fzar`) | Distinguish presentation role from period identity | Supported in interpretation stage | “اصلاحات” is not a period; it may be a delta/adjustment block, and its economic role requires approved mapping. |
| Current YTD, one month, current YTD, prior-year YTD in one table (`fzar`) | Per-value temporal descriptor and distinct candidate groups | Supported | A single table-level period is insufficient. |
| Forecast estimate beside actual balance/flow (`fzar`, `samanBank`) | Separate unresolved presentation status from temporal shape | Supported | Forecast must not be inferred from future date alone; source wording/context must be preserved. |
| Point-in-time balance dates (`fzar2`, `samanBank`) | Candidate temporal phrase plus INSTANT interpretation | Supported | “به تاریخ” / “در تاریخ” are evidence; exact date parsing and semantic resolution remain separate. |
| Flow period with explicit end date but missing start date (`fzar2`) | Preserve partial temporal evidence and unresolved fields | Supported | Never fabricate a start date from title, fiscal convention or publication date without approved company-calendar evidence. |
| Workbook title period conflicts with appended local table date (`fzar2`) | Local table context and workbook metadata kept separate | Supported | Workbook metadata must not override table-local labels. |
| Comparative columns with different end dates and uncertain durations (`fzar2`) | Each candidate has its own period descriptor and resolution status | Supported | Do not assume comparatives are same-duration or same fiscal quarter. |
| Repeated date pairs under category groups (`samanBank`) | Header group identity preserved for each column | Supported | Date alone does not identify the measured category or metric. |
| Period date mixed with average-rate measure columns (`samanBank`) | Separate measure-axis and temporal-axis fragments | Needs explicit refinement | DTO should preserve orthogonal header dimensions, not treat every column fragment as a single linear “header path”. |
| Investee fiscal-year date embedded in a row (`samanBank`, `cheshme`) | Distinguish row-level entity attributes from column temporal descriptors | Needs explicit refinement | Dates in row values/labels are not automatically FinancialPeriod descriptors. |
| Opening/change/closing blocks without explicit dates (`cheshme`) | Preserve temporal role words with unresolved calendar dates | Supported | “ابتدای دوره” / “انتهای دوره” alone cannot establish exact dates. |
| Narrative section title describes period while table header does not (`samanBank`) | Capture nearby caption/context separately from column header | Supported | Context may inform mapping but must not silently resolve ambiguity unless an approved rule explicitly permits it. |
| Date-only header where section label suggests flow but header itself is ambiguous (`samanBank`) | Preserve both local table context and unresolved temporal status | Supported | If no approved standard resolves it, reject the candidate/report rather than assume instant or duration. |
| Non-period descriptor such as product status/unit or percentage change | Keep non-period columns as distinct structural/measure observations | Supported | Not every numeric/text column is a financial period or FinancialFact candidate. |

## 3. Required refinements to the logical DTO contract

The following refinements are required before implementation. They clarify structure; they do not introduce semantic inference.

### 3.1 Orthogonal header axes

A single concatenated `HeaderPathObservation` is not sufficient as the only representation for complex grouped tables. Preserve, independently:

- **group hierarchy:** merged or unmerged parent headers that group multiple leaf columns;
- **measure hierarchy:** labels such as quantity, rate, amount, percentage change, balance, and count;
- **temporal hierarchy:** dates, date ranges, fiscal-year labels, cumulative/standalone phrases, and comparative qualifiers;
- **presentation qualifiers:** correction, restatement, estimate, forecast, actual, and other literal source qualifiers;
- **row/column role evidence:** row labels, category group, units, and status descriptors.

A cell may inherit several orthogonal header fragments. The adapter preserves these fragments and their structural relationships; the interpretation layer decides whether they form a valid semantic mapping.

### 3.2 Candidate context must include both row and column axes

A value candidate must retain:

- all applicable row-axis header/label fragments;
- all applicable column-axis group/measure/temporal/presentation fragments;
- table title/caption and nearby section context;
- the exact transient source cells/ranges for those fragments.

This is necessary because a date may be a column period, a row-level investee fiscal-year attribute, a footnote date, or a forecast date. The adapter cannot classify the date's economic role from its format alone.

### 3.3 Temporal descriptor is evidence, not a resolved period

Represent a temporal descriptor as a collection of literal fragments and optional parser observations, not as an already accepted `FinancialPeriod`.

It must support:

- exact Jalali date;
- date range, if explicitly stated;
- explicit duration phrase (one month, six months, year-to-date, etc.);
- cumulative/YTD phrase;
- opening/change/closing role without dates;
- comparative/restated qualifier;
- forecast horizon;
- partial or contradictory evidence;
- explicit unresolved reason.

The parser may extract a date token or recognize a phrase, but only the versioned temporal interpretation stage may assign INSTANT/DURATION, start/end dates, fiscal year/quarter, months_length and is_ytd.

### 3.4 Presentation status is independent of time and value kind

Actual, Forecast, Plan, correction, restatement, and comparative status are not interchangeable with period shape or metric value kind. Preserve the literal source qualifiers independently. A future date does not by itself mean Forecast; “restated” does not by itself mean a new economic period; “correction” may describe an adjustment block rather than a new period.

### 3.5 Table segmentation may remain unresolved

Where table boundaries, parent headers, or merged-cell inheritance cannot be determined reliably, the DTO must preserve an ambiguous structural candidate and diagnostics. It must not force a guessed table boundary merely to produce a complete object graph. If an ambiguous region contains an in-scope candidate and cannot be resolved by the approved standard, reject the whole ingestion unit.

## 4. DTO acceptance scenarios derived from evidence

These scenarios are logical acceptance cases for future adapter/interpretation tests. They are not tests executed in this task.

| Scenario | Evidence source | Expected observation behavior | Expected interpretation/admission behavior |
|---|---|---|---|
| Multiple independent tables on one worksheet | All four samples | Emit distinct table candidates and local context | Resolve each table independently; no workbook-wide default period |
| Multi-level merged headers | `cheshme`, `fzar`, `samanBank` | Preserve parent and leaf fragments plus merge inheritance | Map only with exact approved structural rules |
| Mixed temporal groups in one table | `fzar` A10:Z31 | Preserve YTD, correction, restated YTD, one-month, current YTD and prior YTD groups separately | Assign period per candidate; correction block not automatically a period |
| Measure/period interleaving | `samanBank` A85:F105 | Preserve measure and temporal fragments as orthogonal axes | Do not parse rate column as a date-bearing amount candidate |
| Snapshot versus flow | `fzar2` income statement and balance sheet | Preserve literal “دوره منتهی” vs “به تاریخ” evidence | Duration and instant periods resolved distinctly |
| Missing start date | `fzar2` B9/C9 | Preserve end date and report-level six-month clue separately | Resolve only if approved company/report context supplies validated start; otherwise reject unresolved candidate |
| Conflicting workbook title and local table date | `fzar2` cash-flow block | Preserve both metadata sources independently | No workbook title override; local period ambiguity is explicit |
| Forecast beside actual | `samanBank` A70:D81 and `fzar` energy block | Preserve future/forecast literal qualifiers separately from date | Forecast remains distinct from Actual and requires approved mapping |
| Undated opening/change/closing roll-forward | `cheshme` A9:O32, A160:K182 | Preserve opening/change/closing labels with absent dates | Do not invent period endpoints; reject if in-scope fact requires unresolved period |
| Row-level date attribute | `samanBank` investee table | Preserve row cell and row-axis relation | Do not treat investee fiscal-year date as column FinancialPeriod |

## 5. Consequences for implementation design

1. The eventual Python DTO should model **header fragments and relationships**, not just a string header per column.
2. It should model temporal, measure and presentation evidence as separate collections/axes.
3. Table detection must support multiple disjoint regions within a single worksheet.
4. Candidate construction should be a later deterministic transformation over observations; it should not be conflated with low-level workbook reading.
5. Excel library selection must be tested against merged-cell semantics, hidden sheet/row/column metadata, cached formula values, date systems, sparse cells and read-only large-file behavior.
6. No algorithm may infer fiscal-year start, standalone-quarter status, stock/flow, actual/forecast, or issuer identity from filename, position, arithmetic coincidence, or workbook title alone.
7. The current four documented workbooks do not provide evidence for multi-sheet reports, formulas, hidden content, macros, or structured Excel tables. These remain explicit test fixtures/coverage gaps, not assumed capabilities.

## 6. Decision and remaining work

**Decision:** DB-DES-007 is structurally capable of representing the four documented workbook patterns, but it needs the orthogonal header-axis refinement in Section 3 before a Python DTO implementation is frozen.

**No implementation approval:** This assessment does not authorize choosing a library, writing an adapter, changing ORM/schema/migrations, or persisting observations.

**Open work:**

- validate the evidence transcription against the actual source workbooks when an authorized XLSX inspection workflow is available;
- choose a Python library based on a feature spike covering merged cells, formula caches, date systems, hidden content and large worksheets;
- draft concrete Python DTO class/interface definitions only after the feature spike;
- implement adapter and candidate builder as separate layers;
- create representative fixtures for observed and currently unobserved Excel features;
- execute user-owned tests and record results before marking DB-DES-007 complete.

**Scope statement:** This report relies only on existing Markdown audit evidence. No XLSX file was opened or inspected in this task. No code, tests, ORM, schema, migration, or database data were changed. Tests were not run.


## 7. Completion reconciliation — 2026-11-19

**Superseding status: DONE for DB-AUD-007 evidence-fit assessment.** The assessment completed its assigned comparison of the logical DTO contract against the four documented workbook patterns and identified the required orthogonal header-axis, row/column context, temporal-evidence and presentation-status refinements. Those refinements were incorporated into DB-DES-007 and the concrete DTO design.

Additional closure evidence now available:
- Owner-run DTO/Reader validation is recorded in the Master Packet and DB-ING-005 implementation report.
- Owner-run Reader acceptance across five real workbooks is recorded under Task 032.
- `parsian_periodic_report_3.md` contains a direct OOXML/openpyxl inspection of the Parsian workbook version it identifies, including sheet metadata, merged ranges, literal cell types, fills and borders. Its source hash/version limitation remains explicit; it is not treated as a second-period workbook.
- The DTO implementation preserves unresolved structural and temporal evidence instead of resolving financial meaning in the reader.

**Limitations retained (not blockers for this assessment):** no evidence is claimed for unobserved Excel features such as formulas (prohibited in V1), macros, external links or hidden worksheets; Boolean/date-typed/error values remain unsupported; and the four-workbook crosswalk still relies on previously documented audit evidence for three samples. These are documented coverage limits, not unfinished work in the evidence-fit assessment.

The remaining template-specific work—17 candidate bounds approval, template versioning/matching and independent-period drift validation—belongs to DB-ING-006 / Task 033 and is not transferred to DB-AUD-007.

No code, tests, ORM, schema, migration or database data changed in this assessment reconciliation. The assistant did not execute tests.



---

### Absorbed: DB_AUD_008_EXCEL_LIBRARY_CAPABILITY_ASSESSMENT.md

> **Historical reference/status as of 2026-11-21:** Any PDF extraction implementation, test command, corpus, or pre-retirement status described here is superseded. Excel/CSV are the supported file inputs, and CODAL PDF extraction is retired. See database/reports/DB_CODAL_RETIRE_001_EXCEL_CSV_ONLY_RETIREMENT.md.

# DB-AUD-008 — Excel Library Capability Assessment

**Date:** 2026-11-15  
**Status:** COMPLETE for V1 reader-profile assessment — repository inventory, owner-run synthetic observations/benchmarks, and source-workbook evidence crosswalk from five Markdown audit reports are complete. The V1 baseline profile is selected below; Calamine comparison is optional and not a release prerequisite.  
**Scope:** Excel reader selection for the CODAL Excel ingestion V1 and the logical observation contract in DB-DES-007. This report is not an implementation approval.

## 1. Executive decision

**Selected primary choice: `openpyxl` normal mode.** It is already present in `requirements.txt` and its object model exposes the workbook, worksheet, cell, merged-range, style/number-format, formula, and worksheet structure needed by the observation DTO. Its `data_only` option provides access to the last cached value stored for formula cells, while the default mode exposes formula expressions. These are separate views and should be read in coordinated passes when formula cells are encountered.

**Alternative to benchmark: `python-calamine`.** It offers a Rust-backed reader, broad format support, worksheet metadata including visibility, merged ranges, and row iteration. Its documented Python surface is more value/table-oriented; the reviewed API does not establish a complete formula-expression plus cached-result pair, nor the same breadth of cell-level style/number-format inspection needed by DB-DES-007. It remains a candidate if performance or additional file formats become material.

**Not recommended as the primary observation adapter: pandas.** Its Excel interface is designed to materialize tabular DataFrames. That is useful after structural interpretation, but is not the appropriate first boundary for preserving merged headers, sparse coordinates, cell-level states, formulas, and row/column hierarchy.

The V1 baseline reader profile is selected in Section 7.8. The assessment does not approve a Python DTO/API, production adapter implementation, ORM/schema/migration changes, or data persistence design.

## 2. Repository inventory

- `requirements.txt` currently lists `openpyxl` alongside SQLAlchemy, pytest, pypdf, and jdatetime.
- No `pyproject.toml` or `setup.py` was found at the repository root in this review.
- `python-calamine` is not listed in the reviewed requirements file.
- The existing dependency is evidence of project declaration, not a complete inventory of the active Python environment. Packages installed manually and omitted from requirements.txt may still be available to the user running the utility.
- The four workbook patterns discussed in DB-AUD-002 and DB-AUD-007 are represented here only through their Markdown audit reports. The XLSX files were not directly opened during this task.

## 3. Capability comparison

| Requirement from DB-DES-007 | openpyxl | python-calamine | pandas Excel interface |
|---|---|---|---|
| XLSX / XLSM reading | Yes | Yes | Yes, via engine |
| Legacy XLS / XLSB / ODS | Not its target formats | Yes, documented | Supported through calamine engine |
| Workbook / worksheet enumeration | Yes | Yes | Yes, but exposed through tabular reader |
| Hidden / very-hidden worksheet state | Worksheet state is exposed by workbook model | Sheet metadata documents Visible / Hidden / VeryHidden | Not a primary DataFrame concern |
| Merged-cell ranges | Yes, worksheet merged ranges | Yes, merged ranges are exposed for XLSX/XLS | Not preserved as first-class cell structure in DataFrame output |
| Cell coordinates and sparse observations | Strong cell-addressable object model | Row/cell iteration and range bounds | DataFrame-oriented; coordinates need reconstruction |
| Formula expression | Yes, default `data_only=False` | Not established as a complete public Python cell observation in reviewed API | Not a reliable formula-observation contract |
| Cached formula result | Yes, `data_only=True`, if present in file | Formula/cache semantics need a dedicated spike | Not a suitable control surface |
| Formula calculation | No; formulas are not evaluated | No calculation engine | No calculation engine |
| Number format / style metadata | Exposed at cell level | Not established at equivalent depth in reviewed API | Mostly outside normal DataFrame output |
| Excel tables / named structures | Exposed through worksheet tables | Table names and table ranges are exposed in current API typing | Not a structural-first representation |
| Streaming / memory behavior | Read-only mode reduces memory, but feature availability is limited | Row iteration is available; whole-sheet conversion also exists | Reads into DataFrame structures |
| Numeric lexical fidelity | Python numeric values may surface as int/float; exact original numeric token is not guaranteed by ordinary cell.value | Numeric values may surface as int/float; exact original token not guaranteed by ordinary value API | Numeric values are converted into tabular scalar types |
| Fit for DB-DES-007 DTO | **Best current fit** | Promising secondary candidate; formula/style gaps require proof | Not suitable as primary adapter |

## 4. Material technical findings

### 4.1 Formula and cached-value handling

DB-DES-007 requires the adapter to preserve both the formula expression (diagnostic) and cached result/availability, without executing formulas.

- In openpyxl, `data_only=False` returns the formula expression; `data_only=True` returns the value last stored by an application such as Excel.
- The two observations require separate workbook loads. They must be aligned by worksheet identity and cell coordinate, and both loads must operate on the same immutable input bytes/fingerprint.
- openpyxl does not calculate formulas. A missing cached result must remain `FORMULA_NO_CACHE`, not be recalculated or replaced with zero.
- The four workbook samples summarized in DB-AUD-007 were reported as having no formulas. Therefore formula-cache behavior is a required capability from the DTO contract, not a feature demonstrated by those four samples.

### 4.2 Structure and worksheet metadata

The observation layer needs worksheet order/state, merged ranges, table regions, cell coordinates, number formats, and sparse row/column context. openpyxl provides a cell-oriented workbook model and merged ranges. Its read-only mode is useful for large sheets but does not expose every normal-mode feature; the initial adapter should not silently select read-only mode until a spike proves that all required structure remains observable.

python-calamine provides worksheet names, sheet metadata (including visibility), merged-cell ranges, table metadata, and row iteration. Its lower-level and faster reading path is attractive, but the reviewed Python API does not yet prove the full cell-level metadata and formula/cache behavior needed by the DTO.

### 4.3 Date system

The workbook date system (1900 versus 1904) is relevant metadata and must be preserved as observation evidence. It must not be interpreted as the company's Jalali financial period. openpyxl exposes the workbook epoch; Calamine also has a 1904-epoch capability in its underlying library. This is a library-level date-serial concern, not a replacement for DB-DES-003 temporal interpretation.

### 4.4 Numeric representation and Decimal

The canonical numeric rule requires Decimal parsing and one final ROUND_HALF_UP conversion. A normal openpyxl cell read may expose numeric content as Python int/float rather than the original XML numeric token. Converting a float with `Decimal(str(value))` avoids importing its binary expansion, but it does not prove preservation of the exact source token or trailing decimal scale.

The spike must therefore determine whether the DTO needs the original worksheet XML numeric text in addition to the library's typed value. Do not treat number format as a unit/scale instruction, and do not infer currency or magnitude conversion.

### 4.5 Unsupported or non-required workbook content

The reviewed DTO contract requires hidden-sheet visibility and explicit unsupported-feature diagnostics. The library must not silently omit a relevant hidden worksheet or formula cell. Macro execution, external-link resolution, and formula calculation are not required; the adapter is read-only and must not execute workbook content.

## 5. Recommendation and proposed reader profile

For the first implementation spike, use **openpyxl in normal (non-read-only) mode** as the baseline reader. Keep the input bytes immutable and fingerprint them once. If formula cells exist, open two views of the same bytes:

1. formula view: `data_only=False`;
2. cached-value view: `data_only=True`.

Join the two views by worksheet and coordinate. Preserve formula text, cached-value state, cell data type, number format, merged membership, worksheet visibility, table/range metadata, and workbook epoch. Never calculate formulas.

This is a provisional reader profile, not a final Python DTO design. For very large files, benchmark read-only mode separately and reject it if it drops required structural evidence. Keep python-calamine as a performance/format-coverage comparison candidate, not a second production dependency yet.

## 6. Required feature spike before implementation

The next bounded spike should use synthetic workbooks created specifically for validation (not the four source XLSX files, which were not directly inspected in this task) and should report pass/fail/evidence for:

1. multiple worksheets with visible, hidden, and very-hidden states;
2. merged multi-level headers and merged-cell anchor/inherited context;
3. multiple independent tables and Excel structured tables;
4. formula cells with a populated cache and formula cells without a cache;
5. blank, zero, text, error, date, boolean, and numeric cells;
6. 1900 and 1904 date systems;
7. sparse sheets, hidden rows/columns, and large-sheet memory behavior;
8. cell coordinates and deterministic row/column iteration;
9. numeric source-token fidelity versus Python float/int values;
10. repeatability for identical workbook bytes and reader version.

No source workbook should be changed. No formula should be executed. No test suite was run as part of this documentation assessment.

## 7.1 Spike utility prepared (not executed)

A standalone opt-in utility was added at `src/scripts/excel_reader_feature_spike.py`. It generates a temporary synthetic workbook and emits JSON observations for worksheet visibility, merged ranges, structured tables on multiple sheets, formula-expression versus cached-value views (including a formula without a cache), cell types, 1904 epoch, hidden rows/columns, coordinates, a raw XML numeric token, and a SHA-256 fingerprint. The fixture injects a cached formula result into its own generated XLSX package; it does not calculate a formula. It now reports installed distribution versions and import-module availability for `openpyxl`, `python-calamine`, `pandas`, `xlrd`, `pyxlsb`, `odfpy`, and `fastexcel`. This runtime inventory is read from the Python interpreter executing the utility, so manually installed packages absent from `requirements.txt` can be detected. The utility still does not import or benchmark Calamine.

The utility is deliberately not a pytest test and was not run in this task. Static review also corrected malformed literal newline escapes in the script source. The current fixture does not yet compare 1900 and 1904 workbooks, benchmark large-sheet memory/time, establish repeatability across separate runs, or validate Calamine behavior. Those remain open evidence items.


## 7.2 Compatibility correction from owner-run execution

The first owner-run execution exposed an `openpyxl` API compatibility issue: in the installed version, `main.tables.items()` yielded table references as strings, while the utility assumed each value was a `Table` object and accessed `.ref`. The utility was corrected to iterate table names and resolve each entry through `main.tables[name]`, accepting either a table object with `.ref` or a string-like reference. This is a source-level correction only; the corrected utility has not been executed by the assistant. The owner should rerun it and provide the resulting JSON so the next environment-specific issue, if any, can be assessed.

## 7. Decision status

- `openpyxl` normal mode: **selected V1 baseline observation reader**.
- `python-calamine`: **not selected for V1**; optional future comparison only if measured performance or format coverage creates a concrete need.
- `pandas`: **not selected as the observation adapter**; may be considered downstream only after structural interpretation.
- Production dependency changes, Python DTO classes, production adapter code, ORM/schema/migrations, and data changes: **not authorized or performed by this assessment**. The standalone spike utility is diagnostic-only.


## 7.3 Successful owner-run synthetic probe and environment inventory

The owner reran the corrected utility and placed its complete JSON output in repository-root `reply.md`. The run completed and emitted the expected JSON; the earlier `TableList.items()` compatibility failure did not recur. This is owner-provided execution evidence, not an assistant-run test.

Observed in the owner's executing interpreter:

| Distribution / import module | Installed / available | Version |
|---|---:|---:|
| `openpyxl` | Yes | 3.1.5 |
| `xlrd` | Yes | 2.0.2 |
| `python-calamine` / `python_calamine` | No | — |
| `pandas` | No | — |
| `pyxlsb` | No | — |
| `odfpy` | No | — |
| `fastexcel` | No | — |

The synthetic fixture observations include:

- Worksheet states `visible`, `hidden`, and `veryHidden` were emitted for Main, HiddenSheet, and VeryHiddenSheet.
- Merged range `A4:B4`, hidden row 6, and hidden column H were observed.
- Structured table `SyntheticFacts` was reported over `A1:G2`.
- At coordinate `D2`, the formula view returned `=B2+1` and the data-only view returned cached value `1`; the paired coordinate matched. A separate formula `=B2+2` had no cached value.
- Cell observations distinguished text, zero, numeric, date, error, and boolean values.
- Workbook epoch was `1904-01-01T00:00:00`.
- The library scalar for the numeric cell was `123.45`, while the raw worksheet XML token was `123.4500`; ordinary cell-value access therefore does not preserve the lexical trailing-zero representation.
- The fixture emitted SHA-256 `ef710da9f73f90e0b2c825bd7b254cdd9aad06f378f9410ad84b0bb3cda56758`.

**Interpretation and limits:** this confirms the corrected utility can complete against its synthetic fixture in the owner's environment and records the environment-specific package inventory. It does not establish behavior on CODAL source workbooks, compare the 1900 date system, demonstrate repeatability across independent runs, benchmark large-sheet time or memory, or compare Calamine. The output reports observations rather than pass/fail assertions; no formula was calculated, and no source workbook was opened.

The full owner-provided output is retained in repository-root `reply.md` as execution evidence. The assistant did not execute the utility or any tests.


## 7.4 Owner-run date-system and repeatability observations

The owner reran the enhanced utility and added its JSON output to repository-root `reply.md`. The emitted `date_epoch_comparison` reports:

| Workbook date system | Decoded calendar value | Raw worksheet XML date serial | Workbook epoch |
|---|---|---:|---|
| 1900 | `2024-01-01T00:00:00` | `45292` | `1899-12-30T00:00:00` |
| 1904 | `2024-01-01T00:00:00` | `43830` | `1904-01-01T00:00:00` |

The utility reports `same_calendar_value: true` and `serials_differ: true`. This confirms, for the synthetic fixtures and installed `openpyxl` version, that the same calendar date decodes consistently while its underlying serial differs by date system. The adapter must retain the workbook epoch and must not treat the raw serial as a date without that context.

The `repeatability` observation reports `same_input_sha256: true` and `same_observation_projection: true` for two independent loads of the same immutable synthetic XLSX bytes, using reader version `3.1.5` and input SHA-256 `fe97a73c7be51170e068ef9ae7671868b6ad54933078f2070764a3ef95f9ac2b`. This supports repeatability within one execution and one reader version only; it does not establish cross-process, cross-version, or cross-platform reproducibility.

**Evidence boundary:** these are owner-provided observations from synthetic workbooks, not direct inspection of CODAL source workbooks. The earlier fixture observations and interpreter inventory remain as recorded in section 7.3. Large-sheet elapsed-time/peak-memory benchmarking, practical Calamine comparison, and source-workbook validation remain open. The assistant did not execute the utility or any tests.

## 7.5 Owner-run large-sheet benchmark

The owner executed the opt-in benchmark with `--benchmark-rows 20000` under `openpyxl 3.1.5`. The synthetic value-only worksheet contained 20,000 data rows plus one header row and six columns (120,006 non-empty cells). The generated XLSX was 588,827 bytes.

| Observation | Owner-reported result |
|---|---:|
| Normal-mode workbook load | 6.545057 s |
| Load plus full cell traversal | 6.769802 s |
| Peak `tracemalloc` after load | 47,889,981 bytes (about 45.7 MiB) |
| Current `tracemalloc` after load | 46,093,935 bytes |
| Peak `tracemalloc` after load and traversal | 47,889,981 bytes |
| Current `tracemalloc` after load and traversal | 46,269,931 bytes |

These are single-run observations from the owner's environment, not a performance guarantee or a comparative benchmark. The memory figures track Python allocations through `tracemalloc`; native allocations outside Python's allocator may not be fully represented. No Calamine comparison was possible in this run because `python_calamine` was reported unavailable in that interpreter. The benchmark uses synthetic values and does not establish performance on representative CODAL workbooks. Repeated runs, a comparable Calamine run, and source-workbook validation remain open. The assistant did not execute the utility or benchmark.

## 8. Sources

- openpyxl tutorial and workbook loading options: https://openpyxl.readthedocs.io/en/stable/tutorial.html
- openpyxl reader API: https://openpyxl.readthedocs.io/en/stable/api/openpyxl.reader.excel.html
- openpyxl merged-cell behavior: https://openpyxl.readthedocs.io/en/stable/editing_worksheets.html
- openpyxl date systems: https://openpyxl.readthedocs.io/en/stable/datetime.html
- python-calamine README and Python usage: https://github.com/dimastbk/python-calamine
- python-calamine worksheet metadata / merged ranges API: https://github.com/dimastbk/python-calamine/blob/master/src/types/sheet.rs
- python-calamine Python type declarations: https://github.com/dimastbk/python-calamine/blob/master/python/python_calamine/_python_calamine.pyi
- pandas Excel I/O and calamine engine: https://pandas.pydata.org/docs/user_guide/io.html

---

**Execution note:** The standalone synthetic spike utility was executed by the owner in their environment; its JSON output is retained in repository-root `reply.md` and summarized in section 7.3. The assistant did not execute the utility or any tests. No source XLSX was directly inspected, no package was installed or upgraded, no production ingestion code/DTO/ORM/schema/migration/data was changed, and no tests were run.


## 7.6 Conditional same-file Calamine benchmark prepared

The standalone utility now includes an optional python-calamine large-sheet benchmark alongside the existing openpyxl benchmark. When --benchmark-rows N is supplied, both readers are measured against the **same generated XLSX file**. Calamine loads the workbook through CalamineWorkbook.from_path(path), obtains LargeSheet, and traverses its native iter_rows() iterator while counting non-empty scalar values. The report includes load time, load-plus-traversal time, observed range bounds, Python-tracked current/peak memory, and the installed distribution version.

If python_calamine is not importable, the utility emits calamine_large_sheet_benchmark.enabled: false with an explicit reason and continues normally; it does not install packages or fail solely because the optional reader is absent. If import succeeds but the comparative read fails, the failure is captured as an error observation.

**Comparison caveat:** both readers use the same generated file and count non-empty values, but their internal representations and allocation strategies differ. tracemalloc does not reliably account for native Rust allocations, so the memory values are not total process-memory measurements and must not be interpreted as a strict memory winner. This is a controlled indicative comparison, not a production acceptance test. The utility has only been edited; it has not been executed by the assistant or owner after this change. The current owner-reported environment previously lacked python-calamine, so the first rerun may report the optional comparison as unavailable until the owner makes that package available in the intended interpreter.

The public package usage reviewed for this implementation documents CalamineWorkbook.from_path(path), sheet_names, get_sheet_by_name(name), and sheet row iteration; see the [python-calamine package documentation](https://pypi.org/project/python-calamine/) and [Python API type declarations](https://github.com/dimastbk/python-calamine/blob/master/python/python_calamine/_python_calamine.pyi). No dependency declaration or installation was changed.


## 7.7 Second owner-run benchmark and repeatability of performance observations

The owner supplied a second execution in repository-root `reply.md`, again using `--benchmark-rows 20000` and `openpyxl 3.1.5`. The second run observed the same dimensions and non-empty cell count as the first run: 20,000 data rows, one header row, six columns, and 120,006 non-empty cells.

| Observation | First run | Second run |
|---|---:|---:|
| XLSX file size | 588,827 bytes | 588,828 bytes |
| Normal-mode load | 6.545057 s | 6.462552 s |
| Load plus full traversal | 6.769802 s | 6.679082 s |
| Peak `tracemalloc` after load | 47,889,981 bytes | 47,890,009 bytes |
| Current `tracemalloc` after load | 46,093,935 bytes | 46,094,009 bytes |
| Current `tracemalloc` after traversal | 46,269,931 bytes | 46,269,959 bytes |
| Peak `tracemalloc` after traversal | 47,889,981 bytes | 47,890,009 bytes |

The two observations are close in this owner's environment. They provide a modest repeat-run consistency check for this specific synthetic value-only workbook and openpyxl version; they do not establish a general performance distribution, a production capacity limit, or behavior on CODAL source workbooks. The one-byte file-size difference also indicates the generated XLSX package is not byte-identical between runs, so the earlier repeatability finding remains correctly scoped to two loads of the same immutable bytes within one run, not byte-for-byte deterministic fixture generation across runs.

The optional Calamine section reports `enabled: false` because `python_calamine` remains unavailable in the executing interpreter. Thus no comparative timing or memory result exists. The owner has not been asked to change project dependency declarations; package availability remains an optional environment decision. The source-workbook validation gap also remains open. These results were supplied by the owner in `reply.md`; the assistant did not execute the utility, benchmark, or tests.


## 7.8 Source-workbook evidence crosswalk (Markdown audit reports only)

This section evaluates the source-workbook evidence already transcribed in repository reports. The assistant did **not** open or inspect any XLSX file. The observations below are attributed to the existing audit reports, principally `DB-AUD-002_REAL_EXCEL_TEMPORAL_AUDIT.md` and `parsian_periodic_report_1.md`.

### 7.8.1 Evidence inventory

| Workbook evidence documented in Markdown | Reported structure | Reader implications |
|---|---|---|
| `cheshme.xlsx` | One visible worksheet; used range A1:V222; 76 merged ranges; no formulas, hidden rows/columns, or structured tables. Multiple portfolio, dividend, income, and investment tables coexist. | Must expose merged ranges and preserve local table/caption context; a worksheet is not equivalent to one table or one period. |
| `fzar.xlsx` | One visible worksheet; A1:Z63; 36 merged ranges; no formulas, hidden rows/columns, or structured tables. Production/sales, purchases, energy, and currency blocks use different grouped column layouts. | Must preserve multi-row merged headers and column coordinates; grouped measure and temporal labels must not be flattened or globally inherited. |
| `fzar2.xlsx` | One visible worksheet; A1:Z874; 168 merged ranges; no formulas, hidden rows/columns, or structured tables. Formal statements and appended schedules coexist; period labels differ between local tables. | Must support a large used range, multiple independent tables, and local temporal context; workbook-title period must not override table-local headers. |
| `samanBank.xlsx` | One visible worksheet; A1:M489; 103 merged ranges; no formulas, hidden rows/columns, or structured tables. Many independent tables include repeated date pairs, balance/flow/forecast labels, and row-level investee dates. | Must preserve row/column axes and distinguish dates in row attributes from column-period evidence. |
| `excel/parsian_periodic.xlsx` as described in `parsian_periodic_report_1.md` | One visible worksheet named `Recovered_Sheet1`; A1:L411; 101 merged ranges; no formulas, hidden rows/columns, structured tables, charts, images, or comments reported. Multiple formal statements and management schedules coexist. | Adds a formal interim financial-report example with dense merged headers and multiple statement/schedule contexts; supports the same normal-mode structural requirements. |

**Evidence boundary:** the first four workbook descriptions come from DB-AUD-002, while the Parsian example comes from its separate Markdown inspection report. These are report-derived observations, not a fresh independent inspection in DB-AUD-008. The Parsian report itself notes that the workbook body does not conclusively identify the reporting entity; the filename must not be used as issuer proof.

### 7.8.2 Capability fit against observed source patterns

| Observed requirement | openpyxl normal mode | Assessment |
|---|---|---|
| One worksheet containing many independent table regions | Cell-addressable worksheet model | Suitable as the low-level reader; table segmentation remains a separate deterministic layer, not a library feature to assume. |
| Merged and multi-level headers (present in all five documented examples) | Worksheet merged-range metadata and cell coordinates | Direct fit; preserve anchor/inherited relationships in the observation DTO. |
| Different period structures within one worksheet | Cell-level values, coordinates, and local ranges | Suitable to expose evidence; temporal interpretation remains outside the reader. |
| Sparse cells, row/column labels, and row-level dates | Cell-oriented access | Suitable; do not infer semantic role from cell type or date formatting. |
| Formula expression and cached value | Coordinated `data_only=False` and `data_only=True` views | Required by DTO even though none of these five reports records formula cells. |
| Hidden worksheets/rows/columns and structured tables | Workbook/worksheet metadata and table APIs | Required defensive capability; the five source reports do not demonstrate these features. Synthetic owner-run fixture observations provide limited library-level evidence. |
| Workbook date epoch | Workbook epoch metadata | Required technical context; the owner-run synthetic comparison covered 1900 and 1904 epochs, not the source reports' Jalali period semantics. |
| Exact numeric XML lexical token | Ordinary `cell.value` is not sufficient | Open issue: synthetic evidence showed `123.45` as the library scalar while the worksheet XML token was `123.4500`. If exact lexical representation is required, add a narrow read-only XML-token observation alongside openpyxl; do not infer it from number format. |
| Large worksheet behavior | Normal-mode synthetic benchmark only | Two owner runs at 20,000 rows were close, but do not establish source-workbook capacity or a general performance guarantee. |

### 7.8.3 Reader-profile conclusion

The five documented workbook patterns strengthen the case for **openpyxl normal (non-read-only) mode as the V1 baseline observation reader**. The common observed complexity is not multi-sheet or formula-heavy content; it is dense merged headers and many semantically independent tables within one worksheet. openpyxl's cell-addressable model and merged-range support align directly with that observed shape.

This is an approved bounded V1 reader-profile decision, not a claim that the library alone detects or interprets tables. The adapter/observation layer must still preserve multiple candidate table regions, row and column axes, local captions, merged-cell inheritance, cell coordinates, and unresolved ambiguity. It must not assign FinancialPeriod, metric, unit, or issuer identity.

The existing evidence does **not** justify switching to Calamine or adding it as a production dependency. Its benchmark remains optional and has not run because the owner's reported interpreter did not have `python_calamine`. Nor does the evidence justify selecting openpyxl read-only mode; its structural coverage remains unproven for this DTO.

**Remaining technical qualification:** decide whether raw worksheet XML numeric tokens (including trailing zeros) are part of the required transient observation contract. If yes, implement a small, read-only OOXML supplement keyed by worksheet and cell coordinate; keep openpyxl as the primary workbook model. This is not authorization to change production code or the DTO now.

### 7.8.4 Scope and completion status

- Source evidence validation against the existing Markdown reports: **completed for the five documented examples**, subject to the reports' own accuracy and without direct XLSX reinspection.
- Baseline reader profile: **openpyxl normal mode + read-only OOXML numeric-token sidecar**.
- Calamine comparative benchmark: not required for V1; revisit only if representative production-scale measurements or format requirements justify it.
- Multi-sheet, formula-cache, hidden-content, and structured-table behavior: not evidenced by the five source workbooks; retain synthetic coverage and explicit diagnostics.
- Numeric XML lexical fidelity: **resolved — preserve transiently; do not persist raw rows**.
- No production adapter, Python DTO, ORM, schema, migration, or data was changed. No package was installed. No test or benchmark was run by the assistant.


### 7.8.5 Final V1 profile decision

**Selected profile:**

1. Use `openpyxl` in normal (non-read-only) mode as the primary workbook/worksheet/cell reader.
2. Read formula and cached-value views from the same immutable input bytes when formulas are present; never calculate formulas.
3. Preserve workbook epoch, worksheet order/state, merged ranges, cell coordinates, cell types, number formats, and explicit structural diagnostics.
4. Add a narrow read-only OOXML pass to obtain original numeric `<v>` tokens keyed by worksheet and cell coordinate. Use these tokens as the exact lexical input for Decimal parsing where applicable; retain the typed openpyxl value as a parallel observation. This sidecar must not become a general raw-row archive.
5. Keep table segmentation, header-axis construction, semantic interpretation, temporal resolution, and admission outside the library reader.
6. Do not add `python-calamine` or `pandas` as V1 observation dependencies. Reconsider only with measured need.

**Task 030 completion:** the reader capability assessment and bounded profile selection are complete. This does not authorize production adapter/DTO implementation; those remain governed by their own tasks and contracts.


### 7.9 Owner-confirmed text-only V1 source contract (2026-11-15)

The owner confirms that all CODAL XLSX input files contain no formulas and that every populated cell is text-only. This confirmation supersedes the formula/cache and numeric-typed-cell assumptions in the earlier feature inventory and profile notes.

**Final V1 reader profile:**

- `openpyxl` normal mode, one structural/text observation pass.
- Preserve each populated cell's literal string exactly; do not normalize Persian/Arabic digits, separators, whitespace, signs, or punctuation in the reader.
- Preserve blanks as blanks; never coerce blank to zero or empty string.
- A populated non-text cell, formula, or Excel error is a contract violation: emit an error diagnostic and reject the report; do not coerce or read cached formula values.
- No formula/cache dual pass and no OOXML numeric-token sidecar.
- Parse numeric-looking/date-looking strings only in the later interpretation/validation layer using approved rules.
- Retain merged ranges, worksheet visibility/order, cell coordinates, and structural diagnostics. Table segmentation remains a separate deterministic layer.

The previously documented synthetic formula/cache and XML numeric-token spike remains historical capability evidence only; those capabilities are not part of the V1 reader contract. No additional package is required. This amendment does not authorize production persistence changes.



---

### Absorbed: DB_DES_007_EXCEL_SOURCE_OBSERVATION_DTO_CONTRACT.md

> **Historical reference/status as of 2026-11-21:** Any PDF extraction implementation, test command, corpus, or pre-retirement status described here is superseded. Excel/CSV are the supported file inputs, and CODAL PDF extraction is retired. See database/reports/DB_CODAL_RETIRE_001_EXCEL_CSV_ONLY_RETIREMENT.md.

# DB-DES-007 — Excel Source Observation DTO Contract

**Date:** 2026-11-15  
**Status:** DONE — logical DTO contract and V1 observation implementation acceptance reconciled in Section 18; table-region detection remains a separate Task 033.  
**Scope:** CODAL Excel ingestion V1. This is a logical contract, not a Python API, ORM model, physical schema, or migration specification.

## 1. Purpose and boundary

Define the information that an Excel adapter must expose to the interpretation layer without prematurely deciding financial meaning. The DTO must preserve enough transient workbook structure to resolve:

- source workbook and worksheet context;
- table boundaries and multi-level row/column headers;
- source Header paths separately from row labels and cell values;
- value candidates and their source temporal context;
- formula/cache status, blankness, numeric representation, and source unit/basis clues;
- structural diagnostics needed to explain an unresolved candidate.

The adapter observes workbook content. It does **not** decide company identity, report type, Standard Database Header, FinancialMetric, approved dimensions, financial period, audit/restatement status, or whether a value is in scope. Those decisions belong to later, versioned interpretation and validation stages.

The DTO is transient and in-memory. It is not a new persistence model and does not authorize raw-row archival.

## 2. Design principles

1. **Structure before semantics:** preserve worksheet/table/row/column relationships; do not flatten a workbook into unrelated label/value pairs.
2. **One workbook, many contexts:** a report may contain multiple tables and multiple actual periods. A workbook-level `period_id` is prohibited as the sole temporal assignment.
3. **Literal source evidence:** preserve source text as observed. Normalized text may be supplied as a separate helper value but must never replace the literal.
4. **No semantic guessing:** the adapter must not infer metric, unit, currency, YTD, standalone quarter, actual/forecast/plan, stock/flow, or out-of-scope status from position or numeric shape.
5. **No formula execution:** use cached formula results only. Never evaluate workbook formulas in the adapter.
6. **No implicit zero:** blank, missing, formula-without-cache, text, numeric zero, and invalid numeric content are distinct states.
7. **No durable cell locator requirement:** coordinates are transient diagnostics, not mandatory persisted fact provenance.
8. **Deterministic parsing:** identical workbook bytes and adapter/profile version should yield the same observation structure.
9. **Whole-file admission:** later interpretation validates every in-scope candidate before any canonical write; unresolved in-scope ambiguity rejects the entire ingestion unit.

## 3. Logical DTO envelope

The adapter returns one immutable logical `WorkbookObservation` envelope containing:

| Component | Required content | Notes |
|---|---|---|
| Source identity | source kind, source identity/reference, SHA-256 content fingerprint, byte length when available | Fingerprint supports replay/audit; it does not alone prove economic revision identity. |
| Adapter provenance | adapter name/version, workbook profile/parser version | Exact versions are captured in run audit. |
| Workbook metadata | workbook format, date system if exposed by library, calculation mode if exposed | Metadata is evidence only; never a substitute for source-reported financial period. |
| Worksheet observations | ordered worksheet list, literal name, visibility/state, stable ordinal | Do not assume fixed sheet names or ignore hidden sheets without an approved rule. |
| Table observations | candidate table regions, structural confidence/status, row/column bounds | Boundaries may be explicit or unresolved; ambiguity must remain explicit. |
| Cell observations | sparse observed cells and relevant blank candidates | No need to materialize every empty cell in a large sheet. |
| Diagnostics | warnings, unsupported feature markers, parse errors | Diagnostics are transient until summarized into IngestionRun. |

The envelope also carries caller-supplied acquisition metadata separately from workbook-derived observations. User-supplied company/ticker/report-type hints are claims to validate, not proof of identity.

## 4. Structural observation DTOs

### 4.1 WorksheetObservation

Required logical attributes:

- worksheet ordinal and literal name;
- visibility/state (visible, hidden, very-hidden, or unknown if the library cannot distinguish);
- used-range bounds as reported by the workbook library;
- merged-cell ranges;
- table regions and structural diagnostics.

Worksheet order is evidence, not a semantic mapping rule. A hidden sheet is not automatically excluded.

### 4.2 TableObservation

A table candidate represents a contiguous or otherwise structurally identified region that may contain one or more financial blocks.

Required attributes:

- transient worksheet reference;
- transient bounding range;
- detection method/version;
- structural status: resolved, candidate, or ambiguous;
- header-band observations;
- row observations and column observations;
- optional title/caption text and nearby context;
- warnings for merged, repeated, nested, or discontinuous structures.

A worksheet may contain multiple tables. A table may have multi-row headers. A visual page heading or wrapper title must not automatically replace the actual table identity.

### 4.3 HeaderPathObservation

For each relevant row/column axis, preserve the ordered hierarchy of literal header fragments, including:

- literal text per level;
- source cell references/ranges (transient);
- merged-cell inheritance relationship, if applicable;
- whether a level is explicit, inherited from a merged cell, blank, or unresolved.

Do not concatenate levels irreversibly. A derived display path may be provided in addition to the individual levels.

Row-axis labels and column-axis headers are distinct. A source Header mapped to a Standard Database Header does not by itself identify the Metric represented by each numeric cell.

### 4.3.1 Orthogonal header axes — evidence-driven refinement

DB-AUD-007 shows that a single linear header path is insufficient as the only representation for complex tables. Preserve these header dimensions independently, while retaining their structural relationships and source references:

- **Group hierarchy:** parent headers grouping one or more leaf columns, whether merged or unmerged.
- **Measure hierarchy:** quantity, rate, amount, count, percentage change, balance, and other literal measure labels.
- **Temporal hierarchy:** date/date-range phrases, fiscal-year labels, cumulative/standalone wording, and comparative qualifiers.
- **Presentation qualifiers:** actual, forecast, plan, correction, restatement, estimate, and other literal qualifiers.
- **Row-axis hierarchy:** row labels, category groups, unit labels, and entity attributes.

A leaf cell may inherit fragments from multiple axes. Keep literal fragments and their source references separate; a derived display path is optional and must not replace the original fragments. Dates found in row-level investee attributes, captions, or footnotes are not automatically column-period descriptors.

Temporal, measure, and presentation evidence are orthogonal. The adapter must not collapse them into one semantic header string or resolve their economic meaning.

### 4.4 RowObservation

Required logical attributes:

- transient row ordinal/range;
- literal row-label fragments and their hierarchy;
- row role only as an observation (e.g. explicit label text, indentation/style hints), not a final economic classification;
- parent/child structural relationship when detectable;
- cells associated with the row;
- optional outline/group level and merged-label context.

The adapter must not classify a row as detail, subtotal, total, summary, forecast, rate, stock, or flow solely from formatting or indentation. Those are interpretation-stage decisions supported by approved rules.

### 4.5 CellObservation

Each relevant cell observation preserves:

- transient coordinate;
- raw cell value/type as exposed by the library;
- literal text where present;
- formula expression where present (diagnostic only);
- cached result and cached-result availability for formula cells;
- number format/style identifier where available;
- blankness/value state;
- merged-cell membership/anchor relationship;
- source row and column observation references.

Logical value states must distinguish at least:

- `PRESENT_NUMERIC`
- `PRESENT_TEXT`
- `BLANK`
- `FORMULA_CACHED_NUMERIC`
- `FORMULA_CACHED_TEXT`
- `FORMULA_NO_CACHE`
- `ERROR_VALUE`
- `UNSUPPORTED_OR_UNREADABLE`

These are adapter observation states, not canonical FinancialFact states. A cached formula result is still a source-reported workbook value; the formula must not be recomputed by the application.

## 5. Candidate value context

The interpretation layer may construct a transient `ValueCandidate` from a cell plus its row, column, table, and worksheet context. It must retain references to the underlying observations until admission is complete.

A ValueCandidate must be able to carry:

- source cell observation;
- row Header/label hierarchy;
- column Header hierarchy;
- table and worksheet context;
- nearby caption/footnote context when relevant;
- raw numeric/text value and parse status;
- literal unit/currency/scale clues from source labels or workbook metadata;
- candidate temporal descriptors from the column/row context;
- candidate presentation role (Actual, Forecast, Plan, comparative, etc.) as unresolved evidence;
- diagnostics and ambiguity markers.

The candidate is not yet a FinancialFact. In particular, it must not contain an invented `metric_id`, `period_id`, canonical unit, or dimension identity before the relevant standards resolve them.

## 6. Temporal context — mandatory per candidate

A workbook may publish several periods side by side, including current YTD, prior-year comparative, prior full year, and forecast columns. Therefore:

- temporal descriptors are attached to each candidate value, not just to the workbook or report;
- preserve literal date/period labels and their header hierarchy;
- distinguish source-reported date endpoints from inferred fiscal labels;
- allow multiple candidates from one table to resolve to different FinancialPeriod identities;
- preserve whether the source explicitly labels a value as cumulative/YTD or standalone, while leaving unresolved cases ambiguous;
- do not infer a quarter by subtracting adjacent values or by relying on column order;
- do not assume the company's fiscal year begins on Farvardin 1;
- instant/duration, actual start/end Jalali dates, months_length, fiscal year/quarter, and is_ytd are assigned only by temporal interpretation under DB-DES-003.

If the period context for an in-scope candidate cannot be resolved, the whole report is rejected. The DTO must not silently attach a workbook-level default period.

## 7. Numeric and unit fidelity

The adapter preserves the source numeric representation without converting it to the final canonical integer.

- Numeric parsing uses Decimal in the interpretation/validation layer; binary floating-point conversion is not an acceptable canonical parsing path.
- Do not round in the adapter. The approved Decimal → signed 64-bit SQLite INTEGER conversion with one ROUND_HALF_UP occurs once at canonical validation.
- Preserve literal unit/currency/scale clues; do not multiply/divide by 1,000, 1,000,000, or convert Toman/Rial based on number format or magnitude.
- The sole approved automatic unit conversion is the separately specified FX Toman×10→Rial exception; it does not apply to CODAL financial observations.
- Blank is not zero. Zero is valid only when explicitly source-reported. ZERO_FALLBACK remains narrowly limited to product sales amount under the existing approved rule and must be distinguishable from source zero.
- Percentages, ratios, quantities, rates, money, and counts must remain distinguishable; do not coerce every numeric cell to a currency amount.

## 8. Interpretation-stage responsibilities

The following sequence consumes the DTO; no stage may be collapsed into fuzzy matching:

1. Resolve company identity and its single industry from trusted input/source metadata.
2. Resolve ReportType as MONTHLY_ACTIVITY or PERIODIC_FINANCIAL.
3. Select the exact approved company/industry/report-family extraction standard version.
4. Resolve worksheet/table structure and source Header → Standard Database Header mappings.
5. Resolve row/column roles and each in-scope value candidate to Metric plus approved value-defining dimensions.
6. Resolve Actual/Forecast/Plan and source audit/restatement metadata independently.
7. Resolve each candidate's actual Jalali FinancialPeriod and INSTANT/DURATION/YTD semantics.
8. Parse and validate value, unit, currency, basis, NULL/zero state, integer bounds, and any specifically approved conversion.
9. Detect same-identity duplicates and payload conflicts across the entire workbook.
10. Admit the entire unit or reject it. Only explicitly out-of-scope content under the exact versioned standard may be skipped.

An unknown or ambiguous in-scope candidate is not an adapter warning that can be ignored. It is a hard report-level admission failure unless resolved before ingestion.

## 9. Persistence boundary

The DTO and all raw observations are transient. The target database stores only accepted canonical facts and minimum operational provenance under DB-DES-001/005/006.

Not persisted as a general archive:

- raw worksheet rows/cells;
- source Header strings as permanent raw facts;
- formulas or cached cell values as raw archive;
- workbook formatting/style payload;
- mandatory per-fact sheet/row/cell locators.

Persisted canonical provenance remains: ReportVersion, actual FinancialPeriod, FinancialMetric, approved dimensions, exact extraction/mapping standard version, canonical value/state, source unit/basis and required source/revision/publication metadata. IngestionRun retains operational counts, versions, source fingerprint/identity, errors and warnings.

## 10. Rejection and diagnostics

The DTO must support diagnostics that identify the unresolved worksheet/table/row/column candidate during the active run. Diagnostics may include transient coordinates for user-facing correction.

Hard reject the whole file for:

- unresolved company/industry/report type;
- unknown or ambiguous in-scope Header, Metric, dimension, temporal meaning, unit, basis, or value;
- formula without usable cached result where the cell is required;
- invalid numeric value or signed 64-bit overflow;
- conflicting duplicate canonical identity;
- unsupported workbook feature that prevents reliable interpretation of an in-scope region.

Explicitly out-of-scope content may be skipped only under a versioned approved standard. Do not create OTHER, UNKNOWN, or generic catch-all mappings.

## 11. Explicit non-goals and open decisions

This contract does not select or mandate:

- production Python DTO/reader implementation (the companion design selects immutable standard-library dataclasses);
- a specific Excel library (selected separately by DB-AUD-008);
- exact table-detection algorithms;
- physical ORM classes, database tables, columns, or migrations;
- permanent raw staging or workbook archival;
- final mapping content for any company beyond already approved standards;
- automatic inference from color, number format, formulas, position, or workbook filename;
- PDF compatibility or PDF ingestion support.

Before implementation, validate the contract against representative real Excel workbooks, including multi-level headers, merged cells, multiple tables per worksheet, formula cached values, comparative periods, YTD and standalone values, and blank/error cells. The actual XLSX files have not been inspected as part of this task; this report defines the DTO contract from approved architecture and existing Markdown evidence only.

## 12. Acceptance criteria and status

DB-DES-007 is PARTIAL until all of the following are satisfied:

1. DTO preserves workbook/sheet/table/row/column hierarchy without flattening.
2. Every value candidate retains its own temporal and presentation context.
3. Literal labels and numeric source values remain distinct from interpreted/canonical fields.
4. Formula cached-result status, blanks, explicit zero, and invalid cells are distinguishable.
5. Adapter does not infer metric, dimensions, units, periods, or scope.
6. Transient source observations are not persisted as raw-row archives.
7. Group, measure, temporal, presentation and row-axis header evidence remain independently observable.
8. Whole-file validation and DB-DES-005 atomicity are supported.
9. Representative workbook evidence validates the DTO shape.
10. Implementation and user-run tests demonstrate deterministic extraction and rejection behavior.

**Current result:** logical DTO contract drafted; no adapter, DTO code, ORM, schema, migration, data, or tests changed. Tests were not run.


## 13. Companion Python DTO design

The logical contract is now accompanied by `reports/DB_DES_007_PYTHON_DTO_DESIGN.md`, which specifies the concrete immutable Python observation types, stable transient references, orthogonal header axes, value/formula states, OOXML numeric-token sidecar, diagnostic model, and reader/interpretation boundary. The design uses Python 3.12 standard-library frozen/slots dataclasses and immutable tuples; it does not introduce Pydantic or a new dependency.

The reader profile is selected separately in DB-AUD-008: openpyxl normal mode plus a narrow read-only OOXML numeric-token sidecar. The DTO design remains transient and does not authorize raw-row persistence.

**Status remains PARTIAL:** the design is complete, but DTO/reader implementation, table-region candidate detection, additional authorized source evidence, and user-run acceptance tests remain open. No production code or tests were changed/run in this design step.


## 14. Owner-confirmed text-only V1 input amendment (2026-11-15)

The owner confirms that CODAL XLSX inputs contain no formulas and that all populated cells are stored as text. This is now the normative V1 source contract and supersedes formula/cache and native numeric-cell assumptions in earlier sections:

- Populated cells must be text cells; preserve literal text exactly.
- Blank remains distinct from text and from zero.
- Numeric-looking/date-looking strings are not parsed or normalized by the reader; parsing occurs in the interpretation/validation layer.
- Numeric-typed, boolean, date-typed, formula, or Excel error cells violate the contract. The reader emits a stable error diagnostic and the whole report is rejected; no coercion or cached-value fallback is allowed.
- Formula expression/cache fields and raw OOXML numeric-token extraction are removed from the V1 DTO/reader boundary.
- openpyxl normal mode remains the selected reader; one structural/text pass is sufficient.

The companion concrete DTO design is `reports/DB_DES_007_PYTHON_DTO_DESIGN.md`; initial immutable runtime types now exist in `src/ingestion/excel/dto.py`. Implementation of the structural/text reader, table-region detection, and owner-run validation remains open. Raw observations remain transient and are never persisted.


Initial DTO implementation and owner-run test definitions are now present in `src/ingestion/excel/dto.py`, `src/ingestion/excel/__init__.py`, and `src/tests/test_excel_observation_dto.py`. The tests are authored but have not been run by the assistant. The structural/text reader and table-region detector remain separate implementation work.


## 15. DTO implementation validation (2026-11-15)

The immutable text-only DTO implementation and package exports for DB-ING-004 / Task 031 are complete. The owner ran `pytest src/tests/test_excel_observation_dto.py -q` and reported **13 passed in 2.49s**. The assistant did not execute tests. This validates the DTO-level invariants covered by that test module; it does not validate XLSX reading, workbook structure extraction, table-region detection, or whole-file rejection behavior. Those remain in the next implementation task (DB-ING-005 / Task 032).

## 16. Structural/text reader implementation increment (2026-11-15)

The first implementation of the V1 openpyxl reader is available in `src/ingestion/excel/reader.py`, with public exports in `src/ingestion/excel/__init__.py`. It produces the transient `WorkbookObservation`, records source SHA-256 and reader provenance, preserves worksheet order/visibility, used ranges, merged ranges, sparse text/blank cells, and row/column references. Declared Excel structured tables are observed as explicit table structures.

A populated numeric, boolean, date-typed, formula, or error cell produces a stable error diagnostic. After scanning all worksheets, the reader raises `ExcelSourceContractError` with the complete observation so the ingestion unit can reject the whole report. No text normalization, numeric/date parsing, semantic mapping, formula evaluation, or persistence is performed.

Owner-run tests are authored in `src/tests/test_excel_source_reader.py`; the assistant did not execute them. Visual financial table segmentation is not inferred by this reader and is tracked separately as DB-ING-006 / Task 033. Implementation details, provisional resource limits, and acceptance status are recorded in `reports/DB_ING_005_EXCEL_SOURCE_READER_IMPLEMENTATION.md`. Task 032 remains PARTIAL pending owner-run validation.


### 16.1 Reader test finding and correction (2026-11-15)

The owner-run combined DTO/reader suite returned **21 passed, 5 failed**. Each failure traced to one missing import of `DiagnosticSeverity` in the reader, preventing the intended non-text/error diagnostic and whole-report rejection path from completing. The import has been added. This is a code correction only; Task 032 remains PARTIAL pending owner rerun. The assistant did not execute tests.


### 16.2 Final reader validation (2026-11-15)

After the reader import correction, the owner reran the combined DTO and reader tests and reported **26 passed in 1.35s**. Task 032 / DB-ING-005 is complete. Visual financial table-region detection remains outside this reader and is tracked as Task 033 / DB-ING-006. The assistant did not execute tests.


## 17. Clarification of the owner-confirmed literal-value contract (2026-11-15)

The earlier wording in Section 14 ("text-only") was an imprecise interpretation of the owner's intent and is superseded by this clarification.

The owner's intended rule is that populated cells contain **direct literal values, not formulas**. "Text" was used in the everyday sense of cell content, not as a requirement that Excel's storage type be string.

Normative interpretation for the V1 reader:
- Literal text cells are accepted and preserved exactly.
- Literal numeric cells (including positive, negative, integer, decimal, and zero values) are accepted and preserved in their observed numeric type/value. The reader must not stringify, parse, round, normalize, or infer financial meaning.
- Blank remains distinct from empty text and numeric zero.
- Formula cells are prohibited and must cause whole-workbook rejection with deterministic diagnostics. Formula expressions/cached results are not evaluated or used.
- Excel error cells and unsupported cell kinds remain rejected. Boolean and date-typed cell handling is not broadened by this clarification; if representative inputs require those cell types, obtain an explicit owner decision before accepting them.
- Formula/cache dual-pass handling and the OOXML numeric-token sidecar remain out of V1 scope. Numeric observations use the value exposed by the selected openpyxl reader profile; precision/semantic interpretation belongs to later validation and interpretation, not this structural reader.

The implementation uses distinct DTO states `PRESENT_TEXT` and `PRESENT_NUMBER`, with `numeric_value` retaining the observed int/float. The visual table detector counts both states as populated literal cells. This clarification corrects the earlier misunderstanding; it is **not a change to the owner's original intent**.


## 18. Completion reconciliation — 2026-11-19

**Superseding status: DONE for the DB-DES-007 logical observation DTO contract and its V1 implementation acceptance.** The earlier PARTIAL status in Sections 12–13 predated the separately tracked implementation work and is superseded by this reconciliation.

Evidence:
- The concrete immutable DTO implementation is present in `src/ingestion/excel/dto.py`, including independent header axes/fragments, row and column observations, cell value states, diagnostics, worksheet/table observations, and workbook envelope.
- The openpyxl reader is present in `src/ingestion/excel/reader.py`; its contract preserves literal text and native numeric values, blank-vs-zero distinction, worksheet order/visibility, merged ranges and source fingerprint, and rejects unsupported populated cell kinds at workbook scope.
- Owner-run validation for the combined DTO/reader suite is recorded as 36 passed in 3.01s in the Master Packet; the final reader implementation report separately records 26 passed in 1.35s. These are owner-reported results; the assistant did not execute tests.
- Owner-run Reader acceptance across the five available real workbooks is recorded in Master Packet Task 032. The report-3 OOXML audit additionally supplies direct structural/value evidence for the Parsian sample, subject to its documented workbook-version/hash limitation.
- The owner-confirmed V1 amendment is literal direct values only; formulas are prohibited. Native numeric cells are allowed. Boolean, date-typed and Excel error cells remain unsupported unless separately approved.

**Scope boundary:** visual financial table segmentation, company template extraction/matching, bounds approval and cross-period drift are not DB-DES-007 deliverables; they remain in DB-ING-006 / Task 033. No claim is made that a production financial template or semantic mapping has been approved.

No ORM, schema, migration, database or financial ingestion behavior was changed by this completion reconciliation.



---

### Absorbed: DB_DES_007_PYTHON_DTO_DESIGN.md

> **Historical reference/status as of 2026-11-21:** Any PDF extraction implementation, test command, corpus, or pre-retirement status described here is superseded. Excel/CSV are the supported file inputs, and CODAL PDF extraction is retired. See database/reports/DB_CODAL_RETIRE_001_EXCEL_CSV_ONLY_RETIREMENT.md.

# DB-DES-007A — Python DTO Design for Excel Source Observations

**Date:** 2026-11-15  
**Status:** DTO runtime types and the openpyxl structural/text reader are implemented and owner-run validated; visual table-region detection remains open.  
**Related contracts:** `DB_DES_007_EXCEL_SOURCE_OBSERVATION_DTO_CONTRACT.md`, `DB_AUD_008_EXCEL_LIBRARY_CAPABILITY_ASSESSMENT.md`, DB-DES-006.  
**Scope:** Transient CODAL Excel observations V1. This is not an ORM model, persistence schema, or migration.

## 1. Owner-confirmed source contract

The owner confirms that the XLSX input files contain no formulas and that all populated cells are text-only. This is a normative V1 input constraint.

- Every populated cell must be a literal text cell.
- Blank cells remain blank; blank is not zero and is not an empty string.
- Numeric-looking strings, dates, Persian digits, separators, and units remain exactly as source text.
- The reader performs no digit normalization, trimming, locale parsing, Decimal parsing, date conversion, unit conversion, or formula evaluation.
- Any populated non-text cell, formula cell, or Excel error cell violates the contract and must produce a deterministic error diagnostic. Never coerce it to text.
- Numeric/date interpretation occurs downstream under approved, versioned rules.
- A future workbook format with numeric-typed cells or formulas requires an explicit contract revision and new evidence.

Consequently, formula/cache DTO fields and the OOXML numeric-token sidecar are not part of V1. The text cell itself is the authoritative lexical source.

## 2. Implementation decisions

1. Use Python 3.12 standard-library `dataclasses`, `enum.StrEnum`, and immutable tuples. No Pydantic or additional dependency.
2. DTOs are immutable snapshots: `@dataclass(frozen=True, slots=True)`.
3. Keep reader observations separate from semantic interpretation. The reader does not assign company, industry, ReportType, Standard Database Header, Metric, dimensions, FinancialPeriod, audit/restatement rank, Actual/Forecast/Plan, or scope.
4. Preserve literal worksheet names, source text, merged ranges, cell coordinates, and row/column context.
5. Use 1-based worksheet, row, column, and table ordinals; A1 coordinates are also retained.
6. Keep the source bytes immutable during reading and compute SHA-256 over those exact bytes.
7. Use openpyxl normal mode. Do not add a second XML value parser.
8. DTOs and raw observations are transient; never persist raw worksheet rows/cells.

## 3. Module boundary

Implemented:
```text
src/ingestion/excel/
    __init__.py
    dto.py
```

Planned:
```text
src/ingestion/excel/
    reader.py          # openpyxl normal-mode structural/text observation
    diagnostics.py     # stable diagnostic codes/helpers
    table_regions.py  # deterministic candidate table-region detection
```

The reader returns one `WorkbookObservation`. It does not return canonical facts or fully interpreted `ValueCandidate` objects.

## 4. Type model

### 4.1 Enums

- `WorkbookDateSystem`: `WINDOWS_1900`, `MAC_1904`, `UNKNOWN` (metadata only; never used to interpret text values).
- `WorksheetVisibility`: `VISIBLE`, `HIDDEN`, `VERY_HIDDEN`, `UNKNOWN`.
- `StructureStatus`: `RESOLVED`, `CANDIDATE`, `AMBIGUOUS`, `UNSUPPORTED`.
- `CellValueKind`: `PRESENT_TEXT`, `BLANK`, `UNEXPECTED_NON_TEXT`, `ERROR_VALUE`.
- `HeaderAxisKind`: `GROUP`, `MEASURE`, `TEMPORAL`, `PRESENTATION`, `ROW_LABEL`, `UNIT_OR_BASIS`, `UNCLASSIFIED`.
- `FragmentPresence`: `EXPLICIT`, `MERGED_INHERITED`, `BLANK`, `UNRESOLVED`.
- `DiagnosticSeverity`: `INFO`, `WARNING`, `ERROR`.

### 4.2 Primitive references and ranges

- `CellRef`: worksheet ordinal, A1 coordinate, 1-based row index, 1-based column index.
- `CellRange`: inclusive 1-based min/max row and column plus optional original A1 range.
- `TableObservation` is identified by worksheet ordinal + table ordinal.
- Worksheet names are literal evidence, not stable identifiers across workbooks.

### 4.3 Source and reader provenance

`SourceArtifactObservation` carries caller reference, display filename, format, SHA-256, and byte length. Filename is not issuer identity or revision identity.

`ReaderProvenance` carries reader name/version, profile name/version, and DTO schema version. No OOXML token-reader version exists in V1.

### 4.4 Workbook and worksheet

`WorkbookMetadataObservation` contains optional non-semantic workbook metadata and diagnostics. It must not infer issuer, report period, fiscal year, or publication date.

`WorksheetObservation` preserves ordinal, literal name, visibility, used range, merged ranges, declared Excel tables, table candidate ordinals, and diagnostics. Hidden and very-hidden worksheets remain observable; exclusion is a later explicit rule.

### 4.5 Table and header observations

`TableObservation` preserves worksheet/table identity, bounds, detection method/version, structural status, title fragments, header rows/columns, row/column references, and diagnostics.

A declared Excel structured table and a visually inferred financial table are distinct observations. A worksheet may contain multiple independent table candidates. Ambiguous boundaries remain ambiguous; never guess.

Each `HeaderFragmentObservation` preserves literal text, source cell references, hierarchy level, explicit/inherited/blank/unresolved state, merge anchor, and axis. `HeaderAxisObservation` groups fragments along one independent axis.

The independent axes are:
- group hierarchy;
- measure hierarchy;
- temporal hierarchy;
- presentation qualifiers;
- row-label hierarchy;
- unit/basis clues.

Do not irreversibly flatten these into one header string. Structural axis assignment is not final financial interpretation.

### 4.6 Row and column observations

`RowObservation` preserves worksheet ordinal, row index, label fragments, parent row, outline level, cell references, and diagnostics.

`ColumnObservation` preserves worksheet ordinal, column index, header axes, cell references, and diagnostics.

Indentation, style, position, and outline level are structural evidence only. They do not classify detail/subtotal/total, stock/flow, rate, forecast, or other financial semantics.

### 4.7 Cell observation — text-only

`CellObservation` carries:
- `cell_ref`;
- `value_kind`;
- literal openpyxl `data_type`;
- `text_value` only for `PRESENT_TEXT`;
- `unexpected_value` only when a populated non-text value violates the contract;
- merged-range and merged-anchor references;
- diagnostics.

Rules:
- Preserve source text exactly, including whitespace, Persian/Arabic digits, punctuation, separators, and signs.
- Never turn a numeric, boolean, date-typed, formula, or error cell into a string to make it pass.
- Formula cells are `UNEXPECTED_NON_TEXT` and cause an error diagnostic; there is no formula/cache state in this DTO.
- Error cells use `ERROR_VALUE` and preserve their error token for diagnostics.
- Blank cells are materialized only where structurally relevant; do not create every empty cell in a sparse range.

### 4.8 Diagnostics

`Diagnostic` carries stable code, severity, concise message, optional worksheet/table/cell reference, and immutable scalar details. Programmatic behavior depends on the code, not message wording.

### 4.9 Workbook envelope

`WorkbookObservation` contains source artifact, reader provenance, workbook metadata, ordered worksheets, tables, rows, columns, cells, and diagnostics.

One envelope describes exactly one immutable source byte sequence and one reader/profile version. It contains no canonical IDs or persistence objects.

## 5. Interpretation boundary

A later interpretation layer may construct a `ValueCandidate` referencing the source cell, row, column, table, worksheet, captions/footnotes, temporal evidence, presentation evidence, and diagnostics.

It must not assign Metric, dimensions, canonical unit, currency, FinancialPeriod, ReportType, issuer identity, or scope inside the reader DTO. These are resolved only by approved, versioned interpretation rules.

Text-to-number/date parsing is downstream. Numeric-looking strings are not automatically numeric merely because their characters resemble digits. The interpretation layer uses the approved Jalali/date and Decimal parsing rules, validates unit/basis, and applies canonical rounding exactly once at persistence validation.

## 6. Determinism, memory, and failure behavior

- Use immutable tuples and stable ordering by worksheet ordinal, row, and column.
- Identical source bytes and reader/profile versions must yield identical DTO projections, excluding runtime timing metrics (which do not belong in the DTO).
- Keep non-empty cells plus structurally relevant blanks; avoid dense materialization.
- Expose a configurable resource safety limit and fail explicitly if exceeded; choose its default from owner-run measurements.
- Fatal failures include corrupt/unreadable workbook, unsupported encryption/format, invalid worksheet/package structure, resource limit exceeded, or inability to obtain reliable cell structure.
- Any populated non-text/formula/error cell violates the V1 input contract and must produce an error diagnostic. The ingestion admission layer rejects the complete report; it must not silently skip or coerce that cell.
- Ambiguous in-scope table/value meaning remains an interpretation/admission failure under DB-DES-005/006, not a reader guess.

## 7. Explicit non-goals

- No ORM, SQLAlchemy model, DB table, migration, or persistence DTO.
- No PDF support.
- No formula calculation, cached formula values, or OOXML numeric-token extraction.
- No fuzzy Header/Metric matching or semantic period inference.
- No permanent raw workbook/cell/row archive.
- No macros, external-link resolution, or workbook editing.
- No approval of a table-detection algorithm in this design.
- No assumption that the currently documented workbooks represent every issuer/workbook variant.

## 8. Implementation acceptance criteria

1. DTO classes are frozen/slots dataclasses with immutable nested tuples.
2. Worksheet order/name/visibility/used-range/merged-range metadata are preserved.
3. Multiple table candidates per worksheet are supported without workbook-wide period defaults.
4. Header fragments remain orthogonal across group, measure, temporal, presentation, row-label, and unit/basis axes.
5. Row and column contexts remain independent and traceable.
6. Populated text is preserved byte-for-character at the Python string level; blanks remain distinct.
7. Any populated non-text/formula/error cell is diagnosed and rejected without coercion.
8. Jalali period, Metric, unit, currency, dimensions, report type, issuer, and scope are not inferred by the reader.
9. The observation envelope is deterministic for identical bytes and reader/profile versions.
10. DTOs and raw observations are not persisted.
11. Owner-run tests cover text cells, blanks, Persian digits/separators, merged headers, unexpected numeric/formula/error cells, sparse/large sheets, malformed files, and diagnostics.

## 9. Runtime implementation status

The immutable DTO definitions and package exports have been created in:
- `src/ingestion/excel/dto.py`
- `src/ingestion/excel/__init__.py`

The implementation follows the text-only value model and contains no formula/cache fields or numeric XML sidecar. Owner-run tests in `src/tests/test_excel_observation_dto.py` cover literal text, blank/non-text/error states, immutability, tuple-only collections, and worksheet ordering. The owner reported `pytest src/tests/test_excel_observation_dto.py -q` → `13 passed in 2.49s`; the assistant did not run tests. DB-ING-004 / Task 031 is complete. The next implementation increment is DB-ING-005 / Task 032: the openpyxl structural/text reader and deterministic diagnostics, with table-region detection kept conservative and ambiguity explicit.



## 10. Reader implementation increment — DB-ING-005 / Task 032

The first read-only adapter is implemented in `src/ingestion/excel/reader.py` and exported through `src/ingestion/excel/__init__.py`.

- Public entry points: `read_excel_source` and `read_excel_file`.
- Uses openpyxl normal mode over one immutable byte sequence; computes SHA-256 and records reader/profile provenance.
- Captures worksheet order/name/visibility, merged ranges, bounded used ranges, sparse cell observations, row/column references, workbook date-system metadata, and declared structured tables.
- Preserves populated text exactly. Numeric, boolean, date-typed, formula, and error cells are diagnostic contract violations; the reader scans all worksheets and raises `ExcelSourceContractError` with the complete transient observation.
- No numeric/date parsing, normalization, formula execution, semantic mapping, or persistence occurs.
- Configurable defaults are 25 MiB source bytes, 500,000 total rectangular scan cells, and 100 worksheets; package preflight additionally limits ZIP members and uncompressed package size. These are provisional guardrails pending owner-run validation against representative source files.
- Visual financial table segmentation is intentionally not inferred in this reader. Only declared Excel structured tables are resolved; visual table-region detection is a separate next increment.

Owner-run reader tests have been added in `src/tests/test_excel_source_reader.py`; they have not been executed by the assistant. The exact command is `pytest src/tests/test_excel_source_reader.py -q`. Task 032 remains PARTIAL until owner validation passes. See `reports/DB_ING_005_EXCEL_SOURCE_READER_IMPLEMENTATION.md`.


### 10.1 Owner-run validation correction (2026-11-15)

The owner executed the combined DTO/reader suite and reported **21 passed, 5 failed**. All five failures had the same root cause: `DiagnosticSeverity` was used by the reader but missing from its DTO imports, causing a `NameError` when non-text/error diagnostics were constructed. The missing import was added to `src/ingestion/excel/reader.py`. The reader acceptance status remains pending rerun by the owner; the assistant did not execute tests.


### 10.2 Final owner-run validation — Task 032 complete (2026-11-15)

Following the missing `DiagnosticSeverity` import correction, the owner reran the combined DTO/reader test suite and reported **26 passed in 1.35s**. Task 032 / DB-ING-005 is complete. This confirms the tested reader and DTO contracts, but does not implement visual financial table-region detection; that remains the separate Task 033 / DB-ING-006. The assistant did not execute tests.


## 11. Corrected owner intent — literal values, no formulas (2026-11-15)

The previous "text-only" wording was an assistant interpretation error. The owner's intent is not restricted to Excel string-typed cells. Populated source cells may contain literal text or literal numeric values; formulas are prohibited.

The DTO/reader contract therefore distinguishes:
- `PRESENT_TEXT`: exact literal string;
- `PRESENT_NUMBER`: literal numeric int/float as exposed by openpyxl, without stringification, parsing, rounding, or semantic interpretation;
- `BLANK`: no value, distinct from zero and empty text;
- `UNEXPECTED_NON_TEXT` / `ERROR_VALUE`: unsupported kinds or Excel errors, rejected with diagnostics.

Boolean and date-typed values are not accepted by this correction; they remain a separate explicit decision if encountered in an approved input. Formula cells remain rejected. The table detector must treat both PRESENT_TEXT and PRESENT_NUMBER as populated cells, while only text values may be retained as literal header/title fragments.



---

### Absorbed: DB_CONSOLIDATION_002_IMPLEMENTATION.md

# DB-CONSOLIDATION-002 implementation report

Date: 2026-11-21. This report records implementation and evidence; it does not claim owner acceptance of newly added tests or production readiness.

## Delivered

- Added Migration 10, `market_fx_approval_scope_schema`, leaving Migration 9 untouched. It preflights duplicate and partial Jalali identities, adds partial unique indexes and completeness triggers for MarketDaily and FXRate, adds scoped approval/source-token columns, and rebuilds the SQLite FX rate-type CHECK to admit the already-approved `EXCHANGE_CENTER` contract while preserving rows. It refuses conflicting reserved temporary-table names and foreign-key-dependent rebuilds. Migration 10 tests cover success/idempotency, duplicate preflight rollback, and reserved-name refusal. No database was opened or migrated.
- Added exact-scope active approval resolution. The canonical writer and Excel adapter share preflight rules; the writer repeats resolution in its write transaction. Caller references are checked against active kind, identity, and canonical JSON scope. Production approval records remain absent/unverified.
- Added strict Decimal lexical parsing for Excel and CSV: ASCII, Persian and Arabic-Indic digits; `.` and U+066B decimal marks; comma/U+066C/U+060C grouping in groups of three; grouping precedes decimal; optional leading sign or enclosing parentheses; no mixed grouping, exponent notation, malformed grouping, implicit rounding, or float input. Blank, text zero, numeric zero, negative, invalid, and ambiguous tokens remain distinguishable. Original tokens flow into canonical provenance.
- Added runtime-only exact integer YTD quarter differences for compatible BANK PERIODIC_FINANCIAL facts, preserving both source report-version IDs and requiring a contiguous period chain. MONTHLY_ACTIVITY and other bases are excluded. Legacy Stage 5/6 consumers still expect legacy/Gregorian interfaces; no silent switch or duplication was made.
- Market CSV now resolves a ticker against `codal_symbol` when present, allows the legacy ticker fallback only if the CODAL identity is absent or consistent, and rejects conflicting identities as `TICKER_IDENTITY_CONFLICT`. Market source Value remains independently preserved. Physical unique indexes back concurrency semantics.

## Evidence and limits

The owner reports acceptance of the focused DB-IMPL-001 suite: 93 passed in the full run and the corrected isolated case passed (1 passed in 1.11s), for 94 successes and zero known failures. These are owner-run results and predate this consolidation. Tests added or changed in this run were not executed.

`excel/parsian_periodic.xlsx` is absent from this checkout, so no current workbook geometry, fingerprint, bounds, or mapping could be verified. Existing reports are historical evidence only and were not promoted into a production template. `git log --all -S'codal_excel_source_metadata' -- src/migrations/runner.py` did not recover the historical implementation; no real database was inspected. The v9 conflict guard remains.

Tasks DB-IMPL-001, DB-ING-002/003, DB-TEST-002/003, DB-EXIT-001 and DB-ING-008 remain PARTIAL: newly added tests await owner execution, production approvals/template evidence are missing, Stage 5/6 integration remains incompatible, and historical migration lineage is unresolved. DB-ING-007 remains at its existing owner-accepted status. No task is marked DONE based solely on code or tests being added.

## Tests added or changed (not run)

- `src/tests/test_approval_catalog.py`: valid, missing, inactive/revoked, wrong scope, ambiguous active approval.
- `src/tests/test_financial_numbers.py`: digit/separator grammar, signs, precision, blank/zero distinction, malformed/ambiguous values, float rejection, CSV facade.
- `src/tests/test_canonical_queries.py`: exact quarter differences, gap handling, report-type filtering.
- `src/tests/test_canonical_writer.py`: scoped approval fixtures, migration 10 and monthly/periodic regression coverage.
- `src/tests/test_excel_canonical_input.py`, `src/tests/test_ingestion_fx.py`, `src/tests/test_market_fx_atomic_ingestion.py`, `src/tests/test_stage1_database_integrity.py`, and `src/tests/test_task017_model_constraints.py`: integration and migration expectation updates.

## Owner commands

Focused consolidation suites:

```powershell
.\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_db_consolidation_002_20261121 src/tests/test_approval_catalog.py src/tests/test_financial_numbers.py src/tests/test_excel_canonical_input.py src/tests/test_canonical_ingestion_admission.py src/tests/test_excel_adapter.py src/tests/test_canonical_writer.py src/tests/test_canonical_queries.py src/tests/test_market_fx_atomic_ingestion.py src/tests/test_market_fx_adapters.py src/tests/test_ingestion_fx.py src/tests/test_stage1_database_integrity.py src/tests/test_task017_model_constraints.py
```

Broader affected regression suites:

```powershell
.\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_db_consolidation_002_regression_20261121 src/tests/test_market_fx_preflight.py src/tests/test_ingestion_ohlc.py src/tests/test_ingestion_fx.py src/tests/test_stage5_queries.py src/tests/test_stage6_p25_selection.py src/tests/test_stage6_p25_adversarial.py src/tests/test_excel_template_matching.py src/tests/test_excel_adapter.py src/tests/test_canonical_ingestion_admission.py src/tests/test_canonical_writer.py
```


## Owner-run test failure corrections — 2026-11-21

The first owner run of the DB-CONSOLIDATION-002 focused command returned **14 failed, 140 passed**. The failures were reviewed against the actual source and corrected directly:

- `src/ingestion/canonical_writer.py`: added the global empty-scope `industry` approval kind and included `report_version_id` in the report-version approval scope. This aligns runtime validation with the exact scoped catalog rows and removes the shared root cause behind the cascading writer failures.
- `src/tests/test_excel_canonical_input.py`: changed the malformed-number fixture from `1,000` to `1,00`. Under the documented parser grammar, `1,000` is a valid three-digit grouping token and must not be rejected.
- `src/tests/test_canonical_writer.py`: supplied the required legacy `status` and `is_active` fields in the Migration 10 duplicate-preflight fixture.
- `src/tests/test_market_fx_atomic_ingestion.py`: corrected the identity-conflict fixture so the CSV ticker resolves to a company whose configured `codal_symbol` actually differs. The previous fixture added an unrelated second company and did not create a conflict.

No production database was opened or migrated. These corrections have not been test-executed by the assistant; owner rerun is required. Existing production template/approval, Stage 5/6 bridge, and historical Migration 9 lineage gates remain unchanged.


## Second owner-run test result and follow-up — 2026-11-21

After the first correction set, the owner reran the focused suite: **1 failed, 153 passed**. The only remaining failure was the synthetic XLSX end-to-end test, caused by its shared source-label/source-header approval fixtures retaining a placeholder template fingerprint (`b` repeated 64 times), while the test's actual generated template has a different fingerprint. The test now updates those two approval scopes to the exact generated template fingerprint before exercising reader → matcher → admission → writer → readback. This is a test-fixture correction; production exact-scope validation remains unchanged.

Owner should rerun the isolated test first, then the focused suite if it passes. No production database was opened or migrated.


## Absorbed source reports — Recovery Artifact and registry contracts (Task 038 historical evidence)

The complete reports below are consolidated verbatim. Task 038's DONE boundary is limited to the Recovery Artifact V1 Milestone A artifact validator; these documents do not authorize trusted semantic registries, operational SQLite access, Recovery or Phase B. Later decisions in the Master Packet govern any broader scope.


---

### Absorbed: DB_DES_038_MILESTONE_A_RECOVERY_ARTIFACT_VALIDATOR_IMPLEMENTATION_CONTRACT.md

# DB-DES-038 — Milestone A Implementation Contract: Recovery Artifact Validator

**Status:** DESIGN / IMPLEMENTATION CONTRACT ONLY  
**Date:** 2026-12-09  
**Parent design:** `database/reports/DB_DES_036_READ_ONLY_RECOVERY_VERIFIER_AND_SYNTHETIC_FIXTURE_MATRIX.md`  
**Related design:** DB-DES-034 and DB-DES-035  
**Milestone:** A only — artifact-only validation  
**Execution authorization:** Not granted by this document

## 1. Purpose

Define the smallest independently implementable slice of the Recovery Verifier: strict validation of the three serialized recovery artifacts (Manifest, Preflight Report, Authorization) without opening SQLite, locating a project database, invoking a backup, or performing any recovery action.

This contract resolves the first implementation boundary only. It does not claim that any Manifest represents a trustworthy database baseline, that an approver is authenticated, or that a recovery operation is safe.

## 2. Scope

### Included

1. Parse the three artifact types from caller-supplied bytes.
2. Enforce UTF-8 policy, JSON syntax, duplicate-key rejection at every nesting level, and rejection of non-finite or floating-point numeric values.
3. Validate artifact type, schema version, required fields, field types, enumerations, bounds, and security-critical unknown-field policy.
4. Validate canonical serialization and domain-separated digest fields exactly as defined by the versioned artifact contract.
5. Validate cross-artifact references and immutable binding fields where the required referenced artifacts are supplied.
6. Return a structured validation result with per-check identifiers, status, and safe diagnostic details.
7. Add synthetic tests for V01–V14, including all applicable malformed-input and cross-binding cases.

### Explicitly excluded

- Any SQLite connection, PRAGMA, catalog query, file discovery, path resolution, hashing of database files, or snapshot inspection.
- Any read, write, create, copy, rename, delete, migration, repair, or mutation of a database, WAL, SHM, backup, or project file.
- Recovery Runner, restore, rollback, DDL/DML, Migration, ORM, trigger, history patch, or operational approval execution.
- Identity verification, cryptographic signature verification, key management, or proof that an approver is authorized. A structurally valid identity field is not authenticated identity.
- Generation or approval of a trusted CLEAN or LEGACY_V9 baseline.
- Milestones B–E and all changes to Task 033 acceptance.

## 3. Inputs and API boundary

The implementation accepts in-memory byte sequences or already-read text supplied by its caller. It must not accept a filesystem path as an instruction to locate or open an artifact. If the existing project architecture requires a path-oriented adapter, that adapter is out of scope and must not be added in Milestone A.

The core validator must be deterministic and side-effect free:

- Same input bytes and same validator/schema version produce the same result.
- No clock, environment, current working directory, network, database, or filesystem dependency is permitted in core validation.
- Time-dependent expiry checks must receive an explicit UTC reference instant as an input; no implicit system-clock read.
- No artifact-supplied SQL, shell command, Python expression, import path, or filesystem locator is evaluated.

The exact public function/module names are implementation choices, but one stable entry point must accept the artifact byte payloads and return a typed result. The implementation must keep parsing, schema validation, canonicalization/digest verification, and cross-reference validation as separate testable stages.

## 4. Parsing and numeric policy

1. Decode strict UTF-8. Reject BOM and invalid byte sequences.
2. Reject duplicate JSON object keys recursively; last-key-wins parsing is forbidden.
3. Reject JSON floating-point tokens, NaN, Infinity, and -Infinity. Integer fields must remain integers and must not accept booleans as integers.
4. Reject trailing non-whitespace content and malformed JSON.
5. Do not silently coerce strings to numbers, numbers to strings, null to empty values, or unknown enum values to defaults.
6. Enforce documented size/depth/item-count limits. The exact limits must be constants in a versioned validator profile, covered by boundary tests, and reported in the implementation notes; they must not be caller-overridable by artifact content.
7. Never include secrets or full artifact payloads in exception text or logs.

## 5. Schema and unknown-field policy

- Artifact type and schema version are mandatory and must match an explicitly supported version.
- Every required field must be present with its exact declared type.
- Every security-critical object is closed-world: unknown fields invalidate the artifact.
- Any extensible/non-security object must declare its extension policy and namespace explicitly in the schema. No implicit permissive behavior.
- Unknown schema versions, artifact types, enum values, and security-critical fields return ARTIFACT_INVALID.
- Missing required fields and invalid field types return ARTIFACT_INVALID.
- Validation must not synthesize missing fields or repair malformed artifacts.

The field inventories, canonical names, field types, required/optional status, and extension rules must be taken from the approved DB-DES-034/035 artifact contracts. The implementer must not invent or rename fields. If those source contracts do not define a field needed by this slice, stop and report the exact unresolved field rather than guessing.

## 6. Canonicalization and digest

- Implement only the canonicalization algorithm and domain-separation prefixes explicitly specified by the approved artifact contract.
- Canonicalization must be deterministic, versioned, and independently testable.
- Preserve semantic distinctions: integer versus string, absent versus null, array order where order is meaningful, and exact identifier text.
- Do not normalize Unicode, paths, timestamps, identifiers, or case unless the source contract explicitly requires it.
- Verify the supplied digest against the canonical payload using the exact declared digest algorithm and domain prefix.
- A payload mutation without a matching digest update, wrong domain prefix, stale digest, or cross-artifact digest mismatch returns ARTIFACT_INVALID.
- Do not implement a second “helpful” canonicalizer or accept multiple encodings for one schema version.

## 7. Cross-artifact binding

Validate only bindings that are explicitly defined by DB-DES-034/035:

- Preflight Report must identify and bind to the exact Manifest identity/version/digest.
- Authorization must bind to the exact snapshot identity/digest, Manifest identity/version/digest, Report identity/digest, ordered operation set/digest, postconditions, and restore-plan references required by the source contract.
- Expiry must be evaluated against the explicit UTC reference instant supplied to the validator.
- Any missing, stale, reordered (where order is significant), or mismatched binding returns ARTIFACT_INVALID or Authorization-invalid according to the source contract.
- Structurally valid Authorization is not an execution capability. The Milestone A validator must expose no method that executes, schedules, or dispatches an operation.

If the exact binding inventory or digest composition is ambiguous in DB-DES-034/035, implementation must stop at that point and report the ambiguity. Do not derive a new binding scheme.

## 8. Result contract

Return a typed, serializable result containing at minimum:

- overall status: VALID or ARTIFACT_INVALID;
- validator implementation version and supported schema versions;
- one result per check, with stable check ID, status, and concise diagnostic code;
- artifact type and non-sensitive identity/version metadata when safely parsed;
- digest verification outcome, without echoing full payloads or secrets;
- cross-reference outcome;
- validation limitations, including unsupported schema/feature details.

Do not use EXACT_MATCH, MISMATCH, BLOCKED, or INDETERMINATE as Milestone A overall statuses; those belong to later database verification phases. A successful Milestone A result means only “artifact structure and declared bindings validated.”

## 9. Synthetic test requirements

Implement V01–V14 from DB-DES-036 as isolated synthetic tests. Tests must use in-memory payloads or temporary synthetic artifact files only; they must not read repository database files, user backups, or any operational data.

Minimum cases:

- valid Manifest, Report, and structurally valid Authorization;
- duplicate keys at top level and nested levels;
- invalid UTF-8 and BOM;
- floating-point and non-finite numeric values;
- unknown artifact type/schema version/security-critical field;
- digest mutation, wrong domain prefix, and stale Report binding;
- Authorization bound to a different snapshot, Report, or operation set;
- ambiguous/non-UTC timestamp;
- noncanonical ordering for set-like collections, using the exact source-contract rule.

For every negative case, assert both the status and the stable diagnostic/check ID. Include boundary tests for all parser resource limits.

## 10. Required deliverables

1. Production validator code in the existing project architecture, with no database integration.
2. Versioned schema/contract definitions derived from DB-DES-034/035 (not independently invented).
3. Unit tests traceable to V01–V14.
4. A concise implementation note listing supported schema versions, canonicalization profile, resource limits, check IDs, and unresolved contract ambiguities.
5. Exact changed-file list and a summary of side-effect boundaries.
6. A proposed test command for the user to run; the agent must not run tests or application commands.

## 11. Acceptance criteria

Milestone A may be proposed DONE only when:

- all three artifact types are validated against the approved schemas;
- duplicate-key, UTF-8, numeric, unknown-field, digest, canonicalization, and cross-binding cases are covered;
- V01–V14 are traceably implemented (including any source-contract-specific negative interpretation);
- deterministic behavior is demonstrated by tests;
- core validation has no filesystem, SQLite, network, clock, subprocess, or project-database dependency;
- no operational data or database artifact was accessed or changed;
- no Recovery or other operation can be invoked from the validator;
- implementation evidence and exact user-run test command are recorded in the Database Master Packet.

A partial result must identify the exact unmet criterion and must not be marked DONE based only on code presence.

## 12. Task registration and status accounting

Register this work as a new Database implementation task only after confirming the next unused task identifier in the Database Master Packet. Keep the task separate from Task 033 and do not change the weighted Database percentage merely because this design contract exists. Initial status is OPEN / 0%; this document does not count as implementation progress.

## 13. Authorization boundary

This is an implementation contract, not authorization to implement. No source code, tests, fixtures, schema, database, migration, or operational artifact was changed in creating this document. A separate explicit owner instruction is required before Milestone A implementation begins. Milestones B–E remain separately gated; Milestone E and operational Recovery remain out of scope.


## 14. Amendment 1 — Source-contract reconciliation and implementation blockers (2026-12-10)

This amendment controls over any broader or ambiguous wording in §§2–9 above. The DB-DES-034/035/036 review confirms the Milestone A boundary, but also identifies source-contract gaps that must not be filled by implementation guesses.

### 14.1 Canonical bytes and digest input

DB-DES-035 §3.2–3.3 defines UTF-8 RFC 8785/JCS canonicalization, SHA-256, one fixed domain prefix per artifact type, and exclusion of the self-referential `integrity` object from its own digest. Therefore:

- The canonical digest input is the complete artifact object with the top-level `integrity` member omitted, not merely `payload` and not an independently invented payload-only projection.
- The domain prefix is prepended exactly as defined in DB-DES-035, followed by those canonical UTF-8 bytes.
- The three exact prefixes are:
  - `ANALYZER-RECOVERY-MANIFEST-V1\n`
  - `ANALYZER-PREFLIGHT-REPORT-V1\n`
  - `ANALYZER-RECOVERY-AUTHORIZATION-V1\n`
- No whitespace, Unicode normalization, field coercion, or alternate canonical representation may be introduced.
- Per-object SQLite digests and root fingerprints belong to later snapshot-verification scope, not Milestone A.

If an implementation library cannot provide the specified JCS behavior under the source constraints, it must stop and report the incompatibility; it must not substitute a “similar” JSON serializer.

### 14.2 Artifact schemas: known top-level contract versus unresolved nested schemas

DB-DES-035 defines the common envelope keys exactly as `artifact_type`, `schema_version`, `artifact_id`, `created_at_utc`, `producer`, `payload`, and `integrity`; supported V1 values include schema version `1.0.0` and the three artifact type strings. It also defines the principal Manifest and Report payload members.

However, DB-DES-035 does not provide a complete machine-implementable field/type/requiredness inventory for every nested object, including at least:

- common `producer` members and their exact field names/types/constraints;
- common `integrity` members beyond algorithm/canonicalization/digest semantics;
- all nested members and closed-world rules for `sqlite_compatibility`, `canonicalization`, `expected_inventory`, `data_invariants`, `integrity_baseline`, `postconditions`, `recovery_scope`, `backup_restore`, `verifier_requirement`, and `approval_policy`;
- nested snapshot, environment, fingerprint, object-result, invariant-result, integrity-result, history-observation, limitation, recommendation, and authorization-reference schemas;
- exact field names/types and full nested constraints for Recovery Authorization. DB-DES-035 §6 lists required concepts, but does not define a complete typed schema for them.

Accordingly, Milestone A may implement only schema portions whose exact field names, types, requiredness, enums, and constraints are explicit in the source documents. It must not invent missing nested schemas, silently accept arbitrary objects, or declare the affected artifact type fully supported. Until a separately approved schema supplement closes these gaps, any artifact containing an unresolved nested object must return an explicit unsupported/incomplete-schema result and must not be reported as fully VALID.

### 14.3 Authorization: separate structural validation from authorization validity

The earlier wording “validate all bindings” is narrowed as follows:

- Milestone A may parse Authorization, validate its common envelope, validate only explicitly specified fields and types, and verify its own canonical digest.
- Milestone A may compare explicitly defined artifact references when all referenced artifact payloads are supplied, but this is a structural reference-consistency check only.
- Milestone A MUST NOT report “authorization valid”, “approved”, “authorized”, or any execution-capable status.
- DB-DES-035 §7 and DB-DES-036 §6 place Authorization assessment after successful artifact and preflight/snapshot verification. Final authorization acceptance therefore belongs to the later verification stage, not Milestone A.
- Expiry evaluation may be implemented in Milestone A only if the exact expiry field and its semantics are explicitly specified by an approved schema supplement. The supplied reference instant must be explicit UTC input; no system clock is read.
- Approver identity and signature are not authenticated by Milestone A. No cryptographic signature or identity verification is implied.

V03 remains a synthetic test of structural Authorization parsing/digest and absence of action. It must not assert that the approver is authenticated or that Recovery is authorized.

### 14.4 Cross-artifact scope and V14

- V02 checks a Report's exact Manifest reference only where the corresponding reference field names and digest semantics are explicit.
- V11 must test stale Manifest digest rejection using the exact Manifest reference contract.
- V12 may test only explicitly defined Authorization reference fields. Operation-set ordering/digest and postcondition/restore-plan binding are not fully typed in DB-DES-035; tests for those details remain blocked until a schema supplement specifies them.
- V14 applies only to set-like collections for which DB-DES-035 explicitly defines a sort key. The currently explicit rule is sorting the Manifest expected object set by `(object_type, object_name)`; column order, index-key order, FK ordinal/sequence, ordered operation steps, and all ordinary arrays must preserve their defined semantic order. No generic array sorting is permitted.
- If a set-like collection has no source-defined sort key, the test and implementation must stop at that unresolved rule rather than invent one.

### 14.5 Time and parser policy

- `created_at_utc` must follow DB-DES-035's RFC 3339 UTC-with-`Z` rule. Do not silently rewrite timestamps or accept local/offset timestamps.
- The exact expiry field/condition for Authorization is unresolved; do not invent one.
- Strict UTF-8, BOM rejection, recursive duplicate-key rejection, and rejection of floating-point/NaN/Infinity are explicit source requirements.
- Resource limits are not numerically defined in DB-DES-035/036. A versioned validator profile may define conservative implementation limits only after those limits are documented as implementation policy and tested at boundaries; they must not be represented as source-contract values or as artifact schema fields.

### 14.6 Required source-contract closure before full Milestone A implementation

The following are explicit blockers, not discretionary enhancements:

1. Approve a complete V1 nested schema supplement for the common envelope and all three artifact payloads, including exact required/optional/nullable rules and unknown-field policy.
2. Define the full Recovery Authorization field inventory, operation/postcondition/restore-plan binding composition, and expiry semantics.
3. Confirm the exact JCS implementation/profile and canonical digest test vectors for all three artifact types.
4. Define source-level sort keys for every set-like collection that is intended to be canonicalized.
5. Decide whether Milestone A returns a distinct incomplete/unsupported-schema result for unresolved portions, or whether implementation must be held entirely until the supplement is approved. It must never mislabel partial validation as full VALID.

Until these items are resolved, DB-DES-038 is a bounded contract with identified blockers, not a complete implementation-ready schema. No implementation status may be advanced on the basis of this amendment.



---

### Absorbed: DB_DES_039_RECOVERY_ARTIFACT_V1_SCHEMA_SUPPLEMENT.md

# DB-DES-039 — V1 Recovery Artifact Schema Supplement

**تاریخ:** 2026-12-10  
**وضعیت:** DESIGN ONLY — schema supplement پیشنهادی؛ بدون مجوز پیاده‌سازی  
**دامنه:** تکمیل schema ساختاری سه Artifact در DB-DES-035 برای بستن blockerهای DB-DES-038  
**مراجع:** DB-DES-034، DB-DES-035، DB-DES-036 و Amendment 1 سند DB-DES-038

## 1. هدف و اثر هنجاری

DB-DES-035 envelope مشترک و فهرست مفاهیم payloadها را تعیین کرده بود، اما schema کامل nested، required/optional/nullability، قواعد Authorization و semantics انقضا را مشخص نکرده بود. این supplement یک پیشنهاد ساختاری V1 برای هر سه Artifact ارائه می‌کند؛ بازبینی §13 نشان می‌دهد چند زیرساختار هنوز برای پیاده‌سازی مستقل به تعریف دقیق‌تر نیاز دارند.

این سند در صورت تصویب و پس از بسته‌شدن موارد §13، برای schema نسخهٔ `1.0.0` مرجع جزئیات ساختاری خواهد بود. تا آن زمان، DB-DES-038 §14.2 تا §14.6 به‌طور کامل بسته‌شده تلقی نمی‌شوند. تا زمان تصویب مستقل مالک، این سند DESIGN ONLY است و نباید به‌عنوان مجوز کدنویسی یا Recovery تفسیر شود.

**قاعدهٔ تفسیر:** «required» یعنی کلید باید وجود داشته باشد؛ «nullable» یعنی مقدار `null` صریحاً مجاز است؛ «optional» یعنی کلید می‌تواند حذف شود. مگر آنکه خلافش ذکر شود، تمام objectها closed-world هستند و فیلد ناشناخته را رد می‌کنند. آرایه‌ها ترتیب خود را حفظ می‌کنند، مگر آنکه در §7 صریحاً set-like و دارای sort key اعلام شده باشند.

## 2. قواعد مشترک و envelope

### 2.1 Envelope دقیق

هر Artifact دقیقاً این کلیدهای سطح بالا را دارد:

| Field | Type | Required | Constraint |
|---|---|---:|---|
| `artifact_type` | string enum | بله | یکی از سه مقدار جدول زیر |
| `schema_version` | string | بله | دقیقاً `1.0.0` |
| `artifact_id` | string | بله | شناسهٔ immutable، 1..128 کاراکتر، بدون whitespace ابتدا/انتها |
| `created_at_utc` | string | بله | RFC 3339 UTC با پسوند literal `Z` |
| `producer` | object | بله | مطابق §2.2 |
| `payload` | object | بله | schema وابسته به artifact_type |
| `integrity` | object | بله | مطابق §2.3 |

| Artifact | مقدار دقیق `artifact_type` |
|---|---|
| Manifest | `recovery_manifest` |
| Report | `preflight_report` |
| Authorization | `recovery_authorization` |

Envelope و تمام nested objectهای امنیتی closed-world هستند. هیچ extension دلخواهی در V1 وجود ندارد. افزودن فیلد، تغییر نوع یا تغییر semantics مستلزم نسخهٔ schema جدید است؛ این تصمیم از سیاست کلی versioning در DB-DES-035 محدودتر و برای V1 قطعی است.

### 2.2 Producer object

| Field | Type | Required | Constraint |
|---|---|---:|---|
| `tool_name` | string | بله | 1..128؛ شناسهٔ ابزار، نه مسیر اجرایی |
| `tool_version` | string | بله | نسخهٔ قابل‌ردیابی، 1..64 |
| `build_id` | string | بله | شناسهٔ build immutable، 1..128 |
| `build_sha256` | string | بله | 64 حرف lowercase hex |
| `source_revision` | string/null | بله | full source-control revision یا null در صورت عدم وجود |
| `runtime_id` | string/null | بله | شناسهٔ runtime/build environment یا null |

Producer provenance توصیفی است؛ هیچ‌یک از این فیلدها به‌تنهایی امضای دیجیتال یا اثبات هویت producer نیست.

### 2.3 Integrity object

| Field | Type | Required | Constraint |
|---|---|---:|---|
| `algorithm` | string | بله | دقیقاً `SHA-256` |
| `canonicalization` | string | بله | دقیقاً `RFC8785-JCS` |
| `canonicalization_version` | string | بله | دقیقاً `1` |
| `digest_scope` | string | بله | دقیقاً `ENVELOPE_WITHOUT_TOP_LEVEL_INTEGRITY` |
| `digest` | string | بله | 64 حرف lowercase hex |

Digest برابر است با SHA-256 روی domain prefix مختص نوع Artifact، سپس JCS UTF-8 bytes از کل envelope پس از حذف فقط عضو top-level به نام `integrity`. هیچ عضو دیگری حذف نمی‌شود. فرمول و prefixها عین DB-DES-035 §3.3 هستند. Integrity nested یا payload-only جایگزین این قاعده نیست.

### 2.4 انواع پایه

- تمام شناسه‌ها و enumها non-empty string هستند؛ مقادیر whitespace-only ممنوع‌اند.
- timestampها UTC و با `Z` هستند؛ offset غیرصفر، زمان محلی و زمان فاقد timezone رد می‌شوند.
- integerها در بازهٔ امن JSON و مطابق قید همان فیلد هستند؛ Boolean integer محسوب نمی‌شود.
- float، exponent-form عددی، NaN و Infinity ممنوع‌اند.
- digestهای SHA-256 دقیقاً 64 کاراکتر lowercase hex هستند.
- رشتهٔ خالی، صفر و null معنای متفاوت دارند؛ coercion ممنوع است.
- Unicode normalization انجام نمی‌شود.
- تمام enumها case-sensitive هستند.

## 3. Recovery Manifest payload

کلیدهای payload دقیقاً عبارت‌اند از:

| Field | Type | Required | Constraint |
|---|---|---:|---|
| `manifest_id` | string | بله | immutable ID، 1..128 |
| `manifest_version` | string | بله | semantic version |
| `status` | enum | بله | `DRAFT`, `REVIEWED`, `APPROVED_FOR_MATCHING`, `RETIRED` |
| `target_lineage` | string | بله | شناسهٔ دقیق lineage تعریف‌شده در registry مستقل lineage؛ مقدار آزاد یا حدسی ممنوع؛ registry و مقادیر مجاز هنوز باید تصویب شوند |
| `source_evidence` | array | بله | حداقل 1 عنصر |
| `sqlite_compatibility` | object | بله | طبق §3.2 |
| `canonicalization` | object | بله | طبق §3.3 |
| `expected_inventory` | object | بله | طبق §3.4 |
| `data_invariants` | array | بله | خالی مجاز |
| `integrity_baseline` | object | بله | طبق §3.5 |
| `postconditions` | array | بله | خالی فقط با دلیل ثبت‌شده |
| `recovery_scope` | object | بله | طبق §3.6 |
| `backup_restore` | object | بله | طبق §3.7 |
| `verifier_requirement` | object | بله | طبق §3.8 |
| `approval_policy` | object | بله | طبق §3.9 |

### 3.1 Source evidence

هر عضو `source_evidence[]` دقیقاً شامل:

| Field | Type | Required | Constraint |
|---|---|---:|---|
| `evidence_id` | string | بله | یکتا درون Manifest |
| `kind` | enum | بله | `source_control_commit`, `release_artifact`, `schema_snapshot`, `owner_attestation`, `other_traceable_artifact` |
| `locator` | string | بله | شناسهٔ قابل بازیابی؛ نه صرفاً مسیر محلی |
| `sha256` | string | بله | SHA-256 lowercase |
| `captured_at_utc` | string | بله | RFC3339 UTC Z |
| `provenance_note` | string | بله | 1..2048 |

تکرار `evidence_id` ممنوع است. Manifest باید حداقل یک evidence مستقل داشته باشد. evidence ساخته‌شده صرفاً از snapshot ناشناخته lineage تاریخی را اثبات نمی‌کند.

### 3.2 SQLite compatibility

| Field | Type | Required | Constraint |
|---|---|---:|---|
| `minimum_version` | string | بله | نسخهٔ SQLite |
| `maximum_version` | string/null | بله | null یعنی سقف تعریف نشده |
| `required_compile_options` | string[] | بله | set-like؛ unique و مرتب lexicographically |
| `forbidden_compile_options` | string[] | بله | set-like؛ unique و مرتب lexicographically |
| `required_capabilities` | string[] | بله | set-like؛ unique و مرتب lexicographically |

نام capability باید از شناسه‌های تعریف‌شده در capability profile verifier باشد؛ رشتهٔ ناشناخته در این آرایه رد می‌شود.

### 3.3 Canonicalization profile

| Field | Type | Required | Constraint |
|---|---|---:|---|
| `profile_id` | string | بله | شناسهٔ immutable |
| `profile_version` | string | بله | نسخه |
| `algorithm` | string | بله | برای Artifact: `RFC8785-JCS` |
| `inventory_algorithm` | string | بله | شناسهٔ canonical inventory versioned |
| `object_digest_algorithm` | string | بله | `SHA-256` |
| `object_domain_prefix` | string | بله | دقیقاً `ANALYZER-SQLITE-OBJECT-V1\n` در V1 |

### 3.4 Expected inventory

`expected_inventory` دقیقاً شامل `objects` و `unknown_object_policy` است.

- `objects`: آرایهٔ object descriptor؛ حداقل یک مورد.
- `unknown_object_policy`: فقط `REJECT_UNLESS_EXPLICITLY_LISTED`.

هر descriptor:

| Field | Type | Required | Constraint |
|---|---|---:|---|
| `object_type` | enum | بله | `table`, `index`, `trigger`, `view`, `sequence` |
| `object_name` | string | بله | نام دقیق SQLite object |
| `attached_to` | string/null | بله | برای trigger نام جدول؛ برای بقیه null مگر منبع آن را تعریف کند |
| `requiredness` | enum | بله | `REQUIRED`, `OPTIONAL`, `FORBIDDEN` |
| `canonical_definition` | object/null | بله | برای REQUIRED/OPTIONAL object، object؛ برای FORBIDDEN، null |
| `definition_sha256` | string/null | بله | برای تعریف مورد انتظار SHA-256؛ برای FORBIDDEN، null |
| `variance_policy` | enum | بله | `EXACT_ONLY`, `ALLOWLISTED_VARIANCE` |
| `allowed_variances` | array | بله | خالی در EXACT_ONLY؛ در غیر این صورت bounded entries |

هر variance entry دقیقاً شامل `variance_id`, `field_path`, `expected_value`, `allowed_values`, `rationale` است. `allowed_values` حداقل یک مقدار typed دارد. wildcard، regex آزاد و variance روی هویت object مجاز نیست.

Canonical definition بر اساس نوع object:

- **table:** `columns[]`, `constraints[]`, `without_rowid`, `strict`, `raw_sql`. هر column شامل `ordinal`, `name`, `declared_type`, `not_null`, `default_sql` (nullable), `primary_key_ordinal`, `hidden_code`, `collation` (nullable), `generated_kind` (enum: `NONE`, `VIRTUAL`, `STORED`). ترتیب columns حفظ می‌شود. هر constraint شامل `ordinal`, `kind` (`CHECK`, `UNIQUE`, `PRIMARY_KEY`, `FOREIGN_KEY`), `raw_sql` (nullable), `columns[]` (ترتیب‌دار) و `details` (typed object وابسته به kind) است.
- **index:** `unique`, `origin`, `partial`, `key_terms[]`, `auxiliary_terms[]`, `where_sql` (nullable), `raw_sql`. هر term شامل `ordinal`, `term_kind` (`COLUMN`, `EXPRESSION`), `name` (nullable), `expression_sql` (nullable), `collation` (nullable), `descending`, `is_key`. ترتیب key terms حفظ می‌شود.
- **trigger:** `attached_table`, `timing`, `event`, `when_sql` (nullable), `body_sql`, `raw_sql`.
- **view:** `raw_sql` و `select_sql` (عین متن قابل مشاهده؛ semantic rewrite ممنوع).
- **sequence:** `table_name`, `sequence_value` (integer غیرمنفی).

برای هر نوع، کلیدهای تعریف‌شده closed-world هستند. اگر parser نتواند ساختار معنایی را بدون ابهام استخراج کند، raw evidence حفظ می‌شود اما نتیجهٔ semantic equivalence باید INDETERMINATE باشد؛ raw SQL با regex بازنویسی نمی‌شود.

مجموعهٔ descriptorها تنها set-like array صریح در این supplement است و باید با tuple `(object_type, object_name)` مرتب شود. تکرار tuple ممنوع است. ترتیب داخلی ستون‌ها، constraintها، index terms و آرایه‌های معنایی حفظ می‌شود.

### 3.5 Data invariants و integrity baseline

هر data invariant شامل:

| Field | Type | Required | Constraint |
|---|---|---:|---|
| `invariant_id` | string | بله | unique در Manifest |
| `query_id` | string | بله | شناسهٔ ثابت در allowlist verifier |
| `query_version` | string | بله | نسخهٔ query |
| `read_only` | boolean | بله | دقیقاً true |
| `parameters` | object | بله | typed، بدون SQL executable |
| `expected_result` | object | بله | schema وابسته به query_id |
| `comparator` | enum | بله | `EXACT`, `EQUALS`, `COUNT_EQUALS`, `SET_EQUALS` |
| `tolerance` | integer/null | بله | null برای EXACT؛ integer غیرمنفی در صورت پشتیبانی query |
| `description` | string | بله | 1..1024 |

`integrity_baseline` شامل `integrity_check_expected` (دقیقاً آرایهٔ تک‌عضوی [`ok`])، `foreign_key_check_expected` (آرایهٔ خالی)، `comparison_policy` (فقط `EXACT`) و `baseline_id` است. این فیلدها انتظارهای Manifest هستند؛ تفسیر خروجی واقعی در Report ثبت می‌شود.

### 3.6 Postconditions و recovery scope

هر postcondition شامل `postcondition_id`, `check_id`, `parameters`, `expected_result`, `description` است. `postcondition_id` در Manifest یکتا است؛ آرایه ترتیب معنایی دارد و مرتب نمی‌شود.

`recovery_scope` دقیقاً شامل:
- `target_lineage`: برابر lineage اصلی Manifest؛
- `operations[]`: حداقل یک ordered step؛
- `forbidden_operations[]`: set-like enum unique و مرتب‌شده.

هر operation step شامل `operation_id`, `operation_type`, `target_objects[]`, `inputs`, `preconditions[]`, `postconditions[]`, `description` است. operation ID یکتا؛ ترتیب steps الزاماً حفظ می‌شود. `operation_type` باید از allowlist نسخه‌دار ابزار recovery باشد و V1 هیچ type اجرایی را از طریق Milestone A dispatch نمی‌کند. forbidden values حداقل شامل `INFER_MIGRATION_HISTORY`, `INSERT_SYNTHETIC_HISTORY`, `DELETE_UNKNOWN_OBJECT`, `OVERWRITE_SOURCE_BACKUP` است.

### 3.7 Backup/restore

| Field | Type | Required | Constraint |
|---|---|---:|---|
| `backup_method_id` | string | بله | روش versioned و allowlisted |
| `wal_policy` | enum | بله | `SQLITE_CONSISTENT_SNAPSHOT_REQUIRED` |
| `backup_retention` | string | بله | policy شناسه‌دار |
| `restore_method_id` | string | بله | روش versioned و allowlisted |
| `rollback_required` | boolean | بله | در V1 دقیقاً true |
| `source_backup_immutable` | boolean | بله | در V1 دقیقاً true |

### 3.8 Verifier requirement

| Field | Type | Required | Constraint |
|---|---|---:|---|
| `verifier_id` | string | بله | شناسهٔ verifier |
| `minimum_version` | string | بله | نسخه |
| `accepted_build_sha256` | string[] | بله | حداقل یک SHA-256؛ unique و مرتب |
| `capability_profile_id` | string | بله | شناسهٔ profile نسخه‌دار |

### 3.9 Approval policy

| Field | Type | Required | Constraint |
|---|---|---:|---|
| `required_approver_count` | integer | بله | حداقل 1 |
| `allowed_identity_schemes` | string[] | بله | حداقل یک scheme؛ unique و مرتب |
| `variance_approval_required` | boolean | بله | در V1 دقیقاً true |
| `approval_scope` | enum | بله | `EXACT_SNAPSHOT_AND_OPERATION_SET` |

این policy صرفاً معیار لازم برای artifact Authorization است؛ وجود Manifest با status برابر APPROVED_FOR_MATCHING به معنی approval اجرای Recovery نیست.

## 4. Preflight Report payload

Payload دقیقاً شامل این فیلدهاست:

| Field | Type | Required | Constraint |
|---|---|---:|---|
| `preflight_id` | string | بله | immutable ID |
| `snapshot` | object | بله | §4.1 |
| `environment` | object | بله | §4.2 |
| `manifest_reference` | object | بله | §4.3 |
| `observed_inventory` | object | بله | §4.4 |
| `schema_fingerprint` | object | بله | §4.5 |
| `object_results` | array | بله | خالی فقط اگر inventory صفر و علت ثبت شده باشد |
| `data_invariant_results` | array | بله | خالی مجاز |
| `integrity_results` | object | بله | §4.6 |
| `history_observation` | object | بله | §4.7 |
| `limitations` | array | بله | خالی مجاز |
| `match_result` | enum | بله | §4.8 |
| `recommendation` | object | بله | §4.9 |
| `authorization_reference` | object/null | بله | null در preflight اولیه |

### 4.1 Snapshot

| Field | Type | Required | Constraint |
|---|---|---:|---|
| `snapshot_id` | string | بله | immutable |
| `source_locator` | string | بله | locator؛ نه هویت مستقل |
| `backup_artifact_id` | string | بله | artifact identity |
| `byte_length` | integer | بله | غیرمنفی |
| `sha256_before` | string | بله | SHA-256 |
| `sha256_after` | string | بله | SHA-256؛ باید با before برابر باشد |
| `stabilized_at_utc` | string | بله | RFC3339 UTC Z |
| `backup_method_id` | string | بله | مطابق allowlist |
| `wal_sidecar_state` | enum | بله | `NOT_APPLICABLE`, `COORDINATED_SET_INCLUDED`, `CHECKPOINTED_BY_APPROVED_METHOD`, `UNKNOWN` |
| `snapshot_consistency_evidence_id` | string | بله | reference به evidence ثبت‌شده |

### 4.2 Environment

| Field | Type | Required | Constraint |
|---|---|---:|---|
| `os_name` | string | بله | non-empty |
| `os_version` | string | بله | non-empty |
| `runtime_name` | string | بله | non-empty |
| `runtime_version` | string | بله | non-empty |
| `sqlite_version` | string | بله | non-empty |
| `sqlite_source_id` | string/null | بله | null فقط اگر runtime ارائه نمی‌کند |
| `sqlite_compile_options` | string[] | بله | set-like unique lexicographic |
| `verifier_id` | string | بله | شناسهٔ verifier |
| `verifier_version` | string | بله | نسخه |
| `verifier_build_sha256` | string | بله | SHA-256 |
| `capability_profile_id` | string | بله | profile نسخه‌دار |
| `capability_results` | array | بله | هر capability دقیقاً یک بار |

هر capability result شامل `capability_id`, `available` (boolean), `evidence` (string/null) است. آرایه بر اساس capability_id مرتب و unique است.

### 4.3 Manifest reference

دقیقاً شامل `manifest_id`, `manifest_version`, `artifact_id`, `artifact_sha256` است. تمام مقادیر باید با Manifest ارائه‌شده و digest آن برابر باشند.

### 4.4 Observed inventory

شامل `raw_capture` (object)، `canonical_objects[]` و `capture_complete` (boolean) است. raw_capture opaque JSON object ولی closed-world برای schema verifier نیست؛ آن صرفاً evidence خام است و در هیچ query یا command تفسیر نمی‌شود. canonical_objects هر یک شامل `object_type`, `object_name`, `object_sha256`, `canonical_definition` است. آرایه بر اساس `(object_type, object_name)` مرتب و unique است. اگر capture_complete false باشد، EXACT_MATCH ممنوع است.

### 4.5 Schema fingerprint

شامل `algorithm` (دقیقاً SHA-256)، `canonicalizer_id`, `canonicalizer_version`, `object_count` (integer غیرمنفی)، `root_sha256` و `complete` (boolean) است. complete=false مانع EXACT_MATCH است.

### 4.6 Integrity results

شامل `integrity_check` و `foreign_key_check` و `baseline_comparison` است. هر check شامل `status` (`PASS`, `FAIL`, `ERROR`, `NOT_RUN`)، `rows` (array typed)، `diagnostic_code` (string/null) است. baseline_comparison یکی از `EXACT`, `DIFFERENT`, `UNAVAILABLE` است. ERROR/NOT_RUN/UNAVAILABLE مانع EXACT_MATCH است؛ FAIL/DIFFERENT mismatch است.

### 4.7 History observation

شامل `table_present` (boolean)، `table_schema_sql` (string/null)، `row_count` (integer غیرمنفی/null)، `rows[]`، `read_status` (`READ`, `ABSENT`, `ERROR`)، `classification` (enum: `EMPTY_DATABASE`, `KNOWN_CLEAN`, `KNOWN_LEGACY_V9`, `HISTORY_ABSENT_SCHEMA_PRESENT`, `HISTORY_PARTIAL_OR_MALFORMED`, `UNKNOWN_SCHEMA`, `UNREADABLE_OR_UNSTABLE`)، `legacy_prefix_evidence_ids[]` و `diagnostic_code` (string/null) است. هر row دقیقاً `version` (integer غیرمنفی) و `migration_name` (string) دارد. rows بر اساس version صعودی ثبت می‌شوند و نباید duplicate version داشته باشند؛ duplicate واقعی باید در report به‌صورت limitation/error حفظ شود و با دستکاری حذف نشود. در این حالت schema باید با representation raw_rows جداگانه در limitation ثبت شود؛ ردیف‌ها نباید از دست بروند.

### 4.8 Match result

فقط یکی از `EXACT_MATCH`, `EXPLAINED_VARIANCE`, `MISMATCH`, `INDETERMINATE`, `BLOCKED`. اولویت قطعی: BLOCKED > INDETERMINATE > MISMATCH > EXPLAINED_VARIANCE > EXACT_MATCH. هیچ Authorization نمی‌تواند این نتیجه را override کند.

### 4.9 Recommendation و limitations

Recommendation شامل `action` (`NO_ACTION`, `REVIEW_REQUIRED`, `STOP`)، `summary` (1..2048) و `proposed_operation_ids[]` (ordered) است. این فیلد توصیه است و هیچ operation را اجرا نمی‌کند.

هر limitation شامل `limitation_id`, `severity` (`INFO`, `WARNING`, `BLOCKING`), `check_id`, `diagnostic_code`, `description` است. فهرست limitations ترتیب ثبت را حفظ می‌کند.

## 5. Recovery Authorization payload

### 5.1 تصمیم و هویت

| Field | Type | Required | Constraint |
|---|---|---:|---|
| `authorization_id` | string | بله | immutable |
| `authorization_version` | string | بله | semantic version |
| `decision` | enum | بله | `APPROVE_EXACT_SCOPE`, `REJECT` |
| `approver_identity` | object | بله | §5.2 |
| `approved_at_utc` | string | بله | RFC3339 UTC Z |
| `expires_at_utc` | string | بله | RFC3339 UTC Z؛ غیرقابل null |
| `identity_evidence` | object | بله | §5.3 |

### 5.2 Approver identity

| Field | Type | Required | Constraint |
|---|---|---:|---|
| `identity_scheme` | string | بله | باید در Manifest approval_policy مجاز باشد |
| `subject_id` | string | بله | شناسهٔ پایدار در authority مربوط |
| `issuer` | string | بله | نام/شناسهٔ authority |
| `display_name` | string/null | بله | صرفاً نمایشی |

این object claim هویتی است و در Milestone A احراز نمی‌شود. رشتهٔ نام یا subject_id امضای معتبر نیست.

### 5.3 Identity evidence

شامل `evidence_type` (`SIGNED_ATTESTATION_REFERENCE`, `AUDIT_RECORD_REFERENCE`, `MANUAL_ATTESTATION_REFERENCE`)، `evidence_locator` (string)، `evidence_sha256` (SHA-256)، `verification_profile_id` (string) است. این ساختار reference قابل ممیزی را ثبت می‌کند؛ verifier مربوط به Milestone A صحت signature، identity یا authority را بررسی نمی‌کند.

### 5.4 Snapshot و artifact bindings

Authorization payload همچنین دقیقاً شامل:

- `snapshot_binding`: `snapshot_id`, `backup_sha256`.
- `manifest_binding`: `manifest_id`, `manifest_version`, `manifest_artifact_id`, `manifest_sha256`.
- `preflight_binding`: `preflight_id`, `report_artifact_id`, `report_sha256`, `match_result`.
- `operation_binding`: `operation_ids[]`, `operation_set_sha256`.
- `postcondition_binding`: `postcondition_ids[]`, `postcondition_set_sha256`.
- `restore_plan_binding`: `restore_plan_id`, `restore_plan_sha256`.
- `target_lineage`: برابر Manifest target_lineage.
- `approved_variance_ids[]`: set-like unique و مرتب؛ فقط برای EXPLAINED_VARIANCE مجاز و باید دقیقاً با varianceهای مجاز scope برابر باشد.
- `decision_rationale`: string، 1..2048.

تمام binding objectها required و closed-world هستند. شناسه‌ها و hashها باید با Manifest و Report مشخص برابر باشند. `match_result` در Authorization باید عین Report باشد. برای `APPROVE_EXACT_SCOPE`، match_result فقط EXACT_MATCH یا EXPLAINED_VARIANCE مجاز است؛ برای REJECT هر نتیجه‌ای مجاز است.

### 5.5 Digest composition و order semantics

سه digest ترکیبی به شکل زیر تعریف می‌شوند؛ همگی SHA-256 lowercase hex روی JCS UTF-8 bytes:

1. `operation_set_sha256`: hash از آرایهٔ کامل operation step objects از Manifest، با ترتیب اصلی و بدون projection یا حذف توضیحات.
2. `postcondition_set_sha256`: hash از آرایهٔ کامل postcondition objects از Manifest، با ترتیب اصلی.
3. `restore_plan_sha256`: hash از object کامل backup_restore در Manifest.

برای این سه digest، domain prefixهای ثابت:
- `ANALYZER-RECOVERY-OPERATIONS-V1\n`
- `ANALYZER-RECOVERY-POSTCONDITIONS-V1\n`
- `ANALYZER-RECOVERY-RESTORE-PLAN-V1\n`

`operation_ids[]` و `postcondition_ids[]` باید دقیقاً ترتیب متناظر در Manifest را حفظ کنند. هر reordering، حذف، اضافه یا تغییر محتوا digest را عوض می‌کند. این digestهای ترکیبی صرفاً binding ساختاری‌اند؛ اجرای operation یا صحت restore plan را ثابت نمی‌کنند.

### 5.6 Expiry semantics

`expires_at_utc` اجباری و غیر-null است. Authorization از لحظهٔ `now_utc >= expires_at_utc` منقضی است. شرط `now_utc < expires_at_utc` لازم است. `approved_at_utc < expires_at_utc` الزامی است. بررسی زمان فقط با reference instant صریح UTC ورودی انجام می‌شود؛ system clock در core validator خوانده نمی‌شود. این قاعده برای جلوگیری از ابهام expiry انتخاب شده و جایگزین هر برداشت ضمنی از DB-DES-035 است.

## 6. Cross-artifact binding و مرحله‌بندی اعتبارسنجی

1. ابتدا syntax، UTF-8، duplicate keys، envelope، schema و digest هر Artifact جداگانه بررسی می‌شود.
2. Report فقط به Manifestی bind می‌شود که `manifest_id`, `manifest_version`, `artifact_id` و `artifact_sha256` آن دقیقاً برابر باشد.
3. Authorization فقط به snapshot، Manifest و Report با identity/hash دقیق bind می‌شود.
4. operation/postcondition/restore-plan digestها از اشیای کامل و ordered تعریف‌شده در §5.5 دوباره محاسبه می‌شوند.
5. Milestone A فقط نتیجهٔ ساختاری `VALID` یا `ARTIFACT_INVALID` می‌دهد. برای Authorization هیچ status با معنای approved/authorized/valid authorization صادر نمی‌کند؛ صرفاً `STRUCTURE_VALID_UNAUTHENTICATED` یا `STRUCTURE_INVALID` در check داخلی مجاز است.
6. ارزیابی نهایی Authorization تنها پس از قبولی Preflight و snapshot verification انجام می‌شود؛ هویت و signature نیازمند verifier مستقل و trusted است.
7. Authorization نمی‌تواند BLOCKED، INDETERMINATE، MISMATCH، evidence مفقود یا limitation blocking را waive کند.

## 7. Canonical ordering قطعی V1

فقط آرایه‌های زیر set-like هستند و باید unique و lexicographically مرتب شوند:

- Manifest `expected_inventory.objects`: tuple `(object_type, object_name)`.
- آرایه‌های string مربوط به compile options، capabilities، accepted build hashes، identity schemes و forbidden operations: ترتیب رشته‌ای UTF-8 bytewise.
- Authorization `approved_variance_ids`: ترتیب رشته‌ای UTF-8 bytewise.
- Report `canonical_objects`: tuple `(object_type, object_name)`.
- Report `capability_results`: `capability_id`.

تمام آرایه‌های دیگر ordered هستند و ترتیب معنایی آن‌ها حفظ می‌شود؛ به‌ویژه columns، constraints، index key/auxiliary terms، FK columns/ordinal، operations، preconditions، postconditions، history rows و limitations. آرایهٔ ناشناخته‌ای که در این فهرست نیست، خودکار sort نمی‌شود.

## 8. Result و محدودیت Milestone A

- Milestone A overall result فقط `VALID` یا `ARTIFACT_INVALID` است.
- اگر schema object در این supplement تعریف نشده یا parser نتواند آن را بدون ابهام validate کند، نتیجه نباید VALID باشد؛ check باید `UNSUPPORTED_SCHEMA_COMPONENT` گزارش کند و overall را ARTIFACT_INVALID نگه دارد تا schema تکمیل/نسخه‌بندی شود.
- اعتبار ساختاری Authorization به معنی authenticated identity، approval معتبر، authorization نهایی یا capability اجرای Recovery نیست.
- نتیجهٔ EXACT_MATCH و سایر match statusها فقط در فازهای بعدی قابل صدورند.

## 9. JCS conformance vectors و resource policy

پیش از پیاده‌سازی باید سه test vector مستقل برای Manifest، Report و Authorization تصویب شوند که شامل canonical input bytes، domain prefix و expected SHA-256 باشند. این سند مقادیر digest نمونه تولید نمی‌کند؛ vectorها باید با پیاده‌سازی مرجع RFC 8785 و محاسبهٔ مستقل cross-check شوند. هر تغییر در vectorها یا canonicalization profile نیازمند ثبت نسخه است.

محدودیت‌های byte size، nesting depth، تعداد آرایه‌ها و زمان مصرف CPU در schema منبع تعیین نشده‌اند. این مقادیر نباید در artifactها وارد شوند. پیاده‌سازی آینده باید آن‌ها را در validator profile نسخه‌دار به‌عنوان implementation policy تعریف کند و boundary test داشته باشد؛ این supplement عمداً مقدار عددی اختراع نمی‌کند.

## 10. اصلاحات لازم در اسناد وابسته

پس از تصویب این supplement:
- DB-DES-038 §14.2 تا §14.6 باید به DB-DES-039 ارجاع دهند و موارد بسته‌شده را blocker باز تلقی نکنند.
- V03 و V12 باید مطابق تفکیک structural validation و final authorization assessment تفسیر شوند.
- V14 باید فقط روی آرایه‌های فهرست‌شده در §7 اعمال شود.
- V51 expiry باید با قاعدهٔ §5.6 تست شود.
- V52 باید operation IDs و digest کامل ordered operation objects را مقایسه کند.
- V57 نباید در Milestone A «authorization-valid» گزارش کند؛ این سناریو متعلق به مرحلهٔ پس از snapshot verification و identity verification مستقل است.
- V01–V58 matrix تغییر نمی‌کند؛ این سند فقط schema و semantics لازم را تکمیل می‌کند.

## 11. وضعیت و مرزبندی

- DB-DES-039 سند طراحی schema supplement است؛ JSON Schema اجرایی، validator، code، test، fixture اجرایی یا recovery tool تولید نشده است.
- هیچ migration، ORM، trigger، schema، history، داده یا دیتابیس تغییر نکرد.
- هیچ تست، اسکریپت، برنامه یا فرمانی اجرا نشد و هیچ دیتابیس عملیاتی باز یا بررسی نشد.
- Stage 7، `reply.md` و `zErrors.md` دست‌نخورده ماندند.
- شاخص Database همچنان 65%، Task 033 همچنان 6/8 (75%) و dashboard task count بدون تغییر است؛ این سند طراحی، معیار اجرایی یا Workbook acceptance را نمی‌بندد.
- Milestone A همچنان نیازمند Task اجرایی ثبت‌شده و دستور صریح مستقل مالک است؛ Milestones B–D و Recovery عملیاتی نیز مجوز جداگانه می‌خواهند.

## 12. تأیید GitHub

- Creation commit: `65fab6663d679e8db40f28bdbc4194f80206607a`.
- Verified final blob SHA: `85fa6aa95b0e9d9e52fd5bf0d2ff2f0f85658cc2`.


## 13. Amendment 1 — بازبینی سازگاری داخلی و موارد مسدودکنندهٔ باقی‌مانده (2026-12-10)

این amendment بر متن قبلی اولویت دارد. بازبینی DB-DES-039 در برابر DB-DES-035، DB-DES-036، DB-DES-037 و DB-DES-038 نشان داد سند از نظر جهت‌گیری مفید است، اما هنوز نباید به‌عنوان schema کاملاً machine-implementable یا بسته‌شدن تمام blockerهای DB-DES-038 معرفی شود.

### 13.1 اصلاحات انجام‌شده

1. ارجاع اشتباه `target_lineage` به §3.1 (که در واقع Source Evidence بود) حذف شد. این فیلد اکنون به registry مستقل lineage ارجاع می‌دهد؛ خود registry و enum نهایی هنوز باز هستند.
2. نمایش domain prefixها به یک backslash پیش از `n` اصلاح شد تا با قرارداد literal prefix در DB-DES-035 §3.3 یکسان باشد؛ پیاده‌سازی باید بایت‌های واقعی prefix را به‌صورت newline پایانی واحد تولید کند، نه دو کاراکتر backslash و n و نه دو backslash.
3. ادعای اینکه این سند به‌تنهایی تمام ابهام‌های DB-DES-038 §14.2 تا §14.6 را می‌بندد، محدود شد. موارد باز زیر صریحاً باقی می‌مانند.

### 13.2 موارد باز ساختاری — Manifest

- **Canonical object schemas:** در table constraint، فیلد `details` هنوز typed schema کامل برای CHECK/UNIQUE/PRIMARY_KEY/FOREIGN_KEY ندارد. جزئیات FK شامل parent table، parent columns، ON UPDATE/DELETE، MATCH، deferrability و ordinal mapping باید دقیق تعریف شود. همچنین type و allowed values برای `index.origin`، timing/event، sequence applicability و تعریف `attached_to` باید با SQLite catalog semantics هماهنگ شوند.
- **SQLite object taxonomy:** DB-DES-037 §14.4 الزام می‌کند virtual-table declaration، module name و shadow-table classification جداگانه ثبت شوند. enum فعلی `object_type` آن‌ها را مدل نمی‌کند. نباید virtual table یا shadow table را به‌زور table معمولی طبقه‌بندی کرد یا module ناشناخته را load کرد. باید descriptor و raw evidence جداگانه تعریف شود.
- **Sequence semantics:** `sequence` در این سند به‌عنوان object_type آمده، اما باید روشن شود آیا این یک synthetic inventory descriptor برای `sqlite_sequence` است یا schema object مستقل؛ همچنین رابطهٔ آن با AUTOINCREMENT table باید مشخص شود.
- **Variance typing:** `expected_value` و `allowed_values` به‌صورت generic typed values ذکر شده‌اند، اما JSON type algebra، null handling، equality semantics و field-path allowlist تعریف نشده است. تا آن زمان variance قابل پیاده‌سازی نیست.
- **Data invariant registry:** schema پارامترها و expected_result وابسته به `query_id` است، اما registry نسخه‌دار queryها، schema دقیق هر result و semantics comparator/tolerance ارائه نشده است. query ID ناشناخته باید unsupported تلقی شود، نه صرفاً string معتبر.

### 13.3 موارد باز ساختاری — Report

- `object_results[]` و `data_invariant_results[]` در payload الزامی‌اند اما schema عضوهایشان تعریف نشده است. هرکدام باید به Manifest item و observed object/query دقیق bind شوند و status، expected/actual typed evidence، diagnostic و variance reference داشته باشند.
- `integrity_results.*.rows[]` نوع دقیق rowها را ندارد؛ باید خروجی integrity_check و foreign_key_check جداگانه با ستون‌ها و ordering دقیق تعریف شود.
- `history_observation` تناقض دارد: `rows[]` duplicate version را ممنوع می‌کند، اما هم‌زمان می‌گوید duplicate واقعی باید بدون حذف حفظ شود. پیشنهاد قبلی `raw_rows` در schema اعلام نشده و قرار دادن raw_rows داخل limitation نیز schema closed-world را نقض می‌کند. باید یک representation صریح برای raw observation و یک parsed/classified view تعریف شود؛ هیچ ردیف واقعی نباید حذف یا deduplicate شود.
- `raw_capture` هم‌زمان «opaque» و «evidence خام» معرفی شده، اما raw byte preservation، JSON representation، duplicate-key handling و digest scope آن مشخص نیست. باید روشن شود raw capture، متن/bytes encoded است یا parsed JSON object. تا آن زمان، آن را به‌عنوان canonical evidence مستقل قابل hash تلقی نکنید.
- `authorization_reference` در Report فقط object/null معرفی شده و nested fields مشخص نیستند.
- قاعدهٔ «inventory صفر» برای خالی بودن `object_results` با Manifest که expected_inventory.objects را حداقل یک مورد می‌خواهد ناسازگار است؛ باید به inventory مشاهده‌شده یا تعریف دقیق منظور از inventory ارجاع داده شود.

### 13.4 Cross-artifact digest و bindingهای حل‌نشده

- `artifact_sha256`, `manifest_sha256` و `report_sha256` باید دقیقاً به یک مفهوم واحد اشاره کنند: پیشنهاد این بازبینی آن است که این‌ها مقدار `integrity.digest` باشند، نه hash فایل pretty-printed و نه raw file bytes. این پیشنهاد نیازمند تصویب و درج صریح در schema است.
- `backup_sha256` باید مشخص کند hash فایل اصلی snapshot است یا hash مجموعهٔ coordinated main/WAL/SHM؛ DB-DES-037 می‌گوید WAL sidecar set ممکن است بخشی از backup سازگار باشد، پس یک فیلد hash مبهم کافی نیست. snapshot binding باید به backup artifact identity و digest manifest آن مجموعه bind شود.
- operation/postcondition/restore-plan composite digestها در DB-DES-039 تعریف شده‌اند اما prefixهای آن‌ها در DB-DES-035 وجود ندارند. prefixهای پیشنهادی باید تصویب و به‌عنوان extension صریح قرارداد domain separation ثبت شوند. علاوه بر این، معنای دقیق JCS input (آرایه/آبجکت کامل بدون envelope) باید در vectorهای مستقل تثبیت شود.
- `restore_plan_id` در binding وجود دارد ولی در Manifest `backup_restore` چنین IDای تعریف نشده است؛ باید فیلد افزوده یا binding اصلاح شود.
- Authorization expiry semantics در این سند تصمیم طراحی تازه است. DB-DES-035 expiry field/condition را تعیین نکرده و DB-DES-038 صریحاً منع حدس‌زدن کرده بود؛ بنابراین `expires_at_utc` تا تصویب مالک فقط proposal است و blocker §14.5 را خودکار نمی‌بندد.

### 13.5 وضعیت و تفسیر پیاده‌سازی

- این Amendment صرفاً ناسازگاری‌ها را آشکار و دو خطای روشن ارجاع/نمایش prefix را اصلاح می‌کند؛ موارد باز بالا به معنی آن است که DB-DES-039 هنوز supplement نهایی و قابل پیاده‌سازی مستقل نیست.
- V03 در Milestone A فقط structural parse/digest را می‌آزماید؛ V57 final authorization validity را در Milestone A نمی‌آزماید.
- V14 فقط روی set-like arrays دارای sort key صریح در §7 اعمال می‌شود. هیچ array ناشناخته‌ای auto-sort نمی‌شود.
- DB-DES-038 §14.2–§14.6 تا تصویب و تکمیل موارد باز این amendment، به‌عنوان blockers باقی می‌مانند.
- هیچ کد، JSON Schema اجرایی، test vector، تست، fixture اجرایی، Migration، ORM، schema، history، داده یا دیتابیس در این بازبینی تغییر نکرد؛ هیچ تست یا فرمانی اجرا نشد و هیچ دیتابیس عملیاتی باز نشد.


## 14. Amendment 2 — تکمیل ساختارهای قابل‌تعیین و Decision Gateهای باقی‌مانده (2026-12-10)

این amendment بر بخش‌های قبلی و Amendment 1 اولویت دارد. هدف آن بستن تناقض‌های ساختاری با schemaهای صریح‌تر است، بدون ادعای تعیین مواردی که به registry، محیط اجرایی یا تصمیم مالک وابسته‌اند. هر جا منبع runtime یا parser versioned لازم است، فقدان آن باید به `INDETERMINATE` یا `BLOCKED` منجر شود؛ نه به مقدار حدسی.

### 14.1 مدل واحد برای typed JSON value

هرجا این سند از «typed value» استفاده می‌کند، منظور دقیقاً یکی از این شکل‌هاست:

- JSON null؛
- boolean؛
- integer با مقدار صحیح در بازهٔ safe integer؛
- string؛
- array از typed valueها؛
- object با کلیدهای string و valueهای typed.

JSON number غیرصحیح، exponent notation، NaN و Infinity در تمام artifactها ممنوع است. Objectهای typed-value درون schemaهای امنیتی همچنان closed-world نیستند فقط در نقاطی که صریحاً به‌عنوان value payload معرفی شده‌اند؛ آن‌ها دادهٔ opaque هستند و نباید به‌عنوان دستور، SQL، path یا expression اجرا شوند. Duplicate key در تمام سطوح ممنوع است.

### 14.2 Canonical SQLite object taxonomy

برای جلوگیری از طبقه‌بندی اشتباه، inventory descriptor دارای `object_type` از enum زیر است:

`table`, `index`, `trigger`, `view`, `sequence`, `virtual_table`, `shadow_table`.

قواعد:

1. `virtual_table` نمایندهٔ declaration متناظر با `CREATE VIRTUAL TABLE` در catalog است؛ descriptor دقیقاً `object_name`, `module_name`, `module_arguments_raw`, `create_sql_raw`, `module_identity` را دارد.
2. `module_identity` شامل `module_name`, `implementation_id` (nullable), `implementation_version` (nullable), `safe_read_profile_id` (nullable) و `trusted_registration_evidence_id` (nullable) است. نام module به‌تنهایی هویت یا ایمنی آن را ثابت نمی‌کند.
3. `shadow_table` یک catalog object مستقل با `object_name`, `owning_virtual_table`, `module_name`, `classification_source` (`TABLE_LIST`, `MODULE_DECLARATION`, `OWNER_EVIDENCE`), `raw_sql` (nullable) و `observed_columns` دارد. shadow table در inventory حفظ می‌شود اما هرگز به‌عنوان business table عادی canonicalize نمی‌شود.
4. `table_list` اگر در SQLite build موجود باشد، evidence طبقه‌بندی نوع table/view/shadow/virtual است. نبود capability موردنیاز، `capture_complete=false` و نتیجهٔ معنایی `INDETERMINATE` می‌دهد؛ fallback خاموش به table معمولی ممنوع است.
5. هیچ module یا extension برای تکمیل inventory بارگذاری نمی‌شود. در صورت نبود safe-read profile تأییدشده، catalog evidence می‌تواند ثبت شود، اما query داده‌ای روی virtual table اجرا نمی‌شود و `EXACT_MATCH` ممنوع است.
6. `sequence` صرفاً descriptor مصنوعی برای ردیف‌های `sqlite_sequence` است، نه object مستقل در `sqlite_schema`. هر ردیف شامل `table_name` و `sequence_value` غیرمنفی است و فقط برای جدول دارای AUTOINCREMENT ثبت می‌شود. وجود `sqlite_sequence` و ردیف‌هایش به‌عنوان metadata evidence ثبت می‌شود؛ نام‌گذاری آن به‌عنوان table عادی در expected inventory ممنوع است.

### 14.3 Canonical table constraints

در table canonical definition، `constraints[]` هر عضو را بر اساس نوع به یکی از شکل‌های زیر محدود می‌کند. `ordinal` ترتیب کشف در DDL/canonical parser است و هرگز مرتب‌سازی مجدد نمی‌شود.

- **CHECK:** `details = { expression_raw: string }`. Expression از DDL استخراج می‌شود؛ canonicalizer آن را ارزیابی یا ساده‌سازی نمی‌کند. برابری فقط با parser versioned و rule set صریح مجاز است؛ در غیر این صورت raw expression comparison و در صورت ambiguity، INDETERMINATE.
- **UNIQUE / PRIMARY_KEY:** `details = { conflict_clause: enum/null, key_terms: array }`. هر key term شامل `ordinal`, `column_name`, `collation` (nullable), `descending` است. ترتیب key terms حفظ می‌شود. برای table-level primary key، ترتیب و ordinal واقعی حفظ می‌شود؛ مقدارهای PRAGMA به‌تنهایی جایگزین DDL evidence نیستند.
- **FOREIGN_KEY:** `details = { parent_table, column_pairs[], on_update, on_delete, match_name, deferrable, initially_deferred }`. هر pair شامل `ordinal`, `child_column`, `parent_column` (nullable اگر parent column در DDL omitted باشد) است. actionها فقط `NO ACTION`, `RESTRICT`, `SET NULL`, `SET DEFAULT`, `CASCADE` هستند. `match_name` رشتهٔ ثبت‌شده در DDL است؛ مقدار null فقط وقتی مجاز است که DDL آن را مشخص نکرده باشد. `deferrable` و `initially_deferred` boolean هستند و باید از DDL parser استخراج شوند، نه از `foreign_key_list`. `PRAGMA foreign_key_list` metadata مکمل است و باید id/seq را برای حفظ گروه‌بندی و ترتیب ثبت کند.
- هر constraint همچنین `name` (nullable) و `raw_sql` (nullable) دارد. constraint نام‌گذاری‌شده و unnamed باید تمایز خود را حفظ کند.

Table-level options دقیقاً شامل `without_rowid` و `strict` (boolean) هستند. Column descriptor علاوه بر فیلدهای پیشین، `primary_key_ordinal` integer غیرمنفی، `hidden_code` integer، `generated_kind` enum و `default_sql` raw nullable را نگه می‌دارد. هر مقدار metadata که در نسخهٔ SQLite قابل مشاهده نیست null فرض نمی‌شود؛ باید با capability failure/limitation مشخص شود.

### 14.4 Index، trigger، view و raw DDL semantics

1. Index `origin` فقط یکی از `c` (CREATE INDEX)، `u` (UNIQUE constraint)، `pk` (PRIMARY KEY constraint) است، مطابق metadata `index_list`. مقادیر ناشناخته رد نمی‌شوند به‌عنوان یکی از این سه؛ نتیجه INDETERMINATE و raw output حفظ می‌شود.
2. هر index key term دقیقاً `seqno`, `cid`, `name`, `desc`, `collation`, `key` metadata خام را نگه می‌دارد. canonical semantic term علاوه بر آن `term_kind` و expression SQL را دارد. `cid=-2` به معنی expression marker و `cid=-1` rowid marker است؛ این اعداد نباید به ordinal یا column ID داخلی تبدیل شوند. key term و auxiliary term تفکیک می‌شوند.
3. متن اصلی `sqlite_schema.sql` برای index/trigger/view/virtual table به‌صورت raw text evidence حفظ می‌شود. متن raw برای canonicalization معنایی با whitespace/regex rewrite نمی‌شود.
4. Trigger descriptor: `attached_table`, `timing` (`BEFORE`, `AFTER`, `INSTEAD_OF`), `event` (`INSERT`, `UPDATE`, `DELETE`), `update_of_columns[]` (ordered)، `when_sql` (nullable)، `body_sql`، `raw_sql`. parser ناشناخته یا ambiguous موجب INDETERMINATE است.
5. View descriptor: `raw_sql` و `select_sql` هر دو required string؛ اگر view SQL در catalog null باشد، canonical definition قابل صدور نیست و result INDETERMINATE است.
6. `attached_to` فقط برای index/trigger معنی دارد: index به جدول، trigger به جدول یا view؛ برای سایر نوع‌ها null است. در virtual/shadow descriptor فیلدهای owner جداگانه استفاده می‌شوند.

### 14.5 Variance schema و field-path safety

Variance entry دقیقاً شامل `variance_id`, `field_path`, `value_type`, `expected_value`, `allowed_values[]`, `rationale` است.

- `value_type` یکی از `NULL`, `BOOLEAN`, `INTEGER`, `STRING` است؛ array/object variance در V1 مجاز نیست.
- `expected_value` و هر عضو `allowed_values` باید دقیقاً از همان type باشند؛ null فقط در type= NULL.
- `allowed_values` non-empty و unique است و باید شامل expected_value نباشد؛ expected value همان baseline است و allowed values فقط varianceهای مجازند.
- `field_path` از grammar محدود dot-separated identifier segments پیروی می‌کند؛ index array، wildcard، JSONPath، pointer و pathهای پویا ممنوع‌اند.
- هر path باید در allowlist نسخه‌دار canonicalization profile موجود باشد و به یکی از scalar fieldهای قابل variance اشاره کند؛ object identity، object type/name، operation IDs، digest، lineage، evidence, snapshot binding و security fields هرگز variance‌پذیر نیستند.
- comparator فقط type-aware exact equality است؛ coercion ممنوع است. مقایسهٔ case-insensitive یا numeric tolerance بدون schema query اختصاصی ممنوع است.

### 14.6 Versioned data-invariant query registry

هر `query_id` باید در registry مستقل و immutable با کلید `(query_id, query_version)` تعریف شده باشد. Registry entry شامل `query_id`, `query_version`, `statement_id`, `parameter_schema`, `result_schema`, `comparator_allowlist[]`, `read_only_proof_id`, `description` است.

- Artifact فقط `statement_id` را ارجاع می‌دهد؛ SQL text یا SQL fragment در Manifest ممنوع است.
- پارامترها مطابق JSON Schema versioned registry هستند؛ parameter نامعلوم، مفقود یا اضافه رد می‌شود.
- result schema دقیقاً column name، type، nullability و row ordering را مشخص می‌کند.
- query باید در build ثابت verifier از قبل ثبت شده باشد؛ query ناشناخته یا version ناسازگار `UNSUPPORTED_SCHEMA_COMPONENT` است.
- comparator/tolerance فقط مطابق registry entry مجاز است؛ در V1 tolerance عددی فقط برای queryای مجاز است که registry صریحاً آن را تعریف کند.
- تا زمان تصویب و ثبت registry واقعی queryهای موردنیاز، `data_invariants` باید خالی باشد؛ این به معنی گذراندن invariantها نیست و هیچ data invariant ادعایی تولید نمی‌شود.

### 14.7 Report result schemas

**Object result** هر عضو `object_results[]` دقیقاً شامل `object_type`, `object_name`, `expected_definition_sha256` (string/null)، `observed_definition_sha256` (string/null)، `status` (`MATCH`, `EXPLAINED_VARIANCE`, `MISMATCH`, `MISSING`, `UNEXPECTED`, `UNSUPPORTED`, `NOT_CHECKED`), `variance_ids[]`, `diagnostic_code` (string/null)، `evidence_ref` (string/null) است. برای هر descriptor مورد انتظار و هر observed object باید یک result متناظر وجود داشته باشد؛ pair تکراری ممنوع است. `NOT_CHECKED` فقط با limitation متناظر مجاز است.

**Data invariant result** هر عضو `data_invariant_results[]` دقیقاً شامل `invariant_id`, `query_id`, `query_version`, `status` (`PASS`, `FAIL`, `ERROR`, `NOT_RUN`, `UNSUPPORTED`), `expected_result_sha256` (string/null)، `actual_result_sha256` (string/null)، `row_count` (integer/null)، `diagnostic_code` (string/null)، `evidence_ref` (string/null) است. نتیجه باید با Manifest invariant یکتا bind شود. NOT_RUN/UNSUPPORTED مانع EXACT_MATCH است.

**Integrity rows**:
- `integrity_check.rows[]` آرایهٔ ordered از string است؛ مقدار موفقیت مورد انتظار دقیقاً `ok` است. خروجی غیر `ok` عیناً حفظ می‌شود.
- `foreign_key_check.rows[]` آرایهٔ ordered از object شامل `table` (string), `rowid` (integer/null), `parent` (string), `fkid` (integer غیرمنفی) است. هر row عیناً حفظ می‌شود؛ مرتب‌سازی یا deduplicate ممنوع.
- هر check علاوه بر rows شامل `status`, `diagnostic_code` و `executed_capability_id` است. NOT_RUN/ERROR هرگز PASS تفسیر نمی‌شود.

**Authorization reference** در Report یا null است یا object دقیق شامل `authorization_id`, `artifact_id`, `artifact_sha256`, `decision`, `received_at_utc` است. این reference فقط association است و در Preflight اولیه باید null باشد. وجود آن به معنی اعتبار Authorization نیست.

### 14.8 History observation بدون حذف duplicate

برای رفع تناقض قبلی، `history_observation` شامل دو آرایهٔ مستقل است:

- `raw_rows[]`: هر ردیف مشاهده‌شده با ترتیب دقیق query result، شامل `row_ordinal` (صفرمبنا)، `version_value` (typed value)، `migration_name_value` (typed value)، `raw_row_sha256` (SHA-256 canonical typed row)؛ duplicateها حفظ می‌شوند.
- `parsed_rows[]`: projection فقط برای ردیف‌هایی که بدون ابهام parse شده‌اند؛ شامل `raw_row_ordinal`, `version` (integer غیرمنفی), `migration_name` (string). هیچ rowی حذف یا deduplicate نمی‌شود.

`read_status` و `classification` قبلی حفظ می‌شوند. اگر duplicate version، malformed row یا parse ambiguity رخ دهد، raw_rows همچنان کامل می‌ماند، parsed_rows فقط موارد parseشده را نشان می‌دهد و classification باید `HISTORY_PARTIAL_OR_MALFORMED` یا `UNKNOWN_SCHEMA` باشد. ترتیب raw_rows ترتیب واقعی دریافت از SQLite است؛ چون query بدون ORDER BY ترتیب تضمین‌شده ندارد، verifier باید query history را با ORDER BY روی کلیدهای خامِ تعریف‌شده اجرا کند یا `ordering_deterministic=false` ثبت کند. در هیچ حالت، sort پسینی نباید جای ترتیب query واقعی را پنهان کند.

### 14.9 Raw capture و snapshot backup set

**Raw capture** به‌جای object مبهم، یک descriptor صریح است: `encoding` (دقیقاً `UTF-8`)، `media_type` (دقیقاً `application/json`)، `canonical_json` (object)، `raw_capture_sha256` (SHA-256 روی JCS bytes)، `capture_complete` (boolean)، `capture_method_id` (شناسهٔ allowlisted). این representation raw SQLite bytes نیست؛ evidence خام catalog/query output در قالب JSON typed است. Duplicate key در JSON ورودی ممنوع است. اگر raw bytes اصلی SQLite لازم باشد، باید به‌عنوان backup artifact مستقل با file-set manifest ثبت شود، نه در raw_capture.

**Snapshot backup set** شامل `backup_set_id`, `members[]`, `set_manifest_sha256`, `consistency_evidence_id` است. هر member شامل `role` (`MAIN_DB`, `WAL`, `SHM`, `OTHER_REQUIRED_SIDEcar`), `logical_name`, `byte_length`, `sha256` و `present` است. هر role حداکثر یک بار؛ MAIN_DB دقیقاً یک بار و present=true. absent sidecar نیز با present=false ثبت می‌شود؛ member absent نباید byte_length/hash داشته باشد. برای present member هر دو الزامی‌اند. مجموعهٔ اعضا با role مرتب و unique است. set_manifest_sha256 از JCS object شامل backup_set_id و اعضای کامل مرتب‌شده محاسبه می‌شود؛ consistency_evidence_id به evidence روش snapshot هماهنگ اشاره می‌کند. هر تغییر در هر member، set digest را تغییر می‌دهد.

Snapshot Report باید به `backup_set_id` و `set_manifest_sha256` bind شود. `sha256_before` و `sha256_after` فقط hash MAIN_DB را نشان می‌دهند و نباید به‌جای digest کل set استفاده شوند. WAL/SHM sidecarها بخشی از set هستند اگر در consistency evidence اعلام شوند؛ تصمیم اینکه کدام sidecarها برای یک روش backup لازم‌اند متعلق به backup_method registry نسخه‌دار است.

### 14.10 Digest و bindingهای cross-artifact

1. در تمام فیلدهای `artifact_sha256`, `manifest_sha256`, `report_sha256` منظور مقدار `integrity.digest` همان envelope است، نه hash فایل pretty-printed و نه raw file bytes.
2. `backup_sha256` در Authorization حذف می‌شود و به دو فیلد `backup_set_id` و `backup_set_manifest_sha256` تبدیل می‌شود؛ این دو دقیقاً به Snapshot backup set §14.9 bind می‌شوند.
3. `restore_plan_id` به Manifest `backup_restore` افزوده می‌شود و در آن object required است؛ مقدار باید immutable و یکتا باشد.
4. Composite digestهای operation/postcondition/restore-plan در §5.5 همچنان proposal هستند؛ prefixهای آن‌ها در DB-DES-035 وجود ندارند. تا تصویب prefixها و test vectorهای independent، این digestها نباید در validator به‌عنوان قرارداد نهایی hard-code شوند.
5. برای سه Artifact envelope digest، domain prefix و digest scope عین DB-DES-035 §3.3 است؛ هرگونه تغییر باید با نسخه‌بندی مستقل انجام شود.

### 14.11 Decision Gates — نیازمند تصویب مالک یا registry مستقل

موارد زیر با schema نویسی بیشتر حل نمی‌شوند و باید تصمیم صریح داشته باشند:

| Gate | موضوع | آنچه پیش از implementation باید تصویب/ارائه شود |
|---|---|---|
| G1 | Lineage registry | مقادیر دقیق lineage و evidence requirements؛ از جمله clean/legacy-v9 و ممنوعیت استنتاج lineage |
| G2 | Data invariant registry | query_id/version، read-only proof، parameter/result schema واقعی |
| G3 | Virtual module trust | module allowlist، trusted implementation identity و safe-read profile؛ بدون آن virtual table باعث INDETERMINATE/BLOCKED است |
| G4 | Canonical parser profiles | نسخه و پشتیبانی parser برای DDL، CHECK/partial/expression indexes و trigger/view SQL |
| G5 | Backup method registry | روش‌های سازگار WAL، roleهای لازم، sidecar policy و evidence سازگاری snapshot |
| G6 | Authorization trust | identity scheme واقعی، issuer/trust root، signature/attestation verification و revocation policy |
| G7 | Expiry policy | آیا expiry اجباری است، clock authority، skew/grace و semantics؛ §5.6 فقط proposal است تا تصویب |
| G8 | Composite digest domain | تأیید سه prefix و JCS input دقیق برای operation/postcondition/restore plan |
| G9 | Resource limits | byte/depth/item/CPU limits به‌عنوان validator policy نسخه‌دار |
| G10 | Object taxonomy support | قابلیت‌های لازم SQLite و رفتار نسخه‌های فاقد table_list/table_xinfo/index_xinfo |

هیچ Gateای با placeholder، مقدار نمونه یا حدس پیاده‌سازی بسته تلقی نمی‌شود.

### 14.12 اثر بر DB-DES-038 و نتیجهٔ بازبینی

- DB-DES-038 §14.2 تا §14.6 فقط در بخش‌هایی که ساختار اکنون صریحاً در §14.2 تا §14.10 تعریف شده قابل بازنگری‌اند؛ Gateهای §14.11 باز می‌مانند.
- Milestone A مجاز نیست unsupported query/module/parser/lineage را به VALID تبدیل کند. اگر Artifact شامل componentی خارج از registry پشتیبانی‌شده باشد، overall `ARTIFACT_INVALID` یا status محافظه‌کارانهٔ تعریف‌شده در DB-DES-038 گزارش می‌شود؛ هیچ partial-validity نباید به معنای authorization تلقی شود.
- Authorization structural digest validation از identity/authority/expiry evaluation جداست. تصمیم REJECT همیشه REJECT باقی می‌ماند؛ تصمیم APPROVE تا بسته‌شدن Gateهای لازم و preflight/snapshot verification، از نظر اجرا غیرقابل اتکا است.
- این Amendment طراحی است؛ هیچ JSON Schema اجرایی، کد، تست vector، fixture اجرایی یا registry عملیاتی ایجاد نمی‌کند.


## 15. Amendment 3 — ارجاع به Lineage Registry نسخه‌دار (2026-12-10)

برای بستن ابهام G1، Registry مستقل `database/reports/DB_DES_040_LINEAGE_REGISTRY_V1.md` ایجاد شد. این Registry شناسه‌ها و وضعیت evidence را از operational eligibility جدا می‌کند.

- `CLEAN_V1`: زوج‌های دقیق v1–v17 مطابق DB-DES-032 ثبت شده‌اند؛ این تکمیل طراحی به معنی approval یا تطبیق یک snapshot واقعی نیست.
- `LEGACY_V9_V1`: marker v9 و continuation v10–v18 ثبت شده‌اند؛ evidence v1–v8 همچنان مفقود است و matching مثبت BLOCKED می‌ماند.
- `ADOPTED_BASELINE`: target lineage مجاز برای upgrade خودکار نیست؛ فقط candidate برای Recovery کنترل‌شده است.
- `UNKNOWN_OR_MIXED`: target lineage نیست و fail-closed می‌ماند.
- `CONTROLLED_RECOVERY_<stable-id>`: فقط برای Recovery مستقل و پس از ایجاد provenance/approval مخصوص همان مورد قابل تخصیص است.

**نتیجه G1:** ساختار Registry و طبقه‌بندی evidence در سطح طراحی تعریف شد؛ G1 به‌طور کامل بسته نیست. G1-LEGACY-PREFIX تا بازیابی evidence تاریخی واقعی v1–v8 BLOCKED باقی می‌ماند و CLEAN نیز برای matching عملیاتی به source artifact، snapshot، schema inventory و approval مستقل نیاز دارد.

این amendment هیچ enum اجرایی را در JSON Schema پیاده‌سازی نمی‌کند و هیچ Runner، test، fixture اجرایی، migration یا database را تغییر نمی‌دهد.


## 16. Amendment 4 — G2 Data Invariant Query Registry Evidence Review (2026-12-10)

برای Decision Gate G2، سند مستقل `database/reports/DB_DES_041_DATA_INVARIANT_QUERY_REGISTRY_V1.md` ایجاد شد. این سند شواهد موجود را از queryهای اجرایی تفکیک می‌کند.

- DB-DES-034 فقط خانواده‌های مفهومی cardinality، NULL، duplicate، orphan و key-domain را نام می‌برد؛ query، جدول/کلید، predicate، پارامتر یا expected result مشخصی ارائه نمی‌کند.
- DB-DES-035 و DB-DES-039 ساختار هر Manifest data invariant و comparatorهای مجاز را تعریف می‌کنند، اما query registry و schemaهای وابسته به query_id را ندارند.
- DB-DES-036 و DB-DES-037 الزام fixed/versioned internal allowlist و منع SQL آزاد را بیان می‌کنند، اما محتوای allowlist و read-only proof برای business data invariantها را تعیین نمی‌کنند.
- SQLite integrity_check و foreign_key_check، checkهای مستقل integrity هستند و نباید به‌عنوان business data_invariants ثبت شوند. Migration-history/catalog reads نیز verifier introspection هستند، نه business invariants.
- هیچ query_id اجرایی، SQL، پارامتر، expected result، comparator یا tolerance حدس زده یا ثبت نشده است. تا ایجاد Registry واقعی و تأییدشده، Manifest.data_invariants باید خالی بماند؛ خالی بودن آن PASS نیست و نبود coverage باید limitation/INDETERMINATE باقی بماند.

**نتیجه G2:** BLOCKED — SPECIFICATION/EVIDENCE MISSING. سند DB-DES-041 فقط evidence review و closure criteria است و Registry اجرایی یا query allowlist ایجاد نمی‌کند.

هیچ کد، JSON Schema اجرایی، query، verifier، test، fixture اجرایی، migration، ORM، schema، history، داده یا دیتابیس تغییر نکرد. هیچ تست/فرمان اجرا نشد و هیچ دیتابیس عملیاتی باز یا بررسی نشد. Dashboard Database بدون تغییر است: 11 DONE / 26 PARTIAL / 0 OPEN، شاخص 65% و Task 033 برابر 6/8 (75%).


---

## 17. Amendment 5 — G3 Virtual Module Trust Registry Evidence Review

تاریخ: 2026-12-10  
وضعیت: DESIGN EVIDENCE REGISTER — G3 BLOCKED; NO MODULE APPROVED

برای Decision Gate G3، سند مستقل `database/reports/DB_DES_042_VIRTUAL_MODULE_TRUST_REGISTRY_V1.md` ایجاد شد.

### نتیجهٔ بررسی

- DB-DES-037 §5 الزام می‌کند virtual-table declaration، module name و SQL خام ثبت شوند؛ shadow tableها باید از business table عادی تفکیک شوند.
- DB-DES-037 بارگذاری module/extension برای تکمیل inventory را منع می‌کند و بدون safe-read contract مشخص، اجرای query داده‌ای روی virtual table را مجاز نمی‌داند.
- DB-DES-039 §14.2 ساختار لازم برای `module_identity` را پیشنهاد می‌کند: module name، implementation ID/version، safe-read profile ID و trusted-registration evidence ID؛ اما مقادیر واقعی این فیلدها را فراهم نمی‌کند.
- DB-DES-039 §14.11، G3 را صریحاً به module allowlist، trusted implementation identity و safe-read profile وابسته می‌کند.
- هیچ منبع بررسی‌شده module allowlist واقعی، implementation/build identity، binary/source provenance، registration evidence یا safe-read profile تأییدشده‌ای ارائه نمی‌دهد.
- نام module به‌تنهایی هویت implementation یا ایمنی callbackها را اثبات نمی‌کند؛ read-only SQLite connection نیز به‌تنهایی اثبات side-effect-free بودن module نیست.

### تصمیم G3

**G3: BLOCKED — TRUST IDENTITY AND SAFE-READ EVIDENCE MISSING.**

- هیچ module یا extension تأیید یا ثبت نمی‌شود.
- هیچ allowlist اجرایی و هیچ query permission برای virtual table ایجاد نمی‌شود.
- catalog evidence خام می‌تواند ثبت شود؛ اما بدون identity و safe-read profile معتبر، data query روی virtual table ممنوع و EXACT_MATCH غیرمجاز است.
- shadow-table ownership باید با evidence و classification source مشخص شود؛ حدس بر اساس نام یا prefix ممنوع است.
- بستن Gate نیازمند implementation identity/version/build، provenance، مسیر registration، policy بارگذاری، safe-read profile، shadow ownership evidence و regression vectors مستقل است.

### تغییرات و مرزبندی

- DB-DES-042 ایجاد شد؛ commit: `673929362ecf15891be8d82b31a9abc687fffe02`.
- DB-DES-042 پس از fetch تأیید شد؛ blob SHA: `8b0d484803f70dfb1e88ab82cd9fc6b50ca0bbd5`.
- هیچ Task اجرایی ثبت یا بسته نشد؛ Dashboard Database بدون تغییر: 11 DONE / 26 PARTIAL / 0 OPEN، شاخص 65% و Task 033 برابر 6/8 (75%).
- هیچ کد، JSON Schema اجرایی، module allowlist، query، verifier، test، fixture اجرایی، migration، ORM، schema، history، data یا database تغییر نکرد. هیچ test/command اجرا نشد و هیچ دیتابیس عملیاتی باز یا بررسی نشد. Stage 7، `reply.md` و `zErrors.md` دست‌نخورده ماندند.


---

## 18. Amendment 6 — G4 Canonical Parser Profiles و G5 Backup/WAL Registry Evidence Review (2026-12-10)

برای بررسی تجمیعی دو Gate مستقل G4 و G5، سند مستقل database/reports/DB_DES_043_CANONICAL_PARSER_AND_BACKUP_WAL_REGISTRY_EVIDENCE_REVIEW_V1.md ایجاد شد.

### یافته‌های G4 — Canonical Parser Profiles

- DB-DES-036 و DB-DES-039 حفظ raw SQL و canonicalization معنایی را از هم جدا می‌کنند؛ semantic comparison فقط با parser versioned و بدون ambiguity مجاز است.
- قراردادها taxonomy و ساختارهای canonical مربوط به table/constraint، index expression و partial predicate، trigger، view، virtual table و shadow table را توصیف می‌کنند.
- منابع بررسی‌شده parser implementation واقعی، نسخه/build pin‌شده، grammar coverage matrix، source/build provenance یا test vectors مستقل ارائه نمی‌کنند.
- بنابراین هیچ parser profile یا canonicalizer تأیید/allowlist نشد.
- **G4: BLOCKED — PARSER IMPLEMENTATION, VERSION AND GRAMMAR-COVERAGE EVIDENCE MISSING.**
- raw capture از semantic equivalence جدا می‌ماند؛ unsupported/ambiguous construct نباید با regex، heuristic یا fallback خاموش canonicalize شود و نتیجهٔ semantic باید INDETERMINATE بماند.

### یافته‌های G5 — Backup Method / WAL Registry

- DB-DES-036 و DB-DES-037 snapshot مستقل و سازگار را لازم می‌دانند؛ کپی سادهٔ MAIN_DB در حضور WAL به‌تنهایی کافی نیست.
- mode=ro و hash قبل/بعد به‌تنهایی consistency اولیهٔ WAL set را اثبات نمی‌کنند؛ immutable=1 نیز فقط با evidence مستقل immutability قابل بررسی است.
- DB-DES-039 §14.9 ساختار backup set و member digestها را تعیین می‌کند، اما method registry، role policy وابسته به روش، consistency evidence واقعی و restore qualification را ارائه نمی‌دهد.
- مکانیزم‌های SQLite Online Backup API، VACUUM INTO و filesystem coordinated snapshot فقط candidateهای بررسی‌اند؛ هیچ‌کدام انتخاب یا تأیید نشدند.
- **G5: BLOCKED — APPROVED BACKUP METHOD, WAL POLICY AND CONSISTENCY EVIDENCE MISSING.**
- هیچ backup method، WAL/SHM policy یا restore method تأیید/allowlist نشد.

### وابستگی‌ها و تصمیم بعدی

- G4 و G5 مستقل‌اند؛ بسته‌شدن یکی دیگری را نمی‌بندد.
- G3 module trust و G10 SQLite capability matrix همچنان مستقل‌اند؛ G1/G2 و G6–G9 نیز مستقل باقی می‌مانند.
- بستن G4 نیازمند parser implementation/version/build، grammar coverage، unsupported behavior و test vectors معتبر است.
- بستن G5 نیازمند backup method واقعی و version-pinned برای runtime هدف، WAL/SHM role policy، consistency evidence قابل verify، restore qualification و approval است.
- DB-DES-043 یک evidence review تجمیعی است، نه registry اجرایی و نه مجوز پیاده‌سازی.

### تغییرات و مرزبندی

- DB-DES-043 creation commit: a0e19ae0f551af50689d0b295409fe82f7394e6d.
- هیچ کد، JSON Schema اجرایی، parser، canonicalizer، backup method، WAL policy، test vector اجرایی، test، fixture اجرایی، verifier، Runner، migration، ORM، schema، history، data یا database تغییر نکرد.
- هیچ تست/اسکریپت/برنامه/فرمانی اجرا نشد و هیچ دیتابیس عملیاتی باز یا بررسی نشد.
- هیچ Task اجرایی ثبت یا بسته نشد؛ Database Dashboard بدون تغییر: 11 DONE / 26 PARTIAL / 0 OPEN، شاخص وزنی 65% و Task 033 برابر 6/8 (75%).
- Stage 7، reply.md و zErrors.md دست‌نخورده ماندند.


---

## 19. Amendment 7 — G6 Authorization Trust و G7 Expiry/Trusted-Time Evidence Review (2026-12-10)

برای بررسی تجمیعی دو Gate امنیت Authorization، سند مستقل DB-DES-044 ایجاد شد:
database/reports/DB_DES_044_AUTHORIZATION_TRUST_AND_EXPIRY_POLICY_EVIDENCE_REVIEW_V1.md

### یافته‌های G6 — Authorization Trust

- DB-DES-034 تفکیک Observation، Manifest matching و owner Authorization را مقرر می‌کند؛ قبولی مراحل فنی، مجوز Recovery نیست.
- DB-DES-035 §6 وجود approver identity و روش هویت/امضای قابل ممیزی طبق policy سازمانی را لازم می‌داند، اما identity scheme، issuer، trust root یا signature infrastructure را انتخاب نمی‌کند.
- DB-DES-036 §6 می‌گوید هویت approver و امضای دیجیتال فقط با زیرساخت مستقل و قابل اعتماد قابل تأیید است.
- DB-DES-038 Milestone A را از identity verification، signature verification، key management و اثبات authority خارج می‌کند.
- هیچ issuer/trust root، identity namespace، signature/attestation profile، role-to-scope mapping، revocation source یا key lifecycle policy واقعی و تأییدشده در منابع بررسی‌شده وجود ندارد.
- **G6: BLOCKED — TRUSTED ISSUER/IDENTITY, CRYPTOGRAPHIC PROFILE AND REVOCATION EVIDENCE MISSING.**

### یافته‌های G7 — Expiry و Trusted Time

- منابع مفهوم expiry/expiry condition و رد Authorization منقضی را مطرح می‌کنند، اما field inventory و semantics کامل و machine-implementable ندارند.
- DB-DES-038 فقط اجازهٔ expiry evaluation را در صورت وجود field و semantics دقیقاً تعریف‌شده در schema supplement مصوب می‌دهد؛ reference instant باید ورودی صریح UTC باشد و clock ضمنی ممنوع است.
- clock authority، evidence قالب/منشأ زمان، uncertainty، skew، grace و boundary semantics تصویب نشده‌اند.
- created_at_utc و approved_at_utc ادعاهای داخل Artifact هستند و trusted clock evidence محسوب نمی‌شوند.
- **G7: BLOCKED — EXPIRY FIELD SEMANTICS, TRUSTED CLOCK AUTHORITY AND SKEW/GRACE POLICY MISSING.**

### معیارهای بستن و وابستگی

- G6 نیازمند identity/issuer واقعی، trust root و custody، signature/attestation profile با exact signed bytes، role/scope authorization، revocation/freshness و key lifecycle است.
- G7 نیازمند تصمیم mandatory expiry، schema دقیق، trusted clock evidence، uncertainty/skew/grace، boundary rules و رفتار fail-closed برای clock unavailable/untrusted است.
- G6 و G7 مستقل گزارش می‌شوند؛ قبولی یکی، دیگری را نمی‌بندد. Authorization نهایی فقط پس از عبور هر دو Gate و تمام technical/binding prerequisites می‌تواند از نظر trust/time ارزیابی شود.
- DB-DES-044 evidence review و closure checklist است؛ schema اجرایی یا policy registry ایجاد نمی‌کند.

### مرزبندی

- DB-DES-044 ایجاد شد؛ creation commit: b16f84f886c985d15905b978bec4fad54cbac40b.
- هیچ identity provider، issuer، key، certificate، signature algorithm، attestation format، revocation source، clock authority، expiry duration، skew یا grace انتخاب/allowlist نشد.
- هیچ کد، schema اجرایی، signature verifier، trust store، clock adapter، test، fixture، Recovery Runner، migration، ORM، schema، history، داده یا database تغییر نکرد.
- هیچ test/script/application/command اجرا نشد و هیچ دیتابیس عملیاتی باز یا بررسی نشد.
- هیچ Task اجرایی ثبت یا بسته نشد؛ Dashboard بدون تغییر: 11 DONE / 26 PARTIAL / 0 OPEN، شاخص وزنی 65% و Task 033 برابر 6/8 (75%).
- Stage 7، reply.md و zErrors.md دست‌نخورده ماندند.


## 15. Amendment 8 — ثبت نتیجهٔ بازبینی G8/G9 (2026-12-10)

این amendment نتیجهٔ evidence review تجمیعی DB-DES-045 را ثبت می‌کند. این ثبت به معنی تصویب prefix، vector یا resource policy نیست.

### 15.1 G8 — Composite Digest Domains

- §5.5 سه ورودی پیشنهادی را مشخص می‌کند: آرایهٔ کامل و ordered عملیات، آرایهٔ کامل و ordered postconditionها، و object کامل `backup_restore`.
- prefixهای پیشنهادی عملیات، postcondition و restore plan در §5.5 آمده‌اند، اما DB-DES-035 §3.3 فقط prefixهای سه envelope را تعریف می‌کند.
- DB-DES-039 §14.11 تصویب prefixهای ترکیبی و JCS input دقیق را Gate مستقل می‌داند.
- سه vector مستقل شامل canonical UTF-8 bytes، prefix bytes و expected SHA-256 و cross-check پیاده‌سازی دوم در منابع بررسی‌شده موجود نیست.
- **G8: BLOCKED** تا تصویب صریح سه prefix و JCS input و ارائهٔ سه vector مستقل و negative mutation/order vectors.
- prefixهای envelope و قواعد digest آن‌ها بدون تغییر باقی می‌مانند؛ هیچ composite prefix در این amendment تصویب یا hard-code نمی‌شود.

### 15.2 G9 — Resource Limits

- DB-DES-038 §4 و DB-DES-039 §9/§14.11 تعریف limits در validator profile نسخه‌دار و boundary tests را لازم می‌دانند.
- ابعاد byte size، nesting depth، item count و CPU/resource budget ذکر شده‌اند، اما numeric bounds و measurement semantics تصویب‌شده وجود ندارند.
- سیاست CPU باید با deterministic و side-effect-free بودن core سازگار باشد؛ منبع موجود انتخابی میان deterministic work budget و outer execution guard انجام نداده است.
- **G9: BLOCKED** تا ارائهٔ validator profile نسخه‌دار با مقادیر عددی، تعریف شمارش، per-artifact/aggregate semantics، failure diagnostics، CPU policy و boundary evidence.
- هیچ حد عددی، پیش‌فرض اجرایی یا مقدار نمونه در این amendment ساخته نمی‌شود.

### 15.3 وضعیت و مرزبندی

- سند تجمیعی: `database/reports/DB_DES_045_COMPOSITE_DIGEST_AND_RESOURCE_LIMITS_EVIDENCE_REVIEW_V1.md`.
- G8 و G9 مستقل‌اند؛ بسته‌شدن یکی دیگری را نمی‌بندد.
- DB-DES-045 فقط evidence review و closure checklist است؛ نه approval و نه implementation contract جدید.
- هیچ کد، JSON Schema اجرایی، digest vector، resource profile، validator، test، fixture، migration، ORM، schema، history، data یا database تغییر نکرد؛ هیچ تست/فرمان اجرا نشد و دیتابیس عملیاتی باز نشد.


## 15. Amendment 9 — G10 SQLite Capability Support Matrix Evidence Review (2026-12-10)

بازبینی G10 در سند مستقل زیر ثبت شد:

`database/reports/DB_DES_046_SQLITE_CAPABILITY_SUPPORT_MATRIX_EVIDENCE_REVIEW_V1.md`

### یافته‌های قطعی

- DB-DES-037 §3 و §8 نیاز به capability preflight و ثبت نسخه/build را مشخص می‌کند، اما محدودهٔ پشتیبانی SQLite را تصویب نمی‌کند.
- DB-DES-039 §14.2–§14.4 به `table_list` برای طبقه‌بندی table/view/virtual/shadow، به `table_xinfo` برای hidden/generated columns و به `index_xinfo` برای metadata کامل index نیاز دارد؛ raw `sqlite_schema.sql` همچنان برای expression/partial definitions لازم است.
- مستندات رسمی SQLite، `table_xinfo` را از 3.26.0 و `table_list` را از 3.37.0 معرفی می‌کنند. نسخه‌های فاقد این قابلیت‌ها نمی‌توانند inventory کامل مطابق taxonomy فعلی صادر کنند؛ fallback خاموش به `table_info` یا `index_info` مجاز نیست.
- `requirements.txt` نسخهٔ Python/SQLite را pin نمی‌کند؛ `src/core/database.py` نیز SQLite runtime/build را تثبیت نمی‌کند.
- SQLite 3.45.3 فقط به‌عنوان مشاهدهٔ تاریخیِ گزارش‌شده توسط مالک در DB-AUD-010 ثبت شده است؛ این مقدار runtime فعلی Verifier یا build identity آن را اثبات نمی‌کند.
- هیچ runtime probe، compile-option capture، source ID یا capability test در این بازبینی اجرا نشد.

### وضعیت G10

- **G10: BLOCKED — APPROVED SUPPORT RANGE, VERSIONED CAPABILITY PROFILE AND CURRENT RUNTIME/BUILD PROVENANCE MISSING.**
- 3.37.0 فقط candidate فنی برای minimum version در صورت الزام کامل virtual/shadow taxonomy است؛ این حداقل نسخه تصویب نشده است.
- بستن G10 به support range مصوب، capability profile نسخه‌دار با probe/result schema و failure semantics، provenance runtime/build واقعی و fixtureهای مثبت/منفی cross-version نیاز دارد.
- G10 مستقل از G1–G9 است؛ بسته‌شدن آن سایر Gateها را نمی‌بندد.

### مرزبندی

- DB-DES-046 evidence review و closure checklist است، نه capability registry اجرایی یا مجوز پیاده‌سازی.
- هیچ کد، profile، schema، test، fixture، migration، ORM، database، history یا data تغییر نکرد؛ هیچ تست/فرمان یا اتصال SQLite اجرا نشد.
- هیچ Task بسته نشد و Dashboard تغییر نکرد.


## 20. Amendment 10 — Milestone A G8/G9 Decision Packet and Schema Reconciliation (2026-12-10)

سند تصمیم‌گیری فنی زیر ایجاد شد:

`database/reports/DB_DES_048_MILESTONE_A_DECISION_PACKET_G8_G9_SCHEMA_CLOSURE_V1.md`

### پیشنهادهای فنی آمادهٔ تصمیم مالک

- **G8:** پیشنهاد می‌شود سه prefix و JCS input دقیق DB-DES-039 §5.5 بدون wrapper، projection، حذف field یا sort اضافی تصویب شوند. ترتیب operation و postcondition حفظ می‌شود؛ restore digest کل object مربوط به `backup_restore` را پوشش می‌دهد. سه vector مستقل و cross-check دومرحله‌ای فقط پس از تصویب shape تولید خواهند شد.
- **G9:** پیشنهاد اولیهٔ عددی و count semantics در DB-DES-048 §3 ثبت شد؛ شامل per-artifact و aggregate limits، عمق، node/item/member/string/canonical-output bounds و diagnostic IDs. این اعداد صرفاً پیشنهاد هستند و source-mandated یا owner-approved نیستند.
- **CPU/time:** پیشنهاد می‌شود core قطعی و بدون clock بماند؛ محدودیت زمانی process در supervisor بیرونی اعمال شود. توقف supervisor نباید VALID یا ARTIFACT_INVALID جعلی تولید کند. اگر مالک deterministic work-unit داخل core بخواهد، الگوریتم شمارش باید جداگانه تصویب شود.
- **Schema:** DB-DES-039 Amendment 2 به‌عنوان منبع precedence ساختاری پیشنهاد شده است؛ reconciliation checklist در DB-DES-048 §4.1 باید قبل از freeze تکمیل شود. نبود registryهای G1–G7/G10 مجوز ساخت placeholder یا ادعای semantic support نیست.

### وضعیت تصمیم‌ها

- G8 همچنان **BLOCKED / OWNER DECISION REQUIRED** است.
- G9 همچنان **BLOCKED / OWNER DECISION REQUIRED** است.
- Schema همچنان **NOT FROZEN** است.
- Milestone A implementation **NOT AUTHORIZED** باقی می‌ماند تا تصمیم مالک و ثبت Task مستقل.
- G1–G7 و G10 و آمادگی Phase B/Recovery مستقل و بدون تغییر باقی می‌مانند.

### تغییرات و مرزبندی

- DB-DES-048 ایجاد شد؛ creation commit: `6353ebae0cea209a0ca8a9c1d44eabd76b1f105a`؛ verified blob SHA: `d3a054f810e6157072362d2ddb60ffe1b2916200`.
- این Amendment تصمیم مالک را جعل یا جایگزین نمی‌کند و هیچ Task یا Gate را نمی‌بندد.
- هیچ کد، JSON Schema اجرایی، validator، canonicalizer، profile، test، fixture، migration، ORM، database، history یا data تغییر نکرد؛ هیچ تست/فرمان یا اتصال SQLite اجرا نشد.



---

### Absorbed: DB_DES_040_LINEAGE_REGISTRY_V1.md

# DB-DES-040 — Recovery Lineage Registry V1

تاریخ: 2026-12-10  
وضعیت: DESIGN REGISTRY — EVIDENCE-GATED; NOT APPROVED FOR AUTOMATIC RECOVERY  
دامنه: شناسه‌ها و شواهد lineage برای Recovery Manifest V1  
مراجع اصلی: DB-DES-032، DB-DES-033، DB-DES-034، DB-DES-035، DB-DES-039

## 1. هدف و مرز اعتبار

این سند Registry طراحی برای مقادیر مجاز `target_lineage` در DB-DES-039 است. وجود یک entry در این سند به‌تنهایی به معنی وجود Manifest امضاشده، snapshot معتبر، تطبیق schema، تأیید مالک یا مجوز Recovery نیست.

Registry سه مفهوم را جدا نگه می‌دارد:

1. **Lineage identity:** نام‌گذاری پایدار یک مسیر تاریخی مشخص.
2. **Evidence completeness:** میزان اثبات‌پذیری زوج‌های version/name و منشأ آن‌ها.
3. **Operational eligibility:** اجازهٔ ورود به matching یا recovery؛ فقط پس از تمام کنترل‌های DB-DES-034 و DB-DES-039.

هیچ lineage بر اساس `MAX(version)`، شباهت schema، نام جدول، یک marker منفرد یا محتوای snapshot ناشناخته انتخاب نمی‌شود.

## 2. Registry envelope

هر entry رجیستری در انتشارهای بعدی باید این فیلدها را داشته باشد:

| Field | Type | Rule |
|---|---|---|
| `lineage_id` | string | یکتا، immutable، case-sensitive |
| `registry_version` | string | نسخهٔ مستقل Registry |
| `lineage_kind` | enum | `CLEAN`, `LEGACY_CONTINUATION`, `CONTROLLED_RECOVERY` |
| `evidence_status` | enum | `COMPLETE`, `PARTIAL`, `UNPROVEN`, `RETIRED` |
| `matching_eligibility` | enum | `ELIGIBLE_AFTER_APPROVAL`, `BLOCKED`, `NOT_A_LINEAGE` |
| `history_entries[]` | ordered array | زوج دقیق version/name؛ ترتیب معنایی و اجباری |
| `required_evidence[]` | ordered array | نوع و الزامات provenance هر evidence |
| `source_references[]` | ordered array | سند/commit/blob دقیق |
| `continuation_version` | integer/null | فقط شمارهٔ بعدی که از نظر lineage مستند است |
| `limitations[]` | ordered array | ابهام‌ها و ممنوعیت‌های پذیرش |
| `supersedes` | string/null | نسخه یا entry قبلی؛ بدون حذف سابقه |

این جدول قرارداد مفهومی Registry است؛ هنوز JSON Schema اجرایی یا فایل دادهٔ قابل مصرف در runtime نیست.

## 3. Registered lineage entries

### 3.1 CLEAN_V1

| Property | Value |
|---|---|
| `lineage_id` | `CLEAN_V1` |
| `lineage_kind` | `CLEAN` |
| `evidence_status` | `COMPLETE` در محدودهٔ manifest سورس ثبت‌شده در DB-DES-032 |
| `matching_eligibility` | `ELIGIBLE_AFTER_APPROVAL`؛ نه approval خودکار |
| `known_history` | نسخه‌های 1 تا 17 مطابق جدول زیر |
| `next_continuation_version` | 18، فقط به‌عنوان شمارهٔ بعدی برنامه‌ریزی‌شده؛ نه migration موجود/تأییدشده |

| Version | Exact migration name |
|---:|---|
| 1 | `baseline_schema` |
| 2 | `mapping_and_derived_schema` |
| 3 | `normalized_fact_multi_source_provenance` |
| 4 | `one_current_report_version` |
| 5 | `market_daily_jalali_components` |
| 6 | `fx_rates_jalali_components` |
| 7 | `forecast_version_repository` |
| 8 | `remove_forecast_output_persistence` |
| 9 | `canonical_jalali_excel_writer` |
| 10 | `market_fx_approval_scope_schema` |
| 11 | `canonical_share_history` |
| 12 | `valid_jalali_and_derived_input_guards` |
| 13 | `company_report_template_catalog` |
| 14 | `template_catalog_guard_hardening` |
| 15 | `template_catalog_mutation_hardening` |
| 16 | `canonical_value_conversion_policy` |
| 17 | `shared_bank_template_scope` |

**Evidence basis:**
- DB-DES-032 §3.1، فهرست کامل زوج‌های 1–17 را به‌عنوان clean install lineage ثبت می‌کند.
- DB-DES-032 ثبت کرده که نسخهٔ Runner بررسی‌شده blob برابر `d131ab913d2e88dfed4eae95479ed54715d0c9d2` بوده است.
- DB-DES-033 §2.1 تاریخچهٔ Git مسیر Runner را بررسی و توسعهٔ clean list را از v1/v2 به v5 و سپس v7/v8/v9 مستند می‌کند.
- DB-DES-032 و DB-DES-033 اسناد طراحی/تحلیل‌اند؛ برای یک Recovery واقعی، evidence مستقل منبع و snapshot و تطبیق دقیق object inventory همچنان الزامی است.

**Acceptance rule:** فقط prefix کامل و مرتب version/name از 1 تا N، بدون gap، duplicate، نام متفاوت یا entry اضافه، می‌تواند با Manifest این lineage مقایسه شود. تطبیق history به‌تنهایی برای `EXACT_MATCH` کافی نیست؛ schema inventory و سایر کنترل‌ها نیز لازم‌اند.

### 3.2 LEGACY_V9_V1

| Property | Value |
|---|---|
| `lineage_id` | `LEGACY_V9_V1` |
| `lineage_kind` | `LEGACY_CONTINUATION` |
| `evidence_status` | `PARTIAL` |
| `matching_eligibility` | `BLOCKED` تا بازیابی و تأیید evidence واقعی v1–v8 |
| `known_marker` | v9 = `codal_excel_source_metadata` |
| `known_continuation` | نسخه‌های 10 تا 18 در جدول زیر |
| `next_continuation_version` | 19، فقط شمارهٔ بعدی برنامه‌ریزی‌شده پس از v18 |

| Version | Exact migration name |
|---:|---|
| 10 | `canonical_jalali_excel_writer_after_legacy_v9` |
| 11 | `market_fx_approval_scope_schema_after_legacy_v9` |
| 12 | `canonical_share_history_after_legacy_v9` |
| 13 | `valid_jalali_and_derived_input_guards_after_legacy_v9` |
| 14 | `company_report_template_catalog_after_legacy_v9` |
| 15 | `template_catalog_guard_hardening_after_legacy_v9` |
| 16 | `template_catalog_mutation_hardening_after_legacy_v9` |
| 17 | `canonical_value_conversion_policy_after_legacy_v9` |
| 18 | `shared_bank_template_scope_after_legacy_v9` |

**Known but insufficient evidence:**
- DB-DES-032 §3.2 نام marker نسخهٔ 9 و continuation نسخه‌های 10–18 را مستند می‌کند.
- DB-DES-033 §2.2 commit `3c76860cd8d27a87c4441ddcec70b23c4629793b` را به‌عنوان commit اضافه‌کنندهٔ تابع `_legacy_v9_recovery_migration_list` معرفی می‌کند.
- این evidence، زوج‌های version/name نسخه‌های 1–8 را اثبات نمی‌کند.

**Required evidence to change status to COMPLETE:**
حداقل یک منبع تاریخی واقعی از انواع زیر، با locator دقیق، SHA-256، provenance و chain-of-custody:
1. نسخهٔ قدیمی Runner که نام‌های واقعی v1–v8 را ثبت کرده باشد؛ یا
2. فایل/snapshot واقعی history از پایگاه متعلق به همین lineage، با provenance قابل ردیابی؛ یا
3. release artifact/backup معتبر حاوی migration source و ترتیب اجرای تاریخی؛ یا
4. fixture تاریخی مخزن که منشأ آن یک اجرای واقعی و قابل ردیابی باشد.

منبع بازیابی‌شده باید با سایر evidenceها و ساختار schema مورد انتظار cross-check شود. صرف نام v9، continuation v10–v18، سند معماری، fixture تازه‌ساخته یا schema similarity کافی نیست.

**Fail-closed rule:** تا تکمیل evidence، هیچ Manifest مثبت و هیچ positive fixture برای این lineage صادر نمی‌شود. prefix clean v1–v8 هرگز به این lineage کپی نمی‌شود.

### 3.3 ADOPTED_BASELINE — not a registered upgrade lineage

| Property | Value |
|---|---|
| observed marker | v1 = `legacy_baseline` |
| `lineage_kind` | `CONTROLLED_RECOVERY` candidate only |
| `evidence_status` | `UNPROVEN` |
| `matching_eligibility` | `NOT_A_LINEAGE` for automatic migration upgrade |
| automatic continuation | ممنوع |

این وضعیت رفتار قدیمی Runner را توصیف می‌کند: schema برنامه وجود داشته ولی history غایب/خالی بوده و Runner می‌توانسته `(1, legacy_baseline)` درج کند. این رفتار، clean migration v1 را اجرا نکرده و منشأ یا completeness schema قبلی را اثبات نمی‌کند.

سیاست Registry:
- `ADOPTED_BASELINE` یک مقدار مجاز برای target_lineage در Manifest قابل upgrade نیست.
- وجود marker آن باید به classification و مسیر Recovery کنترل‌شده منتهی شود؛ نه به پذیرش خودکار lineage.
- اگر recovery مستقل با evidence و approval معتبر انجام شود، شناسهٔ جدید `CONTROLLED_RECOVERY_<stable-id>` ایجاد می‌شود. شناسه باید یکتا، immutable و به Recovery artifact/provenance bind باشد.
- controlled recovery هرگز به `CLEAN_V1` یا `LEGACY_V9_V1` rename نمی‌شود.
- DB-DES-033 §4 تصمیم طراحی Runner آینده را fail-closed می‌داند؛ این سند هیچ تغییر کدی را مجاز نمی‌کند.

### 3.4 UNKNOWN_OR_MIXED

هر history که:
- با هیچ entry کامل و مجاز Registry منطبق نباشد؛
- gap، duplicate، نام اشتباه، نسخهٔ اضافه یا ترتیب ناسازگار داشته باشد؛
- از چند lineage ترکیب شده باشد؛
- history آن absent/partial/malformed باشد؛
- یا evidence لازم برای تشخیص lineage را نداشته باشد؛

به `UNKNOWN_SCHEMA` یا `HISTORY_PARTIAL_OR_MALFORMED` طبقه‌بندی می‌شود. این مقدار یک target lineage نیست و هیچ Manifest مثبت برای آن ساخته نمی‌شود. نتیجه fail-closed است.

## 4. Matching contract

1. History query باید همهٔ ردیف‌ها را با `ORDER BY version` بخواند؛ raw observation نیز طبق DB-DES-039 حفظ می‌شود.
2. نسخه باید integer مثبت و unique باشد؛ تمام prefix از 1 تا N بدون gap لازم است.
3. هر زوج version/name باید exact match باشد؛ trim، case-fold، rename یا alias ممنوع است.
4. lineage قبل از هر DDL/DML انتخاب می‌شود؛ انتخاب بر اساس MAX(version) ممنوع است.
5. هیچ history row به‌صورت خودکار درج، حذف، اصلاح، بازشماری یا deduplicate نمی‌شود.
6. یک history match فقط یکی از ورودی‌های Preflight است؛ تطبیق schema inventory، integrity، snapshot stability، limitations و data invariants پشتیبانی‌شده جداگانه لازم‌اند.
7. نبود evidence به‌معنی عدم وجود تاریخی آن نیست؛ اما تا ارائهٔ evidence، وضعیت اثبات‌نشده باقی می‌ماند.

## 5. Registry evidence references

| Reference | Identity | Supported claim | Limitation |
|---|---|---|---|
| DB-DES-032 | commit ایجاد سند: `dd2db2c75fddde70b1bb60afdc68b462ec0a368e`; blob هنگام بازبینی: `9c51ee7581a3338f2e258cb5c894e50379894317` | exact clean 1–17; legacy marker/continuation 10–18; adopted baseline distinction | سند طراحی، نه artifact اجرایی یا snapshot واقعی |
| DB-DES-033 | blob هنگام بازبینی: `a27304dc15b9160058461b91e9ffacfa5b907e6d` | Git archaeology؛ recovery v9 marker؛ عدم یافتن prefix legacy v1–v8 در شواهد بررسی‌شده | عدم یافتن در شواهد بررسی‌شده، اثبات عدم وجود در clone/release/backup خارجی نیست |
| Runner source snapshot | blob: `d131ab913d2e88dfed4eae95479ed54715d0c9d2` | source snapshot مورد استناد DB-DES-032 | فقط همان snapshot؛ برای current runtime verification کافی نیست |
| Legacy recovery branch introduction | commit: `3c76860cd8d27a87c4441ddcec70b23c4629793b` | introduction of v9 recovery marker and continuation function per DB-DES-033 | v1–v8 را اثبات نمی‌کند |

## 6. Open evidence gates

| Gate | Status | Closure condition |
|---|---|---|
| G1-CLEAN | DESIGN-COMPLETE; runtime evidence pending | مستقل‌سازی source evidence و تأیید Manifest دقیق/نسخه‌دار برای matching واقعی |
| G1-LEGACY-PREFIX | SOURCE-VERIFIED / CLOSED (Addendum 9) | commit تاریخی `5c0608e5e06dd6934c4fdb2196160ccfc39faa87` و Runner واقعی؛ merge-base با recovery commit تأیید شده است |
| G1-ADOPTED | DESIGN-DECIDED; implementation not authorized | هر تغییر Runner آینده نیازمند Task و مجوز مستقل؛ Recovery موردی نیز evidence/approval خودش را می‌خواهد |
| G1-CONTROLLED-RECOVERY | PER-RECOVERY | stable ID و provenance پس از Recovery مشخص و تأییدشده |

G1-LEGACY-PREFIX با Addendum 9 بسته شده است؛ اما G1 کلی همچنان به سایر شواهد مستقل Preflight و approval/evidence عملیاتی نیاز دارد و به‌طور کامل بسته نیست.

## 7. ممنوعیت‌ها و عدم مجوز

- این Registry هیچ CLEAN یا LEGACY_V9 Manifest عملیاتی را تصویب نمی‌کند.
- هیچ legacy prefix مفقودی بازسازی یا حدس زده نمی‌شود.
- هیچ source code، MigrationRunner، migration، ORM، schema، test، fixture اجرایی یا database تغییر نمی‌کند.
- هیچ test، script، command یا application اجرا نمی‌شود.
- Milestone A فقط structural validation را انجام می‌دهد و نمی‌تواند lineage یا هویت مورد اعتماد را authenticate کند.
- DB-DES-034 همچنان مرجع policy و Recovery workflow است؛ DB-DES-035 envelope serialization را تعریف می‌کند؛ DB-DES-039 nested schema و decision gates را تکمیل می‌کند.

## 8. Approval history

| Version | Date | Change | Approval |
|---|---|---|---|
| 1.0.0-draft | 2026-12-10 | Initial evidence-gated lineage registry | Not approved |



## 9. Addendum — وضعیت جدید G1-LEGACY-PREFIX (2026-12-21)

**Status: SOURCE-VERIFIED / PREFIX EVIDENCE CLOSED.**

Artifact دقیق: commit `5c0608e5e06dd6934c4fdb2196160ccfc39faa87`، فایل `src/migrations/runner.py`، blob `ac30993810182898b0333ab9eb744bc43b520149`. این Runner هشت زوج version/name واقعی را تعریف می‌کند و commit مذکور merge-base دقیق commit recovery `3c76860cd8d27a87c4441ddcec70b23c4629793b` است (996 commit ahead). ماژول frozen schema در parent recovery نیز همین commit را به‌عنوان `HISTORICAL_COMMIT` pin کرده است.

هر هشت زوج v1–v8 با ledger ارائه‌شده از دیتابیس عملیاتی و backup تطبیق دقیق دارند. بنابراین شرط source artifact برای prefix برآورده شده است؛ prefix CLEAN به‌صورت حدسی کپی نشده، بلکه از منبع تاریخی lineage بازیابی شده است.

**مرز:** این closure فقط G1-LEGACY-PREFIX را می‌بندد. آن را با G1 کلی، Phase B، schema/data preflight، snapshot qualification یا authorization نهایی یکی نگیرید. هیچ manifest اجرایی یا مجوز migration صادر نشده است. G1-CLEAN، G1-ADOPTED و G1-CONTROLLED-RECOVERY طبق وضعیت‌های مستقل خود باقی می‌مانند.



---

### Absorbed: DB_DES_041_DATA_INVARIANT_QUERY_REGISTRY_V1.md

# DB-DES-041 — Data Invariant Query Registry V1: Evidence Review and Gate Status

تاریخ: 2026-12-10  
وضعیت: DESIGN REGISTRY REVIEW — G2 BLOCKED; NO EXECUTABLE QUERY APPROVED  
دامنه: تعیین آنچه از اسناد موجود دربارهٔ data invariant queryها قابل اثبات است و ثبت شکاف‌های لازم پیش از ایجاد Registry اجرایی  
مراجع: DB-DES-034 تا DB-DES-040، به‌ویژه DB-DES-035 §4.5، DB-DES-036 §4.3 و §8، DB-DES-037 §6، DB-DES-038 §14.2 و DB-DES-039 §3.5 و §14.11

## 1. نتیجهٔ اجرایی

بازبینی اسناد نشان داد قرارداد artifact، وجود یک query registry داخلی و versioned را الزامی می‌کند، اما هیچ سند بررسی‌شده مجموعهٔ قابل‌اجرایی از query ID/version، SQL یا implementation ثابت، parameter schema، result schema و read-only proof را تعریف نکرده است.

بنابراین:
- هیچ query_id اجرایی در این نسخه ثبت یا تأیید نمی‌شود.
- هیچ SQL، پارامتر، expected result، comparator یا tolerance ساخته یا حدس زده نمی‌شود.
- Manifest.data_invariants باید خالی بماند تا Registry واقعی و تأییدشده در دسترس باشد.
- خالی بودن این آرایه به معنی PASS بودن data checks نیست؛ نبود invariant قابل اجرا باید در نتیجهٔ Preflight به‌صورت limitation/INDETERMINATE منعکس شود، نه موفقیت.
- G2 در وضعیت **BLOCKED — SPECIFICATION/EVIDENCE MISSING** باقی می‌ماند.

## 2. تفکیک سه خانوادهٔ check

### 2.1 SQLite integrity checks — تعریف‌شده، اما خارج از Data Invariant Registry

DB-DES-034، DB-DES-036، DB-DES-037 و DB-DES-039، integrity_check و foreign_key_check را به‌عنوان checkهای مستقل و اجباری معرفی می‌کنند. DB-DES-039 برای Manifest انتظارهای زیر را تعریف کرده است:
- integrity_check_expected: آرایهٔ دقیقاً تک‌عضوی ["ok"].
- foreign_key_check_expected: آرایهٔ خالی.
- comparison_policy: فقط EXACT.

این موارد در integrity_baseline و integrity_results قرار می‌گیرند، نه در data_invariants[]. DB-DES-039 Amendment 2 همچنین schema ردیف‌های خروجی این دو check را جداگانه تعریف کرده است. این تعریف، query registry عمومی برای business/data invariants ایجاد نمی‌کند.

### 2.2 SQLite catalog, introspection و migration-history reads — queryهای داخلی verifier

اسناد DB-DES-034 تا DB-DES-037 خواندن catalog، PRAGMAهای introspection مجاز و مشاهدهٔ کامل migration history را لازم می‌دانند. DB-DES-036 و DB-DES-037 مقرر می‌کنند queryهای داخلی از allowlist ثابت و versioned ابزار انتخاب شوند و SQL دلخواه Manifest اجرا نشود.

بااین‌حال، این اسناد برای هر عملیات، یک query_id/query_version با parameter/result schema کامل و read-only proof قابل ثبت در Manifest ارائه نمی‌کنند. این عملیات باید در capability/query inventory داخلی verifier طراحی شوند و نباید به‌عنوان business data invariants جا زده شوند.

### 2.3 Business/data invariants — G2

DB-DES-034 §5.3 و §6 به‌صورت مفهومی به cardinality، NULLها، duplicateها، orphanها و دامنهٔ مقادیر کلیدی اشاره می‌کنند. DB-DES-035 §4.5 و DB-DES-036 §4.3 الزام می‌کنند هر invariant دارای query implementation ثابت، شناسه و نسخه، پارامترهای typed، result/expected schema و comparator باشد.

این موارد فقط خانواده‌های موضوعی هستند؛ جدول‌ها، کلیدها، predicateها، scope، expected result و رفتار مقایسه مشخص نشده‌اند. بنابراین هیچ‌کدام هنوز query قابل اجرا یا Registry entry نیستند.

## 3. Evidence register

| Source | What it establishes | What it does not establish |
|---|---|---|
| DB-DES-034 §5.3, §6 | نمونهٔ مفهومی cardinality, NULL, duplicate, orphan و key-domain checks؛ نیاز به read-only manifest-defined queries | query IDs، SQL، پارامترها، خروجی مورد انتظار یا semantics هر check |
| DB-DES-035 §4.5 | فیلدهای لازم هر invariant: ID، query ID/version، read-only، parameters، expected output، comparator، tolerance، description | Registry و schemaهای وابسته به query ID |
| DB-DES-036 §2.2, §3.2, §4.3 | فقط snapshot read-only؛ fixed/versioned internal query allowlist؛ منع اجرای SQL آزاد Manifest | محتوای allowlist یا implementation proof برای data invariants |
| DB-DES-036 §8 | رفتار مورد انتظار برای invariant pass/fail/unknown در fixture matrix | تعریف queryهای واقعی یا expected values واقعی |
| DB-DES-037 §6 | محدودیت PRAGMAها و جداسازی integrity/FK checks | business invariant registry |
| DB-DES-038 §14.2 | Milestone A نباید nested schema یا queryهای نامشخص را اختراع یا fully supported اعلام کند | مجوز ساخت/اجرای verifier یا registry |
| DB-DES-039 §3.5, §14.11 G2 | ساختار Manifest item و comparator enum مجاز؛ نیاز به query registry مستقل | query-specific parameter/result schemas و read-only proofs |
| DB-DES-040 §4 | lineage matching باید data invariants پشتیبانی‌شده را جدا از schema/history ارزیابی کند | هیچ data invariant query مشخصی تعریف نمی‌کند |

## 4. Registry state — V1 evidence-gated

در این مرحله فقط وضعیت شواهد ثبت می‌شود؛ این جدول Registry اجرایی یا allowlist قابل مصرف توسط verifier نیست.

| Candidate family | Evidence status | Executable query registration |
|---|---|---|
| Row/cardinality checks | CONCEPT ONLY | NOT REGISTERED |
| NULL/distribution checks | CONCEPT ONLY | NOT REGISTERED |
| Duplicate/key uniqueness checks | CONCEPT ONLY | NOT REGISTERED |
| Orphan/relationship checks | CONCEPT ONLY | NOT REGISTERED |
| Key-domain/range checks | CONCEPT ONLY | NOT REGISTERED |
| Migration-history observation | INTERNAL VERIFIER REQUIREMENT; schema partially specified separately | NOT REGISTERED AS DATA INVARIANT |
| SQLite integrity_check | SEPARATE INTEGRITY CHECK; expected output specified | NOT A DATA INVARIANT |
| SQLite foreign_key_check | SEPARATE INTEGRITY CHECK; expected output specified | NOT A DATA INVARIANT |

## 5. Minimum evidence required to register one query

هر entry آینده فقط پس از تکمیل و review موارد زیر قابل ثبت است:

1. query_id پایدار و یکتا و query_version مستقل؛
2. شناسه و نسخهٔ implementation ثابت در verifier؛
3. متن/هویت implementation یا reference immutable به build مورد اعتماد؛ SQL ورودی Manifest هرگز executable نیست؛
4. اثبات read-only بودن مسیر اجرا و رد DDL/DML، PRAGMA assignment، extension loading و dynamic SQL؛
5. parameter schema دقیق شامل نام، نوع، requiredness، دامنه و قواعد null؛
6. result schema دقیق شامل ستون‌ها/فیلدها، نوع، nullability، cardinality و ordering؛
7. semantics دقیق comparator از enum مجاز (EXACT, EQUALS, COUNT_EQUALS, SET_EQUALS) و تعریف روشن tolerance؛
8. expected-result contract و منشأ آن؛ مقدار نمونه یا placeholder evidence محسوب نمی‌شود؛
9. محدودهٔ object/table و وابستگی‌های schema که query به آن‌ها نیاز دارد؛
10. رفتار مشخص در نبود capability، object، داده یا در مواجهه با خروجی ناقص؛
11. نسخه‌بندی immutable و regression vectors مستقل برای pass، fail، malformed input و unsupported query؛
12. ثبت منبع و approval لازم برای invariant و expected result.

هیچ query با SELECT * عمومی، نام جدول/ستون قابل تزریق، SQL دلخواه Manifest یا comparator/tolerance تعریف‌نشده قابل پذیرش نیست.

## 6. Result interpretation and fail-closed rules

- Query ID ناشناخته، نسخهٔ پشتیبانی‌نشده یا implementation غیرقابل اثبات: INDETERMINATE؛
- read-only proof ناموجود یا query غیرقابل طبقه‌بندی: BLOCKED؛
- parameter/result schema ناقص یا ناسازگار: INDETERMINATE؛
- اجرای query ناموفق یا خروجی غیرقابل parse: ERROR/INDETERMINATE طبق Report contract؛
- نتیجهٔ واقعی ناسازگار با expected result و comparator تأییدشده: MISMATCH؛
- PASS فقط وقتی مجاز است که query ثبت‌شده، نسخهٔ مورد انتظار، پارامترها و comparator دقیقاً معتبر باشند و نتیجه با expected result منطبق شود.

خالی بودن data_invariants[] هرگز به معنی «تمام invariantها پاس شدند» نیست. اگر Manifest هیچ invariant ثبت‌شده‌ای ندارد، Report باید نبود coverage را صریحاً در limitations[] منعکس کند و از ادعای data-check PASS یا EXACT_MATCH مبتنی بر coverage ناقص خودداری کند.

## 7. Gate G2 closure criteria

G2 فقط زمانی قابل بستن است که:
- queryهای مورد نیاز و محدودهٔ آن‌ها با source evidence مستقل مشخص شده باشند؛
- برای هر query، ID/version، implementation ثابت، read-only proof، parameter schema و result schema کامل وجود داشته باشد؛
- comparator، tolerance و expected-result semantics تعریف و review شده باشند؛
- unknown/unsupported/failure behavior و regression vectors تعریف شده باشند؛
- Registry versioned immutable و قابل اتصال به Manifest/Report باشد؛
- هیچ query یا expected value از روی نام جدول، حدس ساختاری یا دادهٔ دیتابیس عملیاتی ساخته نشده باشد.

این سند G2 را نمی‌بندد؛ فقط وضعیت واقعی evidence و شروط closure را تثبیت می‌کند.

## 8. Non-authorization and change boundary

- این سند صرفاً evidence review و design status register است؛ JSON Schema اجرایی، query allowlist، SQL، verifier، fixture اجرایی یا runtime registry ایجاد نمی‌کند.
- هیچ code، test، migration، ORM، schema، history، data یا database تغییر نکرد.
- هیچ test، script، command یا application اجرا نشد و هیچ دیتابیس عملیاتی باز یا بررسی نشد.
- Stage 7، reply.md و zErrors.md دست‌نخورده ماندند.
- Dashboard Database بدون تغییر می‌ماند: 11 DONE / 26 PARTIAL / 0 OPEN، شاخص وزنی 65%؛ Task 033 برابر 6/8 (75%).

## 9. Approval history

| Version | Date | Change | Approval |
|---|---|---|---|
| 1.0.0-draft | 2026-12-10 | Evidence review; no executable query entries | Not approved |


## 10. Addendum — candidate inventory از ORM فعلی (2026-12-21)

DB-DES-054 با بازبینی source مدل‌های فعلی master تهیه شد. این inventory، کنترل‌های native قابل مشاهده (CHECK/UNIQUE/partial UNIQUE/FK) را از نامزدهای بین‌جدولی/تجاری جدا می‌کند. مواردی مانند cross-entity ownership، حداقل cardinality برای current report version و provenance، چرخه supersedes، approval activity/scope، period/fiscal alignment، OHLC/FX semantics و reconciliation شمارنده‌های ingestion صرفاً candidate هستند و تا تعیین semantics/exceptionها query اجرایی نمی‌گیرند.

هیچ query_id، SQL، parameter/result schema، expected result یا comparator ثبت/تصویب نشده است. G2 همچنان OPEN/BLOCKED است. ORM source به‌تنهایی اثبات schema واقعی فایل SQLite نیست؛ migration DDL، triggerها و service/writer code باید در مرحله بعد تطبیق داده شوند. جزئیات در DB-DES-054 آمده است.


## 11. Addendum — service-level evidence refinement (2026-12-21)

DB-DES-055 candidateهای DB-DES-054 را با service/writer code فعلی master تطبیق داد. تعدادی از قواعد، write-path policy قطعی دارند: CODAL company-period ownership، readiness، report-version append-only/current transition، canonical active exact-scope approvals، BANK periodic YTD alignment، share correction identity، Market date/key/value admission و FX positive-rate/date admission.

این evidence به معنی سلامت همه رکوردهای تاریخی نیست؛ باید cutoff معرفی policy و legacy exceptions مشخص شوند. current-version index حداکثر یک را تضمین می‌کند، نه دقیقاً یک را؛ Market ingest قاعده algebraic OHLC را enforce نمی‌کند؛ audit counters نیز per-source هستند و معادله عمومی ندارند. هیچ query اجرایی ثبت نشده و G2 باز می‌ماند. مرجع: DB-DES-055.


## 12. Addendum — migration introduction/cutoff crosswalk (2026-12-21)

DB-DES-056 maps relevant migration introduction points across clean and historical-v9 lineages. Key offsets: Market/FX approval scope and Jalali identity is clean v10 / historical-v9 v11; canonical share history clean v11 / historical-v9 v12; valid Jalali and derived-input guards clean v12 / historical-v9 v13; template catalog and subsequent hardening clean v13–15 / historical-v9 v14–16; migration-2 FK retrofit clean v20 / historical-v9 v21; share effective-date-before-onboarding correction clean v27 / historical-v9 v28.

This is source introduction evidence only, not live sqlite_master proof or retroactive historical compliance. For each candidate, admission-policy date, SQLite enforcement date, row creation date and current snapshot state remain distinct. No invariant query is promoted; G2 remains OPEN. See DB-DES-056.



---

### Absorbed: DB_DES_042_VIRTUAL_MODULE_TRUST_REGISTRY_V1.md

# DB-DES-042 — Virtual Module Trust Registry V1: Evidence Review and Gate Status

تاریخ: 2026-12-10  
وضعیت: DESIGN EVIDENCE REGISTER — G3 BLOCKED; NO MODULE APPROVED  
دامنه: ثبت وضعیت شواهد لازم برای شناسایی، اعتماد و safe-read ماژول‌های SQLite virtual table در Recovery Verifier  
مراجع: DB-DES-034 تا DB-DES-041، به‌ویژه DB-DES-037 §5–§8 و DB-DES-039 §14.2 و §14.11

## 1. نتیجهٔ اجرایی

اسناد موجود نیاز به تفکیک virtual table و shadow table، ثبت module identity و جلوگیری از بارگذاری extension را به‌روشنی مشخص می‌کنند؛ اما هیچ‌یک فهرست واقعی و تأییدشده‌ای از ماژول‌های مورد اعتماد، هویت implementationهای آن‌ها، نسخه/منشأ build، مدرک registration یا safe-read profile قابل اجرا ارائه نمی‌کند.

نتیجه:

- هیچ module name، implementation، version، binary hash، registration source یا safe-read profile در این سند به‌عنوان trusted ثبت نمی‌شود.
- هیچ allowlist اجرایی یا query permission برای virtual table ایجاد نمی‌شود.
- module/extension ناشناخته یا فاقد identity evidence باید fail-closed بماند.
- ثبت catalog evidence خام می‌تواند مستقل از اجرای query داده‌ای ادامه یابد؛ اما نبود safe-read profile معتبر مانع query روی virtual table و مانع ادعای EXACT_MATCH است.
- **G3: BLOCKED — TRUST IDENTITY AND SAFE-READ EVIDENCE MISSING.**

این سند evidence register و closure contract است؛ نه registry اجرایی، نه تأیید مالک و نه مجوز بارگذاری یا اجرای module.

## 2. تفکیک مفاهیم

### 2.1 Virtual-table declaration

وجود دستور `CREATE VIRTUAL TABLE` در `sqlite_schema` باید به‌عنوان dependency مستقل ثبت شود. حداقل raw evidence عبارت است از نام object، module name، module arguments خام و متن کامل DDL. این declaration فقط نشان می‌دهد schema به یک module وابسته است؛ هویت implementation یا قابل اعتماد بودن آن را اثبات نمی‌کند.

### 2.2 Module implementation identity

نام module به‌تنهایی identity نیست. دو build متفاوت ممکن است نام registration یکسان داشته باشند، در حالی که کد، نسخه، منشأ یا رفتار متفاوتی دارند. هویت مورد نیاز باید implementation واقعی و مسیر registration را به build مشخص bind کند.

### 2.3 Shadow-table classification

Shadow table بخشی از ساختار داخلی یک virtual-table module است و نباید به‌عنوان business table عادی طبقه‌بندی یا canonicalize شود. تشخیص آن باید همراه با owner virtual table و منبع classification حفظ شود. نام‌گذاری یا الگوی ظاهری به‌تنهایی evidence مالکیت نیست.

### 2.4 Safe-read profile

Read-only بودن اتصال SQLite به‌تنهایی اثبات نمی‌کند callbackهای یک virtual-table module فاقد side effect هستند. Safe-read profile باید برای implementation مشخص، عملیات مجاز و رفتارهای ممنوع را تعریف و با evidence مستقل پشتیبانی کند. تا آن زمان هیچ data query روی virtual table مجاز نیست.

## 3. Evidence review

| منبع | آنچه اثبات می‌کند | آنچه اثبات نمی‌کند |
|---|---|---|
| DB-DES-034 §5.1–§5.3 | inventory باید objectهای ناشناخته را حفظ کند؛ data checks فقط read-only و manifest-defined باشند | فهرست moduleها، implementation identity یا safe-read profile |
| DB-DES-036 §2.2 و §4.2 | snapshot read-only، fixed query allowlist و رفتار fail-closed برای construct ناشناخته؛ virtual construct ناشناخته نباید بی‌صدا canonicalize شود | module allowlist یا اثبات رفتار هر module |
| DB-DES-037 §5 | ثبت virtual-table declaration، module name و SQL خام؛ ثبت نوع virtual/shadow با `table_list` در صورت پشتیبانی؛ عدم بارگذاری extension؛ منع query داده‌ای بدون safe-read contract | moduleهای مورد اعتماد، hash/version implementation، trusted registration evidence یا safe-read contract مشخص |
| DB-DES-037 §8 | parser و extensionهای ناشناخته باید fail-closed بمانند | پشتیبانی از هر extension مشخص |
| DB-DES-038 §14.2–§14.6 | Milestone A نباید component یا قابلیت نامشخص را معتبر فرض کند | مجوز ساخت trust registry یا اجرای module |
| DB-DES-039 §14.2 | ساختار descriptor شامل module name، implementation ID/version، safe-read profile ID و trusted-registration evidence ID؛ shadow ownership و classification source | مقادیر واقعی و قابل تأیید برای این فیلدها |
| DB-DES-039 §14.11 G3 | صریحاً module allowlist، trusted implementation identity و safe-read profile را به‌عنوان Gate مستقل تعیین می‌کند | هیچ entry اجرایی یا مدرک اعتماد |
| DB-DES-040 و DB-DES-041 | registryهای lineage و data invariant به‌تنهایی جایگزین module trust evidence نیستند | هویت یا مجوز module |

## 4. Registry state — V1 evidence-gated

در این نسخه، هیچ ماژولی ثبت یا تأیید نمی‌شود. جدول زیر وضعیت ثبت را نشان می‌دهد، نه allowlist.

| Registry dimension | وضعیت | نتیجه |
|---|---|---|
| Trusted module names | NOT ESTABLISHED | هیچ نامی مجاز نیست |
| Implementation identity | NOT ESTABLISHED | نام module کافی نیست |
| Implementation version/build | NOT ESTABLISHED | نسخه یا build قابل اعتماد ثبت نشده |
| Binary/source provenance | NOT ESTABLISHED | منشأ و digest معتبر وجود ندارد |
| Trusted registration evidence | NOT ESTABLISHED | مسیر registration اثبات نشده |
| Safe-read profiles | NOT ESTABLISHED | اجرای query داده‌ای ممنوع |
| Shadow-table ownership evidence | NOT ESTABLISHED AS A TRUST REGISTRY | طبقه‌بندی موردی باید raw و محدودیت‌دار باقی بماند |
| Extension-loading policy | PROHIBITED | هیچ extension برای تکمیل inventory بارگذاری نشود |

هیچ ردیف placeholder یا نمونهٔ فرضی به‌عنوان entry مجاز تلقی نمی‌شود.

## 5. حداقل قرارداد evidence برای هر entry آینده

هر entry آینده باید immutable و versioned باشد و حداقل این شواهد را داشته باشد:

1. `module_id` پایدار و یکتا و `registry_version`؛
2. نام دقیق registration/module و namespace آن؛
3. implementation identity که نام module را به کد واقعی bind کند؛
4. implementation version و build identity؛ در صورت binary بودن، digest artifact دقیق؛ در صورت built-in بودن، SQLite source/build identity و compile configuration مرتبط؛
5. منشأ قابل ممیزی کد/build و chain-of-custody یا trusted release evidence؛
6. مسیر registration در connection و اثبات اینکه module از مسیر تأییدشده آمده است؛
7. وضعیت extension loading و اثبات اینکه verifier هیچ load دلخواهی انجام نمی‌دهد؛
8. safe-read profile با فهرست دقیق عملیات/خواندن‌های مجاز، callbackها و اثرات جانبی ممنوع؛
9. محدودیت‌های module arguments و نحوهٔ برخورد با ورودی‌های ناشناخته؛
10. الزامات نسخه و capabilityهای SQLite؛
11. regression vectors مستقل برای ثبت صحیح، identity mismatch، نسخهٔ ناشناخته، registration غیرمجاز، read failure و رفتار side-effect؛
12. شواهد مالک/منبع تأییدکننده و approval صریح برای استفاده در verifier.

اگر یک فیلد برای implementation خاص قابل اعمال نیست، باید با دلیل و schema rule صریح ثبت شود؛ مقدار null به‌تنهایی جایگزین evidence نیست.

## 6. Shadow-table classification contract

برای هر shadow table مشاهده‌شده باید:

- نام object و raw catalog evidence حفظ شود؛
- owner virtual table به‌صورت قابل اثبات ثبت شود؛
- module name و classification source ثبت شوند؛
- اگر `table_list` در build موجود است، خروجی خام آن حفظ شود؛
- اگر classification فقط از declaration یا owner evidence حاصل شده، همان منشأ صریحاً ثبت شود؛
- owner مبهم، module ناشناخته یا capability لازمِ در دسترس‌نبودنی باعث `capture_complete=false` و نتیجهٔ INDETERMINATE/BLOCKED شود؛
- shadow table هرگز به business table عادی تبدیل نشود و query عمومی business روی آن اجرا نشود.

این قرارداد اجازه نمی‌دهد shadow tableها صرفاً با prefix نام یا حدس ساختاری به module نسبت داده شوند.

## 7. Safe-read و اجرای Verifier

- SQLite connection باید read-only و snapshot مستقل و تثبیت‌شده باشد؛ این شرط لازم است، اما به‌تنهایی کافی نیست.
- هیچ module یا extension جدیدی در زمان verifier load نشود.
- query روی virtual table فقط زمانی قابل بررسی است که module identity دقیقاً با entry تأییدشده match شود و safe-read profile همان implementation و نسخه را پوشش دهد.
- هر mismatch در identity، build، version، registration یا profile نتیجه را BLOCKED/INDETERMINATE می‌کند؛ fallback به module دیگری ممنوع است.
- queryهای مجاز باید از allowlist ثابت و versioned verifier انتخاب شوند؛ SQL آزاد Manifest مجاز نیست.
- اگر module ناشناخته باشد، catalog capture خام می‌تواند ادامه یابد، اما data query روی آن ممنوع و EXACT_MATCH ممنوع است.
- عدم مشاهدهٔ side effect در یک اجرای منفرد، به‌تنهایی اثبات safe-read عمومی نیست.

## 8. Result semantics

| وضعیت | نتیجهٔ لازم |
|---|---|
| Virtual table وجود ندارد و inventory/capability کامل است | این Gate برای آن snapshot قابل اعمال نیست؛ نتیجهٔ سایر Gateها مستقل می‌ماند |
| Virtual table شناخته شده، اما identity evidence ناقص است | INDETERMINATE؛ بدون data query |
| Module ناشناخته یا registration نامعتبر | BLOCKED یا MISMATCH طبق نوع evidence؛ بدون load/fallback |
| Shadow owner قابل اثبات نیست | INDETERMINATE؛ capture ناقص |
| Safe-read profile وجود ندارد یا با implementation/version نمی‌خواند | BLOCKED؛ بدون query داده‌ای |
| Identity، registration و profile دقیقاً match و evidence کامل است | فقط eligible for separately approved verifier query؛ نه مجوز recovery |
| Extension load لازم باشد تا inventory یا query انجام شود | ممنوع؛ BLOCKED |

نبود virtual table در یک snapshot، مجوز عمومی برای load یا trust کردن هیچ module دیگری ایجاد نمی‌کند.

## 9. G3 closure criteria

G3 فقط وقتی قابل بستن است که:

- scope واقعی moduleهای مورد نیاز با source evidence مستقل تعیین شده باشد؛
- هر module entry implementation identity و version/build قابل تأیید داشته باشد؛
- منشأ و مسیر registration در runtime verifier مشخص و قابل اثبات باشد؛
- policy صریح extension loading و compile-time/built-in module handling تصویب شده باشد؛
- safe-read profile برای همان implementation/version تعریف و review شده باشد؛
- shadow-table ownership/classification evidence و رفتار capability-missing کامل باشد؛
- regression vectors برای identity mismatch، unknown module، unauthorized registration، missing profile و read-only/side-effect boundary تعریف شده باشند؛
- registry immutable/versioned باشد و به Manifest/Report و verifier build متصل شود؛
- هیچ module name یا رفتار امنی بر اساس حدس، شهرت عمومی، وجود در یک build نامشخص یا نام shadow table تأیید نشده باشد.

## 10. وضعیت و مرزبندی

- DB-DES-042 فقط evidence register و closure criteria برای G3 است.
- **G3: BLOCKED — TRUST IDENTITY AND SAFE-READ EVIDENCE MISSING.**
- این سند هیچ module، extension، implementation، version، binary hash، registration path یا safe-read profile را تأیید نمی‌کند.
- هیچ allowlist اجرایی، JSON Schema اجرایی، query، verifier، test، fixture اجرایی، migration، ORM، schema، history، data یا database تغییر نکرد.
- هیچ test، script، application یا command اجرا نشد و هیچ دیتابیس عملیاتی باز یا بررسی نشد.
- Stage 7، `reply.md` و `zErrors.md` دست‌نخورده ماندند.
- هیچ Task اجرایی ثبت یا بسته نشد؛ dashboard Database بدون تغییر می‌ماند: 11 DONE / 26 PARTIAL / 0 OPEN، شاخص 65%؛ Task 033 برابر 6/8 (75%).

## 11. Approval history

| Version | Date | Change | Approval |
|---|---|---|---|
| 1.0.0-draft | 2026-12-10 | Evidence review; no trusted module entries | Not approved |



## Absorbed source reports — Recovery Artifact evidence reviews (Task 038 historical evidence)

The following seven complete evidence reviews and decision packets are absorbed verbatim. Their conclusions are bounded to the artifact-only Milestone A acceptance; they do not confer authorization for trust registries, SQLite operations, Recovery or Phase B. The current Master Packet's formal Task 038 disposition and safety boundaries prevail.


---

### Absorbed: DB_DES_043_CANONICAL_PARSER_AND_BACKUP_WAL_REGISTRY_EVIDENCE_REVIEW_V1.md

# DB-DES-043 — Canonical Parser Profiles & Backup/WAL Registry: Consolidated Evidence Review

تاریخ: 2026-12-10  
وضعیت: DESIGN EVIDENCE REGISTER — G4 BLOCKED; G5 BLOCKED  
دامنه: بررسی یکپارچهٔ دو Gate وابسته به قابلیت تفسیر schema و اثبات snapshot سازگار برای Recovery Verifier  
مراجع: DB-DES-034 تا DB-DES-042، به‌ویژه DB-DES-036 §2–§4، DB-DES-037 §2–§7 و DB-DES-039 §14.2–§14.4، §14.9 و §14.11

## 1. نتیجهٔ اجرایی

G4 و G5 دو ورودی مستقل اما مرتبط برای Phase B هستند:

- G4 تعیین می‌کند کدام ساختارهای SQLite را می‌توان با parser و نسخهٔ مشخص، بدون ابهام تفسیر و canonicalize کرد.
- G5 تعیین می‌کند snapshot ورودی با چه روش versioned و evidenceدار تهیه شده و در حضور WAL/SHM کدام اعضا و شواهد سازگاری باید به‌عنوان یک backup set ثبت شوند.

قراردادهای لازم برای fail-closed بودن و شکل داده‌ها تا حد زیادی توصیف شده‌اند، اما هیچ parser implementation/profile واقعی و تأییدشده و هیچ backup method/WAL registry عملیاتی و تأییدشده در منابع بررسی‌شده وجود ندارد.

نتیجه:
- G4: **BLOCKED — PARSER IMPLEMENTATION, VERSION AND GRAMMAR-COVERAGE EVIDENCE MISSING.**
- G5: **BLOCKED — APPROVED BACKUP METHOD, WAL POLICY AND CONSISTENCY EVIDENCE MISSING.**
- هیچ parser، canonicalizer، backup method، WAL policy یا SQLite capability به‌عنوان allowlisted ثبت نمی‌شود.
- هیچ کد، JSON Schema اجرایی، test vector، fixture اجرایی، verifier، Runner، migration یا database تغییر نمی‌کند.
- بسته‌شدن یکی از دو Gate، دیگری را خودکار نمی‌بندد.

## 2. شواهد مشترک و مرزبندی Gateها

| منبع | شواهد مثبت | شکاف باقی‌مانده |
|---|---|---|
| DB-DES-034 | inventory کامل، حفظ object ناشناخته، عدم repair و fail-closed | parser profile و backup method واقعی ندارد |
| DB-DES-035 | serialization/canonicalization artifact و digestهای domain-separated | parser SQLite و snapshot capture method را تعیین نمی‌کند |
| DB-DES-036 §2.2 و §4 | snapshot مستقل، read-only، حفظ raw SQL، parser versioned، منع SQL آزاد و عدم fingerprint ناقص | parser identity/grammar coverage و backup method registry واقعی ندارد |
| DB-DES-037 §2 | محدودیت WAL/read-only، sidecarها، immutable semantics و لزوم snapshot مستقل | روش مصوب runtime و evidence موردی snapshot تعیین نشده |
| DB-DES-037 §4 | PRAGMA/capability versioning و محدودیت metadata index | capability profile واقعی و parser مکمل مشخص نیست |
| DB-DES-039 §14.2–§14.4 | taxonomy و canonical shape برای objectها و شرط INDETERMINATE در parser مبهم | parser واقعی و پشتیبانی grammar به نسخهٔ مشخص bind نشده |
| DB-DES-039 §14.9 | backup set با MAIN_DB/WAL/SHM، member digest و set-manifest digest | roleهای لازم برای هر روش، consistency evidence و روش‌های مجاز به registry وابسته‌اند |
| DB-DES-039 §14.11 | G4 و G5 را به‌عنوان Gate مستقل اعلام می‌کند | هیچ entry تأییدشده‌ای برای هیچ‌یک ندارد |

تفکیک‌های الزامی:
1. Raw catalog capture با semantic parsing یکسان نیست.
2. توانایی بازکردن SQLite با اثبات snapshot سازگار یکسان نیست.
3. mode=ro به‌تنهایی اثبات نمی‌کند sidecar ساخته نمی‌شود یا backup از نظر WAL سازگار است.
4. immutable=1 فقط با evidence مستقل تغییرناپذیری snapshot قابل بررسی است؛ جایگزین روش backup یا consistency proof عمومی نیست.
5. موفقیت parser روی چند fixture محدود، پشتیبانی جامع grammar SQLite را اثبات نمی‌کند.
6. حتی G4 و G5 بسته‌شده نیز به‌تنهایی برای EXACT_MATCH کافی نیستند؛ سایر Gateها و شروط Phase B مستقل باقی می‌مانند.

## 3. G4 — Canonical Parser Profiles

### 3.1 قرارداد موجود

DB-DES-036 و DB-DES-039 مقرر می‌کنند:
- raw SQL مشاهده‌شده در sqlite_schema حفظ شود؛
- semantic canonicalization فقط برای constructهایی انجام شود که parser پشتیبانی‌شده و versioned بدون ابهام تفسیر می‌کند؛
- parser ناشناخته یا ambiguity نباید با regex rewrite، heuristic یا fallback خاموش به ساختار canonical تبدیل شود؛
- object taxonomy شامل table، index، trigger، view، sequence، virtual_table و shadow_table است؛
- constraintها، ترتیب columnها و key termها، index expression/predicate، trigger body و view SQL باید با semantics تعریف‌شده سازگار باشند؛
- نبود metadata یا capability لازم باید limitation و نتیجهٔ INDETERMINATE ایجاد کند، نه مقدار null حدسی یا fingerprint ناقص.

### 3.2 پوشش parser که باید اثبات شود

هر profile آینده باید به parser implementation، نسخه، build و grammar-support matrix bind شود. حداقل خانواده‌های زیر باید جداگانه ارزیابی شوند؛ این فهرست ادعای پشتیبانی فعلی یا فهرست کامل grammar SQLite نیست.

| خانواده | شواهد/رفتار لازم | رفتار در نبود پشتیبانی |
|---|---|---|
| CREATE TABLE | quoted identifiers، column/table constraints، composite PK/FK، CHECK، defaults، generated columns، STRICT و WITHOUT ROWID | raw capture؛ semantic result INDETERMINATE |
| Foreign-key semantics | column-pair order، actions، MATCH، DEFERRABLE و INITIALLY DEFERRED با DDL evidence | عدم استنتاج از PRAGMA ناقص؛ INDETERMINATE |
| CREATE INDEX | UNIQUE، ترتیب keyها، collation، ASC/DESC، expression و partial WHERE | raw SQL حفظ شود؛ semantic result INDETERMINATE |
| CREATE TRIGGER | timing، event، UPDATE OF، WHEN و body چندعبارتی | raw SQL حفظ شود؛ semantic result INDETERMINATE |
| CREATE VIEW | raw definition و SELECT body بدون semantic rewrite ناموجه | raw SQL حفظ شود؛ semantic result INDETERMINATE |
| Virtual/shadow objects | declaration، module arguments و ownership/classification evidence | بدون module trust؛ عدم data query و عدم EXACT_MATCH |
| Quoting/comments/escaping | شناسه‌ها و literalهای quoted، commentها و delimiterهای معتبر SQLite | parser error/INDETERMINATE؛ نه normalization حدسی |
| Version-dependent syntax | syntax وابسته به نسخه و قابلیت‌های runtime | profile mismatch یا INDETERMINATE |

### 3.3 حداقل قرارداد Parser Profile آینده

هر entry باید immutable/versioned باشد و حداقل این evidence را داشته باشد:
1. parser_profile_id پایدار و یکتا و نسخهٔ immutable؛
2. implementation، نسخه، source revision، build ID و build digest؛
3. منشأ implementation و زنجیرهٔ قابل ممیزی build؛
4. SQLite grammar target و نسخه‌های syntax پشتیبانی‌شده؛
5. matrix دقیق constructها و semantics پشتیبانی‌شده، با تفکیک parse-only از semantic canonicalization؛
6. قواعد صریح unsupported، ambiguous، malformed و version-mismatch؛
7. رابطهٔ parser profile با canonicalization algorithm/version در Manifest؛
8. test vectors مستقل مثبت و منفی برای هر grammar feature اعلام‌شده؛
9. regression vectors برای malformed DDL، quoting، nested expressions و ambiguity؛
10. محدودیت‌های شناخته‌شده و evidence اینکه unsupported construct به EXACT_MATCH ارتقا نمی‌یابد.

### 3.4 طبقه‌بندی تحلیلی پیشنهادی

برای جلوگیری از اشتباه گرفتن raw capture با semantic equivalence، ارزیابی آینده می‌تواند سه سطح را جدا کند:
- RAW_CAPTURE_ONLY: متن/metadata خام حفظ شده، اما semantic equivalence ادعا نمی‌شود.
- STRUCTURE_PARSED: syntax و ساختار استخراج شده، اما تمام semantics لازم برای canonical equality اثبات نشده است.
- SEMANTIC_CANONICALIZATION_SUPPORTED: parser و profile دقیقاً construct را پوشش می‌دهند و test evidence متناظر موجود است.

این عناوین صرفاً مدل تحلیلی پیشنهادی‌اند؛ enum اجرایی یا فیلد جدید Manifest نیستند. فقط سطح سوم می‌تواند برای canonical comparison معنایی در نظر گرفته شود؛ سطوح دیگر به‌تنهایی مجوز EXACT_MATCH نیستند.

### 3.5 معیار بستن G4

G4 فقط وقتی قابل بستن است که:
- parser implementation واقعی و دقیقاً version/build-pinned معرفی شده باشد؛
- grammar coverage برای تمام constructهای مجاز در profile ثبت شده باشد؛
- parse-only و semantic-canonicalization capability جدا شده باشند؛
- parser profile به canonicalizer و SQLite runtime/capability profile سازگار bind شود؛
- unsupported/ambiguous/version-mismatched constructs fail-closed باشند؛
- test vectors مستقل و قابل بازتولید برای هر feature اعلام‌شده وجود داشته باشند؛
- evidence منبع/build و مالک تأییدکنندهٔ profile موجود باشد؛
- هیچ regex fallback یا raw-SQL normalization پنهان برای بستن شکاف parser استفاده نشود.

**وضعیت G4: BLOCKED — PARSER IMPLEMENTATION, VERSION AND GRAMMAR-COVERAGE EVIDENCE MISSING.**

## 4. G5 — Backup Method / WAL Registry

### 4.1 قرارداد موجود

DB-DES-036 و DB-DES-037 مقرر می‌کنند:
- ورودی Phase B باید snapshot مستقل و پایدار باشد؛ دیتابیس عملیاتی زنده ورودی مجاز نیست.
- کپی سادهٔ فایل اصلی در حضور WAL به‌تنهایی snapshot سازگار محسوب نمی‌شود.
- وضعیت MAIN_DB، WAL و SHM باید طبق روش backup ثبت و قابل توضیح باشد.
- read-only open و hash قبل/بعد، کنترل‌های لازم‌اند اما جایگزین consistency evidence نیستند.
- immutable=1 فقط با evidence مستقل تغییرناپذیری snapshot مجاز است.
- backup source نباید overwrite شود؛ recovery آینده فقط روی working copy تأییدشده انجام می‌شود.
- DB-DES-039 §14.9 ساختار backup set را تعریف کرده است: backup_set_id، members[]، set_manifest_sha256 و consistency_evidence_id؛ هر member نیز role، logical name، byte length، digest و present status دارد.
- روش تعیین roleهای لازم و sidecar policy به backup-method registry نسخه‌دار واگذار شده است.

### 4.2 روش‌هایی که هنوز نباید انتخاب‌شده تلقی شوند

مکانیزم‌های SQLite یا filesystem ممکن است در طراحی‌های آتی به‌عنوان candidate بررسی شوند؛ اما هیچ‌کدام از منابع بررسی‌شده انتخاب، تأیید یا برای محیط پروژه qualify نشده‌اند.

| Candidate class | سؤال qualification | وضعیت فعلی |
|---|---|---|
| SQLite Online Backup API | نسخه/runtime، capture سازگار، transaction/concurrency behavior، خروجی مستقل و evidence قابل ثبت | بررسی/تأیید نشده |
| SQLite VACUUM INTO | محدودیت نسخه، semantics snapshot، رفتار runtime و شواهد صحت خروجی | بررسی/تأیید نشده |
| Filesystem-level coordinated snapshot/copy | تضمین اتمیک بودن مجموعهٔ MAIN_DB/WAL/SHM و هماهنگی با writer/checkpoint | بررسی/تأیید نشده |
| Copy of main DB only | آیا WAL وجود دارد یا ممکن است وجود داشته باشد؟ چه evidenceای استقلال و کامل بودن فایل را ثابت می‌کند؟ | به‌تنهایی قابل قبول فرض نمی‌شود |

این جدول shortlist اجرایی یا توصیه به انتخاب یک روش نیست؛ فقط پرسش‌های qualification برای تصمیم آینده است. immutable=1 نیز روش backup محسوب نمی‌شود.

### 4.3 حداقل Registry Entry آینده

هر backup method باید immutable/versioned باشد و حداقل موارد زیر را ثبت کند:
1. backup_method_id و backup_method_version؛
2. implementation/tool identity، نسخه، build و source provenance؛
3. platform/runtime/SQLite compatibility و capability prerequisites؛
4. source state prerequisites و نحوهٔ کنترل writer/concurrent access؛
5. روش تولید snapshot و مدرک consistency آن؛
6. نقش‌های لازم و اختیاری backup set از میان MAIN_DB، WAL، SHM و سایر sidecarهای واقعاً لازم؛
7. semantics برای sidecar absent، present، unreadable یا unexpected؛
8. ترتیب capture، manifest کردن، hashing و تثبیت مجموعه؛
9. روش اثبات تعلق تمام memberها به یک snapshot واحد؛
10. قواعد retention، immutability، custody و جلوگیری از overwrite؛
11. restore method identity و آزمون مستقل restore روی مقصد موقت؛
12. test evidence برای WAL فعال، checkpoint، نبود sidecar، sidecar ناقص، قطع عملیات، تغییر هم‌زمان منبع و hash mismatch؛
13. failure mapping دقیق به BLOCKED/INDETERMINATE و ممنوعیت fallback خاموش؛
14. تأیید مالک/محیط برای استفاده از همان method/version در verifier.

### 4.4 Consistency Evidence و Backup Set

consistency_evidence_id نباید صرفاً شناسهٔ متنی بدون artifact قابل بازیابی باشد. Evidence باید به method/version و backup_set دقیق bind شود و نشان دهد:
- capture با روش ثبت‌شده انجام شده است؛
- memberهای لازم برای همان روش شناسایی و ثبت شده‌اند؛
- تمام memberها متعلق به یک snapshot سازگارند؛
- هیچ member لازم مفقود، جایگزین یا پس از capture تغییر نکرده است؛
- byte length و SHA-256 هر member و set-manifest digest دوباره قابل محاسبه‌اند؛
- منبع backup بعد از capture تغییر نکرده یا source consistency با روش منتخب مستقل اثبات شده است؛
- artifactهای اصلی immutable باقی مانده‌اند و restore روی working copy جدا انجام می‌شود.

صرف برابری hash قبل و بعد، سازگاری اولیهٔ WAL set را اثبات نمی‌کند؛ این کنترل فقط عدم تغییر مجموعهٔ hash‌شده در بازهٔ بررسی را پوشش می‌دهد.

### 4.5 Restore qualification

Registry باید backup method و restore method را به‌صورت pair سازگار معرفی کند. Restore qualification باید روی محیط و مقصد موقت مستقل انجام شود و حداقل موارد زیر را ثبت کند:
- backup set identity و digest؛
- restore implementation/version/build؛
- مقصد خالی و مستقل؛
- نتیجهٔ integrity/FK و قابلیت بازشدن snapshot بازیابی‌شده؛
- تطبیق digest/identity مورد انتظار طبق semantics همان روش؛
- عدم overwrite منبع و عدم اتصال به دیتابیس عملیاتی؛
- رفتار failure و rollback.

Restore test موفق، مجوز اجرای Recovery روی دیتابیس اصلی نیست و جایگزین authorization مستقل نمی‌شود.

### 4.6 معیار بستن G5

G5 فقط وقتی قابل بستن است که:
- حداقل یک backup method واقعی برای platform/runtime هدف انتخاب و version-pinned شده باشد؛
- WAL/SHM role policy همان روش دقیق و آزمون‌پذیر باشد؛
- consistency evidence قابل بازیابی و قابل verify به backup_set bind شود؛
- source immutability و عدم overwrite اثبات‌پذیر باشد؛
- restore method سازگار و qualification مستقل آن ثبت شده باشد؛
- failure modes و test vectors برای WAL/SHM و snapshot instability پوشش داده شوند؛
- Registry immutable/versioned و دارای provenance و approval باشد؛
- هیچ روش یا sidecar policy بر مبنای فرض، تجربهٔ عمومی یا mode=ro به‌تنهایی allowlist نشود.

**وضعیت G5: BLOCKED — APPROVED BACKUP METHOD, WAL POLICY AND CONSISTENCY EVIDENCE MISSING.**

## 5. تعامل G4 و G5 با سایر Gateها

| وابستگی | اثر |
|---|---|
| G3 Virtual Module Trust | parser کامل، نبود module identity/safe-read profile را جبران نمی‌کند |
| G4 Canonical Parser Profiles | نبود parser support برای construct مشاهده‌شده، semantic inventory را INDETERMINATE می‌کند |
| G5 Backup/WAL Registry | بدون snapshot consistency evidence، Phase B نباید نتیجهٔ قطعی بدهد |
| G10 SQLite Capability Matrix | parser profile باید با قابلیت‌های واقعی runtime هماهنگ باشد؛ نبود introspection لازم همچنان blocker است |
| G1 Lineage Registry | snapshot سالم، lineage تاریخی را به‌تنهایی اثبات نمی‌کند |
| G2 Data Invariant Registry | schema parsing و backup consistency، business data invariant coverage ایجاد نمی‌کنند |
| G6–G9 | trust/expiry/digest/resource policy مستقل باقی می‌مانند |

ترتیب مفهومی: ابتدا artifact و registryها اعتبارسنجی می‌شوند؛ سپس backup set و consistency evidence بررسی می‌شود؛ بعد snapshot مستقل read-only باز می‌شود؛ در ادامه capabilityها و parser profile برای هر object اعمال می‌شوند. هر مرحلهٔ ناقص باید limitation/status خود را حفظ کند و به مرحلهٔ بعدی به‌عنوان موفقیت ضمنی منتقل نشود.

## 6. Decision Register

| Gate | تصمیم/مدرک مورد نیاز | مالک تصمیم یا منبع evidence |
|---|---|---|
| G4 | تعیین parser implementation مجاز و نسخه/build | مالک فنی/منبع build قابل ممیزی |
| G4 | تصویب grammar coverage و رفتار unsupported/ambiguous | مالک قرارداد canonicalization |
| G4 | ارائهٔ test vectors و نتیجهٔ اجرای مستقل آن‌ها در مرحلهٔ مجاز | مسئول implementation و تست |
| G5 | انتخاب روش backup متناسب با Windows/runtime و SQLite target | مالک محیط/زیرساخت |
| G5 | تعیین WAL/SHM policy و consistency evidence دقیق | مالک backup/recovery |
| G5 | تعیین restore method و شواهد qualification مستقل | مالک recovery/زیرساخت |
| G4 + G5 | اتصال registry versionها به Manifest و verifier build | مالک قرارداد Recovery |

این سند هیچ‌یک از تصمیم‌های جدول را به‌جای مالک اتخاذ نمی‌کند.

## 7. وضعیت نهایی و مرزبندی

- **G4: BLOCKED — PARSER IMPLEMENTATION, VERSION AND GRAMMAR-COVERAGE EVIDENCE MISSING.**
- **G5: BLOCKED — APPROVED BACKUP METHOD, WAL POLICY AND CONSISTENCY EVIDENCE MISSING.**
- این سند evidence review و closure contract تجمیعی است؛ parser profile registry یا backup method registry اجرایی ایجاد نمی‌کند.
- هیچ parser، canonicalizer، backup method، WAL/SHM policy، SQLite capability یا restore method تأیید/allowlist نشد.
- هیچ کد، JSON Schema اجرایی، test vector اجرایی، test، fixture اجرایی، verifier، Recovery Runner، migration، ORM، schema، history، data یا database تغییر نکرد.
- هیچ test، script، application یا command اجرا نشد و هیچ دیتابیس عملیاتی باز یا بررسی نشد.
- Stage 7، reply.md و zErrors.md دست‌نخورده می‌مانند.
- هیچ Task اجرایی ثبت یا بسته نمی‌شود؛ Database Dashboard و درصد پیشرفت تغییر نمی‌کند.

## 8. Approval history

| Version | Date | Change | Approval |
|---|---|---|---|
| 1.0.0-draft | 2026-12-10 | Consolidated G4/G5 evidence review; no implementation entries | Not approved |



---

### Absorbed: DB_DES_044_AUTHORIZATION_TRUST_AND_EXPIRY_POLICY_EVIDENCE_REVIEW_V1.md

# DB-DES-044 — Authorization Trust & Expiry Policy: Consolidated Evidence Review

Date: 2026-12-10  
Status: DESIGN EVIDENCE REVIEW — G6 BLOCKED; G7 BLOCKED  
Scope: Recovery Authorization trust, approver identity, issuer/trust root, signature/attestation verification, revocation, expiry and trusted-time policy.  
Sources: DB-DES-034 §3 and §6; DB-DES-035 §6–§7; DB-DES-036 §6, §8.5, §9 and §11; DB-DES-038 §§2–3, 7, 13–14; DB-DES-039 §14.3, §14.11–§14.12.

## 1. Executive disposition

G6 and G7 are separate decision gates but form one authorization-security boundary:

- G6 answers **who issued/approved this exact authorization, under which trust policy, and how can that identity and signature/attestation be verified and revoked?**
- G7 answers **whether the authorization is temporally eligible at a defined decision instant, using which trusted clock, expiry semantics, and bounded skew/grace policy?**

The source documents define the required concepts and fail-closed principles but do not identify a real organizational identity scheme, issuer, trust root, signature/attestation profile, revocation authority, mandatory expiry semantics, clock authority, skew/grace values, or complete Authorization field schema.

Therefore:

- **G6: BLOCKED — TRUSTED ISSUER/IDENTITY, CRYPTOGRAPHIC PROFILE AND REVOCATION EVIDENCE MISSING.**
- **G7: BLOCKED — EXPIRY FIELD SEMANTICS, TRUSTED CLOCK AUTHORITY AND SKEW/GRACE POLICY MISSING.**
- No identity provider, issuer, key, certificate, signature algorithm, attestation format, trust root, revocation source, clock authority, expiry duration, skew window or grace period is selected or allowlisted.
- No Authorization is declared authenticated, approved, unexpired or execution-capable by this review.
- This document is evidence and closure criteria only; it is not implementation authorization.

## 2. Source-contract reconciliation

### 2.1 What the sources actually require

DB-DES-034 distinguishes observation, Manifest matching and owner Authorization; success in the earlier phases does not grant the later phase. It also states that owner approval cannot make technical mismatch or missing evidence valid.

DB-DES-035 §6 requires an independent Authorization artifact containing, at minimum, an approver identity, approval time, exact snapshot/Manifest/Report bindings, ordered operation scope, lineage/recovery target, postconditions, restore plan, an expiry or expiry condition, and an auditable identity/signature method under organizational policy. It explicitly declines to select the authentication or digital-signature infrastructure and warns that a name string is not a valid signature.

DB-DES-036 §6 places Authorization assessment after complete artifact validation and Preflight verification. It requires exact scope binding, rejects expired or scope-mismatched Authorization, prohibits waiver of BLOCKED/INDETERMINATE/MISMATCH or missing evidence, and says approver identity/signature can only be verified by an independent trusted infrastructure. Authorization never executes Recovery.

DB-DES-038 §2 excludes identity verification, cryptographic signature verification, key management and proof of approver authority from Milestone A. §3 requires any time-dependent check to receive an explicit UTC reference instant; core validation must not read the system clock. §7 allows expiry evaluation only when exact field and semantics have been defined by an approved schema supplement. §13 reiterates the authorization boundary.

DB-DES-039 §14.3 separates structural Authorization parsing/digest/reference checks from authenticated identity and final authorization validity. §14.11 lists G6 and G7 as owner/registry decisions; it does not resolve them.

### 2.2 Important non-equivalences

- JSON field approver_identity is a claim, not authenticated identity.
- Artifact digest proves integrity of canonical bytes, not who created or approved them.
- A valid signature proves possession/control of a key under a cryptographic profile; it does not by itself prove the key holder is an authorized organizational approver for this recovery scope.
- A trusted issuer or certificate chain does not by itself prove current authorization if revocation, suspension, role changes or approval-scope changes are not checked.
- approved_at_utc and created_at_utc are claims inside an artifact; neither is a trusted decision clock.
- An explicit UTC instant supplied to a deterministic validator makes the function deterministic; it does not make that instant trustworthy.
- Expiry comparison without clock authority, skew policy and field semantics is not a complete temporal authorization decision.
- A grace period must not silently extend an approval beyond the owner-approved expiry or convert an expired authorization into APPROVE.

## 3. G6 — Authorization Trust

### 3.1 Evidence absent from the reviewed sources

No reviewed source supplies:

1. A real approver identity namespace or immutable subject identifier.
2. An issuer identity and issuer authorization chain.
3. A trust root, trust-store custody model, rotation and compromise response.
4. A selected signature or attestation format and exact canonical bytes covered by the signature.
5. A cryptographic algorithm suite, key types/strength requirements, parameter profile and verification rules.
6. A binding from authenticated subject to organizational role and the exact recovery approval scope.
7. A revocation/suspension source, freshness requirement, failure behavior or offline policy.
8. A trusted-registration/issuance procedure and audit evidence for keys and approver enrollment.
9. A key rollover, expiration, compromise, emergency revocation and historical-verification policy.
10. An independently reproducible positive/negative verification corpus tied to a versioned profile.

The existence of an approver name, an Authorization digest, a repository commit, or a generic owner_attestation evidence kind does not fill these gaps.

### 3.2 Required future trust-profile record

A future approved trust profile should be immutable and versioned, and should identify at least:

- trust_profile_id and version;
- identity scheme and exact subject identifier syntax;
- issuer identifier and issuer provenance;
- trust-root/key/certificate identity and custody/rotation policy;
- signature/attestation format and cryptographic profile;
- exact signed message construction, including Authorization artifact identity/digest and any required scope bindings;
- algorithm/key constraints and verification implementation/version;
- subject-to-role and role-to-scope authorization rules;
- revocation/suspension mechanism, status evidence, freshness and unavailable-source behavior;
- key rollover, compromise, expiry and historical validation rules;
- audit trail and independently verifiable test vectors;
- approving authority, effective date and supersession/revocation history.

This list is a closure checklist, not a new executable schema. Exact fields and semantics must be approved before implementation.

### 3.3 Required trust decision stages

A future verifier must keep these stages distinct:

1. **Artifact integrity:** parse schema and verify canonical digest.
2. **Signature/attestation integrity:** verify signature over the exact profile-defined bytes.
3. **Issuer trust:** build and validate the issuer chain against the approved trust root/profile.
4. **Subject identity:** resolve the signer to a stable identity, not merely a display name.
5. **Authority:** establish that the identity held the required role and approval scope at the relevant time.
6. **Revocation status:** establish that the credential/issuer/authority was not revoked or suspended under the approved temporal rules.
7. **Scope binding:** verify the exact snapshot, Manifest, Report, ordered operations, postconditions and restore plan.
8. **Temporal eligibility:** apply the separate G7 policy.

Passing one stage must not imply passing another. Any unavailable trust evidence must fail closed; no name-based or digest-only fallback is allowed.

### 3.4 G6 closure criteria

G6 may close only when all of the following are evidenced:

- An owner-approved identity and issuer scheme is documented.
- Trust roots and custody/rotation/compromise controls are identified and verifiable.
- A versioned signature/attestation profile defines the exact signed bytes and algorithms.
- The authenticated subject is mapped to an authorized role and exact recovery scope.
- Revocation/suspension policy, source, freshness and unavailable-source behavior are approved.
- Key lifecycle and historical verification rules are defined.
- Verification implementation identity/version and independent positive/negative vectors are available.
- The profile is approved, immutable/versioned and linked to the Authorization schema and verifier build.

**G6: BLOCKED — TRUSTED ISSUER/IDENTITY, CRYPTOGRAPHIC PROFILE AND REVOCATION EVIDENCE MISSING.**

## 4. G7 — Expiry and Trusted-Time Policy

### 4.1 Current contract boundary

The sources use the concepts expiry/expiry condition and reject expired Authorization, but they do not provide a complete machine-implementable expiry contract:

- No exact required field name/type/requiredness is approved for an absolute expiry instant or duration/condition.
- No decision establishes whether expiry is mandatory for every Authorization or whether any exception is allowed.
- No trusted clock authority or time-attestation source is named.
- No allowed clock skew, uncertainty bound, grace interval or boundary inclusivity rule is approved.
- No policy defines behavior when the clock is unavailable, stale, inconsistent or outside its uncertainty bound.
- No complete rule defines how revocation time, key validity, approver-role validity and Authorization expiry interact.
- DB-DES-038 permits an explicit UTC reference instant for deterministic evaluation but explicitly prohibits implicit system-clock access; it does not nominate a trusted clock source.

### 4.2 Time concepts that must remain distinct

| Concept | Meaning | Not interchangeable with |
|---|---|---|
| created_at_utc | Artifact creation claim | trusted time or approval time |
| approved_at_utc | Approval-time claim | verified signer identity or trusted clock |
| not_before | Earliest validity instant, if later approved | artifact creation time |
| expires_at | Absolute expiry instant, if later approved | a duration or grace period |
| decision_time | Trusted instant used for an authorization decision | unverified host wall clock |
| clock_uncertainty | Evidence-bounded uncertainty of decision time | policy grace |
| allowed_skew | Approved tolerance for clock disagreement | automatic authorization extension |
| grace | Explicitly approved exceptional interval, if any | implicit default or silent expiry extension |
| revocation_effective_at | Time at which revocation takes effect under policy | expiry time |

The terms not_before, expires_at, decision_time, clock_uncertainty, allowed_skew and grace are descriptive concepts here, not approved Authorization field names.

### 4.3 Required future expiry-policy decision

Before implementation, the owner must decide and document:

1. Whether expiry is mandatory for every APPROVE_EXACT_SCOPE Authorization.
2. Exact field name, type, UTC representation, requiredness and relationship to approved_at_utc.
3. Whether validity is an absolute interval, an expiry instant, or a separately defined condition; do not infer one from another.
4. Whether a not-before bound is required and how it interacts with expiry.
5. The authoritative clock source and how its identity, synchronization state and uncertainty are evidenced.
6. Maximum acceptable clock uncertainty and any allowed skew.
7. Whether grace exists at all; if yes, its exact scope, bound, owner approval and whether it can ever apply to an already-expired approval.
8. Boundary semantics at exact expiry (inclusive/exclusive) and comparison precision.
9. Behavior on missing, malformed, offset/non-UTC, stale or untrusted time evidence.
10. Interaction with credential validity, issuer validity, approver-role validity and revocation effective time.
11. Historical verification behavior: which time is used to assess authority at signing, and which time is used to assess current revocation/eligibility.
12. Stable result statuses and diagnostics for not-yet-valid, expired, clock-untrusted, time-uncertain and policy-unavailable conditions.

No default duration, grace interval or clock source is inferred in this review.

### 4.4 Deterministic evaluation boundary

The core validator may remain deterministic by accepting an explicit reference instant and explicit clock-evidence object as inputs. The caller is responsible for obtaining that evidence from an approved clock authority.

A future time-policy layer must validate the clock evidence and policy version before passing a decision instant to the core. A bare caller-supplied timestamp is not proof of trusted time. If the clock evidence or uncertainty exceeds approved bounds, the result must be non-authorizing and fail closed.

No core code may call the host clock, network time service, operating system command or environment implicitly. No time-source fallback may silently replace an unavailable approved authority.

### 4.5 G7 closure criteria

G7 may close only when:

- Owner decision establishes mandatory/optional expiry semantics.
- Exact Authorization expiry schema and boundary rules are approved.
- Trusted clock authority and verifiable evidence format are specified.
- Uncertainty/skew policy and explicit grace decision are approved.
- Missing/untrusted/stale clock behavior is fail-closed and has stable diagnostics.
- Interaction with signature, issuer, role validity and revocation is specified.
- Deterministic implementation accepts explicit verified time evidence and does not read the system clock.
- Synthetic tests cover exact boundary, expired, not-yet-valid, skew, uncertainty, unavailable clock, malformed timestamp and revocation/time interactions.
- Policy is immutable/versioned, approved and linked to the schema and verifier build.

**G7: BLOCKED — EXPIRY FIELD SEMANTICS, TRUSTED CLOCK AUTHORITY AND SKEW/GRACE POLICY MISSING.**

## 5. Joint G6/G7 decision and failure model

G6 and G7 must remain separately reportable, but final Authorization eligibility requires both to pass along with all technical and binding gates.

| Condition | Required disposition |
|---|---|
| Digest valid, no trusted signature/issuer evidence | Not authenticated; G6 BLOCKED |
| Signature valid, signer role/scope unproven | Not authorized; G6 BLOCKED |
| Issuer/credential revocation source unavailable | Fail closed; no authorization-valid result |
| Identity/role valid, Authorization scope mismatch | Reject Authorization |
| Expiry schema or semantics undefined | G7 BLOCKED; do not infer expiry |
| Clock source unavailable or untrusted | G7 BLOCKED; do not use host clock fallback |
| Decision instant falls outside approved validity interval | Reject Authorization |
| Within any proposed grace but grace not owner-approved | Reject/fail closed |
| G6 passes but G7 fails, or vice versa | Overall Authorization remains non-authorizing |
| Technical Preflight is BLOCKED/INDETERMINATE/MISMATCH | Authorization cannot waive it |

No single score, majority, owner display name or signature can override a failed technical gate.

## 6. Implementation boundary and prohibited assumptions

Until both Gates are approved:

- Phase A may perform only explicitly defined structural parsing and artifact digest/reference checks.
- Phase A must not claim authenticated identity, valid signature, approver authority, unexpired status or authorization validity.
- No trust store, key registry, issuer allowlist, certificate parser, signature verifier, revocation client or clock integration is authorized by this review.
- No expiry field, expiry duration, clock source, skew or grace value may be invented.
- A timestamp supplied by the caller is only an input value unless the approved clock-evidence policy validates its provenance.
- A structurally valid APPROVE_EXACT_SCOPE artifact remains non-authorizing until G6, G7 and all prerequisite technical/binding gates pass.
- No Recovery Runner, restore, migration, database access or operational action is authorized.

## 7. Decision register

| Gate | Required owner evidence/decision | Required artifact |
|---|---|---|
| G6 | Identity namespace, issuer and trust-root ownership | Approved identity/trust profile |
| G6 | Signature/attestation format and exact signed-byte contract | Versioned cryptographic profile and test vectors |
| G6 | Role/scope mapping and revocation authority/freshness | Authorization and revocation policy |
| G6 | Key lifecycle and historical verification | Key lifecycle/rotation/compromise policy |
| G7 | Mandatory expiry decision and exact schema | Approved Authorization schema supplement |
| G7 | Trusted clock authority and evidence | Clock-source profile |
| G7 | Skew, uncertainty, grace and boundary rules | Versioned expiry/time policy |
| G6 + G7 | Stable diagnostics and integration order | Verifier decision-state contract |

This document does not make any of these decisions on behalf of the owner.

## 8. Final disposition and change boundary

- **G6: BLOCKED — TRUSTED ISSUER/IDENTITY, CRYPTOGRAPHIC PROFILE AND REVOCATION EVIDENCE MISSING.**
- **G7: BLOCKED — EXPIRY FIELD SEMANTICS, TRUSTED CLOCK AUTHORITY AND SKEW/GRACE POLICY MISSING.**
- DB-DES-044 is a consolidated evidence review and closure contract, not an executable trust or time registry.
- No identity scheme, issuer, trust root, signature algorithm, attestation format, revocation service, clock authority, expiry duration, skew window or grace period was selected or approved.
- No code, executable schema, test, fixture, verifier, signature service, clock adapter, Recovery Runner, migration, ORM, schema, history, data or database was changed.
- No tests, scripts, application or commands were run; no operational database was opened or inspected.
- Stage 7, reply.md and zErrors.md remain untouched.
- No task was registered or closed; Database dashboard and weighted progress remain unchanged.

## 9. Approval history

| Version | Date | Change | Approval |
|---|---|---|---|
| 1.0.0-draft | 2026-12-10 | Consolidated G6/G7 Authorization trust and expiry evidence review | Not approved |



---

### Absorbed: DB_DES_045_COMPOSITE_DIGEST_AND_RESOURCE_LIMITS_EVIDENCE_REVIEW_V1.md

# DB-DES-045 — Composite Digest Domains and Validator Resource Limits: Evidence Review V1

**Date:** 2026-12-10  
**Scope:** DB-DES-039 Decision Gates G8 and G9  
**Review type:** Consolidated source-contract and evidence review  
**Status:** G8 BLOCKED; G9 BLOCKED  
**Authority:** Evidence review only. This document does not approve a digest extension, test vectors, validator profile, or implementation policy.

## 1. Executive result

G8 and G9 were reviewed together because both are prerequisites to a deterministic, bounded Milestone A artifact validator. They remain independent decision gates.

- **G8 — BLOCKED:** DB-DES-039 §5.5 proposes three composite digest inputs and three domain prefixes, but DB-DES-035 §3.3 defines only the three artifact-envelope prefixes. DB-DES-039 §14.11 explicitly requires owner approval of the composite prefixes and exact JCS inputs. The required independent canonical-byte/digest vectors do not exist in the reviewed sources.
- **G9 — BLOCKED:** DB-DES-038 §4 requires documented limits in a versioned validator profile and boundary tests. DB-DES-039 §9 says source artifacts do not define numeric byte-size, nesting-depth, item-count, or CPU limits. No approved profile, numeric bounds, deterministic CPU-budget semantics, or boundary vectors were found.

No prefix, digest vector, resource bound, parser profile, or validator implementation is approved by this review. No source requirement is silently promoted into an owner-approved numeric policy.

## 2. Source evidence reviewed

1. DB-DES-035 §3.2–§3.3: RFC 8785/JCS-based canonical JSON; array order is preserved unless a source-defined set-like sorting rule applies; SHA-256 domain separation is specified for the three artifact types; digest formula is `SHA256(UTF8(domain_prefix) || canonical_payload_bytes)`; top-level `integrity` is excluded from an artifact's own digest.
2. DB-DES-038 §4, §6, §9 and §14.5: deterministic parsing; explicit documented size/depth/item-count limits; versioned validator-profile constants; limits must not be caller-overridable by artifact content; boundary tests required; source documents do not set numeric values.
3. DB-DES-038 §14.6: complete source-contract closure requires independent JCS vectors for all three artifact types and explicit binding/digest semantics.
4. DB-DES-039 §5.5: proposed operation, postcondition and restore-plan composite digests.
5. DB-DES-039 §9: three independent JCS conformance vectors are required; byte size, nesting depth, array counts and CPU limits are not specified by source schema.
6. DB-DES-039 §14.11: G8 requires approval of the three composite prefixes and exact JCS input; G9 requires byte/depth/item/CPU limits as a versioned validator policy.
7. DB-DES-039 §14.12 and Amendments 1–7: the schema supplement remains a proposal; unresolved gates are not closed by structural elaboration alone.

## 3. G8 — Composite digest domains

### 3.1 What is explicitly specified

DB-DES-039 §5.5 proposes the following semantic inputs:

| Digest | Proposed input | Ordering |
|---|---|---|
| `operation_set_sha256` | Full operation step objects from Manifest | Original ordered sequence |
| `postcondition_set_sha256` | Full postcondition objects from Manifest | Original ordered sequence |
| `restore_plan_sha256` | Complete `backup_restore` object from Manifest | Object canonicalized under JCS |

The same section proposes these literal domain prefixes, each ending with one LF byte:

- `ANALYZER-RECOVERY-OPERATIONS-V1\n`
- `ANALYZER-RECOVERY-POSTCONDITIONS-V1\n`
- `ANALYZER-RECOVERY-RESTORE-PLAN-V1\n`

The proposed operation and postcondition ID arrays preserve the corresponding Manifest order. These digests are structural bindings only; they do not establish that an operation is safe or that a restore plan is correct.

### 3.2 What remains unapproved or unproven

- DB-DES-035 §3.3 defines domain prefixes for Manifest, Preflight Report and Authorization envelopes; it does **not** define the three composite prefixes above.
- DB-DES-039 §14.11 labels the composite prefixes and exact JCS input as a decision gate requiring approval.
- No independently cross-checked test vectors were found containing the exact input object/array, canonical UTF-8 bytes, prefix bytes and expected SHA-256.
- The reviewed sources do not provide a reproducible independent vector-generation record proving that two independent JCS implementations produce the same bytes and digest for each composite domain.
- The distinction between the full ordered array/object described in §5.5 and any wrapper/envelope representation must be locked by the approved vectors. No wrapper or alternate projection may be inferred.
- Existing envelope digest rules must remain unchanged. Composite digest prefixes must not be substituted for artifact-envelope prefixes.

### 3.3 G8 closure evidence required

1. Explicit owner approval of all three exact prefixes, including the terminal LF byte.
2. Explicit approval that the JCS input is exactly the complete ordered operation array, complete ordered postcondition array, and complete `backup_restore` object, respectively, with no wrapper, projection, omitted member or sorting beyond source-defined semantics.
3. Three independent vectors, one per composite domain, each recording:
   - exact logical input;
   - exact JCS UTF-8 canonical bytes (or a lossless hex representation);
   - exact prefix bytes;
   - expected lowercase SHA-256;
   - independent cross-check evidence from a second conforming implementation.
4. Positive and negative binding vectors covering order change, item addition/removal, content mutation, wrong prefix and stale digest.
5. A versioning rule for any future prefix, input-shape or canonicalization change.

**G8 status: BLOCKED — composite domain approval and independent canonical-byte/digest vectors missing.**

## 4. G9 — Validator resource limits

### 4.1 Requirements already present

- Limits belong to a versioned validator implementation profile, not to artifact-supplied fields.
- Artifact content cannot raise, disable or override limits.
- Every limit needs explicit boundary tests.
- Parsing and validation must remain deterministic and side-effect-free.
- Full payloads and secrets must not be emitted in exceptions or logs.

### 4.2 Missing policy dimensions

The sources identify these dimensions but do not assign approved values or complete measurement semantics:

| Dimension | Required policy decision |
|---|---|
| Input bytes | Maximum accepted bytes per artifact and whether limits apply per artifact or to the aggregate input bundle |
| Nesting depth | Exact depth-counting convention and maximum |
| Item count | Whether count covers JSON values, object members, array elements, or a defined aggregate; exact maximum |
| CPU/resource budget | Deterministic work-budget definition or an explicitly scoped external execution-time guard; what is measured and what failure code is returned |
| Aggregate handling | Whether multiple artifacts share one aggregate budget in addition to per-artifact limits |
| Failure behavior | Stable check ID/diagnostic for each exceeded limit; no partial result mislabeled VALID |
| Profile lifecycle | Immutable profile ID/version, supported schema compatibility, and change/versioning rules |

String length, numeric token length, and aggregate object-member count should be explicitly considered in the policy decision. This review does not add them as mandatory schema constraints without owner approval.

A wall-clock timeout inside the deterministic core would introduce a time dependency inconsistent with DB-DES-038 §3. Any CPU policy must therefore state whether it is a deterministic work counter in the core or a separately enforced outer execution guard. The reviewed documents do not choose between these models.

### 4.3 G9 closure evidence required

1. Owner-approved, versioned validator profile with exact numeric limits and measurement semantics for every selected dimension.
2. Explicit per-artifact and aggregate-budget behavior.
3. Stable diagnostic/check IDs and fail-closed behavior for each exceeded bound.
4. Boundary vectors at limit−1, limit, and limit+1 where meaningful, including deeply nested and broad JSON structures.
5. Tests proving artifact-supplied values cannot change the profile or bypass limits.
6. Tests for multiple-artifact aggregate exhaustion, if aggregate budgeting is approved.
7. Evidence that the selected CPU/resource mechanism preserves the deterministic core contract.
8. Profile version compatibility and change-control rules.

**G9 status: BLOCKED — approved numeric resource policy, measurement semantics and boundary evidence missing.**

## 5. Independence and sequencing

- G8 and G9 are independent. Approval of digest prefixes does not approve resource limits, and a validator profile does not approve digest semantics.
- G8 can be closed only with exact approved composite domains and independent vectors.
- G9 can be closed only with an approved versioned policy and boundary evidence.
- Neither gate authorizes database access, SQLite inspection, Recovery execution, or any later Milestone.
- A validator must not report full structural validity for an artifact whose required digest or resource-limit check is unsupported or unverified.

## 6. Change boundary

This review changed no code, JSON Schema, test, fixture, validator, canonicalizer, profile, migration, ORM, database schema, history, data, or operational database. No tests, scripts, application, lint, benchmark, or command were run. No Git operation was run. Stage 7, `reply.md`, and `zErrors.md` were not changed.

## 7. Closure checklist

| Gate | Status | Missing evidence |
|---|---|---|
| G8 | BLOCKED | Owner approval of three composite prefixes and exact JCS input; three independent vectors and mutation/order negative vectors |
| G9 | BLOCKED | Owner-approved versioned numeric limits, measurement semantics, deterministic CPU policy, stable diagnostics and boundary tests |

This document is an evidence review and closure checklist only. It is not an implementation approval or a source of numeric policy values.



---

### Absorbed: DB_DES_046_SQLITE_CAPABILITY_SUPPORT_MATRIX_EVIDENCE_REVIEW_V1.md

# DB-DES-046 — SQLite Capability Support Matrix Evidence Review

**Status:** EVIDENCE REVIEW ONLY — G10 BLOCKED  
**Date:** 2026-12-10  
**Scope:** SQLite runtime capability requirements for the Recovery Verifier object taxonomy defined by DB-DES-039 §14.2–§14.4.  
**Sources:** DB-DES-036, DB-DES-037, DB-DES-038, DB-DES-039, DB-AUD-010, `requirements.txt`, `src/core/database.py`, and `src/migrations/runner.py`.  
**Out of scope:** Runtime probing, opening any database, verifier implementation, backup/restore, migration, schema/data changes, and operational Recovery.

---

## 1. Executive finding

**G10: BLOCKED — NO APPROVED SQLITE CAPABILITY PROFILE OR PINNED TARGET RUNTIME EVIDENCE.**

The source documents establish that object inventory depends on more than a SQLite version string. In particular:

- `PRAGMA table_xinfo` is required to observe generated/hidden columns that `table_info` omits.
- `PRAGMA table_list` is required by the current taxonomy to distinguish ordinary tables, views, virtual tables, and shadow tables. SQLite documents its introduction in 3.37.0.
- `PRAGMA index_xinfo` is required for key/auxiliary index metadata; raw `sqlite_schema.sql` remains necessary for expression and partial-index definitions.
- The verifier must record runtime version/build identity and relevant compile options, then probe actual behavior. A version string alone is not sufficient evidence.
- Missing required capability must not be silently replaced by a weaker PRAGMA or an inferred empty result.

The repository does not pin a SQLite runtime version or define an approved minimum/maximum support range. The previously recorded SQLite 3.45.3 value is owner-reported historical runtime evidence in DB-AUD-010, not a current independently verified verifier-build identity. No database was opened for this review.

## 2. Evidence inventory

| Evidence | Observation | What it proves | Limitation |
|---|---|---|---|
| DB-DES-037 §3 | Identifies `table_xinfo`, `table_list`, `index_list`, `index_xinfo`, and `foreign_key_list` compatibility concerns | Required introspection surface and fail-closed intent | Does not approve a project support range |
| DB-DES-037 §8 | Explicitly leaves the verifier's exact SQLite support range unresolved | G10 is an outstanding decision | No capability profile or runtime matrix |
| DB-DES-039 §14.2–§14.4 | Requires virtual/shadow taxonomy, table-list evidence where available, full column/index metadata, and raw DDL retention | Object taxonomy and evidence fields | No approved runtime/build profile |
| DB-DES-039 §14.11 | Defines G10 as SQLite capability support and missing-feature behavior | Gate scope | No closure evidence |
| DB-AUD-010 §1, §9 | Records SQLite 3.45.3 as owner-supplied runtime observation | A historical reported runtime value | Not independently verified here; does not establish the verifier's runtime |
| `requirements.txt` | Lists SQLAlchemy and pytest without versions; no SQLite runtime pin is present | Python dependencies are not fully pinned in this file | Does not identify the Python distribution or linked SQLite library |
| `src/core/database.py` | Creates a SQLAlchemy engine using the standard SQLite URL and no explicit SQLite runtime pin | Application uses SQLite through its Python/SQLAlchemy stack | Does not identify the linked SQLite version/build |
| `src/migrations/runner.py` | Imports Python `sqlite3` and uses SQLAlchemy connections | Source-level dependency on the Python SQLite stack | Does not prove the Recovery Verifier's future runtime/build |

No source evidence found in this review establishes a current verifier binary, SQLite source ID, compile-option set, or a supported deployment matrix.

## 3. Capability matrix

The following is an evidence/decision matrix, not an approved support policy.

| Capability ID | Required evidence / probe | Why it matters | Missing/unsupported behavior |
|---|---|---|---|
| SQLITE-IDENTITY-01 | `sqlite_version()`, `sqlite_source_id()`, Python sqlite module/runtime identity where applicable | Identifies the actual library/build used by the connection | BLOCKED; never infer from package or OS version |
| SQLITE-BUILD-02 | Raw `PRAGMA compile_options` output, preserving absence/errors | Build options can alter available behavior | Record unknown; do not claim an unobserved option |
| SQLITE-SCHEMA-03 | Read-only query of `sqlite_schema` (or compatibility name only if explicitly qualified) retaining raw SQL and all supported object rows | Base catalog evidence for tables/indexes/triggers/views/virtual declarations | Incomplete catalog read => BLOCKED/INDETERMINATE |
| SQLITE-TABLE-XINFO-04 | Execute `PRAGMA table_xinfo` against each supported table/view; validate expected result columns and row semantics | Includes generated and hidden columns omitted by `table_info` | No silent fallback to `table_info`; capture incomplete and no EXACT_MATCH |
| SQLITE-TABLE-LIST-05 | Execute `PRAGMA table_list`; validate type values and required output columns | Distinguishes table/view/virtual/shadow and exposes STRICT/WITHOUT ROWID metadata | Without it, virtual/shadow classification is not complete; INDETERMINATE and no EXACT_MATCH |
| SQLITE-INDEX-LIST-06 | Execute `PRAGMA index_list`; validate uniqueness, origin and partial-index metadata | Finds index inventory and partial status | Missing/unknown columns => index inventory incomplete |
| SQLITE-INDEX-XINFO-07 | Execute `PRAGMA index_xinfo`; validate sequence, cid, name, desc, collation and key fields | Captures key versus auxiliary terms and expression/rowid markers | No downgrade to `index_info`; incomplete index fingerprint |
| SQLITE-FOREIGN-KEY-08 | Execute `PRAGMA foreign_key_list` for every relevant table and retain id/seq ordering | Captures FK grouping, columns and actions | Missing/ambiguous rows => FK inventory incomplete |
| SQLITE-INTEGRITY-09 | Execute only the versioned allowlisted `integrity_check` and `foreign_key_check` checks | Independent integrity evidence | Unsupported/error/unknown result is not PASS |
| SQLITE-READONLY-10 | Verify read-only open semantics, source isolation and no read-write fallback; record WAL/SHM set evidence separately | Prevents mutation and false snapshot assumptions | Any fallback or unclassified sidecar state => BLOCKED |
| SQLITE-PRAGMA-11 | Fixed, versioned allowlist; validate result shape, not merely absence of SQL error | Unknown PRAGMAs can be silently ignored; some PRAGMAs mutate state | Unrecognized or unexpected output => capability failure |
| SQLITE-MODULE-12 | Do not load extensions; record virtual module declarations and trusted registration evidence separately | Module callbacks can have side effects | Untrusted module => catalog-only evidence; no virtual-table data query or EXACT_MATCH |

### Version facts established by SQLite documentation

- `PRAGMA table_xinfo` was added in SQLite 3.26.0 (2018-12-01).
- `PRAGMA table_list` first appeared in SQLite 3.37.0 (2021-11-27).
- `PRAGMA index_xinfo` exposes both key and auxiliary index columns; the current reviewed documentation does not establish a minimum version in the cited material. The implementation must probe it rather than invent a threshold.
- SQLite documents that `table_list` may gain additional output columns in future versions. A verifier should validate required columns and tolerate/record additive columns only under a versioned compatibility rule; exact column-count equality is not a safe forward-compatibility test.

## 4. Version-cohort implications (not an approved support policy)

| Runtime cohort | Evidence-based implication | Verifier outcome under current taxonomy |
|---|---|---|
| Earlier than 3.26.0 | `table_xinfo` unavailable | Cannot produce complete column inventory; no EXACT_MATCH |
| 3.26.0 through 3.36.x | `table_xinfo` available; `table_list` not yet available | Cannot reliably classify virtual/shadow tables through the required table-list capability; INDETERMINATE unless a separately approved alternative evidence path is defined |
| 3.37.0 and later | Both `table_xinfo` and `table_list` are available by version history | Candidate baseline only; still requires live behavior probes, build identity, expected result-shape validation, parser/module/backup gates, and the other independent gates |

The 3.37.0 cohort is a technically defensible candidate for a future minimum version if full virtual/shadow taxonomy is mandatory. It is **not approved here**. A support policy may instead define older runtimes as diagnostic-only, but must not allow them to produce EXACT_MATCH where required evidence is absent.

## 5. Required capability-probe semantics

A future versioned capability profile must define, for every capability:

1. Stable `capability_id` and profile version.
2. Exact probe statement from a fixed internal allowlist; no artifact-supplied SQL.
3. Required output column names and types, including the treatment of additive future columns.
4. Expected success, empty-result, unsupported-PRAGMA, and malformed-output distinctions.
5. Required scope (connection, database schema, table, index, or build).
6. Whether absence is fatal, diagnostic-only, or permitted only for a specifically declared object-free case.
7. Stable diagnostic code and resulting phase status.
8. Synthetic fixture vectors for supported and unsupported capability cases.

A PRAGMA that returns no rows is not automatically proof that the feature is supported and the database contains no matching objects. The verifier must distinguish successful execution with valid result shape from an unsupported PRAGMA that SQLite silently ignores.

## 6. Read-only and WAL constraints remain independent

The capability profile does not close G5. A successful `mode=ro` open is not proof that no sidecar is created or that a WAL snapshot is consistent. The profile must not enable `immutable=1` as a generic fallback. Backup method, WAL/SHM roles, snapshot consistency and restore qualification remain governed by the independent G5 registry.

Similarly, a successful `table_list` probe does not establish virtual-module trust (G3), parser completeness (G4), lineage correctness (G1), or data-invariant coverage (G2).

## 7. G10 closure criteria

G10 can be reconsidered only after all of the following exist:

1. Owner-approved minimum/maximum SQLite runtime support policy, with explicit diagnostic-only versus EXACT_MATCH eligibility.
2. Versioned capability profile covering all capabilities in §3, including exact probe/result schemas and stable failure semantics.
3. Explicit policy for SQLite builds with missing or altered compile options; no compile option may be assumed without evidence.
4. Runtime provenance for the actual verifier build: SQLite version, source ID, Python/driver identity where relevant, compile options and build fingerprint.
5. Positive and negative synthetic vectors for each required PRAGMA, including unsupported/ignored PRAGMA, missing output column, unexpected/additive output column, empty catalog, generated/hidden columns, virtual/shadow classification and index auxiliary/expression cases.
6. Evidence that unsupported capabilities never degrade into a complete-looking inventory or EXACT_MATCH.
7. Cross-version test evidence for every approved support cohort, executed by the owner/authorized environment and recorded with exact runtime identity.

Until then, no minimum version, compile-option allowlist, capability profile, or supported build is approved.

## 8. Decision and project impact

- **G10: BLOCKED — APPROVED SUPPORT RANGE, VERSIONED CAPABILITY PROFILE AND CURRENT RUNTIME/BUILD PROVENANCE MISSING.**
- The owner-reported SQLite 3.45.3 observation remains historical context only; it does not close G10.
- The current repo dependency declarations do not pin SQLite or Python runtime versions.
- No fallback to `table_info`, `index_info`, inferred empty results, or version-string-only acceptance is approved.
- G10 remains independent of G1–G9. Passing G10 would not close any other gate.

## 9. Change and safety record

- This document is an evidence review and closure checklist only.
- No source code, validator, capability profile, schema, test, fixture, migration, ORM, database, history, or data was changed.
- No Python command, test, script, application, SQLite connection, or database operation was run.
- No operational database was opened or inspected.
- Stage 7, `reply.md`, and `zErrors.md` were not changed.
- No Database Task was closed and no Dashboard percentage was changed by this evidence review.

## 10. References

- SQLite PRAGMA documentation: https://www.sqlite.org/pragma.html
- SQLite 3.26.0 release history: https://www.sqlite.org/changes.html
- DB-DES-037 §3, §8; DB-DES-039 §14.2–§14.4 and §14.11.



---

### Absorbed: DB_DES_047_RECOVERY_GATES_G1_G10_CONSOLIDATED_READINESS_REVIEW_V1.md

# DB-DES-047 — Recovery Gates G1–G10 Consolidated Readiness Review

**Status:** CONSOLIDATED EVIDENCE REVIEW — NO EXECUTION MILESTONE READY  
**Date:** 2026-12-10  
**Scope:** Cross-gate readiness synthesis for DB-DES-034 through DB-DES-046.  
**Authority:** Evidence consolidation only. No gate approval, implementation authorization, Recovery authorization, or operational decision is granted.

---

## 1. Executive disposition

**Overall disposition: NOT READY for snapshot verification, final Authorization acceptance, or operational Recovery. Full Milestone A V1 implementation is also not yet contract-complete.**

The ten decision gates have now been reviewed individually. All ten remain open/blocked at the evidence or approval level, although their blockers belong to different phases and must not be conflated.

- **Artifact-only validation (Milestone A): NOT CONTRACT-COMPLETE.** DB-DES-038 Amendment 1 and DB-DES-039 Amendments 1–2 identify remaining schema/implementation dependencies. In particular, complete support requires closed nested schemas, approved canonical digest vectors, the composite digest decision where those bindings are validated, and a versioned resource-limit policy with boundary evidence. G8 and G9 remain blocked.
- **Read-only snapshot verification (Phase B): NOT READY.** Lineage, data-invariant, virtual-module, parser, backup/WAL, and SQLite capability evidence are incomplete (G1–G5 and G10).
- **Final Authorization acceptance: NOT READY.** Trusted identity/signature/issuer/revocation and trusted-time/expiry policy are not established (G6–G7); composite scope binding approval is also outstanding (G8).
- **Operational Recovery: PROHIBITED / NOT AUTHORIZED.** No evidence review in this package grants execution authority. A successful artifact validator or snapshot match would not independently authorize Recovery.

This review deliberately does not label all ten gates as prerequisites to Milestone A. G1–G5 and G10 principally gate snapshot interpretation and matching; G6–G7 gate final authorization trust and temporal eligibility; G8–G9 affect complete artifact/binding validation and bounded validator behavior.

## 2. Consolidated gate matrix

| Gate | Topic | Evidence review | Current disposition | Principal missing evidence |
|---|---|---|---|---|
| G1 | Lineage Registry | DB-DES-040 | **BLOCKED overall** | CLEAN has design/source lineage evidence but still requires exact snapshot/Manifest matching and approval; LEGACY_V9 v1–v8 prefix evidence is absent; adopted baseline is not an automatic upgrade lineage |
| G2 | Data Invariant Query Registry | DB-DES-041 | **BLOCKED** | No approved query_id/version registry, fixed implementation, read-only proof, parameter/result schema, comparator, or expected-result semantics |
| G3 | Virtual Module Trust Registry | DB-DES-042 | **BLOCKED** | No trusted module allowlist, implementation/build identity, registration provenance, safe-read profile, or shadow ownership evidence |
| G4 | Canonical Parser Profiles | DB-DES-043 | **BLOCKED** | No version/build-pinned parser, SQLite grammar coverage matrix, semantic canonicalization profile, or independent vectors |
| G5 | Backup/WAL Registry | DB-DES-043 | **BLOCKED** | No approved versioned backup method, MAIN_DB/WAL/SHM role policy, consistency evidence, or restore qualification |
| G6 | Authorization Trust | DB-DES-044 | **BLOCKED** | No approved identity namespace, issuer/trust root, signature/attestation profile, role/scope mapping, revocation source, or key lifecycle |
| G7 | Expiry/Trusted Time | DB-DES-044 | **BLOCKED** | No approved mandatory expiry policy, trusted clock authority/evidence, uncertainty/skew policy, or grace/boundary decision |
| G8 | Composite Digest Domains | DB-DES-045 | **BLOCKED** | No owner approval of three composite prefixes/exact JCS inputs and no independent canonical-byte/SHA-256 vectors or mutation/order vectors |
| G9 | Validator Resource Limits | DB-DES-045 | **BLOCKED** | No approved versioned numeric byte/depth/item/CPU policy, measurement semantics, aggregate budget, stable diagnostics, or boundary tests |
| G10 | SQLite Capability Support | DB-DES-046 | **BLOCKED** | No approved support range, versioned capability profile/probes, current runtime/build provenance, compile-option policy, or cross-version fixtures |

### Gate independence

1. Closing one gate does not close another.
2. G4 parser support does not establish G10 runtime capability; a capable SQLite runtime does not prove parser grammar coverage.
3. G5 backup consistency is not established by G10 PRAGMA support or by a successful read-only open.
4. G3 module trust is not established by G10 classification capability; `table_list` can classify an object but cannot authenticate its module implementation or safe-read behavior.
5. G1 lineage matching does not establish G2 business-data invariants; neither is replaced by SQLite integrity/FK checks.
6. G6 identity/signature trust and G7 trusted-time eligibility are separate authorization conditions.
7. G8 scope digest approval does not approve G6 identity trust or G7 time policy; G9 resource bounds do not prove semantic correctness.

## 3. Readiness by execution phase

### 3.1 Milestone A — Artifact-only validation

**Disposition: NOT CONTRACT-COMPLETE; no implementation should be represented as full V1 support yet.**

Milestone A does not open SQLite and therefore does not directly require G1–G5 or G10 to run its core parser. It does, however, require complete artifact schemas and deterministic, bounded validation.

Outstanding requirements:

- DB-DES-038 Amendment 1 identifies unresolved nested schema and Authorization field/binding details. DB-DES-039 has materially elaborated the schema, but its own amendments retain unresolved areas and require unsupported components to fail closed.
- DB-DES-039 §9 requires independent JCS conformance vectors for Manifest, Report and Authorization envelopes. The reviewed evidence set does not contain the approved canonical bytes/prefix/expected-digest vector package.
- G8 remains blocked for composite operation, postcondition and restore-plan digest domains and their exact JCS inputs. Full validation of those bindings cannot silently adopt the proposed prefixes as approved policy.
- G9 remains blocked: no approved numeric resource limits or complete measurement semantics exist. A deterministic core cannot silently introduce wall-clock timeout behavior.
- The Milestone A boundary remains artifact-only: no filesystem discovery, SQLite connection, backup access, clock read, network call, or Recovery dispatch.

A narrower partial parser may be technically possible only if explicitly scoped and reported as incomplete/unsupported; it must not return full `VALID` for artifacts containing unresolved components. DB-DES-038 §14.2–§14.6 and DB-DES-039 Amendment 1 prohibit filling gaps by implementation guess.

### 3.2 Phase B — Read-only snapshot verification

**Disposition: NOT READY.**

The following independent evidence is missing:

- G1: complete lineage evidence and exact match inputs, especially historical LEGACY_V9 v1–v8 evidence.
- G2: real data-invariant query registry and read-only proofs.
- G3: trusted virtual-module identity and safe-read profiles.
- G4: parser implementation identity and grammar coverage.
- G5: approved snapshot/backup method, WAL/SHM policy and consistency/restore evidence.
- G10: approved SQLite runtime support range and live capability profile/probe results.

Until these are resolved, Phase B cannot safely claim complete inventory, trusted data checks, semantic schema equivalence, or a consistent snapshot. Unsupported capabilities or constructs must produce BLOCKED/INDETERMINATE as specified; no fallback may create a complete-looking inventory.

### 3.3 Final Authorization acceptance

**Disposition: NOT READY.**

- G6 prevents authenticating the approver, issuer, signature/attestation, role/scope authority and revocation state.
- G7 prevents a trusted temporal eligibility decision; an explicit UTC reference instant alone is deterministic input, not proof of trusted time.
- G8 prevents approval of the composite scope digests used to bind ordered operations, postconditions and restore plan.
- Authorization structure/digest validation must remain distinct from identity authentication, approval validity and execution authority.

No artifact may be described as approved, authenticated, unexpired, or execution-capable on the basis of the current evidence.

### 3.4 Operational Recovery

**Disposition: NOT AUTHORIZED.**

No gate review, schema supplement, source commit, test result, artifact digest, or hypothetical EXACT_MATCH grants permission to modify, restore, migrate, or otherwise operate on a project database. Any future Recovery requires all applicable technical gates, an independently trusted authorization process, a separately approved execution plan, and a distinct explicit owner authorization.

## 4. Cross-gate dependency map

| Workstream | Required gates | Readiness consequence |
|---|---|---|
| Artifact envelope parsing and digest verification | Complete DB-DES-035/039 schema; approved envelope JCS vectors; G9 | Full Milestone A blocked |
| Authorization composite scope binding | G8 plus complete schema; G6/G7 for final acceptance | No final scope-valid authorization |
| Snapshot source qualification | G5; G10; source identity and hash evidence | No eligible Phase B snapshot |
| SQLite object inventory | G10; G4 for semantic parsing; G3 for virtual-table data access | No complete semantic inventory/EXACT_MATCH |
| Migration lineage matching | G1 | No accepted lineage where evidence is incomplete |
| Business data invariant evaluation | G2 | No claim of complete data-check coverage |
| Final authorization decision | G6 + G7 + technical/preflight gates + G8 bindings | No authenticated/temporally eligible approval |
| Bounded deterministic validator | G9 plus approved schemas and digest rules | No full V1 validator acceptance |

This is a dependency summary, not a new ordering rule that allows one gate to waive another.

## 5. Minimum closure sequence

The following sequence minimizes rework while preserving gate independence:

1. **Close the artifact contract package:** reconcile the remaining DB-DES-038/039 schema gaps; obtain the three envelope JCS vectors; decide G8 prefixes/input vectors; approve G9 numeric limits and deterministic resource semantics.
2. **Approve the snapshot interpretation package:** establish G10 runtime/capability profile, G4 parser profile, and G5 backup/WAL method. These profiles must be mutually compatible and version-pinned.
3. **Complete trust/data registries:** provide G1 legacy evidence and matching artifacts; register G2 data queries; establish G3 module identity and safe-read evidence.
4. **Complete authorization trust/time:** approve G6 identity/signature/revocation infrastructure and G7 trusted-time/expiry policy.
5. **Only then propose implementation tasks by milestone:** each task must have an explicit source contract, scope boundary, fixtures, acceptance evidence, and separate owner authorization. No operational Recovery is implied.

Steps may be prepared in parallel where there is no dependency or file conflict, but no gate is auto-closed by another.

## 6. Decision register

| Decision | Result |
|---|---|
| Are all G1–G10 gates closed? | **No — all remain open/blocked** |
| Is full Milestone A V1 implementation contract-complete? | **No** |
| Is Phase B read-only snapshot verification ready? | **No** |
| Is final Authorization acceptance ready? | **No** |
| Is operational Recovery authorized? | **No** |
| Can a partial implementation claim full `VALID` or `EXACT_MATCH` despite unsupported evidence? | **No** |
| Does this review change Database Task status or Dashboard percentage? | **No** |

## 7. Change and safety record

- This document consolidates existing evidence reviews DB-DES-040 through DB-DES-046 and source contracts DB-DES-034 through DB-DES-039.
- No gate was closed, no registry was promoted to executable/approved status, and no implementation task was marked DONE.
- No source code, validator, schema, test, fixture, migration, ORM, database, history, or data was changed.
- No tests, scripts, commands, application launches, SQLite connections, or database operations were run.
- No operational database was opened or inspected.
- Stage 7, `reply.md`, and `zErrors.md` were not changed.
- Database Dashboard remains unchanged: 11 DONE / 26 PARTIAL / 0 OPEN; weighted progress 65%; Task 033 remains 6/8 (75%).

## 8. Evidence references

- DB-DES-040 — Recovery Lineage Registry V1.
- DB-DES-041 — Data Invariant Query Registry V1.
- DB-DES-042 — Virtual Module Trust Registry V1.
- DB-DES-043 — Canonical Parser Profiles and Backup/WAL Registry Evidence Review.
- DB-DES-044 — Authorization Trust and Expiry Policy Evidence Review.
- DB-DES-045 — Composite Digest Domains and Validator Resource Limits Evidence Review.
- DB-DES-046 — SQLite Capability Support Matrix Evidence Review.
- DB-DES-038 — Milestone A Recovery Artifact Validator Implementation Contract.
- DB-DES-039 — V1 Recovery Artifact Schema Supplement, Amendments 1–9.


## Addendum — Phase B applicability check for existing audit script (2026-12-21)

DB-DES-057 reviewed `src/scripts/audit_historical_v9_recovery_candidate.py`. It is pinned to old staging paths, fixed hashes, a historical-v9 ledger only through v13, fixed object sets and a specific 505-row raw-fact expectation. It is not a generic schema inventory and is not applicable to the owner's current historical-v9 v28 backup. Do not run it against the current operational DB or backup, and do not edit its constants to force a pass. A separate versioned Phase B inventory requires independent Task/authorization and must follow DB-DES-034/036/037 snapshot/WAL/capability/read-only constraints. Phase B remains NOT READY.


## Addendum — synthetic-only schema inventory task proposal (2026-12-21)

DB-DES-058 proposes a separately registered, synthetic-fixture-only implementation task for a prototype SQLite schema/catalog inventory engine. It explicitly excludes all project DBs/backups/snapshots/WAL/SHM, filesystem discovery outside test-owned fixtures, data-invariant execution, virtual-table content reads, production Phase B acceptance, and Recovery. It proposes capability probes, catalog/table/index/FK metadata, separate integrity/FK checks, fixture-only stability tests, deterministic prototype reports and fail-closed behavior.

This is proposal only: no formal Task identity was assigned, Task Checklist/Master Packet status was not changed, no implementation authorization was granted, and no code/tests/fixtures were created. G1–G10 blockers remain independent; Phase B remains NOT READY.


## Addendum — Task 039 registration and synthetic-only implementation start (2026-12-21)

Following owner delegation of technical decisions, Task 039 / DB-IMPL-004 was registered as PARTIAL in Master Packet §9.338 and Task Checklist. DB-DES-059 defines the bounded contract. The initial Python API, no-input disposable-fixture CLI and synthetic regression module are present. The API now enforces connection identity before inventory: only in-memory or private temp-namespace fixtures are accepted; attached databases and arbitrary file paths are BLOCKED before query_only is changed. CI is still pending at this addendum. This work does not close any G1–G10 gate or make Phase B ready; operational DB/backup/snapshot/WAL/SHM access and Recovery remain excluded.

## Addendum — Task 039 synthetic prototype closure (2026-12-21)

Task 039 / DB-IMPL-004 is DONE (8/8) strictly for the synthetic SQLite Schema Inventory prototype. Dedicated CI run 50685265790 on commit 2f12786b8debfa022d732399467db84c4bf9d5f9 reports **14 passed, 13 warnings in 0.11s** for the focused module. The same run's full repository suite is not green (43 failed, 2747 passed, 45 errors); failures are outside Task 039's test module and are not classified as pre-existing without a parent baseline. This closure does not change any G1–G10 gate, Phase B readiness or Recovery authorization. No project database or backup was accessed.

## Addendum — latest CI re-verification of Tasks 039/040 (2026-12-21)

Run 50687060482 on commit b765d051758af3d4782fe04a0e47805ddb6e3542 passed the Task 039 focused module (14 passed in 0.10s), Task 040 focused modules (163 passed in 19.25s), and the full repository suite (2835 passed in 65.72s, zero warnings/failures/errors). This does not change G1–G10 evidence classification or Phase B readiness; both Tasks remain closed only within their documented synthetic-prototype and test-fixture scopes.



---

### Absorbed: DB_DES_048_MILESTONE_A_DECISION_PACKET_G8_G9_SCHEMA_CLOSURE_V1.md

# DB-DES-048 — Milestone A Decision Packet: G8, G9 and Schema Closure

**Date:** 2026-12-10  
**Status:** TECHNICAL DECISION RECORDED — OWNER-DELEGATED TECHNICAL AUTHORITY; IMPLEMENTATION TASK REGISTERED  
**Authority:** Technical recommendation and decision worksheet; no approval, implementation authorization, or Recovery authorization.  
**Parent documents:** DB-DES-035, DB-DES-038, DB-DES-039, DB-DES-045, DB-DES-047.  
**Scope:** Prepare a coherent, reviewable decision package for completing the artifact-only Milestone A contract. G1–G7 and G10 remain separate gates and are not closed by this packet.

---

## 1. Executive recommendation

Adopt the following direction, subject to explicit owner approval:

1. **G8:** adopt the three composite domain prefixes and exact JCS input shapes already proposed in DB-DES-039 §5.5. Do not add wrappers, projections, field omissions, or sorting. Preserve all existing envelope digest rules unchanged.
2. **G9:** adopt a versioned, non-artifact-controlled validator resource profile with deterministic structural limits in the core. Keep wall-clock/process termination outside the deterministic core as an execution-safety guard; timeout must never produce VALID.
3. **Schema closure:** treat DB-DES-039 Amendments 1–10 as the cumulative schema proposal, but do not claim the schema is frozen until the reconciliation checklist in §5 is accepted and the remaining external registries are explicitly classified as runtime semantic gates rather than missing JSON structure.
4. **Milestone A boundary:** validate syntax, closed-world structure, canonical envelope digests, and only explicitly specified structural references. Do not authenticate approvers, decide trusted expiry, query SQLite, inspect backup sets, run invariant SQL, load modules, or dispatch operations.

**Current disposition remains:** G8 BLOCKED; G9 BLOCKED; Milestone A NOT CONTRACT-COMPLETE. This packet proposes decisions; it does not make them.

## 2. G8 decision — composite digest domains

### 2.1 Exact proposal for approval

Approve the following three literal UTF-8 prefixes, each including exactly one terminal LF byte:

| Field | Exact prefix |
|---|---|
| `operation_set_sha256` | `ANALYZER-RECOVERY-OPERATIONS-V1\n` |
| `postcondition_set_sha256` | `ANALYZER-RECOVERY-POSTCONDITIONS-V1\n` |
| `restore_plan_sha256` | `ANALYZER-RECOVERY-RESTORE-PLAN-V1\n` |

Approve these exact JCS input values:

- `operation_set_sha256`: the complete ordered `recovery_scope.operations` array from Manifest, including every field of every step.
- `postcondition_set_sha256`: the complete ordered Manifest `postconditions` array, including every field of every item.
- `restore_plan_sha256`: the complete Manifest `backup_restore` object, including `restore_plan_id` and every other defined member.

For each digest:

`SHA-256(UTF8(prefix) || RFC8785_JCS(input))`

No wrapper object, envelope, projection, field exclusion, reordering, or normalization is permitted. Array order remains semantically significant. The existing three artifact-envelope digest prefixes, digest scope, and self-integrity exclusion remain unchanged.

### 2.2 Binding rules

- `operation_ids[]` must equal the operation IDs extracted from the Manifest operation array in the same order.
- `postcondition_ids[]` must equal the IDs extracted from the Manifest postcondition array in the same order.
- Authorization digest fields must equal recomputation from the exact source objects above.
- Any addition, deletion, mutation, or reordering changes the digest and invalidates the binding.
- These digests prove structural binding only. They do not prove that operations are safe, approved, authorized, or executable.

### 2.3 Vector package required after approval

Produce three positive independent vectors (one per digest domain). Each vector must contain:

1. Exact logical input represented without loss.
2. Exact JCS UTF-8 canonical bytes, preferably both readable UTF-8 and lowercase hex.
3. Exact prefix bytes in UTF-8 and hex, visibly showing terminal `0a`.
4. Expected lowercase SHA-256.
5. Generator name/version and reproducible invocation for implementation A.
6. Independent reproduction by a second conforming JCS implementation, including canonical-byte equality and digest equality.

Negative vectors must cover at least:

- changed operation content;
- operation order change;
- added/removed operation;
- changed postcondition content/order;
- changed restore-plan member;
- wrong/missing prefix or missing terminal LF;
- stale digest and cross-Manifest binding.

Do not fabricate expected digests in documentation. Generate them only after the input-shape decision is approved and both independent implementations are available.

### 2.4 Owner decision

**Recommendation:** APPROVE the three prefixes and the exact full-object/full-array inputs above without modification.

If any prefix byte or input shape is changed, assign a new composite-digest profile version and regenerate all vectors. Do not silently revise V1.

## 3. G9 decision — deterministic validator resource profile

### 3.1 Design principles

- Limits are constants in an immutable validator profile; artifact content and caller input cannot raise or disable them.
- Apply both per-artifact limits and an aggregate limit across the complete validation bundle.
- Count semantics must be explicit and tested at limit−1, limit, and limit+1.
- Resource exhaustion must fail closed and must never produce overall VALID.
- The deterministic core must not read wall-clock time, process environment, filesystem, or external services.
- A deployment supervisor may impose a wall-clock/process limit outside the core. If it terminates validation, the caller receives an execution-interrupted outcome, never a fabricated ARTIFACT_INVALID or VALID result.

### 3.2 Proposed initial profile values — owner approval required

The following values are engineering recommendations for a first bounded implementation, not values mandated by DB-DES-035/036/038/039 and not approved policy.

| Dimension | Proposed V1 value | Exact measurement |
|---|---:|---|
| Maximum input bytes per artifact | 16 MiB | Raw byte length before UTF-8 decoding |
| Maximum aggregate input bytes | 32 MiB | Sum of all supplied artifact byte payloads |
| Maximum canonical output bytes per artifact | 20 MiB | UTF-8 byte length emitted by the approved JCS implementation |
| Maximum JSON nesting depth | 64 | Root JSON value has depth 1; each child container/value increments one level |
| Maximum total JSON value nodes per artifact | 250,000 | Count every object, array, string, integer, boolean, and null exactly once |
| Maximum aggregate JSON value nodes | 500,000 | Sum across all supplied artifacts |
| Maximum array items per array | 100,000 | Number of direct elements in one array |
| Maximum aggregate array items per artifact | 200,000 | Sum of direct array elements across all arrays |
| Maximum object members per object | 100,000 | Number of direct key/value pairs in one object |
| Maximum aggregate object members per artifact | 200,000 | Sum of direct object members across all objects |
| Maximum UTF-8 bytes per string | 1 MiB | Decoded string re-encoded as UTF-8; object keys count as strings |
| Numeric values | Safe integer only | Existing source rule; reject floats/exponent forms and values outside the safe integer range |

All MiB values mean 1,048,576 bytes. Limits are inclusive: a value exactly at the maximum is accepted by that limit; maximum+1 is rejected.

### 3.3 CPU and execution-time policy

**Recommendation:** do not place a wall-clock timeout inside the deterministic validator core.

Instead:

1. The core enforces the structural work envelope in §3.2 and performs no clock reads.
2. The hosting process/service may impose a configurable hard execution deadline and memory ceiling outside the core.
3. The supervisor deadline is deployment configuration, not a V1 artifact field and not part of the deterministic validation result.
4. Supervisor termination must be distinguishable from completed validation; no partial output may be promoted to VALID.
5. Record the configured supervisor policy and observed termination reason in operational telemetry outside the signed artifact payload.

The proposed structural limits bound parser/canonicalizer input size, depth, and collection cardinality. If the owner requires a deterministic CPU work-unit counter in addition, its exact algorithm, counting points, and profile version must be specified before implementation; do not invent a counter whose value depends on parser internals or platform timing.

### 3.4 Stable diagnostic IDs proposed

| Check ID | Trigger |
|---|---|
| `LIMIT_ARTIFACT_BYTES` | One artifact exceeds raw byte limit |
| `LIMIT_BUNDLE_BYTES` | Aggregate input bytes exceed bundle limit |
| `LIMIT_CANONICAL_BYTES` | Canonical UTF-8 output exceeds per-artifact limit |
| `LIMIT_JSON_DEPTH` | Nesting depth exceeds maximum |
| `LIMIT_JSON_NODES` | Total JSON value nodes exceed per-artifact or aggregate maximum |
| `LIMIT_ARRAY_ITEMS` | One array exceeds direct-item maximum |
| `LIMIT_ARRAY_ITEMS_TOTAL` | Aggregate array items exceed per-artifact maximum |
| `LIMIT_OBJECT_MEMBERS` | One object exceeds direct-member maximum |
| `LIMIT_OBJECT_MEMBERS_TOTAL` | Aggregate object members exceed per-artifact maximum |
| `LIMIT_STRING_BYTES` | One decoded string/key exceeds UTF-8 byte maximum |
| `EXECUTION_GUARD_TERMINATED` | External supervisor terminates execution; not a core validation result |

A diagnostic must identify the check and artifact index/type only when safely known. Never include full payloads, secrets, or unbounded attacker-controlled strings.

### 3.5 Owner decisions

- Approve or revise each numeric value in §3.2.
- Approve the root-depth and node-count conventions.
- Approve per-artifact plus aggregate limits.
- Approve external supervisor guard as the CPU/time safety mechanism, or require a deterministic work-unit algorithm as an additional core limit.
- Approve stable diagnostic IDs and the rule that resource exhaustion cannot return VALID.

## 4. Schema closure — current proposal reconciliation

DB-DES-039 Amendments 1–2 materially elaborate the original schema, and Amendments 3–9 add registry/gate evidence. The following reconciliation should be used before declaring the Milestone A schema frozen.

| Area | Current source | Milestone A structural treatment | Remaining external dependency |
|---|---|---|---|
| Common envelope / producer / integrity | DB-DES-039 §2 | Closed-world typed validation; digest per DB-DES-035 | Approved JCS vectors |
| Manifest object taxonomy and typed values | DB-DES-039 Amendment 2 §§14.1–14.5 | Validate exact structure; no module load or SQL execution | G1 lineage values, G3 module trust, G4 parser semantics, G10 capabilities |
| Data invariants | Amendment 2 §14.6 | Validate reference shape only; reject unsupported registry references | G2 executable query registry and read-only proof |
| Report object/data results | Amendment 2 §14.7 | Closed-world result shape and exact cross-reference checks | G2/G3/G4/G5/G10 evidence for semantic result production |
| History raw/parsed rows | Amendment 2 §14.8 | Preserve raw row order/duplicates; validate typed representation | G1 lineage evidence and actual snapshot observation |
| Raw capture / backup set | Amendment 2 §14.9 | Validate descriptors and digests structurally when supplied | G5 method/consistency registry; G10 runtime profile |
| Cross-artifact bindings | Amendment 2 §14.10 and DB-DES-039 §5.5 | Structural binding only after G8 approval and vectors | G8 |
| Authorization fields | DB-DES-039 §§5–6 | Structural parsing/digest only; no authenticated/authorized outcome | G6 trust and G7 trusted time/expiry |
| Validator bounds | DB-DES-038 §4; DB-DES-039 §9 | Apply immutable profile and boundary tests | G9 approval and test evidence |

### 4.1 Explicit schema reconciliation checks

Before schema freeze, verify and document each of the following:

1. Amendment 2 overrides earlier incompatible definitions, including object taxonomy, typed constraint details, variance typing, report result schemas, history raw/parsed representation, raw-capture descriptor, backup-set digest, and Authorization binding semantics.
2. The Manifest `backup_restore` object contains the exact required `restore_plan_id` referenced by Authorization.
3. Authorization backup binding uses `backup_set_id` and `backup_set_manifest_sha256`, not the ambiguous former `backup_sha256`.
4. `artifact_sha256`, `manifest_sha256`, and `report_sha256` consistently mean the envelope `integrity.digest`, not raw file bytes or pretty-printed file hashes.
5. `expires_at_utc` and §5.6 remain a proposal until G7 is approved. Milestone A may parse the exact field if the schema is accepted, but it must not claim trusted expiry or final authorization.
6. `UNSUPPORTED_SCHEMA_COMPONENT` must never be silently mapped to full VALID. The exact overall result behavior must remain consistent with DB-DES-038 and DB-DES-039 §8.
7. No set-like sorting may be applied beyond the exact arrays and sort keys in DB-DES-039 §7.
8. Raw SQL and raw capture remain evidence, not executable input; no SQL, module, path, command, or expression is evaluated by Milestone A.

### 4.2 Registry absence is not a JSON-schema gap

The absence of G1–G7/G10 registries does not justify inventing placeholder registry entries. Where Milestone A can validate structure independently, it may do so; it must not claim semantic support for an unknown lineage, query, module, parser, backup method, identity scheme, clock policy, or SQLite capability profile.

If a complete artifact requires a registry-dependent semantic assertion that is unavailable, return the documented unsupported/incomplete outcome and do not claim full V1 support. Empty `data_invariants` is not evidence that business invariants passed.

## 5. Approval checklist and downstream evidence

### 5.1 Owner approval record

The owner decision must explicitly record:

- G8: exact three prefixes, terminal LF byte, exact JCS input shapes, order preservation, and versioning rule.
- G9: all numeric values, count conventions, per-artifact/aggregate behavior, diagnostic IDs, and CPU/external-guard model.
- Schema: acceptance of DB-DES-039 Amendment 2 as the structural precedence source, with §4.1 reconciliation completed.
- Authorization: explicit acknowledgement that Milestone A validates structure only; G6/G7 remain independent and no execution authority is created.

Approval must be recorded as an owner decision in the authoritative design/master record. This packet itself is not that approval.

### 5.2 Required technical evidence after approval

1. Three envelope JCS vectors (Manifest, Report, Authorization), independently cross-checked.
2. Three composite G8 vectors, independently cross-checked.
3. Positive/negative G8 mutation and order vectors.
4. G9 boundary vectors for every accepted limit at maximum−1, maximum, and maximum+1 where meaningful.
5. Tests proving artifact content cannot change resource limits.
6. Aggregate bundle exhaustion tests.
7. Tests proving unsupported schema/registry components cannot return full VALID.
8. A schema reconciliation report with exact source section references and no unresolved contradictory field definitions.

### 5.3 Proposed work package after approval

Only after explicit approval should a separately registered implementation task be created for Milestone A. It should include, as one coherent package:

- closed-world schema definitions for all three artifacts;
- strict UTF-8/JSON parser and duplicate-key rejection;
- one approved JCS implementation and envelope/composite digest verification;
- immutable versioned resource profile;
- cross-artifact structural binding;
- V01–V14 traceability plus all applicable negative and boundary cases;
- implementation note and user-run test command.

No SQLite, filesystem discovery, backup access, clock read, network, migration, ORM, database write, Runner, or Recovery dispatch is part of that task.

## 6. Decision status

| Item | Recommendation | Current status |
|---|---|---|
| G8 prefixes and exact inputs | Approve DB-DES-039 §5.5 verbatim | OWNER DECISION REQUIRED |
| G8 independent vectors | Generate after input approval using two conforming implementations | NOT GENERATED |
| G9 structural limits | Adopt proposed profile §3.2 or owner-revised values | OWNER DECISION REQUIRED |
| G9 CPU/time model | Deterministic core bounds + external supervisor guard | OWNER DECISION REQUIRED |
| Schema precedence | Accept Amendment 2 and complete §4.1 reconciliation | NOT FROZEN |
| Milestone A implementation | Register only after approval | NOT AUTHORIZED |
| Phase B / Recovery | Remain independently gated | NOT AUTHORIZED |

## 7. Safety and change record

- This is a decision packet and technical recommendation only.
- No decision is represented as owner-approved.
- No source code, JSON Schema, validator, canonicalizer, profile, test, fixture, migration, ORM, database, history, or data was changed.
- No tests, scripts, commands, application launches, SQLite connections, or database operations were run.
- No operational database was opened or inspected.
- G1–G10 statuses and Database Dashboard are unchanged.
- Stage 7, `reply.md`, and `zErrors.md` were not changed.

## 8. References

- DB-DES-035 — Recovery Artifact Serialization and Schema V1.
- DB-DES-038 — Milestone A Recovery Artifact Validator Implementation Contract, especially §§3–10 and Amendment 1.
- DB-DES-039 — Recovery Artifact V1 Schema Supplement, especially §§2–10, Amendments 1–2, §14.11, and Amendments 3–9.
- DB-DES-045 — Composite Digest Domains and Resource Limits Evidence Review.
- DB-DES-047 — Recovery Gates G1–G10 Consolidated Readiness Review.


## 9. Recorded technical decision — 2026-12-11

The project owner stated in the active project conversation: **“تصمیم های فنی به عهده خودت است”** (technical decisions are delegated to the assistant). G8 and G9 are technical contract decisions. Acting under that explicit delegation, the technical authority adopts the recommendations in this packet without modification. This is recorded as a delegated technical decision, not misrepresented as a direct owner-authored approval.

### G8 — adopted V1 composite digest contract

- Adopt the three exact UTF-8 prefixes in §2.1, each with exactly one terminal LF byte:
  - `ANALYZER-RECOVERY-OPERATIONS-V1\n`
  - `ANALYZER-RECOVERY-POSTCONDITIONS-V1\n`
  - `ANALYZER-RECOVERY-RESTORE-PLAN-V1\n`
- Adopt the exact complete ordered source values in §2.1: Manifest `recovery_scope.operations`, Manifest `postconditions`, and the complete Manifest `backup_restore` object.
- Apply RFC 8785 JCS to each exact source value; no wrapper, projection, omission, normalization, or reordering.
- Preserve all DB-DES-035 envelope digest rules unchanged.
- G8 contract decision is recorded; independent positive and negative vectors remain required implementation evidence and are not claimed complete.

### G9 — adopted V1 resource profile

Adopt every proposed value and measurement convention in §3.2 unchanged:
- 16 MiB per-artifact raw input; 32 MiB aggregate raw input.
- 20 MiB per-artifact canonical output.
- JSON depth 64 (root depth 1).
- 250,000 JSON value nodes per artifact; 500,000 aggregate.
- 100,000 direct items per array; 200,000 aggregate array items per artifact.
- 100,000 direct members per object; 200,000 aggregate object members per artifact.
- 1 MiB maximum UTF-8 bytes per decoded string/key.
- Safe integers only; reject floating point/exponent forms and values outside the safe integer range.
- MiB = 1,048,576 bytes; limits inclusive; enforce per-artifact and aggregate bounds.
- Adopt all stable diagnostic IDs in §3.4.
- Keep the deterministic core free of wall-clock, process environment, filesystem, and external-service reads. Use an external supervisor deadline and memory ceiling; interruption is an execution-interrupted outcome, never VALID or fabricated ARTIFACT_INVALID.

### Schema and scope decision

- Accept DB-DES-039 Amendment 2 as structural precedence. The eight reconciliation checks in §4.1 were technically completed in DB-DES-049 / Master Packet §9.199; this closes the reconciliation work item, not every external semantic gate.
- Milestone A is limited to Artifact-only syntax, closed-world structure, canonical envelope/composite digest verification, and explicitly specified structural cross-artifact references.
- No SQLite access, snapshot/backup inspection, filesystem discovery, SQL execution, module loading, clock/trusted-time decision, approver authentication, ORM, migration, database write, Runner, operation dispatch, Phase B, or Recovery is authorized.
- G1–G7 and G10 remain independent and unchanged. In particular, G6/G7 authorization trust/expiry are not inferred from structural validation.

### Implementation authorization

This decision authorizes creation and execution of the separately registered **Task 038 / DB-IMPL-002**, restricted to the Artifact-only validator contract above and synthetic fixtures. It does not authorize Phase B, Operational Recovery, or any operation against a user database or backup.




---

### Absorbed: DB_DES_049_RECOVERY_ARTIFACT_SCHEMA_RECONCILIATION_V1.md

# DB-DES-049 — Recovery Artifact V1 Schema Reconciliation

**Date:** 2026-12-10  
**Status:** TECHNICAL RECONCILIATION COMPLETE — OWNER APPROVAL AND INDEPENDENT GATES REMAIN OPEN  
**Authority:** Reconciliation evidence only. This report does not approve the schema, authorize implementation, close G1–G10, or authorize Recovery.  
**Scope:** Complete the field/structure reconciliation checklist in DB-DES-048 §4.1 against DB-DES-035, DB-DES-038 (including Amendment 1), and DB-DES-039 Amendment 2 and subsequent gate amendments.

---

## 1. Executive result

The eight checks in DB-DES-048 §4.1 have been reconciled against the current source documents. **No unresolved contradictory field definition was found inside the current proposed V1 structure after applying DB-DES-039 Amendment 2 as the later schema supplement.** The earlier DB-DES-038 Amendment 1 blockers are resolved at the design-definition level where Amendment 2 now supplies exact structures.

This is not schema approval or freeze:

- DB-DES-039 remains DESIGN ONLY and requires explicit owner approval.
- G1–G10 remain independent gates; no registry or runtime capability is created by schema text.
- G8 composite digest prefixes/input shapes and G9 numeric resource limits remain owner decisions.
- G7 expiry semantics remain a proposal and cannot be treated as trusted-time policy.
- Milestone A remains NOT AUTHORIZED until owner approval and a separately registered implementation task.

**Disposition:** DB-DES-048 §4.1 technical reconciliation checklist — COMPLETE; schema — READY FOR OWNER REVIEW, NOT FROZEN.

## 2. Source precedence and interpretation

The following precedence is necessary to read the documents without reviving superseded gaps:

1. **DB-DES-035** remains the base V1 serialization contract: common envelope concepts, artifact types, RFC 8785/JCS, envelope digest scope/prefixes, baseline payload concepts, and the requirement that Authorization bind to exact artifacts/scope.
2. **DB-DES-038** governs the Milestone A implementation boundary: caller-supplied in-memory bytes/text, deterministic side-effect-free validation, no filesystem/SQLite/network/clock/operation execution, strict parsing, and only VALID / ARTIFACT_INVALID overall results. Its Amendment 1 explicitly required a separately approved supplement to close nested schema gaps.
3. **DB-DES-039 Amendment 2 (§14)** is the later detailed structural supplement. It explicitly says it takes precedence over earlier sections and Amendment 1 for the structures it completes. It defines typed JSON values, SQLite object taxonomy, constraints, variance, report results, history raw/parsed rows, raw capture, backup-set structure, and updated cross-artifact bindings.
4. **DB-DES-039 Amendments 3–10** add independent evidence/decision-gate findings. They do not override the structural definitions in Amendment 2 and do not create runtime registries.
5. **DB-DES-048** is a decision packet containing recommendations only. Its proposals are not owner-approved policy.

A later evidence amendment that records a gate as BLOCKED does not erase the schema shape; it means semantic use of that shape remains unsupported until the corresponding registry, capability, evidence, or owner decision exists.

## 3. DB-DES-048 §4.1 checklist — exact outcomes

| # | Reconciliation item | Final structural source / resolution | Remaining limitation |
|---|---|---|---|
| 1 | Amendment 2 precedence for taxonomy, constraints, variance, report results, history, raw capture, backup set, Authorization | **Resolved.** DB-DES-039 §14.1–§14.10 supersedes earlier conflicting/incomplete descriptions for these structures. | DB-DES-039 still requires owner approval; G1–G7/G10 semantics remain separate. |
| 2 | backup_restore.restore_plan_id | **Resolved.** Required member of the full Manifest backup_restore object under DB-DES-039 §14.10; included in the complete restore-plan digest input proposal in §5.5. | Composite digest remains G8 pending approval and vectors. |
| 3 | Authorization backup binding | **Resolved.** Use backup_set_id and backup_set_manifest_sha256, binding to the Report snapshot backup set defined in §14.9. The former ambiguous backup_sha256 binding is superseded and must not be emitted as the Authorization binding. | G5 consistency/method evidence and G10 capability evidence remain missing. |
| 4 | Meaning of artifact_sha256, manifest_sha256, report_sha256 | **Resolved.** These names refer to the corresponding envelope integrity.digest, not pretty-printed file bytes, raw file bytes, or an independent payload hash (§14.10.1). | Envelope digest still requires the DB-DES-035 domain prefix and complete-envelope-without-top-level-integrity JCS rule. |
| 5 | expires_at_utc and §5.6 | **Structurally defined as a proposal:** required, non-null RFC 3339 UTC Z field in Authorization (§5.1); §5.6 proposes now_utc < expires_at_utc and approved_at_utc < expires_at_utc, with explicit reference instant only. | G7 is BLOCKED. Do not implement trusted expiry, assert final authorization, or treat the proposed expiry rule as approved policy until owner approval and trusted-time evidence. |
| 6 | UNSUPPORTED_SCHEMA_COMPONENT and overall result | **Resolved for Milestone A.** Keep UNSUPPORTED_SCHEMA_COMPONENT as a per-check diagnostic; overall result remains ARTIFACT_INVALID when a required component cannot be validated. No third overall status and no partial result may be promoted to VALID (§8 and §14.12). | A structurally valid Authorization is still unauthenticated and non-authorizing. |
| 7 | Set-like sorting and array order | **Resolved.** Apply only the explicit set-like sort keys in DB-DES-039 §7. Preserve all other semantic array order. For history, preserve raw query-result order and either use the defined deterministic query ordering or explicitly record ordering_deterministic=false (§14.8); never sort/deduplicate after capture. | Parser/query/runtime semantics still depend on G1–G5/G10. |
| 8 | Raw SQL and raw capture | **Resolved.** Raw SQL/capture is evidence data, never executable input. raw_capture is the typed descriptor in §14.9, not raw SQLite file bytes. No SQL, module, path, shell command, or expression is executed by Milestone A. | G4 parser profiles, G3 module trust, G5 capture/backup method registry and G10 capability profile remain blocked. |

## 4. Consolidated V1 structural contract

### 4.1 Common envelope

DB-DES-039 §2.1–§2.4 supplies the closed-world seven-key envelope:

- artifact_type
- schema_version
- artifact_id
- created_at_utc
- producer
- payload
- integrity

The exact producer and integrity member names/types are defined in §§2.2–2.3. Envelope digest scope remains the complete envelope excluding only the top-level integrity member, prefixed by the artifact-specific DB-DES-035 §3.3 domain prefix. The envelope prefix and digest rule are not replaced by G8 composite digests.

### 4.2 Manifest

The structural source is DB-DES-039 §§3.1–3.9 as completed by Amendment 2 §§14.1–14.10. Important exact rules:

- Typed values are null, boolean, safe integer, string, array, or object; floating-point/exponent notation and duplicate keys are forbidden.
- SQLite inventory types are table, index, trigger, view, sequence, virtual_table, and shadow_table.
- Table constraints, index terms, trigger/view raw SQL, variance entries and field paths have typed contracts; ordered terms are not re-sorted.
- data_invariants[] references versioned query IDs/statements, not free SQL. Until G2 registry entries exist, no placeholder queries may be introduced and the array must not be interpreted as passed invariants.
- recovery_scope.operations[] and postcondition arrays retain declared order.
- backup_restore includes required immutable restore_plan_id.
- Raw capture is a typed JSON evidence descriptor; it is not a copy of the SQLite database file.

### 4.3 Preflight Report

The structural source is DB-DES-039 §§4.1–4.9 and Amendment 2 §§14.7–14.9:

- Snapshot includes its own identity and MAIN_DB before/after hashes.
- Snapshot backup-set identity is separately represented by backup_set_id, members and set_manifest_sha256; MAIN_DB before/after hashes are not substitutes for the set digest.
- Report inventory, fingerprint, object results, invariant results, integrity rows, limitations, recommendation and Authorization reference have explicit shapes.
- History has separate raw_rows[] and parsed_rows[]; duplicates and malformed values remain represented in raw rows and are never silently removed.
- EXACT_MATCH is prohibited when capture/fingerprint is incomplete or required checks are unsupported/not run.

### 4.4 Authorization

The structural source is DB-DES-039 §§5.1–5.6 and Amendment 2 §14.10:

- expires_at_utc is required by the current proposal, but G7 approval/trusted-time semantics remain blocked.
- Snapshot binding uses backup-set identity and set-manifest digest, not legacy backup_sha256.
- Manifest/Report hashes refer to envelope integrity.digest.
- Authorization contains exact Manifest/Report/snapshot, operation, postcondition and restore-plan bindings.
- The three composite digest domains remain G8 proposals, not hard-coded approved V1 rules.
- Parsing, structural binding and digest checks do not authenticate identity or grant authority to execute.

## 5. Remaining gate dependencies — not schema gaps

| Gate | Structural fields now defined? | What remains unavailable |
|---|---|---|
| G1 Lineage | Yes, lineage field and evidence references are represented. | Approved lineage registry and required historical prefix evidence. |
| G2 Data invariants | Yes, typed query references and result structure. | Immutable query registry, parameter/result schemas and read-only proof. |
| G3 Virtual modules | Yes, module identity/trust-reference structure. | Trusted module implementation identity and safe-read profile. |
| G4 Canonical parser | Yes, typed object/constraint/DDL representation. | Versioned parser profile, grammar coverage and independent evidence. |
| G5 Backup/WAL | Yes, backup-set members and evidence references. | Approved backup method, WAL/SHM role policy, consistency and restore evidence. |
| G6 Authorization trust | Yes, identity/evidence reference structure. | Trusted issuer, identity/signature profile, revocation and key lifecycle. |
| G7 Expiry/trusted time | Proposed field and semantics exist. | Owner approval, clock authority, skew/grace and trusted-time evidence. |
| G8 Composite digest | Exact proposal exists in DB-DES-039 §5.5. | Owner approval and independent positive/negative vectors. |
| G9 Resource limits | Policy dimensions and diagnostics are proposed. | Owner-approved versioned numeric limits, measurement conventions and boundary evidence. |
| G10 SQLite support | Required capability-related fields are represented. | Approved support range, capability profile and current runtime/build provenance. |

The absence of these registries is not a reason to add placeholder entries. Structural validation may establish that a reference is well-formed; it cannot establish that the referenced semantic capability is supported.

## 6. Implementation boundary after reconciliation

If and when the owner approves DB-DES-039 and the applicable G8/G9 decisions, a Milestone A implementation may:

- parse caller-supplied bytes/text;
- validate strict UTF-8/JSON, duplicate keys, integer policy and closed-world structure;
- verify the three envelope digests using the unchanged DB-DES-035 rule;
- verify only approved and fully specified composite bindings;
- return VALID only when every required structural component is supported and verified; otherwise return ARTIFACT_INVALID with stable per-check diagnostics.

It still may not connect to SQLite, inspect a path, read a clock, execute SQL, load modules, inspect backups, authenticate an approver, or dispatch Recovery.

## 7. Decision and status

- DB-DES-048 §4.1 reconciliation: **COMPLETE as a technical document review**.
- DB-DES-039 schema: **NOT APPROVED / NOT FROZEN**.
- G8: **BLOCKED — owner decision and vectors required**.
- G9: **BLOCKED — owner decision and boundary evidence required**.
- G1–G7 and G10: unchanged and independently gated.
- Milestone A implementation: **NOT AUTHORIZED**.
- Phase B and Operational Recovery: **NOT AUTHORIZED**.

No Task or Gate is closed by this report. Database Dashboard and Task 033 progress remain unchanged.

## 8. Evidence and execution record

Sources directly compared:

- DB-DES-035 — §§2–7, especially §§3.1–3.3, 4.1–4.5, 5.1–5.4, 6–7.
- DB-DES-038 — §§2–11, §13, and Amendment 1 §§14.1–14.6.
- DB-DES-039 — §§2–9, Amendment 1 §13, Amendment 2 §§14.1–14.12, and Amendments 3–10.
- DB-DES-048 — §§4–6.

Changes in this task:

- Created this reconciliation report.
- Appended a summary record to the Database Master Working Packet.
- No source code, executable JSON Schema, validator, canonicalizer, registry, test, fixture, migration, ORM, database, history or data was changed.
- No tests, scripts, local commands, SQLite connections, database operations, application launches, or Git commands were run.
- Stage 7, reply.md, and zErrors.md were not changed.



## Absorbed source reports — Task 038 Amendment 2 (historical evidence)

The complete clause-to-code, read-bridge, scope and test traceability reports below are consolidated verbatim. Task 038 DONE is limited to its accepted artifact-only validator scope; these documents do not approve Phase B, semantic registries or operational recovery.


---

### Absorbed: DB_IMPL_002_AMENDMENT_2_CLAUSE_TO_CODE_MATRIX_V1.md

# DB-IMPL-002 — DB-DES-039 Amendment 2 Clause-to-Code Matrix V1

**Date:** 2026-12-12  
**Status:** Non-authoritative evidence matrix; current owner verification recorded 2026-12-12 (204 passed)  
**Authority:** Database Master Packet is the sole authority for Task 038 criterion status.  
**Scope:** Amendment 2 §§14.1–14.10 structural contract mapping for Task 038 / DB-IMPL-002. This matrix does not claim G1–G7/G10 registry closure, semantic SQLite verification, authorization, or Recovery.

## 1. Clause-to-code mapping

| Amendment 2 clause | Implementation location | Regression evidence | Disposition / boundary |
|---|---|---|---|
| §14.1 typed JSON algebra | `_typed_value`; strict parser and G9 limits | `test_history_raw_rows_reject_non_json_typed_float`; parser tests for duplicate keys, float/exponent/non-finite values, UTF-8/BOM | Structural typed-value algebra implemented. Values remain opaque; never executed as SQL, path, or expression. |
| §14.2 seven-object taxonomy | `_validate_manifest`; `_validate_canonical_definition` branches for table/index/trigger/view/sequence/virtual_table/shadow_table | `test_simple_canonical_object_definitions_have_closed_world_shapes`; `test_index_canonical_definition_preserves_raw_catalog_term_metadata`; `test_virtual_table_module_identity_must_match_declared_module`; attachment regressions | Closed-world structural shapes implemented. G3/G10 trust/capability semantics remain unsupported and fail closed. |
| §14.3 table constraints | table branch in `_validate_canonical_definition` | `test_table_unique_constraint_columns_must_match_ordered_key_terms`; `test_table_foreign_key_child_columns_must_match_declared_columns_and_pairs`; `test_table_primary_key_ordinals_must_be_contiguous_and_match_constraint`; `test_table_initially_deferred_requires_deferrable_foreign_key` | Structural columns, ordinals, constraint variants, ordered terms, FK actions and cross-references enforced. DDL parsing and PRAGMA/DDL reconciliation remain G4 work, not claimed here. |
| §14.4 index/trigger/view/raw DDL | index/trigger/view branches in `_validate_canonical_definition` | `test_index_terms_reject_cross_class_duplicate_or_reordered_raw_seqno`; `test_index_expression_marker_requires_expression_semantics`; `test_index_partial_flag_and_predicate_presence_must_agree`; `test_index_unknown_origin_is_preserved_without_coercion`; `test_index_rowid_marker_requires_null_name`; parameterized trigger/view shape in `test_simple_canonical_object_definitions_have_closed_world_shapes` | Raw metadata is preserved; unknown index origin is not coerced. Semantic DDL parser profiles remain G4 and fail closed. |
| §14.5 variance schema | `_validate_variances` | `test_manifest_validates_variance_scalar_types_before_g4_registry_gate`; `test_manifest_rejects_variance_field_path_that_is_not_dot_separated_identifiers`; `test_manifest_rejects_variance_value_type_mismatch` | Scalar types, exact field-path grammar, uniqueness and value typing are structural. Versioned field-path allowlist and comparator semantics remain G4; nonempty unsupported variance paths fail closed. |
| §14.6 data-invariant query registry | Manifest data-invariant shape validation and Report data-result schema | `test_report_exact_match_rejects_not_run_data_invariant_result`; `test_report_exact_match_rejects_failed_data_invariant` | Structural references/results are typed. G2 query/parameter/result/read-only registry is not present; unsupported nonempty invariants do not become valid. |
| §14.7 Report result schemas | `_validate_report`: object results, data results, integrity rows, limitations and match-result gates | `test_report_raw_capture_digest_must_match_canonical_json_jcs_bytes`; `test_report_integrity_check_pass_requires_exact_ok_row`; `test_report_integrity_check_fail_requires_non_ok_result_rows`; `test_report_foreign_key_pass_requires_empty_rows`; `test_report_foreign_key_fail_requires_preserved_violation_row`; `test_report_exact_match_requires_every_object_result_to_match`; `test_report_exact_match_rejects_failed_data_invariant`; `test_report_not_checked_object_result_requires_matching_limitation`; `test_report_limitations_are_closed_world_and_unique`; `test_report_explained_variance_requires_matching_variance_evidence` | Closed-world typed results and key cross-field consistency enforced. Semantic object/query execution remains registry-gated. |
| §14.8 history observation | `_validate_history_observation` | `test_history_raw_rows_preserve_duplicate_versions_and_malformed_values`; `test_history_classification_rejects_duplicate_or_malformed_raw_rows`; `test_history_clean_classification_accepts_unique_well_formed_rows`; `test_history_raw_rows_reject_noncontiguous_ordinals_and_bad_projection`; `test_history_raw_rows_verify_canonical_digest_and_row_count`; `test_history_parsed_projection_cannot_omit_a_parseable_raw_row` | Raw rows and duplicates preserved; parsed projection is complete and ordered; duplicate/malformed rows require partial/unknown classification. Actual query ORDER BY behavior is producer/runtime evidence, not proven by artifact validation alone. |
| §14.9 raw capture and backup set | `_validate_report` raw-capture digest checks; `_validate_backup_set` and Report snapshot binding | `test_report_raw_capture_digest_must_match_canonical_json_jcs_bytes`; `test_backup_set_validates_main_db_and_explicit_absent_sidecar`; `test_backup_set_rejects_missing_main_db`; `test_backup_set_rejects_absent_sidecar_with_digest_fields`; `test_backup_set_rejects_role_order_and_manifest_digest_mismatch`; `test_backup_set_rejects_duplicate_roles_and_missing_present_member_digest` | Structural descriptor, role, ordering, presence and digest checks implemented. G5 backup-method and snapshot-consistency evidence registry remains external and fail-closed. |
| §14.10 digest and cross-artifact bindings | envelope digest in `recovery_artifacts.py`; G8 composite digest; Report→Manifest and Authorization→Report/Manifest binding functions | `test_report_manifest_reference_matches_exact_supplied_manifest`; stale/tampered Report→Manifest cases; `test_authorization_structural_bindings_match_supplied_report_and_manifest`; mismatch parameterization; raw-bundle integration tests; G8 vector suite | Approved envelope/G8 structural digest and binding path implemented. Structural binding is not trusted identity, approval, or execution authority. |

## 2. Amendment 2 precedence and fail-closed interpretation

- Payload objects are validated against exact member sets and typed values; unknown members and missing required members are rejected.
- Required components whose independent registry/profile is absent are not accepted by placeholder values. They remain explicitly unsupported (G1–G7/G10 as applicable).
- Structural canonical-definition shape does not imply DDL parsing, semantic equality, module trust, data-invariant execution, backup consistency, trusted approver identity, or expiry validation.
- Successful cross-artifact comparison returns only the structural binding result. It does not return full `VALID`, authorization, or Recovery permission.
- The raw-input bundle entry point is the supported parse-then-bind path. Lower-level mapping functions remain available for internal tests and callers; they do not themselves establish a raw-input boundary.

## 3. Latest structural corrections in Cycle 02

The following corrections were made after the earlier B08 traceability snapshot:

1. History classification now rejects clean/legacy classifications when raw history contains duplicate parsed versions or malformed rows.
2. Report limitations now have a closed-world schema and unique IDs; each `NOT_CHECKED` object result must match a distinct limitation by diagnostic code.
3. `EXACT_MATCH` requires all object results MATCH, all data-invariant/integrity results PASS, and an EXACT baseline. `EXPLAINED_VARIANCE` has a similarly bounded result set.
4. Integrity-check PASS requires exact `["ok"]`; foreign-key PASS requires no rows and FAIL requires at least one preserved violation row.
5. Table primary-key ordinal metadata is cross-checked against the ordered PRIMARY_KEY constraint; invalid FK deferral combinations are rejected.
6. Unknown SQLite index-origin strings are preserved verbatim rather than coerced into known values.

Latest remote blobs at matrix creation:
- `src/preflight/recovery_artifact_schemas_v1.py`: `9d2b331e4ad8a4826950c10767eecf174a7008c6`
- `src/tests/test_recovery_artifact_schemas_v1.py`: `1ec5c33aa11d8486eafc11e43ec1f825d440dde8`

## 4. Owner verification and disposition

The owner reported **204 passed in 19.57s** for the exact focused command below after syncing the current code and test revisions. The assistant did not run tests. This verifies the mapped Parser/Schema/Resource-Boundary regression collection, not the full project or deployment supervisor integration.

Exact owner command:

```powershell
.\.venv\Scripts\python.exe -m pytest -q src\tests\test_recovery_artifact_parser.py src\tests\test_recovery_artifact_schemas_v1.py src\tests\test_recovery_artifact_resource_boundaries_v1.py
```

Following that owner run and the scope review in `DB_IMPL_002_CRITERIA_6_7_SCOPE_REASSESSMENT_V1.md`, criteria 2, 6 and 7 are accepted as DONE under the literal artifact-only Task 038 criteria. Criterion 8 was already DONE under Master Packet §9.219. Master Packet §9.220 is the sole formal authority and records Task 038 as DONE, 8/8. External supervisor deployment, semantic registries, trusted Authorization and Recovery remain outside Task 038 and are not claimed.



---

### Absorbed: DB_IMPL_002_CANONICAL_STAGE5_STAGE6_READ_BRIDGE.md

# DB-IMPL-002 - Opt-in Canonical BANK Read Bridge for Stage 5/6

Review update: 2026-11-29. Status: PARTIAL. The latest owner run in `zErrors.md` reports **370 passed** across six suites. No database or migration was used.

## Delivered contract

`src/forecast/canonical_adapter.py` defines the caller-supplied `CanonicalMetricBinding` and Stage 5 adapter. The Stage 5 mapping must explicitly cover the four source keys consumed by the current service: `REVENUE`, `OPERATING_PROFIT`, `NET_PROFIT`, and `TOTAL_EQUITY`. Every binding declares company scope, metric ID, temporal type, exact unit/currency/scale, and dimension selection; the four monetary inputs must share a compatible unit/currency/scale contract, and YTD facts for a common end date must match the approved company fiscal-start month and share the same Jalali start date. The loader checks active company, fiscal-calendar, and selected BANK metric bindings/approvals before reading. Duration inputs must be YTD and explicitly declare `duration_aggregation="ADDITIVE_YTD"`; no metric is guessed from a label or code. The adapter uses runtime-only YTD quarter derivation, preserves exact integer source values, and attaches report-version/publication references, including both cumulative versions behind a derived quarter. Missing/null facts remain missing at their latest Jalali period; an older quarter is not substituted when a newer report explicitly reports NULL.

`generate_forecast(..., canonical_metric_bindings=...)` is the explicit opt-in. Omitting the argument preserves the existing legacy path. Supplying it selects only the canonical reader; invalid/missing mappings or facts raise stable `CanonicalReadError` codes and never trigger legacy fallback. Nonempty `extra_facts` and a `share_count` override are rejected in this mode to prevent mixed financial sources. Stage 5 requires the approved company fiscal calendar and uses its month to validate YTD identities. The Stage 5 ordinal used internally to preserve Jalali sorting is not a database period ID. Stage 5's existing numeric context conversion occurs only after fact metadata matches the explicit contract; the adapter performs no unit, currency, scale, or Jalali-to-Gregorian conversion. The current canonical schema has no share-history bridge, so weighted shares remain missing in canonical mode; EPS from share-based forecast output may consequently remain unavailable. Stage 4 inputs remain a separate caller-provided boundary.

`src/kpi/canonical_adapter.py` defines the opt-in Stage 6 loader and adapter. Its exact Stage 6 input boundary is `frozenset({'nii', 'nim', 'loan_growth', 'deposit_growth', 'npl'})`. Unsupported keys are rejected with `CANONICAL_STAGE6_INPUT_KEY_UNSUPPORTED` before incomplete-map validation; mappings must then contain exactly those five keys. Bindings declare caller-selected metric IDs, temporal metadata, exact unit/currency/scale, dimensions, and Jalali report-end. Duplicate metric-period assignments, invalid binding metadata, output-period mismatches, and cross-company rows are rejected. The adapter reads `PERIODIC_FINANCIAL` only, requires a BANK company, validates each selected duration fact against the approved company fiscal-start month (including Jalali month-end and YTD duration), preserves integer values, canonical period IDs, and report-version references, and marks absent/null inputs missing rather than zero. It introduces no aliases, unit conversions, inferred identities, or calculated metrics. Existing `KPIEngine` formulas are invoked unchanged, and the caller supplies the runtime KPI output period ID and Jalali end explicitly.

Owner-provided `zErrors.md` results were used to correct fixtures, validation expectations, and the Stage 6 key boundary. Review of `test_stage5_forecast.py` confirms existing production-path coverage for legacy Stage 5 facts, Stage 4 provenance, share history, and no database writes. Review of `test_stage2_kpis.py` confirms existing KPI formula and quality-propagation coverage; neither suite required changes. `load_canonical_financial_facts()` retains its exact report-type filter and existing PIT cutoff/version-quality selection. Neither default Stage 5 nor default Stage 6 behavior was switched.

## Tests and owner validation

Owner previously ran the following focused command on Windows / Python 3.12.9 / pytest 9.1.1:

```powershell
pytest src/tests/test_canonical_stage5_adapter.py src/tests/test_canonical_stage6_adapter.py src/tests/test_canonical_queries.py src/tests/test_canonical_writer.py
```

The earlier four-suite owner run reported **45 passed in 8.86s**. The latest owner run in `zErrors.md` ran all six suites and reports **370 passed**. Its output ends with a truncated duration (`in 7.`), so no runtime is recorded here. This latest run includes the corrected cross-fact YTD test and the broader Stage 5 forecast / Stage 2 KPI compatibility suites.

The six-suite owner run verifies the current adapter/query/writer tests and the broader Stage 5 forecast / Stage 2 KPI compatibility suites. DB-IMPL-002 remains PARTIAL pending review of caller-provided production BANK metric bindings/approvals. Canonical share-count history is also not implemented.

Owner rerun command:

```powershell
pytest src/tests/test_canonical_stage5_adapter.py src/tests/test_canonical_stage6_adapter.py src/tests/test_canonical_queries.py src/tests/test_canonical_writer.py src/tests/test_stage5_forecast.py src/tests/test_stage2_kpis.py
```

## Remaining gates and non-changes

DB-IMPL-002 remains PARTIAL despite the 370/370 owner result, pending review of caller-provided production BANK metric bindings/approvals. The explicit Stage 5/6 read contracts, exact five-key Stage 6 boundary, fail-closed opt-in, PIT/provenance behavior, missing/zero semantics, runtime-only quarter derivation, and unchanged KPI formulas are implemented. No production metric mapping is included. Canonical share-count history is not yet available to Stage 5. No schema, migration, data, workflow, or formula changes were made; `WORKFLOW_RULES.md` and stored data remain untouched.

## Repository caller and production-mapping readiness audit ? 2026-11-29

**Status remains PARTIAL.** Static scan found no in-repository production caller of exported `generate_forecast()` or `calculate_stage6_kpis_from_canonical()`. `src/forecast/__init__.py` exports the Stage 5 function; its service defaults to legacy mode and selects canonical only when a caller supplies `canonical_metric_bindings`. The canonical Stage 6 adapter invokes unchanged `KPIEngine` internally; no UI, CLI, scheduled job, API route or application shell calls the adapter. The public Python API could still have external consumers; this checkout cannot prove otherwise.

| Caller/function | Mode and selection | Mapping supply / workflow status |
|---|---|---|
| External caller -> `src/forecast/service.py::generate_forecast` | Legacy if mapping omitted; canonical if explicit mapping passed. | No production caller or binding supplied in repo. No reachable app workflow found. |
| `generate_forecast` -> `ForecastEngine.generate_forecast` | In-memory calculation after service selects facts and context. | Internal library call; no mode selection inside engine. |
| `src/kpi/canonical_adapter.py::calculate_stage6_kpis_from_canonical` -> `KPIEngine.calculate_all_kpis_for_company` | Canonical adapter performs approvals/PIT read, then invokes existing KPI formulas. | No production caller; no approved bindings. |
| `src/kpi/engine.py::calculate_all_kpis_for_company` / industry KPI methods | Existing caller-fed legacy KPI interface. | Tests and canonical adapter use it; no application shell found. |
| `load_stage5_input`, `load_canonical_financial_facts` | Explicitly called helpers; never self-select canonical mode. | Only internal call from Stage 5 service / Stage 6 adapter. |

### Required mapping readiness

No approved production BANK binding catalog or company-scoped canonical approvals were found in source. BANK catalogue/mapping reports are drafts/proposals; fixtures are synthetic. The prior owner result (370 passed) is regression evidence, not production mapping approval.

| Required key | Evidence and approval state | Exact missing mapping information |
|---|---|---|
| Stage 5 `REVENUE` | Adapter contract/tests only; no production caller. | Approved metric ID and BANK/company/report binding; exact source label, dimensions, unit/currency/scale; YTD identity and explicit additive declaration; fiscal calendar evidence. |
| Stage 5 `OPERATING_PROFIT` | Contract/tests only. | Same explicit metric/source metadata and approvals; no equivalence inferred. |
| Stage 5 `NET_PROFIT` | Contract/tests; service documents attributable-profit ambiguity. | Approved identity plus attributable-profit basis where EPS context requires it, exact dimensions/metadata and approvals. |
| Stage 5 `TOTAL_EQUITY` | Contract/tests only; must be INSTANT. | Approved metric/source identity and exact metadata/dimensions/company/report approvals. |
| Stage 6 `nii` | Exact five-key adapter contract/tests only. | Approved metric ID, explicit Jalali period end, dimensions, temporal semantics and exact unit/currency/scale. |
| Stage 6 `nim` | Contract/tests only; percentage-like input receives no conversion inference. | Approved identity, percentage unit/scale and dimensions, exact period. |
| Stage 6 `loan_growth` | Contract/tests only. | Approved growth definition/identity, unit/scale, dimensions, exact period. |
| Stage 6 `deposit_growth` | Contract/tests only. | Approved growth definition/identity, unit/scale, dimensions, exact period. |
| Stage 6 `npl` | Contract/tests only. | Approved NPL definition/identity and numerator/denominator semantics if relevant, unit/scale, dimensions, exact period. |

All keys also require approved company, report type, metric, unit/currency/scale, period and dimension references. Stage 5 duration inputs require explicit YTD additive evidence; equity is instant. Stage 6 accepts exactly `nii`, `nim`, `loan_growth`, `deposit_growth`, `npl`. No alias, unit conversion, dimension mapping, production approval or workflow was invented; missing remains distinct from zero, and formulas/legacy behavior remain unchanged.

**Owner input to close:** provide the evidence-backed approved mapping package for all nine keys (company/source report and header, canonical metric ID, units/currency/scale, dimensions, temporal/period basis, approval references, and fiscal/additivity evidence), and identify the real caller and point of canonical-mode selection. If these do not exist yet, DB-IMPL-002 remains blocked on their creation and approval. No safe integration gap could be closed without them. Agent did not run tests; 370-pass result remains owner-reported. DB-IMPL-002 remains **PARTIAL**.



---

### Absorbed: DB_IMPL_002_CRITERIA_2_7_8_TRACEABILITY_REVIEW_V1.md

> **Historical snapshot notice (2026-12-12):** This review records the earlier B08 state. The latest authoritative disposition is Database Master Packet §9.219: criterion 8 is DONE; criteria 2, 6 and 7 remain PARTIAL; Task 038 remains OPEN at 5/8 DONE. The later criterion-8 matrix and §9.219 supersede earlier statements in this file that criterion 8 remained open.

# DB-IMPL-002 — Criteria 2, 7 and 8 Traceability Review V1

**Date:** 2026-12-12  
**Status:** Evidence review; non-authoritative implementation note  
**Authority:** Database Master Packet remains the sole authority for Task status and acceptance.  
**Scope:** Task 038 criteria 2, 7 and 8, including their relationship to the V01–V14 scenarios. No operational DB or Recovery work.

## 1. Executive disposition

| Formal criterion | Current evidence | Disposition |
|---|---|---|
| 2 — Closed-world typed schemas | Exact-member validators, typed scalar/array/object checks, nested canonical-definition shape checks, unknown-member and missing-member regressions; explicit registry/parser limitations | **PARTIAL — not accepted** |
| 7 — Cross-artifact binding and fail-closed behavior | Report→Manifest and Authorization→Report/Manifest structural binding; raw-bundle orchestration; unsupported components do not become full VALID; V01–V14 gap review and added V07/V10/V14 negatives | **PARTIAL — not accepted** |
| 8 — Negative/regression fixtures and implementation documentation | Focused parser/schema/resource tests, implementation note, limitations, owner test command, targeted scenario regressions; owner reports 178 passing | **PARTIAL — not accepted** |

No formal criterion is closed by this review. Task 038 remains OPEN, 0/8. This document does not promote the experimental task design or change the Master Packet.

## 2. Criterion 2 — Closed-world typed schemas

### Evidence present

- `src/preflight/recovery_artifact_schemas_v1.py` uses `_obj` / `_exact` to require specified members and reject unknown members at the validated object boundary.
- Scalar helpers enforce bounded strings, lowercase SHA-256, safe integers, booleans, enums, arrays, and RFC 3339 UTC timestamps.
- Manifest, Report and Authorization each have dedicated payload validators.
- Manifest canonical object definitions have nested, object-kind-specific shape checks; generic typed JSON values are restricted to null, boolean, safe integer, string, array and object.
- Structural regressions cover unknown and missing Manifest members, canonical-definition member errors, table/index/foreign-key structural consistency, backup-set invariants, history-row structure, and Report/Authorization bindings.
- The validator deliberately preserves fail-closed outcomes for unavailable G1/G2/G3/G4/G5/G6/G7/G10 capabilities rather than treating syntactically valid identifiers as trusted registry entries.

### Remaining acceptance gaps

1. The code review confirms a substantial closed-world structural implementation, but this pass did not independently retrieve and line-compare the complete authoritative DB-DES-039 Amendment 2 source text against every validator branch. Therefore exact precedence conformance is **not certified by this review**.
2. A valid Manifest reaches an explicit unsupported outcome for registry-dependent requirements; canonical-definition shape is not equivalent to G4/G10 canonical parser or semantic equivalence.
3. Non-empty data invariants, variance allowlists and several identity/capability claims remain registry-gated. These must not be silently accepted.
4. Authorization checks field shape and timestamp syntax, but explicitly does not establish approver identity, signature/attestation trust or expiry authority.
5. The generic typed-value algebra is structural validation only; it does not replace the specific registries or semantic validators required by the approved contract.

**Disposition:** The implementation supports a strong structural closed-world layer, but the formal criterion includes exact Amendment 2 precedence and rejection of unsupported mandatory components. Registry-dependent components correctly fail closed; complete source-to-code conformance and full nested semantic support remain unproven. Criterion 2 stays open.

## 3. Criterion 7 — Structural cross-artifact binding and fail-closed result

### Implemented structural path

- `validate_report_manifest_binding` checks the Report's Manifest ID, version, artifact ID and envelope digest against the supplied Manifest.
- `validate_authorization_artifact_binding` checks all three envelope digests/types, invokes local payload shape validators, then compares snapshot/backup-set identity, Manifest identity and digest, Report/preflight identity and digest, match result, ordered operation IDs and digest, ordered postcondition IDs and digest, full restore-plan identity/digest, and target lineage.
- `validate_artifact_bundle` is the supported raw-input orchestration path: it parses through the G9 bounded bundle parser first, requires exactly one Manifest, Report and Authorization by their existing artifact types, then performs structural binding.
- Successful output is only `STRUCTURAL_AUTHORIZATION_BINDING_MATCH`; it is not `VALID`, approval, authorization or Recovery permission.
- `validate_artifact_structure` does not return `VALID` when registry-dependent validation raises `_UnsupportedComponent`; it translates that outcome to `UNSUPPORTED_SCHEMA_COMPONENT`.
- Lower-level Mapping-based APIs remain callable. They are not technically inaccessible; callers invoking them directly remain responsible for the input boundary.

### Known fail-closed limitations

- No G1–G7/G10 registry closure, trusted approver identity/signature, revocation, trusted expiry, snapshot-consistency authority or Recovery authorization is established.
- A Report embedding an Authorization digest is rejected because the current relationship would be circular without a separate approved non-circular reference contract.
- APPROVE_EXACT_SCOPE with EXPLAINED_VARIANCE is rejected because the observed-variance binding projection is unsupported; EXACT_MATCH with non-empty variance IDs is also rejected.
- The current structural positive fixture cannot become a positive full-VALID fixture while required semantic registries remain unavailable.

### V01–V14 traceability disposition

| Scenario | Evidence/disposition |
|---|---|
| V01 | Full positive VALID acceptance remains blocked by missing semantic registries; fail-closed behavior is intentional. |
| V02 | Report→Manifest structural binding covered; not full Report semantic acceptance. |
| V03 | Authorization structural binding covered; not authenticated/authorized acceptance. |
| V04 | Nested duplicate JSON keys rejected by parser tests. |
| V05 | Invalid UTF-8 and BOM rejected by parser tests. |
| V06 | Float, exponent and non-finite numeric forms rejected by parser tests. |
| V07 | Added direct negative tests for unknown artifact type and schema version. |
| V08 | Closed-world unknown-member rejection covered, including security-relevant Manifest payload fields. |
| V09 | Payload mutation without recomputing envelope digest rejected. |
| V10 | Added direct wrong-artifact-domain-prefix digest regression; expects digest mismatch. |
| V11 | Stale Report→Manifest identity/digest reference regressions covered. |
| V12 | Authorization cross-artifact mismatch regressions covered; any semantics not explicitly typed remain unsupported. |
| V13 | Non-Z / invalid UTC timestamp rejection covered. |
| V14 | Added negative regression for expected-inventory descriptors not sorted by the exact source-defined (object_type, object_name) bytewise key. No generic array sorting rule was introduced. |

**Disposition:** Structural binding and fail-closed behavior have meaningful implementation and test evidence. V01 full-validity, V02/V03 beyond structural scope, trusted Authorization/expiry and unavailable registries remain blockers. Criterion 7 stays open.

## 4. Criterion 8 — Regression evidence and implementation documentation

### Evidence present

- Parser, schema/binding and production G9 resource-boundary suites are maintained as focused synthetic tests.
- The implementation note `database/reports/DB_IMPL_002_MILESTONE_A_IMPLEMENTATION_NOTE_V1.md` documents implementation increments, owner commands and explicit exclusions/limitations.
- The raw-bundle path has integration regressions for successful structural binding, stale envelope digest, missing role and duplicate artifact type.
- V07, V10 and V14 targeted regressions were added after the V01–V14 review.
- Owner-reported focused-suite result after syncing those additions: **178 passed in 20.58s**. The assistant did not execute the tests.

### Owner command

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pytest -q src\tests\test_recovery_artifact_parser.py src\tests\test_recovery_artifact_schemas_v1.py src\tests\test_recovery_artifact_resource_boundaries_v1.py
```

Historical note: the 178-pass result was the owner-reported run available when this review was written. It was superseded by the 181-pass owner-reported run and the criterion-8 matrix; see Master Packet §9.219 for the formal disposition.

### Remaining gaps

- This review does not certify that every mandatory negative/positive fixture in all approved source contracts exists; the exact source-to-fixture inventory still requires a final contract-level pass.
- Full positive V01 cannot be supplied without the independent semantic registries, and must not be faked with permissive fixtures.
- External supervisor deadline/memory enforcement and EXECUTION_GUARD_TERMINATED telemetry are outside the deterministic parser and are not proved by the focused unit tests.
- Owner test execution is verified for the current reported run, but no deployment supervisor or end-to-end production acceptance is claimed.

**Disposition:** Documentation and regression coverage are materially improved, but the formal criterion requires complete applicable fixture traceability and documented limitations. Criterion 8 stays open.

## 5. Recommended next implementation batch

Do not add more isolated tests without first closing the source-to-code uncertainty. The next bounded batch should:

1. Retrieve the authoritative DB-DES-039 Amendment 2 source and compare its complete closed-world object/member/type requirements against the three validators; record every contract clause as implemented, intentionally unsupported, or missing.
2. Convert any genuine mismatch into a single coherent code-and-regression batch; do not weaken fail-closed behavior to manufacture positive acceptance.
3. Complete the criterion 8 evidence index by mapping each mandatory contract/scenario to an exact test name or an explicit blocker.
4. Keep supervisor deployment evidence separate from parser unit-test claims.

No Master Packet status or acceptance changes are proposed by this review.
\n\n## 5. Reconciliation update — 2026-12-12\n\nCriterion 8 was subsequently mapped to exact test names in `DB_IMPL_002_CRITERION_8_CONTRACT_TO_TEST_MATRIX_V1.md` and formally closed in Database Master Packet §9.219 after the owner-reported 181-pass focused run. This earlier review remains a historical record of the B08 state. Criteria 2 and 7 remain PARTIAL under the latest reconciliation; criterion 6 is also PARTIAL because external supervisor enforcement/telemetry is not evidenced. Task 038 remains OPEN at 5/8 DONE and 3/8 PARTIAL.\n


---

### Absorbed: DB_IMPL_002_CRITERIA_6_7_SCOPE_REASSESSMENT_V1.md

# DB-IMPL-002 — Criteria 6 and 7 Scope Reassessment V1

**Date:** 2026-12-12  
**Status:** Non-authoritative technical reassessment; owner verification completed 2026-12-12 (204 passed)  
**Authority:** Database Master Packet controls formal Task 038 status. This note proposes a scope-correct reading; it does not independently close criteria.

## 1. Purpose

The §9.219 disposition left criteria 6 and 7 PARTIAL because deployment-level supervisor enforcement/telemetry and full semantic-registry-backed VALID behavior were not evidenced. This reassessment checks those blockers against the exact Task 038 acceptance wording and the approved Milestone A scope, rather than expanding acceptance beyond the task.

## 2. Criterion 6 — G9 boundaries and interruption behavior

### Exact Task acceptance wording

Database Master Packet §9.202 criterion 6 requires:
- G9 boundary tests at max−1/max/max+1;
- proof that artifact/caller input cannot change the limits;
- aggregate exhaustion coverage; and
- supervisor interruption never producing a fabricated result.

It does **not** require implementation of a deployment supervisor, subprocess runner, service deadline policy, OS memory enforcement, or telemetry transport.

### Approved architecture boundary

DB-DES-048 §3.1–§3.4 keeps the deterministic core free of clock/process/environment reads and permits a hosting supervisor to impose a wall-clock/process deadline and memory ceiling outside the core. The supervisor policy and observed termination reason are operational telemetry outside the signed Artifact payload. Task 038 / DB-IMPL-002's approved scope explicitly excludes subprocess and Runner behavior.

### Existing evidence

- Production-profile G9 vectors exercise the adopted byte, depth, node, collection, string and canonical-output boundaries, including aggregate exhaustion.
- The profile is immutable and cannot be raised/disabled through Artifact or caller input.
- Parser tests explicitly propagate KeyboardInterrupt and SystemExit; they do not convert interruption into VALID, ARTIFACT_INVALID, or ArtifactInputError.
- Owner-reported focused-suite results through the latest prior baseline include 181 passed in 20.54s. That run predates the Cycle 02 schema-only changes; the owner must rerun the current command before formal closure.

### Reassessment

External supervisor implementation and EXECUTION_GUARD_TERMINATED telemetry are deployment integration work, not Task 038 acceptance requirements. Their absence must remain documented, but should not by itself keep criterion 6 PARTIAL if the current owner-run tests pass and all four explicit acceptance bullets remain covered.

**Final technical recommendation: DONE; formally accepted in Master Packet §9.220.** If production supervisor integration is required, track it as a separate deployment task rather than silently expanding Task 038's artifact-only scope.

## 3. Criterion 7 — Structural cross-artifact binding and fail-closed behavior

### Exact Task acceptance wording

Database Master Packet §9.202 criterion 7 requires structural cross-artifact binding, fail-closed behavior when semantic registries or unsupported components are absent, and traceability to V01–V14 plus the applicable G8/G9 cases.

### Approved Milestone A interpretation

DB-DES-038 §8 states that a successful Milestone A result means only that Artifact structure and declared bindings validated. It explicitly says not to use later database-verification statuses such as EXACT_MATCH, MISMATCH, BLOCKED or INDETERMINATE as Milestone A overall statuses.

DB-DES-038 §9 requires V01–V14 as synthetic tests. Its V03 clarification explicitly says Authorization tests structural parsing/digest and absence of action; they must not assert approver authentication or Recovery authorization. V02 is limited to explicit Report→Manifest references. These are structural scenarios by design, not full semantic or trust decisions.

### Existing evidence

- validate_report_manifest_binding checks explicit Report→Manifest identity/version/artifact/envelope-digest references.
- validate_authorization_artifact_binding checks supplied Manifest/Report/Authorization structural identity, snapshot and operation/postcondition/restore-plan bindings.
- validate_artifact_bundle parses the raw bundle through the bounded parser, requires exactly one of each Artifact type, then performs structural binding. Its success value is STRUCTURAL_AUTHORIZATION_BINDING_MATCH, not VALID or authorization.
- Registry-dependent Manifest/canonical-definition/Authorization components fail closed with UNSUPPORTED_SCHEMA_COMPONENT.
- V01–V14 are mapped in DB_IMPL_002_CRITERIA_2_7_8_TRACEABILITY_REVIEW_V1.md; V07, V10 and V14 received targeted regressions. G8 and G9 have their own vectors and owner-reported test evidence.
- The full positive structural bundle path is covered by test_raw_bundle_entrypoint_enforces_parse_then_structural_cross_artifact_binding; registry absence is covered by test_manifest_complete_synthetic_structure_fails_closed_without_gate_registries and related fail-closed tests.

### Reassessment

Criterion 7 does not require a full semantic-registry-backed VALID result, trusted approver authentication, expiry evaluation, or Recovery authorization. Those are expressly outside Milestone A. The positive acceptance target is the structural binding result; the negative acceptance target is fail-closed behavior when unsupported components are present.

**Final technical recommendation: DONE; formally accepted in Master Packet §9.220.** The V01–V14 map and current owner-run focused suite satisfy the artifact-only criterion. Keep all semantic registry, trusted identity/time, and Recovery limitations explicit.

## 4. Criterion 2 — Amendment 2 schema conformance

The Cycle 02 Amendment 2 clause-to-code matrix maps §§14.1–14.10 to implementation branches, exact regression names and explicit unsupported dependencies. The current owner-run 204-pass result verifies the current mapped test collection. Closed-world structural conformance is accepted; absent semantic registries remain fail-closed and are not silently treated as schema-valid semantic capabilities. Criterion 2 is formally DONE in Master Packet §9.220.

## 5. Final formal status and limits

The owner reported **204 passed in 19.57s** for the exact focused Parser/Schema/Resource-Boundary command. Master Packet §9.220 records criteria 2, 6 and 7 as DONE, joins the previously closed criteria 1, 3, 4, 5 and 8, and closes Task 038 at **8/8 DONE**. This note remains non-authoritative. No external supervisor, semantic registry, trusted Authorization or Recovery capability is claimed.



---

### Absorbed: DB_IMPL_002_CRITERION_8_CONTRACT_TO_TEST_MATRIX_V1.md

# DB-IMPL-002 — Criterion 8 Contract-to-Test Traceability Matrix V1

**Date:** 2026-12-12  
**Status:** Evidence index; non-authoritative implementation report  
**Authority:** `database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md` remains the sole authority for Task 038 status and formal acceptance.  
**Scope:** Criterion 8 of Task 038 / DB-IMPL-002; exact test-name mapping for the adopted artifact-only contract and V01–V14.  
**Safety:** Synthetic/in-memory fixtures only. No operational database, backup, snapshot, WAL/SHM, filesystem discovery, SQL, ORM, migration, Runner, Phase B, Final Authorization, or Recovery operation.

## 1. Executive disposition

Criterion 8 requires **negative/regression fixtures plus implementation documentation, explicit limitations, and the exact owner-run test command**. The current repository has substantial evidence across three focused test modules and an implementation note. The owner-reported latest result is **181 passed in 20.54s** for the Parser / Schema / Resource-Boundary command after B09.

That is meaningful evidence, but this matrix does **not** certify criterion 8 as complete. In particular:

- several mandatory contract behaviors have direct named regressions;
- some requirements are covered only indirectly by broad fixtures or implementation inspection;
- external supervisor deadline/memory enforcement and interruption telemetry have no in-repository integration fixture;
- V01's positive full-VALID path is intentionally blocked by unavailable semantic registries and must not be fabricated;
- V02/V03 are structural binding tests, not full semantic acceptance or authenticated authorization;
- this index does not establish that every clause of every accepted design document has been independently re-audited against every production branch.

**Disposition: Criterion 8 is formally DONE.** The official Database Master Packet §9.219 reconciled this evidence and closed criterion 8 independently. The owner-run focused suite, exact test-name index, implementation note, explicit limitations, and owner command satisfy the stated deliverables. V01's positive full-VALID fixture is not required to manufacture a pass: its negative fail-closed fixture and semantic-registry blocker are documented. V02/V03 are intentionally structural-only within Milestone A. Task 038 remains OPEN overall at 5/8 DONE because criteria 2, 6 and 7 remain PARTIAL.

## 2. Evidence inventory and exact owner command

### 2.1 Test modules

| Evidence area | Exact file | Role |
|---|---|---|
| Strict parsing, canonicalization, envelope digest, G8 vectors, interruption propagation, selected G9 boundaries | `src/tests/test_recovery_artifact_parser.py` | Parser / digest regressions |
| Closed-world Manifest, Report and Authorization payload structures; backup-set/history invariants; cross-artifact binding; raw bundle orchestration | `src/tests/test_recovery_artifact_schemas_v1.py` | Schema / structural binding regressions |
| Production G9 numeric max−1 / max / max+1 and aggregate boundary vectors | `src/tests/test_recovery_artifact_resource_boundaries_v1.py` | Production-profile resource regressions |

### 2.2 Implementation documentation

- `database/reports/DB_IMPL_002_MILESTONE_A_IMPLEMENTATION_NOTE_V1.md` — implementation scope, G9 profile, diagnostics, limitations, owner command, and explicit non-implementation boundaries.
- `database/reports/DB_IMPL_002_CRITERIA_2_7_8_TRACEABILITY_REVIEW_V1.md` — earlier criteria 2/7/8 review and V01–V14 disposition. This matrix supplements it with exact test names; it does not supersede it.
- `database/reports/DB_WORK_LOG.md` — chronological operational evidence, including B09 and the owner's latest verification.

### 2.3 Exact owner command

PowerShell command recorded in Master Packet §9.215–§9.216:

```powershell
.\.venv\Scripts\python.exe -m pytest -q src\tests\test_recovery_artifact_parser.py src\tests\test_recovery_artifact_schemas_v1.py src\tests\test_recovery_artifact_resource_boundaries_v1.py
```

Latest owner-reported result recorded in the rolling work log: **181 passed in 20.54s** after B09. This is owner-reported; the assistant did not run tests. The pass count verifies only the exact focused collection at the owner's synced revision, not the full project suite or every criterion-8 obligation.

## 3. Coverage vocabulary

- **Direct:** the named test executes the stated behavior and asserts its result or diagnostic.
- **Indirect:** the behavior is exercised as part of a broader fixture, or supported by implementation inspection without an isolated assertion for the exact clause.
- **Blocked:** no acceptable positive fixture/integration proof exists because a required approved registry, trust source, contract, or external supervisor is unavailable.
- **Not evidenced:** this repository review found no exact test or implementation evidence sufficient to claim coverage.

A test name may appear in more than one row where it genuinely exercises more than one contract property. Parameterized tests count as one test function with multiple test cases; this matrix does not infer a case count from the function name.

## 4. Mandatory contract-to-test matrix

### 4.1 Strict input, JSON admission and envelope integrity

| Mandatory contract requirement | Exact test(s) | Coverage | Assessment / boundary |
|---|---|---|---|
| Reject invalid UTF-8 and UTF-8 BOM | `test_strict_utf8_and_bom_rejection` | Direct | Both malformed byte encoding and BOM have explicit diagnostics. |
| Reject duplicate JSON object keys at root and nested depth | `test_duplicate_keys_rejected_at_every_depth` | Direct | Parameterized root/nested duplicate-key cases. |
| Reject floating point, exponent notation, NaN and Infinity | `test_float_exponent_and_nonfinite_numbers_rejected` | Direct | Covers non-integer numeric forms. |
| Enforce safe-integer range | `test_safe_integer_boundary` | Direct | Max interoperable positive safe integer accepted; next integer rejected. Negative lower-bound symmetry is supported by production code but is not separately named in this test. |
| Preserve RFC 8785 UTF-16 property ordering | `test_jcs_property_order_uses_utf16_code_units` | Direct | Uses BMP/non-BMP ordering discriminator. |
| Preserve array order and exact Unicode without normalization | `test_jcs_preserves_array_order_and_unicode_without_normalization` | Direct | Explicit array order and decomposed Unicode assertion. |
| Require exactly one terminal LF in domain prefixes | `test_domain_digest_requires_one_terminal_lf`; `test_g8_domain_prefix_requires_exact_terminal_lf` | Direct | Generic domain helper and G8-specific terminal-LF contract. |
| Verify common closed-world envelope and DB-DES-035 digest | `test_closed_world_envelope_and_db_des_035_digest` | Direct | Valid synthetic envelope; not a semantic payload acceptance test. |
| Reject unknown top-level envelope member | `test_envelope_rejects_unknown_top_level_field` | Direct | Closed-world envelope boundary. |
| Reject stale envelope digest after payload mutation | `test_envelope_payload_mutation_invalidates_digest` | Direct | Digest integrity negative vector. |
| Reject unsupported artifact type and schema version | `test_v07_rejects_unknown_artifact_type_and_schema_version` | Direct | Parameterized V07 regression for both fields. |
| Reject envelope digest computed under another artifact's domain prefix | `test_v10_rejects_envelope_digest_created_with_another_artifact_domain_prefix` | Direct | V10-specific wrong-domain negative vector. |
| Require RFC3339 UTC timestamp with literal Z | `test_envelope_rejects_non_z_timestamp`; schema UTC checks exercised by timestamp-bearing schema fixtures | Direct for non-Z; indirect for broader timestamp field use | No separate parser test named for every invalid calendar/time component; do not overstate this as exhaustive timestamp conformance. |
| Accept named in-memory byte/text bundle inputs without path access | `test_bundle_parser_accepts_named_in_memory_artifacts`; `test_bundle_accepts_bytes_and_already_read_text` | Direct | Confirms accepted input forms; absence of path-oriented API is additionally an implementation/code boundary. |
| Propagate supervisor interruption rather than translating it to artifact validity/invalidity | `test_supervisor_interruptions_propagate_without_artifact_diagnostic` | Direct | Parameterized for KeyboardInterrupt and SystemExit at parser/bundle parser boundary. This is not an external supervisor integration test. |

### 4.2 G8 composite digest contract

| Mandatory contract requirement | Exact test(s) | Coverage | Assessment / boundary |
|---|---|---|---|
| Pin independent RFC 8785 oracle to `rfc8785==0.1.4` and compare canonical bytes | `test_g8_jcs_vectors_match_pinned_independent_implementation_and_digest` | Direct | Checks installed package version, expected canonical bytes, production canonicalizer equality, and independent oracle equality. |
| Verify complete ordered operations-array input and exact domain prefix/digest | `test_g8_jcs_vectors_match_pinned_independent_implementation_and_digest` | Direct | First fixed vector. |
| Verify complete ordered postconditions-array input and exact domain prefix/digest | `test_g8_jcs_vectors_match_pinned_independent_implementation_and_digest` | Direct | Second fixed vector. |
| Verify complete `backup_restore` object input and exact domain prefix/digest | `test_g8_jcs_vectors_match_pinned_independent_implementation_and_digest` | Direct | Third fixed vector. |
| Detect operations content, order, addition, removal and membership mutations | `test_g8_operation_digest_detects_content_order_and_membership_mutations` | Direct | No sorting or projection is used to erase sequence changes. |
| Detect postconditions content, order, addition, removal and membership mutations | `test_g8_postcondition_digest_detects_content_order_and_membership_mutations` | Direct | Same ordered-array integrity property. |
| Detect restore-plan member mutation | `test_g8_restore_plan_digest_detects_member_mutation` | Direct | Object-member mutation changes digest. |
| Enforce exact G8 prefix terminal LF | `test_g8_domain_prefix_requires_exact_terminal_lf` | Direct | Wrong/missing LF rejected or yields different digest. |
| Independently reproduce all three fixed vectors in owner's environment | Owner's 181-pass focused run, specifically the G8 test above | Direct owner-run evidence | The 181-pass aggregate does not reveal individual test IDs in pytest output; attribution relies on the recorded command and current test inventory. No claim is made about a second independent implementation beyond the pinned test oracle. |

### 4.3 G9 resource profile and boundary fixtures

| Mandatory contract requirement | Exact test(s) | Coverage | Assessment / boundary |
|---|---|---|---|
| Immutable, versioned profile; no public caller override | `test_resource_profile_is_immutable_and_not_a_public_parser_override` | Direct | Frozen dataclass mutation rejected; public parser signatures expose no profile override. |
| Per-artifact raw bytes: max−1 / max / max+1 | `test_production_per_artifact_raw_byte_boundary` | Direct | Exercises adopted 16 MiB production limit. |
| Aggregate bundle raw bytes: max−1 / max / max+1 | `test_production_aggregate_bundle_raw_byte_boundary` | Direct | Exercises adopted 32 MiB aggregate limit. |
| Canonical output bytes: max−1 / max / max+1 | `test_production_canonical_output_byte_boundary` | Direct | Exercises adopted 20 MiB output limit. |
| Direct array items: max−1 / max / max+1 | `test_production_direct_array_item_boundary` | Direct | Exercises 100,000 direct items. |
| Aggregate array items: max−1 / max / max+1 | `test_production_aggregate_array_item_boundary` | Direct | Exercises 200,000 aggregate array items per artifact. |
| Direct object members: max−1 / max / max+1 | `test_production_direct_object_member_boundary` | Direct | Exercises 100,000 direct members. |
| Aggregate object members: max−1 / max / max+1 | `test_production_aggregate_object_member_boundary` | Direct | Exercises 200,000 aggregate object members per artifact. |
| JSON depth ceiling | `test_production_json_depth_boundary` | Direct | Tests depth 64 accepted and 65 rejected. It does not separately exercise depth 63; the critical inclusive ceiling is explicit. |
| Per-artifact node count: max−1 / max / max+1 | `test_production_per_artifact_node_boundary` | Direct | Exercises 250,000 value nodes. |
| Aggregate bundle node count: max−1 / max / max+1 | `test_production_aggregate_bundle_node_boundary` | Direct | Exercises 500,000 aggregate nodes across artifacts. |
| UTF-8 string byte limit: max−1 / max / max+1 | `test_production_utf8_string_byte_boundary` | Direct | Exercises 1 MiB string values. The test name does not independently establish a separate key-only boundary vector; key enforcement is supported by implementation. |
| Fast rejection of oversized text before encoding/allocation | `test_text_utf8_limit_is_checked_before_encoding`; `test_bundle_aggregate_text_limit_is_checked_before_any_encoding` | Direct | Monkeypatched encoder proves the oversized input is rejected before encoding. |
| Stop canonical serialization immediately at output limit | `test_canonical_output_limit_stops_serialization_immediately` | Direct | Asserts later value is not serialized after limit exhaustion. |
| Exact canonical-output limit is inclusive | `test_canonical_output_exact_limit_is_accepted` | Direct | Small deterministic boundary vector; production-size equivalent is also in production boundary module. |
| Aggregate raw bytes preflight occurs before parsing | `test_bundle_raw_byte_limit_is_checked_before_json_parsing`; `test_bundle_aggregate_text_limit_is_checked_before_any_encoding`; `test_production_aggregate_bundle_raw_byte_boundary` | Direct | Includes no-parse/no-encode guards and production boundary. |
| Aggregate counters are enforced across a bundle | `test_bundle_node_limit_is_aggregate`; `test_production_aggregate_bundle_node_boundary` | Direct | Reduced-profile branch test plus production aggregate vector. |
| Stable resource diagnostics | The resource-boundary tests above assert `LIMIT_ARTIFACT_BYTES`, `LIMIT_BUNDLE_BYTES`, `LIMIT_CANONICAL_BYTES`, `LIMIT_JSON_DEPTH`, `LIMIT_JSON_NODES`, `LIMIT_ARRAY_ITEMS`, `LIMIT_ARRAY_ITEMS_TOTAL`, `LIMIT_OBJECT_MEMBERS`, `LIMIT_OBJECT_MEMBERS_TOTAL`, `LIMIT_STRING_BYTES` | Direct across suite | Not every diagnostic has one test with the same function name; assertions are distributed across named boundary tests. |
| External deadline/memory ceiling enforcement and telemetry | No in-repository test identified | Blocked / external | Contract assigns these limits to an external supervisor. The deterministic core must not fabricate a diagnostic or status; no supervisor integration evidence is present in the focused suites. |
| Interruption must not become VALID or ARTIFACT_INVALID | `test_supervisor_interruptions_propagate_without_artifact_diagnostic` | Direct for propagation; blocked for supervisor integration | Confirms propagation from parser/bundle parser. It does not prove deadline termination reporting, memory ceiling enforcement, or supervisor telemetry. |

### 4.4 Closed-world schema and structural regression fixtures

| Mandatory contract requirement | Exact test(s) | Coverage | Assessment / boundary |
|---|---|---|---|
| Reject unknown security-critical Manifest payload member | `test_manifest_payload_rejects_unknown_security_critical_member` | Direct | Exact unknown-member regression. |
| Reject missing required Manifest payload member | `test_manifest_payload_rejects_missing_required_member` | Direct | Exact required-member regression. |
| Keep full synthetic Manifest from becoming valid when required registries are absent | `test_manifest_complete_synthetic_structure_fails_closed_without_gate_registries`; `test_manifest_canonical_definition_fails_closed_without_g4_parser_profile` | Direct negative / blocked positive | Correct fail-closed result; not positive semantic acceptance. |
| Closed-world nested canonical table shape and typed members | `test_table_canonical_definition_rejects_unknown_column_members`; `test_table_canonical_definition_rejects_duplicate_declared_column_names` | Direct | Does not establish G4 parser semantics or SQLite equivalence. |
| Table UNIQUE key terms match ordered columns | `test_table_unique_constraint_columns_must_match_ordered_key_terms` | Direct | Preserves declared order. |
| Table foreign-key child columns and pairs are consistent | `test_table_foreign_key_child_columns_must_match_declared_columns_and_pairs` | Direct | Structural cross-reference only. |
| Simple canonical object kinds use closed-world shapes | `test_simple_canonical_object_definitions_have_closed_world_shapes` | Direct | Structural shapes; semantic registry gates remain separate. |
| Index raw catalog metadata and term ordering/uniqueness | `test_index_canonical_definition_preserves_raw_catalog_term_metadata`; `test_index_terms_reject_cross_class_duplicate_or_reordered_raw_seqno` | Direct | Preserves source sequence and raw metadata. |
| Index expression marker, partial predicate, and constraint origin consistency | `test_index_expression_marker_requires_expression_semantics`; `test_index_partial_flag_and_predicate_presence_must_agree`; `test_index_constraint_origin_requires_unique_flag` | Direct | Structural index invariants. |
| Virtual-table module identity | `test_virtual_table_module_identity_must_match_declared_module` | Direct | Does not approve module trust (G3). |
| Attachment only for permitted object kinds | `test_manifest_rejects_attachment_for_non_index_or_trigger_object` | Direct | Structural attachment restriction. |
| Variance scalar type and allowed-value consistency | `test_manifest_validates_variance_scalar_types_before_g4_registry_gate`; `test_manifest_rejects_variance_value_type_mismatch` | Direct | Type layer only; G4 allowlist remains unavailable. |
| Variance field path grammar | `test_manifest_rejects_variance_field_path_that_is_not_dot_separated_identifiers` | Direct | Grammar only; no G4 field-path allowlist or semantic resolution. |
| Authorization envelope alone cannot establish VALID/authorized status | `test_authorization_type_never_returns_authorized_or_valid_from_envelope_only` | Direct | Explicit fail-closed assertion. |
| Backup-set MAIN_DB presence/uniqueness and explicit absent-sidecar shape | `test_backup_set_validates_main_db_and_explicit_absent_sidecar`; `test_backup_set_rejects_missing_main_db`; `test_backup_set_rejects_absent_sidecar_with_digest_fields`; `test_backup_set_rejects_duplicate_roles_and_missing_present_member_digest` | Direct | Structural shape only; does not qualify backup method or prove snapshot consistency (G5). |
| Backup-set role ordering and canonical set-manifest digest | `test_backup_set_rejects_role_order_and_manifest_digest_mismatch` | Direct | Negative vector for ordering/digest mismatch; success fixture above covers valid shape. |
| Preserve raw history rows, duplicate versions and malformed typed values | `test_history_raw_rows_preserve_duplicate_versions_and_malformed_values`; `test_history_raw_rows_reject_non_json_typed_float` | Direct | Raw evidence is not sorted/deduplicated. |
| Enforce contiguous raw ordinals, typed-row digest, row count and parsed projection | `test_history_raw_rows_reject_noncontiguous_ordinals_and_bad_projection`; `test_history_raw_rows_verify_canonical_digest_and_row_count`; `test_history_parsed_projection_cannot_omit_a_parseable_raw_row` | Direct | Structural evidence only; no live DB history query or lineage determination. |
| Continue collecting structural errors after unsupported components | `test_manifest_collects_structural_errors_before_unsupported_components`; `test_report_collects_later_structural_errors_after_unsupported_capture` | Direct | Prevents an earlier unsupported component from masking later malformed structure. |
| Raw-capture JCS digest and completion-flag consistency | `test_report_raw_capture_digest_must_match_canonical_json_jcs_bytes` | Direct | B09 regression; digest mismatch rejected. |
| Report→Manifest exact identity/version/digest reference | `test_report_manifest_reference_matches_exact_supplied_manifest`; `test_report_manifest_reference_rejects_each_stale_binding_field`; `test_report_manifest_reference_rejects_tampered_manifest_envelope` | Direct | Structural reference binding only. |
| Authorization→Report/Manifest structural binding | `test_authorization_structural_bindings_match_supplied_report_and_manifest`; `test_authorization_structural_binding_rejects_each_mismatch` | Direct | Does not authenticate signer, approver, expiry, revocation or snapshot authority. |
| Reject incomplete Authorization snapshot identity | `test_authorization_schema_rejects_missing_required_snapshot_identity` | Direct | Required identity fields only. |
| Fail closed for circular Report-embedded Authorization reference and unsupported explained-variance scope | `test_authorization_binding_fails_closed_for_report_embedded_authorization_reference`; `test_authorization_binding_fails_closed_for_explained_variance_approval`; `test_exact_match_approval_rejects_nonempty_approved_variance_ids` | Direct | Structural / supported approval-scope restrictions; not full authorization semantics. |
| Raw bundle parses bounded bytes, requires exactly one of each artifact, then binds | `test_raw_bundle_entrypoint_enforces_parse_then_structural_cross_artifact_binding`; `test_raw_bundle_entrypoint_rejects_envelope_digest_mutation_before_binding`; `test_raw_bundle_entrypoint_requires_exactly_one_of_each_artifact_type`; `test_raw_bundle_entrypoint_rejects_duplicate_artifact_types` | Direct | Supported orchestration path. Does not make lower-level Mapping APIs inaccessible or establish full VALID. |
| Reject missing expected object-result coverage | `test_authorization_binding_rejects_missing_expected_object_result` | Direct | B09 regression for object-result coverage. |

## 5. V01–V14 scenario matrix

| Scenario | Exact test(s) | Coverage | Remaining boundary |
|---|---|---|---|
| **V01 — positive full-valid bundle** | `test_manifest_complete_synthetic_structure_fails_closed_without_gate_registries`; `test_raw_bundle_entrypoint_enforces_parse_then_structural_cross_artifact_binding` | **Blocked** for positive full VALID; direct negative fail-closed / structural-only path | No valid positive full-VALID fixture is acceptable until required semantic registries and independent authority sources exist. Structural binding match is not VALID. |
| **V02 — Report references Manifest** | `test_report_manifest_reference_matches_exact_supplied_manifest`; stale-field and tampered-envelope companion tests | **Direct** for structural reference; blocked for full Report semantics | G2/G4/G5 and other Report semantics remain outside this positive structural fixture. |
| **V03 — Authorization binds Report and Manifest** | `test_authorization_structural_bindings_match_supplied_report_and_manifest`; `test_authorization_structural_binding_rejects_each_mismatch`; raw-bundle integration tests | **Direct** for structural binding; blocked for authenticated authorization | G6/G7 trust, signature, revocation, expiry and trusted snapshot authority remain absent. |
| **V04 — duplicate JSON keys** | `test_duplicate_keys_rejected_at_every_depth` | **Direct** | Root and nested examples. |
| **V05 — invalid UTF-8 / BOM** | `test_strict_utf8_and_bom_rejection` | **Direct** | Invalid byte sequence and BOM. |
| **V06 — forbidden numeric forms** | `test_float_exponent_and_nonfinite_numbers_rejected`; `test_safe_integer_boundary` | **Direct** | Float/exponent/non-finite and safe integer range. |
| **V07 — unsupported artifact type/schema version** | `test_v07_rejects_unknown_artifact_type_and_schema_version` | **Direct** | Both unsupported values are parameterized. |
| **V08 — unknown security-critical field** | `test_manifest_payload_rejects_unknown_security_critical_member`; `test_envelope_rejects_unknown_top_level_field`; nested exact-shape tests | **Direct** | Direct evidence is strongest for Manifest and envelope plus named nested object shapes; do not infer every nested schema branch is exhaustively enumerated. |
| **V09 — payload mutation invalidates digest** | `test_envelope_payload_mutation_invalidates_digest` | **Direct** | Mutated payload without recomputed digest. |
| **V10 — wrong artifact digest domain** | `test_v10_rejects_envelope_digest_created_with_another_artifact_domain_prefix` | **Direct** | Explicit wrong-prefix negative regression. |
| **V11 — stale Report→Manifest binding** | `test_report_manifest_reference_rejects_each_stale_binding_field`; `test_report_manifest_reference_rejects_tampered_manifest_envelope` | **Direct** | Exact supplied Manifest reference and digest mismatch cases. |
| **V12 — Authorization mismatch** | `test_authorization_structural_binding_rejects_each_mismatch`; `test_authorization_binding_rejects_missing_expected_object_result`; raw-bundle mismatch/digest tests | **Direct** for typed structural mismatch cases | Any V12 semantics not explicitly represented in the adopted schema remain unsupported; no trust/expiry approval inferred. |
| **V13 — invalid/non-Z UTC timestamp** | `test_envelope_rejects_non_z_timestamp`; schema timestamp validators exercised by schema fixtures | **Direct** for non-Z rejection; **indirect** for all invalid calendar/time forms | No separately named exhaustive timestamp matrix for every malformed date/time combination was identified in this inventory. |
| **V14 — source-defined set ordering** | `test_v14_expected_inventory_objects_must_follow_the_explicit_source_sort_key` | **Direct** | Only Manifest expected-inventory descriptors use the explicitly defined `(object_type, object_name)` sort key. No generic array sorting rule is implied. |

## 6. Explicitly blocked or not evidenced

| Requirement / claim | Current evidence | Disposition |
|---|---|---|
| Positive full-VALID acceptance of a semantically complete Manifest/Report/Authorization bundle | No approved complete G1/G2/G3/G4/G5/G6/G7/G10 registries/trust sources | **Blocked by design**; keep fail-closed. |
| Full G1/G2/G3/G4/G5/G6/G7/G10 semantic membership and authority | Structural validators reject or stop at unsupported required components; no registry implementation in this scope | **Blocked / separate gates**. |
| Trusted Authorization signer/approver identity, signature/attestation validation, revocation and trusted expiry | Shape/binding tests only; no approved G6/G7 trust/time source | **Not implemented / blocked**. |
| External supervisor wall-clock deadline and memory ceiling enforcement | No external supervisor integration test or telemetry fixture in the three focused modules | **Not evidenced here**; core interruption propagation is not a substitute. |
| Supervisor diagnostic/telemetry lifecycle | No supervisor adapter/telemetry test identified | **Not evidenced**. |
| Exhaustive RFC 8785 conformance beyond the adopted integer-only domain and the fixed vectors | Focused canonicalization tests and pinned oracle for three G8 vectors | **Partial evidence**, not universal conformance certification. |
| Complete exhaustive Amendment 2 clause-by-clause source-to-code audit | Prior implementation and review records exist; this matrix indexes named regressions, not every validator branch against every source clause | **Not certified by this matrix**. |
| Every possible nested malformed schema combination | Numerous exact-shape and invariant tests; not a combinatorial proof of all payload permutations | **Partial evidence**. |
| Live DB, snapshot, backup, WAL/SHM, SQL, ORM, migration or Recovery behavior | Explicitly excluded from Task 038 Milestone A | **Out of scope and unauthorized**. |

## 7. Criterion 8 closure assessment

Criterion 8 has the following evidence components:

1. **Negative/regression fixtures:** substantial direct coverage exists for strict parser failures, envelope integrity, G8 vectors/mutations, G9 production limits, closed-world payload structures, backup/history invariants, cross-artifact mismatches, raw-bundle orchestration, and V07/V10/V14 targeted regressions.
2. **Implementation documentation:** an implementation note exists and documents the profile, diagnostic IDs, scope, exclusions and owner command. This matrix now supplies exact test-name traceability for the current inventory.
3. **Explicit limitations:** limitations are documented here and in the implementation note/review; unsupported semantic registries and supervisor responsibilities are not disguised as successful validation.
4. **Exact owner command:** recorded above and in the Master Packet.
5. **Owner execution:** 181 passed in 20.54s is recorded as owner-reported evidence for the focused three-module command.

**Formal closure basis:** Criterion 8's literal acceptance wording is limited to negative/regression fixtures, implementation documentation, explicit limitations, and the exact owner test command. The current repository now has all four: direct named negative/regression fixtures mapped in §§4–5; the implementation note and this exact index; explicit fail-closed and out-of-scope limitations; and the exact three-module command with owner-reported 181-pass execution. V01 positive full-VALID remains blocked, but a positive full-VALID fixture is not a negative/regression fixture and must not be fabricated; the direct V01 fail-closed regression documents the applicable behavior. V02/V03 structural-only coverage matches the artifact-only Milestone A boundary. External supervisor deadline/memory enforcement and telemetry belong to the separate G9/supervisor acceptance obligations (notably criterion 6), and should not be used to hold criterion 8 open unless the official criterion wording is amended. The matrix is not a complete Amendment 2 clause-to-code certification, but criterion 8 does not state that as its acceptance deliverable. Therefore **criterion 8 is closed independently by Master Packet §9.219**. Criteria 2, 6 and 7 remain partial; this does not close Task 038 or imply semantic/authorization/Recovery capability.

## 8. Recommended next action

Do not add tests merely to increase the count. The next useful outcome is a **narrow official Master Packet reconciliation**: close criterion 8 only, using this matrix and the owner-reported 181-pass run as evidence; leave criteria 1–7 unchanged, especially G9 supervisor enforcement/interruption evidence under criterion 6, semantic registry blockers, and the structural-only boundary of V02/V03. Task 038 must remain OPEN and its score become 1/8 only if the Master Packet's formal acceptance register is updated consistently. Do not infer any broader Task completion or authorization.
---
**Authority reminder:** This file is an evidence index only. It does not change the Database Master Packet, Task 038's formal status, the eight-criterion score, or any authorization boundary.



## Absorbed source report — Task 038 Milestone A implementation note

This complete implementation note is consolidated verbatim. Its scope and formal closure remain the artifact-only validator described in Master Packet §9.220; no broader Recovery/Phase B authorization follows.

---

### Absorbed: DB_IMPL_002_MILESTONE_A_IMPLEMENTATION_NOTE_V1.md

# DB-IMPL-002 — Milestone A Implementation Note V1

**Date:** 2026-12-11  
**Status:** IMPLEMENTATION EVIDENCE CONSOLIDATED — Task 038 remains OPEN at 5/8 DONE and 3/8 PARTIAL; see authoritative Database Master Packet §9.219 for current criterion dispositions.  
**Task:** 038 / DB-IMPL-002  
**Authority:** DB-DES-048 §9 and Database Master Working Packet §9.202  
**Scope:** In-memory Artifact parsing, bounded canonicalization primitives, and common-envelope checks only.

## 1. Implemented files

1. `src/preflight/recovery_artifacts.py`
2. `src/tests/test_recovery_artifact_parser.py`\n3. `src/preflight/recovery_artifact_schemas_v1.py`\n4. `src/tests/test_recovery_artifact_schemas_v1.py`

No existing ingestion, ORM, migration, application, database, or operational recovery module was changed.

## 2. Implemented behavior

### 2.1 Strict parser

- Accepts caller-supplied in-memory `bytes` or already-read `str`; no path-oriented API is present.
- Rejects unsupported input types, invalid UTF-8, UTF-8 BOM, malformed/trailing JSON, duplicate object keys at every depth, floating-point/exponent tokens, NaN/Infinity, unpaired surrogate values, and integers outside the safe JSON integer range.
- Duplicate-key rejection uses `object_pairs_hook`; no last-key-wins behavior is possible.
- Bundle raw-byte limits are checked across all supplied artifacts before parsing any artifact.
- Parser errors expose stable check IDs and concise diagnostics without echoing input content.

### 2.2 Resource profile

The frozen `ResourceProfileV1` implements the adopted G9 values:

| Dimension | V1 limit |
|---|---:|
| Raw bytes per artifact | 16 MiB |
| Raw bytes per bundle | 32 MiB |
| Canonical output per artifact | 20 MiB |
| JSON depth (root = 1) | 64 |
| Value nodes per artifact / bundle | 250,000 / 500,000 |
| Direct items per array | 100,000 |
| Aggregate array items per artifact | 200,000 |
| Direct members per object | 100,000 |
| Aggregate object members per artifact | 200,000 |
| UTF-8 bytes per decoded string/key | 1 MiB |
| Numeric domain | Safe integers only |

MiB is 1,048,576 bytes. Limits are inclusive. Per-artifact and aggregate counters follow DB-DES-048 §3.2. The profile is a module-level frozen dataclass; artifact content and public function arguments cannot change it.

Stable G9 resource diagnostics implemented in the core: `LIMIT_ARTIFACT_BYTES`, `LIMIT_BUNDLE_BYTES`, `LIMIT_CANONICAL_BYTES`, `LIMIT_JSON_DEPTH`, `LIMIT_JSON_NODES`, `LIMIT_ARRAY_ITEMS`, `LIMIT_ARRAY_ITEMS_TOTAL`, `LIMIT_OBJECT_MEMBERS`, `LIMIT_OBJECT_MEMBERS_TOTAL`, and `LIMIT_STRING_BYTES`. `EXECUTION_GUARD_TERMINATED` belongs to an external supervisor and is intentionally not generated by the deterministic core.

### 2.3 Canonicalization and digest primitives

- Canonical object-member ordering uses UTF-16 code units, as required by RFC 8785.
- Array order and exact Unicode text are preserved; no Unicode normalization is applied.
- The supported numeric domain is integer-only, bounded to interoperable safe integers under the adopted profile.
- Added DB-DES-035 envelope domain prefixes and digest calculation over the complete envelope excluding only the top-level `integrity` member.
- Added G8 composite digest helpers for the complete ordered operations array, complete ordered postconditions array, and complete `backup_restore` object using the exact adopted prefixes.

**Historical limitation at initial implementation:** the first digest primitives were not independently cross-validated. Section 17 supersedes this note's initial state by adding three fixed G8 vectors and a pinned independent JCS test oracle; independent reproduction remains pending owner execution.

### 2.4 Envelope validation

The common V1 envelope validator checks the exact seven top-level keys, supported artifact type and schema version, artifact ID constraints, UTC-Z timestamp shape, exact producer/integrity object fields, digest format, and DB-DES-035 envelope digest.

The envelope function itself does **not** validate nested payload schemas. Payload validation is a separate call to `validate_artifact_structure` in `recovery_artifact_schemas_v1.py`; neither function authenticates identity or grants Recovery authority.

## 3. Closed-world payload-schema foundation

A separate module, `src/preflight/recovery_artifact_schemas_v1.py`, now performs strict payload-root key checks and typed validation for substantial portions of the Manifest, Preflight Report, and Authorization structures, using DB-DES-039 Amendment 2 precedence.

Implemented checks include:
- exact required payload member sets and rejection of unknown members;
- bounded strings, safe integers, booleans, enums, lowercase SHA-256, and UTC-Z timestamps;
- Manifest source evidence uniqueness, SQLite/canonicalization profile shape, expected-inventory descriptor shape/order, integrity baseline, postcondition IDs, ordered operation IDs, required forbidden-operation set, restore-plan identity, verifier requirement and approval-policy shape;
- Report snapshot identity and digest fields (including backup-set binding), environment/capability result shape/order, Manifest reference, raw-capture descriptor, schema fingerprint, result row shape, integrity row typing, Amendment 2 raw/parsed history representation, limitations and recommendation;
- Authorization identity/evidence/binding object shape, digest formats, operation/postcondition ordering fields and decision/match-result compatibility.

**Fail-closed rule:** the schema function does not promote a syntactically correct Artifact to `VALID` merely because its fields are non-empty. It raises `UNSUPPORTED_SCHEMA_COMPONENT` when a required registry or independent verifier profile is unavailable. Manifest lineage/capability/parser/backup/identity registries, Report capture/canonicalizer profiles, and Authorization G6/G7 trust/time plus cross-artifact verification are not supplied by this module. No authenticated or authorized status is emitted.

This is a structural foundation, not a claim that every nested canonical SQLite definition, registry membership, semantic comparison, or cross-artifact binding is complete. Unsupported or ambiguous nested components remain rejected.

## 4. Synthetic tests added

The new test module covers:

- strict UTF-8 and BOM rejection;
- duplicate keys at root and nested depth;
- float, exponent, and non-finite rejection;
- safe-integer boundary;
- UTF-16 JCS property ordering;
- preservation of array order and Unicode;
- exact terminal-LF domain-prefix rule;
- named in-memory bundle parsing with mixed `bytes`/`str` inputs;
- per-artifact byte limit;
- deterministic canonical bytes and SHA-256;
- closed-world envelope and digest verification;
- mutation, unknown top-level field, and non-Z timestamp rejection;
- depth, direct/aggregate array and object, node, string, canonical-output, aggregate raw-byte, and aggregate bundle-node limits.

Several boundary tests substitute smaller immutable profile values through the test monkeypatch solely to exercise the same enforcement branches without allocating tens of megabytes. This is not evidence that every production numeric boundary has passed max−1/max/max+1 acceptance tests; those remain open.

The separate schema test module covers complete synthetic Manifest shape rejection boundaries, missing/unknown security-critical members, registry-dependent canonical-definition rejection, and the rule that an Authorization envelope alone cannot produce a valid/authorized result.

## 5. Explicitly not implemented

- Complete nested closed-world schemas for Manifest, Preflight Report, and Authorization.
- Unsupported-schema/semantic-registry result aggregation across all nested components.
- Full cross-artifact identity/digest binding.
- Complete Authorization structural binding, including observed-variance scope and non-circular Report reference handling; only the supported structural subset is implemented in §16.
- Full G8 vector verification by owner execution; the three synthetic vectors and independent library oracle are implemented in §17 but not yet run.
- Full RFC 8785 conformance beyond the adopted integer-only input domain and three G8 composite vectors.
- Exhaustive production-limit max−1/max/max+1 boundary matrix.
- External supervisor deadline/memory-ceiling integration and interruption telemetry.
- V01–V14 traceability matrix completion.

G1–G7 and G10 remain independent. No identity authentication, trusted-time decision, SQLite semantics, lineage decision, backup qualification, or operation execution is implemented.

## 6. Side-effect boundary

The new module contains no filesystem, path, SQLite, ORM, migration, database, clock, environment, network, subprocess, module-loading, SQL-execution, or Recovery-dispatch operation. It consumes only in-memory JSON bytes or values. Synthetic tests use no operational artifacts.

## 7. Owner-run test command

```powershell
.\.venv\Scripts\python.exe -m pytest -q src\tests\test_recovery_artifact_parser.py src\tests\test_recovery_artifact_schemas_v1.py
```

The owner reported **31 passed in 0.30s** for the combined command covering `test_recovery_artifact_parser.py` and `test_recovery_artifact_schemas_v1.py`. This is owner-run evidence for the current test set; no tests were run by the implementation pass itself.

## 8. Task 038 status

- Formal acceptance criteria closed: **0/8** pending owner-run test evidence and completion of each full criterion.
- Implementation foundation now exists for strict parsing, the G9 profile, JCS/digest primitives, common-envelope checks, and closed-world payload-schema foundation.
- Task remains **OPEN**; no Dashboard status percentage changes.
- Phase B, SQLite, migrations, backup access, Runner, operation dispatch, and Operational Recovery remain unauthorized.

## 9. Owner test result and Amendment 2 reconciliation review (2026-12-11)

### Owner-run evidence

The owner ran the combined parser and schema command and reported **31 passed in 0.30s**. This supersedes the earlier parser-only result for the current combined test set.

### Reconciliation findings requiring the next implementation batch

A source-to-code review against DB-DES-039 Amendment 2 §§14.2–14.10 and DB-DES-049 found that the current tests pass while material schema coverage remains incomplete:

- Snapshot currently carries backup-set identifiers/digest but does not yet validate the complete backup-set member structure and its invariants (MAIN_DB uniqueness/presence, sidecar presence semantics, role ordering, and member digest/length constraints).
- `history_observation.raw_rows[]` currently validates ordinal and row digest but does not yet enforce Amendment 2's typed `version_value` and `migration_name_value` representation or the complete raw-row ordinal invariants.
- The Report validator exits at the first unsupported capture component, so later structural fields in that Report may not be checked in the same validation pass. Similar early-exit behavior exists for some Manifest components.
- The exact nested SQLite object definition contracts (including virtual/shadow table, constraint, index-term, trigger/view and variance structures) remain incomplete and must not be treated as supported merely because an opaque object is present.
- Structural cross-artifact binding remains incomplete; G8 composite digest proposals must not be hard-coded beyond the already adopted G8 scope, and no identity/time authority is implied.

These findings are implementation gaps, not failures of the owner's 31 passing tests. They are now explicit follow-up work. No registry placeholder will be introduced; unsupported mandatory components continue to fail closed.

### Status

Task 038 remains OPEN at 0/8 formal acceptance criteria. The passing test result does not close a criterion by itself. No SQLite/database, backup, snapshot, WAL/SHM, filesystem discovery, SQL, ORM, migration, Runner, operation dispatch, or Recovery action was performed.


## 10. Amendment 2 structural validation follow-up (2026-12-11)

### Implemented in this batch

- `src/preflight/recovery_artifact_schemas_v1.py` now validates the Report snapshot backup-set member array:
  - each role is unique and the role array is UTF-8 bytewise ordered;
  - exactly one `MAIN_DB` member exists and it must be present;
  - present members require non-negative `byte_length` and lowercase SHA-256;
  - absent members are represented explicitly with `present=false` and may not carry `byte_length` or `sha256`;
  - the set-manifest digest is recomputed from the JCS object containing `backup_set_id` and the complete ordered `members` array and compared with `set_manifest_sha256`.
- History `raw_rows[]` now validates Amendment 2 typed JSON values (null, boolean, safe integer, string, array, object), zero-based contiguous ordinals, preserved row count, and the canonical typed-row SHA-256. It does not sort or deduplicate raw rows.
- `parsed_rows[]` now must be an ordered, one-to-one projection of every raw row whose version is a non-negative integer and whose migration name is a string. Each parsed value must exactly equal its referenced raw value. Duplicate versions are retained because row identity is the raw ordinal, not the version value.
- Report and Manifest validators now accumulate registry/parser/capture unsupported-component findings and continue structural validation. A later malformed structural field therefore remains `INVALID_ARTIFACT_SCHEMA` rather than being masked by an earlier `UNSUPPORTED_SCHEMA_COMPONENT`.
- Authorization references in Report receive their complete local field/type checks before cross-artifact binding is reported unsupported.
- Added twelve synthetic regression tests covering backup-set success/failure, history typed/raw/parsed invariants, and Manifest/Report structural-error precedence.

### Deliberate limitations

- The backup-set validator verifies the structural role/presence rules and the defined JCS set-manifest digest. It does not qualify a backup method, decide which sidecars are required for a method, or prove snapshot consistency. Those remain G5 registry/evidence requirements.
- Typed raw history is structural evidence only. It does not inspect a database, run a history query, establish query determinism, infer lineage, or authenticate migration history.
- Canonical SQLite object definitions, field-path variance registry, G2 query registry, G4 parser profiles, G5 capture/backup method registry, G6/G7 identity/time trust, G10 capability profile, and complete cross-artifact binding remain unsupported and fail closed.
- `UNSUPPORTED_SCHEMA_COMPONENT` remains a per-check diagnostic. The Artifact-level validator does not emit a partial-valid or authorization result; no semantic registry is introduced.

### Verification record

No pytest command was run in this implementation pass. The previous owner-reported **31 passed in 0.30s** applies to the earlier test set and does not verify these new changes.

Owner-run command:

```powershell
.\.venv\Scripts\python.exe -m pytest -q src\tests\test_recovery_artifact_parser.py src\tests\test_recovery_artifact_schemas_v1.py
```

### Status and side-effect boundary

Task 038 remains **OPEN, 0/8 formal acceptance criteria**. Dashboard remains **11 DONE / 26 PARTIAL / 1 OPEN** across 38 Tasks (61%). No SQLite connection, backup/snapshot access, WAL/SHM access, filesystem discovery, SQL, ORM, migration, database write, Runner, operation dispatch, or Recovery was performed. Phase B and Operational Recovery remain unauthorized.

## 11. Amendment 2 structural validation follow-up — object attachment and variance entries (2026-12-11)

### Owner verification before this increment

The owner reported the combined parser/schema command at **43 passed in 0.26s**. That result verifies the code state before the changes in this section; it does not verify the new regression tests below.

### Implemented in this increment

- Manifest expected_inventory.objects[].attached_to is now required to be a non-empty string for index and trigger descriptors and must be null for all other object types, following DB-DES-039 Amendment 2 §14.4.
- allowed_variances[] now receives closed-world member validation against §14.5: exact six fields, unique variance IDs, scalar value_type enum, typed expected_value, non-empty typed allowed_values, exact type agreement, duplicate rejection, exclusion of the baseline value, and bounded rationale.
- EXACT_ONLY continues to require an empty variance list; ALLOWLISTED_VARIANCE now requires a non-empty list.
- Structurally well-formed variance entries remain UNSUPPORTED_SCHEMA_COMPONENT until the approved versioned canonicalization-profile field-path allowlist exists (G4). This increment does not compare values or approve any variance.
- Three synthetic regression tests cover invalid attachment use, valid variance shape reaching the G4 gate, and scalar type mismatch rejection.

### Deliberate limitations

- No lexical grammar or path allowlist is invented for field_path; profile membership remains unsupported.
- Nested canonical definitions for table constraints, index terms, trigger/view parsing, virtual/shadow ownership, sequence evidence and canonical digests remain incomplete or G4/G10-gated.
- No registry, parser, canonicalizer, SQLite capability, database, backup, snapshot, or Recovery behavior was added.

### Verification and status

No tests were run by this implementation pass. Owner command:

```powershell
.\.venv\Scripts\python.exe -m pytest -q src\tests\test_recovery_artifact_parser.py src\tests\test_recovery_artifact_schemas_v1.py
```

Task 038 remains **OPEN, 0/8 formal acceptance criteria**. The 43-pass result above predates this increment. No SQLite/database, filesystem, SQL, ORM, migration, Runner, operation dispatch, or Recovery action was performed.
## 12. Amendment 2 closed-world canonical object-definition schemas (2026-12-11)

### Owner verification before this increment

The owner reported **46 passed in 0.30s** for the combined Parser/Schema suite. This is the verified state before the canonical-definition schema increment below; it does not verify the newly added tests.

### Implemented

- Added per-object closed-world canonical_definition validation for table, index, trigger, view, sequence, virtual_table and shadow_table descriptors, in both expected and observed inventories.
- Table validation now checks ordered column descriptors, contiguous ordinals, booleans, nullable raw fields, generated-kind enum, and typed CHECK/UNIQUE/PRIMARY_KEY/FOREIGN_KEY constraint details including ordered key/foreign-key column terms and referential actions.
- Index validation checks origin, key/auxiliary term separation, ordered semantic ordinals plus raw `seqno`/`cid`/`desc`/`key` catalog metadata, term kind, nullable name/expression/collation, descending consistency, and raw/partial predicate fields.
- Trigger/view/sequence shapes and the Amendment 2 virtual-table module-identity and shadow-table classification shapes are validated with exact member sets.
- Virtual-table module identity must repeat the declared module name. No module is loaded and no virtual-table data query is executed.
- Six synthetic tests were added/adjusted to cover valid schema-gated definitions, rejection of unknown nested members, basic view/sequence/virtual/shadow shapes, module identity mismatch, and raw index metadata preservation.

### Fail-closed boundary

Structural shape validation does not parse or normalize SQL, calculate semantic object digests, prove SQLite catalog semantics, or establish equivalence. Every non-forbidden canonical definition still raises UNSUPPORTED_SCHEMA_COMPONENT pending the approved versioned parser/canonicalization profile (G4/G10). Virtual module trust and safe-read remain G3/G5 gates; sequence applicability and full catalog evidence remain unproven. No canonical definition is promoted to MATCH or Recovery authority.

### Verification and status

No tests were run by this implementation pass. Owner command:

```powershell
.\.venv\Scripts\python.exe -m pytest -q src\tests\test_recovery_artifact_parser.py src\tests\test_recovery_artifact_schemas_v1.py
```

Task 038 remains **OPEN, 0/8 formal acceptance criteria**. No SQLite/database, filesystem, SQL execution, ORM, migration, backup/snapshot access, Runner, operation dispatch, or Recovery action was performed.

Index-term follow-up: raw `seqno` is retained in strictly increasing order within each key/auxiliary term class; it is not incorrectly reset to zero for auxiliary terms. A synthetic regression fixture now exercises an auxiliary term whose raw seqno follows the key term. Latest code commit: `c58bd297ffeb34274656ecd4155107d960103dc0`; latest test commit: `019619a14bf67dff439ef2e21f6db36bc4ac2ba2`. These assertions remain unverified until the owner reruns the suite.


## 13. Amendment 2 canonical table-constraint cross-reference checks (2026-12-11)

### Owner verification before this increment

The owner reported **53 passed in 0.22s** for the combined parser/schema suite. This result verifies the state before the changes in this section; it does not verify the newly added cross-reference checks or regression tests.

### Implemented

- Canonical table definitions now reject duplicate declared column names.
- Every column name listed by a table constraint must resolve to a declared column.
- UNIQUE and PRIMARY_KEY detail terms must resolve to declared columns, and the constraint's ordered `columns` projection must exactly match the ordered `key_terms` column names.
- FOREIGN_KEY child columns must resolve to declared columns, and the constraint's ordered `columns` projection must exactly match the ordered `column_pairs[].child_column` projection.
- Added three synthetic regression tests for duplicate declared names, UNIQUE projection mismatch, and FOREIGN_KEY child-column reference/projection mismatch.

These checks compare already-structured fields only. They do not parse raw SQL, resolve parent-table columns, infer omitted column lists, normalize identifiers, or establish catalog equivalence. Canonical definitions remain G4/G10-gated and fail closed.

### Verification and status

No tests were run during this implementation pass. Owner command:

```powershell
.\\.venv\\Scripts\\python.exe -m pytest -q src\\tests\\test_recovery_artifact_parser.py src\\tests\\test_recovery_artifact_schemas_v1.py
```

Task 038 remains **OPEN, 0/8 formal acceptance criteria**. No database, backup, snapshot, WAL/SHM, filesystem discovery, SQL execution, ORM, migration, Runner, operation dispatch, or Recovery action was performed.


## 14. Amendment 2 canonical index internal-consistency checks (2026-12-11)

### Owner verification before this increment

The owner reported **53 passed in 0.20s** after the prior table-constraint increment. This result predates the index consistency changes and does not verify the four new tests.

### Implemented on master

- Raw index_xinfo seqno values must be unique and globally increasing across the separately represented key and auxiliary term arrays, in addition to increasing within each array.
- cid=-2 requires term_kind=EXPRESSION, a null name, and expression SQL. Column/rowid markers must use COLUMN with no expression SQL; nonnegative column cids require a name.
- The presence of where_sql must agree exactly with partial=true; a present predicate must be non-empty.
- Indexes with constraint origin u or pk must have unique=true.
- Added four synthetic regression tests for cross-class duplicate sequence numbers, expression-marker mismatch, partial/predicate mismatch, and non-unique constraint-origin indexes.

These checks validate structural consistency and SQLite marker semantics only. They do not parse or normalize SQL, validate expression semantics, read the live catalog, or prove canonical equivalence.

### Files and commits

- src/preflight/recovery_artifact_schemas_v1.py — a477ee05c3142039feb74ac53efeb02436451e39.
- src/tests/test_recovery_artifact_schemas_v1.py — b636ebdca47620988f3f1be849af3bcca1c593b9.

### Verification and status

The owner subsequently synced the changes and reported **53 passed in 0.19s** for the combined parser/schema suite. The four new index test functions are present in the test module (one is parametrized), and this owner-reported run postdates the index changes. No tests were run by the implementation pass itself. Owner verification command:

```powershell
.\.venv\Scripts\python.exe -m pytest -q src\tests\test_recovery_artifact_parser.py src\tests\test_recovery_artifact_schemas_v1.py
```

Task 038 remains **OPEN, 0/8 formal acceptance criteria**. G4/G10 and the other registry/trust gates remain open. No SQLite/database, backup/snapshot, WAL/SHM, filesystem discovery, SQL execution, ORM, migration, Runner, operation dispatch, or Recovery action was performed.

## 12. Amendment 2 — Report-to-Manifest structural reference check (2026-12-11)

### Implemented

- Added `validate_report_manifest_binding(report_artifact, manifest_artifact)` to `src/preflight/recovery_artifact_schemas_v1.py`.
- The function validates both common envelopes and verifies the exact Report reference tuple against the supplied Manifest:
  - `manifest_id` ↔ Manifest payload `manifest_id`;
  - `manifest_version` ↔ Manifest payload `manifest_version`;
  - `artifact_id` ↔ Manifest envelope `artifact_id`;
  - `artifact_sha256` ↔ Manifest envelope `integrity.digest`.
- A stale or mismatched reference raises the stable `ARTIFACT_BINDING_MISMATCH` diagnostic. A matching reference returns only `STRUCTURAL_REFERENCE_MATCH`.
- Added synthetic positive coverage, one negative case for each binding field, and a stale-reference case where the supplied Manifest is independently re-digested after its version changes.

### Deliberate boundary

- This is a narrow structural reference check, not full Manifest/Report schema acceptance and not a bundle-level VALID result.
- It does not establish Manifest lineage, source trust, capture/canonicalizer support, backup qualification, SQLite equivalence, trusted time, approver identity, Authorization validity, or Recovery permission.
- Authorization cross-artifact binding and the remaining G1–G7/G10 registries remain unsupported and fail closed.
- No filesystem, SQLite, database, backup, snapshot, WAL/SHM, clock, network, SQL, ORM, migration, Runner, or operation dispatch was introduced.

### Verification

No test command was run by the implementation pass. Owner verification command:

```powershell
.\\.venv\\Scripts\\python.exe -m pytest -q src\\tests\\test_recovery_artifact_parser.py src\\tests\\test_recovery_artifact_schemas_v1.py
```

The new positive and negative cases are present but remain unverified until the owner runs this command.

### Status

Task 038 remains OPEN at 0/8 formal acceptance criteria. This increment advances only one subpart of criterion 7 and does not close the criterion or change the Database Dashboard.



## 15. Owner verification after Report-to-Manifest binding (2026-12-11)

The owner reported **66 passed in 0.32s** for the focused Parser/Schema suite after syncing the latest changes. The exact command was not included in the owner's message and is therefore not asserted here. This verifies the focused synthetic test set only; it does not complete any of the eight end-to-end Task 038 acceptance criteria. Task 038 remains **OPEN, 0/8**. No SQLite/database, backup, snapshot, WAL/SHM, filesystem discovery, SQL, ORM, migration, database write, Runner, operation dispatch, or Recovery was performed. Phase B and Operational Recovery remain unauthorized.


## 16. Authorization-to-Report/Manifest structural binding increment (2026-12-11)

### Implemented

Added `validate_authorization_artifact_binding(authorization_artifact, report_artifact, manifest_artifact)` to `src/preflight/recovery_artifact_schemas_v1.py`.

The function:
- verifies the three envelope digests and artifact types;
- runs the existing closed-world local payload validators, allowing only their explicit registry-dependent `_UnsupportedComponent` outcomes to remain separate;
- verifies the Report-to-Manifest reference;
- compares Authorization snapshot, Manifest, and preflight identity/hash bindings to the supplied Report/Manifest;
- recomputes operation, postcondition, and restore-plan composite digests from the exact full ordered Manifest values and compares the corresponding ordered IDs;
- compares Authorization target_lineage with Manifest target_lineage;
- returns only `STRUCTURAL_AUTHORIZATION_BINDING_MATCH`, never an authenticated, approved, authorized, or Recovery-executable result;
- fails closed if Report embeds an Authorization digest that would create a circular report↔authorization hash dependency;
- fails closed for `APPROVE_EXACT_SCOPE` + `EXPLAINED_VARIANCE` because the observed-variance binding projection is not yet supported, and rejects non-empty approved variance IDs for `EXACT_MATCH`.

### Regression coverage

Added a synthetic positive case and 20 negative cases: 17 independent mismatch cases covering snapshot, backup-set, Manifest, Report, operation IDs/digest, postcondition digest, restore-plan ID/digest, and target lineage; plus three fail-closed cases for circular Report→Authorization reference, unsupported explained-variance approval binding, and variance IDs attached to EXACT_MATCH. Each negative fixture re-digests the Authorization envelope so the failure exercises cross-artifact binding rather than stale envelope integrity.

### Limits and verification

- This does not authenticate approver identity, verify signatures/attestation, evaluate trusted expiry, verify snapshot consistency, resolve G1–G7/G10 registries, or authorize Recovery.
- The function deliberately requires the Report's Authorization reference to remain null for this preflight-bound fixture; no circular report↔authorization digest construction is introduced.
- No tests were run during this increment. Owner command:

```powershell
.\.venv\Scripts\python.exe -m pytest -q src\tests\test_recovery_artifact_parser.py src\tests\test_recovery_artifact_schemas_v1.py src\tests\test_recovery_artifact_resource_boundaries_v1.py
```

- Task 038 remains OPEN, 0/8 formal acceptance criteria. This increment advances only a structural subpart of criterion 7 and does not imply full Authorization validation or Milestone A completion.
- No SQLite/database, backup, snapshot, WAL/SHM, filesystem discovery, SQL, ORM, migration, database write, Runner, operation dispatch, or Recovery was performed.

### GitHub changes

- `src/preflight/recovery_artifact_schemas_v1.py` — initial commit `4b38a56bfa6291743973fff9135f5755928e6413`; fail-closed correction commit `28f13c24f6d1ba26cd178e889c5bf507e380864c`.
- `src/tests/test_recovery_artifact_schemas_v1.py` — initial commit `fb2c7d708ab90271340e02b22788b399ed9afae1`; fail-closed regression commit `a6367bf77af77bf993d4475f42cf4c55d2089d12`.


## 17. G8 composite JCS vector package — implementation added, owner verification pending (2026-12-11)

### Independent implementation pin

Added `rfc8785==0.1.4` to `requirements.txt` as a test-time independent RFC 8785/JCS implementation. The production canonicalizer remains the project's bounded integer-only implementation; the external package is used as an independent canonical-byte oracle, not as a production dependency path.

### Three composite vectors

Added exact synthetic vectors for:
- full ordered `recovery_scope.operations` array;
- full ordered Manifest `postconditions` array;
- complete `backup_restore` object.

Each vector records readable canonical UTF-8 bytes, lowercase canonical-byte hex, exact prefix hex including terminal `0a`, and expected SHA-256. Tests assert agreement among the pinned `rfc8785` implementation, the project canonicalizer, and the expected domain digest.

Negative coverage checks operation content/order/add/remove mutations, postcondition content/order/add/remove mutations, restore-plan member mutation, wrong/missing terminal-LF prefix, and the existing stale Report→Manifest binding regression.

### Verification boundary

- The independent package and new vectors have been committed but have **not** been executed in the owner's environment. Do not treat the three vectors as independently reproduced until the owner runs the suite after installing the pinned requirements.
- Owner command:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pytest -q src\tests\test_recovery_artifact_parser.py src\tests\test_recovery_artifact_schemas_v1.py src\tests\test_recovery_artifact_resource_boundaries_v1.py
```

- Task 038 remains OPEN, 0/8 formal acceptance criteria. G8 cannot be closed until owner verification confirms independent byte/digest equality and the remaining required negative vectors are complete.
- No database, SQLite, filesystem, SQL, ORM, migration, Runner, operation dispatch, or Recovery action was performed.

### GitHub changes

- `requirements.txt` — commit `e641742d28ce9777f03bae34aa64d70d73099876`.
- `src/tests/test_recovery_artifact_parser.py` — initial vector commit `caa4fdeb704aa75ce1582d07d73d1abb09ccbcdc`; LF correction `3fb7c00a3cbdf4e6398f26d2fa46620a255a6b6b`; expected canonical-byte hex and independent digest assertions `99d3e5b06af5db9a2f83546bd746c74d59fe2375`; isolated pure array-order mutation vectors `9393b0d1716ed0f8155a042b01ecefcca4b610cf`.


## 18. Fail-closed handling of incomplete Authorization snapshot bindings (2026-12-11)

### Defect

The Authorization schema allows `snapshot_id` and `backup_set_id` to be absent from `snapshot_binding`. The cross-artifact binding function previously indexed both unconditionally after local schema validation, which could leak a raw `KeyError` instead of a controlled validation diagnostic.

### Correction

`validate_authorization_artifact_binding` now explicitly checks both identity members before cross-artifact comparisons. If either is missing, it raises `ArtifactInputError` with the existing `UNSUPPORTED_SCHEMA_COMPONENT` diagnostic and a field-specific path. This preserves the base schema's optionality while correctly refusing to claim structural binding when the required identity evidence is absent.

Added a parametrized synthetic regression for each omitted member. Each fixture recomputes the Authorization envelope digest before validation, isolating the binding failure from envelope-integrity failure.

### Files and commits

- `src/preflight/recovery_artifact_schemas_v1.py` — `2aa1e9e8548cca3f91ef5bfa3eb615ec94bf9efe`.
- `src/tests/test_recovery_artifact_schemas_v1.py` — `4e0a46b5cd17958bd765a7cad103d0baaf5700da`.

### Verification boundary

No tests were run during this implementation pass. The prior owner-reported 134-pass focused suite predates these changes. Owner command:

```powershell
.\\.venv\\Scripts\\python.exe -m pytest -q src\\tests\\test_recovery_artifact_parser.py src\\tests\\test_recovery_artifact_schemas_v1.py src\\tests\\test_recovery_artifact_resource_boundaries_v1.py
```

Task 038 remains OPEN, 0/8 formal acceptance criteria. This correction is a defensive regression fix within the existing structural-binding increment; it does not establish Authorization trust, G1–G7/G10 registry closure, overall VALID, or Recovery authority. No operational database, filesystem, SQL, ORM, migration, Runner, or Recovery operation was performed.


## 19. Corrected Authorization snapshot-binding regression expectation (2026-12-12)

The owner-reported run after the prior change produced **2 failed, 134 passed**. Both failures were in the newly added missing-snapshot-identity regression cases. Root-cause inspection confirmed that `_validate_authorization` declares `snapshot_id` and `backup_set_id` as required members of `snapshot_binding`; `_obj` therefore rejects either missing member as `INVALID_ARTIFACT_SCHEMA` before the cross-artifact binding stage. The prior §18 statement that the base schema allowed omission was incorrect.

Corrected the implementation by removing the unreachable defensive guard and corrected the parametrized regression to assert the actual schema-level fail-closed diagnostic (`INVALID_ARTIFACT_SCHEMA`), including the missing-required-member detail and field name. No schema rule or runtime acceptance behavior was weakened or changed.

Files:
- `src/preflight/recovery_artifact_schemas_v1.py` — `0333d91cb877cf6fce9944eba8c3e5642bce2acf`.
- `src/tests/test_recovery_artifact_schemas_v1.py` — `fd7c4854f17fdd4ab5fff6e1c3bedaa293147f18`.

The 2-failed/134-passed result predates this correction. No tests were run during this correction pass. Owner must sync and rerun the focused command in §9.216. Task 038 remains OPEN, 0/8 formal acceptance criteria. No operational database or Recovery action was performed.

## 20. Production G9 resource-boundary vectors authored (2026-12-12)

### Scope and implementation

Added production-profile boundary tests to src/tests/test_recovery_artifact_resource_boundaries_v1.py. Unlike the earlier fast tests that substitute smaller profile values, this increment constructs synthetic inputs at the adopted V1 constants and exercises maximum−1, maximum, and maximum+1 where meaningful.

Coverage now includes:
- 16 MiB per-artifact raw input;
- 32 MiB aggregate raw bundle input, including a three-artifact maximum+1 case that keeps every individual artifact within its own cap;
- 20 MiB canonical UTF-8 output, constructed with bounded 1 MiB object keys so the canonical-output ceiling is reachable without violating the other profile limits;
- depth 64 (root depth 1);
- 250,000 value nodes per artifact;
- 500,000 aggregate value nodes across a bundle, with exact 499,999 / 500,000 / 500,001 cases;
- 100,000 direct array items and 200,000 aggregate array items per artifact;
- 100,000 direct object members and 200,000 aggregate object members per artifact;
- 1 MiB UTF-8 bytes per decoded string.

Each exceeded boundary asserts its stable G9 diagnostic ID. All fixtures are synthetic and in-memory. No production profile value, parser behavior, schema, or authorization behavior was changed.

### Verification boundary

The tests were authored but **have not been run by the assistant**. The prior owner-reported 138 passed in 6.89s predates this increment and does not verify these new production-sized vectors. Owner-run command:

```powershell
.\\.venv\\Scripts\\python.exe -m pytest -q src\\tests\\test_recovery_artifact_parser.py src\\tests\\test_recovery_artifact_schemas_v1.py src\\tests\\test_recovery_artifact_resource_boundaries_v1.py
```

The test suite may take longer and use more memory than the previous run because it now constructs synthetic inputs near the adopted production limits.

### Remaining G9 boundary

This increment supplies production-size core boundary vectors, but it does not implement or prove deployment-level supervisor deadline/memory-ceiling enforcement or external EXECUTION_GUARD_TERMINATED telemetry. Those remain outside the deterministic parser core and require separately scoped supervisor evidence. Do not close G9 or Task 038 solely on the basis of authored tests; owner execution and the remaining Task 038 acceptance evidence are still required.

Task 038 remains OPEN, 0/8 formal acceptance criteria. No Master Packet status or progress was changed. No operational database, backup, snapshot, WAL/SHM, filesystem discovery, SQL, ORM, migration, Runner, Phase B, or Recovery operation was performed.
\n\n## 21. Current reconciliation status (2026-12-12)\n\nThe latest owner-reported focused Parser / Schema / Resource-Boundary result is **181 passed in 20.54s**. The current criterion dispositions are maintained only in Database Master Packet §9.219: criteria 1, 3, 4, 5 and 8 DONE; criteria 2, 6 and 7 PARTIAL; Task 038 remains OPEN. Criterion 8's exact evidence index is `DB_IMPL_002_CRITERION_8_CONTRACT_TO_TEST_MATRIX_V1.md`. This implementation note preserves the technical history and limitations; it does not independently set formal Task status. External supervisor enforcement/telemetry, semantic registries and trusted Authorization semantics remain outside the claims made here.\n

## 13. Amendment 2 cross-field schema enforcement — history and Report semantics (2026-12-12)

### Implemented

A direct source-to-code comparison against DB-DES-039 Amendment 2 §§14.7–14.8 and the base Report schema in §§4.7–4.9 identified cross-field invariants that were previously typed but not enforced. The implementation now adds:

- **History classification (§14.8):** if raw history contains duplicate parsed version numbers or any row that cannot be represented by the approved integer-version/string-migration projection, `classification` must be `HISTORY_PARTIAL_OR_MALFORMED` or `UNKNOWN_SCHEMA`. Raw rows and duplicate observations remain preserved; no sorting or deduplication was introduced.
- **Report limitations (§4.9):** `limitations[]` now has exact member validation for `limitation_id`, `severity`, `check_id`, `diagnostic_code`, and `description`; limitation IDs must be unique and severity is constrained to INFO/WARNING/BLOCKING.
- **Object-result limitations (§14.7):** a `NOT_CHECKED` object result is rejected when the Report has no limitation entries. The current contract does not define a direct limitation-reference field on each object result, so this check proves the required limitation presence but does not yet prove one-to-one limitation-to-result correspondence.
- **Data-invariant result gating (§14.7):** `EXACT_MATCH` is rejected when any data-invariant result is `NOT_RUN` or `UNSUPPORTED`.
- **Integrity-result gating (§14.7):** an integrity-check status of PASS requires the exact ordered rows value `["ok"]`; `EXACT_MATCH` is rejected for ERROR/NOT_RUN integrity checks or an UNAVAILABLE baseline; FAIL or a DIFFERENT baseline cannot produce EXACT_MATCH or EXPLAINED_VARIANCE (BLOCKED/INDETERMINATE precedence remains possible).

### Regression coverage added

New synthetic regressions cover:
- duplicate/malformed history with an invalid clean/legacy classification;
- a valid unique, well-formed history classified KNOWN_CLEAN;
- NOT_RUN data invariant with EXACT_MATCH;
- PASS integrity_check without the exact `["ok"]` row;
- unavailable integrity evidence with EXACT_MATCH;
- integrity FAIL with a matching result;
- NOT_CHECKED object result without limitations;
- closed-world limitation fields and unique limitation IDs.

### Verification and boundaries

No tests were run by the assistant. The owner must run the focused parser/schema/resource suite after syncing these changes. The new tests are not yet verified by an owner result.

The schema remains structural only. This increment does not add G1–G7/G10 registries, DDL parsing, SQLite inspection, backup qualification, trusted identity/time, semantic object comparison, or Recovery authority. The exact limitation-to-object-result association remains a traceability gap because the current source schema does not provide an explicit reference key.



## 14. Preserve unknown SQLite index-origin evidence without coercion (2026-12-12)

The canonical index-definition validator previously restricted `origin` to the currently known SQLite values `c`, `u`, and `pk`. Amendment 2 requires raw evidence preservation and fail-closed handling of unsupported future schema components; rejecting an unknown origin at the typed-evidence layer would discard the value rather than preserve it for an explicit unsupported classification.

The validator now requires `origin` to be a string and preserves its exact value. The known semantic constraint remains enforced: `u` and `pk` origins require `unique=true`. Unknown strings are not mapped to a known origin and do not themselves authorize canonicalization or Recovery. A focused regression confirms exact preservation of an unknown origin.

- Schema blob: `e95a3d492291b682886895a5e279e9c36011d57b`.
- Test blob: `a1312d1ac6346e5d47bbafe4d736f5e5d599a95a`.
- Tests were not run by the assistant; owner verification remains pending.
- This is a structural evidence-preservation correction, not a change to SQLite runtime support or the seven-value object taxonomy.


## 15. Amendment 2 Report result consistency — complete cross-field gating increment (2026-12-12)

Further review of Amendment 2 §14.7 and the base Report match-result precedence exposed additional combinations that could otherwise be represented inconsistently:

- `EXACT_MATCH` now requires every data invariant result to be PASS, every integrity check to be PASS, the baseline comparison to be EXACT, and every object result to be MATCH.
- `EXPLAINED_VARIANCE` now requires passing data/integrity checks, an EXACT baseline, and object results limited to MATCH or EXPLAINED_VARIANCE.
- A foreign-key integrity result marked PASS must have an empty ordered rows array; FAIL must preserve at least one violation row. Raw row values and order remain unchanged.
- Regression tests cover object MISMATCH with EXACT_MATCH, failed data invariant with EXACT_MATCH, and inconsistent foreign_key_check PASS/FAIL row sets.

The earlier DB-WL-001 note described only the first cross-field gating increment. This section supersedes that limited implementation description for the current schema revision. No tests were run by the assistant; owner execution remains required.
- Schema blob: `eab386475b6c8d9e5731092279eeaffb3e25e2bd`.
- Test blob: `7c4a0962b6ebd4d273dca7c512006b83db2d7bf1`.
- Scope remains structural artifact validation; no semantic registry or Recovery authority is introduced.


## 16. Exact NOT_CHECKED-to-limitation diagnostic linkage (2026-12-12)

Amendment 2 §14.7 says each `NOT_CHECKED` object result is permitted only with a corresponding limitation. The previous implementation required a nonempty limitations array, which was too weak: an unrelated limitation could satisfy the check.

The validator now requires each `NOT_CHECKED` result to carry a non-null `diagnostic_code` and consumes one Report limitation with the exact same `diagnostic_code`. The multiset/count behavior prevents one limitation from being reused to justify multiple NOT_CHECKED results. A regression verifies rejection without a limitation, rejection of a mismatched diagnostic, and acceptance of a matching diagnostic.

- Schema blob: `261e7485a38434d1a057669f82e462ebd8d44623`.
- Test blob: `04a404e97c701951b350aabf070bd7e86160f0b6`.
- Tests not run by assistant; owner verification pending.


## 17. Amendment 2 table-level key/constraint consistency (2026-12-12)

The table canonical-definition validator now cross-checks column-level `primary_key_ordinal` metadata against the ordered `PRIMARY_KEY.details.key_terms` projection. Primary-key ordinals must be unique and contiguous from one; no more than one PRIMARY_KEY constraint is allowed; and a nonempty primary-key ordinal projection must have exactly one matching PRIMARY_KEY constraint in the same key order. The check sorts by ordinal, not by table column order.

The foreign-key shape now also rejects `initially_deferred=true` when `deferrable=false`.

Synthetic regressions cover noncontiguous PK ordinals, PK term/column metadata disagreement, and invalid initially-deferred semantics. This is structural consistency only; no DDL parser or SQLite metadata reader was added.

- Schema blob: `ceb41ec292a501f8e81cca5d2d812b0879d93b3a`.
- Test blob: `4a6944545feb63e86992688100cb9efb4ec39448`.
- No tests run by assistant; owner verification pending.


### Fixture alignment follow-up — 2026-12-12

The shared synthetic table fixture was aligned with the new cross-field rule: its declared `primary_key_ordinal=1` now has a matching ordered PRIMARY_KEY constraint in the fixture itself. This avoids tests relying on an internally contradictory canonical definition. The fixture update is included in test blob `766324049f4e317387e014439e7b952d3c46059f` before the later PK regression update; the current test blob after the PK-order correction is `4a6944545feb63e86992688100cb9efb4ec39448`. The owner must run the suite to detect any additional fixture assumptions.


## 18. Amendment 2 clause-to-code matrix (2026-12-12)

Created `DB_IMPL_002_AMENDMENT_2_CLAUSE_TO_CODE_MATRIX_V1.md` mapping §§14.1–14.10 to validator functions, regression test names and intentional fail-closed boundaries. It explicitly separates structural schema acceptance from unavailable G1–G7/G10 registries, DDL parser semantics, runtime SQLite capture, backup-method trust and Authorization authority. The matrix is non-authoritative and does not change Task 038 status. The latest matrix SHA is `fdff13df409461a589b058e159fbbd915be4ff65`. Owner-run tests remain pending.


## 19. Index rowid and Report variance-result consistency (2026-12-12)

- Index term metadata now enforces SQLite's rowid marker rule: `cid=-1` must retain a null `name`, rather than accepting a fabricated ordinary column name.
- An object result marked `EXPLAINED_VARIANCE` must contain at least one variance ID. A Report-level `EXPLAINED_VARIANCE` must contain at least one such object result and may not coexist with non-matching object statuses, failed data/integrity checks, or a non-EXACT baseline.
- Regressions: `test_index_rowid_marker_requires_null_name` and `test_report_explained_variance_requires_matching_variance_evidence`.
- Schema blob: `37a1ca5e6531f35a9b93173bbd3a1be82a2e6f57`.
- Test blob: `68e79d33b9a8926065577a2aef9ee67f05b7fc93`.
- Matrix refreshed; its new blob is reported after verification below. No tests run by assistant.


## 20. Integrity-check FAIL result consistency (2026-12-12)

An `integrity_check` result marked FAIL must now preserve a nonempty row list that is not the successful singleton `["ok"]`. This complements the existing PASS requirement and prevents an internally contradictory status/result pair. Regression: `test_report_integrity_check_fail_requires_non_ok_result_rows`.

- Schema blob: `9d2b331e4ad8a4826950c10767eecf174a7008c6`.
- Test blob: `db12c3e7c06e80efbb0c1559f677b7a3e32ca0ab`.
- Matrix refresh commit: `ec7df2b40664dab3e733449b212add552c8a236c`.
- No tests run by assistant.


## 21. Canonical table test-fixture consistency and final Cycle 02 hashes (2026-12-12)

After adding primary-key cross-checks, the table UNIQUE and FOREIGN_KEY regression fixtures were adjusted so their primary-key ordinal metadata and raw DDL strings no longer contradicted the constraint under test. The initially-deferred negative fixture was likewise made internally coherent except for the exact deferrable/initially-deferred contradiction it is designed to reject.

- Latest schema blob: `9d2b331e4ad8a4826950c10767eecf174a7008c6`.
- Latest schema-test blob: `1ec5c33aa11d8486eafc11e43ec1f825d440dde8`.
- Refreshed matrix commit: `dc611055154f9ce39d0236a2dcf995aa474a1c8a`.
- No tests run by assistant; owner verification pending.


## 22. Latest Amendment 2 matrix and regression blob reconciliation (2026-12-12)

The clause-to-code matrix was refreshed after the final Cycle 02 Report/index consistency changes and table-fixture corrections. Current verified references:
- schema: `9d2b331e4ad8a4826950c10767eecf174a7008c6`
- schema tests: `1ec5c33aa11d8486eafc11e43ec1f825d440dde8`
- matrix: `bad5a96a1790a60c09948c4a366891a3f1123c8c`

This reconciliation updates evidence pointers only. Owner-run tests remain pending.


## 23. Scope reassessment of Task 038 criteria 6 and 7 (2026-12-12)

Created `DB_IMPL_002_CRITERIA_6_7_SCOPE_REASSESSMENT_V1.md` after comparing the exact Task §9.202 acceptance wording with DB-DES-038 and DB-DES-048. The review concludes that external deployment supervisor implementation/telemetry and full semantic-registry-backed VALID are outside Task 038's artifact-only acceptance scope. It proposes criteria 6 and 7 as DONE only after the owner verifies the current code/test revision; it does not change the current official Master Packet status.

- Reassessment SHA: `bebb6c4a9cc2e1fbaf31aae33fc67da1efc04e6a`.
- Current official status remains criteria 2/6/7 PARTIAL; criterion 8 DONE; Task 038 OPEN at 5/8 DONE.


## 24. Final owner verification and Milestone A acceptance (2026-12-12)

The owner reported the exact focused Parser/Schema/Resource-Boundary command passing with **204 passed in 19.57s**. This verifies the current three-module collection only; it is not a full-project or deployment-supervisor run.

Following review of the literal Task 038 acceptance wording in Master Packet §9.202:
- Criterion 2 is DONE: the Amendment 2 §§14.1–14.10 clause-to-code matrix maps the closed-world typed structural contract to validator branches and exact regression names; unsupported semantic registries remain fail-closed.
- Criterion 6 is DONE: production boundary vectors, override resistance, aggregate exhaustion and interruption propagation satisfy the four stated Task bullets. External supervisor deployment and telemetry are outside this artifact-only Task.
- Criterion 7 is DONE: raw bundle parsing, structural cross-artifact bindings, fail-closed behavior and V01–V14 traceability satisfy the stated structural target. Full semantic VALID, trusted Authorization and Recovery are outside Milestone A.
- Criteria 1, 3, 4, 5 and 8 were already formally DONE.

Master Packet §9.220 is the sole authority and records **Task 038 DONE, 8/8**. The task closure does not authorize G1–G7/G10 semantic registry implementation, trusted identity/signature/expiry, Phase B, Final Authorization acceptance, or Operational Recovery.

The assistant did not run tests. At the time of reconciliation, zErrors.md still displayed the superseded 8 failed / 196 passed output; the 204-pass result is based on the owner's explicit report in chat.



## Absorbed source reports — input DTO and admission contracts

The complete Excel temporal audit, canonical input DTO/reader implementation, input selection/admission contract and historical task-redesign experiment are consolidated verbatim. The redesign experiment is retained as historical process evidence only; the Master Packet's current Outcome-first method controls.


---

### Absorbed: DB-AUD-002_REAL_EXCEL_TEMPORAL_AUDIT.md

# DB-AUD-002 — Real Excel Financial Statement Temporal Structure Audit

**Mode:** Report only. No code, tests, database, migration, or workbook changes were made.  
**Inspection date:** 2026-11-08.  
**Source scope:** Only `.xlsx` files in `excel/`; original `.xls` files were not opened.

## Method and scope

Enumerated the `.xlsx` files recursively under `excel/` and inspected each workbook's worksheet names, used dimensions, visibility, merged ranges, hidden row/column flags, formula cells, worksheet text, and temporal/table headers. Loaded formula and cached-value views without evaluating formulas. The workbooks contain no formula cells, no hidden worksheets/rows/columns, and no Excel structured tables; the visible data are laid out as ordinary worksheet cell grids. Each workbook has one visible worksheet named `Recovered_Sheet1`.

The available inventory is small enough to inspect all four files. The file names were treated as labels only. Issuer identity is reported only where the workbook itself supports it; file names, creator metadata, and unrelated subsidiary lists are not treated as proof of issuer identity. Cell text below is transcribed as stored, including Persian script and spelling.

## Inventory and sample selection

| Workbook | Bytes | Worksheet / used dimension | Structural/report-type evidence | Selection |
|---|---:|---|---|---|
| `excel/cheshme.xlsx` | 25,115 | `Recovered_Sheet1`, A1:V222 (222 × 22) | Portfolio statements, realized dividend income, operating/investment income, investment roll-forward and industry summary. | Selected: snapshot/activity tables and narrative temporal disclosures. |
| `excel/fzar.xlsx` | 16,173 | `Recovered_Sheet1`, A1:Z63 (63 × 26) | Monthly activity; production and sales, purchases, energy, foreign currency. | Selected: monthly plus cumulative, adjusted cumulative and prior-year cumulative columns in one table. |
| `excel/fzar2.xlsx` | 69,387 | `Recovered_Sheet1`, A1:Z874 (874 × 26) | Workbook title property: `صورت‌های مالی میاندوره‌ای تلفیقی 6 ماهه منتهی به 1405/03/31 (حسابرسی شده)`; includes income statement, financial position and other appended schedules. | Selected: formal statements with multiple current/comparative dates and distinct period semantics. |
| `excel/samanBank.xlsx` | 41,393 | `Recovered_Sheet1`, A1:M489 (489 × 13) | Workbook title property: `صورت‌های مالی میاندوره‌ای 6 ماهه منتهی به 1405/06/31`; management interpretive report sections include balance-date and six-month periods. | Selected: date-pair columns, multiple independent tables and forecast dates. |

Workbook core properties do not name the reporting company in any of the four cases. Text in `fzar2.xlsx` and `samanBank.xlsx` supports the report types and the latter's banking subject matter, but not a definitive issuer name. `cheshme.xlsx` and `fzar.xlsx` also do not establish the issuer name in the inspected table headers. Thus the company identity is unresolved from these workbooks alone.

## Structural summary

| Workbook | Report type(s) | Temporal structure | Important limitation |
|---|---|---|---|
| `cheshme.xlsx` | Other: investment portfolio / monthly activity disclosure | Opening, change and closing snapshots; named one-month, YTD and prior-year periods in separate income columns; a table also pairs corrected YTD with the month and full prior fiscal year. | Many opening/closing portfolio tables have no explicit date in their own headers. The workbook's narrative/date context is needed. |
| `fzar.xlsx` | Production and Sales; monthly activity schedules | Prior cumulative to 1405/06/31, correction, corrected cumulative to 1405/06/31, one month to 1405/07/30, current cumulative to 1405/07/30, prior-year cumulative to 1404/07/30; further forecast columns. | Comparative columns have different durations/years alongside a single-month column. Product rows include measures as well as monetary values. |
| `fzar2.xlsx` | Income Statement, Balance Sheet / Statement of Financial Position, comprehensive income, and other schedules | Income statement has 1405/03/31, comparative 1404/03/31, and another restated 1404/09/30 column; balance sheet has three point-in-time dates. | A single worksheet combines duration-based and point-in-time statements. “دوره منتهي” by itself does not prove whether a flow is standalone or cumulative. |
| `samanBank.xlsx` | Other: management interpretive report with balance and flow schedules | Date pairs and repeated dates under grouped categories; explicit six-month periods, current/prior-year, estimates, and balance snapshots. | There are many independent tables in one sheet. Some columns combine measurement dates with forecast narrative rather than comparable actuals. |

## Detailed workbook evidence

### `cheshme.xlsx` — portfolio and monthly activity disclosures

**Structure.** `Recovered_Sheet1` is visible, used range A1:V222, with 76 merged ranges. No hidden rows or columns and no formulas. Merged headers include `A9:A10`, `D9:F9`, `G9:I9`, `J9:O9`; later grouped headers include `A107:A109`, `B107:G107`, `H107:K107`, `J108:K108`, `A130:G130` is not merged as a whole, and `A194:V194` contains several grouped header merges. No Excel structured tables were defined.

**Portfolio snapshot/activity table, A9:O32.** Exact top-level headers are `D9='ابتدای دوره'`, `G9='تغییرات'`, `J9='انتهای دوره'`. The second header row has `D10='تعداد سهام'`, `E10='بهای تمام شده'`, `F10='ارزش بازار'`; change measures at G:I; and closing measures at J:O. Representative values: `D12=1437377936`, `E12=5195175`, `F12=34942657`; change `G12=0`, `H12=0`, `I12=6597565`; closing `K12=5195175`, `L12=41540222`, `O12=36345047`. These columns describe within-period movement and beginning/ending positions, not two dated financial-statement balances. Neither start nor end calendar dates are printed in this table. Start/end dates and fiscal year cannot be established from these headers alone; context elsewhere in the workbook identifies a one-month disclosure ending ۱۴۰۵/۰۷/۳۰, but tying this particular table to those dates is contextual inference, not an explicit table label.

**Other portfolio table, A44:K65.** Merged/group headers again divide `D44:E44='ابتدای دوره'`, `F44:G44='تغییرات'`, `H44:J44='انتهای دوره'` (with merged ranges including `D44:E45`, `F44:G45`, `H44:J44`). Example `D46=150`, `E46=15150`, `F46=0`, `G46=0`, `I46=15150`. Dates are absent from the table header. It cannot safely be assigned a precise duration from this table alone.

**Dividend income table, A107:K115.** Rows 107–108 contain multi-row/group headers: `B108='سال مالی شرکت سرمایه پذیر'`, `C108='تاریخ برگزاری مجمع'`, `D108='تعداد سهام در تاریخ مجمع'`, `H108='سود (زیان) هر سهم (ریال)'`, `I108='سود تقسیمی هر سهم (ریال)'`; `J108:K108` is `درآمد حاصل از سود سهام مجمع برگزار شده و سال مالی شناسایی درآمد`. Row 109 provides `J109='۱۴۰۵/۱۲/۲۹'` and `K109='* ۱۴۰۴/۱۲/۲۹'`. These are dates/years associated with dividend recognition buckets, not standalone quarterly periods. The corresponding actual row-level company cells are blank in this sample, while totals appear at `J110=0`, `K110=0`, `J113=0`, `K113=0`. Rows 114–115 separately label `درآمد سود سهام محقق شده از ابتدای سال مالی تا پایان ماه گذشته` and `... تا پایان ماه`; each has 750315 in J. Row 117 explicitly says `کادر توضيحي مربوط به اطلاعات دوره ۱ ماهه منتهي به ۱۴۰۵/۰۷/۳۰`; row 119 says `کادر توضيحي مربوط به اطلاعات تجمعي از ابتداي سال تا پايان تاريخ ۱۴۰۵/۰۷/۳۰`. Those establish one-month and cumulative YTD meanings for the narrative boxes; they do not independently assign dates to all portfolio tables.

**Operating income, A130:G136.** The exact headers are `B130='از ابتدای سال مالی تا پایان دوره منتهی به ۱۴۰۵/۰۶/۳۱'`, `C130='اصلاحات'`, `D130='از ابتدای سال مالی تا پایان دوره منتهی به ۱۴۰۵/۰۶/۳۱ (اصلاح شده)'`, `E130='دوره ۱ ماهه منتهی به ۱۴۰۵/۰۷/۳۰'`, `F130='از ابتدای سال مالی تا پایان دوره منتهی به ۱۴۰۵/۰۷/۳۰'`, and `G130='سال مالی منتهی به ۱۴۰۴/۱۲/۲۹'`. Example row 135: `B135=14983890`, `C135=0`, `D135=14983890`, `E135=4123061`, `F135=19106951`, `G135=36789792`; total row 136: `B136=15792004`, `E136=4123061`, `F136=19915065`, `G136=51024631`. B and D are same-period YTD before/after corrections, E is a one-month flow, F is current fiscal YTD, G is prior full-year comparison. Start dates are not printed. That B+E=F on the total row is consistent with adjacent cumulative periods, but the semantic labels, not arithmetic, establish the period types.

**Investment carrying value table, A138:C148.** `B138='دوره مالی منتهی به ۱۴۰۵/۰۷/۳۰'`, `C138='سال مالی منتهی به ۱۴۰۴/۱۲/۲۹'`; subheader row 139 says `بهای تمام شده` for both. This is a current date and prior fiscal-year-end comparison; `B148=22252437` and `C148=22346983`. The end dates are explicit, but the period represented by carrying values is a snapshot, not a flow duration.

**Other-investment roll-forward, A160:K182.** Merged row 160 headers include `B160='ابتدای دوره'`, `E160='خالص خرید (فروش) طی دوره'`, `H160='انتهای دوره'`; row 161 splits quantities, costs, market value, and movement. Example `B163=403447`, `C163=400000`, `H163=403447`, `I163=400000`, `K163=1421`. Dates are missing in the table. Do not assign a precise beginning/end date or fiscal year from this table alone.

**Industry investment summary, A194:V216 and A217:V222.** In the first table, row 194 groups investee types, row 195 groups `ابتداي دوره`, `تغييرات`, and `انتهاي دوره`, and row 196 identifies measures such as `تعداد شرکت`, `بهاي تمام شده`, and `ارزش بازار`. A second similar block starts at row 217 with headers on rows 218–219. Merges span multiple columns and rows in the same sheet. These are period-relative roll-forwards without explicit dates in the table headers. The summaries confirm that a worksheet can contain multiple tables with repeated but not necessarily date-qualified semantics.

### `fzar.xlsx` — monthly production and sales

**Structure.** `Recovered_Sheet1` is visible, used range A1:Z63. It has 36 merged ranges and no hidden rows/columns or formula cells. The workbook has monthly report title `A3='گزارش فعالیت ماهانه'`. Section `A8='تولید و فروش'`. Header groups are merged: `C10:F10`, `G10:I10`, `J10:M10`, `N10:Q10`, `R10:U10`, `V10:Y10`; the final descriptor `Z10:Z11` is merged.

**Production and sales table, A10:Z31.** Exact temporal headers in row 10:

- `C10='از ابتدای سال مالی تا تاریخ ۱۴۰۵/۰۶/۳۱'` (current-year cumulative through ۱۴۰۵/۰۶/۳۱).
- `G10='اصلاحات'` (adjustment block, not an independent time period).
- `J10='از ابتدای سال مالی تا تاریخ ۱۴۰۵/۰۶/۳۱ (اصلاح شده)'` (restated same YTD period).
- `N10='دوره یک ماهه منتهی به ۱۴۰۵/۰۷/۳۰'` (one-month period ending ۱۴۰۵/۰۷/۳۰).
- `R10='از ابتدای سال مالی تا تاریخ ۱۴۰۵/۰۷/۳۰'` (current-year cumulative through ۱۴۰۵/۰۷/۳۰).
- `V10='از ابتدای سال مالی تا تاریخ ۱۴۰۴/۰۷/۳۰'` (prior-year cumulative through ۱۴۰۴/۰۷/۳۰).
- `Z10='وضعیت محصول-واحد'` is a status descriptor, not a period.

Row 11 defines subcolumns: for C:F, `تعداد تولید`, `تعداد فروش`, `نرخ فروش (ریال)`, `مبلغ فروش (میلیون ریال)`; the adjustment and restated groups have their own subcolumns; N:Q is the one-month group; R:U and V:Y are cumulative groups. Example product row 15 gives `C15=1333`, `D15=1914.87`, `F15=51423`; corrections `G15=0`, `H15=0`, `I15=0`; restated YTD `J15=1333`, `K15=1914.87`, `M15=51423`; one month `N15=955`, `O15=506.36`, `Q15=15824`; current YTD `R15=2288`, `S15=2421.23`, `U15=67247`; prior-year YTD `V15=3445.47`, `W15=4624.25`, `Y15=14000`. On this row, the reported current cumulative quantity/value follows the prior YTD plus the current month values (e.g. `R15=J15+N15`, `U15=M15+Q15`), which corroborates the explicit header labels. It does not establish any start date beyond the phrase “از ابتدای سال مالی”; fiscal year-end is not stated in these columns.

**Additional temporal blocks.** Purchases in A33:T41 have `C33='از ابتدای سال مالی تا تاریخ ۱۴۰۵/۰۶/۳۱'`, `F33='اصلاحات'`, `I33='ازابتدای سال مالی تا تاریخ ۱۴۰۵/۰۶/۳۱ (اصلاح شده)'`, `L33='خرید دوره یک ماهه منتهی به ۱۴۰۵/۰۷/۳۰'`, `O33='مواد اولیه خریداری شده از ابتدای دوره تا پایان دوره منتهی به ۱۴۰۵/۰۷/۳۰'`, and `R33='از ابتدای سال مالی تا تاریخ ۱۴۰۴/۰۷/۳۰'`. Energy in A43:X48 adds a forecast `W43='مانده پیش بینی تا انتهای سال مالی ۱۴۰۵/۰۹/۳۰'`; the current YTD and one-month groups are separated across E:G, N:P, and Q:S, with prior-year date at T43. Currency resources in A50:W57 similarly distinguish current YTD, a one-month date `L50='دوره یکماهه ۱۴۰۵/۰۷/۳۰'`, current YTD, prior-year YTD and a year-end estimate. Hence table-specific group layouts vary even within the same report.

Narrative cells `A60='کادر توضیحات در مورد اصلاحات'`, `A61='کادر توضیحی مربوط به اطلاعات دوره ۱ ماهه منتهی به ۱۴۰۵/۰۷/۳۰'`, and `A62='کادر توضیحی مربوط اطلاعات تجمعی از ابتدای سال تا پایان مورخ ۱۴۰۵/۰۷/۳۰'` reinforce monthly vs cumulative labels. No standalone quarter is shown in this sample. Current/prior comparison is explicitly date-qualified at the cumulative group level; no start day is given.

### `fzar2.xlsx` — formal financial statements and appended schedules

**Structure.** `Recovered_Sheet1` is visible, used range A1:Z874, with 168 merged ranges. No hidden rows/columns or formulas. Its workbook title property identifies a consolidated interim six-month report ending 1405/03/31. There are multiple independent statement blocks on this single worksheet. The formal headers are not consistently merged: `A9:A10` and `E9:E10` are merged, while the date labels in B9:D9 are individual cells.

**Consolidated income statement, A9:E43.** Exact headers at row 9: `B9='دوره منتهي به ۱۴۰۵/۰۳/۳۱'`, `C9='تجديد ارائه شده دوره منتهي به ۱۴۰۴/۰۳/۳۱'`, `D9='تجديد ارائه شده دوره منتهي به ۱۴۰۴/۰۹/۳۰'`, `E9='درصد تغيير'`. Row 10 says `حسابرسی شده` under B, C, D. Example `B12=48780966`, `C12=19317656`, `D12=53952825`; `E12=153`. The workbook title calls the current report six-month, so B's six-month duration is confirmed by workbook metadata plus the statement end date; the header itself does not state the start date. C's same-date prior-year comparative is likely a six-month comparison by context (“تجديد ارائه شده دوره”), but its duration is not written in the cell. D is explicitly a different prior-period end date (۱۴۰۴/۰۹/۳۰), with no duration specified in the row header. It must not be interpreted as a same-duration comparative based on column position. The report does not label standalone quarter values here.

**Comprehensive income statement, A60:E80.** Same three period columns repeat exactly in `B60:D60`, with audit status in row 61. This is a second independent table with the same period structure; representative values `B62=66493934`, `C62=19184881`, `D62=51084741`. The same current/prior duration caveat applies.

**Consolidated statement of financial position, A92:E… (beginning at row 92).** Row 92 says `B92='به تاريخ ۱۴۰۵/۰۳/۳۱'`, `C92='تجديد ارائه شده به تاريخ ۱۴۰۴/۰۹/۳۰'`, `D92='تجديد ارائه شده به تاريخ ۱۴۰۳/۱۰/۰۱'`, `E92='درصد تغيير'`; row 93 has audit status. Example `B96=4980382`, `C96=4292782`, `D96=4292782`. These are point-in-time balances at three distinct dates, not duration flows. Dates are explicit, but duration does not apply. This also shows that “تجديد ارائه شده” columns need not refer to matching year-end dates.

The later worksheet contains additional statement/schedule areas, including statement of changes in equity and cash flows (visible section titles include `صورت جریان های نقدی` at A373/A378). In the cash flow block, `B380='دوره منتهی به۱۴۰۵/۰۶/۳۱'`, `C380='تجدید ارائه شده۱۴۰۴/۰۶/۳۱'`, `D380='درصد تغییر'`, with audit markers at B381/C381 and example `B383=310867468`, `C383=21130489`. The date-bearing statement header is at A380:D381; the precise start date is not supplied in the visible period labels, and the workbook's title period end differs from this appended block's date, so it cannot be assumed these appended schedules all share the title period. This is a strong example of needing local-table evidence rather than workbook-level defaults.

### `samanBank.xlsx` — management interpretive report schedules

**Structure.** `Recovered_Sheet1` is visible, used range A1:M489, with 103 merged ranges. No hidden rows/columns and no formulas. Workbook title property gives an interim six-month report ending 1405/06/31. It contains multiple independent tables and narrative sections; its first section is `A3='خلاصه اطلاعات گزارش تفسیری - صفحه 1'`. No Excel structured tables are defined.

**Loan balances, A11:K27.** Row 11 repeats date pairs by aging category: `B11='در تاریخ ۱۴۰۴/۱۲/۲۹'`, `C11='در تاریخ ۱۴۰۵/۰۶/۳۱'`; same pair at D:E, F:G, H:I and J:K. Row 12 groups each pair under `جاری`, `سررسید گذشته`, `معوق`, `مشکوک الوصول`, `جمع` through merges B12:C12, D12:E12, F12:G12, H12:I12, J12:K12. Example non-current loans `B14=3893946956`, `C14=5269432573`, and total `J14=3941336975`, `K14=5317234439`. These are two balance dates separated by about six months (dates explicit); the table is not a flow statement.

**Deposits, A39:F49.** Row 39 groups `B39:C39='مانده سپرده ها'`, `D39:E39='متوسط نرخ سود مانده سپرده ها'`, and F as forecast narrative. Row 40 separates each metric by `در تاریخ ۱۴۰۴/۱۲/۲۹` and `در تاریخ ۱۴۰۵/۰۶/۳۱`. Example `B42=2336402133`, `C42=2924929498`. Balance dates are explicit. F's narrative describes management expectations and is not a numerical period column.

**Off-balance sheet items, A52:F58.** Row 52 contains two side-by-side sets: A:B:C and D:E:F, each with date labels `۱۴۰۵/۰۶/۳۱` and `۱۴۰۴/۱۲/۲۹` under different obligation descriptions. Example `B53=81068897`, `C53=47501877`, `E53=81068897`, `F53=47501877`. Independent left/right tables share one worksheet row but describe different obligation groups.

**Six-month management KPIs, A70:D81 and A75:D80.** `B70='در تاریخ ۱۴۰۵/۰۶/۳۱'`, `C70='در تاریخ ۱۴۰۴/۰۶/۳۱'`, `D70='برآورد در تاریخ ۱۴۰۵/۱۲/۲۹'`: balance-date counts plus future estimate. At row 75, `B75='دوره ۶ ماهه منتهی به ۱۴۰۵/۰۶/۳۱'`, `C75='دوره ۶ ماهه منتهی به ۱۴۰۴/۰۶/۳۱'`, `D75='برآورد تغییر روند در دوره ۶ ماهه منتهی به ۱۴۰۵/۱۲/۲۹'`. These are explicit six-month current/prior-year flow periods and a forecast narrative/period. Example amounts `B76=49624172`, `C76=23107577`; `B79=56600082`, `C79=32115462`.

**Income from facilities/deposits, A85:F105.** Row 85 contains current and prior periods (`B85='دوره ۶ ماهه منتهی به ۱۴۰۵/۰۶/۳۱'`, `D85='دوره ۶ ماهه منتهی به ۱۴۰۴/۰۶/۳۱'`) interleaved with average-rate columns (`C85`, `E85`) and forecast narrative in F. This is a multi-measure header, not a simple contiguous set of period columns. Example `B87=12849695`, `D87=6871282`.

**Investment income, A107:D111.** `B107='دوره ۶ ماهه منتهی به ۱۴۰۵/۰۶/۳۱'`, `C107='دوره ۶ ماهه منتهی به ۱۴۰۴/۰۶/۳۱'`, `D107='برآورد تغییر روند در دوره ۶ ماهه منتهی به ۱۴۰۵/۱۲/۲۹'`. Examples: `B108=11253110`, `C108=2536016`. Explicit six-month flow comparison plus forecast.

**Investee-company returns, A124:J134.** Top-level dates grouped as `C124:F124='دوره ۶ ماهه منتهي به ۱۴۰۵/۰۶/۳۱'` and `G124:I124='دوره ۶ ماهه منتهي به ۱۴۰۴/۰۶/۳۱'`; row 125 defines ownership, carrying cost, investee fiscal year, and income. Example `F128=0`, `I128=0`, with investee-year-end date `E128='۱۴۰۵/۰۹/۳۰'`. Current and prior six-month columns are explicit; investee year end is a separate attribute and must not be mistaken for the data column's end date.

**Other income/expense, A137:C146.** Row 137 uses point dates `B137='۱۴۰۵/۰۶/۳۱'`, `C137='۱۴۰۴/۰۶/۳۱'`; it is less clear from the header alone whether these values are snapshot balances or period flows. The section label at A135 is `سایر درآمدها و هزینه های عملياتي`, which indicates flow semantics, while date-only labels omit `دوره منتهی به`. This is an example where nearby table/section context is needed and a strict date-header parser would misclassify or leave unresolved.

Other later sections list subsidiary/associate information and dates for each investee's fiscal year, inclusion/exclusion, and status; these dates are entity attributes, not column periods. The worksheet title says page 1 while the sheet holds numerous later sections. This confirms that multiple report pages/sections and unrelated date meanings coexist in one worksheet.

## Answers to critical questions

**A. Are temporal headers consistent across companies and statement types?** No. Examples range from merged beginning/change/ending labels (`cheshme.xlsx`, D9/J9), explicit current-month and cumulative date phrases (`fzar.xlsx`, N10/R10), formal flow-period and restatement columns (`fzar2.xlsx`, B9:D9), and repeated balance-date pairs by category (`samanBank.xlsx`, B11:K12).

**B. Can each value's period be determined from its column header alone?** Sometimes. Explicit labels determine the period kind and end date for `fzar.xlsx` monthly/YTD columns and `samanBank.xlsx` six-month KPIs. Snapshot tables often give only dates or only beginning/ending semantics. The `fzar2.xlsx` income statement's start date is absent, and the appended cash flow end date differs from the workbook title. Local context and, at times, external report metadata would be required; absent that, retain unresolved.

**C. Can one table contain different durations or semantics?** Yes. `fzar.xlsx` row 10 combines YTD through two dates, an adjustment block, one month, prior-year YTD and forecast/status data. `samanBank.xlsx` rows 70/75 and 85 mix balance dates, six-month flows, rates, and forecast narrative. `fzar2.xlsx` has two prior comparative dates in the same income statement, and a separate balance sheet uses three snapshots.

**D. Can standalone-quarter and cumulative/YTD values be distinguished reliably?** Only when explicit wording says so. `fzar.xlsx` says `دوره یک ماهه` versus `از ابتدای سال مالی`; `cheshme.xlsx` similarly labels one month and cumulative information. No sample establishes a generic rule for unlabeled tables, and none demonstrates an explicit standalone-quarter column. Do not infer quarter semantics from publication frequency or column order.

**E. How are current-year and prior-year comparative columns represented?** Several forms occur: explicit prior-year cumulative ending on the same calendar date (`fzar.xlsx`, V10); same-length named six-month current/prior columns (`samanBank.xlsx`, B75/C75); restated prior-year period columns (`fzar2.xlsx`, C9); same-period prior full fiscal year alongside monthly/YTD (`cheshme.xlsx`, G130); and date-paired point-in-time balances (`samanBank.xlsx`, B11/C11). They are not interchangeable.

**F. Are there tables without explicit temporal headers?** Yes. Portfolio roll-forward tables use `ابتدای دوره`/`انتهای دوره` without dates (`cheshme.xlsx`, A9:O32; A160:K182; A194:V216). Some tables use section context or plain date values without “period ending” wording (`samanBank.xlsx`, A137:C146).

**G. Are temporal headers merged or split across rows?** Both. `cheshme.xlsx` uses multi-column merges and nested header rows, including A9:A10 and D9:F9. `fzar.xlsx` merges date headings across measure subcolumns, then lists the measure headers in row 11. `fzar2.xlsx` has a merged label in column A across rows 9–10 but separate period cells. `samanBank.xlsx` merges category labels over date-pair subcolumns (B12:C12 etc.).

**H. Can one worksheet contain multiple independent tables with different period structures?** Yes, in all four. Particularly clear in `cheshme.xlsx` (portfolio snapshots, dividends, income flows, investment values) and `samanBank.xlsx` (loan balances, deposits, off-balance items, KPIs, income and investee schedules).

**I. Does the same workbook contain multiple worksheets representing periods/types?** No for these samples: each has exactly one worksheet, `Recovered_Sheet1`. However, that single sheet contains multiple statement types/period structures. No conclusion about multi-sheet source reports can be made from these four files.

**J. Can a one-period-per-report ingestion assumption correctly represent these samples?** No, if it assigns one period to all values in each workbook/report. It would collapse distinct periods within one table and across sections, including month vs YTD vs prior YTD in `fzar.xlsx`, balance snapshots vs flows in `samanBank.xlsx`, and restated/multiple comparative dates in `fzar2.xlsx`. A report-level primary period may be stored as metadata, but value-level period semantics must be retained for every table/column. Unresolved semantics should be quarantined rather than assigned by heuristic.

## Safe automation and unresolved cases

Safe to automate when an exact header explicitly specifies a date and period kind, with the relevant measure-column mapping intact: for example `دوره یک ماهه منتهی به ...`, `از ابتدای سال مالی تا تاریخ ...`, or `دوره ۶ ماهه منتهی به ...`. Keep adjustments and restated values distinct, and treat point-in-time `به تاريخ` / `در تاریخ` headers as snapshots rather than durations. Repeated grouped date pairs must remain attached to their group labels.

Reject or quarantine period assignments when only `ابتدای دوره` / `انتهای دوره` is present without a date; when a plain date's role is ambiguous; when the workbook title conflicts with a local section date; or when a comparative column's duration/start date is unstated. Do not derive standalone versus cumulative status from column order, arithmetic coincidence, or monthly publication cadence. Dates in investee metadata, forecast narratives, and footnotes must not be silently treated as table periods.

Unresolved from these samples: definitive issuer identity for each workbook; exact fiscal-year start dates for YTD headers; whether `fzar2.xlsx` comparative D9 is a comparable duration (only its end date is explicit); the temporal assignment for undated opening/closing portfolio tables; and the exact accounting period represented by some date-only sections in `samanBank.xlsx`. The samples do not show a clearly labeled standalone quarter.

## Exact inspection list

All workbooks were structurally scanned over their full used ranges (including cell values, merged ranges, hidden state and formula presence). Focused temporal evidence was read in these worksheet ranges:

- `excel/cheshme.xlsx` — `Recovered_Sheet1`: full used range A1:V222; focused tables A9:O32, A44:K65, A107:K119, A130:G148, A160:K182, A194:V216, A217:V222.
- `excel/fzar.xlsx` — `Recovered_Sheet1`: full used range A1:Z63; focused tables A10:Z31, A33:T41, A43:X48, A50:W57, A60:A63.
- `excel/fzar2.xlsx` — `Recovered_Sheet1`: full used range A1:Z874; focused statement ranges A9:E43, A60:E80, A92:E112, and cash flow header/evidence A373:D421.
- `excel/samanBank.xlsx` — `Recovered_Sheet1`: full used range A1:M489; focused ranges A11:K27, A39:F49, A52:F58, A70:D81, A85:F105, A107:D111, A124:J134, A135:C146.

No workbook contents were modified.



---

### Absorbed: DB_ING_001_CANONICAL_INPUT_DTO_IMPLEMENTATION.md

# DB-ING-001 / Task 014 — Canonical input candidate boundary

**Date:** 2026-11-20  
**Status:** DONE — contract level. The immutable candidate builder, the settled numeric and digest contracts, and an authenticated approval resolver shared with the transactional writer are all in place. Physical persistence against a real database was not executed here; the writer connection remains contract-only.

## Implementation

Added `src/ingestion/excel/canonical_input.py`. `CanonicalInputCandidate` is a frozen, transient DTO containing company, report type/version, exact approved template identity/version/hash, source workbook SHA-256, matched worksheet identity and source coordinate/unique extraction owner, literal/native numeric state, Metric, optional approved label/header, `Decimal` value, source unit/currency/scale, Jalali period endpoints and temporal type/basis, approved dimension/value identities, and the exact approval references supplied for each selection.

`build_candidate` is a pure boundary. It requires a successful deterministic template match and matching source hash, an exact coordinate with exactly one explicitly owned extraction range, explicit unique approval selections for semantic references, exact Jalali dates, and explicit duration basis. Literal text follows invariant ASCII Decimal syntax. Native integer cells are converted directly to `Decimal(int)` without passing through float; native floats are rejected with `SOURCE_FLOAT_PRECISION_UNAVAILABLE` because their original lexical representation is unavailable. Literal text, native integers, native floats, blank cells, and zero remain distinct; explicit text or integer zero stays zero. No implicit dimensions, units, currencies, scales, periods, or Metric mappings are created.

The matcher result includes matched worksheet identity and `owned_coordinate_map`. Table/partition broad bounds do not grant extraction ownership. Unowned and explicitly excluded coordinates have no eligible owner; overlaps between owned ranges or with excluded ranges reject the match. No observation DTO or Reader behavior was rebuilt, and `dto.py` was not changed because its existing `CellValueKind.PRESENT_NUMBER` already distinguishes native numbers. No ORM, schema, migration, database, financial workbook, Parsian mapping, writer, or activation path was changed.

## Validation evidence

Command:

```powershell
.\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_task014_20261120 src/tests/test_excel_canonical_input.py src/tests/test_excel_source_reader.py src/tests/test_excel_observation_dto.py src/tests/test_excel_template_matching.py
```

Actual final output: `51 passed in 1.55s` (exit code 0).

Correction regression command:

```powershell
.\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_task014_correction_20261120 src/tests/test_excel_canonical_input.py src/tests/test_excel_template_matching.py
```

Actual final correction output: `26 passed in 1.61s` (exit code 0).

The focused tests cover INSTANT, DURATION/YTD, DURATION/STANDALONE, missing/ambiguous/unapproved mappings, missing required semantic values, missing/invalid dates and period ranges, duration-basis rules, blank versus zero, high-precision Decimal preservation, exact native integer and native zero support, native float rejection, approval-reference retention, missing coordinates/provenance, unsupported numeric syntax, unique coordinate ownership, excluded/unowned/ambiguous ownership, dimensions, and source-hash mismatch. Fixtures use clearly synthetic identities solely for tests; none are approved production mappings.

`git diff --check` was also attempted. It reported existing trailing whitespace in the pre-existing modified `prompt.md`; that user-modified file was not changed for this task. A matcher file line-ending normalization notice was also emitted by Git.

## Remaining acceptance gaps

The input Reader contract preserves all populated cells as literal text, including Persian digits and separators. This builder deliberately accepts only invariant ASCII decimal syntax because no approved locale-specific numeric parser contract/catalog was supplied. Also, the repository has no authoritative runtime resolver/catalog that can establish that a caller's `ApprovedSelection` corresponds to a real approved Metric, unit, currency, scale, period, or dimension mapping. The DTO boundary validates explicit approval evidence fields and uniqueness claims but cannot independently authenticate an external approval catalog. Synthetic unit tests do not establish production template or semantic approval. For these reasons Task 014 is **PARTIAL**, not DONE.

## Changed files

- `src/ingestion/excel/canonical_input.py` (new)
- `src/ingestion/excel/deterministic_matcher.py`
- `src/tests/test_excel_canonical_input.py` (new)
- `src/tests/test_excel_template_matching.py`
- `database/reports/DB_ING_001_CANONICAL_INPUT_DTO_IMPLEMENTATION.md` (new)
- `database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md`
- `reply.md`

`src/ingestion/excel/dto.py` was inspected and left unchanged; it already exposes native `int | float` numeric observations and a distinct blank kind.

No real workbook was processed and no database was opened.


## Follow-up — controlled report-type contract (PROMPT 12, 2026-12-04)

The runtime report-type whitelist is now defined in `src/ingestion/excel/report_types.py` and accepts exactly `MONTHLY_ACTIVITY` and `PERIODIC_FINANCIAL`. Canonical admission uses the shared predicate and rejects unsupported report types with `REPORT_TYPE_UNSUPPORTED`. The template catalog/repository also consume the same runtime whitelist. The focused contract test module additionally verifies the writer's independent rejection boundary.

Owner-run command: `python -m pytest src/tests/test_report_type_contract.py -q` — **25 passed in 1.57s**. This verifies the focused runtime contract only; it does not close this task's separate locale-aware numeric parsing or authenticated production semantic/template resolution gaps. Task 014 remains **PARTIAL**. SQL migration constraints remain separately declared and require parity review; no migration or database was run.


## Follow-up — authenticated approval resolver wired into the adapter (Task 014B, 2026-12-05)

The adapter previously accepted an optional `approval_validator` callable but nothing in the production path supplied one, so `ApprovedSelection` evidence was only checked structurally. Task 014B supplies a real resolver and makes both entry points share one approval boundary.

**1. Single boundary.** `resolve_plan_approvals(session, plan, metadata)` in `src/ingestion/canonical_writer.py` remains the only approval boundary. The new gate does not reimplement any scope, binding or calendar logic; it calls that function. The writer's own `ingest_excel_source` and the adapter therefore authenticate approvals against exactly the same code, so a plan the adapter accepts cannot be rejected by the writer for a different approval reason (or vice versa).

**2. New module `src/ingestion/excel/approval_gate.py`.** `ApprovalGate(session_factory, metadata)` is a frozen dataclass whose `__call__(plan)` opens one short session inside `session.begin()`, invokes the shared boundary, and returns `None` on success. It owns no session and persists nothing: no commit, no rollback, no audit row, no catalog write. The writer module is imported lazily inside `__call__` because the writer already imports the adapter lazily; a module-level import would create a cycle.

**3. Stable, payload-free failures.** Writer rejections (`CanonicalWriteError`) are re-raised as `ApprovalGateError` carrying only `.code`; the original exception is chained as `__cause__`. Unexpected exceptions are deliberately not converted, so an infrastructure fault can never masquerade as an approval rejection. The adapter maps any gate failure to a diagnostic using `exc.code`, falling back to `APPROVAL_CATALOG_VALIDATION_FAILED` only when the exception carries no code.

**4. Construction validation.** `build_approval_gate(session_factory, metadata)` rejects a non-callable factory with `APPROVAL_SESSION_FACTORY_INVALID` before it inspects metadata, and a `None` metadata with `APPROVAL_METADATA_MISSING`. Construction opens no session.

**5. Writer wiring.** `ingest_excel_source` now builds the gate with `build_approval_gate(session_factory, metadata)` and passes it as `approval_validator` to `adapt_excel_source`. The metadata object is the same `ReportWriteMetadata` later handed to `write_canonical_plan`, so the adapter and the writer cannot disagree about scenario, version number or publication time.

**6. Scope coverage.** Because the gate delegates, every approval kind the writer resolves is authenticated on the adapter path too: `company`, `industry`, `report_type`, `report_version`, `metric`, `source_unit`/`source_currency`/`source_scale` (via the `unit`/`currency`/`scale` aliases), `period_mapping`, `source_label`, `source_header`, `dimension`/`dimension_value`, `other_metric_rule`, `zero_fallback_rule`, `template`, `scenario` and `extraction_standard`. A `zero_fallback_rule` reference is mandatory for any fact whose `value_origin` is `ZERO_FALLBACK`, and a real zero never requires one.

**7. Regression coverage.** `src/tests/test_approval_gate.py` pins construction order, frozen gate identity, single-session/single-transaction behaviour, absence of commit/rollback, unchanged forwarding of plan and metadata, payload-free code forwarding for sixteen writer codes, non-masking of unexpected errors, and session closure on rejection. The writer module is stubbed in those tests, so no database, migration or DB file is involved.

### Evidence (Task 014B)

`python -m py_compile` succeeded on `src/ingestion/excel/approval_gate.py` and `src/ingestion/canonical_writer.py`; `ast.parse` succeeded on the new test module. The suite was **not executed** here, per the PROMPT 12 constraint, so no pass count is claimed.

### Changed files (Task 014B)

- `src/ingestion/excel/approval_gate.py` (new)
- `src/ingestion/canonical_writer.py`
- `src/tests/test_approval_gate.py` (new)
- `database/reports/DB_ING_001_CANONICAL_INPUT_DTO_IMPLEMENTATION.md`

Task 014 is now **DONE at the contract level**: the numeric and digest contracts are settled and the adapter authenticates approvals through the same boundary as the writer. What remains outside this task is unchanged and explicitly not claimed: physical persistence against a real database was never executed here, the writer connection is contract-only, and no migration, ORM or schema change was made.

## Follow-up — binding numeric and digest contracts (Task 014A, 2026-12-05)

The owner issued six binding decisions that close the previously open locale-aware numeric parsing question and the SHA-256 case question. They are implemented in `src/ingestion/common/financial_numbers.py` and `src/ingestion/common/sha256.py` and are recorded here as the authoritative contract; no later change may reopen them without a new owner decision.

**1. Accounting parentheses.** Exactly one balanced pair of ASCII parentheses `(` `)` around the token means a negative value: `(123)` → `-123`, `(123.45)` → `-123.45`, `(1,234,567.89)` → `-1234567.89`. `(0)` and `(0.00)` are numeric zero; they need not preserve a negative-zero sign, and the raw source token is retained verbatim in provenance. The following are rejected with `INVALID_NUMERIC_TOKEN`: `(-123)`, `(+123)`, `(123`, `123)`, `((123))`, `()`, `( )`. No sign character may appear inside the pair.

**2. Edge trimming.** Only four characters may be trimmed from either edge: U+0020 SPACE, U+0009 TAB, U+00A0 NO-BREAK SPACE, U+202F NARROW NO-BREAK SPACE. Trimming is implemented by an explicit allowlist loop (`_trim_edges`), never by `str.strip()`, so U+000B, U+001C–U+001F, U+2007 and similar characters are not silently removed. Internal whitespace of any kind, NBSP/NNBSP, LRM, RLM, ZWNJ, ZWJ, bidi controls and other invisible characters are rejected inside a token. `source_token` always holds the original untrimmed value.

**3. `source_kind` precedence.** `source_kind` is validated first, before blank detection. An invalid kind combined with `None` or an empty/whitespace-only token yields `INVALID_SOURCE_KIND`; a valid kind (`TEXT` or `NUMERIC`, exact and case-sensitive) with such a token yields `BLANK`. Only `TEXT` and `NUMERIC` are accepted; the precedence is pinned by tests.

**4. Real zero.** A real zero is never reported as `ZERO_FALLBACK`. `NUMERIC_ZERO` and `TEXT_ZERO` remain distinct value kinds, `(0)`/`-0`/`0.00` canonicalise to unsigned zero via `copy_abs()`, and `ZERO_FALLBACK` may only be applied by an explicit approved zero-fallback rule at the approval boundary. Integer storage and `ROUND_HALF_UP` quantisation are unchanged.

**5. SHA-256.** Digests are case-insensitive on input: lowercase, uppercase and mixed-case 64-character hex strings are all valid. A value of any other length, or containing a non-hex character, is rejected. There is a single shared validation and canonicalisation module, `src/ingestion/common/sha256.py`, exposing `normalize_sha256` (lowercase or `None`) and `is_sha256`. The canonical internal form is lowercase. The Reader adapter, canonical input builder, canonical admission, deterministic matcher and canonical writer all call these functions; no layer keeps a private regex or a bare `.lower()` comparison, so a digest accepted by one layer cannot be rejected by another.

**6. Regression coverage.** Nine isolated test groups pin the numeric contract — parentheses, edge-trim allowlist, internal/invisible characters, `source_kind` precedence, real-zero classification, separators, digit scripts, float/object rejection, scale preservation, provenance and result immutability — plus a separate group for the SHA-256 contract. Tests are pure: no database, workbook or session is opened, and `tehran_stock.db` is never touched.

### Evidence

`python -m py_compile` and `ast.parse` were run on every changed module and on both new test modules; all succeeded. Per the PROMPT 12 constraint the test suite was **not executed** in this environment, so no pass count is claimed here for the new modules. The earlier owner-run counts above remain the only executed evidence.

### Changed files (this follow-up)

- `src/ingestion/common/financial_numbers.py`
- `src/ingestion/common/sha256.py` (new)
- `src/ingestion/excel/adapter.py`
- `src/ingestion/excel/canonical_input.py`
- `src/ingestion/excel/deterministic_matcher.py`
- `src/ingestion/canonical_admission.py`
- `src/ingestion/canonical_writer.py`
- `src/tests/test_financial_numbers.py`
- `src/tests/test_sha256_contract.py` (new)
- `database/reports/DB_ING_001_CANONICAL_INPUT_DTO_IMPLEMENTATION.md`

Task 014 remains **PARTIAL** at the time of Task 014A: the numeric and digest contracts were settled, but the authenticated production semantic/template approval resolver (Task 014B) was not yet wired into the adapter, so approval evidence was still validated structurally rather than authenticated. No migration, database, ORM or schema change was made. Task 014B closes that wiring gap — see the follow-up below.

## Final closure reconciliation — 2026-12-07

**Task 014 / DB-ING-001: DONE (candidate/DTO boundary).** This addendum supersedes earlier historical paragraphs that still called the task PARTIAL. The locale-aware Decimal parser is implemented in `src/ingestion/common/financial_numbers.py`; the candidate builder validates exact source/coordinate/period provenance; and the adapter/Writer approval path authenticates active exact-scope approvals through `src/ingestion/approval_catalog.py`. Owner-run focused evidence is recorded above (51 passed, 26 passed, and the shared 36-pass run). Production workbook mapping and Template deployment are explicitly outside Task 014 and remain in Tasks 016 and 033. No operational database or migration acceptance is claimed.



---

### Absorbed: DB_ING_005_EXCEL_SOURCE_READER_IMPLEMENTATION.md

# DB-ING-005 — Excel Source Reader Implementation

**Date:** 2026-11-15  
**Status:** DONE — implementation and owner-run DTO/reader validation passed.  
**Task:** 032  
**Related:** DB-ING-004 / Task 031; DB-DES-007; DB-AUD-008; DB-DES-006.

## 1. Scope

Implement the V1 read-only adapter that converts one immutable XLSX byte sequence into the transient DTO envelope defined by DB-ING-004. The source contract is text-only: every populated cell must be literal text, with blanks kept distinct. The reader must not interpret financial meaning.

Implemented files:

- `src/ingestion/excel/reader.py`
- `src/ingestion/excel/__init__.py`
- `src/tests/test_excel_source_reader.py`

No ORM, schema, migration, database data, canonical writer, or persistence behavior was changed.

## 2. Public API

- `read_excel_source(source, *, source_ref=None, file_name=None, config=None)`
  - Accepts immutable bytes-like input or a filesystem path.
  - Reads one `.xlsx` source.
  - Returns a `WorkbookObservation` when the text-only contract is satisfied.
  - Raises `ExcelSourceContractError` for populated non-text/error cells. The exception exposes the complete `observation`, including every violation and its cell coordinate, so the caller can reject the entire report.
  - Raises `ExcelSourceReadError` for invalid packages, unsupported extensions, unreadable workbooks, and resource-limit violations.
- `read_excel_file(path, ...)`: path-oriented convenience wrapper.
- `ExcelReaderConfig`: explicit resource/provenance configuration.

The public API and exception/configuration types are exported from `src/ingestion/excel/__init__.py`.

## 3. Reader behavior

### 3.1 Source identity and provenance

- Reads path input as bytes once; byte input is copied to immutable `bytes`.
- Computes SHA-256 over the exact bytes passed to the reader.
- Records byte length, optional source reference, optional filename, reader package version, profile name/version, and DTO schema version.
- Accepts `.xlsx` only; it does not resolve external links or execute workbook content.

### 3.2 Workbook and worksheet structure

- Uses openpyxl normal mode with `read_only=False`, `data_only=False`, and `keep_links=False`.
- Preserves worksheet order, literal names, visibility state, merged ranges, workbook date-system metadata, and selected workbook properties.
- Computes a bounded used range from populated/styled cells and merged-range bounds.
- Produces ordered row and column observations with references to observed cells.
- Preserves sparse cell observations: ordinary unstyled empty cells are not materialized; blank cells inside merged ranges and styled blank cells are retained as structurally relevant blanks.
- Declared Excel structured tables are represented as resolved table observations, including bounds and header-row presence.

### 3.3 Text-only enforcement

- Literal string cells are copied exactly to `text_value`; no trimming, digit conversion, separator normalization, parsing, date conversion, or unit conversion occurs.
- Blank cells remain `BLANK`; no blank is converted to empty text or zero.
- Numeric, boolean, date-typed, formula, and other populated non-text cells are retained as `UNEXPECTED_NON_TEXT` with an error diagnostic.
- Excel error cells are retained as `ERROR_VALUE` with their literal error token and an error diagnostic.
- The reader scans the workbook and collects all violations before raising one `ExcelSourceContractError`. The attached observation is diagnostic evidence only; it is not an accepted report and must not be persisted.
- No formula evaluation or cached-value fallback exists.

Stable diagnostic codes currently implemented:

- `EXCEL_TEXT_ONLY_NON_TEXT_CELL`
- `EXCEL_TEXT_ONLY_ERROR_CELL`

Stable fatal read codes include:

- `EXCEL_INVALID_PACKAGE`
- `EXCEL_UNSUPPORTED_EXTENSION`
- `EXCEL_WORKBOOK_UNREADABLE`
- `EXCEL_WORKBOOK_STRUCTURE_UNREADABLE`
- `EXCEL_FILE_SIZE_LIMIT_EXCEEDED`
- `EXCEL_UNCOMPRESSED_SIZE_LIMIT_EXCEEDED`
- `EXCEL_PACKAGE_MEMBER_LIMIT_EXCEEDED`
- `EXCEL_WORKSHEET_LIMIT_EXCEEDED`
- `EXCEL_CELL_SCAN_LIMIT_EXCEEDED`

## 4. Resource guardrails

Default `ExcelReaderConfig` limits:

| Limit | Default |
|---|---:|
| Compressed source file | 25 MiB |
| Sum of worksheet rectangular scan areas | 500,000 cells |
| Worksheet count | 100 |
| XLSX ZIP member count | 10,000 |
| Uncompressed package size | 250 MiB |

The first three reader limits are configurable through `ExcelReaderConfig`. ZIP package member and uncompressed-size limits are fixed defensive preflight bounds in this increment.

These values are provisional safety guardrails, not measured capacity guarantees. The largest workbook range documented in the current Markdown evidence is approximately 22.7k cells; the owner-run synthetic benchmark covered 120,006 non-empty cells in a six-column sheet. The 500,000 rectangular-cell default provides headroom over those observations, but the actual source XLSX files have not been directly inspected by the assistant. Resource limits must be revisited if representative owner-run source workbooks exceed them.

## 5. Table-region boundary

This increment recognizes **explicit Excel structured tables only**. It does not attempt to infer visual financial table regions from blank rows, merged headings, styles, borders, or text patterns.

The five Markdown-audited source examples contain multiple independent visual tables within a worksheet and do not report structured Excel tables. Therefore, treating a whole used range as one financial table would be incorrect, while inventing segmentation rules without direct source evidence would be unsafe.

Visual table-region candidate detection is deliberately separated into **DB-ING-006 / Task 033**. That task must use deterministic conservative evidence, preserve ambiguous boundaries, and must not assign financial semantics. Until it is implemented, the reader's `tables` collection contains only declared structured tables; the worksheet used range is not represented as a financial table.

## 6. Owner-run tests

Added `src/tests/test_excel_source_reader.py` covering:

- exact Persian text and source fingerprint;
- worksheet order, visibility, merged ranges, and used-range bounds;
- blank merged cells and sparse blank handling;
- numeric, boolean, formula, and Excel error rejection;
- collection of multiple violations before whole-workbook rejection;
- deterministic repeated observations from identical bytes;
- malformed package rejection;
- configurable cell-scan limit;
- declared structured-table observation.

The assistant did not execute tests. Owner command:

```powershell
pytest src/tests/test_excel_source_reader.py -q
```

The existing DTO test module remains:

```powershell
pytest src/tests/test_excel_observation_dto.py -q
```

## 7. Acceptance status

| Requirement | Status |
|---|---|
| Read-only openpyxl normal-mode XLSX reader | Implemented |
| Source SHA-256 and reader provenance | Implemented |
| Worksheet order/name/visibility and merged ranges | Implemented |
| Sparse exact-text cell observations | Implemented |
| Explicit relevant blank observations | Implemented |
| Whole-file text-only rejection with all cell diagnostics | Implemented |
| Declared structured Excel table observations | Implemented |
| Visual financial table-region segmentation | Deferred to Task 033 |
| Owner-run tests | Authored; execution pending |
| Direct source-XLSX validation | Not performed by assistant; owner workflow/evidence required |

**Current Task 032 status: PARTIAL.** Do not mark complete until the owner-run reader tests pass and any failures are resolved. Task 033 is the next independent increment for visual table-region detection.

No tests were run by the assistant. No dependency was installed or changed. No ORM/schema/migration/data was modified.


## 7. Owner-run validation result and corrective change (2026-11-15)

The owner ran the combined command:

```powershell
pytest src/tests/test_excel_observation_dto.py src/tests/test_excel_source_reader.py -q
```

Result: **21 passed, 5 failed**. All five failures shared one root cause: `DiagnosticSeverity` was referenced while creating non-text/error diagnostics in `reader.py`, but the enum had not been imported from the DTO module. This raised `NameError` before the intended whole-workbook contract exception could be constructed; the tests therefore exposed a real implementation defect in the rejection/diagnostic path, not five independent behavioral defects.

**Correction applied:** added the missing `DiagnosticSeverity` import to `src/ingestion/excel/reader.py`. No behavior or contract was otherwise changed. Task 032 remains PARTIAL until the owner reruns the same combined command and reports a clean result. The assistant did not execute tests.


## 8. Final owner-run validation (2026-11-15)

After the missing `DiagnosticSeverity` import was corrected, the owner reran:

```powershell
pytest src/tests/test_excel_observation_dto.py src/tests/test_excel_source_reader.py -q
```

**Result: 26 passed in 1.35s.** This validates the DTO and reader behaviors covered by the combined test modules, including the diagnostic/rejection path that previously failed. Task 032 / DB-ING-005 is DONE. The assistant did not execute tests. Validation against additional real source workbooks and possible later tuning of provisional resource limits remain broader workflow checks; they do not block completion of this implementation increment.

**Next task:** Task 033 / DB-ING-006 — conservative visual financial table-region detection within a worksheet.



---

### Absorbed: DB_STD_004_INPUT_SELECTION_AND_FRONTEND_ADMISSION_CONTRACT.md

> **Historical reference/status as of 2026-11-21:** Any PDF extraction implementation, test command, corpus, or pre-retirement status described here is superseded. Excel/CSV are the supported file inputs, and CODAL PDF extraction is retired. See database/reports/DB_CODAL_RETIRE_001_EXCEL_CSV_ONLY_RETIREMENT.md.

# DB-STD-004 — قرارداد انتخاب نوع ورودی و پذیرش فرانت‌اند

**تاریخ:** 2026-11-19  
**وضعیت:** DONE — قرارداد منطقی انتخاب ورودی و admission فرانت‌اند تثبیت شد؛ پیاده‌سازی UI و اتصال به سرویس‌ها خارج از دامنهٔ این Task است.  
**مرجع پیشرفت:** `database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md`، Task 024.  
**مبنای تصمیم:** Master Packet §§3.6، 3.7، 3.12 و 3.13؛ تصمیم‌های مصوب مالک دربارهٔ Excel برای CODAL، دو خانوادهٔ گزارش، ورودی‌های مستقل بازار/FX و fail-closed.

## 1. هدف و مرز مسئولیت

این قرارداد تعیین می‌کند کاربر پیش از ارسال ورودی چه نوع داده‌ای را انتخاب می‌کند، چه اطلاعات زمینه‌ای باید مشخص باشد و سیستم چگونه سازگاری فایل را با استاندارد انتخاب‌شده بررسی می‌کند.

- کاربر نوع ورودی موردنظر را صریحاً انتخاب می‌کند.
- انتخاب کاربر صرفاً اعلام قصد است و به‌تنهایی اثبات نمی‌کند فایل با آن نوع سازگار است.
- سیستم فقط استاندارد فعال و نسخه‌دار همان نوع ورودی را اجرا می‌کند.
- سیستم حق ندارد نوع انتخاب‌شده را با حدس، تشخیص خودکار عمومی یا fallback به نوع دیگری تغییر دهد.
- اگر استاندارد معتبر/فعال برای نوع انتخاب‌شده وجود نداشته باشد، آن گزینه نباید قابل ارسال باشد؛ در صورت رسیدن درخواست از مسیر غیر UI نیز باید پیش از ingestion رد شود.
- این سند قرارداد منطقی است و مجوز تغییر ORM، schema، migration یا مسیر persistence نیست.

## 2. فهرست انتخاب نوع ورودی

### 2.1 ورودی‌های CODAL

دو گزینهٔ مستقل و مشترک بین صنایع وجود دارد:

1. `MONTHLY_ACTIVITY` — گزارش فعالیت ماهانه.
2. `PERIODIC_FINANCIAL` — گزارش مالی دوره‌ای سال مالی، شامل گزارش‌های ۳، ۶، ۹ و ۱۲ماهه.

YTD، standalone-quarter، audited، unaudited، original و restated نوع ورودی مستقل نیستند؛ این‌ها ویژگی‌های زمانی یا نسخه‌ای داده/گزارش‌اند و باید از شواهد گزارش تفسیر شوند. نوع گزارش ۱۲ماهه از نظر ماهیت گزارش سالانه است، اما ReportType سوم ایجاد نمی‌کند.

فرمت ورودی صورت‌های مالی CODAL در V1، Excel معتبر است. PDF در دامنهٔ مسیر ورودی جاری نیست. فایل ناسازگار یا دارای ساختار/محتوای پشتیبانی‌نشده باید رد شود؛ تبدیل خودکار PDF یا دسته‌بندی مجدد انجام نمی‌شود.

### 2.2 ورودی‌های مستقل غیرصورت‌مالی

دامنه‌های منطقی مصوب عبارت‌اند از:

- `MARKET_DAILY` — دادهٔ روزانهٔ بازار؛
- `FX_RATE` — نرخ روزانه با انتخاب صریح نوع منبع، فقط FREE_MARKET یا EXCHANGE_CENTER؛
- `SHARE_COUNT_HISTORY` — تاریخچهٔ تعداد سهام، در صورت فعال‌شدن Feed/استاندارد معتبر؛
- `CORPORATE_ACTION` — رویداد شرکتی، در صورت فعال‌شدن Feed/استاندارد معتبر.

وجود دامنهٔ منطقی به معنی آماده‌بودن parser یا مجازبودن ingestion نیست. گزینهٔ UI فقط زمانی فعال می‌شود که source/feed profile و استاندارد نسخه‌دار آن دامنه تکمیل و فعال شده باشد. بر اساس شواهد فعلی، Feed profile بازار و Share/CorporateAction هنوز برای تصویب کافی نیست. قرارداد معنایی FX با تصمیم مالک 2026-11-19 روشن شده است، اما تقویم و provenance منبع و نمونهٔ FREE_MARKET برای فعال‌سازی Feedها همچنان باید تأیید شوند؛ بنابراین نباید گزینهٔ عملیاتیِ بدون استاندارد نمایش داده شود.

## 3. اطلاعات زمینه‌ای که کاربر باید مشخص کند

| نوع ورودی | انتخاب/اطلاعات الزامی کاربر | مواردی که سیستم باید resolve یا validate کند |
|---|---|---|
| CODAL Monthly Activity | شرکت، نوع گزارش، فایل Excel | company_id و صنعت یکتای شرکت؛ وجود استاندارد فعال همان شرکت/صنعت؛ تطبیق ساختار و Headerها؛ هویت گزارش و نسخه |
| CODAL Periodic Financial | شرکت، نوع گزارش، فایل Excel | company_id و صنعت یکتا؛ استاندارد فعال؛ ساختار جدول‌ها، HeaderPath، دوره و نسخه؛ عدم ابهام معنایی |
| Market Daily | شرکت، فایل تاریخچهٔ قیمت همان شرکت (بارگذاری مستقیم کاربر در اپلیکیشن)؛ Feed/قالب معتبر و فعال باید از قبل در سیستم تعریف شده باشد | تطبیق شرکت انتخاب‌شده با هویت/نماد فایل در صورت وجود، تقویم، schema ستون‌ها، واحد/scale و metadata زمانی طبق Feed profile |
| FX Rate | نوع نرخ (FREE_MARKET یا EXCHANGE_CENTER)، Feed/source profile فعال، فایل | هویت منبع، تاریخ جلالی، قالب عددی و واحد متناسب با نوع: EXCHANGE_CENTER=Rial/USD بدون تبدیل؛ FREE_MARKET=Toman/USD با تبدیل ×۱۰ به Rial/USD |
| Share Count History | شرکت، Feed/source profile فعال، فایل | تاریخ اثر/as-of، basis، واحد شمارش، publication/availability و revision |
| Corporate Action | شرکت، Feed/source profile فعال، فایل | نوع رویداد و معنای آن، شناسه/هویت رویداد، تاریخ‌های اعلام/تصویب/اثر، terms و revision |

Industry برای شرکت به‌صورت یک ویژگی یکتا و اجباری از Company master resolve می‌شود؛ کاربر نباید در هر بار بارگذاری بتواند صنعت شرکت را برای همان ingestion به‌دلخواه عوض کند. اگر شرکت یا صنعت نامعلوم/مبهم باشد، ابتدا باید Company master اصلاح شود و تا آن زمان ingestion متوقف است.

فیلدهای اختیاری UI فقط زمانی نمایش داده می‌شوند که Feed profile فعال آن‌ها را تعریف کرده باشد. این قرارداد اجازه نمی‌دهد UI برای پرکردن شکاف استاندارد، مقادیر پیش‌فرضی مانند واحد، scale، calendar، fiscal-year start یا publication time بسازد.

## 4. رفتار اعتبارسنجی و عدم انطباق

ترتیب منطقی:

1. دریافت نوع ورودی انتخاب‌شده و زمینهٔ لازم.
2. احراز وجود استاندارد/Feed profile فعال و نسخه‌دار برای همان نوع.
3. resolve کردن Company/Industry/Source؛ عدم resolve یکتا hard failure است.
4. اعتبارسنجی فرمت و ساختار فایل با همان استاندارد انتخاب‌شده.
5. اعتبارسنجی کامل محتوا، تاریخ، واحد، scale، temporal meaning، نسخه و logical identity طبق دامنه.
6. فقط پس از عبور کامل validation، ارسال یک Ingestion Unit به مرز persistence اتمیک.

رفتارهای الزامی:

- فایل با نوع انتخاب‌شده ناسازگار است: Reject؛ نوع دیگری به‌صورت خودکار پیشنهاد/اعمال نمی‌شود.
- استاندارد یا Feed profile موجود/فعال نیست: عدم امکان ارسال و پیام روشن به کاربر.
- شرکت/صنعت/منبع نامعلوم یا مبهم است: توقف؛ حدس یا مقدار پیش‌فرض ممنوع.
- Header، Metric، Dimension، period، unit یا معنای مقدار مبهم است: در مواردی که قرارداد همان دامنه اجازهٔ clarification می‌دهد، سؤال مشخص از کاربر و توقف کامل پردازش تا پاسخ؛ در غیر این صورت Reject.
- پاسخ دریافت نشود یا ابهام رفع نشود: کل گزارش/واحد ورودی Reject می‌شود.
- ثبت بخشی از گزارش مالی یا batch پس از خطای سخت مجاز نیست.
- Quarantine برای گزارش‌های مالی دوره‌ای طبق تصمیم مالک استفاده نمی‌شود.
- خطای validation نباید با Warning غیرمسدودکننده یا discard ضمنی پنهان شود؛ فقط موردی که استاندارد نسخه‌دار صریحاً out-of-scope کرده می‌تواند کنار گذاشته شود.

## 5. مرز مسئولیت UI و سیستم

**UI مسئول است برای:**
- نمایش فقط گزینه‌های ورودی که استاندارد فعال دارند؛
- دریافت نوع ورودی و اطلاعات زمینه‌ای لازم؛
- نمایش خطاها/ابهام‌های برگشتی و جلوگیری از ارسال مجدد بدون رفع موارد الزامی؛
- عدم ارائهٔ کنترل‌هایی که کاربر با آن‌ها بتواند قرارداد معنایی مصوب را دور بزند.

**سیستم مسئول است برای:**
- اعتبارسنجی مستقل تمام انتخاب‌ها و فایل، حتی اگر درخواست مستقیماً به API برسد؛
- resolve یکتای Company، Industry و Source؛
- اعمال نسخهٔ مشخص استاندارد/Feed profile؛
- عدم تشخیص عمومی یا تغییر خودکار نوع؛
- توقف fail-closed در ابهام و رد کامل واحد در hard failure؛
- حفظ atomicity و audit در لایهٔ ingestion.

UI مرجع نهایی اعتبارسنجی نیست و پنهان‌کردن گزینه یا disable کردن دکمه جایگزین validation سمت سرور نمی‌شود.

## 6. خطاها و پیام‌های قابل اقدام

پیام کاربر باید دست‌کم نوع مسئله و اقدام لازم را بیان کند، بدون نمایش stack trace یا اطلاعات داخلی:

- نوع ورودی انتخاب‌شده استاندارد فعال ندارد؛
- شرکت انتخاب‌شده صنعت معتبر/یکتا ندارد؛
- فایل با استاندارد نوع انتخاب‌شده منطبق نیست؛
- Feed profile یا منبع انتخاب‌شده ناشناخته/غیرفعال است؛
- تاریخ، واحد، scale یا زمان انتشار از منبع قابل اثبات نیست؛
- معنای Header/Metric/period مبهم است و نیاز به پاسخ دارد؛
- کل واحد ورودی رد شد و هیچ دادهٔ canonical از آن ثبت نشد.

## 7. معیار پذیرش Task 024

- [x] انواع ورودی CODAL از هم تفکیک شده‌اند و YTD/standalone به‌اشتباه نوع گزارش مستقل نیستند.
- [x] دامنه‌های مستقل Market، FX، Share و CorporateAction از خانواده‌های CODAL تفکیک شده‌اند.
- [x] فیلدهای زمینه‌ای کاربر و مواردی که سیستم باید resolve کند مشخص شده‌اند.
- [x] مسئولیت UI از اعتبارسنجی سمت سیستم تفکیک شده است.
- [x] عدم انطباق، ابهام، Reject کامل و ممنوعیت auto-reclassification تعریف شده‌اند.
- [x] گزینهٔ فاقد استاندارد فعال نباید عملیاتی/قابل ارسال باشد.
- [x] هیچ schema، ORM، migration، DB یا کد اجرایی در این Task تغییر نکرده است.

## 8. موارد خارج از دامنه و وابستگی‌ها

- تکمیل Feed profileهای واقعی Market/FX و استاندارد Share/CorporateAction در DB-STD-005 باقی می‌ماند.
- تکمیل استانداردهای محتوایی گزارش فعالیت ماهانه و گزارش‌های مالی دوره‌ای در DB-STD-002/003 باقی می‌ماند.
- پیاده‌سازی UI، API validation و سرویس‌ها در Taskهای implementation مربوط انجام می‌شود.
- این سند به‌تنهایی تأییدکنندهٔ آماده‌بودن هیچ Feed فاقد نمونهٔ واقعی نیست.


## 9. اصلاحیهٔ FX — 2026-11-19

طبق تصمیم صریح مالک، واحد منبع برای دو نوع FX یکسان نیست: `EXCHANGE_CENTER` ورودی ریالی و بدون تبدیل دارد؛ `FREE_MARKET` ورودی تومانی دارد و برای canonical Rial/USD در ۱۰ ضرب می‌شود. برای فایل نمونهٔ مرکز مبادله، ستون «فروش (ریال)» تنها نرخ canonical است و ستون خرید ذخیره نمی‌شود. این تصمیم، نیاز به Feed profile واقعی، تقویم و provenance را حذف نمی‌کند. این اصلاحیه فقط مستندات را تغییر داد و هیچ کد یا داده‌ای را تغییر نداد.


## 10. تکمیل تصمیم مسیر دریافت MarketDaily — 2026-11-19

مالک تأیید کرد که کاربر فایل تاریخچهٔ قیمت را از طریق اپلیکیشن بارگذاری می‌کند و برای هر شرکت فایل همان شرکت دریافت می‌شود؛ مشابه مسیر بارگذاری سایر گزارش‌های شرکت. بنابراین برای دریافت MarketDaily در V1 اتصال مستقیم به API یا وب‌سایت بیرونی لازم نیست. این تصمیم فقط کانال دریافت را مشخص می‌کند و جایگزین Feed profile معتبر نیست: قالب تاریخ/تقویم، ستون‌ها، واحد و scale، تطبیق هویت شرکت، provenance دادهٔ داخل فایل و رفتار اصلاحیه باید همچنان پیش از فعال‌سازی استاندارد شوند. منبع اولیه‌ای که کاربر فایل را از آن تهیه می‌کند، از این تصمیم معلوم نمی‌شود و نباید حدس زده شود. این اصلاحیه فقط مستندات را تغییر داد؛ هیچ کد، UI، API، ORM، schema، migration یا داده‌ای تغییر نکرد/اجرا نشد.


## 11. تکمیل معنای فیلدهای MarketDaily برای Feed نمونه — 2026-11-19

برای فایل نمونهٔ `saman_price_history.csv`، مالک واحد قیمت را ریال به‌ازای هر سهم و واحد حجم را تعداد سهم معامله‌شده تأیید کرد. در نتیجه اطلاعات/اعتبارسنجی MarketDaily برای همین Feed باید این تمایز را رعایت کند:

- `Close` → `market_price` با واحد Rial/share و بدون تبدیل ×۱۰؛
- `Volume` → تعداد سهام معامله‌شده با واحد share؛
- `No` → تعداد دفعات معامله با واحد trade؛
- `Value` → ارزش کل معاملات با واحد Rial؛ در V1 دریافت/ذخیره نمی‌شود.

این تصمیم معنایی، جایگزین Feed profile نسخه‌دار نیست و به قالب شرکت‌های دیگر تعمیم داده نمی‌شود. تقویم/قالب تاریخ، منبع اولیه، provenance و revision همچنان باید در Feed profile مشخص شوند. هیچ گزینهٔ MarketDaily تا فعال‌شدن Feed profile معتبر قابل ارسال نیست. فقط مستندات تغییر کردند؛ هیچ UI، کد، API، ORM، schema، migration یا داده‌ای تغییر نکرد/اجرا نشد.



---

### Absorbed: DB_TASK_REDESIGN_EXPERIMENT_V1.md

# Database Outcome-First Task Design — Controlled Experiment V1

**Status:** ACCEPTED — OFFICIAL DATABASE TASK DESIGN STANDARD (2026-12-12)  
**Scope:** Database Master Packet only  
**Baseline:** `database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md` on `master`  
**Authority:** The official method is defined in DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md §2.1 and adoption is recorded in §9.221. This document is retained as the design rationale and pilot history; the Master Packet remains the sole authority for Task status and acceptance.

## 1. Purpose

Test whether Database work becomes easier to plan, execute, verify, and report when Tasks are defined by independently verifiable outcomes rather than sequences of implementation operations.

This document is a parallel design experiment. It does not supersede the Database Master Packet and must not be used to report official project status.

## 2. Proposed Task model

Each Task definition should contain only:

1. **Outcome** — the independently useful result that must exist.
2. **Acceptance criteria** — observable conditions that prove the outcome.
3. **Dependencies** — only the contracts, decisions, and deliverables genuinely required.
4. **Constraints** — explicit safety, scope, and authorization boundaries.
5. **Evidence** — the exact tests, artifacts, or owner confirmations required for acceptance.

Implementation steps, file-by-file work, prompts, investigation notes, and run history belong in the rolling work log or an implementation plan, not in the Task's identity.

A Task should normally describe one independently verifiable outcome. Split it only when its parts can be accepted and used independently; do not split merely to shorten a checklist. Merge Tasks only when they deliver one coherent outcome and share acceptance evidence.

## 3. Pilot selection

**Pilot:** Existing Task 038 — DB-IMPL-002, Recovery Artifact V1 Milestone A (Artifact-only Validator).

Reason: it is still OPEN, has a defined scope and eight formal acceptance criteria, and is a useful stress test for separating one outcome from multiple engineering workstreams.

The existing Task 038 ID, formal status (OPEN), and official progress (0/8) remain unchanged during the experiment.

## 4. Pilot redesign

### DB-IMPL-002 — Artifact-only Recovery Validator V1

**Outcome**

Deliver an independently executable, deterministic, resource-bounded, fail-closed validator for the approved Manifest, Report, and Authorization artifact formats. It must validate each artifact and their permitted structural relationships without accessing operational databases, filesystem discovery, backups, snapshots, SQL, ORM, migrations, Runner, or Recovery execution paths.

**Acceptance group A — Input and schema integrity**

- Strict UTF-8/JSON admission rejects BOM, invalid encoding, duplicate keys, and inputs exceeding pre-parse limits.
- Manifest, Report, and Authorization use closed-world typed schemas under the approved DB-DES-039 Amendment 2 precedence.
- Unknown security-critical fields and unsupported mandatory schema components fail closed.

**Acceptance group B — Canonicalization and cryptographic integrity**

- The implementation uses an explicitly version-pinned RFC 8785 JCS implementation.
- Envelope digests are verified under DB-DES-035.
- All three exact G8 composite digests are independently reproduced against the prescribed full ordered inputs, with positive, mutation, and ordering-negative vectors and two independent JCS implementations.

**Acceptance group C — Resource-bounded validation**

- The immutable, versioned G9 profile enforces the approved per-artifact and aggregate limits.
- Inclusive max-1 / max / max+1 boundaries, aggregate exhaustion, caller-input override resistance, and interruption behavior are tested.
- Supervisor interruption must never be represented as VALID or ARTIFACT_INVALID.

**Acceptance group D — Cross-artifact consistency and evidence**

- Structural cross-artifact binding is checked and unsupported semantic dependencies fail closed; missing registries or unsupported components cannot produce a full VALID result.
- V01–V14 traceability, negative/regression fixtures, diagnostic IDs, implementation limitations, and the owner's exact test command are documented.

**Dependencies**

- DB-DES-035 envelope digest contract.
- DB-DES-039 Amendment 2 schema precedence.
- DB-DES-048 G8/G9 approved definitions and the decisions recorded in the baseline Master Packet, including §9.202.
- Any semantic registry required for a positive full-validity claim; absence of that registry remains a blocker, not an invitation to invent one.

**Constraints**

- Artifact-only validation of synthetic bytes or direct test inputs.
- No SQLite, operational filesystem discovery, backup/snapshot access, SQL, module loading, clock/trusted-time, approver authentication, ORM, migration, database writes, Runner, dispatch, Phase B, Final Authorization, or Operational Recovery.
- G1–G7 and G10 remain outside this pilot's authorization.
- Test execution remains owner-run unless explicitly changed by the owner.

**Acceptance rule**

The pilot is accepted only when every acceptance group has independently reviewable evidence and all applicable formal criteria are satisfied. Passing a focused test suite alone does not close the Task.

## 5. What changed conceptually

The former definition listed implementation components in one long sentence. The experiment instead defines one outcome and groups its proof obligations by the properties the delivered validator must demonstrate:

- input/schema integrity;
- canonicalization/cryptographic integrity;
- resource-bounded behavior;
- cross-artifact consistency and evidence.

Parser, schema, JCS, digest, binding, diagnostics, and fixtures remain implementation concerns. They are not separate Tasks unless later evidence shows that one is an independently useful deliverable with its own acceptance boundary.

## 6. Evaluation questions for the pilot

After using this format for several Database work cycles, evaluate:

1. Can the Task be understood without reading the full historical packet?
2. Can an execution prompt be generated from the Task and only its listed dependencies?
3. Can work be grouped into larger coherent batches without losing acceptance traceability?
4. Can the owner identify exactly what is done, blocked, and still unproven?
5. Does the work log capture implementation detail without becoming a competing authority?
6. Did the redesign reduce repeated audits and prompt/context size?

## 7. Promotion policy

Nothing in this document changes the official baseline.

A proposed change may be promoted into the baseline Master Packet only during a deliberate reconciliation:
- verify the corresponding code, tests, decisions, and owner-reported evidence;
- update the official Task definition and acceptance register;
- preserve the existing Task ID and status unless a separately justified restructuring is approved;
- record the promotion in the baseline's history;
- archive the reconciled work-log entries, then start a fresh work-log cycle.

The experimental document remains clearly marked experimental until the owner accepts the method. No automatic promotion is permitted.


## 8. Pilot evaluation and owner adoption — 2026-12-12

Task 038's final outcome-first acceptance is recorded in Master Packet §9.220: 4/4 outcome groups complete, 8/8 criteria DONE, and owner-reported focused verification **204 passed in 19.57s**. This supersedes the interim Cycle 01 snapshot in this document's earlier history; the interim 5/8 state is historical only.

The owner explicitly accepted the method for all remaining Database work after observing a coherent 56-file batch that previously would have taken approximately a week. This is qualitative evidence of reduced fragmentation and faster integrated delivery, not a measured benchmark. The method is now the official default under Master Packet §2.1 and §9.221. Prompt/token reduction remains unmeasured; that does not block adoption because the owner has explicitly approved the method and Task 038 has demonstrated successful outcome-based closure.

The remaining work must be inventoried and redesigned as outcomes with acceptance groups, dependencies, constraints and evidence. Preserve existing Task IDs and approved scope. Do not split tasks into file operations or merge independent deliverables merely to reduce the task count.

