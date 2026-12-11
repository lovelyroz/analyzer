(analyzer) PS D:\winprojects\analyzer> Select-String -Path src/preflight/recovery_artifacts.py -Pattern "class ResourceProfileV1|def _validate_tree|def parse_artifact_bundle" -Context 0,45

> src\preflight\recovery_artifacts.py:19:class ResourceProfileV1:
  src\preflight\recovery_artifacts.py:20:    """Immutable G9 parser/canonicalizer limits; callers cannot override
them."""
  src\preflight\recovery_artifacts.py:21:
  src\preflight\recovery_artifacts.py:22:    profile_id: str = "RECOVERY-ARTIFACT-RESOURCES-V1"
  src\preflight\recovery_artifacts.py:23:    max_artifact_bytes: int = 16 * 1024 * 1024
  src\preflight\recovery_artifacts.py:24:    max_bundle_bytes: int = 32 * 1024 * 1024
  src\preflight\recovery_artifacts.py:25:    max_canonical_bytes: int = 20 * 1024 * 1024
  src\preflight\recovery_artifacts.py:26:    max_depth: int = 64
  src\preflight\recovery_artifacts.py:27:    max_nodes_per_artifact: int = 250_000
  src\preflight\recovery_artifacts.py:28:    max_nodes_per_bundle: int = 500_000
  src\preflight\recovery_artifacts.py:29:    max_array_items: int = 100_000
  src\preflight\recovery_artifacts.py:30:    max_array_items_per_artifact: int = 200_000
  src\preflight\recovery_artifacts.py:31:    max_object_members: int = 100_000
  src\preflight\recovery_artifacts.py:32:    max_object_members_per_artifact: int = 200_000
  src\preflight\recovery_artifacts.py:33:    max_string_bytes: int = 1024 * 1024
  src\preflight\recovery_artifacts.py:34:
  src\preflight\recovery_artifacts.py:35:
  src\preflight\recovery_artifacts.py:36:RESOURCE_PROFILE_V1 = ResourceProfileV1()
  src\preflight\recovery_artifacts.py:37:
  src\preflight\recovery_artifacts.py:38:
  src\preflight\recovery_artifacts.py:39:@dataclass(frozen=True)
  src\preflight\recovery_artifacts.py:40:class ParsedArtifact:
  src\preflight\recovery_artifacts.py:41:    artifact_key: str
  src\preflight\recovery_artifacts.py:42:    value: Any
  src\preflight\recovery_artifacts.py:43:    canonical_bytes: bytes
  src\preflight\recovery_artifacts.py:44:    canonical_sha256: str
  src\preflight\recovery_artifacts.py:45:
  src\preflight\recovery_artifacts.py:46:
  src\preflight\recovery_artifacts.py:47:@dataclass(frozen=True)
  src\preflight\recovery_artifacts.py:48:class Diagnostic:
  src\preflight\recovery_artifacts.py:49:    check_id: str
  src\preflight\recovery_artifacts.py:50:    artifact_key: str | None
  src\preflight\recovery_artifacts.py:51:    detail: str
  src\preflight\recovery_artifacts.py:52:
  src\preflight\recovery_artifacts.py:53:
  src\preflight\recovery_artifacts.py:54:class ArtifactInputError(ValueError):
  src\preflight\recovery_artifacts.py:55:    """Safe, stable parser failure; detail never contains artifact
content."""
  src\preflight\recovery_artifacts.py:56:
  src\preflight\recovery_artifacts.py:57:    def __init__(self, check_id: str, detail: str, artifact_key: str |
None = None):
  src\preflight\recovery_artifacts.py:58:        self.check_id = check_id
  src\preflight\recovery_artifacts.py:59:        self.artifact_key = artifact_key
  src\preflight\recovery_artifacts.py:60:        self.detail = detail
  src\preflight\recovery_artifacts.py:61:        super().__init__(f"{check_id}: {detail}")
  src\preflight\recovery_artifacts.py:62:
  src\preflight\recovery_artifacts.py:63:
  src\preflight\recovery_artifacts.py:64:class _DuplicateKeyError(ValueError):
