# W1 — Integrity parity and model/migration tests

**State:** DISCOVERY IN PROGRESS — delivery not started
**Member Tasks:** 013, 017
**Purpose:** Reconcile integrity semantics, both migration lineages and focused test acceptance evidence.

## Progress dashboard

| Measure | Current |
|---|---:|
| Wave acceptance progress | **NOT BASELINED** |
| Discovery checklist | **4 / 6 complete** |
| Delivery checklist | **0 / 5 complete** |
| Reconcile checklist | **0 / 6 complete** |
| Task AC inventory | Task 013: 6 ACs identified; Task 017: no explicit numbered AC set located |

**Calculation rule:** Numeric Wave acceptance progress is withheld because Task 017's complete authoritative Outcome/AC denominator has not been established. Administrative checklist completion is reported separately and is not an acceptance percentage.

## Task progress and evidence

### Task 013 — DB-MIG-003 — Database integrity parity

**Formal status:** PARTIAL
**Authoritative Outcome:** ORM metadata, clean-install migrations, historical-v9 continuation and direct-SQL enforcement must agree for the approved integrity scope. Unsafe legacy FK retrofit remains an explicit owner decision.

| AC | Current evidence/disposition | State |
|---|---|---|
| AC1 / F-01 — Actual FK parity or explicit owner-blocked disposition | Three legacy ORM FK declarations are not enforced on the historical ALTER path. Migration 2 is immutable; no rebuild/repair is authorized. Owner decision for a forward-only retrofit is still absent. | BLOCKED — owner decision |
| AC2 / F-02 — Six NULL/SQL-UNKNOWN variants rejected on INSERT/UPDATE with valid controls across required schema paths | The focused fixture covers six predicates, INSERT/UPDATE, valid controls, idempotency and preflight by creating minimal tables and calling `_apply_nullable_integrity_guards` directly. Static review found no matching F-02 behavior tests in `test_stage1_database_integrity.py` or `test_historical_v9_recovery_lineage.py`. The required metadata-created, clean v1–19 and historical-v9 v10–20 matrix is therefore not yet demonstrated. Owner reported 13 passed, but passing the current narrower suite does not close the full AC. | PARTIAL — explicit coverage gap |
| AC3 / F-03 — CanonicalApproval server-default parity | Raw-SQL omitted-column comparison is included in the focused module; owner reported 13 passed. | Evidence available; source/test review still required |
| AC4 / F-04 — Jalali parity across both lineages | Invalid/incomplete tuple and valid/leap-boundary coverage is included for market_daily and fx_rates on clean and historical-v9 paths; owner reported 13 passed. | Evidence available; source/test review still required |
| AC5 — Both lineage ledgers/names/endpoints/docs align | Task architecture records clean v1–v19 and historical-v9 v10–v20; source review must reconcile all corresponding assertions before closure. | PARTIAL review |
| AC6 — Evidence and owner-run verification accurately reported | Owner-reported command: `pytest src/tests/test_schema_integrity_parity.py -q`; result: **13 passed in 4.66s**. Agent did not run tests. | Evidence recorded; final criterion reconciliation pending |

**Important gate:** F-01 remains BLOCKED and does not prevent independent F-02–F-04 work. Do not use triggers as substitutes for actual SQLite foreign keys. No migration/rebuild or operational DB access is authorized.

### Task 017 — DB-TEST-001 — Model and migration tests

**Formal status:** PARTIAL
**Current evidence:** `src/tests/test_task017_model_constraints.py` and `src/tests/test_stage1_database_integrity.py` cover declared model constraints, migration runner behavior, and selected synthetic SQLite lineage cases. The Master Packet records the owner-run command result **23 passed in 76.32s**.

**Residuals recorded by the Master Packet:** FinancialPeriod Jalali constraint coverage, full supported-schema coverage, and production-database behavior remain unproven. SQLite nullable composite UNIQUE behavior and concurrency limitations remain explicit.

**Acceptance inventory gap:** The current Master Packet and `DB_TEST_001_MODEL_MIGRATION_TESTS.md` describe scope, evidence and residuals but do not expose a complete numbered Task 017 AC set. No new ACs are invented in this Wave report. Exact Outcome/AC reconciliation is required before a numeric Task 017 or W1 acceptance percentage can be published.

## Dependency and shared-resource review

- Task 013 F-02–F-04 can progress independently of F-01; the Task 013 architecture explicitly separates these workstreams.
- Task 013 and Task 017 both exercise ORM/migration integrity behavior using disposable SQLite fixtures. They can share a coordinated source-review and owner-verification batch, but each Task retains its own acceptance scope.
- Task 013's proposed owner command includes Task 017's focused test module, demonstrating test-level overlap; overlap does not merge their Outcomes or formal statuses.
- No dependency was found that requires Task 017 to wait for the F-01 owner decision.
- Do not change immutable migrations, rebuild tables, rewrite data, access operational/persistent DBs, or run pytest/migrations as the agent.

