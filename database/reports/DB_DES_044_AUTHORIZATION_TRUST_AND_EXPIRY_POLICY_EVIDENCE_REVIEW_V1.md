# DB-DES-044 — Authorization Trust & Expiry Policy: Consolidated Evidence Review

Date: 2026-12-10  
Status: DESIGN EVIDENCE REVIEW — G6 BLOCKED; G7 BLOCKED  
Scope: Recovery Authorization trust, approver identity, issuer/trust root, signature/attestation verification, revocation, expiry and trusted-time policy.  
Sources: DB-DES-034 §3 and §6; DB-DES-035 §6–§7; DB-DES-036 §6, §8.5, §9 and §11; DB-DES-038 §§2–3, 7, 13–14; DB-DES-039 §14.3, §14.11–§14.12.

## 1. Executive disposition

G6 and G7 are separate decision gates but form one authorization-security boundary:

- G6 answers **who issued/approved this exact authorization, under which trust policy, and how can that identity and signature/attestation be verified and revoked?**
- G7 answers **whether the authorization is temporally eligible at a defined decision instant, using which trusted clock, expiry semantics, and bounded skew/grace policy?**

The source documents define the required concepts and fail-closed principles but do not identify a real organizational identity scheme, issuer, trust root, signature/attestation profile, revocation authority, mandatory expiry semantics, clock authority, skew/grace values, or complete Authorization field schema.

Therefore:

- **G6: BLOCKED — TRUSTED ISSUER/IDENTITY, CRYPTOGRAPHIC PROFILE AND REVOCATION EVIDENCE MISSING.**
- **G7: BLOCKED — EXPIRY FIELD SEMANTICS, TRUSTED CLOCK AUTHORITY AND SKEW/GRACE POLICY MISSING.**
- No identity provider, issuer, key, certificate, signature algorithm, attestation format, trust root, revocation source, clock authority, expiry duration, skew window or grace period is selected or allowlisted.
- No Authorization is declared authenticated, approved, unexpired or execution-capable by this review.
- This document is evidence and closure criteria only; it is not implementation authorization.

## 2. Source-contract reconciliation

### 2.1 What the sources actually require

DB-DES-034 distinguishes observation, Manifest matching and owner Authorization; success in the earlier phases does not grant the later phase. It also states that owner approval cannot make technical mismatch or missing evidence valid.

DB-DES-035 §6 requires an independent Authorization artifact containing, at minimum, an approver identity, approval time, exact snapshot/Manifest/Report bindings, ordered operation scope, lineage/recovery target, postconditions, restore plan, an expiry or expiry condition, and an auditable identity/signature method under organizational policy. It explicitly declines to select the authentication or digital-signature infrastructure and warns that a name string is not a valid signature.

DB-DES-036 §6 places Authorization assessment after complete artifact validation and Preflight verification. It requires exact scope binding, rejects expired or scope-mismatched Authorization, prohibits waiver of BLOCKED/INDETERMINATE/MISMATCH or missing evidence, and says approver identity/signature can only be verified by an independent trusted infrastructure. Authorization never executes Recovery.

DB-DES-038 §2 excludes identity verification, cryptographic signature verification, key management and proof of approver authority from Milestone A. §3 requires any time-dependent check to receive an explicit UTC reference instant; core validation must not read the system clock. §7 allows expiry evaluation only when exact field and semantics have been defined by an approved schema supplement. §13 reiterates the authorization boundary.

DB-DES-039 §14.3 separates structural Authorization parsing/digest/reference checks from authenticated identity and final authorization validity. §14.11 lists G6 and G7 as owner/registry decisions; it does not resolve them.

### 2.2 Important non-equivalences

- JSON field approver_identity is a claim, not authenticated identity.
- Artifact digest proves integrity of canonical bytes, not who created or approved them.
- A valid signature proves possession/control of a key under a cryptographic profile; it does not by itself prove the key holder is an authorized organizational approver for this recovery scope.
- A trusted issuer or certificate chain does not by itself prove current authorization if revocation, suspension, role changes or approval-scope changes are not checked.
- approved_at_utc and created_at_utc are claims inside an artifact; neither is a trusted decision clock.
- An explicit UTC instant supplied to a deterministic validator makes the function deterministic; it does not make that instant trustworthy.
- Expiry comparison without clock authority, skew policy and field semantics is not a complete temporal authorization decision.
- A grace period must not silently extend an approval beyond the owner-approved expiry or convert an expired authorization into APPROVE.

