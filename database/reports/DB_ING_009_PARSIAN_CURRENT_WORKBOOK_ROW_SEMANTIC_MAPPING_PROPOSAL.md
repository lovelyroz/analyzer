# DB-ING-009 — Parsian Current Workbook: Row-Level Semantic Mapping Proposal

**Status:** Evidence-linked semantic proposal; not an approved Metric Catalog, executable mapping, or ingestion authorization  
**Date:** 2026-12-07  
**Source:** excel/parsian_periodic.xlsx  
**SHA-256:** 55266751a5ae60666ebce05f1ed4ee1c4df94a4f78fa0c764aa4a0dc4325db85  
**Evidence:** DB-ING-007 report and parsian_current_workbook_row_axis_and_unit_extraction.json

## 1. Scope and method

This is a first semantic pass over the current hash-identified workbook, using its 218 extracted row labels, 49 unit/measure notes, and 459 gray-cell-to-row/header links. Historical DB-DES-015/016 proofs are not reused because their workbook hashes differ. The 17 table titles are structural identities mapped to BANK periodic Standard Headers; they are not 17 Metrics. This proposal classifies row families and roles but deliberately does not invent canonical Metric IDs or unproven column meanings.

Rules: preserve raw labels and coordinates; green markers are section boundaries, not facts; totals/subtotals are not additive with components; stock, flow, rate, ratio, per-share amount, quantity and date remain distinct; ambiguous meaning blocks whole-report admission rather than being guessed.

## 2. Row-semantic crosswalk

