# Parallel Task — Read-Only Audit of Scenario Identity and Dimension Integrity

## Project
Repository: `lovelyroz/analyzer`

## Objective
Perform an independent, read-only technical audit of the existing database implementation, focusing exclusively on:

1. Scenario identity and its representation across ReportVersion, FinancialFact, and related models.
2. Dimension / DimensionValue relational integrity and uniqueness constraints.
3. Existing database constraints, foreign keys, indexes, and repository/service behavior relevant to these two subjects.

The main development work in the parallel ChatGPT session concerns the Semantic Mapping physical contract, particularly HeaderPath, RowAxisPath, composite foreign keys, and versioned mapping rules. Do NOT work on those subjects.

## Strict scope boundaries

You MUST NOT:

- Modify, create, rename, or delete any project file.
- Modify any documentation, including the Master Working Packet, DB-DES-017, DB-DES-009, `reply.md`, or `zErrors.md`.
- Modify ORM models, migrations, repositories, services, tests, fixtures, or JSON files.
- Create or execute migrations.
- Access or modify the operational database.
- Run tests, application code, scripts, linters, formatters, or database commands.
- Commit, push, stash, reset, or otherwise change Git state.
- Make assumptions based on stale reports when current code can be inspected.

This is a READ-ONLY audit. Do not attempt implementation.

## Investigation requirements

### A. Scenario identity

Inspect the current source code and determine:

- Where Scenario is currently stored.
- Whether Scenario is represented independently in ReportVersion, FinancialFact, or both.
- Whether the two representations can disagree.
- Whether Scenario participates in the FinancialFact uniqueness key.
- Whether two facts differing only by Scenario can collide or overwrite one another.
- Whether scenario is currently treated as a Dimension, a report-level attribute, a fact-level attribute, or a combination.
- Which repositories and services create, query, or validate these records.
- Whether current constraints enforce consistency or merely rely on application code.

Do not choose a new architecture. Identify the actual implementation and its consequences.

### B. Dimension integrity

Inspect the current ORM models and migration definitions for:

- Dimension
- DimensionValue
- DimensionSet or equivalent
- Fact-to-DimensionSet relationships
- Any association tables

Determine:

- Whether each DimensionValue is guaranteed by a database FK to belong to exactly one Dimension.
- Whether a DimensionSet can contain two values for the same Dimension.
- Whether duplicate DimensionValues or duplicate DimensionSet memberships are prevented.
- Whether a Fact can reference an invalid or incomplete DimensionSet.
- Whether uniqueness constraints are database-enforced or only application-enforced.
- Whether deletion/update behavior can leave orphaned records.
- Whether existing migration history agrees with the current ORM definitions.

Do not infer that a relationship is safe merely because the ORM relationship exists. Inspect actual constraints.

### C. Existing tests

Read relevant tests, but DO NOT execute them.

Identify:

- Which important integrity behaviors are currently tested.
- Which edge cases are missing.
- Whether tests assert database-level constraints or only service-level validation.
- Exact test names and file paths.

## Evidence standards

For every finding, provide:

- Exact file path.
- Relevant class, function, constraint, or index name.
- Line numbers, where available.
- Current behavior.
- Concrete consequence or risk.
- Whether the finding is confirmed, a potential risk, or unresolved.

Separate facts from recommendations.

Do not report an issue merely because a design alternative might be preferable.

## Required output

Return a concise but technically complete report directly in your response. Do not create or edit a report file.

Use these sections:

1. Executive Summary
2. Scenario — Current Data Model
3. Scenario — Identity and Uniqueness Risks
4. Dimensions — Actual Database Constraints
5. Dimensions — Integrity Gaps
6. Relevant Repository and Service Paths
7. Existing Test Coverage
8. Missing Regression Tests
9. Decisions That Require Owner Approval
10. Recommended Next Steps (without implementation)

At the end, explicitly state:

- Files inspected.
- Whether any files were modified (must be NO).
- Whether any commands or tests were executed (must be NO).
- Whether the operational database was accessed (must be NO).

## Important

Do not expand the scope into Semantic Mapping, HeaderPath, RowAxisPath, Template Catalog, extraction spans, or period assignment.

Do not ask the project owner questions that can be answered by inspecting the current repository.

Do not repeat settled BANK extraction rules or propose changing them.

The goal is to give the main development session reliable, source-grounded findings about Scenario identity and Dimension integrity, without creating any overlapping changes.