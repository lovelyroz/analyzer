# DB-STD-002 / DB-STD-003 — Cross-Task Reconciliation

**Date:** 2026-11-19  
**Purpose:** Consolidate existing evidence and separate completed sub-deliverables from genuine blockers. This document does not approve unresolved financial semantics or authorize implementation.

## 1. Executive result

| Task | Evidence/design already complete | Genuine remaining gate | Status |
|---|---|---|---|
| DB-STD-002 — Monthly activity reports | Six-category parent taxonomy approved; three bank workbooks reviewed; 18 candidate Metrics and 7 candidate Dimensions inventoried; owner-confirmed rules for issuer selection, blank-label rows, restatement selection, ambiguity questions and non-double-counting recorded | Final canonical Metric/Dimension and temporal/value contracts; several semantic owner decisions; complete coverage validation; explicit owner approval | PARTIAL |
| DB-STD-003 — Periodic financial reports | Independent report family defined; 17-entry bank periodic Header dictionary v1.1 exists; two bank samples compared; 16 initial Headers found in both and 17th added by decision; owner clarified period columns and extraction-scope principle | Restatement basis/bridge; supplementary and multi-level table scope; comprehensive-income output defect; representative validation of 3/6/9/12-month reports; issuer identity for the purported third sample | PARTIAL |

The completed work below must not be re-run as if it were absent. The tasks remain PARTIAL because their remaining gates are substantive, not merely because their reports are unfinished.

## 2. DB-STD-002 — monthly activity reports

### 2.1 Completed and evidenced

1. The parent taxonomy is exactly six peer categories, approved by the owner on 2026-11-11:
   - operating income;
   - non-operating income;
   - operating expenses;
   - non-operating expenses;
   - balances and positions;
   - operational amounts and volumes.
2. The taxonomy applies only to monthly activity reports; it must not be reused for periodic 3/6/9/12-month financial statements.
3. The monthly workbooks of Saman, Mellat and Saderat have been reviewed. Saderat issuer identity was explicitly confirmed by the owner; issuer identity must be selected/confirmed by the user on ingestion, not guessed from filename or workbook layout.
4. The consolidated candidate register contains 18 candidate Metrics and 7 candidate Dimensions. These remain candidates, not approved canonical definitions.
5. The following rules are already established and should not be reopened without new evidence:
   - a data row whose first/label cell is blank is ignored as a whole;
   - restated/final values are the primary analysis values; earlier/original and adjustment values are retained as related evidence and not double-counted;
   - an ambiguous Header or economic meaning stops processing for a specific clarification; unresolved ambiguity rejects the whole report;
   - totals and detailed rows are not both counted as independent economic inputs;
   - missing disclosure is not zero;
   - sign alone does not determine income versus expense;
   - source Header text is preserved; company-specific Header mapping is distinct from the six-category parent taxonomy.
6. Cross-bank observations support these candidate families across all three samples: loan income, deposit income, debt-security income, investment income, fee/commission income, deposit-interest expense, financial expense, fee/commission expense, loan balances/flows, customer-deposit balances/flows, and bank investment balances. Three-sample occurrence is evidence, not final semantic approval.

### 2.2 Remaining blockers — no guessing

| Blocker | Why it remains open | Safe current treatment |
|---|---|---|
| Non-operating profit/loss rows and dual-nature items | Positive/negative values and combined profit/loss labels do not define canonical category by themselves | Preserve source meaning; do not assign income/expense category until semantic rule is approved |
| Loan/guarantee receivable rows | Labels such as borrowers for paid letters of credit/guarantees do not uniquely establish income, receivable, recovery or fee nature | Keep unresolved source-specific mapping; block canonical admission |
| Financial expense classification | Observed in multiple tables but operating/non-operating classification is not yet evidenced uniformly | Do not force into either expense category |
| FX and multi-currency | FX open position is observed, but currency amount scale, FX income/expense and rate-date semantics are not complete | Preserve position/FX attributes separately; no inferred transaction volume or conversion |
| Net change versus gross activity | Net movement in investment balances is not gross purchase/sale volume | Store only the evidenced concept; do not derive gross flows |
| Restatement/reclassification embedded in flows | Saderat note indicates some flows include adjustment/reclassification without a separately identifiable adjustment column | Keep source-specific quality/interpretation flag; do not generalize from one sample |
| Coverage completeness | Saman explicitly warns that operating income/expense summaries are incomplete; absence in a sample is not evidence of zero or non-existence | Mark coverage limitations; do not treat unobserved categories as zero |
| Final canonical register and approval | Current 18 Metrics / 7 Dimensions are candidates, and Gates C–G are not approved | Do not mark parent standard complete or authorize implementation |

