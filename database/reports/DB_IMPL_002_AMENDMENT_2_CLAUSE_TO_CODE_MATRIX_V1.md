# DB-IMPL-002 — DB-DES-039 Amendment 2 Clause-to-Code Matrix V1

**Date:** 2026-12-12  
**Status:** Non-authoritative evidence matrix; current owner verification recorded 2026-12-12 (204 passed)  
**Authority:** Database Master Packet is the sole authority for Task 038 criterion status.  
**Scope:** Amendment 2 §§14.1–14.10 structural contract mapping for Task 038 / DB-IMPL-002. This matrix does not claim G1–G7/G10 registry closure, semantic SQLite verification, authorization, or Recovery.

## 1. Clause-to-code mapping

| Amendment 2 clause | Implementation location | Regression evidence | Disposition / boundary |
|---|---|---|---|
| §14.1 typed JSON algebra | `_typed_value`; strict parser and G9 limits | `test_history_raw_rows_reject_non_json_typed_float`; parser tests for duplicate keys, float/exponent/non-finite values, UTF-8/BOM | Structural typed-value algebra implemented. Values remain opaque; never executed as SQL, path, or expression. |
| §14.2 seven-object taxonomy | `_validate_manifest`; `_validate_canonical_definition` branches for table/index/trigger/view/sequence/virtual_table/shadow_table | `test_simple_canonical_object_definitions_have_closed_world_shapes`; `test_index_canonical_definition_preserves_raw_catalog_term_metadata`; `test_virtual_table_module_identity_must_match_declared_module`; attachment regressions | Closed-world structural shapes implemented. G3/G10 trust/capability semantics remain unsupported and fail closed. |
| §14.3 table constraints | table branch in `_validate_canonical_definition` | `test_table_unique_constraint_columns_must_match_ordered_key_terms`; `test_table_foreign_key_child_columns_must_match_declared_columns_and_pairs`; `test_table_primary_key_ordinals_must_be_contiguous_and_match_constraint`; `test_table_initially_deferred_requires_deferrable_foreign_key` | Structural columns, ordinals, constraint variants, ordered terms, FK actions and cross-references enforced. DDL parsing and PRAGMA/DDL reconciliation remain G4 work, not claimed here. |
| §14.4 index/trigger/view/raw DDL | index/trigger/view branches in `_validate_canonical_definition` | `test_index_terms_reject_cross_class_duplicate_or_reordered_raw_seqno`; `test_index_expression_marker_requires_expression_semantics`; `test_index_partial_flag_and_predicate_presence_must_agree`; `test_index_unknown_origin_is_preserved_without_coercion`; `test_index_rowid_marker_requires_null_name`; parameterized trigger/view shape in `test_simple_canonical_object_definitions_have_closed_world_shapes` | Raw metadata is preserved; unknown index origin is not coerced. Semantic DDL parser profiles remain G4 and fail closed. |
| §14.5 variance schema | `_validate_variances` | `test_manifest_validates_variance_scalar_types_before_g4_registry_gate`; `test_manifest_rejects_variance_field_path_that_is_not_dot_separated_identifiers`; `test_manifest_rejects_variance_value_type_mismatch` | Scalar types, exact field-path grammar, uniqueness and value typing are structural. Versioned field-path allowlist and comparator semantics remain G4; nonempty unsupported variance paths fail closed. |
| §14.6 data-invariant query registry | Manifest data-invariant shape validation and Report data-result schema | `test_report_exact_match_rejects_not_run_data_invariant_result`; `test_report_exact_match_rejects_failed_data_invariant` | Structural references/results are typed. G2 query/parameter/result/read-only registry is not present; unsupported nonempty invariants do not become valid. |
| §14.7 Report result schemas | `_validate_report`: object results, data results, integrity rows, limitations and match-result gates | `test_report_raw_capture_digest_must_match_canonical_json_jcs_bytes`; `test_report_integrity_check_pass_requires_exact_ok_row`; `test_report_integrity_check_fail_requires_non_ok_result_rows`; `test_report_foreign_key_pass_requires_empty_rows`; `test_report_foreign_key_fail_requires_preserved_violation_row`; `test_report_exact_match_requires_every_object_result_to_match`; `test_report_exact_match_rejects_failed_data_invariant`; `test_report_not_checked_object_result_requires_matching_limitation`; `test_report_limitations_are_closed_world_and_unique`; `test_report_explained_variance_requires_matching_variance_evidence` | Closed-world typed results and key cross-field consistency enforced. Semantic object/query execution remains registry-gated. |
| §14.8 history observation | `_validate_history_observation` | `test_history_raw_rows_preserve_duplicate_versions_and_malformed_values`; `test_history_classification_rejects_duplicate_or_malformed_raw_rows`; `test_history_clean_classification_accepts_unique_well_formed_rows`; `test_history_raw_rows_reject_noncontiguous_ordinals_and_bad_projection`; `test_history_raw_rows_verify_canonical_digest_and_row_count`; `test_history_parsed_projection_cannot_omit_a_parseable_raw_row` | Raw rows and duplicates preserved; parsed projection is complete and ordered; duplicate/malformed rows require partial/unknown classification. Actual query ORDER BY behavior is producer/runtime evidence, not proven by artifact validation alone. |
| §14.9 raw capture and backup set | `_validate_report` raw-capture digest checks; `_validate_backup_set` and Report snapshot binding | `test_report_raw_capture_digest_must_match_canonical_json_jcs_bytes`; `test_backup_set_validates_main_db_and_explicit_absent_sidecar`; `test_backup_set_rejects_missing_main_db`; `test_backup_set_rejects_absent_sidecar_with_digest_fields`; `test_backup_set_rejects_role_order_and_manifest_digest_mismatch`; `test_backup_set_rejects_duplicate_roles_and_missing_present_member_digest` | Structural descriptor, role, ordering, presence and digest checks implemented. G5 backup-method and snapshot-consistency evidence registry remains external and fail-closed. |
| §14.10 digest and cross-artifact bindings | envelope digest in `recovery_artifacts.py`; G8 composite digest; Report→Manifest and Authorization→Report/Manifest binding functions | `test_report_manifest_reference_matches_exact_supplied_manifest`; stale/tampered Report→Manifest cases; `test_authorization_structural_bindings_match_supplied_report_and_manifest`; mismatch parameterization; raw-bundle integration tests; G8 vector suite | Approved envelope/G8 structural digest and binding path implemented. Structural binding is not trusted identity, approval, or execution authority. |

