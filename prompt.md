# PROMPT 7 — Template Catalog Migration Hardening and Extraction-Span Integrity

## Objective

Continue the BANK-only implementation following Prompt 6.

Fix the three source-level gaps identified in the Prompt 6 review:

1. Forward-compatible migrations for catalog guard triggers.
2. Protection against shrinking a parent TABLE range so that existing SUBTABLE nodes become invalid.
3. Complete enforcement of extraction-span integrity according to DB-DES-008 §2.8.

Implement the fixes and add focused regression tests. Do not execute tests; the repository owner will run them locally.

## Mandatory project rules

- Read `index.md` first as a navigation map. Do not interpret its file list as a requirement to inspect every listed file.
- Read `WORKFLOW_RULES.md` and follow its applicable rules. Do not modify it.
- Read only the files listed below initially. If another file is genuinely necessary, record its exact path and the reason before inspecting it. No approval is needed unless another project rule explicitly requires it.
- BANK industry only. Do not introduce extraction templates, mappings, validation rules, or tests for other industries.
- Do not run tests, migrations, migration rehearsals, database scripts, or any database operation.
- Do not inspect, open, modify, replace, restore, or migrate any real, backup, staging, working, or recovery database.
- Do not run Git commands or commit, push, upload, or synchronize anything.
- Do not modify `reply.md`, `zErrors.md`, or `temp.md`.
- Do not modify `WORKFLOW_RULES.md`.
- Preserve all existing migration history and migration identifiers. Never edit an already-applied migration to introduce new schema behavior.
- Preserve existing numeric policy and all previously approved design decisions.
- Do not change unrelated implementation or broaden the scope.

## Initial files to inspect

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

Inspect additional migration registry/model files only if required, and document why.

## Task 1 — Add forward-compatible catalog guard migrations

Prompt 6 added catalog guard trigger definitions to a migration helper used by both clean-install and historical-v9 migration paths.

That is insufficient for databases which have already recorded the migration version: changing the helper does not cause an already-applied migration to execute again.

Implement new forward migrations instead.

Required behavior:

- Preserve the existing migration 13 and migration 14 definitions and their historical behavior.
- Add a new migration for the clean-install lineage, following migration 13. Use the next available version and a distinct migration name, such as `template_catalog_guard_hardening`.
- Add a separate new migration for the historical-v9 continuation lineage, following its existing migration 14. Use the next available version and a distinct name, such as `template_catalog_guard_hardening_after_legacy_v9`.
- Verify the actual migration registry and lineage before selecting version numbers. Do not assume the suggested numbers if the repository has a different registry structure.
- Both new migrations must install the complete required catalog guard triggers on databases that already completed their respective previous migration.
- The migrations must be safe and idempotent under the project's established migration conventions.
- Do not modify existing migration records or silently rewrite migration history.
- Keep the clean-install and historical-v9 paths independently valid.

Add regression tests proving that:
1. A clean-install database receives the new guards through the new migration.
2. A historical-v9 continuation database receives the same required guards through its separate forward migration.
3. Previously applied migrations are not replayed or rewritten.
4. Repeated migration invocation follows the repository's intended idempotency behavior.
5. The resulting schema and migration ledger are consistent.

Tests must use isolated in-memory or temporary test databases only. Do not execute them.

## Task 2 — Prevent invalid parent TABLE range updates

Current child-node guards validate that a SUBTABLE is contained within its parent TABLE when the child is inserted or updated.

They do not prevent a parent TABLE from being narrowed later, leaving an existing SUBTABLE outside the new parent bounds.

Implement the missing parent-side UPDATE guard.

Requirements:

- When a TABLE node's bounds are updated, validate all existing direct SUBTABLE children against the new bounds.
- Reject an update that would leave any child SUBTABLE outside the parent TABLE's new range.
- Permit valid parent-bound updates that continue to contain all child SUBTABLE ranges.
- Preserve the existing child INSERT/UPDATE validation.
- Use the project's existing range semantics and inclusive/exclusive conventions consistently.
- Ensure the guard is installed by the new forward migrations from Task 1, not only by changing an already-applied migration.