| Node / Standard Header | Evidence-based row meaning and semantic treatment |
|---|---|
| **T01 — صورت سود و زیان** | Facility/deposit/debt-security income; deposit interest expense; net facility/deposit income; fee income/expense/net fee; investment gain/loss; FX gain/loss; other operating income/expenses; total operating income; net other income/expenses; administrative, doubtful-debt, finance and depreciation expenses; pre-tax continuing profit; current/prior tax; continuing profit; discontinued-operation result; net profit; EPS breakdown; capital. Continuing/discontinued partitions are meaningful. Totals and net lines are not additive with components. EPS rows A35–A41 are Rial/share, not million Rial. |
| **T02 — صورت سود و زیان جامع** | Net profit brought forward; revaluation surplus; foreign-operation translation difference; related tax; other comprehensive income after tax; total comprehensive income. Net profit repeats T01 and is not a second income flow; total is not additive with components. |
| **T03 — صورت وضعیت مالی** | Asset balances and components (cash, bank claims, government claims, facilities, investments, related-party claims, receivables, fixed/intangible assets, legal deposit, other assets); equity components (capital, capital-in-progress, share premium/reserves, revaluation/FX, retained earnings, treasury shares); liabilities (bank debt, customer deposits, dividends payable, debt securities, tax/provisions, employee obligations, deposit-holder interests); totals. INSTANT/stock family; totals are not additive. A95 is a section caption. Current/non-current classification is not evidenced. |
| **T04 — صورت تغییرات در حقوق مالکانه** | Equity roll-forward: opening/restated balances, error/policy adjustments, net profit, OCI, dividends, capital increases, treasury-share transactions, transfers/reserve allocations, closing balances. A131–A151 contain opening/prior-year/restatement context; A152–A165 current-period movement partition. This is a matrix: column headers identify equity component and period. Never add opening/closing balances to movements. |
| **T05 — صورت جریان‌های نقدی** | Operating, investing and financing cash flows; asset purchases/sales; capital/share-premium/treasury-share cash; facilities and debt-instrument proceeds/payments; lease principal/interest; dividends; net cash change; opening/closing cash; FX effect; non-cash transactions. Separate period flows from cash balances and reconciliation items. A190 is an intermediate subtotal; A209–A212 are reconciliation roles. |
| **T06 — مانده تسهیلات اعطایی و ذخیره مطالبات مشکوک‌الوصول** | Facilities/claims on public and private parties; private Rial/FX split; total; deductions; future-period interest; other deductions; end-period balance; collateral; specific/general provision bases, rate and amount. Stock family. A250 is a percentage, not money. Gross/deduction/net relationships and exact column meanings must be confirmed from header paths. |
| **T07 — مانده سپرده‌های دریافتی از مشتریان** | Rial deposits by short-term/special short-term/long-term; interest-bearing total; non-interest-bearing deposits; Rial total; FX deposits. Stock/INSTANT; deposit type and currency are dimensions. Totals are not additive with components. Average-rate fields and forecast narrative are separate measures/roles, not balances. |
| **T08 — اقلام زیر خط** | Customer obligations for letters of credit, issued guarantees, other customer commitments, managed funds/similar items. Off-balance-sheet commitments; do not reclassify as balance-sheet assets/liabilities. Distinguish customer vs bank obligation only if header evidence supports it. |
| **T09 — اطلاعات حق‌الوکاله و کفایت سرمایه** | Bank share of pooled income; depositors’ share; declared agency-fee rate; applied fee amount; excess/shortfall profit payable; capital adequacy ratio. Amount, rate and ratio are distinct. A305 is rate; A308 ratio. |
| **T10 — درآمد حاصل از تسهیلات اعطایی و سپرده‌گذاری** | Facility income by contract (installment sale, ju’alah, lease-to-own, salam, mudaraba, civil partnership, debt purchase, paid L/C/guarantee, FX, qard al-hasan, other); total facility income; legal-deposit award; bank-deposit income; debt-security/other deposit income; combined total. Flow income detail. Likely detailed presentation of T01 amounts; do not double count. Average interest rates, if present in columns, are separate RATE facts. |
| **T11 — خالص سود (زیان) سرمایه‌گذاری‌ها** | Equity-investment income; gain/loss on disposal; gain/loss from impairment-provision adjustment. Separate event types. Relationship to T01 and T12 is not presumed identical. |
| **T12 — وضعیت شرکت‌های سرمایه‌پذیر** | Investee entity names (Parsian Exchange, unlisted companies, Parsian Data Processing Group, Bank Parsian Financial Group). Entity is a controlled dimension, not a Metric. Column meaning (ownership %, cost, income) must be read from literal headers; ownership is a ratio, cost/income monetary. |
| **T13 — سایر درآمدها و هزینه‌های عملیاتی** | Other operating income section/row and total; other operating expense section/row. Income and expense are distinct. A365 is a total, not additive to A363. Overlap with T01/T14 requires reconciliation. |
| **T14 — خالص سایر درآمدها و هزینه‌ها** | Other income and other expense components. Although the title says net, the observed row axis has no explicit net row; do not fabricate one. Overlap with T13/T01 remains unresolved. |
| **T15 — هزینه‌های اداری و عمومی** | Administrative/general expense flow. Likely detailed presentation of T01 administrative expense; do not treat both representations as additive until reconciled. |
| **T16 — هزینه مالی** | Interest/finance expense on facilities from other banks/credit institutions; Central Bank overdraft penalty; other finance expenses. Components only; no total row observed. Reconcile with T01 finance expense without double counting. |
| **T17 — برنامه شرکت در خصوص تقسیم سود** | The only body row is row 405; A405 is a numeric gray-owned fact (`-44764295`, numeric cell, no formula), not a row label. Its literal column header at A404 identifies accumulated profit/loss at the end of the previous financial year. The five A:E columns carry distinct measures and temporal/value roles; see the cell-level evidence below. Do not assign canonical Metric IDs or infer exact period dates from these labels. |

## 3. Unit and measure decisions

