"""Deterministic, side-effect-free parsing primitives for Recovery Artifact Milestone A.

This module intentionally stops before artifact-schema acceptance. It never opens
paths, databases, backups, sockets, subprocesses, or a system clock.
"""
from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass
from typing import Any, Mapping


SAFE_INTEGER_MAX = (1 << 53) - 1
SAFE_INTEGER_MIN = -SAFE_INTEGER_MAX


@dataclass(frozen=True)
class ResourceProfileV1:
    """Immutable G9 parser/canonicalizer limits; callers cannot override them."""

    profile_id: str = "RECOVERY-ARTIFACT-RESOURCES-V1"
    max_artifact_bytes: int = 16 * 1024 * 1024
    max_bundle_bytes: int = 32 * 1024 * 1024
    max_canonical_bytes: int = 20 * 1024 * 1024
    max_depth: int = 64
    max_nodes_per_artifact: int = 250_000
    max_nodes_per_bundle: int = 500_000
    max_array_items: int = 100_000
    max_array_items_per_artifact: int = 200_000
    max_object_members: int = 100_000
    max_object_members_per_artifact: int = 200_000
    max_string_bytes: int = 1024 * 1024


RESOURCE_PROFILE_V1 = ResourceProfileV1()


@dataclass(frozen=True)
class ParsedArtifact:
    artifact_key: str
    value: Any
    canonical_bytes: bytes
    canonical_sha256: str


@dataclass(frozen=True)
class Diagnostic:
    check_id: str
    artifact_key: str | None
    detail: str


class ArtifactInputError(ValueError):
    """Safe, stable parser failure; detail never contains artifact content."""

    def __init__(self, check_id: str, detail: str, artifact_key: str | None = None):
        self.check_id = check_id
        self.artifact_key = artifact_key
        self.detail = detail
        super().__init__(f"{check_id}: {detail}")


class _DuplicateKeyError(ValueError):
    pass