## 3. G6 — Authorization Trust

### 3.1 Evidence absent from the reviewed sources

No reviewed source supplies:

1. A real approver identity namespace or immutable subject identifier.
2. An issuer identity and issuer authorization chain.
3. A trust root, trust-store custody model, rotation and compromise response.
4. A selected signature or attestation format and exact canonical bytes covered by the signature.
5. A cryptographic algorithm suite, key types/strength requirements, parameter profile and verification rules.
6. A binding from authenticated subject to organizational role and the exact recovery approval scope.
7. A revocation/suspension source, freshness requirement, failure behavior or offline policy.
8. A trusted-registration/issuance procedure and audit evidence for keys and approver enrollment.
9. A key rollover, expiration, compromise, emergency revocation and historical-verification policy.
10. An independently reproducible positive/negative verification corpus tied to a versioned profile.

The existence of an approver name, an Authorization digest, a repository commit, or a generic owner_attestation evidence kind does not fill these gaps.

### 3.2 Required future trust-profile record

A future approved trust profile should be immutable and versioned, and should identify at least:

- trust_profile_id and version;
- identity scheme and exact subject identifier syntax;
- issuer identifier and issuer provenance;
- trust-root/key/certificate identity and custody/rotation policy;
- signature/attestation format and cryptographic profile;
- exact signed message construction, including Authorization artifact identity/digest and any required scope bindings;
- algorithm/key constraints and verification implementation/version;
- subject-to-role and role-to-scope authorization rules;
- revocation/suspension mechanism, status evidence, freshness and unavailable-source behavior;
- key rollover, compromise, expiry and historical validation rules;
- audit trail and independently verifiable test vectors;
- approving authority, effective date and supersession/revocation history.

This list is a closure checklist, not a new executable schema. Exact fields and semantics must be approved before implementation.

### 3.3 Required trust decision stages

A future verifier must keep these stages distinct:

1. **Artifact integrity:** parse schema and verify canonical digest.
2. **Signature/attestation integrity:** verify signature over the exact profile-defined bytes.
3. **Issuer trust:** build and validate the issuer chain against the approved trust root/profile.
4. **Subject identity:** resolve the signer to a stable identity, not merely a display name.
5. **Authority:** establish that the identity held the required role and approval scope at the relevant time.
6. **Revocation status:** establish that the credential/issuer/authority was not revoked or suspended under the approved temporal rules.
7. **Scope binding:** verify the exact snapshot, Manifest, Report, ordered operations, postconditions and restore plan.
8. **Temporal eligibility:** apply the separate G7 policy.

Passing one stage must not imply passing another. Any unavailable trust evidence must fail closed; no name-based or digest-only fallback is allowed.

### 3.4 G6 closure criteria

G6 may close only when all of the following are evidenced:

- An owner-approved identity and issuer scheme is documented.
- Trust roots and custody/rotation/compromise controls are identified and verifiable.
- A versioned signature/attestation profile defines the exact signed bytes and algorithms.
- The authenticated subject is mapped to an authorized role and exact recovery scope.
- Revocation/suspension policy, source, freshness and unavailable-source behavior are approved.
- Key lifecycle and historical verification rules are defined.
- Verification implementation identity/version and independent positive/negative vectors are available.
- The profile is approved, immutable/versioned and linked to the Authorization schema and verifier build.

**G6: BLOCKED — TRUSTED ISSUER/IDENTITY, CRYPTOGRAPHIC PROFILE AND REVOCATION EVIDENCE MISSING.**

## 4. G7 — Expiry and Trusted-Time Policy

### 4.1 Current contract boundary

The sources use the concepts expiry/expiry condition and reject expired Authorization, but they do not provide a complete machine-implementable expiry contract:

- No exact required field name/type/requiredness is approved for an absolute expiry instant or duration/condition.
- No decision establishes whether expiry is mandatory for every Authorization or whether any exception is allowed.
- No trusted clock authority or time-attestation source is named.
- No allowed clock skew, uncertainty bound, grace interval or boundary inclusivity rule is approved.
- No policy defines behavior when the clock is unavailable, stale, inconsistent or outside its uncertainty bound.
- No complete rule defines how revocation time, key validity, approver-role validity and Authorization expiry interact.
- DB-DES-038 permits an explicit UTC reference instant for deterministic evaluation but explicitly prohibits implicit system-clock access; it does not nominate a trusted clock source.

### 4.2 Time concepts that must remain distinct

| Concept | Meaning | Not interchangeable with |
|---|---|---|
| created_at_utc | Artifact creation claim | trusted time or approval time |
| approved_at_utc | Approval-time claim | verified signer identity or trusted clock |
| not_before | Earliest validity instant, if later approved | artifact creation time |
| expires_at | Absolute expiry instant, if later approved | a duration or grace period |
| decision_time | Trusted instant used for an authorization decision | unverified host wall clock |
| clock_uncertainty | Evidence-bounded uncertainty of decision time | policy grace |
| allowed_skew | Approved tolerance for clock disagreement | automatic authorization extension |
| grace | Explicitly approved exceptional interval, if any | implicit default or silent expiry extension |
| revocation_effective_at | Time at which revocation takes effect under policy | expiry time |

The terms not_before, expires_at, decision_time, clock_uncertainty, allowed_skew and grace are descriptive concepts here, not approved Authorization field names.

### 4.3 Required future expiry-policy decision

Before implementation, the owner must decide and document:

1. Whether expiry is mandatory for every APPROVE_EXACT_SCOPE Authorization.
2. Exact field name, type, UTC representation, requiredness and relationship to approved_at_utc.
3. Whether validity is an absolute interval, an expiry instant, or a separately defined condition; do not infer one from another.
4. Whether a not-before bound is required and how it interacts with expiry.
5. The authoritative clock source and how its identity, synchronization state and uncertainty are evidenced.
6. Maximum acceptable clock uncertainty and any allowed skew.
7. Whether grace exists at all; if yes, its exact scope, bound, owner approval and whether it can ever apply to an already-expired approval.
8. Boundary semantics at exact expiry (inclusive/exclusive) and comparison precision.
9. Behavior on missing, malformed, offset/non-UTC, stale or untrusted time evidence.
10. Interaction with credential validity, issuer validity, approver-role validity and revocation effective time.
11. Historical verification behavior: which time is used to assess authority at signing, and which time is used to assess current revocation/eligibility.
12. Stable result statuses and diagnostics for not-yet-valid, expired, clock-untrusted, time-uncertain and policy-unavailable conditions.

No default duration, grace interval or clock source is inferred in this review.

### 4.4 Deterministic evaluation boundary

The core validator may remain deterministic by accepting an explicit reference instant and explicit clock-evidence object as inputs. The caller is responsible for obtaining that evidence from an approved clock authority.

A future time-policy layer must validate the clock evidence and policy version before passing a decision instant to the core. A bare caller-supplied timestamp is not proof of trusted time. If the clock evidence or uncertainty exceeds approved bounds, the result must be non-authorizing and fail closed.

No core code may call the host clock, network time service, operating system command or environment implicitly. No time-source fallback may silently replace an unavailable approved authority.

### 4.5 G7 closure criteria

G7 may close only when:

- Owner decision establishes mandatory/optional expiry semantics.
- Exact Authorization expiry schema and boundary rules are approved.
- Trusted clock authority and verifiable evidence format are specified.
- Uncertainty/skew policy and explicit grace decision are approved.
- Missing/untrusted/stale clock behavior is fail-closed and has stable diagnostics.
- Interaction with signature, issuer, role validity and revocation is specified.
- Deterministic implementation accepts explicit verified time evidence and does not read the system clock.
- Synthetic tests cover exact boundary, expired, not-yet-valid, skew, uncertainty, unavailable clock, malformed timestamp and revocation/time interactions.
- Policy is immutable/versioned, approved and linked to the schema and verifier build.

