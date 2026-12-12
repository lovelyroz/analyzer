"""Closed-world payload-schema tests for Recovery Artifact V1 (synthetic only)."""
import hashlib
import json

import pytest

from src.preflight.recovery_artifacts import ArtifactInputError, canonical_json_bytes, composite_digest, envelope_digest
from src.preflight.recovery_artifact_schemas_v1 import (
    _validate_backup_set,
    _UnsupportedComponent,
    _validate_history_observation,
    _validate_canonical_definition,
    _validate_manifest,
    _validate_report,
    validate_artifact_structure,
    validate_report_manifest_binding,
    validate_authorization_artifact_binding,
    validate_artifact_bundle,
)


def _table_canonical_definition():
    return {
        "columns": [{
            "ordinal": 0, "name": "id", "declared_type": "INTEGER", "not_null": True,
            "default_sql": None, "primary_key_ordinal": 1, "hidden_code": 0,
            "collation": None, "generated_kind": "NONE",
        }],
        "constraints": [{
            "ordinal": 0, "kind": "PRIMARY_KEY", "raw_sql": "PRIMARY KEY(id)",
            "columns": ["id"], "name": None,
            "details": {
                "conflict_clause": None,
                "key_terms": [{
                    "ordinal": 0, "column_name": "id", "collation": None, "descending": False,
                }],
            },
        }],
        "without_rowid": False,
        "strict": False,
        "raw_sql": "CREATE TABLE synthetic(id INTEGER PRIMARY KEY)",
    }


def _manifest_artifact():
    payload = {
        "manifest_id": "manifest-test-1",
        "manifest_version": "1.0.0",
        "status": "DRAFT",
        "target_lineage": "CLEAN_V1",
        "source_evidence": [{
            "evidence_id": "evidence-1",
            "kind": "source_control_commit",
            "locator": "synthetic:commit:abc",
            "sha256": "a" * 64,
            "captured_at_utc": "2026-12-11T00:00:00Z",
            "provenance_note": "Synthetic fixture only",
        }],
        "sqlite_compatibility": {
            "minimum_version": "3.37.0",
            "maximum_version": None,
            "required_compile_options": [],
            "forbidden_compile_options": [],
            "required_capabilities": [],
        },
        "canonicalization": {
            "profile_id": "synthetic-profile-v1",
            "profile_version": "1.0.0",
            "algorithm": "RFC8785-JCS",
            "inventory_algorithm": "synthetic-inventory-v1",
            "object_digest_algorithm": "SHA-256",
            "object_domain_prefix": "ANALYZER-SQLITE-OBJECT-V1\n",
        },
        "expected_inventory": {
            "objects": [{
                "object_type": "table",
                "object_name": "synthetic_forbidden_table",
                "attached_to": None,
                "requiredness": "FORBIDDEN",
                "canonical_definition": None,
                "definition_sha256": None,
                "variance_policy": "EXACT_ONLY",
                "allowed_variances": [],
            }],
            "unknown_object_policy": "REJECT_UNLESS_EXPLICITLY_LISTED",
        },
        "data_invariants": [],
        "integrity_baseline": {
            "integrity_check_expected": ["ok"],
            "foreign_key_check_expected": [],
            "comparison_policy": "EXACT",
            "baseline_id": "synthetic-baseline-v1",
        },
        "postconditions": [],
        "recovery_scope": {
            "target_lineage": "CLEAN_V1",
            "operations": [{
                "operation_id": "operation-1",
                "operation_type": "SYNTHETIC_NON_EXECUTING",
                "target_objects": ["synthetic_forbidden_table"],
                "inputs": {},
                "preconditions": [],
                "postconditions": [],
                "description": "Synthetic fixture only",
            }],
            "forbidden_operations": [
                "DELETE_UNKNOWN_OBJECT",
                "INFER_MIGRATION_HISTORY",
                "INSERT_SYNTHETIC_HISTORY",
                "OVERWRITE_SOURCE_BACKUP",
            ],
        },
        "backup_restore": {
            "restore_plan_id": "restore-plan-1",
            "backup_method_id": "synthetic-method-v1",
            "wal_policy": "SQLITE_CONSISTENT_SNAPSHOT_REQUIRED",
            "backup_retention": "synthetic-retention-v1",
            "restore_method_id": "synthetic-restore-v1",
            "rollback_required": True,
            "source_backup_immutable": True,
        },
        "verifier_requirement": {
            "verifier_id": "synthetic-verifier",
            "minimum_version": "1.0.0",
            "accepted_build_sha256": ["b" * 64],
            "capability_profile_id": "synthetic-capabilities-v1",
        },
        "approval_policy": {
            "required_approver_count": 1,
            "allowed_identity_schemes": ["synthetic-scheme"],
            "variance_approval_required": True,
            "approval_scope": "EXACT_SNAPSHOT_AND_OPERATION_SET",
        },
    }
    artifact = {
        "artifact_type": "recovery_manifest",
        "schema_version": "1.0.0",
        "artifact_id": "synthetic-artifact-1",
        "created_at_utc": "2026-12-11T00:00:00Z",
        "producer": {
            "tool_name": "synthetic-test",
            "tool_version": "1.0",
            "build_id": "test-build",
            "build_sha256": "c" * 64,
            "source_revision": None,
            "runtime_id": None,
        },
        "payload": payload,
        "integrity": {
            "algorithm": "SHA-256",
            "canonicalization": "RFC8785-JCS",
            "canonicalization_version": "1",
            "digest_scope": "ENVELOPE_WITHOUT_TOP_LEVEL_INTEGRITY",
            "digest": "0" * 64,
        },
    }
    artifact["integrity"]["digest"] = envelope_digest(artifact)
    return artifact


def test_manifest_complete_synthetic_structure_fails_closed_without_gate_registries():
    with pytest.raises(ArtifactInputError) as caught:
        validate_artifact_structure(_manifest_artifact())
    assert caught.value.check_id == "UNSUPPORTED_SCHEMA_COMPONENT"


def test_v14_expected_inventory_objects_must_follow_the_explicit_source_sort_key():
    artifact = _manifest_artifact()
    first = artifact["payload"]["expected_inventory"]["objects"][0]
    second = dict(first)
    second["object_name"] = "aaa_synthetic_object"
    artifact["payload"]["expected_inventory"]["objects"] = [first, second]

    with pytest.raises(ArtifactInputError) as caught:
        _validate_manifest(artifact["payload"])

    assert caught.value.check_id == "INVALID_ARTIFACT_SCHEMA"
    assert "sorted by (object_type, object_name)" in caught.value.detail


def test_manifest_payload_rejects_unknown_security_critical_member():
    artifact = _manifest_artifact()
    artifact["payload"]["unreviewed_extension"] = True
    artifact["integrity"]["digest"] = envelope_digest(artifact)
    with pytest.raises(ArtifactInputError) as caught:
        validate_artifact_structure(artifact)
    assert caught.value.check_id == "INVALID_ARTIFACT_SCHEMA"


def test_manifest_payload_rejects_missing_required_member():
    artifact = _manifest_artifact()
    del artifact["payload"]["backup_restore"]
    artifact["integrity"]["digest"] = envelope_digest(artifact)
    with pytest.raises(ArtifactInputError) as caught:
        validate_artifact_structure(artifact)
    assert caught.value.check_id == "INVALID_ARTIFACT_SCHEMA"