### 2.3 Decision

DB-STD-002's parent taxonomy and cross-bank evidence collection are complete sub-deliverables. The full monthly banking standard cannot be marked DONE until Metric/Dimension, temporal/value, reconciliation, cross-bank validation and owner-approval gates are completed. Other industries require their own real samples; the bank standard must not be silently generalized to all industries.

## 3. DB-STD-003 — periodic financial reports

### 3.1 Completed and evidenced

1. Periodic financial reports are a separate report family from monthly activity reports. It covers 3-, 6-, 9- and 12-month fiscal periods; 12 months is the annual report.
2. “Cumulative/YTD” describes the temporal basis of flow values, not a separate report type. It does not apply to point-in-time balance-sheet facts.
3. The bank periodic Header dictionary exists at `database/dictionaries/header_dictionary.json`, version 1.1, with 17 Standard Headers and source Header variants.
4. The two compared samples are:
   - Saderat six-month report ending 1403/06/31, with issuer identity confirmed by the owner;
   - Parsian periodic workbook evidence recorded in `parsian_periodic_report_1.md` and follow-up reports.
5. All 16 initial Standard Headers were observed in both samples; the 17th was added by a later owner decision. Two punctuation-only source variants were reconciled under their existing Standard Headers. The phrase “توضیحات در خصوص تغییرات بااهمیت” in the second sample is not a principal Header and was not added.
6. The fiscal year in the validated sample runs 1403/01/01 through the end of Esfand.
7. The owner-confirmed Parsian column meanings are:
   - B: current six-month period ending 1403/06/31, unaudited;
   - C: comparative six-month period ending 1402/06/31, audited and restated;
   - D: prior full fiscal year ending 1402/12/29, audited and restated.
8. The approved scope rule is inverse: each extractable section must map to one of the 17 Standard Headers. Non-matching sections identified in the two samples are out of extraction scope; a page-level summary heading does not remove an otherwise matching standard section. Remaining in-scope Headers use the canonical database contract; no extra analytical taxonomy is created.
9. The user has confirmed that the dictionary file's current version is the working baseline. This is a design artifact, not proof that a software standard is activated.

### 3.2 Additional sample identity control

`postbank_periodic_report_1.md` is titled as a Postbank quarterly workbook inspection, but its own ambiguity register says the issuer/ticker must be confirmed because the filing title says Parsian while the filename says Postbank. It is not an admissible third-bank validation sample until issuer identity is established from an authoritative filing cover or exchange record. Do not count it as Postbank or Parsian evidence by filename.

Reports 1–3 for Parsian are audits/analyses of the same workbook, not three independent reporting-period samples. They cannot establish layout drift across different periods.

### 3.3 Remaining blockers — no guessing

| Blocker | Why it remains open | Safe current treatment |
|---|---|---|
| Restatement/reclassification basis | Comparative values are labelled restated, but the source evidence does not provide the reason or adjustment bridge | Keep audited/restated status separate from the numeric fact; do not invent restatement cause or bridge |
| Supplementary tables and multi-level structures | The 17-Header dictionary establishes principal sections, but some nested/supplementary tables need explicit in-scope/out-of-scope decisions and parent-child interpretation | Extract only when the table's meaning and relationship to a Standard Header are unambiguous |
| Comprehensive-income statement output defect | Existing review records a system/output error for this statement; the source-level mapping alone cannot establish whether the defect is in extraction, transformation or display | Keep this path blocked pending reproduction and root-cause evidence; do not mask it by excluding the statement |
| 3/6/9/12-month generalization | Current validated samples are six-month reports; a quarterly/three-month sample and a nine-month sample are needed to validate duration rules and year-end behavior | Do not infer standalone-quarter values or generalize all duration semantics from six-month samples |
| Third-sample identity | Postbank-named report conflicts with the issuer name in the filing evidence | Do not count it until issuer is confirmed |
| Temporal type per table | Flow, stock, ratio, quantity and narrative data coexist in a workbook; “period ended” alone is insufficient to classify every value | Assign duration/instant basis per fact/table only from its own header and row semantics |

