# DB-IMPL-003 — Canonical Share History Design Assessment

Repository: `analyzer`

## Objective

Prepare a technical design for supporting share-count history and corporate actions in the canonical Stage 5 path.

This is a DESIGN-ONLY task. Do not implement the design.

## requiered files 

src/models/canonical.py
src/models/share_action.py
src/forecast/queries.py
src/forecast/service.py
src/forecast/canonical_adapter.py
src/tests/test_stage5_forecast.py

database/reports/DB_IMPL_002_CANONICAL_STAGE5_STAGE6_READ_BRIDGE.md
database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md

## Existing verified constraints

- DB-IMPL-002 has an owner-verified result of 370 passed tests across six suites.
- Canonical Stage 5 currently does not load canonical share-count history.
- Canonical mode rejects the legacy `share_count` override.
- Legacy Stage 5 currently uses `ShareCountHistory` and `CorporateAction`.
- Canonical and legacy financial inputs must not be mixed.
- Existing KPI and forecast formulas must remain unchanged.
- Jalali dates and point-in-time publication visibility are authoritative.
- No derived or calculated values may be persisted.
- No real database may be opened or modified.

## Required assessment

1. Inspect the existing `ShareCountHistory` and `CorporateAction` models and their Stage 5 consumers.
2. Identify the exact fields and temporal rules needed to reproduce the existing weighted-average-share behavior.
3. Determine whether canonical financial facts can represent these inputs safely or whether dedicated canonical entities are required.
4. Define point-in-time rules for publication, effective dates, and corporate-action visibility.
5. Explain how provenance, corrections, duplicate detection, and missing values should work.
6. Identify how the canonical implementation can preserve existing Stage 5 behavior without reading legacy share-history records.
7. Identify required schema, migration, ingestion, adapter, and test changes, but do not make them.

## Strict restrictions

- Do NOT modify any source files.
- Do NOT create or modify migrations.
- Do NOT modify database contents.
- Do NOT invent production metric mappings or approvals.
- Do NOT run tests.
- Do NOT modify `WORKFLOW_RULES.md`.
- Do NOT change forecast formulas or existing legacy behavior.
- Do NOT introduce persisted weighted-average or other derived share values.

## Deliverables

1. A concise technical design with recommended canonical data model.
2. A comparison of alternatives and reasons for the recommended approach.
3. Exact proposed schema fields and constraints, if new entities are required.
4. Point-in-time and Jalali temporal rules.
5. A phased implementation plan with dependencies.
6. Required regression tests.
7. A list of unresolved decisions, distinguishing genuine owner approvals from technical decisions the agent can make.
8. Update the DB-IMPL-003 design report and Master Packet only with the design findings. Do not mark implementation complete.

Do not ask the owner questions about technical design choices. Make recommendations and clearly identify any change that would require explicit approval before implementation.