def test_manifest_canonical_definition_fails_closed_without_g4_parser_profile():
    artifact = _manifest_artifact()
    descriptor = artifact["payload"]["expected_inventory"]["objects"][0]
    descriptor["requiredness"] = "REQUIRED"
    descriptor["canonical_definition"] = _table_canonical_definition()
    descriptor["definition_sha256"] = "d" * 64
    artifact["integrity"]["digest"] = envelope_digest(artifact)
    with pytest.raises(ArtifactInputError) as caught:
        validate_artifact_structure(artifact)
    assert caught.value.check_id == "UNSUPPORTED_SCHEMA_COMPONENT"


def test_table_canonical_definition_rejects_unknown_column_members():
    definition = _table_canonical_definition()
    definition["columns"][0]["surprise"] = True
    with pytest.raises(ArtifactInputError, match="unknown members"):
        _validate_canonical_definition("table", definition, "synthetic")


def test_table_canonical_definition_rejects_duplicate_declared_column_names():
    definition = _table_canonical_definition()
    duplicate = dict(definition["columns"][0])
    duplicate["ordinal"] = 1
    definition["columns"].append(duplicate)
    with pytest.raises(ArtifactInputError, match="column names must be unique"):
        _validate_canonical_definition("table", definition, "synthetic")


def test_table_unique_constraint_columns_must_match_ordered_key_terms():
    definition = _table_canonical_definition()
    definition["columns"][0]["primary_key_ordinal"] = 0
    definition["raw_sql"] = "CREATE TABLE synthetic(id INTEGER, UNIQUE(id))"
    definition["constraints"] = [{
        "ordinal": 0, "kind": "UNIQUE", "raw_sql": "UNIQUE(id)",
        "columns": ["id"], "name": None,
        "details": {
            "conflict_clause": None,
            "key_terms": [{
                "ordinal": 0, "column_name": "id", "collation": None, "descending": False,
            }],
        },
    }]
    _validate_canonical_definition("table", definition, "synthetic")
    definition["constraints"][0]["columns"] = []
    with pytest.raises(ArtifactInputError, match="ordered key_terms column projection"):
        _validate_canonical_definition("table", definition, "synthetic")


def test_table_foreign_key_child_columns_must_match_declared_columns_and_pairs():
    definition = _table_canonical_definition()
    definition["columns"][0]["primary_key_ordinal"] = 0
    definition["raw_sql"] = "CREATE TABLE synthetic(id INTEGER, FOREIGN KEY(id) REFERENCES parent(id))"
    definition["constraints"] = [{
        "ordinal": 0, "kind": "FOREIGN_KEY", "raw_sql": "FOREIGN KEY(id) REFERENCES parent(id)",
        "columns": ["id"], "name": None,
        "details": {
            "parent_table": "parent",
            "column_pairs": [{
                "ordinal": 0, "child_column": "id", "parent_column": "id",
            }],
            "on_update": "NO ACTION", "on_delete": "NO ACTION", "match_name": None,
            "deferrable": False, "initially_deferred": False,
        },
    }]
    _validate_canonical_definition("table", definition, "synthetic")
    definition["constraints"][0]["details"]["column_pairs"][0]["child_column"] = "missing"
    with pytest.raises(ArtifactInputError, match="declared child-table column"):
        _validate_canonical_definition("table", definition, "synthetic")



def test_table_primary_key_ordinals_must_be_contiguous_and_match_constraint():
    definition = _table_canonical_definition()
    definition["columns"][0]["primary_key_ordinal"] = 2
    with pytest.raises(ArtifactInputError, match="unique and contiguous from one"):
        _validate_canonical_definition("table", definition, "synthetic")

    definition = _table_canonical_definition()
    definition["columns"][0]["primary_key_ordinal"] = 1
    definition["constraints"] = [{
        "ordinal": 0, "kind": "PRIMARY_KEY", "raw_sql": "PRIMARY KEY(id)",
        "columns": ["id"], "name": None,
        "details": {
            "conflict_clause": None,
            "key_terms": [{
                "ordinal": 0, "column_name": "id", "collation": None, "descending": False,
            }],
        },
    }]
    _validate_canonical_definition("table", definition, "synthetic")
    second_column = dict(definition["columns"][0])
    second_column["ordinal"] = 1
    second_column["name"] = "other"
    second_column["primary_key_ordinal"] = 0
    definition["columns"].append(second_column)
    definition["constraints"][0]["details"]["key_terms"][0]["column_name"] = "other"
    definition["constraints"][0]["columns"] = ["other"]
    with pytest.raises(ArtifactInputError, match="PRIMARY_KEY key_terms must agree"):
        _validate_canonical_definition("table", definition, "synthetic")


def test_table_initially_deferred_requires_deferrable_foreign_key():
    definition = _table_canonical_definition()
    definition["columns"][0]["primary_key_ordinal"] = 0
    definition["raw_sql"] = "CREATE TABLE synthetic(id INTEGER, FOREIGN KEY(id) REFERENCES parent(id) DEFERRABLE INITIALLY DEFERRED)"
    definition["constraints"] = [{
        "ordinal": 0, "kind": "FOREIGN_KEY", "raw_sql": "FOREIGN KEY(id) REFERENCES parent(id) DEFERRABLE INITIALLY DEFERRED",
        "columns": ["id"], "name": None,
        "details": {
            "parent_table": "parent",
            "column_pairs": [{
                "ordinal": 0, "child_column": "id", "parent_column": "id",
            }],
            "on_update": "NO ACTION", "on_delete": "NO ACTION", "match_name": None,
            "deferrable": False, "initially_deferred": True,
        },
    }]
    with pytest.raises(ArtifactInputError, match="cannot be true when deferrable is false"):
        _validate_canonical_definition("table", definition, "synthetic")


@pytest.mark.parametrize("kind,definition", [
    ("view", {"raw_sql": "CREATE VIEW v AS SELECT 1", "select_sql": "SELECT 1"}),
    ("sequence", {"table_name": "synthetic", "sequence_value": 3}),
    ("trigger", {
        "attached_table": "synthetic",
        "timing": "AFTER",
        "event": "UPDATE",
        "update_of_columns": ["value", "status"],
        "when_sql": "NEW.value > 0",
        "body_sql": "UPDATE audit SET changed = 1",
        "raw_sql": "CREATE TRIGGER synthetic_trigger AFTER UPDATE ON synthetic",
    }),
    ("virtual_table", {
        "module_name": "synthetic_module", "module_arguments_raw": "arg",
        "create_sql_raw": "CREATE VIRTUAL TABLE v USING synthetic_module(arg)",
        "module_identity": {
            "module_name": "synthetic_module", "implementation_id": None,
            "implementation_version": None, "safe_read_profile_id": None,
            "trusted_registration_evidence_id": None,
        },
    }),
    ("shadow_table", {
        "owning_virtual_table": "v", "module_name": "synthetic_module",
        "classification_source": "TABLE_LIST", "raw_sql": None, "observed_columns": [],
    }),
])
def test_simple_canonical_object_definitions_have_closed_world_shapes(kind, definition):
    _validate_canonical_definition(kind, definition, "synthetic")


