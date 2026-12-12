# DB-IMPL-002 — Criteria 6 and 7 Scope Reassessment V1

**Date:** 2026-12-12  
**Status:** Non-authoritative technical reassessment; owner verification completed 2026-12-12 (204 passed)  
**Authority:** Database Master Packet controls formal Task 038 status. This note proposes a scope-correct reading; it does not independently close criteria.

## 1. Purpose

The §9.219 disposition left criteria 6 and 7 PARTIAL because deployment-level supervisor enforcement/telemetry and full semantic-registry-backed VALID behavior were not evidenced. This reassessment checks those blockers against the exact Task 038 acceptance wording and the approved Milestone A scope, rather than expanding acceptance beyond the task.

## 2. Criterion 6 — G9 boundaries and interruption behavior

### Exact Task acceptance wording

Database Master Packet §9.202 criterion 6 requires:
- G9 boundary tests at max−1/max/max+1;
- proof that artifact/caller input cannot change the limits;
- aggregate exhaustion coverage; and
- supervisor interruption never producing a fabricated result.

It does **not** require implementation of a deployment supervisor, subprocess runner, service deadline policy, OS memory enforcement, or telemetry transport.

### Approved architecture boundary

DB-DES-048 §3.1–§3.4 keeps the deterministic core free of clock/process/environment reads and permits a hosting supervisor to impose a wall-clock/process deadline and memory ceiling outside the core. The supervisor policy and observed termination reason are operational telemetry outside the signed Artifact payload. Task 038 / DB-IMPL-002's approved scope explicitly excludes subprocess and Runner behavior.

### Existing evidence

- Production-profile G9 vectors exercise the adopted byte, depth, node, collection, string and canonical-output boundaries, including aggregate exhaustion.
- The profile is immutable and cannot be raised/disabled through Artifact or caller input.
- Parser tests explicitly propagate KeyboardInterrupt and SystemExit; they do not convert interruption into VALID, ARTIFACT_INVALID, or ArtifactInputError.
- Owner-reported focused-suite results through the latest prior baseline include 181 passed in 20.54s. That run predates the Cycle 02 schema-only changes; the owner must rerun the current command before formal closure.

### Reassessment

External supervisor implementation and EXECUTION_GUARD_TERMINATED telemetry are deployment integration work, not Task 038 acceptance requirements. Their absence must remain documented, but should not by itself keep criterion 6 PARTIAL if the current owner-run tests pass and all four explicit acceptance bullets remain covered.

**Final technical recommendation: DONE; formally accepted in Master Packet §9.220.** If production supervisor integration is required, track it as a separate deployment task rather than silently expanding Task 038's artifact-only scope.

## 3. Criterion 7 — Structural cross-artifact binding and fail-closed behavior

### Exact Task acceptance wording

Database Master Packet §9.202 criterion 7 requires structural cross-artifact binding, fail-closed behavior when semantic registries or unsupported components are absent, and traceability to V01–V14 plus the applicable G8/G9 cases.

### Approved Milestone A interpretation

DB-DES-038 §8 states that a successful Milestone A result means only that Artifact structure and declared bindings validated. It explicitly says not to use later database-verification statuses such as EXACT_MATCH, MISMATCH, BLOCKED or INDETERMINATE as Milestone A overall statuses.

DB-DES-038 §9 requires V01–V14 as synthetic tests. Its V03 clarification explicitly says Authorization tests structural parsing/digest and absence of action; they must not assert approver authentication or Recovery authorization. V02 is limited to explicit Report→Manifest references. These are structural scenarios by design, not full semantic or trust decisions.

### Existing evidence

- validate_report_manifest_binding checks explicit Report→Manifest identity/version/artifact/envelope-digest references.
- validate_authorization_artifact_binding checks supplied Manifest/Report/Authorization structural identity, snapshot and operation/postcondition/restore-plan bindings.
- validate_artifact_bundle parses the raw bundle through the bounded parser, requires exactly one of each Artifact type, then performs structural binding. Its success value is STRUCTURAL_AUTHORIZATION_BINDING_MATCH, not VALID or authorization.
- Registry-dependent Manifest/canonical-definition/Authorization components fail closed with UNSUPPORTED_SCHEMA_COMPONENT.
- V01–V14 are mapped in DB_IMPL_002_CRITERIA_2_7_8_TRACEABILITY_REVIEW_V1.md; V07, V10 and V14 received targeted regressions. G8 and G9 have their own vectors and owner-reported test evidence.
- The full positive structural bundle path is covered by test_raw_bundle_entrypoint_enforces_parse_then_structural_cross_artifact_binding; registry absence is covered by test_manifest_complete_synthetic_structure_fails_closed_without_gate_registries and related fail-closed tests.

### Reassessment

Criterion 7 does not require a full semantic-registry-backed VALID result, trusted approver authentication, expiry evaluation, or Recovery authorization. Those are expressly outside Milestone A. The positive acceptance target is the structural binding result; the negative acceptance target is fail-closed behavior when unsupported components are present.

**Final technical recommendation: DONE; formally accepted in Master Packet §9.220.** The V01–V14 map and current owner-run focused suite satisfy the artifact-only criterion. Keep all semantic registry, trusted identity/time, and Recovery limitations explicit.

## 4. Criterion 2 — Amendment 2 schema conformance

The Cycle 02 Amendment 2 clause-to-code matrix maps §§14.1–14.10 to implementation branches, exact regression names and explicit unsupported dependencies. The current owner-run 204-pass result verifies the current mapped test collection. Closed-world structural conformance is accepted; absent semantic registries remain fail-closed and are not silently treated as schema-valid semantic capabilities. Criterion 2 is formally DONE in Master Packet §9.220.

## 5. Final formal status and limits

The owner reported **204 passed in 19.57s** for the exact focused Parser/Schema/Resource-Boundary command. Master Packet §9.220 records criteria 2, 6 and 7 as DONE, joins the previously closed criteria 1, 3, 4, 5 and 8, and closes Task 038 at **8/8 DONE**. This note remains non-authoritative. No external supervisor, semantic registry, trusted Authorization or Recovery capability is claimed.
