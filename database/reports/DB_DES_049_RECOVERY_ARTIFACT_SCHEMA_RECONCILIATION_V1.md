# DB-DES-049 — Recovery Artifact V1 Schema Reconciliation

**Date:** 2026-12-10  
**Status:** TECHNICAL RECONCILIATION COMPLETE — OWNER APPROVAL AND INDEPENDENT GATES REMAIN OPEN  
**Authority:** Reconciliation evidence only. This report does not approve the schema, authorize implementation, close G1–G10, or authorize Recovery.  
**Scope:** Complete the field/structure reconciliation checklist in DB-DES-048 §4.1 against DB-DES-035, DB-DES-038 (including Amendment 1), and DB-DES-039 Amendment 2 and subsequent gate amendments.

---

## 1. Executive result

The eight checks in DB-DES-048 §4.1 have been reconciled against the current source documents. **No unresolved contradictory field definition was found inside the current proposed V1 structure after applying DB-DES-039 Amendment 2 as the later schema supplement.** The earlier DB-DES-038 Amendment 1 blockers are resolved at the design-definition level where Amendment 2 now supplies exact structures.

This is not schema approval or freeze:

- DB-DES-039 remains DESIGN ONLY and requires explicit owner approval.
- G1–G10 remain independent gates; no registry or runtime capability is created by schema text.
- G8 composite digest prefixes/input shapes and G9 numeric resource limits remain owner decisions.
- G7 expiry semantics remain a proposal and cannot be treated as trusted-time policy.
- Milestone A remains NOT AUTHORIZED until owner approval and a separately registered implementation task.

**Disposition:** DB-DES-048 §4.1 technical reconciliation checklist — COMPLETE; schema — READY FOR OWNER REVIEW, NOT FROZEN.

## 2. Source precedence and interpretation

The following precedence is necessary to read the documents without reviving superseded gaps:

1. **DB-DES-035** remains the base V1 serialization contract: common envelope concepts, artifact types, RFC 8785/JCS, envelope digest scope/prefixes, baseline payload concepts, and the requirement that Authorization bind to exact artifacts/scope.
2. **DB-DES-038** governs the Milestone A implementation boundary: caller-supplied in-memory bytes/text, deterministic side-effect-free validation, no filesystem/SQLite/network/clock/operation execution, strict parsing, and only VALID / ARTIFACT_INVALID overall results. Its Amendment 1 explicitly required a separately approved supplement to close nested schema gaps.
3. **DB-DES-039 Amendment 2 (§14)** is the later detailed structural supplement. It explicitly says it takes precedence over earlier sections and Amendment 1 for the structures it completes. It defines typed JSON values, SQLite object taxonomy, constraints, variance, report results, history raw/parsed rows, raw capture, backup-set structure, and updated cross-artifact bindings.
4. **DB-DES-039 Amendments 3–10** add independent evidence/decision-gate findings. They do not override the structural definitions in Amendment 2 and do not create runtime registries.
5. **DB-DES-048** is a decision packet containing recommendations only. Its proposals are not owner-approved policy.

A later evidence amendment that records a gate as BLOCKED does not erase the schema shape; it means semantic use of that shape remains unsupported until the corresponding registry, capability, evidence, or owner decision exists.

## 3. DB-DES-048 §4.1 checklist — exact outcomes

