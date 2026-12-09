# DB-DES-038 — Milestone A Implementation Contract: Recovery Artifact Validator

**Status:** DESIGN / IMPLEMENTATION CONTRACT ONLY  
**Date:** 2026-12-09  
**Parent design:** `database/reports/DB_DES_036_READ_ONLY_RECOVERY_VERIFIER_AND_SYNTHETIC_FIXTURE_MATRIX.md`  
**Related design:** DB-DES-034 and DB-DES-035  
**Milestone:** A only — artifact-only validation  
**Execution authorization:** Not granted by this document

## 1. Purpose

Define the smallest independently implementable slice of the Recovery Verifier: strict validation of the three serialized recovery artifacts (Manifest, Preflight Report, Authorization) without opening SQLite, locating a project database, invoking a backup, or performing any recovery action.

This contract resolves the first implementation boundary only. It does not claim that any Manifest represents a trustworthy database baseline, that an approver is authenticated, or that a recovery operation is safe.

## 2. Scope

### Included

1. Parse the three artifact types from caller-supplied bytes.
2. Enforce UTF-8 policy, JSON syntax, duplicate-key rejection at every nesting level, and rejection of non-finite or floating-point numeric values.
3. Validate artifact type, schema version, required fields, field types, enumerations, bounds, and security-critical unknown-field policy.
4. Validate canonical serialization and domain-separated digest fields exactly as defined by the versioned artifact contract.
5. Validate cross-artifact references and immutable binding fields where the required referenced artifacts are supplied.
6. Return a structured validation result with per-check identifiers, status, and safe diagnostic details.
7. Add synthetic tests for V01–V14, including all applicable malformed-input and cross-binding cases.

### Explicitly excluded

- Any SQLite connection, PRAGMA, catalog query, file discovery, path resolution, hashing of database files, or snapshot inspection.
- Any read, write, create, copy, rename, delete, migration, repair, or mutation of a database, WAL, SHM, backup, or project file.
- Recovery Runner, restore, rollback, DDL/DML, Migration, ORM, trigger, history patch, or operational approval execution.
- Identity verification, cryptographic signature verification, key management, or proof that an approver is authorized. A structurally valid identity field is not authenticated identity.
- Generation or approval of a trusted CLEAN or LEGACY_V9 baseline.
- Milestones B–E and all changes to Task 033 acceptance.

## 3. Inputs and API boundary

The implementation accepts in-memory byte sequences or already-read text supplied by its caller. It must not accept a filesystem path as an instruction to locate or open an artifact. If the existing project architecture requires a path-oriented adapter, that adapter is out of scope and must not be added in Milestone A.

The core validator must be deterministic and side-effect free:

- Same input bytes and same validator/schema version produce the same result.
- No clock, environment, current working directory, network, database, or filesystem dependency is permitted in core validation.
- Time-dependent expiry checks must receive an explicit UTC reference instant as an input; no implicit system-clock read.
- No artifact-supplied SQL, shell command, Python expression, import path, or filesystem locator is evaluated.

The exact public function/module names are implementation choices, but one stable entry point must accept the artifact byte payloads and return a typed result. The implementation must keep parsing, schema validation, canonicalization/digest verification, and cross-reference validation as separate testable stages.

## 4. Parsing and numeric policy

1. Decode strict UTF-8. Reject BOM and invalid byte sequences.
2. Reject duplicate JSON object keys recursively; last-key-wins parsing is forbidden.
3. Reject JSON floating-point tokens, NaN, Infinity, and -Infinity. Integer fields must remain integers and must not accept booleans as integers.
4. Reject trailing non-whitespace content and malformed JSON.
5. Do not silently coerce strings to numbers, numbers to strings, null to empty values, or unknown enum values to defaults.
6. Enforce documented size/depth/item-count limits. The exact limits must be constants in a versioned validator profile, covered by boundary tests, and reported in the implementation notes; they must not be caller-overridable by artifact content.
7. Never include secrets or full artifact payloads in exception text or logs.

## 5. Schema and unknown-field policy

