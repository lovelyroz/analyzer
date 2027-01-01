# Stage 7 — Independent Implementation Wave 4

**Wave ID:** `S7-INDEPENDENT-IMPLEMENTATION-WAVE-4`

**Execution type:** Real code implementation plus regression-test changes. This is not a report-only prompt.

**Objective:** Harden cutoff identity and output provenance at the existing Stage 7→9 boundary. This wave uses only existing `data_cutoff_datetime` contracts and the already implemented Jalali/date/provenance fields. It does not implement Historical P/E, EPS/TTM, OA1.5, market publication/availability provenance, or a production coordinator.

**Mandatory report:** Update `stage7/STAGE7_REMAINING_WORK.md` at the end with every task result, changed file, owner test command, evidence, and limitation.

---

## Agent block

### 1. Execution rules

You are the implementation agent for Stage 7 in the `analyzer` repository. This wave contains independent boundary-integrity tasks that must be implemented from existing code contracts only.

Required order:

`Task 1 → Task 2 → Task 3 → Task 4`

If one task exposes an ambiguous contract, stop only that task, report it as `BLOCKED`, and continue independent tasks. Do not invent Historical P/E or market-availability semantics.

### 2. Required initial files

Read these files before editing:

1. `WORKFLOW_RULES.md`
2. `stage7/STAGE7_MASTER_WORKING_PACKET.md`
3. `stage7/STAGE7_REMAINING_WORK.md`
4. `stage7/STAGE7_IMPLEMENTATION_PROMPT_WAVE4.md`
5. `07_Stage7_Valuation.md`
6. `src/valuation/schema.py`
7. `src/valuation/service.py`
8. `src/decision/schema.py`
9. `src/decision/service.py`
10. `src/decision/engine.py`
11. `src/forecast/schema.py`
12. `src/market/schema.py`
13. `src/tests/test_stage789_service_interface.py`
14. `src/tests/test_stage9_decision.py`
15. `src/tests/test_stage7_valuation.py`

Open another file only when a task specifically requires it. Before reading it, record its exact path and technical reason in `stage7/STAGE7_REMAINING_WORK.md` under `Implementation-input notice`.

### 3. Prohibitions

- Do not modify `WORKFLOW_RULES.md`.
- Do not modify `stage7/STAGE7_MASTER_WORKING_PACKET.md`; only ChatGPT changes official task status.
- Do not modify `stage7/STAGE7_WAVE_EXECUTION_PLAN_V1.md` or `stage7/STAGE7_WAVE_REPORT.md`.
- Do not run migrations, inspect or operate an operational database, call a provider, or persist analytical output.
- Do not run Git commands, create branches, commit, push, merge, or open a PR.
- Do not run tests. Add or update tests and provide the exact owner command instead.
- Do not invent Historical P/E, EPS/TTM, OA1.5, publication/availability, PIT, or OD-05 semantics.
- Do not change recommendation formulas, confidence formulas, or relative-strength aggregation semantics.
- Never call an unexecuted test PASS.

---

## Task 1 — Enforce a single cutoff across Forecast, Valuation, and Decision

**Goal:** The existing Stage 5 Forecast carries `data_cutoff_datetime`; Stage 7 derives its effective cutoff from the forecast when the caller does not provide one; Stage 9 accepts an optional cutoff. The handoff must reject a caller-supplied Decision cutoff that conflicts with the valuation/forecast cutoff instead of silently producing a mixed-cutoff result.

**Required changes:**

1. In `src/decision/service.py` or the narrowest existing boundary, determine the effective forecast cutoff using the existing normalized datetime contract.
2. If the caller supplies `decision_options["data_cutoff_datetime"]` or an equivalent decision cutoff, reject it when it differs from the Forecast cutoff.
3. If no decision cutoff is supplied, pass the existing Forecast/Valuation cutoff consistently to Stage 9 where the current API permits it.
4. Do not invent a new cutoff source or convert a Jalali date into a datetime.
5. Preserve existing behavior when all supplied cutoffs are equal.
6. Add regressions for matching cutoff, mismatched cutoff, and absent optional cutoff.

