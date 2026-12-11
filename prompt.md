# Stage 7 — Execution Batch: Tasks 029–031
## Objective: Implement, Test-Prepare, and Close Every Independently Actionable Item

Repository: `lovelyroz/analyzer`

This is an execution assignment, not an audit-only assignment.

You own Stage 7 only. Do not modify Database-stage implementation, Database documentation, migrations, or operational database files.

### 1. Authoritative scope

The only authoritative Stage 7 task/status source is:

- `STAGE7_MASTER_WORKING_PACKET.md`

Read the relevant task definitions and constraints in:
- `WORKFLOW_RULES.md`
- `STAGE7_MASTER_WORKING_PACKET.md`
- `07_Stage7_Valuation.md`

Do not perform a broad repository review. Inspect only the source files and tests directly required by Tasks 029, 030, and their dependencies.

Task identities must remain unchanged:

- `029 · S7-T007`
- `030 · S7-T008`
- `031 · S7-T009`

Do not create replacement task IDs or reuse retired numbers.

### 2. Execution rules — mandatory

1. Start implementing independently actionable work immediately. Do not spend the assignment producing another architecture report.
2. For each task, separate:
   - implementable work;
   - work requiring an external owner decision or approved data contract;
   - work requiring authentic historical evidence unavailable in the repository.
3. Implement the first category. Do not leave it as recommendations.
4. Do not invent financial formulas, thresholds, parameter values, EPS mappings, publication timestamps, historical vintages, calibration evidence, or sector-specific rules.
5. Do not claim full PIT unless authentic source and availability evidence supports it.
6. Do not weaken existing tests, remove meaningful assertions, or introduce silent compatibility fallbacks.
7. Do not run pytest, migrations, application startup, database scripts, or commands that mutate the operational database. The owner runs tests.
8. Do not edit `reply.md` as a substitute for implementation or as the authoritative task record.
9. Do not inspect unrelated files or modify files outside Stage 7 scope.
10. If an external blocker prevents full closure, implement safe fail-closed behavior and provide the exact missing contract/evidence required. Do not merely repeat the existing blocker description.

### 3. Task 029 · S7-T007 — D9/PIT and dated parameters

Current status: PARTIAL, 3/8 criteria.

Existing mechanisms include:
- code/Git parameter registry;
- frozen `ParameterRecord` and `ParameterSetVersion`;
- undated Genesis;
- as-of selection of dated versions with fail-closed behavior when none exists;
- legacy Genesis labeling as `FIXED_GENESIS_LEGACY`, without a PIT claim.

Implement the remaining runtime guarantees that can be established without fabricating historical evidence.

#### Required implementation work

A. Effective-date evidence validation
- Trace the existing parameter registration/version creation path.
- Enforce that a dated `effective_from` cannot be accepted as historically valid merely because a date was supplied.
- Require explicit, traceable evidence metadata consistent with the existing architecture.
- Reject missing, malformed, contradictory, or unsupported evidence.
- Prevent unsupported backdating.
- Do not infer publication/availability from `effective_from` or another unrelated timestamp.
- Preserve existing Jalali date conventions.

B. Immutable model-version enforcement
- Identify all parameter mutation/update paths.
- Ensure material output-affecting parameter changes cannot silently alter an existing immutable version.
- Require a new immutable version for material changes, or fail closed if the current API cannot safely create one.
- Ensure the default Genesis is not silently rebuilt from changed live constants in a way that changes the meaning of an existing version.
- Preserve legacy behavior only where it is explicitly labeled and cannot be mistaken for a dated/PIT version.

C. Benchmark P/E provenance boundary
- Inspect the existing benchmark input contract.
- Implement structural validation and fail-closed behavior for missing or inconsistent provenance where this can be done without inventing a new source contract.
- Validate company identity, period identity, observation date, and source/version references when those fields are supplied.
- Never claim that observation date proves publication availability.
- Do not accept unproven historical benchmark P/E floats as evidence of historical PIT.

D. Tests
Add focused regression tests for every runtime behavior changed above.
Tests must cover valid evidence, missing evidence, contradictory evidence, unsupported backdating, mutation of an existing immutable version, and invalid/missing benchmark provenance as applicable.

#### Explicitly blocked evidence

Do not fabricate:
- authentic historical parameter vintages;
- historical calibration/validation datasets or their results;
- historical Benchmark P/E source evidence and publication/availability timestamps.

If these are absent, retain the corresponding PARTIAL criteria and specify the exact evidence needed to close them.

### 4. Task 030 · S7-T008 — Warning and input contracts

Current status: PARTIAL, 6/8 criteria.

Existing decisions and implementation:
- D1–D5 deferred/inactive in V1;
- D6 currently limited to EPS and TARGET_PE; sector-specific drivers/formulas remain deferred without approved definitions;
- D7 has a limited machine-readable provenance disclosure/validation contract;
- D8 uses the current engine alert vocabulary as canonical V1;
- OA1.6 is implemented and owner-tested;
- OA1.5 is not implemented.

#### Required implementation work

A. D6
- Inspect the actual active driver and alert contract.
- Ensure deferred D1–D5 and unsupported sector-specific D6 logic cannot accidentally become active.
- Ensure only the currently supported EPS and TARGET_PE drivers are represented as active V1 drivers.
- Add regression tests if runtime behavior does not enforce this boundary.
- Do not invent Bank, Holding, or other sector-specific formulas.
- Do not mark D6 fully resolved while the approved sector-specific definitions remain absent.

