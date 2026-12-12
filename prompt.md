# Stage 7 — Full Root-Cause Investigation, Repair, and Verification

You are authorized to independently investigate and fix Stage 7 defects. This is an implementation task, not a read-only audit.

## 1. Objective

Bring the affected Stage 7 implementation and its tests into a correct, internally consistent, verifiable state.

You must:
1. Inspect the latest `reply.md`, `zErrors.md`, and the authoritative Stage 7 Master Working Packet.
2. Identify the current source of truth and the exact affected implementation, tests, and dependencies.
3. Reproduce reported failures using the repository's documented test commands.
4. Diagnose root causes rather than treating individual failing assertions as isolated problems.
5. Implement appropriate fixes wherever the requirements and evidence authorize them.
6. Add or update regression tests.
7. Run the relevant tests and report actual results.
8. Update Stage 7 documentation and its authoritative packet to reflect verified outcomes.

Do not stop after producing an audit report. Make the authorized code and test changes.

## 2. Current known defect: effective-date resolution

The latest reported test run contains:
- 22 failed
- 109 passed
- 131 total

The failures appear to converge on `resolve_parameter_set_as_of`, which rejects registries containing dated `effective_from` versions because an approved Effective-Date Evidence contract is not available.

Investigate the current implementation and all relevant callers and tests. Confirm whether this diagnosis still matches the current repository state before changing anything.

### Required behavior

- Preserve fail-closed behavior when effective-date evidence is missing or insufficient.
- Do not treat a date in a test fixture, Registry entry, or caller-provided argument as proof of historical validity.
- Do not invent evidence fields, source authority, publication/availability semantics, validity rules, or anti-backdating rules.
- Do not silently select the newest version, the first version, or a version based only on Registry ordering.
- Do not remove the safety guard merely to make existing tests pass.

Determine whether the repository already contains an approved, authoritative Effective-Date Evidence contract. Search the authorized Stage 7 documentation and implementation for an actual contract, not assumptions.

If an approved contract exists:
- Implement the resolver according to that exact contract.
- Enforce its evidence requirements and boundary semantics.
- Add positive, negative, boundary, ambiguity, ordering-independence, and timezone-equivalence tests as applicable.
- Ensure downstream valuation behavior uses the correctly resolved parameter set.

If no approved contract exists:
- Do not fabricate one or implement unsupported positive historical selection.
- Fix any independent defects that can safely be corrected.
- Correct tests that incorrectly assume unsupported behavior only when the authoritative requirements establish that those expectations are invalid.
- Preserve tests proving fail-closed behavior.
- Document the exact missing approval/evidence decision, its impact, and the specific work that remains blocked.
- Do not report the entire Stage 7 task as complete while this dependency remains unresolved.

## 3. Full investigation and repair scope

Inspect the relevant Stage 7 implementation and tests, including:
- ParameterRegistry and ParameterRecord.
- ParameterSetVersion immutability and validation.
- `resolve_parameter_set_as_of` and its callers.
- Effective-date and point-in-time behavior.
- Downstream valuation calculations affected by parameter selection.
- Related Task 023, Task 024, Task 029, Task 030, and Task 052 dependencies where relevant.
- Existing regression tests and any inconsistencies between implementation, tests, and approved requirements.

Do not assume the known resolver defect is the only defect. Examine the actual failure output and identify shared causes, secondary defects, and independent failures.

Fix all defects that can be resolved within approved Stage 7 requirements. Do not expand scope into unrelated subsystems.

## 4. Engineering constraints

- Do not weaken, delete, skip, xfail, or bypass meaningful assertions just to obtain a green test run.
- Do not replace substantive tests with superficial smoke tests.
- Do not introduce permissive fallbacks that conceal missing evidence.
- Preserve immutability, deterministic behavior, exact-key semantics, and fail-closed validation.
- Avoid unrelated refactoring.
- Follow the repository's existing architecture, naming, typing, and testing conventions.
- Do not fabricate test results or claim tests passed unless you actually ran them.
- If a test cannot run, state the exact reason and command.

## 5. Authorization boundaries

This authorization applies to Stage 7 only.

- Do not modify Database implementation, Database tests, Database reports, or Database Master Packet.
- Do not perform database operations, migrations, recovery, Runner dispatch, or Phase B work.
- Do not claim Recovery or Final Authorization.
- Do not change unrelated stages or subsystems.
- Do not invent approval or evidence on behalf of the owner.

You may modify relevant Stage 7 source files, tests, and Stage 7 documentation as needed to complete the authorized repair.

## 6. Test and verification procedure

1. Identify the repository's documented test command and relevant test files.
2. Run the focused tests before changes and record the actual baseline.
3. Implement the fixes.
4. Add regression coverage for each corrected defect.
5. Run all relevant focused tests.
6. Run the broader Stage 7 test suite if feasible.
7. Investigate every remaining failure; do not dismiss failures merely because they predate your changes.
8. Check for unintended changes outside Stage 7.

Report exact commands, exit codes, passed/failed counts, and any tests not executed.

## 7. Documentation and Master Packet

Update `reply.md`, `zErrors.md`, and the authoritative Stage 7 Master Working Packet consistently.

Documentation must distinguish:
- Implemented and verified.
- Implemented but not fully verified.
- Blocked by missing approved contract or evidence.
- Not implemented.

Update task statuses and progress only when the packet's acceptance criteria are actually satisfied. Do not mark an item DONE based solely on code changes or a successful partial test run.

## 8. Final response

Provide a concise but complete report containing:

1. Root cause(s) confirmed.
2. Files inspected and files modified.
3. Exact implementation changes.
4. Tests run, exact commands, and actual results.
5. Remaining failures and why they remain.
6. Any missing owner decision or authoritative contract.
7. Updated task statuses and packet sections.
8. Confirmation that no Database files or unauthorized subsystems were modified.

The objective is a real, evidence-backed repair—not merely a green test count or a rewritten report.