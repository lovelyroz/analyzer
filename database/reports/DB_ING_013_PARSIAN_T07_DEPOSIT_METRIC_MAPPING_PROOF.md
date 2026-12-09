# DB-ING-013 — Parsian T07 Deposit Balance Semantic Mapping Proof

**Status:** Evidence-linked mapping prototype; NOT an approved Semantic Mapping Rule, Metric/Dimension Catalog entry, Template approval, or ingestion authorization  
**Date:** 2026-12-09  
**Source workbook:** `excel/parsian_periodic.xlsx`  
**SHA-256:** `55266751a5ae60666ebce05f1ed1c4df94a4f78fa0c764aa4a0dc4325db85`  
**Worksheet:** `Recovered_Sheet1`  
**Evidence:** DB-ING-009, DB-ING-010, DB-ING-011, DB-ING-012, and the locked 459-cell candidate JSON

## 1. Purpose and boundary

This report tests whether a small, already-classified BANK periodic table can be expressed as a candidate canonical semantic mapping without confusing source labels, physical columns, Metrics, Dimensions, or aggregation roles.

T07 is selected because its seven owned cells are already classified as monetary deposit balances, have an explicit reporting-date header, and are covered by the existing million-Rial workbook convention. This is a design proof only. It does not modify the locked DB-ING-010 candidate JSON or assign production Metric/Dimension IDs.

## 2. Exact source-to-semantic evidence

All seven cells are in T07, owned by the shared BANK periodic candidate, and use the column path `B266:C266 = مانده سپرده ها` and `C267 = در تاریخ ۱۴۰۳/۰۶/۳۱`. The table unit note is at A265. The values below are copied from the source-linked DB-ING-010 candidate; no calculations are introduced.

| Coordinate | Source row label | Source value | Candidate economic classification | Aggregation role |
|---|---|---:|---|---|
| C269 | سپرده های کوتاه مدت | 470781277 | Customer deposit balance; Rial-denominated category | Component |
| C270 | سپرده های کوتاه مدت ویژه | 453951 | Customer deposit balance; special short-term category | Component |
| C271 | سپرده های بلند مدت | 1678516940 | Customer deposit balance; long-term category | Component |
| C272 | جمع سپرده های هزینه زا | 2149752168 | Interest-bearing deposit balance | Subtotal; not additive to C269:C271 |
| C273 | سپرده های غیر هزینه زا | 710993381 | Non-interest-bearing deposit balance | Component |
| C274 | جمع سپرده های ریالی | 2860745549 | Total Rial-denominated customer deposits | Subtotal; not additive to C272:C273 |
| C275 | سپرده های ارزی | 418802062 | Foreign-currency-denominated customer deposit balance, reported under the workbook's million-Rial amount convention | Separate currency-denomination category |

For all seven cells:
- **Measure:** amount / monetary balance.
- **Reporting unit and scale:** million Rial, under the explicit workbook note and settled BANK reporting convention.
- **Temporal kind:** INSTANT.
- **Period:** 1403/06/31 (start and end are the same date).
- **Value role:** actual balance at reporting date.
- **Metric flow/stock compatibility:** STOCK.
- **Source blanks:** none of these seven values is a blank; no zero-fallback is implicated.

The denomination dimension (Rial versus foreign-currency deposits) must not be confused with the amount's reporting currency/scale. The workbook's million-Rial reporting convention does not, by itself, identify the underlying foreign currency code. No currency code is inferred.

## 3. Candidate canonical representation

A minimal candidate representation is:

- One Metric concept: **customer deposit balance** (candidate code only: `CUSTOMER_DEPOSIT_BALANCE`; not registered or approved).
- One categorical Dimension: **deposit bucket / aggregation class**.
- Candidate Dimension values: `SHORT_TERM`, `SPECIAL_SHORT_TERM`, `LONG_TERM`, `INTEREST_BEARING_TOTAL`, `NON_INTEREST_BEARING`, `RIAL_TOTAL`, `FOREIGN_CURRENCY_TOTAL`.
- Candidate temporal interpretation: INSTANT at 1403/06/31 for every owned cell.
- Candidate value type: monetary Rial amount, reported at million-Rial scale; Metric must be STOCK.

This representation is preferable to creating seven Metrics from seven row labels: the rows describe categories or roll-up levels of the same economic measure. The category Dimension preserves the distinction without making each workbook row a separate Metric.

The proposed Dimension values are not yet a complete hierarchy. In particular, the source does not explicitly establish a full parent-child taxonomy for all deposit products or a currency code for the foreign-currency category. The candidate values therefore identify source categories only; they do not authorize cross-category aggregation.

## 4. Duplicate and aggregation controls

1. C272 is a reported subtotal of interest-bearing deposit categories. It must not be added to C269, C270, or C271.
2. C274 is a reported Rial-deposit subtotal. It must not be added to C272 or C273.
3. C275 is a separate foreign-currency-denominated category. The source evidence does not establish whether it is included in another reported total outside the owned cells.
4. The candidate does not create a grand total by adding C274 and C275.
5. Any reconciliation or arithmetic equality is a quality-control signal only; no derived FinancialFact is proposed.

## 5. Catalog and implementation fit

The current ORM has a `FinancialMetric` model with `flow_or_stock` and `value_type`, and the canonical writer resolves a metric identity through an approved `CanonicalIdentityBinding` plus an active `CanonicalApproval`. The initial seed file currently defines eight generic Metrics (including `REVENUE`, `NET_PROFIT`, `EPS`, `TOTAL_ASSETS`, `TOTAL_LIABILITIES`, `TOTAL_EQUITY`, and `OPERATING_CASH_FLOW`); it does not define a customer-deposit Metric.

The existing schema can represent a Metric and a set of approved Dimension members on persisted facts. However, the reviewed code does not provide a versioned SemanticMappingRule catalog that binds:
- the approved TemplateVersion and layout node;
- the complete ordered row-axis and column-header paths;
- the exact source coordinate/slot context;
- Metric and Dimension identities;
- temporal kind, period/basis, unit, currency and scale;
- scenario/value role and duplicate/reconciliation policy.

DB-DES-014 explicitly requires this separation and states that the physical mapping-table design is a later task. Therefore this proof must not be translated directly into a seed-data change, an ad hoc approval row, a TemplateColumnSlot semantic label, or a runtime coordinate special case.

## 6. Approval decisions still required

Before this prototype can become executable:
1. Approve whether one `CUSTOMER_DEPOSIT_BALANCE` Metric with a deposit-bucket Dimension is the canonical economic model.
2. Approve the exact Dimension definition and controlled values, including how totals/subtotals are represented and prevented from being aggregated with their components.
3. Confirm the foreign-currency denomination treatment and whether a separate currency-code Dimension is required when the source does not identify the currency.
4. Approve the Metric's BANK scope, STOCK nature, monetary value type, and the unit/currency/scale mapping.
5. Approve the semantic mapping rule's scope, versioning, precedence, and provenance contract under DB-DES-014.
6. Validate the same semantic rule against an independent later-period BANK workbook before enabling production mapping.

No user decision is assumed by this report.

## 7. Result and next step

T07 demonstrates that seven owned source cells can be represented coherently by one candidate economic Metric and a categorical Dimension, while preserving subtotal and denomination distinctions. It does **not** establish a production-ready mapping catalog.

The next implementation-design step is to specify the versioned SemanticMappingRule persistence contract required by DB-DES-014, including exact approval scope and source-path key. Only after that design is reviewed should ORM/migration work be considered. The locked DB-ING-010 JSON remains unchanged; no Catalog registration, approval, code change, migration, test execution, workbook modification, or operational database access occurred.