- Artifact type and schema version are mandatory and must match an explicitly supported version.
- Every required field must be present with its exact declared type.
- Every security-critical object is closed-world: unknown fields invalidate the artifact.
- Any extensible/non-security object must declare its extension policy and namespace explicitly in the schema. No implicit permissive behavior.
- Unknown schema versions, artifact types, enum values, and security-critical fields return ARTIFACT_INVALID.
- Missing required fields and invalid field types return ARTIFACT_INVALID.
- Validation must not synthesize missing fields or repair malformed artifacts.

The field inventories, canonical names, field types, required/optional status, and extension rules must be taken from the approved DB-DES-034/035 artifact contracts. The implementer must not invent or rename fields. If those source contracts do not define a field needed by this slice, stop and report the exact unresolved field rather than guessing.

## 6. Canonicalization and digest

- Implement only the canonicalization algorithm and domain-separation prefixes explicitly specified by the approved artifact contract.
- Canonicalization must be deterministic, versioned, and independently testable.
- Preserve semantic distinctions: integer versus string, absent versus null, array order where order is meaningful, and exact identifier text.
- Do not normalize Unicode, paths, timestamps, identifiers, or case unless the source contract explicitly requires it.
- Verify the supplied digest against the canonical payload using the exact declared digest algorithm and domain prefix.
- A payload mutation without a matching digest update, wrong domain prefix, stale digest, or cross-artifact digest mismatch returns ARTIFACT_INVALID.
- Do not implement a second “helpful” canonicalizer or accept multiple encodings for one schema version.

## 7. Cross-artifact binding

Validate only bindings that are explicitly defined by DB-DES-034/035:

- Preflight Report must identify and bind to the exact Manifest identity/version/digest.
- Authorization must bind to the exact snapshot identity/digest, Manifest identity/version/digest, Report identity/digest, ordered operation set/digest, postconditions, and restore-plan references required by the source contract.
- Expiry must be evaluated against the explicit UTC reference instant supplied to the validator.
- Any missing, stale, reordered (where order is significant), or mismatched binding returns ARTIFACT_INVALID or Authorization-invalid according to the source contract.
- Structurally valid Authorization is not an execution capability. The Milestone A validator must expose no method that executes, schedules, or dispatches an operation.

If the exact binding inventory or digest composition is ambiguous in DB-DES-034/035, implementation must stop at that point and report the ambiguity. Do not derive a new binding scheme.

## 8. Result contract

Return a typed, serializable result containing at minimum:

- overall status: VALID or ARTIFACT_INVALID;
- validator implementation version and supported schema versions;
- one result per check, with stable check ID, status, and concise diagnostic code;
- artifact type and non-sensitive identity/version metadata when safely parsed;
- digest verification outcome, without echoing full payloads or secrets;
- cross-reference outcome;
- validation limitations, including unsupported schema/feature details.

Do not use EXACT_MATCH, MISMATCH, BLOCKED, or INDETERMINATE as Milestone A overall statuses; those belong to later database verification phases. A successful Milestone A result means only “artifact structure and declared bindings validated.”

## 9. Synthetic test requirements

Implement V01–V14 from DB-DES-036 as isolated synthetic tests. Tests must use in-memory payloads or temporary synthetic artifact files only; they must not read repository database files, user backups, or any operational data.

Minimum cases:

- valid Manifest, Report, and structurally valid Authorization;
- duplicate keys at top level and nested levels;
- invalid UTF-8 and BOM;
- floating-point and non-finite numeric values;
- unknown artifact type/schema version/security-critical field;
- digest mutation, wrong domain prefix, and stale Report binding;
- Authorization bound to a different snapshot, Report, or operation set;
- ambiguous/non-UTC timestamp;
- noncanonical ordering for set-like collections, using the exact source-contract rule.

For every negative case, assert both the status and the stable diagnostic/check ID. Include boundary tests for all parser resource limits.

## 10. Required deliverables

