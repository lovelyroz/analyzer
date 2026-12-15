# Stage 7 — S1: Enforce Immutable Versioning for Material Parameter Changes

Repository: `lovelyroz/analyzer`  
Branch: `master`  
Task: `029 · S7-T007`  
Wave: `S1`  
Scope: the acceptance criterion requiring a new immutable parameter version for every material change.

## 1. Governing technical decision — OD-06

Use the delegated technical decision recorded on 2026-12-15 in:

`stage7/STAGE7_S0_OWNER_DECISION_CONTRACT_V1.md`

The governing rule is:

A change is material if it can affect model inputs, parameter selection, controls, outputs, alerts, or interpretation.

Material changes include changes to:
- parameter value;
- unit;
- formula or calculation method;
- range, bounds, or constraints;
- source or extraction method;
- effective-time validity or interval.

Every material change must create a new immutable version with an independent `version_key`.

Purely descriptive or administrative metadata with no computational, selection, control, or semantic effect may be updated without a new computational version, but must remain auditable.

No numeric tolerance is approved. Do not invent rounding thresholds or silently ignore small changes.

If the system cannot establish that a change is metadata-only, fail closed: create a new version or reject the mutation.

A hash or fingerprint alone is not sufficient enforcement.

## 2. Inspect the complete implementation before editing

Inspect the actual code and all relevant callers, including:

- `src/valuation/parameters.py`
- `src/valuation/engine.py`
- parameter record and version models;
- registry creation, registration, lookup and mutation paths;
- Genesis and legacy parameter initialization;
- explicit-version selection;
- date-based/as-of selection;
- snapshot and provenance generation;
- all production callers and tests that create or modify parameter sets.

Search the repository for every mutation path. Do not assume the listed files contain the entire implementation.

Identify whether immutability is enforced at the object, registry, persistence, and Engine-consumption boundaries. Fix the actual bypasses rather than adding a superficial hash check.

## 3. Implement the complete S1 behavior

Implement the material-change rule consistently across all applicable parameter creation and update paths.

Requirements:

1. Existing published versions must not be mutated in place.
2. A material change must produce a distinct immutable version and unique `version_key`.
3. Re-registering an identical version must have deterministic, explicit behavior; it must not silently overwrite an existing version.
4. Metadata-only changes must be distinguishable from computational changes and remain auditable.
5. Unit, formula, source, range, and effective-time changes must not be missed merely because the numeric value is unchanged.
6. Version identity and canonical comparison must be deterministic.
7. Registry and Engine APIs must not provide a bypass that mutates a published version.
8. Explicit-version selection must continue to resolve the requested exact version.
9. Date-based/as-of selection must preserve its existing fail-closed temporal behavior.
10. Conflicting explicit-key and as-of inputs must retain their established rejection behavior.
11. Genesis and legacy behavior must remain compatible unless a change is strictly required by the approved rule.
12. Provenance must accurately identify the selected version and must not imply historical verification where none occurred.

Do not change valuation formulas, thresholds, or unrelated Stage 7 behavior.

## 4. Regression and integration tests

Add or update tests that exercise the real public APIs and Engine behavior.

Cover at least:

- material value change creates a new version;
- unit change creates a new version;
- formula/method change creates a new version;
- bounds/range change creates a new version;
- source/extraction change creates a new version;
- effective-time change creates a new version;
- descriptive-only metadata change does not create an unnecessary computational version but remains auditable;
- attempts to mutate an existing published version are rejected;
- duplicate `version_key` cannot overwrite an existing version;
- canonical equality and inequality behave deterministically;
- uncertain or unclassifiable changes fail closed;
- explicit-version selection returns the exact version;
- as-of selection retains its existing fail-closed behavior;
- Engine outputs and provenance identify the selected version correctly;
- snapshots, isolation, and deterministic behavior remain intact.

Preserve the existing Engine-level assertions for calculations, alerts, scenario weights, and parameter consumption. Do not replace meaningful Engine tests with tests of internal helper functions.

Run no pytest on the owner's behalf. Prepare exact commands for the owner.

## 5. Scope control

This wave does not implement or close:

- historical parameter vintages from real source artefacts;
- calibration or validation evidence;
- runtime evidence-date verification or anti-backdating;
- historical Benchmark P/E provenance;
- unrelated Task 029 acceptance criteria;
- other Stage 7 tasks.

Do not change their status.

Do not spend this wave rewriting reports or creating documentation-only work. Update only the minimum authoritative records needed to reflect actual implementation and test evidence.

## 6. Completion requirements

Complete all implementation and test-writing work that can be resolved within this scope in this single execution.

Do not stop after identifying defects that can be fixed from the repository.

Do not mark the Task or criterion DONE merely because code was written or tests were added.

Before handoff, provide:

1. concise explanation of the implementation and enforcement boundary;
2. exact changed source and test files;
3. defects fixed and any genuine unresolved technical limitation;
4. exact owner-run PowerShell test command(s);
5. expected behavior and acceptance assertions;
6. proposed criterion status based on evidence actually available.

Do not claim tests passed unless they were actually executed by the owner and the result was supplied.

The goal is a complete implementation and regression-test package in one agent run, followed by one owner verification run.