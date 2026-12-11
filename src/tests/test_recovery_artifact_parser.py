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
    parse_artifact_text,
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

def test_resource_profile_depth_limit_is_enforced(monkeypatch):
    from dataclasses import replace
    import src.preflight.recovery_artifacts as artifacts

    monkeypatch.setattr(artifacts, "RESOURCE_PROFILE_V1", replace(RESOURCE_PROFILE_V1, max_depth=2))
    _error(b'{"a":{"b":1}}', "LIMIT_JSON_DEPTH")


def test_resource_profile_direct_array_and_object_limits(monkeypatch):
    from dataclasses import replace
    import src.preflight.recovery_artifacts as artifacts

    monkeypatch.setattr(artifacts, "RESOURCE_PROFILE_V1", replace(
        RESOURCE_PROFILE_V1, max_array_items=1, max_object_members=1
    ))
    _error(b'[1,2]', "LIMIT_ARRAY_ITEMS")
    _error(b'{"a":1,"b":2}', "LIMIT_OBJECT_MEMBERS")


def test_resource_profile_aggregate_array_and_object_limits(monkeypatch):
    from dataclasses import replace
    import src.preflight.recovery_artifacts as artifacts

    monkeypatch.setattr(artifacts, "RESOURCE_PROFILE_V1", replace(
        RESOURCE_PROFILE_V1,
        max_array_items=3,
        max_array_items_per_artifact=1,
        max_object_members=3,
        max_object_members_per_artifact=1,
    ))
    _error(b'[[1],[2]]', "LIMIT_ARRAY_ITEMS_TOTAL")
    _error(b'{"a":{"x":1},"b":{"y":2}}', "LIMIT_OBJECT_MEMBERS_TOTAL")


def test_resource_profile_node_string_and_canonical_output_limits(monkeypatch):
    from dataclasses import replace
    import src.preflight.recovery_artifacts as artifacts

    monkeypatch.setattr(artifacts, "RESOURCE_PROFILE_V1", replace(
        RESOURCE_PROFILE_V1,
        max_nodes_per_artifact=2,
        max_string_bytes=2,
        max_canonical_bytes=3,
    ))
    _error(b'[1,2]', "LIMIT_JSON_NODES")
    _error(b'"abc"', "LIMIT_STRING_BYTES")
    _error(b'null', "LIMIT_CANONICAL_BYTES")


def test_bundle_raw_byte_limit_is_checked_before_json_parsing(monkeypatch):
    from dataclasses import replace
    import src.preflight.recovery_artifacts as artifacts

    monkeypatch.setattr(artifacts, "RESOURCE_PROFILE_V1", replace(
        RESOURCE_PROFILE_V1, max_artifact_bytes=4, max_bundle_bytes=6
    ))
    with pytest.raises(ArtifactInputError) as caught:
        parse_artifact_bundle({"first": b"null", "second": b"null"})
    assert caught.value.check_id == "LIMIT_BUNDLE_BYTES"
    assert caught.value.artifact_key == "second"


def test_bundle_node_limit_is_aggregate(monkeypatch):
    from dataclasses import replace
    import src.preflight.recovery_artifacts as artifacts

    monkeypatch.setattr(artifacts, "RESOURCE_PROFILE_V1", replace(
        RESOURCE_PROFILE_V1, max_nodes_per_artifact=2, max_nodes_per_bundle=1
    ))
    with pytest.raises(ArtifactInputError) as caught:
        parse_artifact_bundle({"first": b"null", "second": b"null"})
    assert caught.value.check_id == "LIMIT_JSON_NODES"

def test_caller_supplied_text_uses_strict_utf8_encoding():
    assert parse_artifact_text('{"text":"سلام"}').canonical_bytes == '{"text":"سلام"}'.encode("utf-8")
    with pytest.raises(ArtifactInputError) as caught:
        parse_artifact_text('"\\ud800"')
    assert caught.value.check_id == "INVALID_UNICODE_SCALAR"



def test_text_utf8_limit_is_checked_before_encoding(monkeypatch):
    import src.preflight.recovery_artifacts as artifacts

    source = "null" + (" " * RESOURCE_PROFILE_V1.max_artifact_bytes)

    def forbidden_encode(*args, **kwargs):
        pytest.fail("oversized text must be rejected before UTF-8 allocation")

    monkeypatch.setattr(artifacts, "_encode_utf8_text", forbidden_encode)
    with pytest.raises(ArtifactInputError) as caught:
        parse_artifact_text(source)
    assert caught.value.check_id == "LIMIT_ARTIFACT_BYTES"


def test_bundle_aggregate_text_limit_is_checked_before_any_encoding(monkeypatch):
    import src.preflight.recovery_artifacts as artifacts

    exact_artifact = "null" + (" " * (RESOURCE_PROFILE_V1.max_artifact_bytes - 4))

    def forbidden_encode(*args, **kwargs):
        pytest.fail("bundle raw-size preflight must finish before UTF-8 allocation")

    monkeypatch.setattr(artifacts, "_encode_utf8_text", forbidden_encode)
    with pytest.raises(ArtifactInputError) as caught:
        parse_artifact_bundle({
            "first": exact_artifact,
            "second": exact_artifact,
            "third": b"0",
        })
    assert caught.value.check_id == "LIMIT_BUNDLE_BYTES"
    assert caught.value.artifact_key == "third"


def test_text_utf8_byte_count_handles_multibyte_and_surrogate_inputs():
    from src.preflight.recovery_artifacts import _utf8_byte_length

    assert _utf8_byte_length("AÃ©Ø³Ù„Ø§Ù…ðŸ˜€", "synthetic", limit=32) == len("AÃ©Ø³Ù„Ø§Ù…ðŸ˜€".encode("utf-8"))
    with pytest.raises(ArtifactInputError) as caught:
        _utf8_byte_length("ok\ud800", "synthetic", limit=32)
    assert caught.value.check_id == "INVALID_UNICODE_SCALAR"

def test_bundle_accepts_bytes_and_already_read_text():
    parsed = parse_artifact_bundle({"manifest": b'{"a":1}', "report": '{"b":2}'})
    assert [item.canonical_bytes for item in parsed] == [b'{"a":1}', b'{"b":2}']

def test_canonical_output_limit_stops_serialization_immediately(monkeypatch):
    from dataclasses import replace
    import src.preflight.recovery_artifacts as artifacts

    monkeypatch.setattr(
        artifacts,
        "RESOURCE_PROFILE_V1",
        replace(RESOURCE_PROFILE_V1, max_canonical_bytes=8),
    )
    quoted = []
    original_quote = artifacts._quote_string

    def recording_quote(value):
        quoted.append(value)
        return original_quote(value)

    monkeypatch.setattr(artifacts, "_quote_string", recording_quote)
    with pytest.raises(ArtifactInputError) as caught:
        canonical_json_bytes({"a": "123456", "z": "later"})
    assert caught.value.check_id == "LIMIT_CANONICAL_BYTES"
    assert "z" not in quoted


def test_canonical_output_exact_limit_is_accepted(monkeypatch):
    from dataclasses import replace
    import src.preflight.recovery_artifacts as artifacts

    monkeypatch.setattr(
        artifacts,
        "RESOURCE_PROFILE_V1",
        replace(RESOURCE_PROFILE_V1, max_canonical_bytes=7),
    )
    assert canonical_json_bytes({"a": 1}) == b'{"a":1}'