B. OA1.5 — latest complete historical P/E input set
- Inspect the current Stage 7 historical P/E boundary and its tests.
- Implement any safe, independent structural validation or fail-closed behavior that does not depend on an unapproved EPS mapping.
- Do not substitute Stage 5 latest-period selection for the required historical P/E candidate selector.
- Do not combine an EPS observation with an incompatible market-price observation.
- Do not infer publication/availability from financial period end or ingestion time.
- Do not fabricate a completeness definition or missing-input list.

The current Master Packet explicitly records that:
- Task 023 must establish an approved EPS source identity and period basis;
- Task 024 then implements the coherent EPS + market-price candidate selector;
- the EPS source candidate A41 is not yet an approved generic or TTM EPS contract;
- summing quarterly/YTD EPS values is not an approved TTM derivation.

Therefore, do not bypass Tasks 023/024 by inventing an EPS mapping.

C. Warning and input behavior
- Confirm the existing OA1.6 actual-price-date behavior is preserved.
- Confirm missing eligible market price remains fail-closed.
- Confirm alert names and meanings remain consistent with the canonical D8 vocabulary.
- Do not introduce new warnings or thresholds without an approved contract.

D. Tests
Add focused regression tests for any new fail-closed behavior and for ensuring unsupported D6 drivers cannot become active.

### 5. Task 031 · S7-T009 — Real integrated execution path and Stage 9 architecture

Current status: DONE as an architecture audit.

The existing finding is explicit:
- no production end-to-end entrypoint/orchestrator was established;
- Stage 5/7/8/9 services are library boundaries;
- Session and upstream Stage 3/5/8 results are supplied by callers;
- proven callers are test callers;
- production Session ownership and lifecycle are not established;
- no real production caller was demonstrated.

Do not repeat the completed audit.

Instead:
1. Preserve Task 031 as DONE for the completed audit.
2. Use its findings as a hard constraint while implementing Tasks 029 and 030.
3. Do not manufacture a production orchestrator, caller, Session owner, or E2E test using fabricated upstream results.
4. Do not claim that the library-level Stage 7→9 service test proves a real application execution path.
5. If Tasks 029/030 expose a direct interface incompatibility with the documented architecture, fix it only if the correction is independently safe and within Stage 7 ownership; otherwise report the exact dependency.

Do not reopen Task 031 merely because the production path remains absent. That absence is the audit result, not unfinished audit work.

### 6. Implementation order

Execute in this order:

1. Trace the existing parameter registry/version mutation path relevant to 029.
2. Implement effective-date evidence validation and immutable-version enforcement.
3. Add focused regression tests for those changes.
4. Implement safe benchmark provenance validation/fail-closed behavior where possible.
5. Trace the active D6/OA1.5/D8/OA1.6 boundaries relevant to 030.
6. Implement independent D6 safeguards and safe OA1.5 boundary validation.
7. Add focused regression tests.
8. Reconcile the three task records and relevant dashboard entries in `STAGE7_MASTER_WORKING_PACKET.md`.

Do not spend time re-auditing completed work. If a source file is already compliant, move to the next implementation item.

### 7. File scope

Allowed:
- `STAGE7_MASTER_WORKING_PACKET.md`
- `07_Stage7_Valuation.md`, only if a real contract inconsistency is found and corrected
- Stage 7 implementation files directly required by the above tasks
- directly corresponding Stage 7 test files
- a narrowly necessary Stage 7 specification or contract file, if one already exists

Do not modify:
- Database implementation, Database Master Packet, Database reports, or migrations;
- Stage 5/6/8/9 implementation outside a demonstrated Stage 7 compatibility fix;
- `WORKFLOW_RULES.md` unless an actual Stage 7 workflow contradiction makes a minimal correction necessary;
- `reply.md`, `zErrors.md`, unrelated documentation, or unrelated tests.

Before editing, identify the exact source/test files needed. Do not inspect every file listed in `index.md`.

### 8. Master Packet updates

Update the official task records only from actual code changes and verifiable evidence.

For each task:
- preserve its exact task number and stable ID;
- list implemented changes and exact file paths;
- list added/changed regression tests;
- distinguish agent-added tests from tests actually executed by the owner;
- retain PARTIAL/BLOCKED if any criterion remains unmet;
- do not mark DONE solely because implementation or documentation was added.

For Task 031, retain DONE as audit completion and preserve the production-path limitation.

Reconcile the criterion counts and dashboard only if the underlying task status legitimately changes. Do not inflate progress percentages.

### 9. Time and scope control

This is a bounded implementation batch:
- Do not spend more than 20 minutes on repository exploration before the first concrete code change.
- Do not produce a long audit report instead of implementation.
- If a blocker is encountered, spend no more than 10 minutes confirming its exact boundary; then implement the safe independent work and continue to the next task.
- Do not start unrelated cleanup or refactoring.
- Do not expand scope into Tasks 022–028 or 032–038.

### 10. Required delivery

Return the modified files in their original repository paths.

Final report must include all three IDs separately:

| Task | Required status |
|---|---|
| 029 · S7-T007 | DONE / PARTIAL / NOT DONE / BLOCKED |
| 030 · S7-T008 | DONE / PARTIAL / NOT DONE / BLOCKED |
| 031 · S7-T009 | DONE / PARTIAL / NOT DONE / BLOCKED |

For each task, report:
1. concrete implementation performed;
2. exact modified files;
3. tests added or changed;
4. exact test command for the owner to run;
5. known remaining blockers and the exact missing evidence/decision;
6. whether the Master Packet was updated.

Do not claim tests passed. The owner will execute the proposed commands.

**Success means meaningful code changes and regression coverage wherever independently possible—not another round of review-only findings.**