**Acceptance:**

- A mixed-cutoff Stage 7→9 result cannot be created silently.
- Equal normalized instants remain accepted even when represented with equivalent timezone offsets.
- The error identifies the conflicting cutoff values.
- No Historical P/E or full-PIT claim is added.

---

## Task 2 — Expose the effective cutoff in Stage 9 output metadata

**Goal:** `FinalDecisionResult.data_cutoff_datetime` exists, but the output should state where its effective cutoff came from so consumers do not confuse caller-supplied and Forecast-derived values.

**Required changes:**

1. Add a namespaced metadata field such as `data_cutoff_source` or `effective_cutoff_source` using only existing source labels already present in Forecast/Valuation provenance.
2. Preserve the normalized effective cutoff in `FinalDecisionResult.data_cutoff_datetime`.
3. Keep the source distinction explicit, for example `CALLER_SUPPLIED`, `FORECAST_RESULT_CUTOFF`, or `NOT_PROVIDED`, only if those labels already exist in the current code contract.
4. Do not claim that a cutoff proves publication/availability PIT.
5. Add regression coverage for caller-supplied and Forecast-derived cutoff paths.

**Acceptance:**

- Stage 9 output has the effective cutoff and its existing source label.
- Equivalent timezone representations normalize consistently.
- Missing cutoff remains explicit and fail-closed according to the existing boundary.

---

## Task 3 — Preserve cutoff and market-observation provenance together in handoff metadata

**Goal:** The Stage 9 consumer should be able to distinguish the analysis cutoff from the selected Jalali market-observation date and the existing market-observation metadata.

**Required changes:**

1. Preserve the existing `valuation_market_price_observation` metadata.
2. Add only the existing effective cutoff and source information to a namespaced decision metadata structure; do not manufacture availability timestamps.
3. Ensure nested metadata remains detached from mutable source objects.
4. Add a real service-handoff regression covering:
   - effective cutoff;
   - cutoff source;
   - analysis Jalali date;
   - selected market-observation Jalali date;
   - exact stale-date alert.
5. Do not change recommendation, confidence, or risk calculations.

**Acceptance:**

- Consumers can distinguish all existing date contexts without conflation.
- Existing alert and market metadata survive unchanged.
- No full-PIT or publication/availability claim is added.

---

## Task 4 — Owner handoff and execution report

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
6. Add a new row to the report’s `Execution log`.
7. Do not change official status in the Master Packet.

### Wave definition of done

Report `IMPLEMENTED / OWNER_TEST_PENDING` only when:

- Task 1 has a real cutoff-consistency guard and regression;
- Task 2 has real cutoff-source output metadata and regression;
- Task 3 has real handoff provenance regression;
- no speculative temporal or financial contract was introduced;
- the designated report was updated;
- the owner command is exact.

If a task is ambiguous, report that task as `BLOCKED` and continue independent tasks.

---

## User block

### Required files

- `WORKFLOW_RULES.md`
- `stage7/STAGE7_MASTER_WORKING_PACKET.md`
- `stage7/STAGE7_REMAINING_WORK.md`
- `stage7/STAGE7_IMPLEMENTATION_PROMPT_WAVE4.md`
- `07_Stage7_Valuation.md`
- The valuation, decision, forecast, market, and test files listed in the Agent block

### Task list

1. Enforce one consistent effective `data_cutoff_datetime` across Forecast, Valuation, and Decision handoff.
2. Expose the effective cutoff and its existing source label in Stage 9 output metadata.
3. Preserve cutoff context together with existing market-observation date, metadata, and stale alert.
4. Do not run tests; provide the exact owner command and update the execution report.

**Expected result:** Independent cutoff/provenance boundary improvements with regression coverage, without touching Historical P/E blockers, inventing PIT semantics, or changing official Master Packet status.
