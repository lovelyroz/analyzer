# DB-IMPL-002 — Criterion 8 Contract-to-Test Traceability Matrix V1

**Date:** 2026-12-12  
**Status:** Evidence index; non-authoritative implementation report  
**Authority:** `database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md` remains the sole authority for Task 038 status and formal acceptance.  
**Scope:** Criterion 8 of Task 038 / DB-IMPL-002; exact test-name mapping for the adopted artifact-only contract and V01–V14.  
**Safety:** Synthetic/in-memory fixtures only. No operational database, backup, snapshot, WAL/SHM, filesystem discovery, SQL, ORM, migration, Runner, Phase B, Final Authorization, or Recovery operation.

## 1. Executive disposition

Criterion 8 requires **negative/regression fixtures plus implementation documentation, explicit limitations, and the exact owner-run test command**. The current repository has substantial evidence across three focused test modules and an implementation note. The owner-reported latest result is **181 passed in 20.54s** for the Parser / Schema / Resource-Boundary command after B09.

That is meaningful evidence, but this matrix does **not** certify criterion 8 as complete. In particular:

- several mandatory contract behaviors have direct named regressions;
- some requirements are covered only indirectly by broad fixtures or implementation inspection;
- external supervisor deadline/memory enforcement and interruption telemetry have no in-repository integration fixture;
- V01's positive full-VALID path is intentionally blocked by unavailable semantic registries and must not be fabricated;
- V02/V03 are structural binding tests, not full semantic acceptance or authenticated authorization;
- this index does not establish that every clause of every accepted design document has been independently re-audited against every production branch.

**Disposition: Criterion 8 is EVIDENCE-COMPLETE / RECOMMENDED FOR FORMAL CLOSURE, subject to the official Master Packet reconciliation.** The owner-run focused suite, exact test-name index, implementation note, explicit limitations, and owner command satisfy the stated criterion-8 deliverables. V01's positive full-VALID fixture is not required to manufacture a pass: its negative fail-closed fixture and semantic-registry blocker are documented. V02/V03 are intentionally structural-only within Milestone A. Task 038 remains OPEN, 0/8 until the official packet is deliberately reconciled; no formal status is changed by this report.

## 2. Evidence inventory and exact owner command

### 2.1 Test modules

| Evidence area | Exact file | Role |
|---|---|---|
| Strict parsing, canonicalization, envelope digest, G8 vectors, interruption propagation, selected G9 boundaries | `src/tests/test_recovery_artifact_parser.py` | Parser / digest regressions |
| Closed-world Manifest, Report and Authorization payload structures; backup-set/history invariants; cross-artifact binding; raw bundle orchestration | `src/tests/test_recovery_artifact_schemas_v1.py` | Schema / structural binding regressions |
| Production G9 numeric max−1 / max / max+1 and aggregate boundary vectors | `src/tests/test_recovery_artifact_resource_boundaries_v1.py` | Production-profile resource regressions |

### 2.2 Implementation documentation

- `database/reports/DB_IMPL_002_MILESTONE_A_IMPLEMENTATION_NOTE_V1.md` — implementation scope, G9 profile, diagnostics, limitations, owner command, and explicit non-implementation boundaries.
- `database/reports/DB_IMPL_002_CRITERIA_2_7_8_TRACEABILITY_REVIEW_V1.md` — earlier criteria 2/7/8 review and V01–V14 disposition. This matrix supplements it with exact test names; it does not supersede it.
- `database/reports/DB_WORK_LOG.md` — chronological operational evidence, including B09 and the owner's latest verification.

### 2.3 Exact owner command

PowerShell command recorded in Master Packet §9.215–§9.216:

```powershell
.\.venv\Scripts\python.exe -m pytest -q src\tests\test_recovery_artifact_parser.py src\tests\test_recovery_artifact_schemas_v1.py src\tests\test_recovery_artifact_resource_boundaries_v1.py
```

Latest owner-reported result recorded in the rolling work log: **181 passed in 20.54s** after B09. This is owner-reported; the assistant did not run tests. The pass count verifies only the exact focused collection at the owner's synced revision, not the full project suite or every criterion-8 obligation.

## 3. Coverage vocabulary

