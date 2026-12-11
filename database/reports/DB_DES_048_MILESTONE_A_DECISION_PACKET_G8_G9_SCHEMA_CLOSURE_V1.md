# DB-DES-048 — Milestone A Decision Packet: G8, G9 and Schema Closure

**Date:** 2026-12-10  
**Status:** TECHNICAL DECISION RECORDED — OWNER-DELEGATED TECHNICAL AUTHORITY; IMPLEMENTATION TASK REGISTERED  
**Authority:** Technical recommendation and decision worksheet; no approval, implementation authorization, or Recovery authorization.  
**Parent documents:** DB-DES-035, DB-DES-038, DB-DES-039, DB-DES-045, DB-DES-047.  
**Scope:** Prepare a coherent, reviewable decision package for completing the artifact-only Milestone A contract. G1–G7 and G10 remain separate gates and are not closed by this packet.

---

## 1. Executive recommendation

Adopt the following direction, subject to explicit owner approval:

1. **G8:** adopt the three composite domain prefixes and exact JCS input shapes already proposed in DB-DES-039 §5.5. Do not add wrappers, projections, field omissions, or sorting. Preserve all existing envelope digest rules unchanged.
2. **G9:** adopt a versioned, non-artifact-controlled validator resource profile with deterministic structural limits in the core. Keep wall-clock/process termination outside the deterministic core as an execution-safety guard; timeout must never produce VALID.
3. **Schema closure:** treat DB-DES-039 Amendments 1–10 as the cumulative schema proposal, but do not claim the schema is frozen until the reconciliation checklist in §5 is accepted and the remaining external registries are explicitly classified as runtime semantic gates rather than missing JSON structure.
4. **Milestone A boundary:** validate syntax, closed-world structure, canonical envelope digests, and only explicitly specified structural references. Do not authenticate approvers, decide trusted expiry, query SQLite, inspect backup sets, run invariant SQL, load modules, or dispatch operations.

**Current disposition remains:** G8 BLOCKED; G9 BLOCKED; Milestone A NOT CONTRACT-COMPLETE. This packet proposes decisions; it does not make them.

## 2. G8 decision — composite digest domains

### 2.1 Exact proposal for approval

Approve the following three literal UTF-8 prefixes, each including exactly one terminal LF byte:

| Field | Exact prefix |
|---|---|
| `operation_set_sha256` | `ANALYZER-RECOVERY-OPERATIONS-V1\n` |
| `postcondition_set_sha256` | `ANALYZER-RECOVERY-POSTCONDITIONS-V1\n` |
| `restore_plan_sha256` | `ANALYZER-RECOVERY-RESTORE-PLAN-V1\n` |

Approve these exact JCS input values:

- `operation_set_sha256`: the complete ordered `recovery_scope.operations` array from Manifest, including every field of every step.
- `postcondition_set_sha256`: the complete ordered Manifest `postconditions` array, including every field of every item.
- `restore_plan_sha256`: the complete Manifest `backup_restore` object, including `restore_plan_id` and every other defined member.

For each digest:

`SHA-256(UTF8(prefix) || RFC8785_JCS(input))`

No wrapper object, envelope, projection, field exclusion, reordering, or normalization is permitted. Array order remains semantically significant. The existing three artifact-envelope digest prefixes, digest scope, and self-integrity exclusion remain unchanged.

### 2.2 Binding rules

- `operation_ids[]` must equal the operation IDs extracted from the Manifest operation array in the same order.
- `postcondition_ids[]` must equal the IDs extracted from the Manifest postcondition array in the same order.
- Authorization digest fields must equal recomputation from the exact source objects above.
- Any addition, deletion, mutation, or reordering changes the digest and invalidates the binding.
- These digests prove structural binding only. They do not prove that operations are safe, approved, authorized, or executable.

### 2.3 Vector package required after approval

Produce three positive independent vectors (one per digest domain). Each vector must contain:

1. Exact logical input represented without loss.
2. Exact JCS UTF-8 canonical bytes, preferably both readable UTF-8 and lowercase hex.
3. Exact prefix bytes in UTF-8 and hex, visibly showing terminal `0a`.
4. Expected lowercase SHA-256.
5. Generator name/version and reproducible invocation for implementation A.
6. Independent reproduction by a second conforming JCS implementation, including canonical-byte equality and digest equality.

Negative vectors must cover at least:

- changed operation content;
- operation order change;
- added/removed operation;
- changed postcondition content/order;
- changed restore-plan member;
- wrong/missing prefix or missing terminal LF;
- stale digest and cross-Manifest binding.

Do not fabricate expected digests in documentation. Generate them only after the input-shape decision is approved and both independent implementations are available.

### 2.4 Owner decision

**Recommendation:** APPROVE the three prefixes and the exact full-object/full-array inputs above without modification.

If any prefix byte or input shape is changed, assign a new composite-digest profile version and regenerate all vectors. Do not silently revise V1.

## 3. G9 decision — deterministic validator resource profile

### 3.1 Design principles

- Limits are constants in an immutable validator profile; artifact content and caller input cannot raise or disable them.
- Apply both per-artifact limits and an aggregate limit across the complete validation bundle.
- Count semantics must be explicit and tested at limit−1, limit, and limit+1.
- Resource exhaustion must fail closed and must never produce overall VALID.
- The deterministic core must not read wall-clock time, process environment, filesystem, or external services.
- A deployment supervisor may impose a wall-clock/process limit outside the core. If it terminates validation, the caller receives an execution-interrupted outcome, never a fabricated ARTIFACT_INVALID or VALID result.

### 3.2 Proposed initial profile values — owner approval required

The following values are engineering recommendations for a first bounded implementation, not values mandated by DB-DES-035/036/038/039 and not approved policy.

| Dimension | Proposed V1 value | Exact measurement |
|---|---:|---|
| Maximum input bytes per artifact | 16 MiB | Raw byte length before UTF-8 decoding |
| Maximum aggregate input bytes | 32 MiB | Sum of all supplied artifact byte payloads |
| Maximum canonical output bytes per artifact | 20 MiB | UTF-8 byte length emitted by the approved JCS implementation |
| Maximum JSON nesting depth | 64 | Root JSON value has depth 1; each child container/value increments one level |
| Maximum total JSON value nodes per artifact | 250,000 | Count every object, array, string, integer, boolean, and null exactly once |
| Maximum aggregate JSON value nodes | 500,000 | Sum across all supplied artifacts |
| Maximum array items per array | 100,000 | Number of direct elements in one array |
| Maximum aggregate array items per artifact | 200,000 | Sum of direct array elements across all arrays |
| Maximum object members per object | 100,000 | Number of direct key/value pairs in one object |
| Maximum aggregate object members per artifact | 200,000 | Sum of direct object members across all objects |
| Maximum UTF-8 bytes per string | 1 MiB | Decoded string re-encoded as UTF-8; object keys count as strings |
| Numeric values | Safe integer only | Existing source rule; reject floats/exponent forms and values outside the safe integer range |

All MiB values mean 1,048,576 bytes. Limits are inclusive: a value exactly at the maximum is accepted by that limit; maximum+1 is rejected.

### 3.3 CPU and execution-time policy

**Recommendation:** do not place a wall-clock timeout inside the deterministic validator core.

Instead:

1. The core enforces the structural work envelope in §3.2 and performs no clock reads.
2. The hosting process/service may impose a configurable hard execution deadline and memory ceiling outside the core.
3. The supervisor deadline is deployment configuration, not a V1 artifact field and not part of the deterministic validation result.
4. Supervisor termination must be distinguishable from completed validation; no partial output may be promoted to VALID.
5. Record the configured supervisor policy and observed termination reason in operational telemetry outside the signed artifact payload.

The proposed structural limits bound parser/canonicalizer input size, depth, and collection cardinality. If the owner requires a deterministic CPU work-unit counter in addition, its exact algorithm, counting points, and profile version must be specified before implementation; do not invent a counter whose value depends on parser internals or platform timing.

### 3.4 Stable diagnostic IDs proposed

