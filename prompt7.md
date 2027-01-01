# Stage 7 — Independent Implementation Wave 2

**Wave ID:** `S7-INDEPENDENT-IMPLEMENTATION-WAVE-2`

**Execution type:** Real code implementation plus regression-test changes. This is not a report-only prompt.

**Objective:** Advance the independently verifiable parts of Stage 7 and the Stage 7→9 handoff without waiting for the Historical P/E Owner Implementation Packet. This wave must use only contracts already present in the code and `07_Stage7_Valuation.md`; it must not invent EPS/TTM, market availability, PIT, OA1.5, or OD-05 semantics.

**Mandatory report:** Update `stage7/STAGE7_REMAINING_WORK.md` at the end with every task result, changed file, owner test command, evidence, and limitation.

---

## Agent block

### 1. Execution rules

You are the implementation agent for Stage 7 in the `analyzer` repository. This prompt intentionally contains multiple independent tasks. When a task is supported by an existing code/spec contract, implement it and add or update regression tests.

This wave does **not** implement Historical Forward P/E, EPS/TTM, OA1.5, market publication/availability provenance, parameter vintages, calibration, or a production coordinator. Those areas require separate approved contracts and must remain fail-closed.

Required order:

`Task 1 → Task 2 → Task 3 → Task 4 → Task 5`

If one task has an ambiguous contract, stop only that task and continue independent tasks. Do not block the entire wave because Historical P/E remains blocked.

### 2. Required initial files

Read these files before editing:

1. `WORKFLOW_RULES.md`
2. `stage7/STAGE7_MASTER_WORKING_PACKET.md`
3. `stage7/STAGE7_REMAINING_WORK.md`
4. `stage7/STAGE7_IMPLEMENTATION_PROMPT_WAVE2.md`
5. `07_Stage7_Valuation.md`
6. `src/valuation/schema.py`
7. `src/valuation/engine.py`
8. `src/valuation/service.py`
9. `src/decision/schema.py`
10. `src/decision/engine.py`
11. `src/market/schema.py`
12. `src/tests/test_stage7_valuation.py`
13. `src/tests/test_stage789_service_interface.py`
14. `src/tests/test_stage9_decision.py`

Open another file only when a specific task requires it. Before reading it, record its exact path and the technical reason in `stage7/STAGE7_REMAINING_WORK.md` under `Implementation-input notice`.

### 3. Prohibitions

- Do not modify `WORKFLOW_RULES.md`.
- Do not modify `stage7/STAGE7_MASTER_WORKING_PACKET.md`; only ChatGPT changes official task status.
- Do not modify `stage7/STAGE7_WAVE_EXECUTION_PLAN_V1.md` or `stage7/STAGE7_WAVE_REPORT.md`.
- Do not run migrations, inspect or operate an operational database, call a provider, or persist analytical output.
- Do not run Git commands, create branches, commit, push, merge, or open a PR.
- Do not run tests. Add or update tests and provide the exact owner command instead.
- Do not invent Historical P/E, EPS/TTM, OA1.5, or market-availability semantics.
- Do not invent precedence or aggregation semantics for `relative_strength_state`. If no canonical aggregate exists, keep it fail-closed and preserve both actual dimensions separately.
- Never call an unexecuted test PASS.

---

## Task 1 — Add a typed Jalali market-observation date to Stage 7 output

**Goal:** OA1.6 requires the actual selected market-observation date to be available in the output. The date currently exists only in `metadata["market_price_observation"]`.

**Required changes:**

1. Add an explicit typed field to `src/valuation/schema.py` for the selected observation date:
   - suggested name: `market_price_jalali_date`;
   - type: `Optional[Tuple[int, int, int]]` or the existing `JalaliDate` alias;
   - it must contain the selected observation date, not the analysis date.
2. Populate it in `src/valuation/service.py` from `observation.source_jalali_date`.
3. Do not convert the Jalali date to Gregorian and do not guess a value for the existing `market_price_date` field.
4. Preserve the existing metadata and stale-price alert behavior.
5. Add or update regression tests for same-day, stale-date, and no-price behavior.

**Acceptance:**

- The selected Jalali observation date is readable from a typed output field.
- The analysis date and selected observation date remain distinct.
- A stale price still emits its explicit alert.
- Missing price remains fail-closed.
- No publication/availability PIT claim is added.

---

## Task 2 — Preserve both relative-strength dimensions from Stage 8 to Stage 9

**Goal:** `MarketSignalResult` has `relative_strength_industry` and `relative_strength_market`, but the decision boundary currently reads a non-existent aggregate field and loses the two actual values.

**Required changes:**

