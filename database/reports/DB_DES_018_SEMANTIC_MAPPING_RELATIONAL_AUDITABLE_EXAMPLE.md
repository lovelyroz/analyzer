# DB-DES-018 — Auditable Relational Example for Versioned Semantic Mapping

**Status:** DESIGN EXAMPLE — relational proof only; no ORM, migration, trigger, runtime resolver, seed, approval, ingestion, or operational database change is authorized  
**Date:** 2026-12-09  
**Depends on:** DB-DES-008, DB-DES-009, DB-DES-014, DB-DES-017 §§11–13

## 1. Purpose and boundary

This document builds the small auditable relational example agreed as the next Database task, before ORM design. It demonstrates one Metric, two Dimensions, several controlled DimensionValues, one SemanticMappingRule, one HeaderPath and one RowAxisPath, then classifies invalid cases by enforcement layer.

The sample is synthetic and BANK-scoped. All codes and labels below are illustrative only. They are not approved Parsian mappings, not production dictionary entries, and not evidence that a real workbook cell has this meaning.

The wording “two Header/RowAxis paths” is interpreted as the two axes needed by one rule: one HeaderPath plus one RowAxisPath. Under DB-DES-017 §13.1, one rule has exactly one consumer-scoped resolved Header context and one RowAxisPath. Two distinct HeaderPaths or two distinct RowAxisPaths are two semantic contexts and require two rules, unless a separately versioned path-group entity is designed and approved. A rule must not use a list or wildcard of unrelated paths.

No coordinate, raw workbook text, row/column number, observation ID, or workbook hash forms semantic identity.

## 2. Synthetic semantic tuple

Illustrative source context:

- HeaderPath: PERIOD_END → BALANCE_AMOUNT (“ending balance amount”).
- RowAxisPath: LIABILITIES → CUSTOMER_DEPOSITS → INVESTMENT_DEPOSITS.
- Metric: BANK_CUSTOMER_DEPOSIT_BALANCE.
- Dimension A: DEPOSIT_TYPE; selected value TERM_INVESTMENT.
- Dimension B: CUSTOMER_SECTOR; selected value PRIVATE_SECTOR.
- Temporal output: INSTANT; duration basis is absent.
- Measurement: source and canonical unit MILLION_RIAL, currency IRR, scale MILLION, basis CURRENCY_AMOUNT; identity conversion only.
- Scenario is omitted. The current V1 recommendation is ReportVersion grain, pending owner approval under DB-DES-017 §13.5.

This tuple is illustrative and does not assert that any real bank report uses these semantics.

## 3. Relational sample

### 3.1 Version and consumer scope

| Relation | Sample row | Purpose |
|---|---|---|
| InterpretationStandardVersion | ISV_BANK_PERIODIC_01; industry BANK; report type PERIODIC_FINANCIAL; template TV_BANK_PERIODIC_01; APPROVED | Immutable interpretation bundle |
| TemplateVersion | TV_BANK_PERIODIC_01 | Exact physical workbook structure |
| LayoutNode | NODE_DEPOSIT_TABLE; template TV_BANK_PERIODIC_01; role TABLE; header mode OWN | Consumer of source values |
| ResolvedHeaderSlot | RHS_DEPOSIT_BALANCE; consumer NODE_DEPOSIT_TABLE; source node NODE_DEPOSIT_TABLE; slot SLOT_BALANCE_AMOUNT; role DATA; path HP_PERIOD_END_BALANCE | Consumer-scoped resolved Header |
| RowAxisDefinition | RAD_DEPOSIT_TABLE; node NODE_DEPOSIT_TABLE; template TV_BANK_PERIODIC_01 | Row hierarchy definition |

This is an OWN example. For INHERIT, the consumer-scoped ResolvedHeaderSlot references the direct parent's source slot/path; it does not copy them. The direct-parent rule and binding mode require database protection plus resolver validation.

### 3.2 HeaderPath