- The workbook repeatedly states that monetary amounts are in **million Rial** (including A9, A59, A78, A129, A175, A237, A265, A278, A296, A301, A312, A335, A352, A360, A375, A385 and A394). This matches the settled project-wide reporting unit.
- EPS at A35–A41 is explicitly Rial per share and must not be scaled as million Rial.
- A250 provision coefficient, A305 agency-fee rate, A308 capital adequacy, A354/G354 ownership, and percentage-change columns are rates/ratios, not monetary amounts.
- Average deposit/loan interest rates are RATE observations; dates and fiscal periods are temporal context. Rial/FX labels are currency-denomination dimensions; do not infer FX currency code or convert without evidence.
- Unit assignment for T08/T12 and non-cash transaction rows depends on their exact column headers, not the section title.

### T17 cell-level evidence (current workbook hash above)

The exact cell extraction resolves the former A405 anomaly. The source cell is numeric (`data_type=n`), has no formula, is gray-positive and is owned by T17. The T17 header row is A404:E404 and the sole body row is 405. Thus the raw row-axis extraction's inclusion of A405 among `row_labels` is a classification defect; it is a data cell under a column header.

| Cell | Literal column header | Raw value | Evidence-based value semantics | Mapping boundary |
|---|---|---:|---|---|
| A405 | مبلغ سود (زيان) انباشته پايان سال مالي گذشته | -44764295 | AMOUNT, million Rial by project convention; previous-financial-year closing balance, candidate INSTANT | Metric ID and exact Jalali date remain unassigned |
| B405 | سود سهام پيشنهادي هيئت مديره در سال مالي گذشته | 0 | AMOUNT, million Rial; prior-year board dividend proposal, proposal status rather than an asserted paid amount | Metric ID and exact fiscal-year date remain unassigned |
| C405 | مبلغ سود (زيان) خالص سال مالي گذشته | -9124895 | AMOUNT, million Rial; prior-financial-year net profit, candidate DURATION | Metric ID, exact dates and audit/restatement state remain unassigned |
| D405 | سود سهام مصوب مجمع سال مالي گذشته | 0 | AMOUNT, million Rial; prior-year AGM-approved dividend amount | Metric ID, exact fiscal-year date and payment status remain unassigned |
| E405 | پيشنهاد هيئت مديره درخصوص درصد تقسيم سود سال مالي جاري | 0 | RATE/PERCENT, not money; current-financial-year board payout proposal, candidate PLAN | Exact horizon and canonical Metric ID remain unassigned |

The five gray cells remain in the 459-cell ownership set. This correction changes their semantic treatment, not their structural ownership. The 218 count in DB-ING-007 is the raw extraction count and should not be presented as 218 verified descriptive labels without correcting for A405. **Important lineage rule:** the DB-ING-007 JSON is preserved as raw extraction evidence and still carries the erroneous `same_row_label=A405` path on each of the five T17 links (A405:E405). A downstream semantic consumer must apply this DB-ING-009 override: T17 has no descriptive yellow row label; A404:E404 are the five semantic field headers, and A405:E405 are the corresponding values. Do not propagate A405 as the row label for B405:E405. This is a semantic-path correction only; it does not change the 459-cell structural ownership, source coordinates, raw values, or DB-ING-007 artifact.

## 4. Cross-table duplicate controls

Potential summary/detail or related presentations requiring explicit reconciliation: T01↔T02 net profit; T01↔T10 facility/deposit income; T01↔T11 investment gain/loss; T01↔T13/T14 other income/expenses; T01↔T15 administrative expense; T01↔T16 finance expense; T03↔T06 facilities and T07 deposits; T03 cash↔T05 opening/closing cash; T11↔T12 investee-level values; T04 equity/profit/dividend movements↔T01/T02/T05. Each relationship must be classified as same fact, summary/detail, reconciliation, or merely related context. Never sum duplicate representations.

## 5. Temporal and value-role status

