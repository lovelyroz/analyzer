# Stage 7 — P35/T4 Regression Repair Without Weakening Historical Evidence Controls

## 1. Mission

Continue the existing Stage 7 work in `lovelyroz/analyzer`.

Your task is to resolve the six remaining failures in `src/tests/test_stage7_valuation.py` while preserving:

- fail-closed historical parameter selection;
- meaningful end-to-end valuation coverage;
- parameter-consumption correctness;
- snapshot independence;
- determinism and immutability;
- existing financial calculation semantics.

This is an implementation task, not another general audit. Make the largest coherent, contract-supported change possible. Do not stop after merely describing the failures.

## 2. Current verified starting point

The latest owner-reported result in `zErrors.md` is:

**6 failed, 125 passed in 2.69s**

The six failures in the owner's pre-repair run were:

1. `test_p35_as_of_selection_governs_calculation_and_snapshot_matches`
2. `test_p35_selected_set_governs_alerts_and_scenario_weights`
3. `test_p35_invalid_parameter_set_raises_without_fallback_to_constants`
4. `test_p35_isolation_from_global_mutation_and_snapshot_aliasing`
5. `test_p35_repeated_as_of_calculations_are_deterministic`
6. `test_t4_2_engine_snapshot_with_nested_value_is_plain_independent_and_calculation_unchanged`

Five of the six tests (four P35 and one T4) construct synthetic dated Registry entries (`TEST/*`) and expect successful Engine results. `resolve_parameter_set_as_of` rejects dated candidates because no approved Effective-Date Evidence contract is available. The sixth test expects invalid payloads to reach parameter validation through Engine, but the historical-evidence guard runs first and preempts that validation. Repaired tests may use an exact-key selection contract if it preserves Engine-level assertions and explicitly disclaims historical/PIT validity.

The owner ran the tests. You MUST NOT run them.

The current working tree may rename repaired tests to state the exact-key contract accurately. Report those names separately; do not rewrite the historical owner-reported failure names above.

The latest `reply.md` and `zErrors.md` have been inspected. Earlier 7/124, 20/111 and 22/109 results are historical, not the current baseline.

## 3. Non-negotiable technical policy

Preserve the current production rule:

**A Registry `effective_from` value, caller-supplied date, fixture date, or Registry ordering is not historical-validity evidence by itself.**

Unless an authoritative approved Effective-Date Evidence contract is found, do not:

- enable successful historical selection;
- introduce a test-only selector or monkeypatch;
- inject a fake resolver into Engine;
- fabricate evidence, timestamps, historical vintages, or source authorities;
- choose the first/latest Registry candidate as a fallback;
- weaken production validation to satisfy tests.

Do not invent a schema, evidence fields, publication/availability semantics, anti-backdating rules, or validity policy.

An exact `parameter_version_key` is explicit version selection, not historical selection. It may select that exact registered version for calculation only when metadata clearly states that effective-date validity and PIT eligibility were not verified. It must not infer eligibility from `effective_from`, and combining it with `parameter_as_of` must fail explicitly.

## 4. Required engineering approach

Do not replace the six failing tests with generic exceptions, `INSUFFICIENT_DATA`, skips, xfails, or weaker assertions.

Instead, inspect each test and identify its independent behavioral obligations.

For each of the six tests, prepare a small internal coverage decomposition:

| Behavior | Requires historical selection? | Can be tested independently under current contracts? |
|---|---|---|
| Historical version selection and precedence | Yes | No, absent approved evidence |
| Parameter payload validation | Not necessarily | Determine from existing API |
| Parameter consumption by calculation | Depends on existing API | Investigate |
| Alert/scenario-weight consumption | Depends on existing API | Investigate |
| Snapshot construction and deep independence | Not necessarily | Determine from existing API |
| Nested-value copying/alias protection | Not necessarily | Determine from existing API |
| Deterministic calculation with a fixed, already-authorized parameter set | Not necessarily | Determine from existing API |
| Invalid parameter rejection | Not necessarily | Determine from existing validation API |

Use only existing production contracts and legitimate public APIs.

### Preferred repair

Where an independent behavior can be exercised without claiming historical validity:

1. Preserve the original substantive assertion.
2. Move only the independent behavior under test to the narrowest existing production-level API that legitimately supports it.
3. Keep at least one end-to-end Engine regression for behaviors that can genuinely be exercised under the approved current policy.
4. Keep historical-selection assertions explicitly blocked/fail-closed.
5. Ensure invalid parameter tests actually reach the relevant validation path rather than being accidentally pre-empted by an unrelated historical-selection guard.
6. Do not introduce test-only production branches or bypasses.

If the existing exact-key resolver is available, a production Engine entry point may expose exact-key selection while retaining end-to-end calculation assertions. The date-based resolver must remain fail-closed.

If the existing architecture provides no legitimate way to preserve a particular independent behavior, do not manufacture one. Document the precise missing production contract and stop that part.

### Important distinction