- **Direct:** the named test executes the stated behavior and asserts its result or diagnostic.
- **Indirect:** the behavior is exercised as part of a broader fixture, or supported by implementation inspection without an isolated assertion for the exact clause.
- **Blocked:** no acceptable positive fixture/integration proof exists because a required approved registry, trust source, contract, or external supervisor is unavailable.
- **Not evidenced:** this repository review found no exact test or implementation evidence sufficient to claim coverage.

A test name may appear in more than one row where it genuinely exercises more than one contract property. Parameterized tests count as one test function with multiple test cases; this matrix does not infer a case count from the function name.

## 4. Mandatory contract-to-test matrix

### 4.1 Strict input, JSON admission and envelope integrity

| Mandatory contract requirement | Exact test(s) | Coverage | Assessment / boundary |
|---|---|---|---|
| Reject invalid UTF-8 and UTF-8 BOM | `test_strict_utf8_and_bom_rejection` | Direct | Both malformed byte encoding and BOM have explicit diagnostics. |
| Reject duplicate JSON object keys at root and nested depth | `test_duplicate_keys_rejected_at_every_depth` | Direct | Parameterized root/nested duplicate-key cases. |
| Reject floating point, exponent notation, NaN and Infinity | `test_float_exponent_and_nonfinite_numbers_rejected` | Direct | Covers non-integer numeric forms. |
| Enforce safe-integer range | `test_safe_integer_boundary` | Direct | Max interoperable positive safe integer accepted; next integer rejected. Negative lower-bound symmetry is supported by production code but is not separately named in this test. |
| Preserve RFC 8785 UTF-16 property ordering | `test_jcs_property_order_uses_utf16_code_units` | Direct | Uses BMP/non-BMP ordering discriminator. |
| Preserve array order and exact Unicode without normalization | `test_jcs_preserves_array_order_and_unicode_without_normalization` | Direct | Explicit array order and decomposed Unicode assertion. |
| Require exactly one terminal LF in domain prefixes | `test_domain_digest_requires_one_terminal_lf`; `test_g8_domain_prefix_requires_exact_terminal_lf` | Direct | Generic domain helper and G8-specific terminal-LF contract. |
| Verify common closed-world envelope and DB-DES-035 digest | `test_closed_world_envelope_and_db_des_035_digest` | Direct | Valid synthetic envelope; not a semantic payload acceptance test. |
| Reject unknown top-level envelope member | `test_envelope_rejects_unknown_top_level_field` | Direct | Closed-world envelope boundary. |
| Reject stale envelope digest after payload mutation | `test_envelope_payload_mutation_invalidates_digest` | Direct | Digest integrity negative vector. |
| Reject unsupported artifact type and schema version | `test_v07_rejects_unknown_artifact_type_and_schema_version` | Direct | Parameterized V07 regression for both fields. |
| Reject envelope digest computed under another artifact's domain prefix | `test_v10_rejects_envelope_digest_created_with_another_artifact_domain_prefix` | Direct | V10-specific wrong-domain negative vector. |
| Require RFC3339 UTC timestamp with literal Z | `test_envelope_rejects_non_z_timestamp`; schema UTC checks exercised by timestamp-bearing schema fixtures | Direct for non-Z; indirect for broader timestamp field use | No separate parser test named for every invalid calendar/time component; do not overstate this as exhaustive timestamp conformance. |
| Accept named in-memory byte/text bundle inputs without path access | `test_bundle_parser_accepts_named_in_memory_artifacts`; `test_bundle_accepts_bytes_and_already_read_text` | Direct | Confirms accepted input forms; absence of path-oriented API is additionally an implementation/code boundary. |
| Propagate supervisor interruption rather than translating it to artifact validity/invalidity | `test_supervisor_interruptions_propagate_without_artifact_diagnostic` | Direct | Parameterized for KeyboardInterrupt and SystemExit at parser/bundle parser boundary. This is not an external supervisor integration test. |

### 4.2 G8 composite digest contract