1. Production validator code in the existing project architecture, with no database integration.
2. Versioned schema/contract definitions derived from DB-DES-034/035 (not independently invented).
3. Unit tests traceable to V01–V14.
4. A concise implementation note listing supported schema versions, canonicalization profile, resource limits, check IDs, and unresolved contract ambiguities.
5. Exact changed-file list and a summary of side-effect boundaries.
6. A proposed test command for the user to run; the agent must not run tests or application commands.

## 11. Acceptance criteria

Milestone A may be proposed DONE only when:

- all three artifact types are validated against the approved schemas;
- duplicate-key, UTF-8, numeric, unknown-field, digest, canonicalization, and cross-binding cases are covered;
- V01–V14 are traceably implemented (including any source-contract-specific negative interpretation);
- deterministic behavior is demonstrated by tests;
- core validation has no filesystem, SQLite, network, clock, subprocess, or project-database dependency;
- no operational data or database artifact was accessed or changed;
- no Recovery or other operation can be invoked from the validator;
- implementation evidence and exact user-run test command are recorded in the Database Master Packet.

A partial result must identify the exact unmet criterion and must not be marked DONE based only on code presence.

## 12. Task registration and status accounting

Register this work as a new Database implementation task only after confirming the next unused task identifier in the Database Master Packet. Keep the task separate from Task 033 and do not change the weighted Database percentage merely because this design contract exists. Initial status is OPEN / 0%; this document does not count as implementation progress.

## 13. Authorization boundary

This is an implementation contract, not authorization to implement. No source code, tests, fixtures, schema, database, migration, or operational artifact was changed in creating this document. A separate explicit owner instruction is required before Milestone A implementation begins. Milestones B–E remain separately gated; Milestone E and operational Recovery remain out of scope.


## 14. Amendment 1 — Source-contract reconciliation and implementation blockers (2026-12-10)

This amendment controls over any broader or ambiguous wording in §§2–9 above. The DB-DES-034/035/036 review confirms the Milestone A boundary, but also identifies source-contract gaps that must not be filled by implementation guesses.

### 14.1 Canonical bytes and digest input

DB-DES-035 §3.2–3.3 defines UTF-8 RFC 8785/JCS canonicalization, SHA-256, one fixed domain prefix per artifact type, and exclusion of the self-referential `integrity` object from its own digest. Therefore:

- The canonical digest input is the complete artifact object with the top-level `integrity` member omitted, not merely `payload` and not an independently invented payload-only projection.
- The domain prefix is prepended exactly as defined in DB-DES-035, followed by those canonical UTF-8 bytes.
- The three exact prefixes are:
  - `ANALYZER-RECOVERY-MANIFEST-V1\n`
  - `ANALYZER-PREFLIGHT-REPORT-V1\n`
  - `ANALYZER-RECOVERY-AUTHORIZATION-V1\n`
- No whitespace, Unicode normalization, field coercion, or alternate canonical representation may be introduced.
- Per-object SQLite digests and root fingerprints belong to later snapshot-verification scope, not Milestone A.

If an implementation library cannot provide the specified JCS behavior under the source constraints, it must stop and report the incompatibility; it must not substitute a “similar” JSON serializer.

### 14.2 Artifact schemas: known top-level contract versus unresolved nested schemas

DB-DES-035 defines the common envelope keys exactly as `artifact_type`, `schema_version`, `artifact_id`, `created_at_utc`, `producer`, `payload`, and `integrity`; supported V1 values include schema version `1.0.0` and the three artifact type strings. It also defines the principal Manifest and Report payload members.

However, DB-DES-035 does not provide a complete machine-implementable field/type/requiredness inventory for every nested object, including at least:

- common `producer` members and their exact field names/types/constraints;
- common `integrity` members beyond algorithm/canonicalization/digest semantics;
- all nested members and closed-world rules for `sqlite_compatibility`, `canonicalization`, `expected_inventory`, `data_invariants`, `integrity_baseline`, `postconditions`, `recovery_scope`, `backup_restore`, `verifier_requirement`, and `approval_policy`;
- nested snapshot, environment, fingerprint, object-result, invariant-result, integrity-result, history-observation, limitation, recommendation, and authorization-reference schemas;
- exact field names/types and full nested constraints for Recovery Authorization. DB-DES-035 §6 lists required concepts, but does not define a complete typed schema for them.