| Check ID | Trigger |
|---|---|
| `LIMIT_ARTIFACT_BYTES` | One artifact exceeds raw byte limit |
| `LIMIT_BUNDLE_BYTES` | Aggregate input bytes exceed bundle limit |
| `LIMIT_CANONICAL_BYTES` | Canonical UTF-8 output exceeds per-artifact limit |
| `LIMIT_JSON_DEPTH` | Nesting depth exceeds maximum |
| `LIMIT_JSON_NODES` | Total JSON value nodes exceed per-artifact or aggregate maximum |
| `LIMIT_ARRAY_ITEMS` | One array exceeds direct-item maximum |
| `LIMIT_ARRAY_ITEMS_TOTAL` | Aggregate array items exceed per-artifact maximum |
| `LIMIT_OBJECT_MEMBERS` | One object exceeds direct-member maximum |
| `LIMIT_OBJECT_MEMBERS_TOTAL` | Aggregate object members exceed per-artifact maximum |
| `LIMIT_STRING_BYTES` | One decoded string/key exceeds UTF-8 byte maximum |
| `EXECUTION_GUARD_TERMINATED` | External supervisor terminates execution; not a core validation result |

A diagnostic must identify the check and artifact index/type only when safely known. Never include full payloads, secrets, or unbounded attacker-controlled strings.

### 3.5 Owner decisions

- Approve or revise each numeric value in §3.2.
- Approve the root-depth and node-count conventions.
- Approve per-artifact plus aggregate limits.
- Approve external supervisor guard as the CPU/time safety mechanism, or require a deterministic work-unit algorithm as an additional core limit.
- Approve stable diagnostic IDs and the rule that resource exhaustion cannot return VALID.

## 4. Schema closure — current proposal reconciliation

DB-DES-039 Amendments 1–2 materially elaborate the original schema, and Amendments 3–9 add registry/gate evidence. The following reconciliation should be used before declaring the Milestone A schema frozen.

| Area | Current source | Milestone A structural treatment | Remaining external dependency |
|---|---|---|---|
| Common envelope / producer / integrity | DB-DES-039 §2 | Closed-world typed validation; digest per DB-DES-035 | Approved JCS vectors |
| Manifest object taxonomy and typed values | DB-DES-039 Amendment 2 §§14.1–14.5 | Validate exact structure; no module load or SQL execution | G1 lineage values, G3 module trust, G4 parser semantics, G10 capabilities |
| Data invariants | Amendment 2 §14.6 | Validate reference shape only; reject unsupported registry references | G2 executable query registry and read-only proof |
| Report object/data results | Amendment 2 §14.7 | Closed-world result shape and exact cross-reference checks | G2/G3/G4/G5/G10 evidence for semantic result production |
| History raw/parsed rows | Amendment 2 §14.8 | Preserve raw row order/duplicates; validate typed representation | G1 lineage evidence and actual snapshot observation |
| Raw capture / backup set | Amendment 2 §14.9 | Validate descriptors and digests structurally when supplied | G5 method/consistency registry; G10 runtime profile |
| Cross-artifact bindings | Amendment 2 §14.10 and DB-DES-039 §5.5 | Structural binding only after G8 approval and vectors | G8 |
| Authorization fields | DB-DES-039 §§5–6 | Structural parsing/digest only; no authenticated/authorized outcome | G6 trust and G7 trusted time/expiry |
| Validator bounds | DB-DES-038 §4; DB-DES-039 §9 | Apply immutable profile and boundary tests | G9 approval and test evidence |

### 4.1 Explicit schema reconciliation checks

Before schema freeze, verify and document each of the following:

