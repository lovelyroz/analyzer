# DB-DES-045 — Composite Digest Domains and Validator Resource Limits: Evidence Review V1

**Date:** 2026-12-10  
**Scope:** DB-DES-039 Decision Gates G8 and G9  
**Review type:** Consolidated source-contract and evidence review  
**Status:** G8 BLOCKED; G9 BLOCKED  
**Authority:** Evidence review only. This document does not approve a digest extension, test vectors, validator profile, or implementation policy.

## 1. Executive result

G8 and G9 were reviewed together because both are prerequisites to a deterministic, bounded Milestone A artifact validator. They remain independent decision gates.

- **G8 — BLOCKED:** DB-DES-039 §5.5 proposes three composite digest inputs and three domain prefixes, but DB-DES-035 §3.3 defines only the three artifact-envelope prefixes. DB-DES-039 §14.11 explicitly requires owner approval of the composite prefixes and exact JCS inputs. The required independent canonical-byte/digest vectors do not exist in the reviewed sources.
- **G9 — BLOCKED:** DB-DES-038 §4 requires documented limits in a versioned validator profile and boundary tests. DB-DES-039 §9 says source artifacts do not define numeric byte-size, nesting-depth, item-count, or CPU limits. No approved profile, numeric bounds, deterministic CPU-budget semantics, or boundary vectors were found.

No prefix, digest vector, resource bound, parser profile, or validator implementation is approved by this review. No source requirement is silently promoted into an owner-approved numeric policy.

## 2. Source evidence reviewed

1. DB-DES-035 §3.2–§3.3: RFC 8785/JCS-based canonical JSON; array order is preserved unless a source-defined set-like sorting rule applies; SHA-256 domain separation is specified for the three artifact types; digest formula is `SHA256(UTF8(domain_prefix) || canonical_payload_bytes)`; top-level `integrity` is excluded from an artifact's own digest.
2. DB-DES-038 §4, §6, §9 and §14.5: deterministic parsing; explicit documented size/depth/item-count limits; versioned validator-profile constants; limits must not be caller-overridable by artifact content; boundary tests required; source documents do not set numeric values.
3. DB-DES-038 §14.6: complete source-contract closure requires independent JCS vectors for all three artifact types and explicit binding/digest semantics.
4. DB-DES-039 §5.5: proposed operation, postcondition and restore-plan composite digests.
5. DB-DES-039 §9: three independent JCS conformance vectors are required; byte size, nesting depth, array counts and CPU limits are not specified by source schema.
6. DB-DES-039 §14.11: G8 requires approval of the three composite prefixes and exact JCS input; G9 requires byte/depth/item/CPU limits as a versioned validator policy.
7. DB-DES-039 §14.12 and Amendments 1–7: the schema supplement remains a proposal; unresolved gates are not closed by structural elaboration alone.

## 3. G8 — Composite digest domains

### 3.1 What is explicitly specified

DB-DES-039 §5.5 proposes the following semantic inputs:

| Digest | Proposed input | Ordering |
|---|---|---|
| `operation_set_sha256` | Full operation step objects from Manifest | Original ordered sequence |
| `postcondition_set_sha256` | Full postcondition objects from Manifest | Original ordered sequence |
| `restore_plan_sha256` | Complete `backup_restore` object from Manifest | Object canonicalized under JCS |

The same section proposes these literal domain prefixes, each ending with one LF byte:

- `ANALYZER-RECOVERY-OPERATIONS-V1\n`
- `ANALYZER-RECOVERY-POSTCONDITIONS-V1\n`
- `ANALYZER-RECOVERY-RESTORE-PLAN-V1\n`

The proposed operation and postcondition ID arrays preserve the corresponding Manifest order. These digests are structural bindings only; they do not establish that an operation is safe or that a restore plan is correct.

### 3.2 What remains unapproved or unproven

- DB-DES-035 §3.3 defines domain prefixes for Manifest, Preflight Report and Authorization envelopes; it does **not** define the three composite prefixes above.
- DB-DES-039 §14.11 labels the composite prefixes and exact JCS input as a decision gate requiring approval.
- No independently cross-checked test vectors were found containing the exact input object/array, canonical UTF-8 bytes, prefix bytes and expected SHA-256.
- The reviewed sources do not provide a reproducible independent vector-generation record proving that two independent JCS implementations produce the same bytes and digest for each composite domain.
- The distinction between the full ordered array/object described in §5.5 and any wrapper/envelope representation must be locked by the approved vectors. No wrapper or alternate projection may be inferred.
- Existing envelope digest rules must remain unchanged. Composite digest prefixes must not be substituted for artifact-envelope prefixes.

