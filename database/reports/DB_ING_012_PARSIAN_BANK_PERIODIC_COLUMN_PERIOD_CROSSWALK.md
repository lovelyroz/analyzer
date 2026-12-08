# DB-ING-012 — Parsian BANK Periodic Column-to-Period Evidence Crosswalk

**Status:** Evidence crosswalk / design input only; not a Template approval, executable mapping, or ingestion authorization  
**Date:** 2026-12-08  
**Source workbook:** `excel/parsian_periodic.xlsx`  
**Source SHA-256:** `55266751a5ae60666ebce05f1ed4ee1c4df94a4f78fa0c764aa4a0dc4325db85`  
**Worksheet:** `Recovered_Sheet1`, used range `A1:L411`  
**Structural source:** `parsian_bank_periodic_template_definition_candidate.json`  
**Semantic evidence:** DB-ING-009, DB-ING-010 and DB-ING-011  
**Candidate status:** `CANDIDATE_ONLY_NOT_APPROVED`

## 1. Purpose and boundary

This document translates the literal date-bearing column headers and already-approved BANK periodic temporal rules into a reviewable column/row period crosswalk. It is intended to inform a future period-assignment DTO before any UI is built.

It does **not**:
- approve or register the Parsian candidate as the shared BANK Template;
- assign canonical Metric or Dimension IDs;
- overwrite the locked DB-ING-010 459-cell JSON candidate;
- authorize ingestion or change any Catalog, Approval, Schema, Migration, or operational database;
- infer temporal type solely from a date string where the row's economic role is different.

The source workbook is one six-month periodic report for 1403/06/31. Parsian's fiscal year starts in Farvardin (month 1). Under the owner-approved BANK `PERIODIC_FINANCIAL` rule, every DURATION input is cumulative YTD; standalone quarter values are not source inputs. The period is attached at coordinate/row semantic level where stock/flow or other row-specific temporal behavior differs.

## 2. Period identities supported by the source and owner contract

| Period key (descriptive only) | Start | End | Type / basis | Source evidence |
|---|---|---|---|---|
| CURRENT_1403_6M | 1403/01/01 | 1403/06/31 | DURATION / YTD, 6 months | Current six-month reporting date plus Parsian Farvardin fiscal start and BANK periodic YTD rule |
| COMPARATIVE_1402_6M | 1402/01/01 | 1402/06/31 | DURATION / YTD, 6 months | Explicit comparative header ending 1402/06/31; same BANK periodic YTD rule |
| COMPARATIVE_1402_FY | 1402/01/01 | 1402/12/29 | DURATION / YTD, 12 months | Explicit prior-year-end header 1402/12/29; twelve-month fiscal year |
| SNAPSHOT_1403_6M | 1403/06/31 | 1403/06/31 | INSTANT | Explicit balance/reporting-date header |
| SNAPSHOT_1402_FY_END | 1402/12/29 | 1402/12/29 | INSTANT | Explicit prior year-end balance header |

The descriptive keys above are not persisted IDs. A comparative YTD period is a distinct period identity from the current YTD period. The annual comparative period is also YTD, with a twelve-month duration, not STANDALONE.

## 3. Table/header crosswalk