def test_index_canonical_definition_preserves_raw_catalog_term_metadata():
    definition = {
        "unique": False, "origin": "c", "partial": False,
        "key_terms": [{
            "ordinal": 0, "seqno": 0, "cid": 0, "term_kind": "COLUMN",
            "name": "id", "expression_sql": None, "collation": "BINARY",
            "descending": False, "is_key": True, "desc": False, "key": True,
        }],
        "auxiliary_terms": [{
            "ordinal": 0, "seqno": 1, "cid": -1, "term_kind": "COLUMN",
            "name": None, "expression_sql": None, "collation": "BINARY",
            "descending": False, "is_key": False, "desc": False, "key": False,
        }], "where_sql": None, "raw_sql": "CREATE INDEX ix ON t(id)",
    }
    _validate_canonical_definition("index", definition, "synthetic")
    definition["key_terms"][0]["desc"] = True
    with pytest.raises(ArtifactInputError, match="raw desc metadata"):
        _validate_canonical_definition("index", definition, "synthetic")


def test_index_terms_reject_cross_class_duplicate_or_reordered_raw_seqno():
    definition = {
        "unique": False, "origin": "c", "partial": False,
        "key_terms": [{
            "ordinal": 0, "seqno": 0, "cid": 0, "term_kind": "COLUMN",
            "name": "id", "expression_sql": None, "collation": "BINARY",
            "descending": False, "is_key": True, "desc": False, "key": True,
        }],
        "auxiliary_terms": [{
            "ordinal": 0, "seqno": 0, "cid": -1, "term_kind": "COLUMN",
            "name": None, "expression_sql": None, "collation": "BINARY",
            "descending": False, "is_key": False, "desc": False, "key": False,
        }], "where_sql": None, "raw_sql": "CREATE INDEX ix ON t(id)",
    }
    with pytest.raises(ArtifactInputError, match="globally increasing raw seqno"):
        _validate_canonical_definition("index", definition, "synthetic")


def test_index_expression_marker_requires_expression_semantics():
    definition = {
        "unique": False, "origin": "c", "partial": False,
        "key_terms": [{
            "ordinal": 0, "seqno": 0, "cid": -2, "term_kind": "COLUMN",
            "name": None, "expression_sql": "lower(name)", "collation": "BINARY",
            "descending": False, "is_key": True, "desc": False, "key": True,
        }],
        "auxiliary_terms": [], "where_sql": None, "raw_sql": "CREATE INDEX ix ON t(lower(name))",
    }
    with pytest.raises(ArtifactInputError, match="cid=-2 expression marker"):
        _validate_canonical_definition("index", definition, "synthetic")
    definition["key_terms"][0]["term_kind"] = "EXPRESSION"
    _validate_canonical_definition("index", definition, "synthetic")



def test_index_rowid_marker_requires_null_name():
    definition = {
        "unique": False, "origin": "c", "partial": False,
        "key_terms": [{
            "ordinal": 0, "seqno": 0, "cid": -1, "term_kind": "COLUMN",
            "name": "rowid", "expression_sql": None, "collation": "BINARY",
            "descending": False, "is_key": True, "desc": False, "key": True,
        }],
        "auxiliary_terms": [], "where_sql": None, "raw_sql": "CREATE INDEX ix ON t(id)",
    }
    with pytest.raises(ArtifactInputError, match="column/rowid cid metadata"):
        _validate_canonical_definition("index", definition, "synthetic")


def test_index_partial_flag_and_predicate_presence_must_agree():
    definition = {
        "unique": False, "origin": "c", "partial": True,
        "key_terms": [{
            "ordinal": 0, "seqno": 0, "cid": 0, "term_kind": "COLUMN",
            "name": "id", "expression_sql": None, "collation": "BINARY",
            "descending": False, "is_key": True, "desc": False, "key": True,
        }],
        "auxiliary_terms": [], "where_sql": None, "raw_sql": "CREATE INDEX ix ON t(id)",
    }
    with pytest.raises(ArtifactInputError, match="must agree with presence of where_sql"):
        _validate_canonical_definition("index", definition, "synthetic")
    definition["where_sql"] = "id > 0"
    _validate_canonical_definition("index", definition, "synthetic")


def test_index_constraint_origin_requires_unique_flag():
    definition = {
        "unique": False, "origin": "u", "partial": False,
        "key_terms": [{
            "ordinal": 0, "seqno": 0, "cid": 0, "term_kind": "COLUMN",
            "name": "id", "expression_sql": None, "collation": "BINARY",
            "descending": False, "is_key": True, "desc": False, "key": True,
        }],
        "auxiliary_terms": [], "where_sql": None, "raw_sql": "CREATE UNIQUE INDEX ix ON t(id)",
    }
    with pytest.raises(ArtifactInputError, match="constraint-origin indexes must be unique"):
        _validate_canonical_definition("index", definition, "synthetic")


def test_index_unknown_origin_is_preserved_without_coercion():
    definition = {
        "unique": False, "origin": "future-origin", "partial": False,
        "key_terms": [{
            "ordinal": 0, "seqno": 0, "cid": 0, "term_kind": "COLUMN",
            "name": "id", "expression_sql": None, "collation": "BINARY",
            "descending": False, "is_key": True, "desc": False, "key": True,
        }],
        "auxiliary_terms": [], "where_sql": None, "raw_sql": "CREATE INDEX ix ON t(id)",
    }
    _validate_canonical_definition("index", definition, "synthetic")
    assert definition["origin"] == "future-origin"


def test_virtual_table_module_identity_must_match_declared_module():
    definition = {
        "module_name": "synthetic_module", "module_arguments_raw": "",
        "create_sql_raw": "CREATE VIRTUAL TABLE v USING synthetic_module",
        "module_identity": {
            "module_name": "different_module", "implementation_id": None,
            "implementation_version": None, "safe_read_profile_id": None,
            "trusted_registration_evidence_id": None,
        },
    }
    with pytest.raises(ArtifactInputError, match="must match module_name"):
        _validate_canonical_definition("virtual_table", definition, "synthetic")


def test_manifest_rejects_attachment_for_non_index_or_trigger_object():
    artifact = _manifest_artifact()
    descriptor = artifact["payload"]["expected_inventory"]["objects"][0]
    descriptor["attached_to"] = "synthetic_parent"
    with pytest.raises(ArtifactInputError) as caught:
        _validate_manifest(artifact["payload"])
    assert caught.value.check_id == "INVALID_ARTIFACT_SCHEMA"


def test_manifest_index_attachment_must_resolve_to_an_inventoried_table():
    artifact = _manifest_artifact()
    objects = artifact["payload"]["expected_inventory"]["objects"]
    objects.append({
        "object_type": "index", "object_name": "synthetic_index",
        "attached_to": "missing_table", "requiredness": "FORBIDDEN",
        "canonical_definition": None, "definition_sha256": None,
        "variance_policy": "EXACT_ONLY", "allowed_variances": [],
    })
    objects.sort(key=lambda item: (item["object_type"].encode("utf-8"), item["object_name"].encode("utf-8")))
    with pytest.raises(ArtifactInputError, match="must reference an inventoried table"):
        _validate_manifest(artifact["payload"])