1. Amendment 2 overrides earlier incompatible definitions, including object taxonomy, typed constraint details, variance typing, report result schemas, history raw/parsed representation, raw-capture descriptor, backup-set digest, and Authorization binding semantics.
2. The Manifest `backup_restore` object contains the exact required `restore_plan_id` referenced by Authorization.
3. Authorization backup binding uses `backup_set_id` and `backup_set_manifest_sha256`, not the ambiguous former `backup_sha256`.
4. `artifact_sha256`, `manifest_sha256`, and `report_sha256` consistently mean the envelope `integrity.digest`, not raw file bytes or pretty-printed file hashes.
5. `expires_at_utc` and §5.6 remain a proposal until G7 is approved. Milestone A may parse the exact field if the schema is accepted, but it must not claim trusted expiry or final authorization.
6. `UNSUPPORTED_SCHEMA_COMPONENT` must never be silently mapped to full VALID. The exact overall result behavior must remain consistent with DB-DES-038 and DB-DES-039 §8.
7. No set-like sorting may be applied beyond the exact arrays and sort keys in DB-DES-039 §7.
8. Raw SQL and raw capture remain evidence, not executable input; no SQL, module, path, command, or expression is evaluated by Milestone A.

### 4.2 Registry absence is not a JSON-schema gap

The absence of G1–G7/G10 registries does not justify inventing placeholder registry entries. Where Milestone A can validate structure independently, it may do so; it must not claim semantic support for an unknown lineage, query, module, parser, backup method, identity scheme, clock policy, or SQLite capability profile.

If a complete artifact requires a registry-dependent semantic assertion that is unavailable, return the documented unsupported/incomplete outcome and do not claim full V1 support. Empty `data_invariants` is not evidence that business invariants passed.

## 5. Approval checklist and downstream evidence

### 5.1 Owner approval record

The owner decision must explicitly record:

- G8: exact three prefixes, terminal LF byte, exact JCS input shapes, order preservation, and versioning rule.
- G9: all numeric values, count conventions, per-artifact/aggregate behavior, diagnostic IDs, and CPU/external-guard model.
- Schema: acceptance of DB-DES-039 Amendment 2 as the structural precedence source, with §4.1 reconciliation completed.
- Authorization: explicit acknowledgement that Milestone A validates structure only; G6/G7 remain independent and no execution authority is created.

Approval must be recorded as an owner decision in the authoritative design/master record. This packet itself is not that approval.

### 5.2 Required technical evidence after approval

1. Three envelope JCS vectors (Manifest, Report, Authorization), independently cross-checked.
2. Three composite G8 vectors, independently cross-checked.
3. Positive/negative G8 mutation and order vectors.
4. G9 boundary vectors for every accepted limit at maximum−1, maximum, and maximum+1 where meaningful.
5. Tests proving artifact content cannot change resource limits.
6. Aggregate bundle exhaustion tests.
7. Tests proving unsupported schema/registry components cannot return full VALID.
8. A schema reconciliation report with exact source section references and no unresolved contradictory field definitions.

### 5.3 Proposed work package after approval

Only after explicit approval should a separately registered implementation task be created for Milestone A. It should include, as one coherent package:

- closed-world schema definitions for all three artifacts;
- strict UTF-8/JSON parser and duplicate-key rejection;
- one approved JCS implementation and envelope/composite digest verification;
- immutable versioned resource profile;
- cross-artifact structural binding;
- V01–V14 traceability plus all applicable negative and boundary cases;
- implementation note and user-run test command.

No SQLite, filesystem discovery, backup access, clock read, network, migration, ORM, database write, Runner, or Recovery dispatch is part of that task.

## 6. Decision status

| Item | Recommendation | Current status |
|---|---|---|
| G8 prefixes and exact inputs | Approve DB-DES-039 §5.5 verbatim | OWNER DECISION REQUIRED |
| G8 independent vectors | Generate after input approval using two conforming implementations | NOT GENERATED |
| G9 structural limits | Adopt proposed profile §3.2 or owner-revised values | OWNER DECISION REQUIRED |
| G9 CPU/time model | Deterministic core bounds + external supervisor guard | OWNER DECISION REQUIRED |
| Schema precedence | Accept Amendment 2 and complete §4.1 reconciliation | NOT FROZEN |
| Milestone A implementation | Register only after approval | NOT AUTHORIZED |
| Phase B / Recovery | Remain independently gated | NOT AUTHORIZED |

## 7. Safety and change record

