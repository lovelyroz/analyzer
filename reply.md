## 1. Executive Summary

The current code has two financial-fact models with different identities:

- Legacy `NormalizedFinancialFact` has **no scenario field** and is unique on company, period, metric, and source report version.
- `CanonicalFinancialFact` stores scenario on each fact. Its database uniqueness constraint **omits scenario**, so rows that differ only by scenario collide. The writer’s report-version metadata provides a scenario approval reference, but does not store a scenario value that the database can compare against each fact.

Canonical dimension sets have database-enforced membership uniqueness and fact-to-set foreign keys. However, there are no relational `Dimension` or `DimensionValue` tables in the current model; dimension IDs and value IDs are strings, with approval checks handled by application code. The database cannot ensure a value belongs to its stated dimension or that a dimension set contains every dimension required for a fact.

## 2. Scenario — Current Data Model

- [ReportVersion](/D:/winprojects/analyzer/src/models/report.py:37) contains no scenario value or scenario approval reference.
- [CanonicalReportVersion](/D:/winprojects/analyzer/src/models/canonical.py:74) stores `scenario_approval_ref` as a foreign key to `canonical_approvals`; it does not store the scenario identity itself.
- [CanonicalFinancialFact](/D:/winprojects/analyzer/src/models/canonical.py:144) stores `scenario` as a required string, defaults it to `ACTUAL`, and checks it against `ACTUAL`, `FORECAST`, and `PLAN`.
- [NormalizedFinancialFact](/D:/winprojects/analyzer/src/models/normalized.py:118) has no scenario field. The historical schema snapshot likewise has no scenario column for that table.
- Scenario is therefore a **fact-level attribute plus a report-version-level approval reference**, rather than a matching report-level scenario value. Forecast output records also have scenario fields, but those are a separate model in [forecast.py](/D:/winprojects/analyzer/src/models/forecast.py:38).

## 3. Scenario — Identity and Uniqueness Risks

**Confirmed:** `uq_canonical_fact_identity` is `(report_version_id, period_id, metric_id, dimension_set_id)` and excludes scenario ([canonical.py](/D:/winprojects/analyzer/src/models/canonical.py:162)). Two canonical facts differing only by scenario cannot coexist under that key.

**Confirmed:** the canonical writer takes scenario and its approval reference together in `ReportWriteMetadata`, validates the approval identity in `_validate_plan_context()`, saves the reference on the version, and writes the scenario string to every fact in the batch ([canonical_writer.py](/D:/winprojects/analyzer/src/ingestion/canonical_writer.py:52), [canonical_writer.py](/D:/winprojects/analyzer/src/ingestion/canonical_writer.py:343), [canonical_writer.py](/D:/winprojects/analyzer/src/ingestion/canonical_writer.py:228), [canonical_writer.py](/D:/winprojects/analyzer/src/ingestion/canonical_writer.py:267)). This path keeps them aligned through application logic.

**Confirmed database gap:** the database has no constraint tying `CanonicalFinancialFact.scenario` to the approval identity referenced by its `CanonicalReportVersion`. A direct database write can produce a mismatch even though the normal writer validates the approval first. Changing only scenario for an otherwise identical fact also conflicts with the fact uniqueness key.

**Confirmed for legacy facts:** scenario cannot distinguish legacy normalized facts because it is absent from both that model and its uniqueness key ([normalized.py](/D:/winprojects/analyzer/src/models/normalized.py:118)).

## 4. Dimensions — Actual Database Constraints

The current canonical representation is `CanonicalDimensionSet` plus `CanonicalDimensionMember`; there are no ORM models or tables named `Dimension` or `DimensionValue`.

- A set has a required, unique `canonical_key` ([canonical.py](/D:/winprojects/analyzer/src/models/canonical.py:127)).
- Each member has an FK to its set, and `uq_canonical_dimension_member` allows at most one member per `dimension_id` in a set ([canonical.py](/D:/winprojects/analyzer/src/models/canonical.py:133)).
- A member’s `dimension_id` and `dimension_value_id` are plain strings, with no FK or composite constraint between them. The database cannot verify that a value belongs to the named dimension.
- A fact requires an FK to an existing dimension set ([canonical.py](/D:/winprojects/analyzer/src/models/canonical.py:144)). It may still reference an empty set: there is no database rule requiring members or enforcing a report-specific complete set of dimensions.
- The writer’s `_get_or_create_dimensions()` hashes the requested dimensions, checks that an existing key’s members agree, and inserts approved members ([canonical_writer.py](/D:/winprojects/analyzer/src/ingestion/canonical_writer.py:722)). Those checks protect the writer path, not arbitrary database writes.
- `CanonicalFinancialFact` independently references a report version, period, metric, and dimension set. There is no composite constraint tying the period’s company to the report’s company.

## 5. Dimensions — Integrity Gaps

**Confirmed:** `uq_canonical_dimension_member` prevents two values for the same dimension within one set, but the database does not prevent a member’s value ID from being invalid for its dimension.

**Confirmed:** duplicate members for one dimension are prevented by the unique constraint. Repeated dimension values under different dimension IDs are allowed, which is not inherently invalid because the schema has no rule forbidding that.

