# DB-DES-019 — Semantic Mapping Owner Decision Brief

**Date:** 2026-12-09  
**Status:** V1 technical decisions selected under delegated authority on 2026-12-09; design-only, no implementation authorization.  
**Inputs:** DB-DES-017 §11.11–§11.13 and §13.1–§13.9; DB-DES-018 §§3–9; current src/models/canonical.py and src/ingestion/canonical_writer.py.

## 1. Purpose

DB-DES-018 established an auditable relational example and separated database-enforceable integrity from Resolver/Admission semantics. Its §9 requires the owner gates in DB-DES-017 §13.9 to be resolved before the full composite-key/FK dependency graph and SQLite trigger design are frozen.

This note makes those gates decision-ready. It records current implementation evidence, a recommended V1 direction, consequences of each choice, and the exact scope of approval required. The user delegated technical decisions to the assistant and instructed it to proceed. The recommended V1 defaults below are therefore selected as the project design basis; this does not authorize ORM, migration, trigger, runtime, catalog seeding, or operational database changes.

## 2. Decision register

| ID | Owner decision | Recommended V1 direction | Why this is recommended | What approval would authorize |
|---|---|---|---|---|
| D1 | Scenario grain | One Scenario per ReportVersion; facts inherit it. Do not model Scenario again as a DimensionSet member. | Current ReportWriteMetadata accepts one scenario and approval per version; Writer applies it to every fact in that version. | Freeze the logical grain for future ORM design; any removal of the redundant Fact column still requires a separate migration authorization and historical audit. |
| D2 | Dimension catalogs | Controlled Dimension and DimensionValue catalog tables; each value has one owning Dimension; membership uses a composite FK (dimension_id, dimension_value_id). | Current member rows store independent strings and approval FKs; those FKs do not prove the value belongs to the named Dimension. | Design catalog identity, scope, lifecycle and pair-integrity constraints. No catalog seeding or production values are approved. |
| D3 | Metric dimension completeness | Versioned requirement relation scoped to the applicable InterpretationStandardVersion + Metric; each requirement states REQUIRED/OPTIONAL and cardinality. Resolver/Admission checks exact completeness. | FK/UNIQUE constraints prove selected-member integrity, not that all required Dimensions are present. | Define how required/optional dimensions and cardinality are represented and validated. Direct-SQL completeness trigger remains a separate technical choice. |
| D4 | Measurement and conversion | Reference an immutable, approved measurement/normalization policy that records source and canonical unit, currency, basis, scale and exact conversion identity. No free-text inference. | Existing facts retain source unit/currency/scale and conversion policy code; project policy already standardizes monetary amounts to million Rial, while nonmonetary metrics such as EPS must not be scaled as money. | Freeze policy identity and approval scope for future SemanticMappingRule outputs. Does not authorize new FX inference or changes to existing conversion behavior. |
| D5 | Rule lifecycle and scope | Version-scoped, immutable approved rules; explicit DRAFT → ACTIVE → REVOKED/RETIRED lifecycle; revocation prevents future resolution/writes but never rewrites historical facts. Exact scope is InterpretationStandardVersion + TemplateVersion + consumer + resolved Header slot + RowAxisPath + normalized qualifier identity. | DB-DES-017 defines exact semantic context and fail-closed zero/multiple-match behavior; current CanonicalApproval has active status but no SemanticMappingRule lifecycle model. | Freeze lifecycle semantics, approval scope and future resolver behavior. Revocation audit/history representation still needs schema design. |

## 3. Evidence and current-state boundary

### D1 — Scenario
- Current ORM stores scenario_approval_ref on CanonicalReportVersion and a separate scenario column on CanonicalFinancialFact.
- Current Fact uniqueness is (report_version_id, period_id, metric_id, dimension_set_id) and does not include the separate Fact scenario.
- Current Writer validates one scenario approval in report metadata and writes the same scenario to every Fact under that ReportVersion.
- Therefore ReportVersion grain matches current runtime behavior, but removing the duplicated Fact column is not authorized here.