A test that verifies snapshot deep-copy behavior is not necessarily a historical-selection test.

A test that verifies invalid parameter rejection is not necessarily a historical-selection test.

A test that verifies deterministic consumption of an already-authorized parameter set is not necessarily a historical-selection test.

Investigate these distinctions rather than treating all six failures as one indivisible problem.

## 5. Investigation and file scope

Begin with:

- `prompt.md`
- `WORKFLOW_RULES.md`
- `reply.md`
- `zErrors.md`
- `STAGE7_WORKING_LOG.md` (if present; otherwise use `STAGE7_WORK_LOG.md`)
- `STAGE7_MASTER_WORKING_PACKET.md` (read-only)
- `src/valuation/parameters.py`
- `src/valuation/engine.py`
- `src/tests/test_stage7_valuation.py`

The actual rolling log currently identified in the repository is `STAGE7_WORK_LOG.md`. Do not create a second similarly named log.

Before opening any additional file, add its exact path and a short technical reason to `reply.md`. Keep investigation bounded; do not perform repository-wide searches.

You may modify only:

- Stage 7 source files directly required for a justified repair;
- Stage 7 tests directly required for regression coverage;
- `prompt.md` to correct the stale baseline;
- `reply.md`;
- `zErrors.md`;
- `STAGE7_WORK_LOG.md`.

Do not modify:

- `STAGE7_MASTER_WORKING_PACKET.md`;
- `WORKFLOW_RULES.md`;
- Database files, migrations, or operational data;
- unrelated stages or modules.

No Git commands, commits, pushes, or remote operations.

## 6. Correct the stale prompt baseline

The current owner-reported baseline, as recorded in `zErrors.md` on 2026-12-12, is **6 failed / 125 passed**. Earlier 7/124, 20/111, and 22/109 outputs are historical only.

Update it to identify:

- current owner-reported baseline: 6 failed / 125 passed;
- date: 2026-12-12;
- exact six failing test names listed above;
- the earlier results as historical only.

Do not modify the official Master Packet.

## 7. Required implementation outcome

Make a coherent implementation/test repair wherever existing approved contracts permit it.

At minimum, deliver:

1. A documented disposition for each of the six failures.
2. Preserved fail-closed historical-selection behavior.
3. Preserved substantive assertions for independent calculation, validation, snapshot, determinism, and immutability behaviors wherever existing production APIs support them.
4. No fake evidence, selector bypass, or test-only production path.
5. Regression tests that accurately distinguish supported behavior from blocked historical behavior.

A test suite becoming green is not, by itself, proof of a correct repair.

If some assertions genuinely cannot be preserved without the missing evidence contract, leave them unresolved and explain exactly why. Do not claim completion.

## 8. Work log and report requirements

For every meaningful operation, append an entry to `STAGE7_WORK_LOG.md`.

Record:

- date and batch identifier;
- Task 029 / S7-T007 linkage;
- intended outcome;
- files inspected and reasons;
- files changed and purpose;
- root cause and technical resolution;
- exact tests added/modified and the behavior each protects;
- tests not run (the owner runs them);
- remaining blockers;
- proposed evidence for later Master Packet reconciliation.

Update `reply.md` and `zErrors.md` consistently.

In `zErrors.md`, preserve historical output but clearly identify the latest owner-reported result as 6/125 until the owner provides a newer run.

Do not invent a new test result.

## 9. Test policy

You MUST NOT run tests, start test loops, or claim test success.

Provide exact owner-run PowerShell commands after the final changes.

At minimum, unless the changed scope justifies a different order:

```powershell
python -m pytest src/tests/test_stage7_valuation.py -q
```

If you modify additional Stage 7 test modules, provide the exact additional commands in dependency order.

Explain which failures should be resolved, which behaviors remain intentionally fail-closed, and what the owner should expect from the next run.

## 10. Final handoff format

Use these exact sections:

1. **Outcome achieved**
2. **Root causes**
3. **Disposition of the six failures** — one row per test, with original intent, final treatment, and remaining limitation.
4. **Files changed**
5. **Regression coverage preserved**
6. **Owner test commands** — explicitly state that you did not run them.
7. **Remaining blockers**
8. **Task traceability**
9. **Work-log entry**
10. **Scope confirmation**

Task 029 / S7-T007 remains PARTIAL unless ChatGPT later reviews sufficient evidence and formally reconciles the Master Packet.

Do not change official task status, criterion count, dashboard, or progress.

## 11. Stop conditions

Stop only the affected portion of work if:

- a required behavior needs an unapproved historical-evidence contract;
- the only proposed fix would weaken a substantive assertion;
- the only way to preserve a test is to bypass production validation;
- an existing API does not legitimately support the proposed independent test.

In that case, finish all other safe, useful work and document the exact blocker. Do not stop the entire batch merely because historical selection remains blocked.

**Priority:** preserve correctness and meaningful coverage first; reduce test failures only where the approved architecture supports it.