1. Add typed fields to `src/decision/schema.py`:
   - `relative_strength_industry`;
   - `relative_strength_market`.
2. In `src/decision/engine.py`, read both fields directly from `MarketSignalResult` and preserve them in `FinalDecisionResult` and the appropriate `evidence_summary`/metadata.
3. Do not remove the legacy `relative_strength_state` field.
4. Do not invent an aggregate or precedence rule. Keep the legacy aggregate fail-closed (`INSUFFICIENT_DATA`) unless the existing contract already supplies a canonical value.
5. Do not change BUY/SELL/HOLD or confidence logic in this task; this is lossless propagation only.

**Acceptance:**

- Both actual values reach the decision result independently.
- `evidence_summary` exposes them separately.
- No new financial aggregate or precedence rule is invented.
- A regression proves industry and market values are not mixed or overwritten.
- Existing decision semantics remain unchanged.

---

## Task 3 — Complete valuation output-integrity regression coverage

**Goal:** Pin the existing sanitized `current_price` behavior so the output contract cannot disagree with the internal calculation inputs.

**Required changes:**

1. Pin a valid finite price in `ValuationResult.current_price`.
2. Cover zero, negative, NaN, Infinity, and out-of-range prices.
3. Prove invalid prices produce `None` for `forward_pe` and margin and do not leak the raw invalid price into the output.
4. If production behavior is already correct, do not change production code unnecessarily; close only the regression gap.

**Acceptance:**

- A valid finite price is preserved.
- Invalid prices fail closed in `current_price`, Forward P/E, and margin.
- Fair value remains independent of price according to the existing contract.
- No Target P/E or Historical P/E is manufactured from a fixture.

---

## Task 4 — Add real service-handoff regression coverage for this wave

**Goal:** Ensure Tasks 1 and 2 are covered through real service/engine boundaries, without claiming production E2E.

**Required changes:**

1. Exercise the real `calculate_valuation_as_of_jalali` path for the typed Jalali date.
2. Exercise the real `calculate_decision_as_of_jalali` path or `DecisionEngine.make_decision` for both relative-strength dimensions.
3. Do not monkeypatch the calculation path except in tests explicitly isolating a contract boundary.
4. Make the test name/docstring explicit that this is a library/service handoff regression, not a production coordinator or E2E test.

**Acceptance:**

- Tests read the new fields from real service/engine results.
- The stale-date alert and both relative-strength dimensions survive the handoff.
- No fake coordinator or test-only production route is created.

---

## Task 5 — Owner handoff and execution report

Do not run tests. At the end:

1. Update `stage7/STAGE7_REMAINING_WORK.md` with the result of every task.
2. Record each task as `IMPLEMENTED`, `PARTIAL`, `BLOCKED`, or `NOT DONE`.
3. List changed files and symbols.
4. Provide this exact owner command, unless the changed scope requires a more precise command:

```powershell
.\.venv\Scripts\python.exe -m pytest src\tests\test_stage7_valuation.py src\tests\test_stage789_service_interface.py src\tests\test_stage9_decision.py -q
```

5. State the expected scope and limitations:
   - this command does not prove source-backed Historical P/E, full PIT, production E2E, or Stage 7 closure;
   - an unexecuted command is `NOT RUN`.
6. Add a new row to the report's `Execution log`.
7. Do not change official status in the Master Packet.

### Wave definition of done

Report `IMPLEMENTED / OWNER_TEST_PENDING` only when:

- Task 1 and Task 2 have real code changes;
- Task 3 and Task 4 have appropriate regression coverage;
- no speculative contract was introduced;
- the designated report was updated;
- the owner command is exact.

If one task is ambiguous, report that task as `BLOCKED` and continue independent tasks.

---

## User block

### Required files

- `WORKFLOW_RULES.md`
- `stage7/STAGE7_MASTER_WORKING_PACKET.md`
- `stage7/STAGE7_REMAINING_WORK.md`
- `stage7/STAGE7_IMPLEMENTATION_PROMPT_WAVE2.md`
- `07_Stage7_Valuation.md`
- The valuation, decision, market, and test files listed in the Agent block

### Task list

1. Propagate the actual Jalali market-observation date as a typed Valuation output field.
2. Preserve both relative-strength dimensions from Stage 8 to Stage 9 without loss.
3. Complete output-integrity regression coverage for valid and invalid prices.
4. Add real service/engine handoff regression coverage without claiming production E2E.
5. Do not run tests; provide the exact owner command and update the execution report.

**Expected result:** Several real, independently verifiable code and regression-test changes, without touching Historical P/E blockers or changing official Master Packet status.
