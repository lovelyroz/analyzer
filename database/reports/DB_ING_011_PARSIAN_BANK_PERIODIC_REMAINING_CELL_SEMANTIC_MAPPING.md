# DB-ING-011 — Parsian BANK periodic remaining-cell semantic mapping review

**Status:** Evidence review completed; candidate JSON update blocked by automatic approval review, so this report does not authorize or represent a persisted mapping update.  
**Date:** 2026-12-07  
**Source workbook:** `excel/parsian_periodic.xlsx`  
**SHA-256:** `55266751a5ae60666ebce05f1ed4ee1c4df94a4f78fa0c764aa4a0dc4325db85`  
**Worksheet:** `Recovered_Sheet1`  
**Candidate matrix:** `database/reports/parsian_bank_periodic_cell_semantic_mapping_candidate.json`

## 1. Scope and result

This review rechecked the current DB-ING-010 candidate and its 232 records currently marked `UNCLASSIFIED_OR_CANDIDATE`, across T01, T02, T03, T05, T10, T11, T13, T14, T15 and T16. A quality-control pass also caught an incorrect pre-existing classification on D211, which is currently marked fully mapped as a rate. The candidate and raw DB-ING-007 ownership evidence each contain 459 cells; the candidate reports 89 source blanks. The workbook hash matches the expected fingerprint above. The workbook was read-only and not saved.

The 232 records were reviewed using the preserved raw value/type, coordinate, row-axis path, full column-header path, parent table/partition and workbook unit notes. The review supports mapping the monetary measure and row role for all 232. It supports temporal-role mapping for 223; nine cells in T13–T16 remain provisional because those local headers show only `۱۴۰۳/۰۶/۳۱`, without an explicit period-ended phrase, duration, or comparison/audit state. The report-period basis (YTD versus standalone), period start, and exact duration remain unresolved wherever the source does not say them. No canonical Metric or Dimension IDs can be assigned from this evidence alone.

**Persistence limitation:** automatic approval review rejected overwriting the existing 459-cell candidate JSON, explicitly citing the policy that the write could not proceed despite user authorization and prohibiting a workaround. Accordingly, the JSON remains at its prior DB-ING-010 counts: 227 `SEMANTICS_PARTIALLY_MAPPED`, 232 `UNCLASSIFIED_OR_CANDIDATE`; this report's 223/9 split describes the completed read-only review, not a saved matrix state. The Master Working Packet was not updated because the primary evidence matrix was not persisted. `reply.md` was left untouched because it is explicitly listed as protected in PROMPT.md §12, despite §14's conflicting request to write into it.

## 2. Reviewed table decisions

| Table | Reviewed cells | Evidence-supported semantic treatment | Remaining limit |
|---|---:|---|---|
| T01 — income statement | 55 | Monetary P&L lines are million Rial; rows 15, 18, 22, 23, 28, 31 and 34 are net/subtotal/total roles and cannot be added to their components. EPS rows 36–41 are Rial/share. Row 42 capital is an instant monetary balance. Current B columns are current-period unaudited; D columns are restated/audited comparative. | Fiscal start and YTD/standalone basis remain unresolved; no metric IDs. |
| T02 — comprehensive income | 12 | All cells are million-Rial duration values. Net profit row 62 is the brought-forward component; row 68 is the comprehensive-income total. Rows 64–67 are OCI components. Current and restated comparative columns stay separate. | Period basis/start and metric identity remain unresolved. |
| T03 — balance sheet | 70 | All values are million-Rial instant balances. Rows 94, 107, 116, 118 and 119 are totals/subtotals; other reviewed rows are balance components. B and C are distinct reporting dates. | Do not collapse related facilities/deposit schedules into balance-sheet facts; exact catalog IDs remain open. |
| T05 — cash flows | 65 | Monetary flows and reconciliation movements are duration values; row 181, 189, 190, 208 and 209 are subtotals/reconciliation totals. Row 210 is opening cash, 212 closing cash, and 213 a non-cash transaction disclosure. B211 is a monetary exchange-rate-change effect, not a rate. The existing D211 candidate entry has the same label and duration context but is incorrectly marked `RATE_OR_RATIO` / `MEASURE_OR_RATE_LABEL`; it also needs correction to AMOUNT / million_Rial and a period-movement role. | Period basis/start unresolved; opening-date boundary must not be inferred from the header. |
| T10 — facility/deposit income detail | 18 | Monetary duration values in million Rial; 327, 330 and 332 are totals. Header explicitly states six months ended 1403/06/31. | YTD versus standalone and fiscal start remain unresolved. |
| T11 — investment P&L detail | 3 | Investment income, disposal gain/loss and impairment adjustment are separate million-Rial duration details; no total row is present. Header explicitly states six months ended 1403/06/31. | YTD versus standalone and metric identity with T01/T12 remain unresolved. |
| T13 — other operating income/expense | 3 | Monetary flow details; row 365 is a total, not additive with row 363. | All three temporal classifications remain provisional: header supplies date only. |
| T14 — other non-operating income/expense | 2 | Two distinct monetary flow details; no net row is present despite the table title. | Both temporal classifications remain provisional: date only. |
| T15 — administrative/general expense | 1 | One monetary flow detail, million Rial. | Temporal classification provisional: date only. |
| T16 — finance expense | 3 | Three monetary flow components, million Rial; no total row is present. | All temporal classifications provisional: date only. |