## 2. Amendment 2 precedence and fail-closed interpretation

- Payload objects are validated against exact member sets and typed values; unknown members and missing required members are rejected.
- Required components whose independent registry/profile is absent are not accepted by placeholder values. They remain explicitly unsupported (G1–G7/G10 as applicable).
- Structural canonical-definition shape does not imply DDL parsing, semantic equality, module trust, data-invariant execution, backup consistency, trusted approver identity, or expiry validation.
- Successful cross-artifact comparison returns only the structural binding result. It does not return full `VALID`, authorization, or Recovery permission.
- The raw-input bundle entry point is the supported parse-then-bind path. Lower-level mapping functions remain available for internal tests and callers; they do not themselves establish a raw-input boundary.

## 3. Latest structural corrections in Cycle 02

The following corrections were made after the earlier B08 traceability snapshot:

1. History classification now rejects clean/legacy classifications when raw history contains duplicate parsed versions or malformed rows.
2. Report limitations now have a closed-world schema and unique IDs; each `NOT_CHECKED` object result must match a distinct limitation by diagnostic code.
3. `EXACT_MATCH` requires all object results MATCH, all data-invariant/integrity results PASS, and an EXACT baseline. `EXPLAINED_VARIANCE` has a similarly bounded result set.
4. Integrity-check PASS requires exact `["ok"]`; foreign-key PASS requires no rows and FAIL requires at least one preserved violation row.
5. Table primary-key ordinal metadata is cross-checked against the ordered PRIMARY_KEY constraint; invalid FK deferral combinations are rejected.
6. Unknown SQLite index-origin strings are preserved verbatim rather than coerced into known values.

Latest remote blobs at matrix creation:
- `src/preflight/recovery_artifact_schemas_v1.py`: `9d2b331e4ad8a4826950c10767eecf174a7008c6`
- `src/tests/test_recovery_artifact_schemas_v1.py`: `1ec5c33aa11d8486eafc11e43ec1f825d440dde8`

## 4. Owner verification and disposition

The owner reported **204 passed in 19.57s** for the exact focused command below after syncing the current code and test revisions. The assistant did not run tests. This verifies the mapped Parser/Schema/Resource-Boundary regression collection, not the full project or deployment supervisor integration.

Exact owner command:

```powershell
.\.venv\Scripts\python.exe -m pytest -q src\tests\test_recovery_artifact_parser.py src\tests\test_recovery_artifact_schemas_v1.py src\tests\test_recovery_artifact_resource_boundaries_v1.py
```

Following that owner run and the scope review in `DB_IMPL_002_CRITERIA_6_7_SCOPE_REASSESSMENT_V1.md`, criteria 2, 6 and 7 are accepted as DONE under the literal artifact-only Task 038 criteria. Criterion 8 was already DONE under Master Packet §9.219. Master Packet §9.220 is the sole formal authority and records Task 038 as DONE, 8/8. External supervisor deployment, semantic registries, trusted Authorization and Recovery remain outside Task 038 and are not claimed.