## Additional static findings

- F-02 implementation in `src/migrations/runner.py` defines all six predicates and installs INSERT/UPDATE guards after fail-closed preflight. However, the current Task 013 test fixture creates four minimal tables manually and calls the helper directly. Static inspection of `test_stage1_database_integrity.py` and `test_historical_v9_recovery_lineage.py` found no F-02 behavioral matrix there. This is a real coverage gap against the Task 013 architecture's required metadata/clean/historical schema paths.
- F-03 model metadata declares `scope_json='{}'` and `is_active=1`; the focused test compares raw-SQL omitted-column inserts for metadata-created and clean migration v19 schemas.
- F-04 focused tests run the Jalali cases against clean v1–v19 and historical-v9 v10–v20 fixtures; Architecture §15 and migration runner endpoints/names agree at source level in this review.

## DISCOVERY checklist
- [x] Verify Task 013 and Task 017 IDs, titles and formal statuses against the Master Packet.
- [x] Extract Task 013's authoritative Outcome and AC1–AC6 from its task architecture.
- [x] Locate Task 017 source tests, task-specific report, owner command and recorded owner result.
- [x] Record Task 013 owner-reported focused result and distinguish it from agent execution.
- [ ] Reconcile Task 017's complete original Outcome/AC contract; do not fabricate criteria.
- [x] Static review of F-02 guard implementation, F-03 model/migration defaults and F-04 lineage-specific Jalali guards completed; F-02 three-schema coverage gap recorded.
- [ ] Complete static crosswalk of Task 013 AC2–AC5 against source, both migration lineages and test assertions; freeze Wave Contract.

## DELIVERY checklist
- [ ] Review the full Task 013 and Task 017 source/test diffs as one coordinated batch.
- [ ] Add the missing F-02 behavioral matrix for metadata-created, clean v1–19 and historical-v9 v10–v20 schemas, without touching operational databases or immutable migrations.
- [ ] Correct only evidence-backed source/test/documentation gaps within existing authorization.
- [ ] Keep F-01 owner-gated; no schema retrofit or migration without explicit decision.
- [ ] Prepare one consolidated owner-run command covering both Tasks' focused suites.
- [ ] Perform final static diff/safety review; agent must not run pytest or migrations.

## RECONCILE checklist
- [ ] Record per-AC evidence and dispositions for Task 013.
- [ ] Obtain authoritative Task 017 Outcome/AC denominator or document its source location.
- [ ] Calculate Task/Wave percentages only after both denominators are complete.
- [ ] Record exact owner-run command/output and revision when supplied.
- [ ] Preserve Task 013 and Task 017 formal status as PARTIAL until their criteria justify a change.
- [ ] Append one consolidated Work Log entry after Wave delivery/reconciliation.

## Blockers and Owner Request Package

| ID | Required owner input / decision | Blocks | State |
|---|---|---|---|
| 013 / AC1 | Decide whether to authorize a forward-only SQLite FK retrofit/rebuild design, including orphan handling and preservation requirements. | AC1 only; F-02–F-04 may continue independently. | BLOCKED |
| 013 / AC2 | No owner decision; test coverage gap identified by static review. | Full metadata + clean + historical-v9 behavioral acceptance. | Delivery required |
| 017 | No owner decision currently identified; exact original Outcome/AC denominator must be located in authoritative records. | W1 percentage baseline and final Task 017 reconciliation. | Discovery gap |

## Evidence and changed files
- `database/DB_MIG_003_TASK_ARCHITECTURE_AND_EXECUTION_PROMPT_V1.md` — Task 013 Outcome, AC1–AC6, dependencies and safety.
- `src/tests/test_schema_integrity_parity.py` — Task 013 focused direct-SQL parity matrix.
- `src/tests/test_task017_model_constraints.py` — Task 017 focused model/migration suite.
- `database/reports/DB_TEST_001_MODEL_MIGRATION_TESTS.md` — Task 017 scope, limits and owner command.
- `database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md` §§5, 9.39, 9.33 and current Task 013 records.
- **No code or test files changed in this Discovery pass. No tests/migrations/database operations were run by agent.**

## Reconciliation history

| Date | Change | Evidence | Wave % after update |
|---|---|---|---|
| 2026-12-13 | Began W1 Discovery; verified Task 013 AC1–AC6, Task 017 owner-run result and test/source overlap. | Task 013 architecture, two focused test modules, Task 017 report and Master Packet. | NOT BASELINED |