- T03, T06, T07 and T08 are balance/position families with INSTANT reporting-date roles where the exact date is explicit in the column header. T06/T07/T08 owned cells are classified in DB-ING-010.
- T01/T02/T05/T09/T10/T11 are duration/flow candidates only where the column header explicitly states a reporting period. Comparative columns retain their own dates and audited/restated labels.
- T04 current-period owned cells (rows 153–165) are classified in DB-ING-010: rows 153–164 are six-month movements/subtotal, row 165 is the closing balance at 1403/06/31; columns B–K are equity components and L is total.
- T12 owned cells are six-month investee observations with explicit entity, ownership percentage, investment cost and investment-income columns.
- T13–T16 carry a date context, but their duration/instant role is not fully established by the header path alone.
- T17 prior-year amount fields and current-year proposed payout percentage are classified in DB-ING-010 at the field/value level. Do not infer a broader dividend Metric Catalog.
- Forecast narrative is not a FinancialFact. A numeric plan value is eligible only when its measure and horizon are explicit.
- Comparative observations retain their actual period and comparative context. The single six-month workbook does not justify hardcoding one period across all cells.

## 6. Specific unresolved gates

The 459-cell follow-on matrix is maintained in `DB-ING-010_PARSIAN_BANK_PERIODIC_459_CELL_SEMANTIC_MAPPING_CANDIDATE.md` and `parsian_bank_periodic_cell_semantic_mapping_candidate.json`. Its latest summary is 227 cells with non-candidate measure, row and temporal classifications, and 232 cells with at least one candidate or unresolved dimension.

Resolved at cell level in DB-ING-010:
- T04 current-period equity roll-forward: 143/143 owned cells have row, equity-component column, unit and temporal classifications. Historical opening/restatement rows are not included in the gray-owned cell set.
- T06: 48/48 cells mapped to current, past-due, overdue and doubtful categories at 1403/06/31; provision coefficient is percentage, other measures are monetary.
- T07: 7/7 deposit balance cells classified at 1403/06/31; totals remain non-additive with component rows.
- T08: 4/4 off-balance-sheet commitment/managed-funds cells classified at 1403/06/31; not reclassified as on-balance-sheet assets/liabilities.
- T09: 6/6 amount/rate/ratio cells classified for the six-month period.
- T12: 12/12 investee observations mapped to entity rows and ownership/cost/investment-income columns.
- T17: five horizontal field/value cells resolved; A404:E404 are field labels and A405:E405 are values. Raw DB-ING-007 remains unchanged.

Remaining gates:
1. Complete the row, measure and temporal classification for T01, T02, T03, T05, T10, T11 and T13–T16 using exact header paths and accounting semantics.
2. Review 368 outside-bounds non-empty cells as context/percentage/narrative only; do not expand ownership without a documented structural finding.
3. Merged geometry (101 ranges) is extracted but not in the current matcher fingerprint; decide this separately as a structural contract.
4. Obtain an independently authenticated later-period BANK workbook for drift/adapter/writer acceptance. One workbook cannot establish universal later-period stability.
5. Keep historical DB-DES-015/016 values excluded because their workbook hashes differ.
6. Do not assign canonical Metric IDs or enable executable ingestion mapping until semantic definitions, duplicate controls and owner approval are complete.

## 7. Conclusion

This proposal is the row-semantic foundation. The 459-cell follow-on matrix in DB-ING-010 is a reproducible cell-level candidate, with 227/459 cells currently classified across measure, row and temporal dimensions and 232/459 still carrying candidate or unresolved semantics. Neither document completes the canonical Metric/Dimension catalog or authorizes ingestion. Tasks 007/008 remain PARTIAL; Tasks 016/033 remain PARTIAL pending their independent structural, catalog, approval and later-period acceptance gates.

## Sources

- excel/parsian_periodic.xlsx (SHA-256 above)
- database/reports/DB_ING_007_PARSIAN_CURRENT_WORKBOOK_ROW_AXIS_AND_UNIT_EXTRACTION.md
- database/reports/parsian_current_workbook_row_axis_and_unit_extraction.json
- database/reports/BANK_PERIODIC_METRIC_DIMENSION_MAPPING_PROPOSAL.md (provisional framework)
- database/dictionaries/header_dictionary.json v1.1
- database/reports/DB_ING_004_BANK_SHARED_TEMPLATE_STRUCTURAL_CATALOG_MAPPING.md