| # | Reconciliation item | Final structural source / resolution | Remaining limitation |
|---|---|---|---|
| 1 | Amendment 2 precedence for taxonomy, constraints, variance, report results, history, raw capture, backup set, Authorization | **Resolved.** DB-DES-039 §14.1–§14.10 supersedes earlier conflicting/incomplete descriptions for these structures. | DB-DES-039 still requires owner approval; G1–G7/G10 semantics remain separate. |
| 2 | backup_restore.restore_plan_id | **Resolved.** Required member of the full Manifest backup_restore object under DB-DES-039 §14.10; included in the complete restore-plan digest input proposal in §5.5. | Composite digest remains G8 pending approval and vectors. |
| 3 | Authorization backup binding | **Resolved.** Use backup_set_id and backup_set_manifest_sha256, binding to the Report snapshot backup set defined in §14.9. The former ambiguous backup_sha256 binding is superseded and must not be emitted as the Authorization binding. | G5 consistency/method evidence and G10 capability evidence remain missing. |
| 4 | Meaning of artifact_sha256, manifest_sha256, report_sha256 | **Resolved.** These names refer to the corresponding envelope integrity.digest, not pretty-printed file bytes, raw file bytes, or an independent payload hash (§14.10.1). | Envelope digest still requires the DB-DES-035 domain prefix and complete-envelope-without-top-level-integrity JCS rule. |
| 5 | expires_at_utc and §5.6 | **Structurally defined as a proposal:** required, non-null RFC 3339 UTC Z field in Authorization (§5.1); §5.6 proposes now_utc < expires_at_utc and approved_at_utc < expires_at_utc, with explicit reference instant only. | G7 is BLOCKED. Do not implement trusted expiry, assert final authorization, or treat the proposed expiry rule as approved policy until owner approval and trusted-time evidence. |
| 6 | UNSUPPORTED_SCHEMA_COMPONENT and overall result | **Resolved for Milestone A.** Keep UNSUPPORTED_SCHEMA_COMPONENT as a per-check diagnostic; overall result remains ARTIFACT_INVALID when a required component cannot be validated. No third overall status and no partial result may be promoted to VALID (§8 and §14.12). | A structurally valid Authorization is still unauthenticated and non-authorizing. |
| 7 | Set-like sorting and array order | **Resolved.** Apply only the explicit set-like sort keys in DB-DES-039 §7. Preserve all other semantic array order. For history, preserve raw query-result order and either use the defined deterministic query ordering or explicitly record ordering_deterministic=false (§14.8); never sort/deduplicate after capture. | Parser/query/runtime semantics still depend on G1–G5/G10. |
| 8 | Raw SQL and raw capture | **Resolved.** Raw SQL/capture is evidence data, never executable input. raw_capture is the typed descriptor in §14.9, not raw SQLite file bytes. No SQL, module, path, shell command, or expression is executed by Milestone A. | G4 parser profiles, G3 module trust, G5 capture/backup method registry and G10 capability profile remain blocked. |

## 4. Consolidated V1 structural contract

### 4.1 Common envelope

DB-DES-039 §2.1–§2.4 supplies the closed-world seven-key envelope:

- artifact_type
- schema_version
- artifact_id
- created_at_utc
- producer
- payload
- integrity

The exact producer and integrity member names/types are defined in §§2.2–2.3. Envelope digest scope remains the complete envelope excluding only the top-level integrity member, prefixed by the artifact-specific DB-DES-035 §3.3 domain prefix. The envelope prefix and digest rule are not replaced by G8 composite digests.

### 4.2 Manifest

The structural source is DB-DES-039 §§3.1–3.9 as completed by Amendment 2 §§14.1–14.10. Important exact rules:

- Typed values are null, boolean, safe integer, string, array, or object; floating-point/exponent notation and duplicate keys are forbidden.
- SQLite inventory types are table, index, trigger, view, sequence, virtual_table, and shadow_table.
- Table constraints, index terms, trigger/view raw SQL, variance entries and field paths have typed contracts; ordered terms are not re-sorted.
- data_invariants[] references versioned query IDs/statements, not free SQL. Until G2 registry entries exist, no placeholder queries may be introduced and the array must not be interpreted as passed invariants.
- recovery_scope.operations[] and postcondition arrays retain declared order.
- backup_restore includes required immutable restore_plan_id.
- Raw capture is a typed JSON evidence descriptor; it is not a copy of the SQLite database file.

### 4.3 Preflight Report

The structural source is DB-DES-039 §§4.1–4.9 and Amendment 2 §§14.7–14.9:

- Snapshot includes its own identity and MAIN_DB before/after hashes.
- Snapshot backup-set identity is separately represented by backup_set_id, members and set_manifest_sha256; MAIN_DB before/after hashes are not substitutes for the set digest.
- Report inventory, fingerprint, object results, invariant results, integrity rows, limitations, recommendation and Authorization reference have explicit shapes.
- History has separate raw_rows[] and parsed_rows[]; duplicates and malformed values remain represented in raw rows and are never silently removed.
- EXACT_MATCH is prohibited when capture/fingerprint is incomplete or required checks are unsupported/not run.

### 4.4 Authorization

The structural source is DB-DES-039 §§5.1–5.6 and Amendment 2 §14.10:

- expires_at_utc is required by the current proposal, but G7 approval/trusted-time semantics remain blocked.
- Snapshot binding uses backup-set identity and set-manifest digest, not legacy backup_sha256.
- Manifest/Report hashes refer to envelope integrity.digest.
- Authorization contains exact Manifest/Report/snapshot, operation, postcondition and restore-plan bindings.
- The three composite digest domains remain G8 proposals, not hard-coded approved V1 rules.
- Parsing, structural binding and digest checks do not authenticate identity or grant authority to execute.

## 5. Remaining gate dependencies — not schema gaps

| Gate | Structural fields now defined? | What remains unavailable |
|---|---|---|
| G1 Lineage | Yes, lineage field and evidence references are represented. | Approved lineage registry and required historical prefix evidence. |
| G2 Data invariants | Yes, typed query references and result structure. | Immutable query registry, parameter/result schemas and read-only proof. |
| G3 Virtual modules | Yes, module identity/trust-reference structure. | Trusted module implementation identity and safe-read profile. |
| G4 Canonical parser | Yes, typed object/constraint/DDL representation. | Versioned parser profile, grammar coverage and independent evidence. |
| G5 Backup/WAL | Yes, backup-set members and evidence references. | Approved backup method, WAL/SHM role policy, consistency and restore evidence. |
| G6 Authorization trust | Yes, identity/evidence reference structure. | Trusted issuer, identity/signature profile, revocation and key lifecycle. |
| G7 Expiry/trusted time | Proposed field and semantics exist. | Owner approval, clock authority, skew/grace and trusted-time evidence. |
| G8 Composite digest | Exact proposal exists in DB-DES-039 §5.5. | Owner approval and independent positive/negative vectors. |
| G9 Resource limits | Policy dimensions and diagnostics are proposed. | Owner-approved versioned numeric limits, measurement conventions and boundary evidence. |
| G10 SQLite support | Required capability-related fields are represented. | Approved support range, capability profile and current runtime/build provenance. |

The absence of these registries is not a reason to add placeholder entries. Structural validation may establish that a reference is well-formed; it cannot establish that the referenced semantic capability is supported.

## 6. Implementation boundary after reconciliation

If and when the owner approves DB-DES-039 and the applicable G8/G9 decisions, a Milestone A implementation may:

- parse caller-supplied bytes/text;
- validate strict UTF-8/JSON, duplicate keys, integer policy and closed-world structure;
- verify the three envelope digests using the unchanged DB-DES-035 rule;
- verify only approved and fully specified composite bindings;
- return VALID only when every required structural component is supported and verified; otherwise return ARTIFACT_INVALID with stable per-check diagnostics.

It still may not connect to SQLite, inspect a path, read a clock, execute SQL, load modules, inspect backups, authenticate an approver, or dispatch Recovery.

## 7. Decision and status

- DB-DES-048 §4.1 reconciliation: **COMPLETE as a technical document review**.
- DB-DES-039 schema: **NOT APPROVED / NOT FROZEN**.
- G8: **BLOCKED — owner decision and vectors required**.
- G9: **BLOCKED — owner decision and boundary evidence required**.
- G1–G7 and G10: unchanged and independently gated.
- Milestone A implementation: **NOT AUTHORIZED**.
- Phase B and Operational Recovery: **NOT AUTHORIZED**.

No Task or Gate is closed by this report. Database Dashboard and Task 033 progress remain unchanged.

## 8. Evidence and execution record

Sources directly compared:

- DB-DES-035 — §§2–7, especially §§3.1–3.3, 4.1–4.5, 5.1–5.4, 6–7.
- DB-DES-038 — §§2–11, §13, and Amendment 1 §§14.1–14.6.
- DB-DES-039 — §§2–9, Amendment 1 §13, Amendment 2 §§14.1–14.12, and Amendments 3–10.
- DB-DES-048 — §§4–6.

Changes in this task:

- Created this reconciliation report.
- Appended a summary record to the Database Master Working Packet.
- No source code, executable JSON Schema, validator, canonicalizer, registry, test, fixture, migration, ORM, database, history or data was changed.
- No tests, scripts, local commands, SQLite connections, database operations, application launches, or Git commands were run.
- Stage 7, reply.md, and zErrors.md were not changed.