### D2 — Dimension ownership
- CanonicalDimensionMember stores dimension_id and dimension_value_id as strings with separate approval references.
- It has uniqueness on (dimension_set_id, dimension_id), but no catalog FK proving the selected value belongs to that Dimension.
- The Writer hashes the incoming dimension tuple for canonical_key and checks persisted members on reuse. This is useful application validation, not database proof of canonical-key/member consistency.

### D3 — Completeness
- A composite FK can prove that a chosen value belongs to its Dimension.
- A uniqueness constraint can prevent two values for the same Dimension in one set.
- Neither proves that a Metric requires a Dimension that is absent. The expected set must be versioned and checked as a separate invariant.

### D4 — Measurement
- The current Fact model stores source_unit, source_currency, source_scale and value_conversion_policy.
- The existing project-wide rule remains: monetary report values are normalized to million Rial, including converted FX-equivalent monetary amounts; EPS and other nonmonetary per-share values are not monetary amounts and are not scaled as such.
- The new policy relation must preserve evidence and explicit approval; it must not infer an unstated source currency or introduce a competing monetary normalization convention.

### D5 — Lifecycle
- CanonicalApproval currently has approval_kind, external_identity, scope_json and is_active.
- That is not yet a complete immutable versioned lifecycle for a SemanticMappingRule and its normalized outputs.
- Historical accepted facts must remain reproducible after a rule is revoked; revocation must block future resolution rather than mutate or invalidate already persisted source facts.

## 4. Required adversarial acceptance once decisions are approved

1. Scenario cannot differ between facts under one ReportVersion; replay with a different scenario approval is rejected.
2. A DimensionValue from Dimension A cannot be attached to Dimension B, including by direct SQL.
3. A DimensionSet cannot contain two values for the same Dimension.
4. Missing REQUIRED and present-but-disallowed OPTIONAL dimensions are rejected against the exact versioned Metric requirement.
5. Canonical dimension representation is deterministic regardless of input ordering; persisted members must reconstruct the stored canonical identity.
6. A measurement policy cannot be substituted across incompatible Metric, industry, report family or InterpretationStandardVersion scope.
7. INSTANT has no duration basis; BANK PERIODIC_FINANCIAL DURATION remains YTD-only.
8. Revoked, retired, inactive or out-of-scope rules cannot resolve for new writes.
9. Revoking a rule does not rewrite historical facts or their provenance.
10. Zero or multiple semantic-rule matches reject the whole ReportVersion; no fuzzy fallback or last-write-wins.
11. Any invalid mapping/output causes whole-report rollback.

These are future acceptance requirements, not assertions that current ORM/Writer enforces them all.

## 5. Approval protocol

Decision record: D1–D5 are SELECTED for V1 under delegated technical authority. The selected defaults are exactly those in the recommendation column. Any later change requires a versioned design decision; it must not silently alter existing persisted facts or runtime behavior.

Selection of all five V1 defaults permits the next design task to produce:
- the full relational entity and composite-key/FK dependency graph;
- the SQLite CHECK/UNIQUE/FK/trigger responsibility matrix;
- migration ordering and backward-compatibility requirements;
- resolver/admission/writer boundary contracts and adversarial test specifications.

It does not authorize ORM changes, migration execution, triggers, seeds, production catalog population, Candidate approval, ingestion, or operational database access. Each implementation stage requires its own explicit authorization.

## 6. Status

- DB-DES-019 records the five V1 technical defaults selected under delegated authority; it is not a production approval or implementation authorization.
- No source code, ORM, Migration, Trigger, test, seed, approval, Candidate, or operational database was changed.
- No tests or application commands were run.
- DB-ING-006 / Task 033 remains 6/8 (75%); Database status-weighted progress remains 65%. This design note closes no operational acceptance criterion.
- Stage 7 remains outside this work and is untouched.
