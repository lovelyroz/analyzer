# PROMPT 8 — Cross-Node Span Ownership and Mutation-Safe Integrity

## Objective

Continue BANK-only implementation after Prompt 7.

Prompt 7 introduced forward migrations 14 and 15, parent-bound UPDATE protection, and initial extraction-span validation.

The owner-run Prompt 7 focused suite passed: 46 tests.

Three remaining integrity gaps were identified in the source review and documented in:

- `database/reports/DB_MIG_003_ORM_MIGRATION_SCHEMA_ALIGNMENT_AUDIT.md`
- `database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md` §9.71

Implement and test the following without changing existing migration history.

## Mandatory rules

- Read `index.md` first as a navigation map.
- Read `WORKFLOW_RULES.md`; do not modify it.
- Read the two documents above and the relevant source files listed below.
- BANK-only scope.
- Preserve all approved design decisions.
- Never edit an existing migration definition or rewrite an applied migration record.
- Add forward migrations for both lineages where schema changes are required.
- Do not run tests, migrations, database scripts, or database operations.
- Do not inspect or modify any real, backup, staging, working, or recovery database.
- Tests must use isolated in-memory or temporary databases only.
- Do not run Git commands or commit, push, upload, or synchronize.
- Do not modify `reply.md`, `zErrors.md`, `temp.md`, or `WORKFLOW_RULES.md`.
- Do not change the Task 013 status to DONE.

## Initial files

1. `index.md`
2. `WORKFLOW_RULES.md` (read only)
3. `database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md`
4. `database/reports/DB_MIG_003_ORM_MIGRATION_SCHEMA_ALIGNMENT_AUDIT.md`
5. `database/reports/DB_DES_008_COMPANY_TABLE_TEMPLATE_RELATIONAL_SCHEMA_PROPOSAL.md`
6. `src/migrations/runner.py`
7. `src/models/template_catalog.py`
8. `src/ingestion/excel/template_repository.py`
9. `src/ingestion/excel/template_lifecycle.py`
10. `src/tests/test_template_catalog_repository.py`
11. `src/tests/test_historical_v9_recovery_lineage.py`
12. `src/tests/test_migration_12_constraints.py`

If another file is required, record its path and reason before inspecting it.

## Task 1 — Cross-node extraction ownership

DB-DES-008 §9.2 requires every positive extraction coordinate to belong to exactly one layout node.

Current Prompt 7 overlap enforcement is limited to the same node and source column.

Implement cross-node overlap prevention.

Requirements:

- Within the same worksheet and template version, two different nodes must not own overlapping extraction coordinates.
- Compare spans by source column and inclusive row interval.
- Reject any overlap across different nodes, including parent TABLE and child SUBTABLE nodes.
- Preserve the existing same-node/same-column overlap protection.
- Permit adjacent non-overlapping spans.
- Apply enforcement to both INSERT and UPDATE.
- Enforce at repository level and through SQLite triggers wherever feasible.
- Ensure the query is scoped to the same worksheet and template version; unrelated templates or worksheets must not conflict.
- Do not silently move spans between nodes or infer ownership.
- Preserve the rule that each target coordinate is represented exactly once.

Add tests for:
1. Same-node overlap remains rejected.
2. Cross-node overlap between two TABLE nodes is rejected.
3. Parent/child overlap is rejected.
4. Cross-node adjacent spans are accepted.
5. Different worksheets do not conflict.
6. Different template versions do not conflict.
7. Cross-node overlap introduced by UPDATE is rejected.
8. Direct SQL INSERT and UPDATE cannot bypass the rule.

## Task 2 — Protect existing spans from BODY range mutations

Prompt 7 validates BODY containment when a span is inserted or updated.

That alone does not guarantee integrity if a BODY range is later narrowed, changed, or deleted.

Implement mutation-side protection.

Requirements:

- Updating a BODY range must not leave any existing span outside all valid BODY ranges for its node.
- Deleting a BODY range must not leave an existing span without a containing BODY range.
- If another BODY range still fully contains a span, the mutation may be allowed.
- Preserve inclusive row and column semantics.
- Apply equivalent protection to direct SQL writes.
- Do not unnecessarily block harmless BODY range changes that preserve containment.
- Keep error codes deterministic and consistent with the existing template integrity errors.

Add tests for:
1. Narrowing BODY so an existing span becomes invalid: rejected.
2. Changing BODY coordinates while all spans remain contained: accepted.
3. Deleting the only BODY range supporting a span: rejected.
4. Deleting one of multiple BODY ranges when another still contains all affected spans: accepted.
5. Direct SQL UPDATE and DELETE enforcement.

