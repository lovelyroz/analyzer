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


@pytest.mark.parametrize(("payloads", "expected_error"), [
    ((b"{}", b" null"), None),             # 7 aggregate bytes: max - 1
    ((b"null", b"null"), None),            # 8 aggregate bytes: exact max
    ((b"null", b" null"), "LIMIT_BUNDLE_BYTES"),  # 9 aggregate bytes: max + 1
])
def test_bundle_aggregate_raw_bytes_across_artifacts(monkeypatch, payloads, expected_error):
    _set_profile(monkeypatch, max_artifact_bytes=8, max_bundle_bytes=8)
    bundle = {f"artifact_{i}": raw for i, raw in enumerate(payloads)}
    if expected_error:
        with pytest.raises(artifacts.ArtifactInputError) as caught:
            artifacts.parse_artifact_bundle(bundle)
        assert caught.value.check_id == expected_error
        assert caught.value.artifact_key == "artifact_1"
    else:
        assert len(artifacts.parse_artifact_bundle(bundle)) == 2


@pytest.mark.parametrize(("count", "expected_error"), [
    (1, None), (2, None), (3, "LIMIT_JSON_NODES"),
])
def test_bundle_aggregate_node_count_boundary(monkeypatch, count, expected_error):
    _set_profile(
        monkeypatch,
        max_nodes_per_artifact=10,
        max_nodes_per_bundle=2,
    )
    bundle = {f"artifact_{i}": b"null" for i in range(count)}
    if expected_error:
        with pytest.raises(artifacts.ArtifactInputError) as caught:
            artifacts.parse_artifact_bundle(bundle)
        assert caught.value.check_id == expected_error
        assert caught.value.artifact_key == "artifact_2"
    else:
        assert len(artifacts.parse_artifact_bundle(bundle)) == count


def test_resource_profile_is_immutable_and_not_a_public_parser_override():
    from dataclasses import FrozenInstanceError
    import inspect

    profile = artifacts.RESOURCE_PROFILE_V1
    with pytest.raises(FrozenInstanceError):
        profile.max_depth = 1

    public_parsers = (
        artifacts.parse_artifact_bytes,
        artifacts.parse_artifact_text,
        artifacts.parse_artifact_bundle,
        artifacts.canonical_json_bytes,
    )
    for parser in public_parsers:
        assert "profile" not in inspect.signature(parser).parameters


# Production-profile boundary vectors. These deliberately exercise the adopted V1
# constants, rather than only shrinking the profile with monkeypatch for fast tests.
_MIB = 1024 * 1024


def _padded_null(size):
    assert size >= 4
    return b"null" + b" " * (size - 4)


@pytest.mark.parametrize("size, expected_error", [
    (16 * _MIB - 1, None),
    (16 * _MIB, None),
    (16 * _MIB + 1, "LIMIT_ARTIFACT_BYTES"),
])
def test_production_per_artifact_raw_byte_boundary(size, expected_error):
    raw = _padded_null(size)
    if expected_error:
        with pytest.raises(artifacts.ArtifactInputError) as caught:
            artifacts.parse_artifact_bytes(raw)
        assert caught.value.check_id == expected_error
    else:
        assert artifacts.parse_artifact_bytes(raw).value is None


@pytest.mark.parametrize("sizes, expected_error", [
    ((16 * _MIB, 16 * _MIB - 1), None),
    ((16 * _MIB, 16 * _MIB), None),
    ((16 * _MIB, 16 * _MIB, 1), "LIMIT_BUNDLE_BYTES"),
])
def test_production_aggregate_bundle_raw_byte_boundary(sizes, expected_error):
    bundle = {f"artifact_{i}": _padded_null(size) if size >= 4 else b" "
              for i, size in enumerate(sizes)}
    if expected_error:
        with pytest.raises(artifacts.ArtifactInputError) as caught:
            artifacts.parse_artifact_bundle(bundle)
        assert caught.value.check_id == expected_error
        assert caught.value.artifact_key == "artifact_2"
    else:
        assert len(artifacts.parse_artifact_bundle(bundle)) == 2


def _json_array(size):
    return "[" + ",".join("null" for _ in range(size)) + "]"


@pytest.mark.parametrize("size, expected_error", [
    (100_000 - 1, None),
    (100_000, None),
    (100_000 + 1, "LIMIT_ARRAY_ITEMS"),
])
def test_production_direct_array_item_boundary(size, expected_error):
    source = _json_array(size)
    if expected_error:
        with pytest.raises(artifacts.ArtifactInputError) as caught:
            artifacts.parse_artifact_text(source)
        assert caught.value.check_id == expected_error
    else:
        artifacts.parse_artifact_text(source)


def _root_with_arrays(sizes):
    return "{" + ",".join(
        f'"a{i}":{_json_array(size)}' for i, size in enumerate(sizes)
    ) + "}"


@pytest.mark.parametrize("total, expected_error", [
    (200_000 - 1, None),
    (200_000, None),
    (200_000 + 1, "LIMIT_ARRAY_ITEMS_TOTAL"),
])
def test_production_aggregate_array_item_boundary(total, expected_error):
    first = min(100_000, total)
    second = min(100_000, max(0, total - first))
    third = max(0, total - first - second)
    source = _root_with_arrays((first, second, third))
    if expected_error:
        with pytest.raises(artifacts.ArtifactInputError) as caught:
            artifacts.parse_artifact_text(source)
        assert caught.value.check_id == expected_error
    else:
        artifacts.parse_artifact_text(source)


def _json_object_members(size, prefix):
    return "{" + ",".join(
        f'"{prefix}{i}":null' for i in range(size)
    ) + "}"