The 223/9 reviewed split applies to the 232 previously unresolved records and is a classification review count, not an approval count. D211 is a separate pre-existing semantic error found in quality control, so a future persisted correction must update 233 records total (232 remaining records plus D211). Even fully described cells remain non-executable until the project approves the corresponding catalog semantics, period mappings, and source selections.

## 3. Cross-table duplicate and reconciliation controls

| Relationship | Status | Workbook evidence and ingestion treatment |
|---|---|---|
| T01 net profit ↔ T02 net-profit component | `SAME_FACT` | B34 equals B62 (-25,195,703); D34 equals D62 (-9,124,895). Do not count both presentations as additive profit. |
| T01 facility/deposit income ↔ T10 combined detail total | `SUMMARY_DETAIL` | B13 and D332 both equal 147,186,330. Never add the summary and detail presentation. |
| T01 investment gain/loss ↔ T11 | `SUMMARY_DETAIL` | B19 and C337 both equal 402,420; the other two T11 lines are zero. This is a workbook-specific reconciliation, not universal Metric identity. |
| T01 other operating line ↔ T13 | `SUMMARY_DETAIL` | B21, C363 and C365 all equal 84,513,662; C367 is zero. Do not double-count the repeated presentation. |
| T01 net other income/expense ↔ T14 | `RECONCILIATION` | B23 and C377 equal 2,192,360; C378 is zero. Labels do not establish identical metric definitions. |
| T01 administrative expense ↔ T15 | `SUMMARY_DETAIL` | B24 equals C387 (-28,908,689). Do not add the repeated amount. |
| T01 finance expense ↔ T16 | `SUMMARY_DETAIL` | B26 equals the three observed T16 components (0 + 0 - 5,804,157). This comparison is not a stored derived fact. |
| T03 cash ↔ T05 opening/closing cash | `RECONCILIATION` | B82 equals B212 (347,110,539); C82 equals D212 (295,173,082); B210 equals C82 (295,173,082). Balance and flow facts remain distinct. |
| T03 facilities ↔ T06; T03 deposits ↔ T07 | `RELATED_BUT_DISTINCT` | Related statement/detail exposures; no same-metric identity is established by the compared structures. |
| T11 ↔ T12; T04 ↔ T01/T02/T05 | `RELATED_BUT_DISTINCT` | Investment P&L versus investee attributes, and equity movements versus profit/dividend/cash facts, have distinct roles and periods. |

Exact equality is used only as a reconciliation signal. No derived values are created or proposed for persistence.

## 4. Catalog, adapter and writer review

The relevant source is present under `src/ingestion/excel/`; ordinary `rg` omitted it because `.gitignore` contains a broad `excel/` exclusion. Direct filesystem inspection confirmed the following:

- `TemplateCatalogRepository.resolve()` resolves the active company identity, checks BANK industry, then selects the industry-scoped root by `(industry_code, report_type_id)`. It deliberately has no company-scoped fallback. `create_draft()` and the model enforce shared BANK scope.
- `TemplateLifecycleService.approve()` checks industry binding/approval and scopes template approval to industry, report type, template, version and hash.
- `reader.py` captures merged ranges and the DTO carries them, but `deterministic_matcher.py::match_template()` matches worksheet identity, bounds, exact titles, header text and partition markers; it does not compare a merged-range fingerprint. The existing DB-ING-006 report already records this as an open contract limitation. The current evidence does not establish that this is a defect against an approved matcher contract, so no code change is made.
- The matcher returns owned coordinate ranges only after a complete match. The Adapter requires explicit coordinate-specific `CanonicalInputSpec` selections for every observed in-scope owned coordinate and rejects missing/ambiguous ownership or selections outside owned ranges. It only invokes admission when explicitly requested with revision context.
- The candidate definition records exact spans and the `BLANK_GRAY_AS_ZERO` policy. Raw blank values remain distinguishable in the Reader/DTO evidence; no color/border inference is added at runtime. Cells outside owned ranges do not enter the ownership map.
- The Writer validates BANK company/template scope, approval bindings, selected approved identities, and report/fact/provenance persistence. Candidate semantic mapping does not itself become an executable Adapter selection.

No runtime code defect requiring a patch was evidenced in this review. No code or test files were changed. Merged-range fingerprint enforcement remains an explicit structural acceptance decision, not a defect inferred from this workbook alone.

## 5. Hash, ownership and constraints

- Current workbook SHA-256: `55266751a5ae60666ebce05f1ed4ee1c4df94a4f78fa0c764aa4a0dc4325db85` (matches PROMPT.md).
- Worksheet and used range: `Recovered_Sheet1`, `A1:L411`, as recorded in DB-ING-006/007.
- Candidate and raw ownership-link count: 459 each; blank count in candidate: 89.
- The 368 outside-bounds non-empty observations remain context only; ownership was not expanded.
- DB-ING-007 raw evidence and DB-ING-005/006/007 protected reports were not modified.
- No tests, scripts, migrations, application, ingestion, operational DB or Git operation was run. No workbook was changed.

## 6. Catalog/mapping gates and task status

The existing Master Working Packet (§9.105) records owner-run results: 21 repository tests, 27 adapter/matching/integration tests, 46 catalog/input/DTO tests, and 2,287 full-suite tests. These are owner-reported historical results; this review ran none.

Task status is unchanged from the Master Working Packet:

- Task 007 / DB-DES-002: `PARTIAL` — metric identity, dimension identity, semantic approval and reconciliation remain open.
- Task 008 / DB-DES-003: `PARTIAL` — fiscal calendar execution, unresolved period selectors/basis and physical acceptance remain open.
- Task 014 / DB-ING-001: `DONE` — DTO/candidate boundary and approval checks were previously accepted with owner-run evidence.
- Task 015 / DB-ING-002: `DONE` — canonical writer/schema implementation is complete within its task boundary; operational DB/migration and production mapping remain separate gates.
- Task 016 / DB-ING-003: `PARTIAL` — real approved production template and real-workbook acceptance remain open.
- Task 033 / DB-ING-006: `PARTIAL` — production template connection, merged-geometry decision and independent later-period workbook acceptance remain open.

Because the updated candidate matrix was not saved, no Task status or Master Packet dashboard entry was changed.

## 7. Exact next steps