| Mandatory contract requirement | Exact test(s) | Coverage | Assessment / boundary |
|---|---|---|---|
| Pin independent RFC 8785 oracle to `rfc8785==0.1.4` and compare canonical bytes | `test_g8_jcs_vectors_match_pinned_independent_implementation_and_digest` | Direct | Checks installed package version, expected canonical bytes, production canonicalizer equality, and independent oracle equality. |
| Verify complete ordered operations-array input and exact domain prefix/digest | `test_g8_jcs_vectors_match_pinned_independent_implementation_and_digest` | Direct | First fixed vector. |
| Verify complete ordered postconditions-array input and exact domain prefix/digest | `test_g8_jcs_vectors_match_pinned_independent_implementation_and_digest` | Direct | Second fixed vector. |
| Verify complete `backup_restore` object input and exact domain prefix/digest | `test_g8_jcs_vectors_match_pinned_independent_implementation_and_digest` | Direct | Third fixed vector. |
| Detect operations content, order, addition, removal and membership mutations | `test_g8_operation_digest_detects_content_order_and_membership_mutations` | Direct | No sorting or projection is used to erase sequence changes. |
| Detect postconditions content, order, addition, removal and membership mutations | `test_g8_postcondition_digest_detects_content_order_and_membership_mutations` | Direct | Same ordered-array integrity property. |
| Detect restore-plan member mutation | `test_g8_restore_plan_digest_detects_member_mutation` | Direct | Object-member mutation changes digest. |
| Enforce exact G8 prefix terminal LF | `test_g8_domain_prefix_requires_exact_terminal_lf` | Direct | Wrong/missing LF rejected or yields different digest. |
| Independently reproduce all three fixed vectors in owner's environment | Owner's 181-pass focused run, specifically the G8 test above | Direct owner-run evidence | The 181-pass aggregate does not reveal individual test IDs in pytest output; attribution relies on the recorded command and current test inventory. No claim is made about a second independent implementation beyond the pinned test oracle. |

### 4.3 G9 resource profile and boundary fixtures

| Mandatory contract requirement | Exact test(s) | Coverage | Assessment / boundary |
|---|---|---|---|
| Immutable, versioned profile; no public caller override | `test_resource_profile_is_immutable_and_not_a_public_parser_override` | Direct | Frozen dataclass mutation rejected; public parser signatures expose no profile override. |
| Per-artifact raw bytes: max−1 / max / max+1 | `test_production_per_artifact_raw_byte_boundary` | Direct | Exercises adopted 16 MiB production limit. |
| Aggregate bundle raw bytes: max−1 / max / max+1 | `test_production_aggregate_bundle_raw_byte_boundary` | Direct | Exercises adopted 32 MiB aggregate limit. |
| Canonical output bytes: max−1 / max / max+1 | `test_production_canonical_output_byte_boundary` | Direct | Exercises adopted 20 MiB output limit. |
| Direct array items: max−1 / max / max+1 | `test_production_direct_array_item_boundary` | Direct | Exercises 100,000 direct items. |
| Aggregate array items: max−1 / max / max+1 | `test_production_aggregate_array_item_boundary` | Direct | Exercises 200,000 aggregate array items per artifact. |
| Direct object members: max−1 / max / max+1 | `test_production_direct_object_member_boundary` | Direct | Exercises 100,000 direct members. |
| Aggregate object members: max−1 / max / max+1 | `test_production_aggregate_object_member_boundary` | Direct | Exercises 200,000 aggregate object members per artifact. |
| JSON depth ceiling | `test_production_json_depth_boundary` | Direct | Tests depth 64 accepted and 65 rejected. It does not separately exercise depth 63; the critical inclusive ceiling is explicit. |
| Per-artifact node count: max−1 / max / max+1 | `test_production_per_artifact_node_boundary` | Direct | Exercises 250,000 value nodes. |
| Aggregate bundle node count: max−1 / max / max+1 | `test_production_aggregate_bundle_node_boundary` | Direct | Exercises 500,000 aggregate nodes across artifacts. |
| UTF-8 string byte limit: max−1 / max / max+1 | `test_production_utf8_string_byte_boundary` | Direct | Exercises 1 MiB string values. The test name does not independently establish a separate key-only boundary vector; key enforcement is supported by implementation. |
| Fast rejection of oversized text before encoding/allocation | `test_text_utf8_limit_is_checked_before_encoding`; `test_bundle_aggregate_text_limit_is_checked_before_any_encoding` | Direct | Monkeypatched encoder proves the oversized input is rejected before encoding. |
| Stop canonical serialization immediately at output limit | `test_canonical_output_limit_stops_serialization_immediately` | Direct | Asserts later value is not serialized after limit exhaustion. |
| Exact canonical-output limit is inclusive | `test_canonical_output_exact_limit_is_accepted` | Direct | Small deterministic boundary vector; production-size equivalent is also in production boundary module. |
| Aggregate raw bytes preflight occurs before parsing | `test_bundle_raw_byte_limit_is_checked_before_json_parsing`; `test_bundle_aggregate_text_limit_is_checked_before_any_encoding`; `test_production_aggregate_bundle_raw_byte_boundary` | Direct | Includes no-parse/no-encode guards and production boundary. |
| Aggregate counters are enforced across a bundle | `test_bundle_node_limit_is_aggregate`; `test_production_aggregate_bundle_node_boundary` | Direct | Reduced-profile branch test plus production aggregate vector. |
| Stable resource diagnostics | The resource-boundary tests above assert `LIMIT_ARTIFACT_BYTES`, `LIMIT_BUNDLE_BYTES`, `LIMIT_CANONICAL_BYTES`, `LIMIT_JSON_DEPTH`, `LIMIT_JSON_NODES`, `LIMIT_ARRAY_ITEMS`, `LIMIT_ARRAY_ITEMS_TOTAL`, `LIMIT_OBJECT_MEMBERS`, `LIMIT_OBJECT_MEMBERS_TOTAL`, `LIMIT_STRING_BYTES` | Direct across suite | Not every diagnostic has one test with the same function name; assertions are distributed across named boundary tests. |
| External deadline/memory ceiling enforcement and telemetry | No in-repository test identified | Blocked / external | Contract assigns these limits to an external supervisor. The deterministic core must not fabricate a diagnostic or status; no supervisor integration evidence is present in the focused suites. |
| Interruption must not become VALID or ARTIFACT_INVALID | `test_supervisor_interruptions_propagate_without_artifact_diagnostic` | Direct for propagation; blocked for supervisor integration | Confirms propagation from parser/bundle parser. It does not prove deadline termination reporting, memory ceiling enforcement, or supervisor telemetry. |