| HeaderPath | Ordinal | HeaderLevel | HeaderLabelIdentity | Controlled token |
|---|---:|---|---|---|
| HP_PERIOD_END_BALANCE | 1 | HL_PERIOD_ROLE | HLI_PERIOD_END | PERIOD_END |
| HP_PERIOD_END_BALANCE | 2 | HL_MEASURE | HLI_BALANCE_AMOUNT | BALANCE_AMOUNT |

The path fingerprint is derived from the exact versioned definition, ordered level identities and approved label identities. It excludes coordinates, merged-range geometry and observed text.

### 3.3 RowAxisPath

| RowAxisPath | Ordinal | RowAxisLevel | RowLabelIdentity | Controlled token |
|---|---:|---|---|---|
| RAP_CUSTOMER_INVESTMENT_DEPOSITS | 1 | RAL_SECTION | RLI_LIABILITIES | LIABILITIES |
| RAP_CUSTOMER_INVESTMENT_DEPOSITS | 2 | RAL_CATEGORY | RLI_CUSTOMER_DEPOSITS | CUSTOMER_DEPOSITS |
| RAP_CUSTOMER_INVESTMENT_DEPOSITS | 3 | RAL_LEAF | RLI_INVESTMENT_DEPOSITS | INVESTMENT_DEPOSITS |

A physical row is linked to this reusable path by a separate RowAxisObservationBinding. Its row index is a locator, not part of the path fingerprint. Repeated physical rows may reuse the same path while retaining separate observation bindings.

### 3.4 One Metric

| metric_id | code | industry/report scope | value kind | lifecycle |
|---|---|---|---|---|
| MET_BANK_DEPOSIT_BALANCE | BANK_CUSTOMER_DEPOSIT_BALANCE | BANK / PERIODIC_FINANCIAL | INTEGER_AMOUNT | ACTIVE |

Metric identity is controlled; it is never created from an observed row label.

### 3.5 Two Dimensions and multiple DimensionValues

**Dimension catalog**

| dimension_id | code | Meaning | Scope |
|---|---|---|---|
| DIM_DEPOSIT_TYPE | DEPOSIT_TYPE | Deposit classification | BANK / PERIODIC_FINANCIAL |
| DIM_CUSTOMER_SECTOR | CUSTOMER_SECTOR | Customer sector | BANK / PERIODIC_FINANCIAL |

**DimensionValue catalog**

| dimension_value_id | dimension_id | code | Lifecycle |
|---|---|---|---|
| DV_DEMAND | DIM_DEPOSIT_TYPE | DEMAND | ACTIVE |
| DV_SAVINGS | DIM_DEPOSIT_TYPE | SAVINGS | ACTIVE |
| DV_TERM_INVESTMENT | DIM_DEPOSIT_TYPE | TERM_INVESTMENT | ACTIVE |
| DV_PUBLIC | DIM_CUSTOMER_SECTOR | PUBLIC_SECTOR | ACTIVE |
| DV_PRIVATE | DIM_CUSTOMER_SECTOR | PRIVATE_SECTOR | ACTIVE |
| DV_OTHER | DIM_CUSTOMER_SECTOR | OTHER_SECTOR | ACTIVE |

The catalog exposes a unique target on (dimension_id, dimension_value_id), or an equivalent pair using a value code. Each DimensionValue carries its owning Dimension. A membership row references that exact pair with a composite FK; two independent simple FKs are insufficient.

### 3.6 Metric-specific Dimension requirement

| metric_id | dimension_id | requirement | cardinality |
|---|---|---|---|
| MET_BANK_DEPOSIT_BALANCE | DIM_DEPOSIT_TYPE | REQUIRED | exactly 1 |
| MET_BANK_DEPOSIT_BALANCE | DIM_CUSTOMER_SECTOR | REQUIRED | exactly 1 |

This is a versioned Metric/Interpretation contract, not a global rule for every Metric. It defines the expected dimension set and cardinality. A composite FK proves ownership of a selected value; it cannot prove that all required Dimensions were selected.

### 3.7 One SemanticMappingRule and normalized outputs

**Rule header**

