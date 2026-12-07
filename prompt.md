# DB-FIX-008B — Correct Invalid Template Catalog Regression Fixtures

The latest owner-run test result remains 5 failed, 19 passed.

I inspected the current implementation. Do not weaken production validation to make these tests pass.

## Findings

1. Four failing tests construct overlapping ownership:
   - Parent TABLE owns `B2:B4`.
   - PARENT-inheriting child SUBTABLE also owns `B2:B4`.
   - `template_definition_diagnostics()` correctly rejects this as `OWNERSHIP_OVERLAP`.

Affected:
- `test_inherited_child_references_parent_slots_without_copying`
- `test_extraction_spans_resolve_inherited_parent_slot`
- `test_historical_v9_lineage_enforces_span_mutation_guards`
- `test_historical_v9_combined_slot_identity_mutation_is_rejected_with_inherited_span`

2. `test_historical_v9_direct_sql_cross_node_span_guards_are_behavioral` adds extra TABLE nodes to a version after its fingerprint has been created. `_load_definition()` correctly reconstructs the changed layout and rejects the fingerprint mismatch.

## Required changes

A. Correct the four invalid ownership fixtures:
- Keep `header_inheritance="PARENT"`.
- Ensure parent and child owned ranges are exclusive and non-overlapping.
- Preserve the intended inherited-slot assertions.
- Where a test needs a parent-owned extraction span and a child-owned extraction span, allocate disjoint row intervals and update the span coordinates and expected overlap checks accordingly.
- Do not remove or weaken `template_definition_diagnostics()`.

B. Correct the direct-SQL historical test:
- Do not add fingerprint-relevant layout nodes after `create_draft()` and then expect the original fingerprint to remain valid.
- Separate the direct-SQL trigger/constraint behavior test from the approval/supersession-chain test if necessary.
- Keep direct SQL INSERT/UPDATE/DELETE guard assertions.
- Preserve the historical v9 migration compatibility assertions.
- Do not bypass `_load_definition()` or suppress fingerprint mismatch.
- Do not change migration history or checksums.

C. Inspect neighboring tests for the same invalid parent/child ownership pattern. Change only fixtures that violate the actual exclusive-ownership contract.

## Strict constraints

- Do not modify production validation to accommodate invalid fixtures.
- Do not weaken SQL constraints, triggers, lifecycle approval checks, or fingerprint verification.
- Do not run tests, scripts, linters, application, or benchmarks. The owner runs tests.
- Do not execute migrations or access operational databases.
- Do not modify the Parsian workbook, DB-ING-007 outputs, candidate JSON, dictionary, or approved extraction rules.
- Do not edit protected documentation, reply.md, or zErrors.md.
- Do not commit or push.

## Deliverables

1. Modified file list.
2. Explanation of the four corrected ownership fixtures.
3. Explanation of the direct-SQL test restructuring and why fingerprint validation remains intact.
4. Exact PowerShell command for the owner to run:
   `.\.venv\Scripts\python.exe -m pytest -q src\tests\test_template_catalog_repository.py`
5. Explicitly state that no tests or migrations were run.

Do not claim the regression is fixed until the owner runs the test and reports the result.