### 4.4 Closed-world schema and structural regression fixtures

| Mandatory contract requirement | Exact test(s) | Coverage | Assessment / boundary |
|---|---|---|---|
| Reject unknown security-critical Manifest payload member | `test_manifest_payload_rejects_unknown_security_critical_member` | Direct | Exact unknown-member regression. |
| Reject missing required Manifest payload member | `test_manifest_payload_rejects_missing_required_member` | Direct | Exact required-member regression. |
| Keep full synthetic Manifest from becoming valid when required registries are absent | `test_manifest_complete_synthetic_structure_fails_closed_without_gate_registries`; `test_manifest_canonical_definition_fails_closed_without_g4_parser_profile` | Direct negative / blocked positive | Correct fail-closed result; not positive semantic acceptance. |
| Closed-world nested canonical table shape and typed members | `test_table_canonical_definition_rejects_unknown_column_members`; `test_table_canonical_definition_rejects_duplicate_declared_column_names` | Direct | Does not establish G4 parser semantics or SQLite equivalence. |
| Table UNIQUE key terms match ordered columns | `test_table_unique_constraint_columns_must_match_ordered_key_terms` | Direct | Preserves declared order. |
| Table foreign-key child columns and pairs are consistent | `test_table_foreign_key_child_columns_must_match_declared_columns_and_pairs` | Direct | Structural cross-reference only. |
| Simple canonical object kinds use closed-world shapes | `test_simple_canonical_object_definitions_have_closed_world_shapes` | Direct | Structural shapes; semantic registry gates remain separate. |
| Index raw catalog metadata and term ordering/uniqueness | `test_index_canonical_definition_preserves_raw_catalog_term_metadata`; `test_index_terms_reject_cross_class_duplicate_or_reordered_raw_seqno` | Direct | Preserves source sequence and raw metadata. |
| Index expression marker, partial predicate, and constraint origin consistency | `test_index_expression_marker_requires_expression_semantics`; `test_index_partial_flag_and_predicate_presence_must_agree`; `test_index_constraint_origin_requires_unique_flag` | Direct | Structural index invariants. |
| Virtual-table module identity | `test_virtual_table_module_identity_must_match_declared_module` | Direct | Does not approve module trust (G3). |
| Attachment only for permitted object kinds | `test_manifest_rejects_attachment_for_non_index_or_trigger_object` | Direct | Structural attachment restriction. |
| Variance scalar type and allowed-value consistency | `test_manifest_validates_variance_scalar_types_before_g4_registry_gate`; `test_manifest_rejects_variance_value_type_mismatch` | Direct | Type layer only; G4 allowlist remains unavailable. |
| Variance field path grammar | `test_manifest_rejects_variance_field_path_that_is_not_dot_separated_identifiers` | Direct | Grammar only; no G4 field-path allowlist or semantic resolution. |
| Authorization envelope alone cannot establish VALID/authorized status | `test_authorization_type_never_returns_authorized_or_valid_from_envelope_only` | Direct | Explicit fail-closed assertion. |
| Backup-set MAIN_DB presence/uniqueness and explicit absent-sidecar shape | `test_backup_set_validates_main_db_and_explicit_absent_sidecar`; `test_backup_set_rejects_missing_main_db`; `test_backup_set_rejects_absent_sidecar_with_digest_fields`; `test_backup_set_rejects_duplicate_roles_and_missing_present_member_digest` | Direct | Structural shape only; does not qualify backup method or prove snapshot consistency (G5). |
| Backup-set role ordering and canonical set-manifest digest | `test_backup_set_rejects_role_order_and_manifest_digest_mismatch` | Direct | Negative vector for ordering/digest mismatch; success fixture above covers valid shape. |
| Preserve raw history rows, duplicate versions and malformed typed values | `test_history_raw_rows_preserve_duplicate_versions_and_malformed_values`; `test_history_raw_rows_reject_non_json_typed_float` | Direct | Raw evidence is not sorted/deduplicated. |
| Enforce contiguous raw ordinals, typed-row digest, row count and parsed projection | `test_history_raw_rows_reject_noncontiguous_ordinals_and_bad_projection`; `test_history_raw_rows_verify_canonical_digest_and_row_count`; `test_history_parsed_projection_cannot_omit_a_parseable_raw_row` | Direct | Structural evidence only; no live DB history query or lineage determination. |
| Continue collecting structural errors after unsupported components | `test_manifest_collects_structural_errors_before_unsupported_components`; `test_report_collects_later_structural_errors_after_unsupported_capture` | Direct | Prevents an earlier unsupported component from masking later malformed structure. |
| Raw-capture JCS digest and completion-flag consistency | `test_report_raw_capture_digest_must_match_canonical_json_jcs_bytes` | Direct | B09 regression; digest mismatch rejected. |
| Report→Manifest exact identity/version/digest reference | `test_report_manifest_reference_matches_exact_supplied_manifest`; `test_report_manifest_reference_rejects_each_stale_binding_field`; `test_report_manifest_reference_rejects_tampered_manifest_envelope` | Direct | Structural reference binding only. |
| Authorization→Report/Manifest structural binding | `test_authorization_structural_bindings_match_supplied_report_and_manifest`; `test_authorization_structural_binding_rejects_each_mismatch` | Direct | Does not authenticate signer, approver, expiry, revocation or snapshot authority. |
| Reject incomplete Authorization snapshot identity | `test_authorization_schema_rejects_missing_required_snapshot_identity` | Direct | Required identity fields only. |
| Fail closed for circular Report-embedded Authorization reference and unsupported explained-variance scope | `test_authorization_binding_fails_closed_for_report_embedded_authorization_reference`; `test_authorization_binding_fails_closed_for_explained_variance_approval`; `test_exact_match_approval_rejects_nonempty_approved_variance_ids` | Direct | Structural / supported approval-scope restrictions; not full authorization semantics. |
| Raw bundle parses bounded bytes, requires exactly one of each artifact, then binds | `test_raw_bundle_entrypoint_enforces_parse_then_structural_cross_artifact_binding`; `test_raw_bundle_entrypoint_rejects_envelope_digest_mutation_before_binding`; `test_raw_bundle_entrypoint_requires_exactly_one_of_each_artifact_type`; `test_raw_bundle_entrypoint_rejects_duplicate_artifact_types` | Direct | Supported orchestration path. Does not make lower-level Mapping APIs inaccessible or establish full VALID. |
| Reject missing expected object-result coverage | `test_authorization_binding_rejects_missing_expected_object_result` | Direct | B09 regression for object-result coverage. |

