"""Closed-world payload-schema tests for Recovery Artifact V1 (synthetic only)."""
import pytest

from src.preflight.recovery_artifacts import ArtifactInputError, envelope_digest
from src.preflight.recovery_artifact_schemas_v1 import validate_artifact_structure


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
    descriptor["canonical_definition"] = {"raw_sql": "CREATE TABLE synthetic(x)"}
    descriptor["definition_sha256"] = "d" * 64
    artifact["integrity"]["digest"] = envelope_digest(artifact)
    with pytest.raises(ArtifactInputError) as caught:
        validate_artifact_structure(artifact)
    assert caught.value.check_id == "UNSUPPORTED_SCHEMA_COMPONENT"


def test_authorization_type_never_returns_authorized_or_valid_from_envelope_only():
    artifact = _manifest_artifact()
    artifact["artifact_type"] = "recovery_authorization"
    artifact["payload"] = {}
    artifact["integrity"]["digest"] = envelope_digest(artifact)
    with pytest.raises(ArtifactInputError) as caught:
        validate_artifact_structure(artifact)
    assert caught.value.check_id == "INVALID_ARTIFACT_SCHEMA"