@pytest.mark.parametrize("size, expected_error", [
    (100_000 - 1, None),
    (100_000, None),
    (100_000 + 1, "LIMIT_OBJECT_MEMBERS"),
])
def test_production_direct_object_member_boundary(size, expected_error):
    source = _json_object_members(size, "k")
    if expected_error:
        with pytest.raises(artifacts.ArtifactInputError) as caught:
            artifacts.parse_artifact_text(source)
        assert caught.value.check_id == expected_error
    else:
        artifacts.parse_artifact_text(source)


def _root_with_objects(total_members):
    # The root contributes three object members; distribute the remainder over
    # three nested objects, each below the direct-object limit.
    remaining = total_members - 3
    sizes = (
        min(100_000, remaining),
        min(100_000, max(0, remaining - 100_000)),
        max(0, remaining - 200_000),
    )
    return "{" + ",".join(
        f'"o{i}":{_json_object_members(size, f"k{i}_")}'
        for i, size in enumerate(sizes)
    ) + "}"


@pytest.mark.parametrize("total, expected_error", [
    (200_000 - 1, None),
    (200_000, None),
    (200_000 + 1, "LIMIT_OBJECT_MEMBERS_TOTAL"),
])
def test_production_aggregate_object_member_boundary(total, expected_error):
    source = _root_with_objects(total)
    if expected_error:
        with pytest.raises(artifacts.ArtifactInputError) as caught:
            artifacts.parse_artifact_text(source)
        assert caught.value.check_id == expected_error
    else:
        artifacts.parse_artifact_text(source)


@pytest.mark.parametrize("depth, expected_error", [
    (64, None),
    (65, "LIMIT_JSON_DEPTH"),
])
def test_production_json_depth_boundary(depth, expected_error):
    source = "[" * (depth - 1) + "null" + "]" * (depth - 1)
    if expected_error:
        with pytest.raises(artifacts.ArtifactInputError) as caught:
            artifacts.parse_artifact_text(source)
        assert caught.value.check_id == expected_error
    else:
        artifacts.parse_artifact_text(source)


def _production_node_document(target_nodes):
    # One root object + four child containers + N scalar values = target_nodes.
    scalar_count = target_nodes - 5
    array_a = 100_000
    array_b = 100_000
    object_total = scalar_count - array_a - array_b
    object_a = object_total // 2
    object_b = object_total - object_a
    return (
        "{"
        f'"a":[{",".join(["null"] * array_a)}],'
        f'"b":[{",".join(["null"] * array_b)}],'
        f'"c":{_json_object_members(object_a, "c")},'
        f'"d":{_json_object_members(object_b, "d")}'
        "}"
    )


@pytest.mark.parametrize("nodes, expected_error", [
    (250_000 - 1, None),
    (250_000, None),
    (250_000 + 1, "LIMIT_JSON_NODES"),
])
def test_production_per_artifact_node_boundary(nodes, expected_error):
    source = _production_node_document(nodes)
    if expected_error:
        with pytest.raises(artifacts.ArtifactInputError) as caught:
            artifacts.parse_artifact_text(source)
        assert caught.value.check_id == expected_error
    else:
        artifacts.parse_artifact_text(source)


@pytest.mark.parametrize("size, expected_error", [
    (_MIB - 1, None),
    (_MIB, None),
    (_MIB + 1, "LIMIT_STRING_BYTES"),
])
def test_production_utf8_string_byte_boundary(size, expected_error):
    source = '"' + ("x" * size) + '"'
    if expected_error:
        with pytest.raises(artifacts.ArtifactInputError) as caught:
            artifacts.parse_artifact_text(source)
        assert caught.value.check_id == expected_error
    else:
        artifacts.parse_artifact_text(source)


def _canonical_object_of_exact_size(target_bytes):
    # For 20 members with integer values, JCS output length is sum(key lengths)+101.
    key_budget = target_bytes - 101
    lengths = [_MIB] * 19 + [key_budget - 19 * _MIB]
    assert all(0 < length <= _MIB for length in lengths)
    return {
        f"{index:02d}" + ("x" * (length - 2)): 0
        for index, length in enumerate(lengths)
    }


@pytest.mark.parametrize("size, expected_error", [
    (20 * _MIB - 1, None),
    (20 * _MIB, None),
    (20 * _MIB + 1, "LIMIT_CANONICAL_BYTES"),
])
def test_production_canonical_output_byte_boundary(size, expected_error):
    value = _canonical_object_of_exact_size(size)
    if expected_error:
        with pytest.raises(artifacts.ArtifactInputError) as caught:
            artifacts.canonical_json_bytes(value)
        assert caught.value.check_id == expected_error
    else:
        assert len(artifacts.canonical_json_bytes(value)) == size


def _production_bundle_node_artifact():
    return _production_node_document(250_000)


@pytest.mark.parametrize("node_counts, expected_error", [
    ((249_999, 250_000), None),                 # 500,000 - 1
    ((250_000, 250_000), None),                 # exact aggregate maximum
    ((250_000, 250_000, 1), "LIMIT_JSON_NODES"),  # 500,000 + 1
])
def test_production_aggregate_bundle_node_boundary(node_counts, expected_error):
    bundle = {
        f"artifact_{index}": (
            _production_node_document(count) if count > 1 else b"null"
        )
        for index, count in enumerate(node_counts)
    }
    if expected_error:
        with pytest.raises(artifacts.ArtifactInputError) as caught:
            artifacts.parse_artifact_bundle(bundle)
        assert caught.value.check_id == expected_error
        assert caught.value.artifact_key == "artifact_2"
    else:
        assert len(artifacts.parse_artifact_bundle(bundle)) == len(node_counts)