| Field | Sample value |
|---|---|
| rule_id | SMR_DEPOSIT_BALANCE_PRIVATE_TERM_V1 |
| interpretation_standard_version_id | ISV_BANK_PERIODIC_01 |
| template_version_id | TV_BANK_PERIODIC_01 |
| consumer_node_id | NODE_DEPOSIT_TABLE |
| resolved_header_slot_id | RHS_DEPOSIT_BALANCE |
| row_axis_path_id | RAP_CUSTOMER_INVESTMENT_DEPOSITS |
| qualifier_fingerprint | QF_EMPTY_V1 |
| lifecycle_state | ACTIVE |
| approval_ref | APPROVED_RULE_REF_EXAMPLE |

Candidate unique semantic key:

(interpretation_standard_version_id, consumer_node_id, resolved_header_slot_id, row_axis_path_id, qualifier_fingerprint).

**Normalized outputs**

| Output relation | Sample value |
|---|---|
| SemanticMappingMetricOutput | SMR_DEPOSIT_BALANCE_PRIVATE_TERM_V1 → MET_BANK_DEPOSIT_BALANCE |
| SemanticMappingDimensionOutput | Rule → (DIM_DEPOSIT_TYPE, DV_TERM_INVESTMENT) |
| SemanticMappingDimensionOutput | Rule → (DIM_CUSTOMER_SECTOR, DV_PRIVATE) |
| SemanticMappingTemporalOutput | INSTANT; duration_basis NULL |
| SemanticMappingMeasurementOutput | source and canonical MILLION_RIAL / IRR / MILLION / CURRENCY_AMOUNT; identity policy IDENTITY_MILLION_RIAL_V1 |
| SemanticMappingValuePolicy | INTEGER_AMOUNT; source state PRESENT_NUMBER; genuine zero remains zero; blank-to-zero requires a separate approved fallback rule |
| SemanticMappingApproval | Rule and outputs approved within ISV_BANK_PERIODIC_01 |

The two Dimension outputs are separate child rows, not an opaque JSON authority. Exactly one value is selected for each required Dimension.

## 4. Compact relational DDL sketch

Illustrative SQL-like notation only; this is not executable migration SQL. It shows essential relations and intentionally omits some composite scope columns.

```sql
CREATE TABLE DimensionValue (
    dimension_value_id TEXT PRIMARY KEY,
    dimension_id TEXT NOT NULL,
    value_code TEXT NOT NULL,
    UNIQUE (dimension_id, dimension_value_id),
    UNIQUE (dimension_id, value_code),
    FOREIGN KEY (dimension_id) REFERENCES Dimension(dimension_id)
);

CREATE TABLE SemanticMappingRule (
    rule_id TEXT PRIMARY KEY,
    interpretation_standard_version_id TEXT NOT NULL,
    template_version_id TEXT NOT NULL,
    consumer_node_id TEXT NOT NULL,
    resolved_header_slot_id TEXT NOT NULL,
    row_axis_path_id TEXT NOT NULL,
    qualifier_fingerprint TEXT NOT NULL,
    lifecycle_state TEXT NOT NULL,
    UNIQUE (
      interpretation_standard_version_id,
      consumer_node_id,
      resolved_header_slot_id,
      row_axis_path_id,
      qualifier_fingerprint
    ),
    CHECK (lifecycle_state IN ('DRAFT','ACTIVE','REVOKED','RETIRED'))
);

CREATE TABLE SemanticMappingDimensionOutput (
    rule_id TEXT NOT NULL,
    dimension_id TEXT NOT NULL,
    dimension_value_id TEXT NOT NULL,
    PRIMARY KEY (rule_id, dimension_id),
    FOREIGN KEY (dimension_id, dimension_value_id)
      REFERENCES DimensionValue(dimension_id, dimension_value_id)
);
```

The final schema must carry scope columns needed for composite ownership FKs across StandardVersion, TemplateVersion, consumer node, ResolvedHeaderSlot, RowAxisPath, Metric, Dimension and approvals. The semantic key is enforced by UNIQUE, not merely by a digest. The sketch is not a substitute for the composite-FK matrix.