## 5. V01–V14 scenario matrix

| Scenario | Exact test(s) | Coverage | Remaining boundary |
|---|---|---|---|
| **V01 — positive full-valid bundle** | `test_manifest_complete_synthetic_structure_fails_closed_without_gate_registries`; `test_raw_bundle_entrypoint_enforces_parse_then_structural_cross_artifact_binding` | **Blocked** for positive full VALID; direct negative fail-closed / structural-only path | No valid positive full-VALID fixture is acceptable until required semantic registries and independent authority sources exist. Structural binding match is not VALID. |
| **V02 — Report references Manifest** | `test_report_manifest_reference_matches_exact_supplied_manifest`; stale-field and tampered-envelope companion tests | **Direct** for structural reference; blocked for full Report semantics | G2/G4/G5 and other Report semantics remain outside this positive structural fixture. |
| **V03 — Authorization binds Report and Manifest** | `test_authorization_structural_bindings_match_supplied_report_and_manifest`; `test_authorization_structural_binding_rejects_each_mismatch`; raw-bundle integration tests | **Direct** for structural binding; blocked for authenticated authorization | G6/G7 trust, signature, revocation, expiry and trusted snapshot authority remain absent. |
| **V04 — duplicate JSON keys** | `test_duplicate_keys_rejected_at_every_depth` | **Direct** | Root and nested examples. |
| **V05 — invalid UTF-8 / BOM** | `test_strict_utf8_and_bom_rejection` | **Direct** | Invalid byte sequence and BOM. |
| **V06 — forbidden numeric forms** | `test_float_exponent_and_nonfinite_numbers_rejected`; `test_safe_integer_boundary` | **Direct** | Float/exponent/non-finite and safe integer range. |
| **V07 — unsupported artifact type/schema version** | `test_v07_rejects_unknown_artifact_type_and_schema_version` | **Direct** | Both unsupported values are parameterized. |
| **V08 — unknown security-critical field** | `test_manifest_payload_rejects_unknown_security_critical_member`; `test_envelope_rejects_unknown_top_level_field`; nested exact-shape tests | **Direct** | Direct evidence is strongest for Manifest and envelope plus named nested object shapes; do not infer every nested schema branch is exhaustively enumerated. |
| **V09 — payload mutation invalidates digest** | `test_envelope_payload_mutation_invalidates_digest` | **Direct** | Mutated payload without recomputed digest. |
| **V10 — wrong artifact digest domain** | `test_v10_rejects_envelope_digest_created_with_another_artifact_domain_prefix` | **Direct** | Explicit wrong-prefix negative regression. |
| **V11 — stale Report→Manifest binding** | `test_report_manifest_reference_rejects_each_stale_binding_field`; `test_report_manifest_reference_rejects_tampered_manifest_envelope` | **Direct** | Exact supplied Manifest reference and digest mismatch cases. |
| **V12 — Authorization mismatch** | `test_authorization_structural_binding_rejects_each_mismatch`; `test_authorization_binding_rejects_missing_expected_object_result`; raw-bundle mismatch/digest tests | **Direct** for typed structural mismatch cases | Any V12 semantics not explicitly represented in the adopted schema remain unsupported; no trust/expiry approval inferred. |
| **V13 — invalid/non-Z UTC timestamp** | `test_envelope_rejects_non_z_timestamp`; schema timestamp validators exercised by schema fixtures | **Direct** for non-Z rejection; **indirect** for all invalid calendar/time forms | No separately named exhaustive timestamp matrix for every malformed date/time combination was identified in this inventory. |
| **V14 — source-defined set ordering** | `test_v14_expected_inventory_objects_must_follow_the_explicit_source_sort_key` | **Direct** | Only Manifest expected-inventory descriptors use the explicitly defined `(object_type, object_name)` sort key. No generic array sorting rule is implied. |

