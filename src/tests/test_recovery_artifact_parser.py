"""Synthetic tests for the bounded Recovery Artifact parser/canonicalizer foundation."""
import hashlib
import importlib.metadata

import pytest
import rfc8785

from src.preflight.recovery_artifacts import (
    ArtifactInputError,
    ENVELOPE_DOMAIN_PREFIXES_V1,
    RESOURCE_PROFILE_V1,
    canonical_json_bytes,
    composite_digest,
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


@pytest.mark.parametrize("interrupt", [KeyboardInterrupt, SystemExit])
def test_supervisor_interruptions_propagate_without_artifact_diagnostic(monkeypatch, interrupt):
    import src.preflight.recovery_artifacts as artifacts

    def interrupt_json_loads(*args, **kwargs):
        raise interrupt()

    monkeypatch.setattr(artifacts.json, "loads", interrupt_json_loads)

    # Neither the single-artifact parser nor the bundle parser may translate an
    # external interruption into VALID, ARTIFACT_INVALID, or ArtifactInputError.
    with pytest.raises(interrupt):
        parse_artifact_bytes(b"{}")
    with pytest.raises(interrupt):
        parse_artifact_bundle({"manifest": b"{}"})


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


@pytest.mark.parametrize(
    ("field", "replacement", "expected_check"),
    [
        ("artifact_type", "unknown_artifact", "UNSUPPORTED_ARTIFACT_TYPE"),
        ("schema_version", "9.9.9", "UNSUPPORTED_SCHEMA_VERSION"),
    ],
)
def test_v07_rejects_unknown_artifact_type_and_schema_version(field, replacement, expected_check):
    artifact = _synthetic_envelope()
    artifact[field] = replacement
    with pytest.raises(ArtifactInputError) as caught:
        validate_artifact_envelope(artifact)
    assert caught.value.check_id == expected_check


def test_v10_rejects_envelope_digest_created_with_another_artifact_domain_prefix():
    artifact = _synthetic_envelope()
    digest_input = {key: value for key, value in artifact.items() if key != "integrity"}
    wrong_prefix = ENVELOPE_DOMAIN_PREFIXES_V1["preflight_report"]
    artifact["integrity"]["digest"] = domain_digest(
        wrong_prefix, canonical_json_bytes(digest_input)
    )
    with pytest.raises(ArtifactInputError) as caught:
        validate_artifact_envelope(artifact)
    assert caught.value.check_id == "DIGEST_MISMATCH"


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

def _g8_composite_vectors():
    operations = [{
        "operation_id": "op-1",
        "operation_type": "SYNTHETIC_NON_EXECUTING",
        "target_objects": ["table:accounts"],
        "inputs": {"z": 2, "a": 1},
        "preconditions": [],
        "postconditions": [],
        "description": "synthetic only",
    }]
    postconditions = [{
        "postcondition_id": "post-1",
        "check_id": "SYNTHETIC_CHECK",
        "parameters": {"threshold": 1},
        "expected_result": {"count": 0},
        "description": "synthetic only",
    }]
    restore_plan = {
        "restore_plan_id": "restore-plan-1",
        "backup_method_id": "synthetic-backup-v1",
        "wal_policy": "SQLITE_CONSISTENT_SNAPSHOT_REQUIRED",
        "backup_retention": "synthetic-retention-v1",
        "restore_method_id": "synthetic-restore-v1",
        "rollback_required": True,
        "source_backup_immutable": True,
    }
    return [
        (
            "operation_set_sha256",
            "ANALYZER-RECOVERY-OPERATIONS-V1\n",
            operations,
            b'[{"description":"synthetic only","inputs":{"a":1,"z":2},"operation_id":"op-1","operation_type":"SYNTHETIC_NON_EXECUTING","postconditions":[],"preconditions":[],"target_objects":["table:accounts"]}]',
            "414e414c595a45522d5245434f564552592d4f5045524154494f4e532d56310a",
            "0d49d6e00d88266818e8ba4a05cd96bebba1460a01a89d7ad6c4e4d834f2586b",
        ),
        (
            "postcondition_set_sha256",
            "ANALYZER-RECOVERY-POSTCONDITIONS-V1\n",
            postconditions,
            b'[{"check_id":"SYNTHETIC_CHECK","description":"synthetic only","expected_result":{"count":0},"parameters":{"threshold":1},"postcondition_id":"post-1"}]',
            "414e414c595a45522d5245434f564552592d504f5354434f4e444954494f4e532d56310a",
            "ff973014cb996baa3a77f8dddc0fe41339eb43e40b982a8463798dd64905d730",
        ),
        (
            "restore_plan_sha256",
            "ANALYZER-RECOVERY-RESTORE-PLAN-V1\n",
            restore_plan,
            b'{"backup_method_id":"synthetic-backup-v1","backup_retention":"synthetic-retention-v1","restore_method_id":"synthetic-restore-v1","restore_plan_id":"restore-plan-1","rollback_required":true,"source_backup_immutable":true,"wal_policy":"SQLITE_CONSISTENT_SNAPSHOT_REQUIRED"}',
            "414e414c595a45522d5245434f564552592d524553544f52452d504c414e2d56310a",
            "1b2c34cf014e2294fc3d03465bed285e6757dcec1c11f51eb3c55df104c1a194",
        ),
    ]


def test_g8_jcs_vectors_match_pinned_independent_implementation_and_digest():
    assert importlib.metadata.version("rfc8785") == "0.1.4"
    for field, prefix, value, expected_bytes, prefix_hex, expected_digest in _g8_composite_vectors():
        assert prefix.encode("utf-8").hex() == prefix_hex
        assert prefix.endswith("\n") and not prefix.endswith("\n\n")
        expected_hex = {
            "operation_set_sha256": "5b7b226465736372697074696f6e223a2273796e746865746963206f6e6c79222c22696e70757473223a7b2261223a312c227a223a327d2c226f7065726174696f6e5f6964223a226f702d31222c226f7065726174696f6e5f74797065223a2253594e5448455449435f4e4f4e5f455845435554494e47222c22706f7374636f6e646974696f6e73223a5b5d2c22707265636f6e646974696f6e73223a5b5d2c227461726765745f6f626a65637473223a5b227461626c653a6163636f756e7473225d7d5d",
            "postcondition_set_sha256": "5b7b22636865636b5f6964223a2253594e5448455449435f434845434b222c226465736372697074696f6e223a2273796e746865746963206f6e6c79222c2265787065637465645f726573756c74223a7b22636f756e74223a307d2c22706172616d6574657273223a7b227468726573686f6c64223a317d2c22706f7374636f6e646974696f6e5f6964223a22706f73742d31227d5d",
            "restore_plan_sha256": "7b226261636b75705f6d6574686f645f6964223a2273796e7468657469632d6261636b75702d7631222c226261636b75705f726574656e74696f6e223a2273796e7468657469632d726574656e74696f6e2d7631222c22726573746f72655f6d6574686f645f6964223a2273796e7468657469632d726573746f72652d7631222c22726573746f72655f706c616e5f6964223a22726573746f72652d706c616e2d31222c22726f6c6c6261636b5f7265717569726564223a747275652c22736f757263655f6261636b75705f696d6d757461626c65223a747275652c2277616c5f706f6c696379223a2253514c4954455f434f4e53495354454e545f534e415053484f545f5245515549524544227d",
        }[field]
        independent_bytes = rfc8785.dumps(value)
        assert expected_bytes.hex() == expected_hex
        assert independent_bytes == expected_bytes
        assert canonical_json_bytes(value) == expected_bytes
        assert hashlib.sha256(prefix.encode("utf-8") + independent_bytes).hexdigest() == expected_digest
        assert domain_digest(prefix, expected_bytes) == expected_digest
        assert composite_digest(field, value) == expected_digest


def test_g8_operation_digest_detects_content_order_and_membership_mutations():
    field, _, operations, _, _, expected = _g8_composite_vectors()[0]
    second = dict(operations[0], operation_id="op-2", description="second synthetic operation")
    assert composite_digest(field, operations) == expected
    ordered_pair = [operations[0], second]
    assert composite_digest(field, ordered_pair) != expected
    assert composite_digest(field, [second, operations[0]]) != composite_digest(field, ordered_pair)
    assert composite_digest(field, [dict(operations[0], description="mutated")]) != expected
    assert composite_digest(field, ordered_pair) != composite_digest(field, [operations[0]])
    assert composite_digest(field, []) != expected


def test_g8_postcondition_digest_detects_content_order_and_membership_mutations():
    field, _, postconditions, _, _, expected = _g8_composite_vectors()[1]
    second = dict(postconditions[0], postcondition_id="post-2", description="second synthetic postcondition")
    assert composite_digest(field, postconditions) == expected
    ordered_pair = [postconditions[0], second]
    assert composite_digest(field, [dict(postconditions[0], description="mutated")]) != expected
    assert composite_digest(field, ordered_pair) != expected
    assert composite_digest(field, [second, postconditions[0]]) != composite_digest(field, ordered_pair)
    assert composite_digest(field, ordered_pair) != composite_digest(field, [postconditions[0]])
    assert composite_digest(field, []) != expected


def test_g8_restore_plan_digest_detects_member_mutation():
    field, _, restore_plan, _, _, expected = _g8_composite_vectors()[2]
    assert composite_digest(field, restore_plan) == expected
    changed = dict(restore_plan, backup_retention="different-retention")
    assert composite_digest(field, changed) != expected


def test_g8_domain_prefix_requires_exact_terminal_lf():
    field, prefix, value, canonical, _, expected = _g8_composite_vectors()[0]
    assert domain_digest(prefix + "X\n", canonical) != expected
    with pytest.raises(ValueError):
        domain_digest(prefix.rstrip("\n"), canonical)