def test_manifest_accepts_index_attachment_to_inventoried_table_before_registry_gate():
    artifact = _manifest_artifact()
    objects = artifact["payload"]["expected_inventory"]["objects"]
    objects.append({
        "object_type": "index", "object_name": "synthetic_index",
        "attached_to": "synthetic_forbidden_table", "requiredness": "FORBIDDEN",
        "canonical_definition": None, "definition_sha256": None,
        "variance_policy": "EXACT_ONLY", "allowed_variances": [],
    })
    objects.sort(key=lambda item: (item["object_type"].encode("utf-8"), item["object_name"].encode("utf-8")))
    with pytest.raises(_UnsupportedComponent):
        _validate_manifest(artifact["payload"])


def test_manifest_validates_variance_scalar_types_before_g4_registry_gate():
    artifact = _manifest_artifact()
    descriptor = artifact["payload"]["expected_inventory"]["objects"][0]
    descriptor["variance_policy"] = "ALLOWLISTED_VARIANCE"
    descriptor["allowed_variances"] = [{
        "variance_id": "variance-1",
        "field_path": "columns.declared_type",
        "value_type": "STRING",
        "expected_value": "INTEGER",
        "allowed_values": ["INT"],
        "rationale": "Synthetic structural fixture",
    }]
    artifact["integrity"]["digest"] = envelope_digest(artifact)
    with pytest.raises(ArtifactInputError) as caught:
        validate_artifact_structure(artifact)
    assert caught.value.check_id == "UNSUPPORTED_SCHEMA_COMPONENT"
    assert "field-path allowlist" in str(caught.value)


def test_manifest_rejects_variance_field_path_that_is_not_dot_separated_identifiers():
    artifact = _manifest_artifact()
    descriptor = artifact["payload"]["expected_inventory"]["objects"][0]
    descriptor["variance_policy"] = "ALLOWLISTED_VARIANCE"
    descriptor["allowed_variances"] = [{
        "variance_id": "variance-1", "field_path": "columns[0].not_null",
        "value_type": "BOOLEAN", "expected_value": True, "allowed_values": [False],
        "rationale": "Synthetic malformed fixture",
    }]
    with pytest.raises(ArtifactInputError) as caught:
        _validate_manifest(artifact["payload"])
    assert caught.value.check_id == "INVALID_ARTIFACT_SCHEMA"
    assert "dot-separated identifier" in caught.value.detail


def test_manifest_rejects_variance_value_type_mismatch():
    artifact = _manifest_artifact()
    descriptor = artifact["payload"]["expected_inventory"]["objects"][0]
    descriptor["variance_policy"] = "ALLOWLISTED_VARIANCE"
    descriptor["allowed_variances"] = [{
        "variance_id": "variance-1",
        "field_path": "columns.not_null",
        "value_type": "BOOLEAN",
        "expected_value": 1,
        "allowed_values": [False],
        "rationale": "Synthetic malformed fixture",
    }]
    with pytest.raises(ArtifactInputError) as caught:
        _validate_manifest(artifact["payload"])
    assert caught.value.check_id == "INVALID_ARTIFACT_SCHEMA"


def test_authorization_type_never_returns_authorized_or_valid_from_envelope_only():
    artifact = _manifest_artifact()
    artifact["artifact_type"] = "recovery_authorization"
    artifact["payload"] = {}
    artifact["integrity"]["digest"] = envelope_digest(artifact)
    with pytest.raises(ArtifactInputError) as caught:
        validate_artifact_structure(artifact)
    assert caught.value.check_id == "INVALID_ARTIFACT_SCHEMA"


def _backup_snapshot():
    members = [
        {"role": "MAIN_DB", "logical_name": "main.db", "present": True, "byte_length": 1024, "sha256": "a" * 64},
        {"role": "SHM", "logical_name": "main.db-shm", "present": False},
        {"role": "WAL", "logical_name": "main.db-wal", "present": True, "byte_length": 256, "sha256": "b" * 64},
    ]
    manifest = {"backup_set_id": "backup-set-1", "members": members}
    return {
        "backup_set_id": "backup-set-1",
        "members": members,
        "set_manifest_sha256": hashlib.sha256(canonical_json_bytes(manifest)).hexdigest(),
    }


def _history_observation():
    raw_rows = [
        {"row_ordinal": 0, "version_value": 1, "migration_name_value": "init"},
        {"row_ordinal": 1, "version_value": 1, "migration_name_value": "init"},
        {"row_ordinal": 2, "version_value": "malformed", "migration_name_value": None},
    ]
    for row in raw_rows:
        row["raw_row_sha256"] = hashlib.sha256(canonical_json_bytes(row)).hexdigest()
    return {
        "table_present": True,
        "table_schema_sql": "CREATE TABLE synthetic_history(version, migration_name)",
        "row_count": 3,
        "raw_rows": raw_rows,
        "parsed_rows": [
            {"raw_row_ordinal": 0, "version": 1, "migration_name": "init"},
            {"raw_row_ordinal": 1, "version": 1, "migration_name": "init"},
        ],
        "read_status": "READ",
        "classification": "HISTORY_PARTIAL_OR_MALFORMED",
        "legacy_prefix_evidence_ids": [],
        "diagnostic_code": "SYNTHETIC_MALFORMED_ROW",
        "ordering_deterministic": False,
    }


def _report_payload():
    snapshot = _backup_snapshot()
    snapshot.update({
        "snapshot_id": "snapshot-1",
        "source_locator": "synthetic:memory",
        "backup_artifact_id": "backup-artifact-1",
        "byte_length": 1024,
        "sha256_before": "a" * 64,
        "sha256_after": "a" * 64,
        "stabilized_at_utc": "2026-12-11T00:00:00Z",
        "backup_method_id": "unregistered-method",
        "wal_sidecar_state": "UNKNOWN",
        "snapshot_consistency_evidence_id": "evidence-1",
    })
    return {
        "preflight_id": "preflight-1",
        "snapshot": snapshot,
        "environment": {
            "os_name": "synthetic", "os_version": "1", "runtime_name": "python",
            "runtime_version": "3", "sqlite_version": "3", "sqlite_source_id": None,
            "sqlite_compile_options": [], "verifier_id": "synthetic-verifier",
            "verifier_version": "1", "verifier_build_sha256": "f" * 64,
            "capability_profile_id": "unregistered-capabilities", "capability_results": [],
        },
        "manifest_reference": {
            "manifest_id": "manifest-1", "manifest_version": "1", "artifact_id": "artifact-1",
            "artifact_sha256": "1" * 64,
        },
        "observed_inventory": {
            "raw_capture": {
                "encoding": "UTF-8", "media_type": "application/json", "canonical_json": {},
                "raw_capture_sha256": hashlib.sha256(canonical_json_bytes({})).hexdigest(), "capture_complete": True,
                "capture_method_id": "unregistered-capture",
            },
            "canonical_objects": [],
            "capture_complete": True,
        },
        "schema_fingerprint": {
            "algorithm": "SHA-256", "canonicalizer_id": "unregistered-canonicalizer",
            "canonicalizer_version": "1", "object_count": 0, "root_sha256": "3" * 64,
            "complete": False,
        },
        "object_results": [{
            "object_type": "table", "object_name": "synthetic_forbidden_table",
            "expected_definition_sha256": None, "observed_definition_sha256": None,
            "status": "MATCH", "variance_ids": [], "diagnostic_code": None, "evidence_ref": None,
        }],
        "data_invariant_results": [],
        "integrity_results": {
            "integrity_check": {"status": "NOT_RUN", "rows": [], "diagnostic_code": None, "executed_capability_id": None},
            "foreign_key_check": {"status": "NOT_RUN", "rows": [], "diagnostic_code": None, "executed_capability_id": None},
            "baseline_comparison": "UNAVAILABLE",
        },
        "history_observation": _history_observation(),
        "limitations": [],
        "match_result": "BLOCKED",
        "recommendation": {"action": "STOP", "summary": "Synthetic fixture", "proposed_operation_ids": []},
        "authorization_reference": None,
    }