> src\preflight\recovery_artifacts.py:104:def _validate_tree(value: Any, artifact_key: str) -> tuple[int, int, int]:
  src\preflight\recovery_artifacts.py:105:    """Return (value_nodes, aggregate_array_items,
aggregate_object_members)."""
  src\preflight\recovery_artifacts.py:106:    nodes = 0
  src\preflight\recovery_artifacts.py:107:    array_items = 0
  src\preflight\recovery_artifacts.py:108:    object_members = 0
  src\preflight\recovery_artifacts.py:109:
  src\preflight\recovery_artifacts.py:110:    def visit(item: Any, depth: int) -> None:
  src\preflight\recovery_artifacts.py:111:        nonlocal nodes, array_items, object_members
  src\preflight\recovery_artifacts.py:112:        if depth > RESOURCE_PROFILE_V1.max_depth:
  src\preflight\recovery_artifacts.py:113:            raise ArtifactInputError(
  src\preflight\recovery_artifacts.py:114:                "LIMIT_JSON_DEPTH", "JSON nesting depth exceeds the
profile limit", artifact_key
  src\preflight\recovery_artifacts.py:115:            )
  src\preflight\recovery_artifacts.py:116:        nodes += 1
  src\preflight\recovery_artifacts.py:117:        if nodes > RESOURCE_PROFILE_V1.max_nodes_per_artifact:
  src\preflight\recovery_artifacts.py:118:            raise ArtifactInputError(
  src\preflight\recovery_artifacts.py:119:                "LIMIT_JSON_NODES", "JSON value-node count exceeds the
artifact limit", artifact_key
  src\preflight\recovery_artifacts.py:120:            )
  src\preflight\recovery_artifacts.py:121:        if item is None or isinstance(item, (bool, int)):
  src\preflight\recovery_artifacts.py:122:            if isinstance(item, int) and not isinstance(item, bool):
  src\preflight\recovery_artifacts.py:123:                if item < SAFE_INTEGER_MIN or item > SAFE_INTEGER_MAX:
  src\preflight\recovery_artifacts.py:124:                    raise ArtifactInputError(
  src\preflight\recovery_artifacts.py:125:                        "UNSAFE_INTEGER", "integer is outside the
interoperable safe range", artifact_key
  src\preflight\recovery_artifacts.py:126:                    )
  src\preflight\recovery_artifacts.py:127:            return
  src\preflight\recovery_artifacts.py:128:        if isinstance(item, str):
  src\preflight\recovery_artifacts.py:129:            _check_unicode_scalar(item, artifact_key)
  src\preflight\recovery_artifacts.py:130:            return
  src\preflight\recovery_artifacts.py:131:        if isinstance(item, list):
  src\preflight\recovery_artifacts.py:132:            direct = len(item)
  src\preflight\recovery_artifacts.py:133:            if direct > RESOURCE_PROFILE_V1.max_array_items:
  src\preflight\recovery_artifacts.py:134:                raise ArtifactInputError(
  src\preflight\recovery_artifacts.py:135:                    "LIMIT_ARRAY_ITEMS", "one array exceeds the
direct-item limit", artifact_key
  src\preflight\recovery_artifacts.py:136:                )
  src\preflight\recovery_artifacts.py:137:            array_items += direct
  src\preflight\recovery_artifacts.py:138:            if array_items >