## 6. Explicitly blocked or not evidenced

| Requirement / claim | Current evidence | Disposition |
|---|---|---|
| Positive full-VALID acceptance of a semantically complete Manifest/Report/Authorization bundle | No approved complete G1/G2/G3/G4/G5/G6/G7/G10 registries/trust sources | **Blocked by design**; keep fail-closed. |
| Full G1/G2/G3/G4/G5/G6/G7/G10 semantic membership and authority | Structural validators reject or stop at unsupported required components; no registry implementation in this scope | **Blocked / separate gates**. |
| Trusted Authorization signer/approver identity, signature/attestation validation, revocation and trusted expiry | Shape/binding tests only; no approved G6/G7 trust/time source | **Not implemented / blocked**. |
| External supervisor wall-clock deadline and memory ceiling enforcement | No external supervisor integration test or telemetry fixture in the three focused modules | **Not evidenced here**; core interruption propagation is not a substitute. |
| Supervisor diagnostic/telemetry lifecycle | No supervisor adapter/telemetry test identified | **Not evidenced**. |
| Exhaustive RFC 8785 conformance beyond the adopted integer-only domain and the fixed vectors | Focused canonicalization tests and pinned oracle for three G8 vectors | **Partial evidence**, not universal conformance certification. |
| Complete exhaustive Amendment 2 clause-by-clause source-to-code audit | Prior implementation and review records exist; this matrix indexes named regressions, not every validator branch against every source clause | **Not certified by this matrix**. |
| Every possible nested malformed schema combination | Numerous exact-shape and invariant tests; not a combinatorial proof of all payload permutations | **Partial evidence**. |
| Live DB, snapshot, backup, WAL/SHM, SQL, ORM, migration or Recovery behavior | Explicitly excluded from Task 038 Milestone A | **Out of scope and unauthorized**. |