1. Owner resolves the automatic approval block for overwriting the existing candidate JSON, or provides a policy-compliant write route. This report must not be treated as a workaround that silently replaces that matrix.
2. Persist the reviewed 232 cell-level updates plus the D211 correction while retaining all 459 records/raw evidence and recomputing summary counts from the cells array.
3. Reconcile the persisted summary against this report; only then add a short DB-ING-011 reference to the Master Working Packet.
4. Owner resolves YTD/standalone and fiscal period start from approved company calendar/period evidence; T13–T16 also need explicit temporal-header evidence or an approved inherited-period rule.
5. Owner resolves the matcher merged-range fingerprint contract and validates an approved BANK template against an independent later-period workbook through the Adapter/Writer.
6. Owner fixes `.gitignore` so `src/ingestion/excel/` is not hidden by the generic `excel/` rule; add a specific negation for that source directory/files.



## 8. Temporal-contract clarification — T13–T16 (2026-12-07)

A follow-up contract check against `DB_DES_003_REPORT_PERIOD_CONTRACT.md` §3.3 and `DB_DES_011_FINANCIAL_PERIOD_TEMPORAL_BASIS_CONTRACT.md` §§3–4 distinguishes **temporal kind** from **exact interval and duration basis**. The first review conservatively left nine T13–T16 temporal classifications provisional because their local headers contain only the date `۱۴۰۳/۰۶/۳۱`. That limitation does not prevent classifying the economic nature of these rows.

All nine owned values below are income/expense flows, not point-in-time balances. Their temporal kind is therefore **DURATION** under the accepted Stock/Flow contract:

| Coordinate | Table | Source row label |
|---|---|---|
| C363 | T13 | سایر درآمدهای عملیاتی |
| C365 | T13 | جمع سایر درآمدهای عملیاتی |
| C367 | T13 | سایر هزینه‌های عملیاتی |
| C377 | T14 | سایر درآمدها |
| C378 | T14 | سایر هزینه‌ها |
| C387 | T15 | هزینه‌های اداری و عمومی |
| C396 | T16 | هزینه مالی تسهیلات دریافتی از سایر بانک‌ها و مؤسسات اعتباری |
| C397 | T16 | جریمه اضافه‌برداشت از بانک مرکزی |
| C398 | T16 | سایر هزینه‌های مالی |

This classification **does not** establish the exact interval start, interval length, fiscal-year identity, or `duration_basis=YTD|STANDALONE`. Those remain unresolved because the local date-only headers do not state the start date or accumulation basis. Under the owner decision recorded in DB-AUD-017, the application obtains the company's Jalali fiscal-year start month from the user; it must not infer that month from an opaque workbook. Until the relevant company setting and source interval semantics are known, these nine cells remain non-executable and report admission remains blocked where those temporal fields are required.

Accordingly, the earlier phrase “nine temporal classifications remain provisional” should be read narrowly as **interval/basis unresolved**, not as uncertainty between INSTANT and DURATION. The semantic kind is DURATION for all nine.

### B211 / D211 correction scope

The source label at row 211 is “تأثیر تغییرات نرخ ارز”; the reported cell values are the monetary effect of exchange-rate changes, not an exchange rate. Both `B211` and `D211` must therefore be `AMOUNT` in `million_Rial`. The existing candidate JSON currently marks both as `RATE_OR_RATIO`; B211 is among the previously unresolved records and D211 is the separately identified pre-existing fully classified error. The candidate matrix has not been changed by this addendum.

This clarification is report-only. It does not overwrite the candidate JSON, create canonical Metric IDs, authorize ingestion, or change task completion status.


## 9. Company fiscal-year start month — owner decision (2026-12-07)

The owner has confirmed the application-level collection rule: **the application must ask the user for each company's Jalali fiscal-year start month the first time that company is registered/configured**. The value is company-specific, must be persisted as company configuration, and must be reused for later reports without asking again. It may be changed only through an explicit user correction/update; it must never be inferred from a report date or another company's setting.

For Parsian Bank, the owner supplied **Farvardin (month 1)**. Under the existing fiscal-calendar contract, the fiscal year begins on the first day of the selected Jalali month; therefore Parsian's fiscal-year start date is the first of Farvardin. The fiscal year remains twelve months.

