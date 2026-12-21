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