## 7. Criterion 8 closure assessment

Criterion 8 has the following evidence components:

1. **Negative/regression fixtures:** substantial direct coverage exists for strict parser failures, envelope integrity, G8 vectors/mutations, G9 production limits, closed-world payload structures, backup/history invariants, cross-artifact mismatches, raw-bundle orchestration, and V07/V10/V14 targeted regressions.
2. **Implementation documentation:** an implementation note exists and documents the profile, diagnostic IDs, scope, exclusions and owner command. This matrix now supplies exact test-name traceability for the current inventory.
3. **Explicit limitations:** limitations are documented here and in the implementation note/review; unsupported semantic registries and supervisor responsibilities are not disguised as successful validation.
4. **Exact owner command:** recorded above and in the Master Packet.
5. **Owner execution:** 181 passed in 20.54s is recorded as owner-reported evidence for the focused three-module command.

**Closure recommendation:** Criterion 8's literal acceptance wording is limited to negative/regression fixtures, implementation documentation, explicit limitations, and the exact owner test command. The current repository now has all four: direct named negative/regression fixtures mapped in §§4–5; the implementation note and this exact index; explicit fail-closed and out-of-scope limitations; and the exact three-module command with owner-reported 181-pass execution. V01 positive full-VALID remains blocked, but a positive full-VALID fixture is not a negative/regression fixture and must not be fabricated; the direct V01 fail-closed regression documents the applicable behavior. V02/V03 structural-only coverage matches the artifact-only Milestone A boundary. External supervisor deadline/memory enforcement and telemetry belong to the separate G9/supervisor acceptance obligations (notably criterion 6), and should not be used to hold criterion 8 open unless the official criterion wording is amended. The matrix is not a complete Amendment 2 clause-to-code certification, but criterion 8 does not state that as its acceptance deliverable. Therefore **recommend close criterion 8 independently**, while keeping the other seven criteria and Task 038 status unchanged pending the formal Master Packet reconciliation.

## 8. Recommended next action

Do not add more tests merely to increase the count. The next useful outcome is a **criterion-8 acceptance decision against its exact wording**: determine whether external supervisor evidence is a mandatory criterion-8 fixture or a separately tracked G9 dependency, then either (a) define and implement the smallest approved supervisor contract/test boundary, or (b) explicitly record that criterion 8 accepts core interruption-propagation evidence while supervisor integration remains a separate blocked dependency. Do not change Task 038's 0/8 status until that decision and the remaining criterion evidence are reconciled in the official Master Packet.

---
**Authority reminder:** This file is an evidence index only. It does not change the Database Master Packet, Task 038's formal status, the eight-criterion score, or any authorization boundary.