This resolves the missing company fiscal-start-month input for the current Parsian review. It does **not** resolve whether a particular six-month report column is YTD or standalone, nor does it by itself establish every cell's exact report interval. Those remain governed by explicit source-period evidence and the approved period-selection contract. No candidate JSON was overwritten, no Metric IDs or executable mappings were created, and no Template approval, ingestion, migration, operational DB change, or test execution occurred.

## 7. Supplemental temporal resolution using the approved BANK periodic contract — 2026-12-07

This supplement incorporates owner-approved context recorded after the original read-only review above; it does not rewrite the historical review snapshot or the locked DB-ING-010 candidate JSON.

Three already-established facts apply together:
1. The source workbook and candidate are for `BANK / PERIODIC_FINANCIAL` (`excel/parsian_periodic.xlsx`; see DB-ING-006 and the current workbook fingerprint).
2. The owner confirmed Parsian's fiscal-year start month is Farvardin (month 1), recorded in Master Working Packet §9.112.
3. The approved BANK periodic-report contract in Master Working Packet §3.2 defines 3-, 6-, 9- and 12-month periodic figures as cumulative YTD from the beginning of the company's fiscal year.

The nine records listed below all belong to the same 1403/06/31 reporting date in the same six-month BANK periodic workbook. Their local table headers display the date only, but the report-level type and the approved company fiscal calendar supply the period basis. They are therefore contractually classifiable as `DURATION`, `YTD`, fiscal-year label 1403, start `1403-01-01`, end `1403-06-31`, `months_length=6`. No `fiscal_quarter` value is assigned here.

| Cell | Table | Source date | Contract-derived period |
|---|---|---|---|
| C363 | T13 | 1403/06/31 | 1403/01/01–1403/06/31, DURATION/YTD, 6 months |
| C365 | T13 | 1403/06/31 | 1403/01/01–1403/06/31, DURATION/YTD, 6 months |
| C367 | T13 | 1403/06/31 | 1403/01/01–1403/06/31, DURATION/YTD, 6 months |
| C377 | T14 | 1403/06/31 | 1403/01/01–1403/06/31, DURATION/YTD, 6 months |
| C378 | T14 | 1403/06/31 | 1403/01/01–1403/06/31, DURATION/YTD, 6 months |
| C387 | T15 | 1403/06/31 | 1403/01/01–1403/06/31, DURATION/YTD, 6 months |
| C396 | T16 | 1403/06/31 | 1403/01/01–1403/06/31, DURATION/YTD, 6 months |
| C397 | T16 | 1403/06/31 | 1403/01/01–1403/06/31, DURATION/YTD, 6 months |
| C398 | T16 | 1403/06/31 | 1403/01/01–1403/06/31, DURATION/YTD, 6 months |

This resolves the period basis/start/duration ambiguity identified in the original review, using the existing owner-approved contract rather than a new assumption. It does **not** assign canonical Metric IDs, settle all row-role or cross-table reconciliation decisions, approve the Template, or authorize ingestion.

**Persistence boundary:** the machine-readable DB-ING-010 candidate JSON remains unchanged because the prior automatic approval review blocked overwriting it. This supplement is a documented semantic/period proposal for a future policy-compliant matrix update; it is not a claim that the nine records have already been persisted as MAPPED. Do not bypass the approval control. The earlier count of nine temporal candidates remains the count in the unchanged JSON snapshot.


## 10. Correction — .gitignore scope check (2026-12-11)

The earlier next-step item 6 stating that a generic `excel/` ignore rule hides `src/ingestion/excel/` is incorrect and is superseded by this correction.

- The current repository-root `.gitignore` rule is `/excel/`, which is anchored to the repository root and excludes the root workbook directory only.
- It does not match `src/ingestion/excel/`.
- The following source files were confirmed present and readable in the repository: `src/ingestion/excel/reader.py`, `src/ingestion/excel/adapter.py`, and `src/ingestion/excel/template_catalog.py`.
- No negation rule or other `.gitignore` change is required for this source directory. Do not retain this as an open blocker for Tasks 016 or 033.

This correction changes no Task criterion or progress percentage. No source code, test, workbook, migration, ORM, or database was changed; no tests or scripts were run.