Add regression tests for:
- Narrowing a parent TABLE so an existing child becomes out of bounds: rejected.
- Updating a parent TABLE while all children remain inside: accepted.
- Existing child INSERT/UPDATE boundary behavior remains correct.
- The same behavior is present on both migration lineages.

## Task 3 — Enforce extraction-span integrity from DB-DES-008 §2.8

Review §2.8 of `DB_DES_008_COMPANY_TABLE_TEMPLATE_RELATIONAL_SCHEMA_PROPOSAL.md` and implement its extraction-span integrity requirements.

At minimum, enforce and test all of the following:

### A. Non-overlap

- Extraction spans must not overlap within the same node and column.
- Adjacent spans that do not overlap must remain valid.
- Apply the rule consistently to INSERT and UPDATE.
- Use the repository's established coordinate and boundary semantics.

### B. BODY containment

- Every extraction span must be fully contained within a valid BODY range belonging to its node.
- Reject spans that start before or end after the BODY range.
- Reject spans that cross BODY boundaries or cannot be contained by a valid BODY range.
- Test both INSERT and UPDATE.

### C. Column-slot mapping

- Every extraction span must map to a defined column slot.
- Support both locally owned column slots and inherited column slots.
- For inherited headers, resolve the effective slots through the approved direct-parent inheritance mechanism.
- Do not create duplicate local slots for inherited headers.
- Reject spans whose column index has no valid effective slot.
- Ensure that an inherited child cannot bypass the parent's slot definition.

### D. Consistency and enforcement

- Check whether these rules belong in database constraints/triggers, repository validation, or both. Follow the existing project architecture and explain the decision.
- Prevent invalid states from being introduced through direct SQL writes wherever database-level enforcement is technically feasible.
- Ensure repository-level validation produces clear, deterministic errors.
- Avoid adding redundant or contradictory validation paths.
- Do not weaken existing template lifecycle, parent-child, or inheritance protections.

Add focused tests covering:
- Overlapping spans rejected.
- Non-overlapping adjacent spans accepted.
- BODY-contained span accepted.
- Span outside BODY rejected.
- Span crossing BODY boundary rejected.
- Valid locally owned slot accepted.
- Valid inherited slot accepted.
- Missing slot rejected.
- INSERT and UPDATE enforcement.
- Relevant direct-SQL enforcement where applicable.

## Task 4 — ORM, migration, and repository alignment

Review the resulting implementation across:

- SQLAlchemy model definitions.
- Migration DDL and triggers.
- Repository validation and loading.
- Lifecycle restrictions.

Ensure that all three layers agree on:
- Parent/child range semantics.
- Direct-parent header inheritance.
- Effective column-slot resolution.
- Extraction-span coordinate semantics.
- Uniqueness and non-overlap rules.

Do not introduce a second competing source of truth.

## Task 5 — Documentation and reporting

Update:

1. `database/reports/DB_MIG_003_ORM_MIGRATION_SCHEMA_ALIGNMENT_AUDIT.md`
2. `database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md`

Add a new dated section documenting:

- The three gaps addressed.
- The new migration versions and names for both lineages.
- The exact guards and extraction-span rules implemented.
- Tests added, with their test names or identifiers.
- Files changed.
- Any remaining limitations or unresolved issues.
- Explicit statement that no tests, migrations, or database operations were executed by the agent.

Do not mark Task 013 DONE merely because code and tests were added. Keep it PARTIAL until the owner-run test results and required acceptance checks are reviewed.

Do not alter the overall progress percentage or dashboard unless the packet's completion rules objectively require it.

## Required final response

Return a concise but complete report containing:

1. Exact files changed.
2. Migration lineage table showing previous version, new version, and migration name for each path.
3. Summary of the parent-range guard.
4. Summary of extraction-span enforcement.
5. Tests added and exact PowerShell commands the owner should run.
6. Confirmation that no tests were executed.
7. Confirmation that no database, migration, or Git operations were performed.
8. Any remaining PARTIAL items or blockers.

Do not claim that tests pass. Do not modify temporary reporting files.

Stop after implementation, documentation, and reporting. Wait for the repository owner to run the tests.