### 3.4 Decision

The 17-Header dictionary and two-sample comparison are completed sub-deliverables. DB-STD-003 remains PARTIAL until the restatement basis, supplementary structures, comprehensive-income defect and representative 3/6/9/12-month validation are resolved. The dictionary is not an implementation-ready ingestion profile.

## 4. Work sequencing to prevent loops

1. Do not repeat the completed taxonomy, three-bank inventory, 17-Header dictionary creation, or two-sample comparison.
2. Resolve DB-STD-002 semantic blockers as a grouped decision set, then freeze the banking candidate register and complete the temporal/value and reconciliation gates.
3. For DB-STD-003, first establish an authenticated three-month and nine-month sample with verified issuer identity; then handle restatement and supplementary tables against the same standard.
4. Reproduce and isolate the comprehensive-income output defect separately; do not let a display/output issue silently change extraction scope.
5. Only after these gates are complete should either task be marked DONE. No code, ORM, schema, migration, database or tests were changed/run for this reconciliation.

## 5. Coordinated BANK-only progress — 2026-12-01

This dated update advances the existing work from the repository evidence. It does not erase the 2026-11-19 assessment or promote provisional mappings into approved catalogs.

### 5.1 Task 022 / DB-STD-002 — monthly standard

| Acceptance area | Disposition from current evidence | Remaining gate |
|---|---|---|
| Scope and parent taxonomy | **Satisfied:** BANK monthly activity only; the six owner-approved peer categories are fixed. | None for the taxonomy itself. |
| Sample evidence | **Satisfied as collection:** Saman, Mellat and Saderat review artifacts are present; their three-bank recurrence supports candidate families but does not prove complete coverage. | No additional review of the same samples is needed. A claim of exhaustive industry coverage still needs representative coverage evidence. |
| Candidate inventory | **Satisfied as a draft:** the integrated register has 18 candidate Metrics and 7 candidate Dimensions. The Saman register records source coordinates and explicit unresolved semantic issues. | Final approval must wait for unresolved definitions and reconciliation rules; do not relabel candidates as approved. |
| Temporal roles | **Resolved where source labels support it:** reported monthly columns are `DURATION/STANDALONE`; explicitly cumulative columns are `DURATION/YTD`; dated balances/opening/closing positions are `INSTANT` with no duration basis. Each cell/column keeps its own period and role. Net changes remain source-reported changes, not gross transactions. | Rows with date-only headers and ambiguous duration, embedded adjustments/reclassifications, and ambiguous movement semantics stay unresolved. |
| Value and reconciliation | **Resolved as safeguards:** missing is NULL/unknown rather than zero; explicit zero remains zero; source sign is preserved and does not assign income/expense; adjusted/restated final value is primary when explicitly identified; original and adjustment remain provenance; totals and detail are not both counted. | No general sign convention, cross-bank metric identity, or complete summary/detail reconciliation is evidenced for every candidate. |
| Ambiguity/admission | **Satisfied as policy:** clarification is required for material ambiguity; if unresolved, reject the whole report. | None for the policy; actual ambiguous mappings remain blocked until evidence/decision resolves them. |
| Final standard/approval | **Not satisfied.** | Resolve the remaining specific cases below and obtain approval of the final bank register/standard. |