| Table | Source header coordinates and literal date context | Period assignment supported | Row-level exceptions / constraints |
|---|---|---|---|
| T01 — صورت سود و زیان | B10: 1403/06/31; C10: restated 1402/06/31; D10: restated 1402/12/29. B11 unaudited; C11/D11 audited. | B = CURRENT_1403_6M; C = COMPARATIVE_1402_6M; D = COMPARATIVE_1402_FY. | EPS rows 36–41 are Rial/share, not million Rial. Row 42 capital is an INSTANT balance at the corresponding column date, not a duration flow. Totals/net rows are not additive with components. |
| T02 — صورت سود و زیان جامع | B60: 1403/06/31; C60: restated 1402/06/31; D60: restated 1402/12/29. Status rows 61. | B/C/D map to the same current six-month, comparative six-month and comparative full-year YTD periods as T01. | Net profit row 62 repeats T01 net profit; do not double count. Rows 64–68 are duration/OCI components and total under the report period. |
| T03 — صورت وضعیت مالی | B79: 1403/06/31; C79: restated 1402/12/29. | B = SNAPSHOT_1403_6M; C = SNAPSHOT_1402_FY_END. | Balance-sheet rows are INSTANT, not YTD durations. Totals/subtotals remain non-additive. |
| T04 — صورت تغییرات در حقوق مالکانه | B130:L130 are equity-component headings, not dates. A152 identifies changes during year ended 1403/06/31. | Owned rows 153–164 = CURRENT_1403_6M (DURATION/YTD); row 165 = SNAPSHOT_1403_6M (closing balance). | Column B–K identify equity components; L is total. Row 155 is a subtotal. Opening/restatement context in rows 131–151 is outside the current gray-owned set. |
| T05 — صورت جریان‌های نقدی | B176: 1403/06/31; C176: restated 1402/06/31; D176: restated 1402/12/29. Status row 177. | B/C/D use CURRENT_1403_6M, COMPARATIVE_1402_6M, COMPARATIVE_1402_FY respectively for duration flows. | Row 210 opening cash is INSTANT at the period opening; row 212 closing cash is INSTANT at the period end. Row 213 is a non-cash transaction disclosure and must retain its own row/measure semantics. Reconciliation/subtotal rows are not additive. |
| T06 — مانده تسهیلات و ذخیره مطالبات | Date headers alternate 1402/12/29 and 1403/06/31 across aging buckets; owned columns C/E/G/I are the 1403/06/31 observations. | Owned cells C240:C242, C245:C253, E240:E242, E245:E253, G240:G242, G245:G253, I240:I242, I245:I253 = SNAPSHOT_1403_6M. | INSTANT balances by current/past-due/overdue/doubtful bucket. Provision coefficient row 250 is a percentage, not money. |
| T07 — مانده سپرده‌های دریافتی | B267: 1402/12/29; C267: 1403/06/31; owned range C269:C275. | Owned cells = SNAPSHOT_1403_6M. | INSTANT balances; deposit type/currency are dimensions. Totals are not additive with components. |
| T08 — اقلام زیر خط | B279: 1403/06/31; owned B280:B283. | Owned cells = SNAPSHOT_1403_6M. | Off-balance-sheet commitments/managed-fund positions; preserve their distinct economic role and do not reclassify as balance-sheet assets/liabilities. |
| T09 — اطلاعات حق‌الوکاله و کفایت سرمایه | B302: year ended 1402/12/29; C302: six-month period ended 1403/06/31; owned C303:C308. | C column carries the current six-month reporting context. | Do not impose one temporal kind on every row: monetary fee/flow measures, fee rates and capital-adequacy ratio require their own measure/temporal roles. Use the already-reviewed DB-ING-010 row-level classification; do not infer from the column alone. |
| T10 — درآمد تسهیلات و سپرده‌گذاری | B313: year ended 1402/12/29; C313: average rate for that financial year; D313: six-month period ended 1403/06/31; owned D315:D332. | Owned D cells = CURRENT_1403_6M (DURATION/YTD) under the BANK periodic rule. | C is a rate context for the prior annual period, not the date/period of owned D cells. Totals 327, 330 and 332 are not additive with components. |
| T11 — خالص سود/زیان سرمایه‌گذاری‌ها | B336: year ended 1402/12/29; C336: six-month period ended 1403/06/31; owned C337:C339. | Owned C cells = CURRENT_1403_6M (DURATION/YTD). | Three separate income/gain/impairment movements; no total row observed. Reconciliation to T01 is not permission to double count. |
| T12 — وضعیت شرکت‌های سرمایه‌پذیر | C353: year ended 1402/12/29; G353: six-month period ended 1403/06/31. Current owned ranges G355:G358, H355:H358, I355:I358. | G:I carry the current six-month reporting context. | Temporal kind is field-specific: ownership percentage and investment cost are point-in-time attributes at 1403/06/31; investment income is a duration/YTD amount. Entity name is a dimension, not a Metric. |
| T13 — سایر درآمدها و هزینه‌های عملیاتی | B361: 1402/12/29; C361: 1403/06/31; owned C363, C365, C367. | All three current owned cells = CURRENT_1403_6M (DURATION/YTD), as explicitly resolved by DB-ING-011 §7 using the approved report-level rule. | C365 is a total, not additive with C363. C367 is a separate expense. Reconcile to T01 without double counting. |
| T14 — خالص سایر درآمدها و هزینه‌ها | B376: 1402/12/29; C376: 1403/06/31; owned C377:C378. | Both current owned cells = CURRENT_1403_6M (DURATION/YTD), per DB-ING-011 §7. | Income and expense remain separate; do not fabricate a net row. |
| T15 — هزینه‌های اداری و عمومی | B386: 1402/12/29; C386: 1403/06/31; owned C387. | C387 = CURRENT_1403_6M (DURATION/YTD), per DB-ING-011 §7. | Summary/detail reconciliation to T01 administrative expense; no double count. |
| T16 — هزینه مالی | B395: 1402/12/29; C395: 1403/06/31; owned C396:C398. | C396:C398 = CURRENT_1403_6M (DURATION/YTD), per DB-ING-011 §7. | Three components; no total row observed. Reconcile to T01 finance expense without storing a derived sum. |
| T17 — برنامه تقسیم سود | A404:E404 are five field labels; row 405 contains values. Labels refer to prior financial year and current-year proposed payout percentage, but provide no explicit Jalali date. | No exact Jalali interval assigned from this header alone. Prior-year fields and current-year plan must retain separate value roles; exact period identity remains unresolved until supported by an explicit source or owner selection. | A405:D405 are amounts in million Rial; E405 is a percentage. Do not treat A405 as a row label. |