## Task 3 — Protect effective column slots from invalidating spans

Prompt 7 checks that each span maps to a locally owned or inherited slot when the span is inserted or updated.

Now ensure later slot or binding mutations cannot invalidate existing spans.

Requirements:

- Prevent deleting or changing a local column slot if an existing span depends on that slot and no equivalent valid effective slot remains.
- For inherited children, consider every child span that resolves its effective slot through the parent.
- Prevent parent-slot changes from silently invalidating inherited child spans.
- Protect header-binding changes or deletion when existing spans depend on the current OWN/INHERIT resolution.
- Permit a mutation only when all affected spans still resolve to a valid effective slot after the mutation.
- Preserve direct-parent-only inheritance.
- Do not copy inherited slots into child rows.
- Enforce direct SQL writes wherever technically feasible.
- Keep repository validation and database triggers consistent.

Add tests for:
1. Deleting an unused slot is permitted.
2. Deleting a slot used by a local span is rejected.
3. Changing the source column index of a used slot is rejected unless all affected spans remain valid.
4. Deleting a parent slot used by an inherited child span is rejected.
5. Changing an inherited child's binding so its spans no longer resolve is rejected.
6. Harmless slot changes remain permitted.
7. Direct SQL mutation cannot bypass the guards.

## Task 4 — Historical-v9 behavioral regression coverage

The Prompt 7 historical-v9 test verifies that required trigger names exist, but the behavioral tests primarily use the clean-install fixture.

Add equivalent behavioral tests against a database created through the historical-v9 continuation lineage.

At minimum, prove through the historical-v9 path:

- Parent TABLE range narrowing is rejected when it invalidates an existing child.
- Cross-node span overlap is rejected.
- BODY range mutation cannot invalidate existing spans.
- Parent slot mutation cannot invalidate inherited child spans.
- Valid adjacent spans and harmless range/slot changes remain accepted.

Use only an isolated temporary test database and the existing historical-v9 fixture approach.

Do not run these tests.

## Task 5 — Forward migration lineage

Inspect the current migration registry before selecting new versions.

Prompt 7 currently reports:

- Clean lineage: migration 14 `template_catalog_guard_hardening`.
- Historical-v9 lineage: migration 15 `template_catalog_guard_hardening_after_legacy_v9`.

If new database triggers are required:

- Add a new clean-install forward migration after the current clean version.
- Add a separate historical-v9 forward migration after the current historical version.
- Use distinct migration names.
- Preserve all existing migration definitions and ledger history.
- Make the new migrations transactional, preflight-safe and idempotent under the project's established conventions.
- Ensure both lineages install identical effective integrity rules.
- Add tests for both migration ledgers, repeated invocation, trigger presence and behavioral enforcement.
- Do not execute migrations.

## Task 6 — ORM, repository and trigger alignment

Review all changes together.

Ensure:
- Repository validation and SQLite enforcement express the same ownership rules.
- Same-node and cross-node overlap semantics agree.
- BODY mutation rules agree with span containment semantics.
- OWN and INHERIT slot resolution agrees across ORM, repository and triggers.
- Parent/child ownership remains consistent.
- No duplicate or competing source of truth is introduced.

Document any SQLite limitation that prevents complete enforcement at the database layer.

## Task 7 — Documentation

Update:

1. `database/reports/DB_MIG_003_ORM_MIGRATION_SCHEMA_ALIGNMENT_AUDIT.md`
2. `database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md`

Add a new dated section recording:

- New migration versions and names for both lineages.
- Cross-node ownership rule.
- BODY mutation protection.
- Slot and inheritance mutation protection.
- Historical-v9 behavioral tests added.
- Exact files changed.
- Test names or identifiers.
- Any unresolved limitations.

Task 013 remains PARTIAL pending owner-run tests and physical schema acceptance.

Do not change the dashboard percentage or counts unless the packet's explicit completion rules require it.

## Required final report

Return:

1. Exact changed files.
2. Migration lineage table.
3. Summary of cross-node ownership enforcement.
4. Summary of BODY and slot mutation protection.
5. Historical-v9 behavioral test coverage.
6. Exact PowerShell command(s) for owner-run tests.
7. Confirmation that no tests were executed.
8. Confirmation that no migration or database operation was performed.
9. Any remaining PARTIAL items.

Stop after implementation and documentation. Wait for owner-run test results.