The actionable unresolved cases are: (a) economic meaning and classification of paid letter-of-credit/guarantee receivables; (b) operating versus non-operating classification of financial expense where source evidence does not settle it; (c) sign and dual-nature treatment of profit/loss rows, including the negative investment-income observation; (d) FX income/expense versus the separately reported net open position and its rate-date semantics; (e) how net balance movement is represented without implying gross activity; (f) source-specific adjustments embedded in flows; and (g) coverage limits explicitly noted in the Saman sample. These are not requests to repeat recorded owner decisions.

### 5.2 Task 023 / DB-STD-003 — periodic standard

| Acceptance area | Disposition from current evidence | Remaining gate |
|---|---|---|
| Family boundary and dictionary | **Satisfied:** independent BANK periodic family; the current JSON dictionary has 17 approved Standard Headers and is authoritative. No monthly six-category taxonomy is applied. | None for the family boundary or the approved header names. |
| Extraction scope | **Satisfied as a rule:** inverse scope; only semantically matching approved headers are in scope. Unmatched narrative is excluded. Ambiguity stops the report; unresolved means whole-report rejection. | Per-report matching still requires authenticated structure and unambiguous semantics. |
| Sample comparisons | **Satisfied as existing evidence:** the Saderat and Parsian six-month sample reviews and follow-up structural evidence exist. The three Parsian report artifacts describe the same workbook. The Postbank-named artifact is identity-conflicted. | They do not provide independent three- and nine-month-period validation. |
| Structural header mapping | **Advanced to an evidence-backed candidate crosswalk:** Parsian title anchors identify candidate T01–T17 sections; see `BANK_PERIODIC_METRIC_DIMENSION_MAPPING_PROPOSAL.md` §5. | The title-to-Standard-Header mapping is structurally supported, but exact table/body/column geometry conflicts across historical audit artifacts and remains provisional pending source-workbook confirmation. |
| Semantic Metric mapping | **Not satisfied as final mapping:** the 17 headers remain structural identities; proposal candidates do not become Metrics by title. | Resolve row/column semantics and cross-presentation overlap from an authenticated workbook; no metric inference from section title. |
| Temporal contract | **Satisfied logically:** YTD applies to supported duration flows; INSTANT balances have no duration basis; comparative values belong to the publishing version and their own actual period; PIT begins at publication; source standalone quarters may be stored only when explicitly reported, while derived quarters and TTM are runtime-only. | Validate 3-, 9- and 12-month layouts and resolve date-only/forecast columns with representative source evidence. |
| Versioning/restatement | **Rules satisfied; sample bridge open:** preserve all versions and apply approved PIT and ranking rules. | The restatement reason/adjustment bridge is not evidenced. |
| Supplementary/output acceptance | **Not satisfied:** multi-level supplementary structures and the comprehensive-income output defect remain open. | Resolve parent/child inclusion/reconciliation; reproduce and isolate the output defect. |

### 5.3 Task 007 / DB-DES-002 — Metric identity and mapping

The logical separation is established in Architecture §DB-DES-002: Raw Header → approved Standard Header is structural; Standard Header → Metric/Dimension is semantic and context-aware. The 17 periodic headers are not metrics, and the monthly taxonomy is not applied to periodic reports. Candidate periodic Metric/Dimension groupings and monthly candidate registers are documented. Exact row/column semantic rules, approved metric identities and reusable reconciliation identities are not complete. **Status: PARTIAL.**

### 5.4 Task 008 / DB-DES-003 — Report/Period and multi-period contract

The logical contract and Architecture are aligned: a report has primary filing metadata, while each fact links to its own actual Jalali FinancialPeriod; INSTANT/DURATION and fact-level duration basis are independent; comparative period/context, audit/restatement status, publication availability and PIT are preserved. The same workbook may contain different temporal roles and periods across tables and columns. Physical constraints, financial-calendar operations, consumer/caller reconciliation and executable acceptance remain outside this documentation-only completion. **Status: PARTIAL.**

### 5.5 External evidence genuinely required