def test_backup_set_validates_main_db_and_explicit_absent_sidecar():
    _validate_backup_set(_backup_snapshot())


def test_backup_set_rejects_missing_main_db():
    snapshot = _backup_snapshot()
    snapshot["members"] = [member for member in snapshot["members"] if member["role"] != "MAIN_DB"]
    manifest = {"backup_set_id": snapshot["backup_set_id"], "members": snapshot["members"]}
    snapshot["set_manifest_sha256"] = hashlib.sha256(canonical_json_bytes(manifest)).hexdigest()
    with pytest.raises(ArtifactInputError, match="MAIN_DB"):
        _validate_backup_set(snapshot)


def test_backup_set_rejects_absent_sidecar_with_digest_fields():
    snapshot = _backup_snapshot()
    snapshot["members"][1]["sha256"] = "a" * 64
    with pytest.raises(ArtifactInputError):
        _validate_backup_set(snapshot)


def test_backup_set_rejects_role_order_and_manifest_digest_mismatch():
    snapshot = _backup_snapshot()
    snapshot["members"].reverse()
    with pytest.raises(ArtifactInputError, match="ordered by role"):
        _validate_backup_set(snapshot)
    snapshot = _backup_snapshot()
    snapshot["set_manifest_sha256"] = "0" * 64
    with pytest.raises(ArtifactInputError, match="canonical backup-set manifest"):
        _validate_backup_set(snapshot)


def test_history_raw_rows_preserve_duplicate_versions_and_malformed_values():
    _validate_history_observation(_history_observation())


@pytest.mark.parametrize("classification", ["EMPTY_DATABASE", "KNOWN_CLEAN", "KNOWN_LEGACY_V9"])
def test_history_classification_rejects_duplicate_or_malformed_raw_rows(classification):
    history = _history_observation()
    history["classification"] = classification
    with pytest.raises(ArtifactInputError, match="duplicate versions or malformed raw rows"):
        _validate_history_observation(history)


def test_history_clean_classification_accepts_unique_well_formed_rows():
    history = _history_observation()
    raw = {
        "row_ordinal": 0,
        "version_value": 2,
        "migration_name_value": "migration_2",
    }
    raw["raw_row_sha256"] = hashlib.sha256(canonical_json_bytes(raw)).hexdigest()
    history["row_count"] = 1
    history["raw_rows"] = [raw]
    history["parsed_rows"] = [
        {"raw_row_ordinal": 0, "version": 2, "migration_name": "migration_2"}
    ]
    history["classification"] = "KNOWN_CLEAN"
    _validate_history_observation(history)


def test_history_raw_rows_reject_noncontiguous_ordinals_and_bad_projection():
    history = _history_observation()
    history["raw_rows"][1]["row_ordinal"] = 4
    with pytest.raises(ArtifactInputError, match="contiguous"):
        _validate_history_observation(history)
    history = _history_observation()
    history["parsed_rows"][0]["migration_name"] = "not-the-raw-value"
    with pytest.raises(ArtifactInputError, match="exactly project"):
        _validate_history_observation(history)


def test_history_raw_rows_reject_non_json_typed_float():
    history = _history_observation()
    history["raw_rows"][0]["version_value"] = 1.5
    with pytest.raises(ArtifactInputError, match="typed JSON value"):
        _validate_history_observation(history)


def test_manifest_collects_structural_errors_before_unsupported_components():
    artifact = _manifest_artifact()
    descriptor = artifact["payload"]["expected_inventory"]["objects"][0]
    descriptor["requiredness"] = "REQUIRED"
    descriptor["canonical_definition"] = {"opaque": "synthetic"}
    descriptor["definition_sha256"] = "d" * 64
    artifact["payload"]["integrity_baseline"]["comparison_policy"] = "INVALID"
    with pytest.raises(ArtifactInputError) as caught:
        _validate_manifest(artifact["payload"])
    assert caught.value.check_id == "INVALID_ARTIFACT_SCHEMA"


def test_report_raw_capture_digest_must_match_canonical_json_jcs_bytes():
    payload = _report_payload()
    payload["observed_inventory"]["raw_capture"]["raw_capture_sha256"] = "0" * 64
    with pytest.raises(ArtifactInputError) as caught:
        _validate_report(payload)
    assert caught.value.check_id == "DIGEST_MISMATCH"


def test_report_exact_match_rejects_not_run_data_invariant_result():
    payload = _report_payload()
    payload["data_invariant_results"] = [{
        "invariant_id": "invariant-1",
        "query_id": "query-1",
        "query_version": "1",
        "status": "NOT_RUN",
        "expected_result_sha256": None,
        "actual_result_sha256": None,
        "row_count": None,
        "diagnostic_code": "NOT_EXECUTED",
        "evidence_ref": None,
    }]
    payload["match_result"] = "EXACT_MATCH"
    with pytest.raises(ArtifactInputError, match="EXACT_MATCH requires all"):
        _validate_report(payload)


def test_report_integrity_check_pass_requires_exact_ok_row():
    payload = _report_payload()
    payload["integrity_results"]["integrity_check"] = {
        "status": "PASS",
        "rows": [],
        "diagnostic_code": None,
        "executed_capability_id": "integrity-check-v1",
    }
    with pytest.raises(ArtifactInputError, match='exact successful result'):
        _validate_report(payload)



def test_report_integrity_check_fail_requires_non_ok_result_rows():
    payload = _report_payload()
    payload["integrity_results"]["integrity_check"] = {
        "status": "FAIL",
        "rows": ["ok"],
        "diagnostic_code": "INTEGRITY_FAILURE",
        "executed_capability_id": "integrity-check-v1",
    }
    with pytest.raises(ArtifactInputError, match="FAIL requires a nonempty preserved result"):
        _validate_report(payload)


def test_report_exact_match_rejects_unavailable_integrity_evidence():
    payload = _report_payload()
    payload["integrity_results"]["integrity_check"]["status"] = "NOT_RUN"
    payload["match_result"] = "EXACT_MATCH"
    with pytest.raises(ArtifactInputError, match="EXACT_MATCH requires all"):
        _validate_report(payload)


def test_report_matching_result_rejects_failed_integrity_or_different_baseline():
    payload = _report_payload()
    payload["integrity_results"]["integrity_check"]["status"] = "FAIL"
    payload["integrity_results"]["integrity_check"]["rows"] = ["not ok"]
    payload["match_result"] = "EXPLAINED_VARIANCE"
    with pytest.raises(ArtifactInputError, match="EXPLAINED_VARIANCE requires at least one variance result"):
        _validate_report(payload)


