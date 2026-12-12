# Database Outcome-First Task Design — Controlled Experiment V1

**Status:** ACCEPTED — OFFICIAL DATABASE TASK DESIGN STANDARD (2026-12-12)  
**Scope:** Database Master Packet only  
**Baseline:** `database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md` on `master`  
**Authority:** The official method is defined in DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md §2.1 and adoption is recorded in §9.221. This document is retained as the design rationale and pilot history; the Master Packet remains the sole authority for Task status and acceptance.

## 1. Purpose

Test whether Database work becomes easier to plan, execute, verify, and report when Tasks are defined by independently verifiable outcomes rather than sequences of implementation operations.

This document is a parallel design experiment. It does not supersede the Database Master Packet and must not be used to report official project status.

## 2. Proposed Task model

Each Task definition should contain only:

1. **Outcome** — the independently useful result that must exist.
2. **Acceptance criteria** — observable conditions that prove the outcome.
3. **Dependencies** — only the contracts, decisions, and deliverables genuinely required.
4. **Constraints** — explicit safety, scope, and authorization boundaries.
5. **Evidence** — the exact tests, artifacts, or owner confirmations required for acceptance.

Implementation steps, file-by-file work, prompts, investigation notes, and run history belong in the rolling work log or an implementation plan, not in the Task's identity.

A Task should normally describe one independently verifiable outcome. Split it only when its parts can be accepted and used independently; do not split merely to shorten a checklist. Merge Tasks only when they deliver one coherent outcome and share acceptance evidence.

## 3. Pilot selection

**Pilot:** Existing Task 038 — DB-IMPL-002, Recovery Artifact V1 Milestone A (Artifact-only Validator).

Reason: it is still OPEN, has a defined scope and eight formal acceptance criteria, and is a useful stress test for separating one outcome from multiple engineering workstreams.

The existing Task 038 ID, formal status (OPEN), and official progress (0/8) remain unchanged during the experiment.

## 4. Pilot redesign

### DB-IMPL-002 — Artifact-only Recovery Validator V1

**Outcome**

Deliver an independently executable, deterministic, resource-bounded, fail-closed validator for the approved Manifest, Report, and Authorization artifact formats. It must validate each artifact and their permitted structural relationships without accessing operational databases, filesystem discovery, backups, snapshots, SQL, ORM, migrations, Runner, or Recovery execution paths.

**Acceptance group A — Input and schema integrity**

- Strict UTF-8/JSON admission rejects BOM, invalid encoding, duplicate keys, and inputs exceeding pre-parse limits.
- Manifest, Report, and Authorization use closed-world typed schemas under the approved DB-DES-039 Amendment 2 precedence.
- Unknown security-critical fields and unsupported mandatory schema components fail closed.

**Acceptance group B — Canonicalization and cryptographic integrity**

- The implementation uses an explicitly version-pinned RFC 8785 JCS implementation.
- Envelope digests are verified under DB-DES-035.
- All three exact G8 composite digests are independently reproduced against the prescribed full ordered inputs, with positive, mutation, and ordering-negative vectors and two independent JCS implementations.

**Acceptance group C — Resource-bounded validation**

- The immutable, versioned G9 profile enforces the approved per-artifact and aggregate limits.
- Inclusive max-1 / max / max+1 boundaries, aggregate exhaustion, caller-input override resistance, and interruption behavior are tested.
- Supervisor interruption must never be represented as VALID or ARTIFACT_INVALID.

**Acceptance group D — Cross-artifact consistency and evidence**

- Structural cross-artifact binding is checked and unsupported semantic dependencies fail closed; missing registries or unsupported components cannot produce a full VALID result.
- V01–V14 traceability, negative/regression fixtures, diagnostic IDs, implementation limitations, and the owner's exact test command are documented.

**Dependencies**

- DB-DES-035 envelope digest contract.
- DB-DES-039 Amendment 2 schema precedence.
- DB-DES-048 G8/G9 approved definitions and the decisions recorded in the baseline Master Packet, including §9.202.
- Any semantic registry required for a positive full-validity claim; absence of that registry remains a blocker, not an invitation to invent one.

**Constraints**

- Artifact-only validation of synthetic bytes or direct test inputs.
- No SQLite, operational filesystem discovery, backup/snapshot access, SQL, module loading, clock/trusted-time, approver authentication, ORM, migration, database writes, Runner, dispatch, Phase B, Final Authorization, or Operational Recovery.
- G1–G7 and G10 remain outside this pilot's authorization.
- Test execution remains owner-run unless explicitly changed by the owner.

**Acceptance rule**

The pilot is accepted only when every acceptance group has independently reviewable evidence and all applicable formal criteria are satisfied. Passing a focused test suite alone does not close the Task.

## 5. What changed conceptually

The former definition listed implementation components in one long sentence. The experiment instead defines one outcome and groups its proof obligations by the properties the delivered validator must demonstrate:

- input/schema integrity;
- canonicalization/cryptographic integrity;
- resource-bounded behavior;
- cross-artifact consistency and evidence.

Parser, schema, JCS, digest, binding, diagnostics, and fixtures remain implementation concerns. They are not separate Tasks unless later evidence shows that one is an independently useful deliverable with its own acceptance boundary.

## 6. Evaluation questions for the pilot

After using this format for several Database work cycles, evaluate:

1. Can the Task be understood without reading the full historical packet?
2. Can an execution prompt be generated from the Task and only its listed dependencies?
3. Can work be grouped into larger coherent batches without losing acceptance traceability?
4. Can the owner identify exactly what is done, blocked, and still unproven?
5. Does the work log capture implementation detail without becoming a competing authority?
6. Did the redesign reduce repeated audits and prompt/context size?

## 7. Promotion policy

Nothing in this document changes the official baseline.

A proposed change may be promoted into the baseline Master Packet only during a deliberate reconciliation:
- verify the corresponding code, tests, decisions, and owner-reported evidence;
- update the official Task definition and acceptance register;
- preserve the existing Task ID and status unless a separately justified restructuring is approved;
- record the promotion in the baseline's history;
- archive the reconciled work-log entries, then start a fresh work-log cycle.

The experimental document remains clearly marked experimental until the owner accepts the method. No automatic promotion is permitted.


## 8. Pilot evaluation and owner adoption — 2026-12-12

Task 038's final outcome-first acceptance is recorded in Master Packet §9.220: 4/4 outcome groups complete, 8/8 criteria DONE, and owner-reported focused verification **204 passed in 19.57s**. This supersedes the interim Cycle 01 snapshot in this document's earlier history; the interim 5/8 state is historical only.

The owner explicitly accepted the method for all remaining Database work after observing a coherent 56-file batch that previously would have taken approximately a week. This is qualitative evidence of reduced fragmentation and faster integrated delivery, not a measured benchmark. The method is now the official default under Master Packet §2.1 and §9.221. Prompt/token reduction remains unmeasured; that does not block adoption because the owner has explicitly approved the method and Task 038 has demonstrated successful outcome-based closure.

The remaining work must be inventoried and redesigned as outcomes with acceptance groups, dependencies, constraints and evidence. Preserve existing Task IDs and approved scope. Do not split tasks into file operations or merge independent deliverables merely to reduce the task count.