1. An authenticated BANK periodic workbook from a three-month period and one from a nine-month period; a twelve-month source is also needed to validate year-end boundary behavior if not already supplied by the current verified sample evidence.
2. The corrected Parsian workbook (or a hash-linked worksheet extract) to reconcile conflicting recorded table bounds and confirm the candidate title anchors/column structure. The workbook is not present in this repository checkout.
3. Source disclosure or an owner decision establishing the restatement/reclassification reason and bridge for the comparative values.
4. Source-complete evidence or a scoped owner decision for the open monthly semantic cases listed in §5.1; specifically the ambiguous items cannot be closed by reusing taxonomy approval.
5. Reproduction evidence for the comprehensive-income output defect, identifying whether it occurs in extraction, transformation or presentation.

No test, migration, database operation, workbook modification, code change or schema change was performed in this update.

## 6. Current candidate-state reconciliation — 2026-12-13

This update incorporates DB-ING-009/010/011 and the current canonical approval/writer boundary. It does not convert candidate classifications into approved Metric IDs or executable mappings.

### 6.1 DB-STD-002 monthly BANK

- The six-category parent taxonomy remains owner-approved for monthly activity reports only. It is not reused for periodic 3/6/9/12-month reports.
- The integrated monthly register still contains 18 candidate Metrics and 7 candidate Dimensions. It remains a draft, not an approved canonical catalog.
- The unresolved cases in §5.1 remain open: A28/A29 economic nature; operating/non-operating financial expense; sign/dual-nature profit/loss; FX income versus net open position and rate-date semantics; net movement versus gross activity; source-specific adjustments; and sample coverage limits.
- No additional review of the same Saman/Mellat/Saderat source samples is required. New evidence must resolve a specific semantic gate or expand representative coverage with authenticated source identity.

### 6.2 DB-STD-003 periodic BANK

- The approved 17-entry header_dictionary.json remains a structural Raw Header → Standard Header dictionary. The 17 titles are not Metrics, and the monthly taxonomy is not applied.
- DB-ING-009 provides an evidence-linked row-semantic proposal for the current hash-identified Parsian workbook. DB-ING-010 remains a 459-cell candidate: 227 cells classified across measure/row/temporal dimensions, 232 candidate/unresolved, and zero canonical Metric IDs.
- DB-ING-011 reviewed the 232 candidate records and supports additional semantic/temporal interpretation. Its 2026-12-07 supplement uses the owner-approved Parsian Farvardin fiscal start and BANK periodic YTD rule to resolve the nine date-only T13–T16 temporal cases in the report text. This is report-only evidence; the machine-readable DB-ING-010 JSON remains unchanged because the automatic approval review blocked overwriting it.
- D211 remains incorrectly classified as RATE_OR_RATIO in the unchanged JSON; DB-ING-011 identifies it as AMOUNT / million Rial, alongside B211. The separate D211 correction and the nine temporal updates must not be described as persisted in the candidate matrix.
- The report-level review does not assign Metric IDs, approve a template/version, or authorize ingestion. The independent 3/9/12-month sample gaps, corrected Parsian geometry/hash, restatement bridge, supplementary/multi-level scope, comprehensive-income output defect and Postbank identity conflict remain open.

### 6.3 DB-DES-002 Metric identity and mapping

- Architecture §7.2/§7.3 preserves the structural versus semantic boundary: Raw Header → approved Standard Header is structural; Standard Header/context → Metric/Dimension is semantic.
- Current models provide FinancialMetric, MappingRule/MappingDecision, CanonicalDimensionSet/Member, CanonicalIdentityBinding and scoped CanonicalApproval. The Excel adapter requires caller-supplied CanonicalInputSpec selections; the writer validates each metric/dimension identity against an active binding and scoped approval. This is a fail-closed execution boundary, not evidence that the candidate BANK mappings are approved.
- Exact metric identities, dimension identities/values, reusable cross-presentation reconciliation and executable cell mappings remain incomplete. Task 007 stays PARTIAL.

**Status unchanged:** Tasks 007, 022 and 023 remain PARTIAL. No candidate JSON, workbook, code, ORM, schema, migration, database or data was changed by this update. No tests or workbook inspection were performed.