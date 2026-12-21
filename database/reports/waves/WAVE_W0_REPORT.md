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
