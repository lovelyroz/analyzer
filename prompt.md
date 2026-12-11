S7-IMPLEMENT-069
<WritingBlock id="73169" variant="document"># S7-IMPLEMENT-069 — Parameter Registry Hardening and Regression
Ownership and scope
This is a Stage 7-only implementation task.
- Work exclusively within Stage 7.
- Database implementation and Database documentation belong to ChatGPT, not this agent.
- Do not inspect, modify, or report work on Database files, Database Master Packet, migrations, schemas, ingestion, or operational database state.
- Follow WORKFLOW_RULES.md.
- Do not run pytest, migrations, the application, Git commands, or other execution commands. The owner runs tests.
- Do not modify STAGE7_MASTER_WORKING_PACKET.md; report evidence and proposed status implications in reply.md only.
Objective
Continue the parameter-registry work reported in S7-IMPLEMENT-068.

Review the current implementation and tests for:
- src/valuation/parameters.py
- src/tests/test_stage7_valuation.py
Focus on ParameterEffectiveDateEvidenceError, resolve_parameter_set_as_of, ParameterRegistry, ParameterRecord, and ParameterSetVersion.

Do not assume the previous report accurately describes the current code. Verify the actual implementation before changing anything.
Required work
1. Verify the S7-IMPLEMENT-068 change
Determine whether the current implementation:
- Rejects missing or invalid effective-date evidence wherever the existing contract requires it.
- Preserves the distinction between undated Genesis parameters and dated parameter versions.
- Does not silently treat Genesis as a historically valid as-of version.
- Preserves immutable parameter records and version sets.
- Rejects duplicate version identities consistently.
- Resolves dated versions as-of the requested date without selecting a future version.
- Produces deterministic, explicit errors for unsupported or insufficient evidence.
Identify actual defects and fix them where the existing contracts and code provide sufficient authority.
2. Add focused regression tests
Add or improve tests for the behaviors above.

Tests must verify both successful and fail-closed paths. Preserve independent assertions for parameter selection, immutability, duplicate detection, and date-boundary behavior.

Do not weaken, delete, skip, or broadly rewrite existing tests merely to obtain a passing result.

Do not introduce test-only mechanisms that bypass production validation.
3. Respect the evidence boundary
The existing project does not provide an approved historical evidence contract for inventing new effective-date evidence fields or source-verification rules.

Therefore:
- Do not invent evidence schemas, source identifiers, approval workflows, timestamp semantics, or backdating rules.
- Do not fabricate historical parameter vintages, calibration records, or validation evidence.
- Do not claim that runtime evidence validation is complete if the necessary approved contract is absent.
- If a criterion cannot be implemented without an owner-approved contract or genuine evidence, leave it explicitly unresolved and explain the exact blocker.
4. Update the Stage 7 handoff report
The latest S7-IMPLEMENT-068 correction and its owner verification have already been recorded. Do not rewrite that section or alter historical reports.
Append a new, concise S7-IMPLEMENT-069 section to reply.md only after completing the implementation/review.
- Report actual findings and changes, not intended or assumed behavior.
- Clearly distinguish implemented behavior, unverified behavior, missing approved evidence/contracts, and tests awaiting owner execution.
- Do not claim tests passed; the owner runs tests.
- Record exact files changed and exact pytest commands for the owner.
- Preserve all earlier reply.md sections.
Constraints
- No Database files or Database tasks.
- No Stage 7 Master Packet or dashboard edits.
- No migrations, database access, persistence changes, or historical data fabrication.
- No unrelated refactoring.
- No test execution.
- Do not claim Task 029 or Task 030 is DONE.
Required handoff
Update reply.md with a concise report containing:
1. Actual defects found in the current parameter-registry implementation.
2. Exact implementation and test changes.
3. Any remaining contract/evidence blockers.
4. Exact files changed.
5. Exact pytest commands for the owner to run.
6. A clear statement that tests were not executed by the agent.
If no safe implementation change is possible, explain why and provide the smallest concrete next action that does not require inventing an unapproved contract.</WritingBlock>