def _reject_duplicate_keys(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for key, value in pairs:
        if key in result:
            raise _DuplicateKeyError
        result[key] = value
    return result


def _reject_float(_: str) -> None:
    raise ValueError("floating-point values are not supported")


def _reject_constant(_: str) -> None:
    raise ValueError("non-finite numeric values are not supported")


def _check_unicode_scalar(value: str, artifact_key: str) -> int:
    try:
        encoded = value.encode("utf-8", errors="strict")
    except UnicodeEncodeError:
        raise ArtifactInputError(
            "INVALID_UNICODE_SCALAR", "string contains an unpaired surrogate", artifact_key
        ) from None
    if len(encoded) > RESOURCE_PROFILE_V1.max_string_bytes:
        raise ArtifactInputError(
            "LIMIT_STRING_BYTES", "decoded string/key exceeds the UTF-8 byte limit", artifact_key
        )
    return len(encoded)


def _utf16_sort_key(value: str) -> bytes:
    # RFC 8785 orders property names by UTF-16 code units, not Unicode code points.
    return value.encode("utf-16-be", errors="strict")


def _validate_tree(value: Any, artifact_key: str) -> tuple[int, int, int]:
    """Return (value_nodes, aggregate_array_items, aggregate_object_members)."""
    nodes = 0
    array_items = 0
    object_members = 0

    def visit(item: Any, depth: int) -> None:
        nonlocal nodes, array_items, object_members
        if depth > RESOURCE_PROFILE_V1.max_depth:
            raise ArtifactInputError(
                "LIMIT_JSON_DEPTH", "JSON nesting depth exceeds the profile limit", artifact_key
            )
        nodes += 1
        if nodes > RESOURCE_PROFILE_V1.max_nodes_per_artifact:
            raise ArtifactInputError(
                "LIMIT_JSON_NODES", "JSON value-node count exceeds the artifact limit", artifact_key
            )
        if item is None or isinstance(item, (bool, int)):
            if isinstance(item, int) and not isinstance(item, bool):
                if item < SAFE_INTEGER_MIN or item > SAFE_INTEGER_MAX:
                    raise ArtifactInputError(
                        "UNSAFE_INTEGER", "integer is outside the interoperable safe range", artifact_key
                    )
            return
        if isinstance(item, str):
            _check_unicode_scalar(item, artifact_key)
            return
        if isinstance(item, list):
            direct = len(item)
            if direct > RESOURCE_PROFILE_V1.max_array_items:
                raise ArtifactInputError(
                    "LIMIT_ARRAY_ITEMS", "one array exceeds the direct-item limit", artifact_key
                )
            array_items += direct
            if array_items > RESOURCE_PROFILE_V1.max_array_items_per_artifact:
                raise ArtifactInputError(
                    "LIMIT_ARRAY_ITEMS_TOTAL", "aggregate array items exceed the artifact limit", artifact_key
                )
            for child in item:
                visit(child, depth + 1)
            return
        if isinstance(item, dict):
            direct = len(item)
            if direct > RESOURCE_PROFILE_V1.max_object_members:
                raise ArtifactInputError(
                    "LIMIT_OBJECT_MEMBERS", "one object exceeds the direct-member limit", artifact_key
                )
            object_members += direct
            if object_members > RESOURCE_PROFILE_V1.max_object_members_per_artifact:
                raise ArtifactInputError(
                    "LIMIT_OBJECT_MEMBERS_TOTAL", "aggregate object members exceed the artifact limit", artifact_key
                )
            for key, child in item.items():
                if not isinstance(key, str):
                    raise ArtifactInputError(
                        "INVALID_OBJECT_KEY", "JSON object keys must be strings", artifact_key
                    )
                _check_unicode_scalar(key, artifact_key)
                visit(child, depth + 1)
            return
        raise ArtifactInputError(
            "UNSUPPORTED_JSON_VALUE", "parser produced an unsupported JSON value", artifact_key
        )

    visit(value, 1)
    return nodes, array_items, object_members


def _quote_string(value: str) -> str:
    # ensure_ascii=False retains Unicode exactly; separators/escapes match JCS for strings.
    return json.dumps(value, ensure_ascii=False, separators=(",", ":"), allow_nan=False)


def _canonicalize(value: Any, output: bytearray, artifact_key: str) -> None:
    """Append canonical UTF-8 incrementally, enforcing the output ceiling before growth."""
    def append(part: str) -> None:
        encoded = part.encode("utf-8", errors="strict")
        if len(output) + len(encoded) > RESOURCE_PROFILE_V1.max_canonical_bytes:
            raise ArtifactInputError(
                "LIMIT_CANONICAL_BYTES",
                "canonical UTF-8 output exceeds the profile limit",
                artifact_key,
            )
        output.extend(encoded)

    if value is None:
        append("null")
    elif value is True:
        append("true")
    elif value is False:
        append("false")
    elif isinstance(value, int):
        if value < SAFE_INTEGER_MIN or value > SAFE_INTEGER_MAX:
            raise ValueError("integer outside safe range")
        append(str(value))
    elif isinstance(value, str):
        append(_quote_string(value))
    elif isinstance(value, list):
        append("[")
        for index, item in enumerate(value):
            if index:
                append(",")
            _canonicalize(item, output, artifact_key)
        append("]")
    elif isinstance(value, dict):
        append("{")
        keys = sorted(value, key=_utf16_sort_key)
        for index, key in enumerate(keys):
            if index:
                append(",")
            append(_quote_string(key))
            append(":")
            _canonicalize(value[key], output, artifact_key)
        append("}")
    else:
        raise ValueError("unsupported canonical JSON value")


def canonical_json_bytes(value: Any, *, artifact_key: str = "artifact") -> bytes:
    """Serialize the supported integer-only JSON subset with bounded RFC 8785 output."""
    _validate_tree(value, artifact_key)
    output = bytearray()
    try:
        _canonicalize(value, output, artifact_key)
    except ArtifactInputError:
        raise
    except (UnicodeEncodeError, ValueError):
        raise ArtifactInputError(
            "CANONICALIZATION_FAILED", "value cannot be represented by the V1 canonicalizer", artifact_key
        ) from None
    return bytes(output)


def parse_artifact_bytes(raw: bytes, *, artifact_key: str = "artifact") -> ParsedArtifact:
    """Strictly parse one in-memory artifact and return its bounded canonical bytes."""
    if not isinstance(raw, bytes):
        raise ArtifactInputError("INVALID_INPUT_TYPE", "artifact input must be bytes", artifact_key)
    if len(raw) > RESOURCE_PROFILE_V1.max_artifact_bytes:
        raise ArtifactInputError(
            "LIMIT_ARTIFACT_BYTES", "raw artifact exceeds the per-artifact byte limit", artifact_key
        )
    if raw.startswith(b"\xef\xbb\xbf"):
        raise ArtifactInputError("UTF8_BOM_FORBIDDEN", "UTF-8 BOM is not permitted", artifact_key)
    try:
        source = raw.decode("utf-8", errors="strict")
    except UnicodeDecodeError:
        raise ArtifactInputError("INVALID_UTF8", "artifact is not valid UTF-8", artifact_key) from None
    try:
        value = json.loads(
            source,
            object_pairs_hook=_reject_duplicate_keys,
            parse_float=_reject_float,
            parse_constant=_reject_constant,
        )
    except _DuplicateKeyError:
        raise ArtifactInputError(
            "DUPLICATE_JSON_KEY", "duplicate object member name", artifact_key
        ) from None
    except RecursionError:
        raise ArtifactInputError(
            "LIMIT_JSON_DEPTH", "JSON parser recursion limit was exceeded", artifact_key
        ) from None
    except (json.JSONDecodeError, ValueError):
        raise ArtifactInputError(
            "INVALID_JSON_OR_NUMBER", "JSON syntax or numeric policy validation failed", artifact_key
        ) from None
    canonical = canonical_json_bytes(value, artifact_key=artifact_key)
    return ParsedArtifact(
        artifact_key=artifact_key,
        value=value,
        canonical_bytes=canonical,
        canonical_sha256=hashlib.sha256(canonical).hexdigest(),
    )


def _utf8_byte_length(value: str, artifact_key: str, *, limit: int) -> int:
    """Count strict UTF-8 bytes without allocating an encoded copy of caller text."""
    total = 0
    for character in value:
        codepoint = ord(character)
        if 0xD800 <= codepoint <= 0xDFFF:
            raise ArtifactInputError(
                "INVALID_UNICODE_SCALAR", "artifact text contains an unpaired surrogate", artifact_key
            )
        if codepoint <= 0x7F:
            total += 1
        elif codepoint <= 0x7FF:
            total += 2
        elif codepoint <= 0xFFFF:
            total += 3
        else:
            total += 4
        if total > limit:
            raise ArtifactInputError(
                "LIMIT_ARTIFACT_BYTES", "raw artifact exceeds the per-artifact byte limit", artifact_key
            )
    return total


def _encode_utf8_text(value: str, artifact_key: str) -> bytes:
    try:
        return value.encode("utf-8", errors="strict")
    except UnicodeEncodeError:
        raise ArtifactInputError(
            "INVALID_UNICODE_SCALAR", "artifact text contains an unpaired surrogate", artifact_key
        ) from None


def parse_artifact_text(source: str, *, artifact_key: str = "artifact") -> ParsedArtifact:
    """Preflight UTF-8 size before allocating encoded bytes, then parse caller text."""
    if not isinstance(source, str):
        raise ArtifactInputError("INVALID_INPUT_TYPE", "artifact text input must be str", artifact_key)
    _utf8_byte_length(source, artifact_key, limit=RESOURCE_PROFILE_V1.max_artifact_bytes)
    return parse_artifact_bytes(_encode_utf8_text(source, artifact_key), artifact_key=artifact_key)


def _payload_bytes(raw: bytes | str, artifact_key: str) -> bytes:
    if isinstance(raw, bytes):
        return raw
    if isinstance(raw, str):
        return _encode_utf8_text(raw, artifact_key)
    raise ArtifactInputError("INVALID_INPUT_TYPE", "artifact input must be bytes or text", artifact_key)


def parse_artifact_bundle(artifacts: Mapping[str, bytes | str]) -> tuple[ParsedArtifact, ...]:
    """Preflight every raw byte length before encoding text or parsing any artifact."""
    if not isinstance(artifacts, Mapping) or not artifacts:
        raise ArtifactInputError("INVALID_BUNDLE", "at least one named artifact is required")

    total_bytes = 0
    normalized: list[tuple[str, bytes | str]] = []
    for artifact_key, raw_value in artifacts.items():
        if not isinstance(artifact_key, str) or not artifact_key.strip():
            raise ArtifactInputError("INVALID_BUNDLE_KEY", "artifact keys must be non-empty strings")

        if isinstance(raw_value, bytes):
            raw_size = len(raw_value)
        elif isinstance(raw_value, str):
            raw_size = _utf8_byte_length(
                raw_value, artifact_key, limit=RESOURCE_PROFILE_V1.max_artifact_bytes
            )
        else:
            raise ArtifactInputError(
                "INVALID_INPUT_TYPE", "artifact input must be bytes or text", artifact_key
            )

        if raw_size > RESOURCE_PROFILE_V1.max_artifact_bytes:
            raise ArtifactInputError(
                "LIMIT_ARTIFACT_BYTES", "raw artifact exceeds the per-artifact byte limit", artifact_key
            )
        total_bytes += raw_size
        if total_bytes > RESOURCE_PROFILE_V1.max_bundle_bytes:
            raise ArtifactInputError(
                "LIMIT_BUNDLE_BYTES", "aggregate raw artifact bytes exceed the bundle limit", artifact_key
            )
        normalized.append((artifact_key, raw_value))

    parsed: list[ParsedArtifact] = []
    total_nodes = 0
    for artifact_key, raw_value in normalized:
        raw = _payload_bytes(raw_value, artifact_key)
        item = parse_artifact_bytes(raw, artifact_key=artifact_key)
        total_nodes += _validate_tree(item.value, artifact_key)[0]
        if total_nodes > RESOURCE_PROFILE_V1.max_nodes_per_bundle:
            raise ArtifactInputError(
                "LIMIT_JSON_NODES", "aggregate JSON value-node count exceeds the bundle limit", artifact_key
            )
        parsed.append(item)
    return tuple(parsed)

def domain_digest(prefix: str, canonical_bytes: bytes) -> str:
    """Return SHA-256(prefix UTF-8 || canonical bytes); prefix must include its LF."""
    if not isinstance(prefix, str) or not prefix.endswith("\n"):
        raise ValueError("domain prefix must be a string ending in exactly one LF")
    if prefix.endswith("\n\n"):
        raise ValueError("domain prefix must contain exactly one terminal LF")
    return hashlib.sha256(prefix.encode("utf-8") + canonical_bytes).hexdigest()



def envelope_digest(artifact: Mapping[str, Any]) -> str:
    """Compute the DB-DES-035 digest over the complete envelope minus top-level integrity."""
    if not isinstance(artifact, Mapping):
        raise ValueError("artifact envelope must be an object")
    artifact_type = artifact.get("artifact_type")
    prefix = ENVELOPE_DOMAIN_PREFIXES_V1.get(artifact_type)
    if prefix is None:
        raise ValueError("unsupported artifact_type for envelope digest")
    if "integrity" not in artifact:
        raise ValueError("artifact envelope is missing integrity")
    digest_input = {key: value for key, value in artifact.items() if key != "integrity"}
    return domain_digest(prefix, canonical_json_bytes(digest_input))



def validate_artifact_envelope(artifact: Mapping[str, Any]) -> str:
    """Validate the closed-world V1 envelope and return its verified digest.

    Payload nested schemas are deliberately validated by a later, separate stage.
    This function never treats an envelope pass as full Artifact validity.
    """
    import re
    from datetime import datetime

    if not isinstance(artifact, Mapping):
        raise ArtifactInputError("INVALID_ENVELOPE", "envelope must be a JSON object")
    required = {
        "artifact_type", "schema_version", "artifact_id", "created_at_utc",
        "producer", "payload", "integrity",
    }
    if set(artifact) != required:
        raise ArtifactInputError(
            "INVALID_ENVELOPE", "envelope keys do not exactly match the V1 contract"
        )
    artifact_type = artifact["artifact_type"]
    if not isinstance(artifact_type, str) or artifact_type not in ENVELOPE_DOMAIN_PREFIXES_V1:
        raise ArtifactInputError("UNSUPPORTED_ARTIFACT_TYPE", "artifact_type is not supported")
    if artifact["schema_version"] != "1.0.0":
        raise ArtifactInputError("UNSUPPORTED_SCHEMA_VERSION", "schema_version is not supported")
    artifact_id = artifact["artifact_id"]
    if (
        not isinstance(artifact_id, str) or not 1 <= len(artifact_id) <= 128
        or artifact_id != artifact_id.strip()
    ):
        raise ArtifactInputError("INVALID_ENVELOPE", "artifact_id violates its string constraints")
    timestamp = artifact["created_at_utc"]
    if not isinstance(timestamp, str) or not re.fullmatch(
        r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d+)?Z", timestamp
    ):
        raise ArtifactInputError("INVALID_TIMESTAMP", "created_at_utc must be RFC 3339 UTC with Z")
    try:
        datetime.fromisoformat(timestamp[:-1] + "+00:00")
    except ValueError:
        raise ArtifactInputError("INVALID_TIMESTAMP", "created_at_utc is not a valid UTC timestamp") from None

    producer = artifact["producer"]
    producer_fields = {
        "tool_name", "tool_version", "build_id", "build_sha256", "source_revision", "runtime_id"
    }
    if not isinstance(producer, dict) or set(producer) != producer_fields:
        raise ArtifactInputError("INVALID_ENVELOPE", "producer object does not match the V1 contract")
    for field, maximum in (("tool_name", 128), ("tool_version", 64), ("build_id", 128)):
        value = producer[field]
        if not isinstance(value, str) or not 1 <= len(value) <= maximum:
            raise ArtifactInputError("INVALID_ENVELOPE", f"producer.{field} violates its string constraints")
    if not isinstance(producer["build_sha256"], str) or not re.fullmatch(
        r"[0-9a-f]{64}", producer["build_sha256"]
    ):
        raise ArtifactInputError("INVALID_DIGEST", "producer.build_sha256 must be lowercase SHA-256")
    for field in ("source_revision", "runtime_id"):
        value = producer[field]
        if value is not None and (not isinstance(value, str) or not value):
            raise ArtifactInputError("INVALID_ENVELOPE", f"producer.{field} must be a non-empty string or null")

    if not isinstance(artifact["payload"], dict):
        raise ArtifactInputError("INVALID_ENVELOPE", "payload must be an object")
    integrity = artifact["integrity"]
    integrity_fields = {
        "algorithm", "canonicalization", "canonicalization_version", "digest_scope", "digest"
    }
    if not isinstance(integrity, dict) or set(integrity) != integrity_fields:
        raise ArtifactInputError("INVALID_ENVELOPE", "integrity object does not match the V1 contract")
    expected_integrity = {
        "algorithm": "SHA-256",
        "canonicalization": "RFC8785-JCS",
        "canonicalization_version": "1",
        "digest_scope": "ENVELOPE_WITHOUT_TOP_LEVEL_INTEGRITY",
    }
    if any(integrity.get(key) != value for key, value in expected_integrity.items()):
        raise ArtifactInputError("INVALID_ENVELOPE", "integrity profile is not the supported V1 profile")
    supplied_digest = integrity["digest"]
    if not isinstance(supplied_digest, str) or not re.fullmatch(r"[0-9a-f]{64}", supplied_digest):
        raise ArtifactInputError("INVALID_DIGEST", "integrity.digest must be lowercase SHA-256")
    computed_digest = envelope_digest(artifact)
    if computed_digest != supplied_digest:
        raise ArtifactInputError("DIGEST_MISMATCH", "envelope digest does not match canonical content")
    return computed_digest


def composite_digest(digest_field: str, source_value: Any) -> str:
    """Compute one of the three adopted G8 full-object/full-array digests."""
    prefix = COMPOSITE_DOMAIN_PREFIXES_V1.get(digest_field)
    if prefix is None:
        raise ValueError("unsupported composite digest field")
    return domain_digest(prefix, canonical_json_bytes(source_value))


ENVELOPE_DOMAIN_PREFIXES_V1 = {
    "recovery_manifest": "ANALYZER-RECOVERY-MANIFEST-V1\n",
    "preflight_report": "ANALYZER-PREFLIGHT-REPORT-V1\n",
    "recovery_authorization": "ANALYZER-RECOVERY-AUTHORIZATION-V1\n",
}

COMPOSITE_DOMAIN_PREFIXES_V1 = {
    "operation_set_sha256": "ANALYZER-RECOVERY-OPERATIONS-V1\n",
    "postcondition_set_sha256": "ANALYZER-RECOVERY-POSTCONDITIONS-V1\n",
    "restore_plan_sha256": "ANALYZER-RECOVERY-RESTORE-PLAN-V1\n",
}