## 4. Implications for the future period-assignment DTO

1. **Do not implement one period per report or one period per column.** The adapter contract is per coordinate, and the crosswalk shows row exceptions within a column (e.g. T01 row 42, T04 row 165, T05 rows 210/212, T09 and T12).
2. The future DTO may offer reusable period groups (current six-month YTD, comparative six-month YTD, comparative full-year YTD, current/prior snapshots), but it must resolve to explicit per-coordinate assignments before constructing `CanonicalInputSpec`.
3. The DTO must carry temporal type, exact Jalali start/end, and duration basis for each DURATION; INSTANT uses the same date as start and end. For BANK `PERIODIC_FINANCIAL`, DURATION/STANDALONE is rejected at Candidate, Admission and Writer boundaries.
4. Header text can identify candidate end dates and comparative status; it cannot alone establish the temporal kind of every measure. The row-semantic crosswalk and explicit owner-approved periodic rule are both required.
5. Audit/restatement status is a separate selection dimension. The current workbook labels B columns unaudited and C/D restated audited in T01/T02/T05; do not conflate audit status with period identity.
6. T17 remains an explicit unresolved exception; do not force its prior-year and current-year planning values into the three date-based period groups.

## 5. Open gates

- Candidate remains unapproved; Tasks 016 and 033 remain PARTIAL.
- DB-ING-010's 459-cell candidate JSON remains unchanged and locked. This document does not silently update its old 227/232 summary or claim that the 223/9 DB-ING-011 review split has been persisted.
- D211's correction and the reviewed 232 cell-level changes still require a policy-compliant, separately authorized matrix update.
- Independent later-period workbook acceptance through Adapter and Writer remains open.
- Merged-range fingerprint enforcement remains an explicit contract decision.
- T17 exact period identity and any row-specific exceptions not explicitly resolved above remain open.

No tests, scripts, application, ingestion, migration, schema change, operational database access, workbook write, or candidate JSON overwrite was performed.
