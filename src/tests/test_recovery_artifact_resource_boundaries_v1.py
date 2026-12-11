from dataclasses import replace
import pytest
import src.preflight.recovery_artifacts as artifacts

def _set_profile(monkeypatch, **changes):
    monkeypatch.setattr(artifacts, "RESOURCE_PROFILE_V1",
                        replace(artifacts.RESOURCE_PROFILE_V1, **changes))

@pytest.mark.parametrize(("n", "err"), [(7, None), (8, None), (9, "LIMIT_ARTIFACT_BYTES")])
def test_raw_artifact_byte_boundary(monkeypatch, n, err):
    _set_profile(monkeypatch, max_artifact_bytes=8)
    raw = b"null" + b" " * (n - 4)
    if err:
        with pytest.raises(artifacts.ArtifactInputError) as e:
            artifacts.parse_artifact_bytes(raw)
        assert e.value.check_id == err
    else:
        assert artifacts.parse_artifact_bytes(raw).value is None

@pytest.mark.parametrize(("n", "err"), [(7, None), (8, None), (9, "LIMIT_BUNDLE_BYTES")])
def test_bundle_byte_boundary(monkeypatch, n, err):
    _set_profile(monkeypatch, max_artifact_bytes=16, max_bundle_bytes=8)
    source = "null" + " " * (n - 4)
    if err:
        with pytest.raises(artifacts.ArtifactInputError) as e:
            artifacts.parse_artifact_bundle({"manifest": source})
        assert e.value.check_id == err
    else:
        assert len(artifacts.parse_artifact_bundle({"manifest": source})) == 1

@pytest.mark.parametrize(("n", "err"), [(7, None), (8, None), (9, "LIMIT_CANONICAL_BYTES")])
def test_canonical_output_byte_boundary(monkeypatch, n, err):
    _set_profile(monkeypatch, max_canonical_bytes=8)
    value = "x" * (n - 2)
    if err:
        with pytest.raises(artifacts.ArtifactInputError) as e:
            artifacts.canonical_json_bytes(value)
        assert e.value.check_id == err
    else:
        assert len(artifacts.canonical_json_bytes(value)) == n

@pytest.mark.parametrize(("source", "err"), [
    ("null", None), ("[1]", None), ("[[1]]", "LIMIT_JSON_NODES")
])
def test_node_count_boundary(monkeypatch, source, err):
    _set_profile(monkeypatch, max_nodes_per_artifact=2)
    if err:
        with pytest.raises(artifacts.ArtifactInputError) as e:
            artifacts.parse_artifact_text(source)
        assert e.value.check_id == err
    else:
        artifacts.parse_artifact_text(source)

@pytest.mark.parametrize(("source", "err"), [
    ("[1]", None), ("[1,2]", None), ("[1,2,3]", "LIMIT_ARRAY_ITEMS")
])
def test_direct_array_item_boundary(monkeypatch, source, err):
    _set_profile(monkeypatch, max_array_items=2)
    if err:
        with pytest.raises(artifacts.ArtifactInputError) as e:
            artifacts.parse_artifact_text(source)
        assert e.value.check_id == err
    else:
        artifacts.parse_artifact_text(source)

@pytest.mark.parametrize(("source", "err"), [
    ('{"a":[1]}', None), ('{"a":[1],"b":[2]}', None),
    ('{"a":[1],"b":[2,3]}', "LIMIT_ARRAY_ITEMS_TOTAL")
])
def test_aggregate_array_item_boundary(monkeypatch, source, err):
    _set_profile(monkeypatch, max_array_items=10, max_array_items_per_artifact=2)
    if err:
        with pytest.raises(artifacts.ArtifactInputError) as e:
            artifacts.parse_artifact_text(source)
        assert e.value.check_id == err
    else:
        artifacts.parse_artifact_text(source)

@pytest.mark.parametrize(("source", "err"), [
    ('{"a":1}', None), ('{"a":1,"b":2}', None),
    ('{"a":1,"b":2,"c":3}', "LIMIT_OBJECT_MEMBERS")
])
def test_direct_object_member_boundary(monkeypatch, source, err):
    _set_profile(monkeypatch, max_object_members=2)
    if err:
        with pytest.raises(artifacts.ArtifactInputError) as e:
            artifacts.parse_artifact_text(source)
        assert e.value.check_id == err
    else:
        artifacts.parse_artifact_text(source)

@pytest.mark.parametrize(("source", "err"), [
    ('{"a":1}', None), ('{"a":1,"b":2}', None),
    ('{"a":1,"b":2,"c":3}', "LIMIT_OBJECT_MEMBERS_TOTAL")
])
def test_aggregate_object_member_boundary(monkeypatch, source, err):
    _set_profile(monkeypatch, max_object_members=10, max_object_members_per_artifact=2)
    if err:
        with pytest.raises(artifacts.ArtifactInputError) as e:
            artifacts.parse_artifact_text(source)
        assert e.value.check_id == err
    else:
        artifacts.parse_artifact_text(source)

@pytest.mark.parametrize(("source", "err"), [
    ('"abc"', None), ('"abcd"', None), ('"abcde"', "LIMIT_STRING_BYTES")
])
def test_string_utf8_byte_boundary(monkeypatch, source, err):
    _set_profile(monkeypatch, max_string_bytes=4)
    if err:
        with pytest.raises(artifacts.ArtifactInputError) as e:
            artifacts.parse_artifact_text(source)
        assert e.value.check_id == err
    else:
        artifacts.parse_artifact_text(source)

@pytest.mark.parametrize(("source", "err"), [
    ("null", None), ("[1]", None), ("[[1]]", "LIMIT_JSON_DEPTH")
])
def test_depth_boundary(monkeypatch, source, err):
    _set_profile(monkeypatch, max_depth=2)
    if err:
        with pytest.raises(artifacts.ArtifactInputError) as e:
            artifacts.parse_artifact_text(source)
        assert e.value.check_id == err
    else:
        artifacts.parse_artifact_text(source)
