# S7-IMPLEMENT-062 — Task 029 · S7-T007
## Immutable Parameter Governance — Substantial Implementation

### BLOCK 1 — AGENT INSTRUCTIONS

## 1. Mission

This is a CODE-CHANGING implementation task, not an audit or documentation-only task.

Implement a coherent, production-quality parameter-governance package for Stage 7 valuation. The objective is to ensure that every output-affecting parameter actually consumed by the valuation engine belongs to an immutable, identifiable parameter-set version, and that changing a parameter requires a new version rather than silently changing the behavior of an existing version.

The previous implementation only added a runtime type check for `effective_from`. Do not repeat that work or stop after another small validation change.

The expected result is a meaningful cross-file implementation with regression tests.

Primary task:
**029 · S7-T007 — D9/PIT and dated parameters**

This implementation addresses the immutable-model-version and parameter-consumption parts of Task 029. It does NOT close the remaining evidence, backdating, historical-vintage, calibration, or Benchmark P/E provenance requirements.

## 2. Required initial files

Read these files first:

1. `WORKFLOW_RULES.md` — read-only; governing workflow rules.
2. `STAGE7_MASTER_WORKING_PACKET.md` — read-only; authoritative task contract.
3. `src/valuation/parameters.py`
4. `src/valuation/engine.py`
5. `src/valuation/service.py`
6. `src/valuation/schema.py`
7. `src/tests/test_stage7_valuation.py`
8. `src/tests/test_stage789_service_interface.py`
9. `reply.md` — read existing reports; append this task's report only.

Do not inspect unrelated files initially.

Before inspecting any additional file, append its exact path and a concise technical reason to `reply.md`. Additional inspection is permitted only when genuinely required to complete this implementation.

## 3. Implementation work

### Task 029-A — Establish one authoritative immutable parameter source

Trace every parameter and configuration value that can affect the output of the active valuation calculation.

Create an explicit inventory covering, at minimum:

- scenario weights;
- scenario multiple adjustments and their policy bounds;
- probability evidence families and blend;
- valuation status thresholds;
- confidence thresholds;
- risk thresholds;
- alert thresholds;
- sensitivity parameters;
- benchmark-selection configuration;
- model and contract identifiers;
- any other parameter actually read by the active engine.

For every item, establish whether it is:

1. represented in `ParameterSetVersion`;
2. consumed from the selected parameter set;
3. merely recorded as metadata;
4. still read directly from a mutable module constant.

Do not leave an output-affecting parameter outside the versioned consumption path.

### Task 029-B — Remove live mutable Genesis drift

The current implementation documents that `live_genesis_parameter_set()` rebuilds the Genesis snapshot from current module constants.

Review this behavior carefully.

Implement a stable, immutable Genesis snapshot so that:

- the default legacy execution path uses a fixed snapshot;
- mutating a module-level dictionary or changing a module-level parameter after initialization cannot silently alter an already-established parameter version;
- the values actually consumed by the engine match the selected parameter snapshot;
- the snapshot is detached from all mutable source objects;
- a material parameter change requires a new explicit parameter-set version;
- the same version identity cannot silently represent different parameter contents inside one registry.

Preserve existing public API compatibility where reasonably possible. If a compatibility function must remain, make its semantics explicit and ensure it cannot reintroduce mutable Genesis drift.

Do not invent an effective date for Genesis. Genesis must remain undated and must never become eligible for historical as-of selection.

### Task 029-C — Make the Engine consume the selected version consistently

Review all parameter reads in `src/valuation/engine.py` and its directly relevant service boundary.

Refactor the execution path so that the calculation consumes the selected `ParameterSetVersion` consistently.

Requirements:

- No output-affecting parameter may be read from a mutable module constant after parameter selection.
- The selected parameter version and its snapshot must describe the values actually consumed.
- Metadata must not claim that a parameter was consumed if the engine bypassed the registry and read another source.
- Recorded-but-unused compatibility fields must remain clearly distinguished from consumed fields.
- Legacy execution must retain the existing approved numeric values and financial behavior.
- Historical as-of execution must continue to fail closed when no dated version covers the requested instant.
- A future-effective version must never leak into an earlier calculation.
- Ambiguous effective dates must continue to fail closed.
- No current or future parameter value may be silently substituted for a missing historical version.

If the current architecture cannot safely satisfy a requirement without changing an owner-approved financial contract, do not invent that contract. Implement the independent safe portions and document the exact remaining boundary.

### Task 029-D — Enforce version integrity

Strengthen the registry/version contract where justified by the existing architecture.

At minimum, assess and implement:

- unique parameter names within a version;
- deterministic handling of duplicate or missing parameter records;
- complete parameter coverage for every value required by the active engine;
- rejection of conflicting contents for an identical version identity;
- deep immutability of nested parameter values;
- immutable version collections;
- deterministic parameter resolution;
- explicit failure for missing required parameter keys.

Do not impose artificial restrictions on test-only synthetic versions unless those restrictions are necessary at the actual production consumption boundary.

Do not add a database-backed registry. The current architecture is an in-code, version-controlled registry.

### Task 029-E — Regression and adversarial test package

Add a substantial set of regression tests to `src/tests/test_stage7_valuation.py`, and to `test_stage789_service_interface.py` only where the real service boundary needs coverage.