Accordingly, Milestone A may implement only schema portions whose exact field names, types, requiredness, enums, and constraints are explicit in the source documents. It must not invent missing nested schemas, silently accept arbitrary objects, or declare the affected artifact type fully supported. Until a separately approved schema supplement closes these gaps, any artifact containing an unresolved nested object must return an explicit unsupported/incomplete-schema result and must not be reported as fully VALID.

### 14.3 Authorization: separate structural validation from authorization validity

The earlier wording “validate all bindings” is narrowed as follows:

- Milestone A may parse Authorization, validate its common envelope, validate only explicitly specified fields and types, and verify its own canonical digest.
- Milestone A may compare explicitly defined artifact references when all referenced artifact payloads are supplied, but this is a structural reference-consistency check only.
- Milestone A MUST NOT report “authorization valid”, “approved”, “authorized”, or any execution-capable status.
- DB-DES-035 §7 and DB-DES-036 §6 place Authorization assessment after successful artifact and preflight/snapshot verification. Final authorization acceptance therefore belongs to the later verification stage, not Milestone A.
- Expiry evaluation may be implemented in Milestone A only if the exact expiry field and its semantics are explicitly specified by an approved schema supplement. The supplied reference instant must be explicit UTC input; no system clock is read.
- Approver identity and signature are not authenticated by Milestone A. No cryptographic signature or identity verification is implied.

V03 remains a synthetic test of structural Authorization parsing/digest and absence of action. It must not assert that the approver is authenticated or that Recovery is authorized.

### 14.4 Cross-artifact scope and V14

- V02 checks a Report's exact Manifest reference only where the corresponding reference field names and digest semantics are explicit.
- V11 must test stale Manifest digest rejection using the exact Manifest reference contract.
- V12 may test only explicitly defined Authorization reference fields. Operation-set ordering/digest and postcondition/restore-plan binding are not fully typed in DB-DES-035; tests for those details remain blocked until a schema supplement specifies them.
- V14 applies only to set-like collections for which DB-DES-035 explicitly defines a sort key. The currently explicit rule is sorting the Manifest expected object set by `(object_type, object_name)`; column order, index-key order, FK ordinal/sequence, ordered operation steps, and all ordinary arrays must preserve their defined semantic order. No generic array sorting is permitted.
- If a set-like collection has no source-defined sort key, the test and implementation must stop at that unresolved rule rather than invent one.

### 14.5 Time and parser policy

- `created_at_utc` must follow DB-DES-035's RFC 3339 UTC-with-`Z` rule. Do not silently rewrite timestamps or accept local/offset timestamps.
- The exact expiry field/condition for Authorization is unresolved; do not invent one.
- Strict UTF-8, BOM rejection, recursive duplicate-key rejection, and rejection of floating-point/NaN/Infinity are explicit source requirements.
- Resource limits are not numerically defined in DB-DES-035/036. A versioned validator profile may define conservative implementation limits only after those limits are documented as implementation policy and tested at boundaries; they must not be represented as source-contract values or as artifact schema fields.

### 14.6 Required source-contract closure before full Milestone A implementation

The following are explicit blockers, not discretionary enhancements:

1. Approve a complete V1 nested schema supplement for the common envelope and all three artifact payloads, including exact required/optional/nullable rules and unknown-field policy.
2. Define the full Recovery Authorization field inventory, operation/postcondition/restore-plan binding composition, and expiry semantics.
3. Confirm the exact JCS implementation/profile and canonical digest test vectors for all three artifact types.
4. Define source-level sort keys for every set-like collection that is intended to be canonicalized.
5. Decide whether Milestone A returns a distinct incomplete/unsupported-schema result for unresolved portions, or whether implementation must be held entirely until the supplement is approved. It must never mislabel partial validation as full VALID.

Until these items are resolved, DB-DES-038 is a bounded contract with identified blockers, not a complete implementation-ready schema. No implementation status may be advanced on the basis of this amendment.