**Confirmed:** database constraints ensure a fact’s dimension-set ID refers to an existing set and cannot be NULL. They do not ensure the set has the expected members or that `canonical_key` matches those members.

**Confirmed:** deletion of a set cascades to members, while fact-to-set has no `ON DELETE CASCADE` and ordinarily prevents deletion of a referenced set when foreign keys are enforced.

## 6. Relevant Repository and Service Paths

- Legacy report ingestion is in [ingestion/service.py](/D:/winprojects/analyzer/src/ingestion/service.py:123): `ingest_codal_report()` creates `Report`, `ReportVersion`, and raw facts. It does not set scenario or dimensions.
- Canonical persistence is centralized in [canonical_writer.py](/D:/winprojects/analyzer/src/ingestion/canonical_writer.py:357): `write_canonical_plan()` validates scenario approval and writes canonical facts. `_get_or_create_dimensions()` handles dimension sets and members.
- Canonical reads occur in [canonical_queries.py](/D:/winprojects/analyzer/src/forecast/canonical_queries.py:277): it reads scenario from each fact and loads dimension members by `dimension_set_id`.
- Forecast Stage 5 filters for `ACTUAL` in [canonical_adapter.py](/D:/winprojects/analyzer/src/forecast/canonical_adapter.py:311).
- No general repository layer for these fact and dimension models appeared in the inspected source paths; reads and writes are made by the service/adapters above.

## 7. Existing Test Coverage

- `test_database_fact_identity_and_value_state_constraints_reject_null_dimension_bypass` in [test_canonical_writer.py](/D:/winprojects/analyzer/src/tests/test_canonical_writer.py:1432) checks the fact uniqueness constraint, duplicate fact rejection, value-state checks, and required dimension-set reference. It does not test changing only scenario.
- `test_stage5_ignores_other_report_types_and_rejects_non_actual_scenarios` in [test_canonical_stage5_adapter.py](/D:/winprojects/analyzer/src/tests/test_canonical_stage5_adapter.py:100) checks read-path filtering for non-actual scenarios.
- `test_stage5_rejects_unit_mismatch_and_does_not_guess_dimension` and `test_stage6_filters_monthly_facts_and_does_not_guess_dimensions` cover application behavior around expected dimensions, but do not demonstrate database enforcement of dimension/value ownership.
- `test_normalized_identity_and_quality_status_constraints` in [test_task017_model_constraints.py](/D:/winprojects/analyzer/src/tests/test_task017_model_constraints.py:169) covers legacy normalized uniqueness and quality constraints.
- Migration 9 creates canonical tables from the active ORM metadata in [runner.py](/D:/winprojects/analyzer/src/migrations/runner.py:189). The historical schema snapshot includes the legacy normalized-fact uniqueness and FKs but no scenario column or dimension-set tables ([historical_v1_v8_schema.py](/D:/winprojects/analyzer/src/migrations/historical_v1_v8_schema.py:19)). This matches the current legacy model on the reviewed points. The canonical model’s uniqueness and member constraints are created by Migration 9 from current metadata.

## 8. Missing Regression Tests

- Insert canonical facts with the same report version, period, metric, and dimension set but different scenarios; assert the current uniqueness collision explicitly.
- Attempt a direct database write where the fact scenario disagrees with the version’s scenario approval identity; establish that the DB permits it today, and retain a test if a later constraint is introduced.
- Insert a canonical member with an arbitrary dimension/value pair; establish the current lack of relational ownership enforcement.
- Attach an empty dimension set to a fact and confirm whether the database accepts it.
- Test `ON DELETE` behavior for a referenced dimension set and its members under the project’s SQLite FK-enabled fixture.
- Test mismatched company ownership between a report version and its referenced period if that invariant is intended to be guaranteed by storage.

## 9. Decisions That Require Owner Approval

The audit identifies current behavior; it does not select a replacement design. Owner decisions would be needed before changing whether scenario belongs in a report version, fact identity, or both; whether scenario should participate in uniqueness; and whether dimension/value catalogs and complete-set requirements should be enforced relationally.

## 10. Recommended Next Steps (without implementation)

Use the findings above to decide the intended scenario identity boundary and dimension integrity guarantees before changing schema or writer behavior. Then add regression tests that capture those decisions at both the database and application layers.

**Files inspected:** `src/models/report.py`, `src/models/normalized.py`, `src/models/canonical.py`, `src/models/normalized_provenance.py`, `src/models/forecast.py`, `src/migrations/runner.py`, `src/migrations/historical_v1_v8_schema.py`, `src/ingestion/service.py`, `src/ingestion/canonical_writer.py`, `src/forecast/canonical_queries.py`, `src/forecast/canonical_adapter.py`, `src/tests/test_canonical_writer.py`, `src/tests/test_canonical_ingestion_admission.py`, `src/tests/test_canonical_stage5_adapter.py`, `src/tests/test_canonical_stage6_adapter.py`, and `src/tests/test_task017_model_constraints.py`.

**Files modified:** NO. **Project code, tests, scripts, migrations, and database commands executed:** NO. I used read-only shell commands to inspect files and search source. **Tests or application code executed:** NO. **Operational database accessed:** NO.