## 5. Constraint ownership matrix

| Invariant | Database constraint / trigger | Resolver / Admission |
|---|---|---|
| Rule references exact StandardVersion and TemplateVersion | Composite FK + candidate UNIQUE parent key | Confirm selected standard is the ReportVersion's approved standard |
| Consumer node belongs to same TemplateVersion | Composite FK | Confirm actual extraction consumer |
| ResolvedHeaderSlot belongs to consumer and exact version | Composite FK; narrow trigger for OWN/INHERIT mode and direct-parent relation | Resolve exact slot; reject wrong binding mode |
| Header slot is DATA, not LABEL/CONTEXT/UNCLASSIFIED | Trigger where role cannot be expressed by FK; CHECK if role is materialized in constrained binding row | Reject non-DATA slot before rule lookup |
| RowAxisPath belongs to consumer node and exact version | Composite FK | Resolve complete ordered path; reject unapproved labels |
| Ordered path levels belong to definition and are unique | Composite FKs + UNIQUE ordinals | Check required levels and ambiguity |
| One Rule per complete semantic key | UNIQUE over full relational key | Require exactly one active approved match |
| Metric output is singular | One-to-one PK/FK or NOT NULL FK on Rule | Validate Metric applicability and lifecycle |
| DimensionValue belongs to selected Dimension | Composite FK (dimension_id, dimension_value_id) | Validate scope, approval and active state |
| At most one value per Dimension per Rule | PRIMARY KEY/UNIQUE (rule_id, dimension_id) | Reject duplicate/conflicting selections |
| All required Dimensions are selected | Not guaranteed by simple FK/UNIQUE; optional deferred trigger/materialized requirement relation for direct-write guarantee | Compare selected members with versioned Metric requirement |
| Rule and outputs are approved/active/in-scope | FK to immutable approval identity; trigger only for expressible state invariant | Validate status, revocation, scope and lifecycle at resolution and write |
| Temporal kind/basis shape | CHECK: INSTANT ⇒ basis NULL; DURATION ⇒ allowed basis | Compare with PeriodAssignment and report-family policy; BANK periodic requires YTD |
| Measurement completeness | NOT NULL/FK to immutable policy; CHECK local shape | Verify source evidence and exact conversion policy |
| Qualifier identity | UNIQUE canonical qualifier fingerprint | Normalize and sort deterministically; exclude presentation-only qualifiers |
| No duplicate extraction ownership | Existing Template extraction constraints | Ensure mapping does not create or broaden extraction ownership |
| Whole-report atomicity | Transaction/constraints; rollback on FK/trigger failure | Resolve/admit the entire report before commit |

A database constraint proves relational consistency, not every semantic truth. It cannot infer that a row label means a Metric, that a source Header expresses INSTANT, or that a unit is supported by the workbook. Those require approved mapping and resolver validation. Conversely, Python-only validation is insufficient for same-version ownership or Dimension/Value pair integrity.

## 6. Invalid scenarios and rejection layer

