"""Synthetic tests for the bounded Recovery Artifact parser/canonicalizer foundation."""
import pytest

from src.preflight.recovery_artifacts import (
    ArtifactInputError,
    RESOURCE_PROFILE_V1,
    canonical_json_bytes,
    domain_digest,
    envelope_digest,
    validate_artifact_envelope,
    parse_artifact_bundle,
    parse_artifact_bytes,
)


def _error(raw, expected):
    with pytest.raises(ArtifactInputError) as caught:
        parse_artifact_bytes(raw)
    assert caught.value.check_id == expected


def test_strict_utf8_and_bom_rejection():
    _error(b'{"x":"\xff"}', "INVALID_UTF8")
    _error(b"\xef\xbb\xbf{}", "UTF8_BOM_FORBIDDEN")


@pytest.mark.parametrize("raw", [
    b'{"a":1,"a":2}',
    b'{"outer":{"a":1,"a":2}}',
])
def test_duplicate_keys_rejected_at_every_depth(raw):
    _error(raw, "DUPLICATE_JSON_KEY")


@pytest.mark.parametrize("raw", [b'{"x":1.0}', b'{"x":1e2}', b'{"x":NaN}', b'{"x":Infinity}'])
def test_float_exponent_and_nonfinite_numbers_rejected(raw):
    _error(raw, "INVALID_JSON_OR_NUMBER")


def test_safe_integer_boundary():
    assert parse_artifact_bytes(b'{"n":9007199254740991}').value["n"] == 9007199254740991
    _error(b'{"n":9007199254740992}', "UNSAFE_INTEGER")


def test_jcs_property_order_uses_utf16_code_units():
    value = {"\ue000": 1, "😀": 2, "a": 3}
    assert canonical_json_bytes(value) == '{"a":3,"😀":2,"\ue000":1}'.encode("utf-8")


def test_jcs_preserves_array_order_and_unicode_without_normalization():
    value = {"items": [2, 1], "text": "e\u0301"}
    assert canonical_json_bytes(value) == '{"items":[2,1],"text":"é"}'.encode("utf-8")


def test_domain_digest_requires_one_terminal_lf():
    digest = domain_digest("TEST-V1\n", b'{"x":1}')
    assert len(digest) == 64
    with pytest.raises(ValueError):
        domain_digest("TEST-V1", b"{}")
    with pytest.raises(ValueError):
        domain_digest("TEST-V1\n\n", b"{}")


def test_bundle_parser_accepts_named_in_memory_artifacts():
    parsed = parse_artifact_bundle({"manifest": b'{"ok":true}', "report": b'{"ok":false}'})
    assert [item.artifact_key for item in parsed] == ["manifest", "report"]
    assert parsed[0].canonical_bytes == b'{"ok":true}'


def test_per_artifact_raw_byte_limit():
    with pytest.raises(ArtifactInputError) as caught:
        parse_artifact_bytes(b" " * (RESOURCE_PROFILE_V1.max_artifact_bytes + 1))
    assert caught.value.check_id == "LIMIT_ARTIFACT_BYTES"


def test_canonical_output_and_hash_are_stable():
    parsed = parse_artifact_bytes(b'{ "b": 2, "a": 1 }')
    assert parsed.canonical_bytes == b'{"a":1,"b":2}'
    assert parsed.canonical_sha256 == "43258cff783fe7036d8a43033f830adfc60ec037382473548ac742b888292777"

def _synthetic_envelope():
    artifact = {
        "artifact_type": "recovery_manifest",
        "schema_version": "1.0.0",
        "artifact_id": "synthetic-manifest-1",
        "created_at_utc": "2026-12-11T00:00:00Z",
        "producer": {
            "tool_name": "synthetic-test",
            "tool_version": "1.0",
            "build_id": "test-build",
            "build_sha256": "0" * 64,
            "source_revision": None,
            "runtime_id": None,
        },
        "payload": {"synthetic": True},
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


def test_closed_world_envelope_and_db_des_035_digest():
    artifact = _synthetic_envelope()
    assert validate_artifact_envelope(artifact) == artifact["integrity"]["digest"]


def test_envelope_payload_mutation_invalidates_digest():
    artifact = _synthetic_envelope()
    artifact["payload"]["synthetic"] = False
    with pytest.raises(ArtifactInputError) as caught:
        validate_artifact_envelope(artifact)
    assert caught.value.check_id == "DIGEST_MISMATCH"


def test_envelope_rejects_unknown_top_level_field():
    artifact = _synthetic_envelope()
    artifact["unreviewed"] = True
    with pytest.raises(ArtifactInputError) as caught:
        validate_artifact_envelope(artifact)
    assert caught.value.check_id == "INVALID_ENVELOPE"


def test_envelope_rejects_non_z_timestamp():
    artifact = _synthetic_envelope()
    artifact["created_at_utc"] = "2026-12-11T00:00:00+00:00"
    with pytest.raises(ArtifactInputError) as caught:
        validate_artifact_envelope(artifact)
    assert caught.value.check_id == "INVALID_TIMESTAMP"