### 3.3 G8 closure evidence required

1. Explicit owner approval of all three exact prefixes, including the terminal LF byte.
2. Explicit approval that the JCS input is exactly the complete ordered operation array, complete ordered postcondition array, and complete `backup_restore` object, respectively, with no wrapper, projection, omitted member or sorting beyond source-defined semantics.
3. Three independent vectors, one per composite domain, each recording:
   - exact logical input;
   - exact JCS UTF-8 canonical bytes (or a lossless hex representation);
   - exact prefix bytes;
   - expected lowercase SHA-256;
   - independent cross-check evidence from a second conforming implementation.
4. Positive and negative binding vectors covering order change, item addition/removal, content mutation, wrong prefix and stale digest.
5. A versioning rule for any future prefix, input-shape or canonicalization change.

**G8 status: BLOCKED — composite domain approval and independent canonical-byte/digest vectors missing.**

## 4. G9 — Validator resource limits

### 4.1 Requirements already present

- Limits belong to a versioned validator implementation profile, not to artifact-supplied fields.
- Artifact content cannot raise, disable or override limits.
- Every limit needs explicit boundary tests.
- Parsing and validation must remain deterministic and side-effect-free.
- Full payloads and secrets must not be emitted in exceptions or logs.

### 4.2 Missing policy dimensions

The sources identify these dimensions but do not assign approved values or complete measurement semantics:

| Dimension | Required policy decision |
|---|---|
| Input bytes | Maximum accepted bytes per artifact and whether limits apply per artifact or to the aggregate input bundle |
| Nesting depth | Exact depth-counting convention and maximum |
| Item count | Whether count covers JSON values, object members, array elements, or a defined aggregate; exact maximum |
| CPU/resource budget | Deterministic work-budget definition or an explicitly scoped external execution-time guard; what is measured and what failure code is returned |
| Aggregate handling | Whether multiple artifacts share one aggregate budget in addition to per-artifact limits |
| Failure behavior | Stable check ID/diagnostic for each exceeded limit; no partial result mislabeled VALID |
| Profile lifecycle | Immutable profile ID/version, supported schema compatibility, and change/versioning rules |

String length, numeric token length, and aggregate object-member count should be explicitly considered in the policy decision. This review does not add them as mandatory schema constraints without owner approval.

A wall-clock timeout inside the deterministic core would introduce a time dependency inconsistent with DB-DES-038 §3. Any CPU policy must therefore state whether it is a deterministic work counter in the core or a separately enforced outer execution guard. The reviewed documents do not choose between these models.

### 4.3 G9 closure evidence required

1. Owner-approved, versioned validator profile with exact numeric limits and measurement semantics for every selected dimension.
2. Explicit per-artifact and aggregate-budget behavior.
3. Stable diagnostic/check IDs and fail-closed behavior for each exceeded bound.
4. Boundary vectors at limit−1, limit, and limit+1 where meaningful, including deeply nested and broad JSON structures.
5. Tests proving artifact-supplied values cannot change the profile or bypass limits.
6. Tests for multiple-artifact aggregate exhaustion, if aggregate budgeting is approved.
7. Evidence that the selected CPU/resource mechanism preserves the deterministic core contract.
8. Profile version compatibility and change-control rules.

**G9 status: BLOCKED — approved numeric resource policy, measurement semantics and boundary evidence missing.**

## 5. Independence and sequencing

- G8 and G9 are independent. Approval of digest prefixes does not approve resource limits, and a validator profile does not approve digest semantics.
- G8 can be closed only with exact approved composite domains and independent vectors.
- G9 can be closed only with an approved versioned policy and boundary evidence.
- Neither gate authorizes database access, SQLite inspection, Recovery execution, or any later Milestone.
- A validator must not report full structural validity for an artifact whose required digest or resource-limit check is unsupported or unverified.

## 6. Change boundary

This review changed no code, JSON Schema, test, fixture, validator, canonicalizer, profile, migration, ORM, database schema, history, data, or operational database. No tests, scripts, application, lint, benchmark, or command were run. No Git operation was run. Stage 7, `reply.md`, and `zErrors.md` were not changed.

## 7. Closure checklist

| Gate | Status | Missing evidence |
|---|---|---|
| G8 | BLOCKED | Owner approval of three composite prefixes and exact JCS input; three independent vectors and mutation/order negative vectors |
| G9 | BLOCKED | Owner-approved versioned numeric limits, measurement semantics, deterministic CPU policy, stable diagnostics and boundary tests |

This document is an evidence review and closure checklist only. It is not an implementation approval or a source of numeric policy values.