Tests must cover, where applicable:

1. Mutation of the original source dictionary after version construction.
2. Mutation of nested lists/dictionaries after version construction.
3. Mutation of module-level parameter dictionaries after Genesis initialization.
4. Mutation/reassignment of module-level scalar parameters after Genesis initialization.
5. Proof that the default calculation consumes the immutable Genesis snapshot.
6. Proof that the recorded snapshot equals the actual consumed parameter values.
7. Proof that every output-affecting engine parameter is registered and consumed through the selected version.
8. Duplicate parameter-name rejection.
9. Missing required parameter rejection at the production consumption boundary.
10. Conflicting contents for the same version identity.
11. Preservation of exact-key version resolution.
12. Preservation of deterministic as-of selection.
13. Preservation of fail-closed behavior when no dated version exists.
14. Preservation of rejection of future-effective versions.
15. Preservation of ambiguity rejection for equal effective dates.
16. Preservation of legacy numeric output for unchanged Genesis values.
17. Preservation of the distinction between consumed and recorded-only parameters.
18. Proof that a new version can change a parameter without mutating the previous version.
19. Proof that repeated calculations using the same immutable version produce the same financial outputs, excluding legitimate calculation timestamps.
20. Proof that no historical date or PIT evidence is fabricated.

Do not weaken, delete, skip, or rewrite existing tests merely to make the new implementation pass.

If an existing test asserts the old mutable-Genesis behavior, replace that assertion only after the new intended contract is implemented, and explain the exact reason in the report.

## 4. Non-negotiable financial constraints

- Do not change any financial formula.
- Do not change scenario weights or probabilities.
- Do not change thresholds, bounds, risk grades, alert semantics, or rounding.
- Do not activate deferred drivers.
- Do not introduce sector-specific formulas.
- Do not reintroduce Industry P/E into the active relative valuation path.
- Do not invent historical parameter dates.
- Do not fabricate historical vintages, calibration evidence, or benchmark provenance.
- Do not claim full PIT.
- Do not create a database-backed parameter registry.
- Do not add migrations or modify the operational database.

This task is parameter-governance implementation, not financial-model redesign.

## 5. Scope of permitted changes

You may modify:

- `src/valuation/parameters.py`
- `src/valuation/engine.py`
- `src/valuation/service.py` only if a necessary integration change is demonstrated
- `src/valuation/schema.py` only if a necessary contract change is demonstrated
- `src/tests/test_stage7_valuation.py`
- `src/tests/test_stage789_service_interface.py`
- `reply.md` — append the report; do not delete or rewrite historical reports

Do not modify:

- `WORKFLOW_RULES.md`
- `STAGE7_MASTER_WORKING_PACKET.md`
- any migration;
- any database file;
- unrelated valuation or financial modules;
- any other test suite unless the dependency is explicitly justified and recorded first.

Do not create a new task number or change existing task statuses.

## 6. Required implementation depth

This is not accepted as complete if the result consists only of:

- a new type check;
- comments or documentation;
- a report describing existing behavior;
- a single isolated test;
- a new wrapper that leaves the engine reading mutable constants;
- a registry that records values but is bypassed during calculation.

The implementation must connect the parameter registry, immutable snapshot, engine consumption, and regression tests into one coherent execution path.

If the current architecture prevents any part of this, implement all independent safe portions rather than stopping at the first blocker.

## 7. Verification constraints

Do NOT run:

- pytest or any other tests;
- scripts;
- migrations;
- the application;
- database operations;
- linters or benchmarks;
- Git commands or commits.

The user runs tests manually.

Provide exact test commands, including one focused command and one broader regression command.

Suggested focused command:

`python -m pytest src/tests/test_stage7_valuation.py src/tests/test_stage789_service_interface.py -q`

Identify any additional tests that are genuinely required by the changed files.

## 8. Required report in reply.md

Append a complete report under:

`S7-IMPLEMENT-062 — Task 029 · S7-T007`

The report must contain:

1. Exact files inspected.
2. Exact files changed.
3. Parameter inventory and the final source of truth for each parameter family.
4. Explanation of how Genesis immutability is enforced.
5. Explanation of how the engine consumes the selected version.
6. Any compatibility behavior retained or intentionally changed.
7. New tests and the specific failure modes they cover.
8. Existing tests preserved.
9. Exact commands recommended for the user.
10. Tests not executed by the agent.
11. Remaining Task 029 criteria that are still blocked.
12. Any implementation item not completed and the precise reason.

Do not claim Task 029 DONE. Do not edit the Master Packet or change its dashboard/status.

## 9. Completion standard

The task is complete only when the code path, versioned parameter source, immutable snapshot, engine consumption, and regression tests form one consistent implementation.

A report-only result or a handful of isolated lines is NOT acceptable.

---

### BLOCK 2 — USER INSTRUCTIONS

**029 · S7-T007 — Immutable Parameter Governance**

Expected result: a substantial implementation connecting the immutable parameter registry to the actual valuation engine, preventing mutable Genesis drift, enforcing version integrity, and adding a comprehensive regression test package.

The agent must not run tests. After receiving the report, return the complete updated `reply.md` and all changed source/test files in their original repository paths. Do not commit or run Git commands.