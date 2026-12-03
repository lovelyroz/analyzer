# PROMPT 9 — Prompt 8 Integrity Review and Migration/ORM Acceptance Audit

## Input handling — mandatory

The supplied ZIP archive contains project files with paths relative to the repository root.

1. Read the files directly from the ZIP archive.
2. Preserve and recognize their original relative paths.
3. Do not ask the owner to extract the archive or paste file contents.
4. Do not assume that files not present in the archive are available.
5. Do not invent missing files or content.
6. `index.md` is a navigation map, not an instruction to inspect every listed file.
7. Read `WORKFLOW_RULES.md` as a read-only policy document.

## Context

Prompt 8 implemented:

- Clean-install migration 15: `template_catalog_mutation_hardening`
- Historical-v9 migration 16: `template_catalog_mutation_hardening_after_legacy_v9`
- Cross-node extraction-span ownership.
- BODY-range UPDATE/DELETE protection.
- Column-slot UPDATE/DELETE protection.
- Header-binding UPDATE/DELETE protection.
- Historical-v9 behavioral regression coverage.

Owner-run Prompt 8 tests: 50 passed in 17.20 seconds.

Task 013 / DB-MIG-003 remains PARTIAL.

## Scope

Perform a rigorous source-level audit of Prompt 8 against:

- DB-DES-008 §2.8 and §9.2.
- DB-MIG-001 migration lineage plan.
- Existing ORM definitions.
- Migration DDL and trigger behavior.
- Repository validation and mutation methods.
- Clean-install and historical-v9 regression tests.

Do not reopen settled design decisions.

## Task 1 — Cross-node ownership audit

Verify that:

- Same worksheet and template version are the ownership scope.
- Same source column and intersecting inclusive row intervals are rejected across different nodes.
- Parent/child overlap is rejected.
- Adjacent spans are accepted.
- Different worksheets and template versions do not conflict.
- Both INSERT and UPDATE are guarded.
- Direct SQL cannot bypass the rule.

Identify any missing behavioral tests, particularly direct SQL UPDATE on the historical-v9 lineage.

## Task 2 — BODY mutation audit

Verify that BODY UPDATE and DELETE cannot invalidate existing spans.

Check:
- Alternative BODY ranges are considered.
- Harmless mutations remain permitted.
- Direct SQL UPDATE and DELETE are guarded.
- Repository methods and triggers have consistent semantics.
- No mutation path can move a BODY range to another node and invalidate existing spans.

## Task 3 — Slot and inheritance mutation audit

Verify that:

- Local spans remain mapped to effective local slots.
- Inherited spans remain mapped to direct-parent slots.
- Parent slot mutations cannot invalidate inherited child spans.
- Header-binding UPDATE and DELETE cannot invalidate existing spans.
- Harmless mutations remain permitted.
- Direct SQL operations cannot bypass the protections.

Pay particular attention to UPDATE operations that change more than one slot field.

## Task 4 — Migration lineage audit

Verify:

- Clean migration 15 follows clean migration 14.
- Historical migration 16 follows historical migration 15.
- Existing migration definitions and identifiers remain unchanged.
- Both lineages install equivalent effective guards.
- Repeated migration invocation is safe.
- Migration ledger validation rejects mixed or unknown lineage.
- Migration DDL is transactionally safe and preflight checks are sufficient.

Do not execute migrations.

## Task 5 — ORM and repository alignment

Verify that ORM, repository and SQLite triggers express the same rules.

Identify:
- Missing database-level protections.
- Missing repository-level validations.
- Contradictory error codes or boundary semantics.
- Constraints that are declared in ORM but absent from migration DDL, or vice versa.

Do not invent new abstractions or broaden the BANK-only scope.

## Task 6 — Documentation reconciliation

Review the chronological accuracy of:

- `database/reports/DB_MIG_003_ORM_MIGRATION_SCHEMA_ALIGNMENT_AUDIT.md`
- `database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md`

The audit report must contain the Prompt 7 and Prompt 8 review evidence, including the actual owner-run results.

Resolve contradictory statements by adding a dated superseding section. Do not delete historical records.

Record:
- Prompt 8 migration versions and names.
- Implemented integrity rules.
- Owner-run result: 50 passed in 17.20s.
- Any missing coverage or remaining limitations.
- Task 013 remains PARTIAL.

## Safety restrictions

- No tests.
- No database access or modification.
- No migration execution or rehearsal.
- No Git commands or GitHub operations.
- No modification of `WORKFLOW_RULES.md`, `reply.md`, `zErrors.md`, or `temp.md`.
- Do not claim physical schema verification.
- Do not mark Task 013 DONE.

## Output requirements — ZIP only

If changes are necessary:

1. Return all modified or newly created files in a single ZIP archive.
2. Preserve the exact original relative paths inside the ZIP, rooted at the repository root.
3. Do not rename, flatten, or relocate files.
4. Include only files that were actually changed or newly created.
5. Do not return isolated code snippets as a substitute for the files.
6. Do not modify the owner's repository or perform Git operations.

If no changes are necessary, return a concise audit report and no artificial ZIP.

The final report must state:
- Findings by task.
- Exact files changed.
- Remaining blockers.
- Whether a ZIP was produced.
- Confirmation that no tests, migrations, database operations or Git operations were performed.

Stop after the audit and any justified source/documentation changes. Wait for owner review.