**G7: BLOCKED — EXPIRY FIELD SEMANTICS, TRUSTED CLOCK AUTHORITY AND SKEW/GRACE POLICY MISSING.**

## 5. Joint G6/G7 decision and failure model

G6 and G7 must remain separately reportable, but final Authorization eligibility requires both to pass along with all technical and binding gates.

| Condition | Required disposition |
|---|---|
| Digest valid, no trusted signature/issuer evidence | Not authenticated; G6 BLOCKED |
| Signature valid, signer role/scope unproven | Not authorized; G6 BLOCKED |
| Issuer/credential revocation source unavailable | Fail closed; no authorization-valid result |
| Identity/role valid, Authorization scope mismatch | Reject Authorization |
| Expiry schema or semantics undefined | G7 BLOCKED; do not infer expiry |
| Clock source unavailable or untrusted | G7 BLOCKED; do not use host clock fallback |
| Decision instant falls outside approved validity interval | Reject Authorization |
| Within any proposed grace but grace not owner-approved | Reject/fail closed |
| G6 passes but G7 fails, or vice versa | Overall Authorization remains non-authorizing |
| Technical Preflight is BLOCKED/INDETERMINATE/MISMATCH | Authorization cannot waive it |

No single score, majority, owner display name or signature can override a failed technical gate.

## 6. Implementation boundary and prohibited assumptions

Until both Gates are approved:

- Phase A may perform only explicitly defined structural parsing and artifact digest/reference checks.
- Phase A must not claim authenticated identity, valid signature, approver authority, unexpired status or authorization validity.
- No trust store, key registry, issuer allowlist, certificate parser, signature verifier, revocation client or clock integration is authorized by this review.
- No expiry field, expiry duration, clock source, skew or grace value may be invented.
- A timestamp supplied by the caller is only an input value unless the approved clock-evidence policy validates its provenance.
- A structurally valid APPROVE_EXACT_SCOPE artifact remains non-authorizing until G6, G7 and all prerequisite technical/binding gates pass.
- No Recovery Runner, restore, migration, database access or operational action is authorized.

## 7. Decision register

| Gate | Required owner evidence/decision | Required artifact |
|---|---|---|
| G6 | Identity namespace, issuer and trust-root ownership | Approved identity/trust profile |
| G6 | Signature/attestation format and exact signed-byte contract | Versioned cryptographic profile and test vectors |
| G6 | Role/scope mapping and revocation authority/freshness | Authorization and revocation policy |
| G6 | Key lifecycle and historical verification | Key lifecycle/rotation/compromise policy |
| G7 | Mandatory expiry decision and exact schema | Approved Authorization schema supplement |
| G7 | Trusted clock authority and evidence | Clock-source profile |
| G7 | Skew, uncertainty, grace and boundary rules | Versioned expiry/time policy |
| G6 + G7 | Stable diagnostics and integration order | Verifier decision-state contract |

This document does not make any of these decisions on behalf of the owner.

## 8. Final disposition and change boundary

- **G6: BLOCKED — TRUSTED ISSUER/IDENTITY, CRYPTOGRAPHIC PROFILE AND REVOCATION EVIDENCE MISSING.**
- **G7: BLOCKED — EXPIRY FIELD SEMANTICS, TRUSTED CLOCK AUTHORITY AND SKEW/GRACE POLICY MISSING.**
- DB-DES-044 is a consolidated evidence review and closure contract, not an executable trust or time registry.
- No identity scheme, issuer, trust root, signature algorithm, attestation format, revocation service, clock authority, expiry duration, skew window or grace period was selected or approved.
- No code, executable schema, test, fixture, verifier, signature service, clock adapter, Recovery Runner, migration, ORM, schema, history, data or database was changed.
- No tests, scripts, application or commands were run; no operational database was opened or inspected.
- Stage 7, reply.md and zErrors.md remain untouched.
- No task was registered or closed; Database dashboard and weighted progress remain unchanged.

## 9. Approval history

| Version | Date | Change | Approval |
|---|---|---|---|
| 1.0.0-draft | 2026-12-10 | Consolidated G6/G7 Authorization trust and expiry evidence review | Not approved |