def test_report_exact_match_requires_every_object_result_to_match():
    payload = _report_payload()
    payload["object_results"][0]["status"] = "MISMATCH"
    payload["match_result"] = "EXACT_MATCH"
    with pytest.raises(ArtifactInputError, match="EXACT_MATCH requires all"):
        _validate_report(payload)



def test_report_explained_variance_requires_matching_variance_evidence():
    payload = _report_payload()
    payload["match_result"] = "EXPLAINED_VARIANCE"
    with pytest.raises(ArtifactInputError, match="at least one variance result"):
        _validate_report(payload)

    payload["object_results"][0]["status"] = "EXPLAINED_VARIANCE"
    with pytest.raises(ArtifactInputError, match="requires at least one variance_id"):
        _validate_report(payload)

    payload["object_results"][0]["variance_ids"] = ["variance-1"]
    payload["integrity_results"]["integrity_check"] = {
        "status": "PASS", "rows": ["ok"], "diagnostic_code": None,
        "executed_capability_id": "integrity-check-v1",
    }
    payload["integrity_results"]["foreign_key_check"] = {
        "status": "PASS", "rows": [], "diagnostic_code": None,
        "executed_capability_id": "foreign-key-check-v1",
    }
    payload["integrity_results"]["baseline_comparison"] = "EXACT"
    with pytest.raises(_UnsupportedComponent):
        _validate_report(payload)


def test_report_exact_match_rejects_failed_data_invariant():
    payload = _report_payload()
    payload["data_invariant_results"] = [{
        "invariant_id": "invariant-1",
        "query_id": "query-1",
        "query_version": "1",
        "status": "FAIL",
        "expected_result_sha256": "1" * 64,
        "actual_result_sha256": "2" * 64,
        "row_count": 1,
        "diagnostic_code": "INVARIANT_MISMATCH",
        "evidence_ref": "evidence-1",
    }]
    payload["match_result"] = "EXACT_MATCH"
    with pytest.raises(ArtifactInputError, match="EXACT_MATCH requires all"):
        _validate_report(payload)


def test_report_foreign_key_pass_requires_empty_rows():
    payload = _report_payload()
    payload["integrity_results"]["foreign_key_check"]["status"] = "PASS"
    payload["integrity_results"]["foreign_key_check"]["rows"] = [{
        "table": "child", "rowid": 1, "parent": "parent", "fkid": 0,
    }]
    with pytest.raises(ArtifactInputError, match="PASS requires an empty foreign_key_check"):
        _validate_report(payload)


def test_report_foreign_key_fail_requires_preserved_violation_row():
    payload = _report_payload()
    payload["integrity_results"]["foreign_key_check"]["status"] = "FAIL"
    payload["integrity_results"]["foreign_key_check"]["rows"] = []
    with pytest.raises(ArtifactInputError, match="FAIL requires at least one"):
        _validate_report(payload)


def test_report_not_checked_object_result_requires_matching_limitation():
    payload = _report_payload()
    payload["object_results"][0]["status"] = "NOT_CHECKED"
    payload["object_results"][0]["diagnostic_code"] = "OBJECT_NOT_CHECKED"
    with pytest.raises(ArtifactInputError, match="each NOT_CHECKED result requires"):
        _validate_report(payload)

    payload["limitations"] = [{
        "limitation_id": "limitation-1",
        "severity": "WARNING",
        "check_id": "OBJECT_CAPTURE",
        "diagnostic_code": "DIFFERENT_DIAGNOSTIC",
        "description": "Does not correspond to the object result",
    }]
    with pytest.raises(ArtifactInputError, match="same diagnostic_code"):
        _validate_report(payload)

    payload["limitations"][0]["diagnostic_code"] = "OBJECT_NOT_CHECKED"
    with pytest.raises(_UnsupportedComponent):
        _validate_report(payload)


def test_report_limitations_are_closed_world_and_unique():
    payload = _report_payload()
    limitation = {
        "limitation_id": "limitation-1",
        "severity": "BLOCKING",
        "check_id": "CAPTURE_UNAVAILABLE",
        "diagnostic_code": "CAPTURE_UNAVAILABLE",
        "description": "Synthetic limitation",
    }
    payload["limitations"] = [limitation, dict(limitation)]
    with pytest.raises(ArtifactInputError, match="must be unique"):
        _validate_report(payload)
    payload["limitations"] = [{**limitation, "unexpected": True}]
    with pytest.raises(ArtifactInputError, match="unknown members"):
        _validate_report(payload)


def test_report_collects_later_structural_errors_after_unsupported_capture():
    payload = _report_payload()
    payload["match_result"] = "UNRECOGNIZED"
    with pytest.raises(ArtifactInputError) as caught:
        _validate_report(payload)
    assert caught.value.check_id == "INVALID_ARTIFACT_SCHEMA"


def test_backup_set_rejects_duplicate_roles_and_missing_present_member_digest():
    snapshot = _backup_snapshot()
    snapshot["members"].append(dict(snapshot["members"][0]))
    with pytest.raises(ArtifactInputError, match="at most once"):
        _validate_backup_set(snapshot)
    snapshot = _backup_snapshot()
    del snapshot["members"][0]["sha256"]
    with pytest.raises(ArtifactInputError, match="missing required members"):
        _validate_backup_set(snapshot)


def test_history_raw_rows_verify_canonical_digest_and_row_count():
    history = _history_observation()
    history["raw_rows"][0]["version_value"] = 9
    with pytest.raises(ArtifactInputError, match="canonical typed raw row"):
        _validate_history_observation(history)
    history = _history_observation()
    history["row_count"] = 2
    with pytest.raises(ArtifactInputError, match="number of preserved raw rows"):
        _validate_history_observation(history)


def test_history_parsed_projection_cannot_omit_a_parseable_raw_row():
    history = _history_observation()
    history["parsed_rows"].pop()
    with pytest.raises(ArtifactInputError, match="every unambiguous raw row"):
        _validate_history_observation(history)

def _report_artifact_for_manifest(manifest):
    payload = _report_payload()
    payload["manifest_reference"] = {
        "manifest_id": manifest["payload"]["manifest_id"],
        "manifest_version": manifest["payload"]["manifest_version"],
        "artifact_id": manifest["artifact_id"],
        "artifact_sha256": manifest["integrity"]["digest"],
    }
    artifact = {
        "artifact_type": "preflight_report",
        "schema_version": "1.0.0",
        "artifact_id": "synthetic-report-artifact-1",
        "created_at_utc": "2026-12-11T00:00:00Z",
        "producer": {
            "tool_name": "synthetic-test",
            "tool_version": "1.0",
            "build_id": "test-build",
            "build_sha256": "c" * 64,
            "source_revision": None,
            "runtime_id": None,
        },
        "payload": payload,
        "integrity": {
            "algorithm": "SHA-256",
            "canonicalization": "RFC8785-JCS",
            "canonicalization_version": "1",
            "digest_scope": "ENVELOPE_WITHOUT_TOP_LEVEL_INTEGRITY",
            "digest": "0" * 64,
        },
    }
    artifact["integrity"]["digest"] = envelope_digest(artifact)
    return artifact


