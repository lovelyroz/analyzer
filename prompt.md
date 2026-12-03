# PROMPT 10 — Comprehensive Template Catalog Integrity Closure, Historical-Lineage Regression, and Documentation Reconciliation

## Objective

Continue the BANK-only implementation of the Company Table Template Catalog.

This is a consolidated implementation and acceptance-preparation task. Do not restrict the work to the single missing Historical-v9 SQL test. Review and close all safely addressable source-code, repository, migration, regression-test, and documentation gaps identified through Prompts 6–9.

The goal is to reduce the remaining work in Task 013 / DB-MIG-003 in one coherent implementation package.

## 1. Input ZIP and source handling

The supplied ZIP contains the relevant project files and must be read directly from the archive.

- Do not ask the owner to extract the ZIP.
- Do not ask the owner to paste file contents.
- Preserve every original relative project path.
- Use `index.md` as a navigation map, not as an instruction to read every listed file.
- Read `WORKFLOW_RULES.md` for applicable collaboration restrictions.
- You may inspect additional project files only when technically necessary. Before doing so, record their exact paths and the reason they are needed in your final report.
- Do not assume that a file mentioned in an earlier prompt is unchanged. The supplied ZIP is the baseline for this task.

## 2. Mandatory scope

The implementation scope remains BANK only.

Do not introduce templates, dictionaries, mappings, extraction standards, or industry-specific behavior for other industries.

Do not expand the shared architecture beyond what is directly necessary for the BANK Template Catalog.

## 3. Full audit of the existing implementation

Review the relevant requirements in DB-DES-008, especially §2.8 and §9.2, together with DB-MIG-001 and the existing migration, ORM, repository, lifecycle, and test implementations.

Audit the complete integrity contract, not only the changes from Prompt 8.

### 3.1 Extraction-span ownership

Verify and enforce all of the following:

1. A span must belong to a valid layout node.
2. A span must be inside an applicable BODY range.
3. A span must map to a valid effective column slot.
4. OWN and direct-parent INHERIT semantics must remain correct.
5. Inherited slots must not be duplicated in child nodes.
6. Inclusive row intervals must not overlap within the same node and source column.
7. Cross-node ownership must prevent overlapping extraction of the same source column and rows within the same worksheet and template version.
8. Adjacent intervals must remain valid.
9. Different worksheets and different template versions must remain independent.
10. INSERT and UPDATE must enforce equivalent ownership rules.

Check both repository-level validation and direct SQLite trigger enforcement.

### 3.2 Historical-v9 direct SQL regression gap

Close the gap identified in Prompt 9.

Add behavioral tests against the actual Historical-v9 migration fixture, after it has reached its final migration state.

At minimum, test:

- Direct SQL INSERT of an overlapping cross-node span is rejected.
- Direct SQL UPDATE that creates a cross-node overlap is rejected.
- A valid adjacent span is accepted.
- An overlap on a different worksheet is accepted where the design permits it.
- An overlap on a different template version is accepted.
- Updating a span does not incorrectly conflict with itself.
- Failed statements do not leave partial or inconsistent data.

Do not treat trigger-name presence as behavioral proof.

The tests must exercise the actual Historical-v9 migration lineage, including migration 16, rather than merely checking a clean-install fixture.

### 3.3 BODY mutation integrity

Audit and test:

- BODY range UPDATE that would invalidate an existing span.
- BODY range DELETE when no valid replacement covers the span.
- BODY range UPDATE or DELETE when another valid BODY range still covers the span.
- Changes to node identity, row bounds, and column bounds.
- Multiple spans covered by the same BODY range.
- Direct SQL and repository-level behavior.

A mutation must not leave any persisted span outside all applicable BODY ranges.

### 3.4 Slot and header-binding mutation integrity

Audit and test all meaningful mutations, including:

- Changing `source_column_index`.
- Changing `node_id`, where permitted by the schema.
- Updating multiple slot fields in one SQL statement.
- Deleting a referenced slot.
- Deleting or changing an OWN binding.
- Changing an INHERIT binding or its source parent.
- Mutating a parent slot used by a child span through direct-parent inheritance.
- Replacing a slot or BODY range where the design permits a safe replacement.
- Mutations that do not affect extraction ownership and therefore should remain allowed.

Pay particular attention to whether the guards validate the final effective slot identity rather than only one individual field.

Do not over-restrict harmless metadata changes unless the approved design requires it.

### 3.5 ORM, Repository, and SQLite alignment

For every integrity rule, identify:

- ORM declaration or model-level validation, where applicable.
- Repository validation and mutation method.
- SQLite migration trigger or constraint.
- Corresponding regression test.

Identify missing or contradictory enforcement.

Do not claim that ORM validation alone protects direct SQL writes.

Do not claim physical-schema acceptance based only on source inspection.

## 4. Migration lineage and forward-only safety

Verify both independent migration paths:

- Clean-install migration 15: `template_catalog_mutation_hardening`
- Historical-v9 migration 16: `template_catalog_mutation_hardening_after_legacy_v9`

Requirements:

1. Do not rewrite or renumber any existing migration.
2. Do not modify the behavior of already-applied migrations in a way that assumes they will be replayed.
3. Any additional schema change must use a new forward-only migration with correct numbering on both lineages.
4. Preserve the historical-v9 recovery lineage.
5. Verify that the same required integrity protections are installed on both paths.
6. Check repeated migration invocation and idempotency.
7. Check that migration failures cannot leave a partially installed set of guards.
8. Preserve SQLite-only scope where that is the existing approved contract.

Do not execute any migration.

Do not open, inspect, modify, copy, restore, or otherwise access any real project database.

Do not create a database copy or staging database.

## 5. Regression test completeness

Create or improve a compact but comprehensive test matrix covering:

- Clean-install lineage.
- Historical-v9 lineage.
- Repository-level validation.
- Direct SQL INSERT.
- Direct SQL UPDATE.
- Direct SQL DELETE where relevant.
- Valid mutations.
- Invalid mutations.
- Cross-node ownership.
- BODY containment.
- OWN and INHERIT slot resolution.
- Parent and child relationships.
- Worksheet and template-version isolation.
- Migration idempotency and rollback behavior.

Avoid redundant tests that merely repeat the same assertion through slightly different names.

Prefer parameterization and reusable fixtures where this improves clarity without hiding which migration lineage is being tested.

Do not weaken or delete existing regression tests merely to make the new tests pass.

## 6. Documentation reconciliation

Update both of these documents:

1. `database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md`
2. `database/reports/DB_MIG_003_ORM_MIGRATION_SCHEMA_ALIGNMENT_AUDIT.md`

Add a clearly dated and numbered Prompt 10 section.

The update must:

- Record exactly what was changed.
- Record the migration versions and names, if any new migrations were necessary.
- Identify the tests added or changed.
- Separate implementation evidence from owner-run test evidence.
- Preserve the earlier Prompt 6–9 history.
- Explicitly record any remaining acceptance gaps.
- Keep Task 013 / DB-MIG-003 as PARTIAL unless every approved acceptance criterion is genuinely met.
- Never invent owner-run test results.
- Never claim physical database/schema acceptance.
- Keep the master packet and audit report consistent.

If no new migration is required, state why.

Do not modify the dashboard percentage merely to make progress appear faster.

## 7. Safety restrictions

Absolutely prohibited:

- Running tests.
- Running migrations.
- Opening or inspecting any project database.
- Creating, copying, restoring, replacing, or deleting database files.
- Changing existing database data.
- Git operations of any kind.
- GitHub commits, pushes, uploads, synchronization, or repository modifications.
- Modifying `WORKFLOW_RULES.md`.
- Modifying `reply.md`, `zErrors.md`, or `temp.md`.

The owner will run tests locally and provide the results.

Static source inspection is allowed. Do not represent static inspection as test execution.

## 8. Output requirements

If files are changed, return exactly one ZIP containing only the genuinely modified or newly created files.

The ZIP must:

- Preserve the original project-relative paths.
- Not flatten directories.
- Not rename files.
- Not include unchanged source files.
- Include the complete updated versions of changed files, not patches or excerpts.

Do not modify the user's GitHub repository.

If no changes are necessary, do not create an artificial ZIP. Return the audit report instead.

## 9. Final report

Your final report must contain:

1. A concise summary of the implementation.
2. A list of every changed/new file and the reason for its change.
3. A migration-lineage table showing clean and Historical-v9 versions.
4. A rule-to-enforcement-to-test matrix.
5. A list of tests added or modified, explicitly stating that none were executed.
6. Any remaining technical gaps, with exact file paths and relevant sections/functions.
7. A clear statement about whether Task 013 remains PARTIAL.
8. Confirmation that no database, migration execution, test execution, or Git operation occurred.
9. The output ZIP name, if one was created.

Stop after delivering the ZIP and report. Wait for owner review and local test results before proposing any further migration or database operation.