RESOURCE_PROFILE_V1.max_array_items_per_artifact:
  src\preflight\recovery_artifacts.py:139:                raise ArtifactInputError(
  src\preflight\recovery_artifacts.py:140:                    "LIMIT_ARRAY_ITEMS_TOTAL", "aggregate array items
exceed the artifact limit", artifact_key
  src\preflight\recovery_artifacts.py:141:                )
  src\preflight\recovery_artifacts.py:142:            for child in item:
  src\preflight\recovery_artifacts.py:143:                visit(child, depth + 1)
  src\preflight\recovery_artifacts.py:144:            return
  src\preflight\recovery_artifacts.py:145:        if isinstance(item, dict):
  src\preflight\recovery_artifacts.py:146:            direct = len(item)
  src\preflight\recovery_artifacts.py:147:            if direct > RESOURCE_PROFILE_V1.max_object_members:
  src\preflight\recovery_artifacts.py:148:                raise ArtifactInputError(
  src\preflight\recovery_artifacts.py:149:                    "LIMIT_OBJECT_MEMBERS", "one object exceeds the
direct-member limit", artifact_key
> src\preflight\recovery_artifacts.py:305:def parse_artifact_bundle(artifacts: Mapping[str, bytes | str]) ->
tuple[ParsedArtifact, ...]:
  src\preflight\recovery_artifacts.py:306:    """Preflight aggregate raw size, then parse a named in-memory
artifact bundle."""
  src\preflight\recovery_artifacts.py:307:    if not isinstance(artifacts, Mapping) or not artifacts:
  src\preflight\recovery_artifacts.py:308:        raise ArtifactInputError("INVALID_BUNDLE", "at least one named
artifact is required")
  src\preflight\recovery_artifacts.py:309:    total_bytes = 0
  src\preflight\recovery_artifacts.py:310:    normalized: list[tuple[str, bytes]] = []
  src\preflight\recovery_artifacts.py:311:    for artifact_key, raw_value in artifacts.items():
  src\preflight\recovery_artifacts.py:312:        if not isinstance(artifact_key, str) or not artifact_key.strip():
  src\preflight\recovery_artifacts.py:313:            raise ArtifactInputError("INVALID_BUNDLE_KEY", "artifact keys
must be non-empty strings")
  src\preflight\recovery_artifacts.py:314:        raw = _payload_bytes(raw_value, artifact_key)
  src\preflight\recovery_artifacts.py:315:        if len(raw) > RESOURCE_PROFILE_V1.max_artifact_bytes:
  src\preflight\recovery_artifacts.py:316:            raise ArtifactInputError(
  src\preflight\recovery_artifacts.py:317:                "LIMIT_ARTIFACT_BYTES", "raw artifact exceeds the
per-artifact byte limit", artifact_key
  src\preflight\recovery_artifacts.py:318:            )
  src\preflight\recovery_artifacts.py:319:        total_bytes += len(raw)
  src\preflight\recovery_artifacts.py:320:        if total_bytes > RESOURCE_PROFILE_V1.max_bundle_bytes:
  src\preflight\recovery_artifacts.py:321:            raise ArtifactInputError(
  src\preflight\recovery_artifacts.py:322:                "LIMIT_BUNDLE_BYTES", "aggregate raw artifact bytes
exceed the bundle limit", artifact_key
  src\preflight\recovery_artifacts.py:323:            )
  src\preflight\recovery_artifacts.py:324:        normalized.append((artifact_key, raw))
  src\preflight\recovery_artifacts.py:325:
  src\preflight\recovery_artifacts.py:326:    total_nodes = 0
  src\preflight\recovery_artifacts.py:327:    parsed: list[ParsedArtifact] = []
  src\preflight\recovery_artifacts.py:328:    for artifact_key, raw in normalized:
  src\preflight\recovery_artifacts.py:329:        item = parse_artifact_bytes(raw, artifact_key=artifact_key)
  src\preflight\recovery_artifacts.py:330:        total_nodes += _validate_tree(item.value, artifact_key)[0]
  src\preflight\recovery_artifacts.py:331:        if total_nodes > RESOURCE_PROFILE_V1.max_nodes_per_bundle:
  src\preflight\recovery_artifacts.py:332:            raise ArtifactInputError(
  src\preflight\recovery_artifacts.py:333:                "LIMIT_JSON_NODES", "aggregate JSON value-node count
exceeds the bundle limit", artifact_key
  src\preflight\recovery_artifacts.py:334:            )
  src\preflight\recovery_artifacts.py:335:        parsed.append(item)
  src\preflight\recovery_artifacts.py:336:    return tuple(parsed)
  src\preflight\recovery_artifacts.py:337:
  src\preflight\recovery_artifacts.py:338:def domain_digest(prefix: str, canonical_bytes: bytes) -> str:
  src\preflight\recovery_artifacts.py:339:    """Return SHA-256(prefix UTF-8 || canonical bytes); prefix must
include its LF."""
  src\preflight\recovery_artifacts.py:340:    if not isinstance(prefix, str) or not prefix.endswith("\n"):
  src\preflight\recovery_artifacts.py:341:        raise ValueError("domain prefix must be a string ending in
exactly one LF")
  src\preflight\recovery_artifacts.py:342:    if prefix.endswith("\n\n"):
  src\preflight\recovery_artifacts.py:343:        raise ValueError("domain prefix must contain exactly one terminal
LF")
  src\preflight\recovery_artifacts.py:344:    return hashlib.sha256(prefix.encode("utf-8") +
canonical_bytes).hexdigest()
  src\preflight\recovery_artifacts.py:345:
  src\preflight\recovery_artifacts.py:346:
  src\preflight\recovery_artifacts.py:347:
  src\preflight\recovery_artifacts.py:348:def envelope_digest(artifact: Mapping[str, Any]) -> str:
  src\preflight\recovery_artifacts.py:349:    """Compute the DB-DES-035 digest over the complete envelope minus
top-level integrity."""
  src\preflight\recovery_artifacts.py:350:    if not isinstance(artifact, Mapping):