- This is a decision packet and technical recommendation only.
- No decision is represented as owner-approved.
- No source code, JSON Schema, validator, canonicalizer, profile, test, fixture, migration, ORM, database, history, or data was changed.
- No tests, scripts, commands, application launches, SQLite connections, or database operations were run.
- No operational database was opened or inspected.
- G1–G10 statuses and Database Dashboard are unchanged.
- Stage 7, `reply.md`, and `zErrors.md` were not changed.

## 8. References

- DB-DES-035 — Recovery Artifact Serialization and Schema V1.
- DB-DES-038 — Milestone A Recovery Artifact Validator Implementation Contract, especially §§3–10 and Amendment 1.
- DB-DES-039 — Recovery Artifact V1 Schema Supplement, especially §§2–10, Amendments 1–2, §14.11, and Amendments 3–9.
- DB-DES-045 — Composite Digest Domains and Resource Limits Evidence Review.
- DB-DES-047 — Recovery Gates G1–G10 Consolidated Readiness Review.


## 9. Recorded technical decision — 2026-12-11

The project owner stated in the active project conversation: **“تصمیم های فنی به عهده خودت است”** (technical decisions are delegated to the assistant). G8 and G9 are technical contract decisions. Acting under that explicit delegation, the technical authority adopts the recommendations in this packet without modification. This is recorded as a delegated technical decision, not misrepresented as a direct owner-authored approval.

### G8 — adopted V1 composite digest contract

- Adopt the three exact UTF-8 prefixes in §2.1, each with exactly one terminal LF byte:
  - `ANALYZER-RECOVERY-OPERATIONS-V1\n`
  - `ANALYZER-RECOVERY-POSTCONDITIONS-V1\n`
  - `ANALYZER-RECOVERY-RESTORE-PLAN-V1\n`
- Adopt the exact complete ordered source values in §2.1: Manifest `recovery_scope.operations`, Manifest `postconditions`, and the complete Manifest `backup_restore` object.
- Apply RFC 8785 JCS to each exact source value; no wrapper, projection, omission, normalization, or reordering.
- Preserve all DB-DES-035 envelope digest rules unchanged.
- G8 contract decision is recorded; independent positive and negative vectors remain required implementation evidence and are not claimed complete.

### G9 — adopted V1 resource profile

Adopt every proposed value and measurement convention in §3.2 unchanged:
- 16 MiB per-artifact raw input; 32 MiB aggregate raw input.
- 20 MiB per-artifact canonical output.
- JSON depth 64 (root depth 1).
- 250,000 JSON value nodes per artifact; 500,000 aggregate.
- 100,000 direct items per array; 200,000 aggregate array items per artifact.
- 100,000 direct members per object; 200,000 aggregate object members per artifact.
- 1 MiB maximum UTF-8 bytes per decoded string/key.
- Safe integers only; reject floating point/exponent forms and values outside the safe integer range.
- MiB = 1,048,576 bytes; limits inclusive; enforce per-artifact and aggregate bounds.
- Adopt all stable diagnostic IDs in §3.4.
- Keep the deterministic core free of wall-clock, process environment, filesystem, and external-service reads. Use an external supervisor deadline and memory ceiling; interruption is an execution-interrupted outcome, never VALID or fabricated ARTIFACT_INVALID.

### Schema and scope decision

- Accept DB-DES-039 Amendment 2 as structural precedence. The eight reconciliation checks in §4.1 were technically completed in DB-DES-049 / Master Packet §9.199; this closes the reconciliation work item, not every external semantic gate.
- Milestone A is limited to Artifact-only syntax, closed-world structure, canonical envelope/composite digest verification, and explicitly specified structural cross-artifact references.
- No SQLite access, snapshot/backup inspection, filesystem discovery, SQL execution, module loading, clock/trusted-time decision, approver authentication, ORM, migration, database write, Runner, operation dispatch, Phase B, or Recovery is authorized.
- G1–G7 and G10 remain independent and unchanged. In particular, G6/G7 authorization trust/expiry are not inferred from structural validation.

### Implementation authorization

This decision authorizes creation and execution of the separately registered **Task 038 / DB-IMPL-002**, restricted to the Artifact-only validator contract above and synthetic fixtures. It does not authorize Phase B, Operational Recovery, or any operation against a user database or backup.