def test_report_manifest_reference_matches_exact_supplied_manifest():
    manifest = _manifest_artifact()
    report = _report_artifact_for_manifest(manifest)
    assert validate_report_manifest_binding(report, manifest) == "STRUCTURAL_REFERENCE_MATCH"


@pytest.mark.parametrize(("field", "replacement"), [
    ("manifest_id", "different-manifest"),
    ("manifest_version", "9.9.9"),
    ("artifact_id", "different-artifact"),
    ("artifact_sha256", "f" * 64),
])
def test_report_manifest_reference_rejects_each_stale_binding_field(field, replacement):
    manifest = _manifest_artifact()
    report = _report_artifact_for_manifest(manifest)
    report["payload"]["manifest_reference"][field] = replacement
    report["integrity"]["digest"] = envelope_digest(report)
    with pytest.raises(ArtifactInputError) as caught:
        validate_report_manifest_binding(report, manifest)
    assert caught.value.check_id == "ARTIFACT_BINDING_MISMATCH"


def test_report_manifest_reference_rejects_tampered_manifest_envelope():
    manifest = _manifest_artifact()
    report = _report_artifact_for_manifest(manifest)
    manifest["payload"]["manifest_version"] = "2.0.0"
    # Recompute the Manifest's own digest: the Report must still reject its stale reference.
    manifest["integrity"]["digest"] = envelope_digest(manifest)
    with pytest.raises(ArtifactInputError) as caught:
        validate_report_manifest_binding(report, manifest)
    assert caught.value.check_id == "ARTIFACT_BINDING_MISMATCH"



def _authorization_artifact_for(report, manifest):
    operations = manifest["payload"]["recovery_scope"]["operations"]
    postconditions = manifest["payload"]["postconditions"]
    restore_plan = manifest["payload"]["backup_restore"]
    snapshot = report["payload"]["snapshot"]
    payload = {
        "authorization_id": "synthetic-authorization-1",
        "authorization_version": "1.0.0",
        "decision": "REJECT",
        "approver_identity": {
            "identity_scheme": "synthetic-scheme", "subject_id": "synthetic-subject",
            "issuer": "synthetic-issuer", "display_name": None,
        },
        "approved_at_utc": "2026-12-11T00:00:00Z",
        "expires_at_utc": "2026-12-12T00:00:00Z",
        "identity_evidence": {
            "evidence_type": "MANUAL_ATTESTATION_REFERENCE",
            "evidence_locator": "synthetic:identity",
            "evidence_sha256": "e" * 64,
            "verification_profile_id": "unregistered-profile",
        },
        "snapshot_binding": {
            "snapshot_id": snapshot["snapshot_id"],
            "backup_set_id": snapshot["backup_set_id"],
            "backup_set_manifest_sha256": snapshot["set_manifest_sha256"],
        },
        "manifest_binding": {
            "manifest_id": manifest["payload"]["manifest_id"],
            "manifest_version": manifest["payload"]["manifest_version"],
            "manifest_artifact_id": manifest["artifact_id"],
            "manifest_sha256": manifest["integrity"]["digest"],
        },
        "preflight_binding": {
            "preflight_id": report["payload"]["preflight_id"],
            "report_artifact_id": report["artifact_id"],
            "report_sha256": report["integrity"]["digest"],
            "match_result": report["payload"]["match_result"],
        },
        "operation_binding": {
            "operation_ids": [item["operation_id"] for item in operations],
            "operation_set_sha256": composite_digest("operation_set_sha256", operations),
        },
        "postcondition_binding": {
            "postcondition_ids": [item["postcondition_id"] for item in postconditions],
            "postcondition_set_sha256": composite_digest("postcondition_set_sha256", postconditions),
        },
        "restore_plan_binding": {
            "restore_plan_id": restore_plan["restore_plan_id"],
            "restore_plan_sha256": composite_digest("restore_plan_sha256", restore_plan),
        },
        "target_lineage": manifest["payload"]["target_lineage"],
        "approved_variance_ids": [],
        "decision_rationale": "Synthetic structural-binding fixture only",
    }
    artifact = {
        "artifact_type": "recovery_authorization",
        "schema_version": "1.0.0",
        "artifact_id": "synthetic-authorization-artifact-1",
        "created_at_utc": "2026-12-11T00:00:00Z",
        "producer": {
            "tool_name": "synthetic-test", "tool_version": "1.0", "build_id": "test-build",
            "build_sha256": "c" * 64, "source_revision": None, "runtime_id": None,
        },
        "payload": payload,
        "integrity": {
            "algorithm": "SHA-256", "canonicalization": "RFC8785-JCS",
            "canonicalization_version": "1", "digest_scope": "ENVELOPE_WITHOUT_TOP_LEVEL_INTEGRITY",
            "digest": "0" * 64,
        },
    }
    artifact["integrity"]["digest"] = envelope_digest(artifact)
    return artifact


def test_authorization_structural_bindings_match_supplied_report_and_manifest():
    manifest = _manifest_artifact()
    report = _report_artifact_for_manifest(manifest)
    authorization = _authorization_artifact_for(report, manifest)
    assert validate_authorization_artifact_binding(
        authorization, report, manifest
    ) == "STRUCTURAL_AUTHORIZATION_BINDING_MATCH"


def test_authorization_binding_rejects_missing_expected_object_result():
    manifest = _manifest_artifact()
    report = _report_artifact_for_manifest(manifest)
    report["payload"]["object_results"] = []
    report["integrity"]["digest"] = envelope_digest(report)
    authorization = _authorization_artifact_for(report, manifest)
    with pytest.raises(ArtifactInputError) as caught:
        validate_authorization_artifact_binding(authorization, report, manifest)
    assert caught.value.check_id == "ARTIFACT_BINDING_MISMATCH"


@pytest.mark.parametrize("missing_field", ["snapshot_id", "backup_set_id"])
def test_authorization_schema_rejects_missing_required_snapshot_identity(missing_field):
    manifest = _manifest_artifact()
    report = _report_artifact_for_manifest(manifest)
    authorization = _authorization_artifact_for(report, manifest)
    del authorization["payload"]["snapshot_binding"][missing_field]
    authorization["integrity"]["digest"] = envelope_digest(authorization)

    with pytest.raises(ArtifactInputError) as caught:
        validate_authorization_artifact_binding(authorization, report, manifest)

    assert caught.value.check_id == "INVALID_ARTIFACT_SCHEMA"
    assert "missing required members" in caught.value.detail
    assert missing_field in caught.value.detail