| Invalid scenario | Expected enforcement | Why |
|---|---|---|
| Rule references Header binding in TemplateVersion V2 while StandardVersion is bound to V1 | Database composite FK | Cross-version relation must be impossible even under direct SQL |
| Rule references RowAxisPath owned by another consumer | Database composite FK | Consumer ownership is relational integrity |
| INHERIT consumer references grandparent, not direct parent | Trigger + resolver | Parent-chain relation is not a scalar FK |
| OWN consumer references parent-owned slot | Trigger + resolver | Violates binding mode |
| LABEL/CONTEXT slot used as data Header | Trigger + resolver | Structural slot-role invariant |
| CUSTOMER_SECTOR value attached as DEPOSIT_TYPE output | Database composite FK | Wrong Dimension/Value pair |
| Same Rule has two DEPOSIT_TYPE values | Database UNIQUE/PK | At most one value per Dimension |
| Required CUSTOMER_SECTOR output is missing | Resolver/Admission; optional deferred trigger for direct-write guarantee | Completeness depends on versioned Metric requirement |
| No Rule matches required source context | Resolver | Unknown context rejects the report |
| Two active rules match | Resolver; UNIQUE prevents identical keys | Never use best-match or last-write-wins |
| Rule revoked or approval out of scope | Resolver + Writer revalidation | Approval validity is scope/lifecycle-sensitive |
| INSTANT mapping has YTD basis | Database CHECK + Resolver | Invalid temporal shape |
| BANK periodic DURATION uses STANDALONE | Resolver/Admission | Report-family policy; generic CHECK needs scope |
| Source unit unknown or contradicts approved Header semantics | Resolver | Requires source evidence |
| Same semantic key assigned conflicting outputs | UNIQUE + immutable output relations; Resolver detects conflict | Conflicting meaning cannot coexist |
| Unrecognized row/Header label | Resolver | No automatic Metric, Dimension, alias or catch-all |
| Blank row label forward-filled without structural evidence | Resolver | Axis resolution rule, not simple relational fact |
| One source row bound to two independent RowAxis paths in V1 | Unique observation binding + Resolver | V1 permits one path per consumer row |
| Source observations silently summed | Resolver/Admission | Aggregation requires explicit approved multi-input rule |
| One output fails after earlier rows are staged | Transaction rollback + whole-report admission | No partial report acceptance |

## 7. Resolver walk-through

1. Establish the exact ReportVersion, InterpretationStandardVersion and TemplateVersion.
2. Establish the unique consumer node and valid OWN or direct-parent INHERIT ResolvedHeaderSlot.
3. Resolve the complete HeaderPath for that slot.
4. Resolve exactly one RowAxisPath for the consumer row through RowAxisObservationBinding.
5. Normalize only under the approved versioned profile and aliases.
6. Build the exact semantic key: (standard, consumer node, resolved Header slot, RowAxisPath, qualifier fingerprint).
7. Query for exactly one active approved SemanticMappingRule.
8. Load the Metric and compare selected Dimension outputs with the versioned Metric requirement.
9. Validate every DimensionValue belongs to its Dimension, is active, and is approved in scope.
10. Validate actual PeriodAssignment, temporal kind/basis, source measurement evidence, canonical measurement policy and source value-state.
11. Produce a typed semantic selection for Admission; do not write from raw labels or coordinates.
12. Reject the entire report if any required observation has zero/multiple mappings or an invalid output.

Admission validates whole-report identity, duplicates/conflicts and source semantics. Writer revalidates critical scope/approval boundaries and persists the accepted report atomically. Writer must not invent missing meaning.

## 8. Conclusions and remaining gates

### Established at design level
- A Rule is a normalized relational bridge from one complete Header/RowAxis context to one Metric and zero-or-more Dimension/Value outputs.
- Two Dimensions are represented as separate relational child rows; their selected values are tied to their owning Dimensions.
- Dimension membership uniqueness and pair ownership are database-enforceable.
- Required-dimension completeness is a separate versioned contract and resolver responsibility unless an explicit deferred database strategy is added.
- Exact-one mapping, approval lifecycle, source interpretation and temporal/measurement compatibility require Resolver/Admission controls in addition to relational constraints.
- Cross-version and cross-consumer references must be prevented by composite FKs.
- Physical source locators remain evidence, not semantic identity.

### Not established
- No actual Parsian HeaderPath or RowAxisPath is approved here.
- No Metric or Dimension catalog item is approved for production.
- Scenario grain remains a separate owner decision; this example does not settle it.
- Measurement-policy normalization, approval schema and rule revocation behavior remain open.
- Final table consolidation, SQLAlchemy relationships, SQLite trigger syntax and migration order remain future design work.
- This document authorizes no ORM, migration, trigger, seed, catalog population, production approval, test, ingestion or operational DB change.

## 9. Next design step

Review this relational sample against the approved Template/Interpretation ownership contract and resolve the owner gates in DB-DES-017 §13.9. Only then should a separate design task produce the full composite-key/FK dependency graph and SQLite trigger specifications. Do not jump from this example directly to ORM implementation.