@pytest.mark.parametrize(("section", "field", "replacement"), [
    ("snapshot_binding", "snapshot_id", "stale-snapshot"),
    ("snapshot_binding", "backup_set_id", "stale-backup-set"),
    ("snapshot_binding", "backup_set_manifest_sha256", "f" * 64),
    ("manifest_binding", "manifest_id", "stale-manifest"),
    ("manifest_binding", "manifest_version", "9.9.9"),
    ("manifest_binding", "manifest_artifact_id", "stale-manifest-artifact"),
    ("manifest_binding", "manifest_sha256", "f" * 64),
    ("preflight_binding", "preflight_id", "stale-preflight"),
    ("preflight_binding", "report_artifact_id", "stale-report-artifact"),
    ("preflight_binding", "report_sha256", "f" * 64),
    ("preflight_binding", "match_result", "MISMATCH"),
    ("operation_binding", "operation_ids", ["wrong-operation"]),
    ("operation_binding", "operation_set_sha256", "f" * 64),
    ("postcondition_binding", "postcondition_set_sha256", "f" * 64),
    ("restore_plan_binding", "restore_plan_id", "stale-restore-plan"),
    ("restore_plan_binding", "restore_plan_sha256", "f" * 64),
    ("target_lineage", None, "WRONG_LINEAGE"),
])
def test_authorization_structural_binding_rejects_each_mismatch(section, field, replacement):
    manifest = _manifest_artifact()
    report = _report_artifact_for_manifest(manifest)
    authorization = _authorization_artifact_for(report, manifest)
    if field is None:
        authorization["payload"][section] = replacement
    else:
        authorization["payload"][section][field] = replacement
    authorization["integrity"]["digest"] = envelope_digest(authorization)
    with pytest.raises(ArtifactInputError) as caught:
        validate_authorization_artifact_binding(authorization, report, manifest)
    assert caught.value.check_id == "ARTIFACT_BINDING_MISMATCH"


def test_authorization_binding_fails_closed_for_report_embedded_authorization_reference():
    manifest = _manifest_artifact()
    report = _report_artifact_for_manifest(manifest)
    report["payload"]["authorization_reference"] = {
        "authorization_id": "authorization-1",
        "artifact_id": "authorization-artifact-1",
        "artifact_sha256": "a" * 64,
        "decision": "REJECT",
        "received_at_utc": "2026-12-11T00:00:00Z",
    }
    report["integrity"]["digest"] = envelope_digest(report)
    authorization = _authorization_artifact_for(report, manifest)
    with pytest.raises(ArtifactInputError) as caught:
        validate_authorization_artifact_binding(authorization, report, manifest)
    assert caught.value.check_id == "UNSUPPORTED_SCHEMA_COMPONENT"


def test_authorization_binding_fails_closed_for_explained_variance_approval():
    manifest = _manifest_artifact()
    report = _report_artifact_for_manifest(manifest)
    report["payload"]["match_result"] = "EXPLAINED_VARIANCE"
    report["payload"]["object_results"][0]["status"] = "EXPLAINED_VARIANCE"
    report["payload"]["object_results"][0]["variance_ids"] = ["variance-1"]
    report["payload"]["integrity_results"]["integrity_check"] = {
        "status": "PASS", "rows": ["ok"], "diagnostic_code": None,
        "executed_capability_id": "integrity-check-v1",
    }
    report["payload"]["integrity_results"]["foreign_key_check"] = {
        "status": "PASS", "rows": [], "diagnostic_code": None,
        "executed_capability_id": "foreign-key-check-v1",
    }
    report["payload"]["integrity_results"]["baseline_comparison"] = "EXACT"
    report["integrity"]["digest"] = envelope_digest(report)
    authorization = _authorization_artifact_for(report, manifest)
    authorization["payload"]["decision"] = "APPROVE_EXACT_SCOPE"
    authorization["integrity"]["digest"] = envelope_digest(authorization)
    with pytest.raises(ArtifactInputError) as caught:
        validate_authorization_artifact_binding(authorization, report, manifest)
    assert caught.value.check_id == "UNSUPPORTED_SCHEMA_COMPONENT"


def test_exact_match_approval_rejects_nonempty_approved_variance_ids():
    manifest = _manifest_artifact()
    report = _report_artifact_for_manifest(manifest)
    report["payload"]["match_result"] = "EXACT_MATCH"
    report["payload"]["integrity_results"]["integrity_check"] = {
        "status": "PASS", "rows": ["ok"], "diagnostic_code": None,
        "executed_capability_id": "integrity-check-v1",
    }
    report["payload"]["integrity_results"]["foreign_key_check"] = {
        "status": "PASS", "rows": [], "diagnostic_code": None,
        "executed_capability_id": "foreign-key-check-v1",
    }
    report["payload"]["integrity_results"]["baseline_comparison"] = "EXACT"
    report["integrity"]["digest"] = envelope_digest(report)
    authorization = _authorization_artifact_for(report, manifest)
    authorization["payload"]["decision"] = "APPROVE_EXACT_SCOPE"
    authorization["payload"]["approved_variance_ids"] = ["variance-1"]
    authorization["integrity"]["digest"] = envelope_digest(authorization)
    with pytest.raises(ArtifactInputError) as caught:
        validate_authorization_artifact_binding(authorization, report, manifest)
    assert caught.value.check_id == "ARTIFACT_BINDING_MISMATCH"

def _raw_bundle(manifest, report, authorization):
    return {
        "manifest-input": json.dumps(manifest, ensure_ascii=False, separators=(",", ":")),
        "report-input": json.dumps(report, ensure_ascii=False, separators=(",", ":")),
        "authorization-input": json.dumps(authorization, ensure_ascii=False, separators=(",", ":")),
    }


def test_raw_bundle_entrypoint_enforces_parse_then_structural_cross_artifact_binding():
    manifest = _manifest_artifact()
    report = _report_artifact_for_manifest(manifest)
    authorization = _authorization_artifact_for(report, manifest)

    assert validate_artifact_bundle(
        _raw_bundle(manifest, report, authorization)
    ) == "STRUCTURAL_AUTHORIZATION_BINDING_MATCH"


def test_raw_bundle_entrypoint_rejects_envelope_digest_mutation_before_binding():
    manifest = _manifest_artifact()
    report = _report_artifact_for_manifest(manifest)
    authorization = _authorization_artifact_for(report, manifest)
    manifest["payload"]["manifest_id"] = "mutated-without-redigest"

    with pytest.raises(ArtifactInputError) as caught:
        validate_artifact_bundle(_raw_bundle(manifest, report, authorization))

    assert caught.value.check_id == "DIGEST_MISMATCH"


def test_raw_bundle_entrypoint_requires_exactly_one_of_each_artifact_type():
    manifest = _manifest_artifact()
    report = _report_artifact_for_manifest(manifest)

    with pytest.raises(ArtifactInputError) as caught:
        validate_artifact_bundle({
            "manifest-input": json.dumps(manifest),
            "report-input": json.dumps(report),
        })

    assert caught.value.check_id == "INVALID_BUNDLE"
    assert "recovery_authorization" in caught.value.detail


def test_raw_bundle_entrypoint_rejects_duplicate_artifact_types():
    manifest = _manifest_artifact()
    report = _report_artifact_for_manifest(manifest)
    duplicate_manifest = dict(manifest)
    duplicate_manifest["artifact_id"] = "second-manifest-artifact"
    duplicate_manifest["integrity"] = dict(manifest["integrity"])
    duplicate_manifest["integrity"]["digest"] = envelope_digest(duplicate_manifest)

    with pytest.raises(ArtifactInputError) as caught:
        validate_artifact_bundle(_raw_bundle(
            manifest, report, _authorization_artifact_for(report, manifest)
        ) | {"duplicate-manifest": json.dumps(duplicate_manifest)})

    assert caught.value.check_id == "INVALID_BUNDLE"
    assert "more than one" in caught.value.detail

