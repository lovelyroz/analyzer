"""Closed-world structural schema checks for Recovery Artifact V1.

This layer validates only schema structure. It does not authenticate identities,
resolve registries, inspect SQLite, evaluate expiry, or authorize Recovery.
"""
from __future__ import annotations

import hashlib
import re
from typing import Any, Mapping

from .recovery_artifacts import SAFE_INTEGER_MIN, ArtifactInputError, canonical_json_bytes, composite_digest, parse_artifact_bundle, validate_artifact_envelope


class _UnsupportedComponent(Exception):
    pass


def _fail(path: str, message: str, check_id: str = "INVALID_ARTIFACT_SCHEMA") -> None:
    raise ArtifactInputError(check_id, f"{path}: {message}")


def _obj(value: Any, path: str, required: set[str], optional: set[str] = frozenset()) -> dict:
    if not isinstance(value, dict):
        _fail(path, "must be an object")
    keys = set(value)
    missing = required - keys
    extra = keys - required - set(optional)
    if missing:
        _fail(path, "missing required members: " + ",".join(sorted(missing)))
    if extra:
        _fail(path, "unknown members: " + ",".join(sorted(extra)))
    return value


def _str(value: Any, path: str, minimum: int = 1, maximum: int = 4096) -> str:
    if not isinstance(value, str) or not minimum <= len(value) <= maximum or value != value.strip():
        _fail(path, "must be a bounded non-empty string without outer whitespace")
    return value


def _sha(value: Any, path: str) -> str:
    if not isinstance(value, str) or re.fullmatch(r"[0-9a-f]{64}", value) is None:
        _fail(path, "must be lowercase SHA-256")
    return value


def _int(value: Any, path: str, minimum: int = 0) -> int:
    if isinstance(value, bool) or not isinstance(value, int) or value < minimum:
        _fail(path, "must be an integer in the permitted range")
    return value


def _bool(value: Any, path: str) -> bool:
    if not isinstance(value, bool):
        _fail(path, "must be boolean")
    return value


def _enum(value: Any, path: str, allowed: set[str]) -> str:
    if not isinstance(value, str) or value not in allowed:
        _fail(path, "contains an unsupported enum value")
    return value


def _array(value: Any, path: str, minimum: int = 0) -> list:
    if not isinstance(value, list) or len(value) < minimum:
        _fail(path, "must be an array with the required minimum length")
    return value


def _strings(value: Any, path: str, minimum: int = 0, *, sorted_unique: bool = False) -> list[str]:
    items = _array(value, path, minimum)
    for i, item in enumerate(items):
        _str(item, f"{path}[{i}]")
    if len(set(items)) != len(items):
        _fail(path, "duplicate array values are forbidden")
    if sorted_unique and items != sorted(items, key=lambda s: s.encode("utf-8")):
        _fail(path, "set-like array must use UTF-8 bytewise ordering")
    return items


def _exact(value: Any, path: str, fields: set[str]) -> dict:
    return _obj(value, path, fields)


def _validate_source_evidence(items: Any) -> None:
    seen: set[str] = set()
    for i, item in enumerate(_array(items, "payload.source_evidence", 1)):
        p = f"payload.source_evidence[{i}]"
        obj = _exact(item, p, {"evidence_id", "kind", "locator", "sha256", "captured_at_utc", "provenance_note"})
        evidence_id = _str(obj["evidence_id"], p + ".evidence_id", 1, 128)
        if evidence_id in seen:
            _fail(p, "evidence_id must be unique")
        seen.add(evidence_id)
        _enum(obj["kind"], p + ".kind", {"source_control_commit", "release_artifact", "schema_snapshot", "owner_attestation", "other_traceable_artifact"})
        _str(obj["locator"], p + ".locator")
        _sha(obj["sha256"], p + ".sha256")
        _utc(obj["captured_at_utc"], p + ".captured_at_utc")
        _str(obj["provenance_note"], p + ".provenance_note", 1, 2048)


def _utc(value: Any, path: str) -> None:
    from datetime import datetime
    if not isinstance(value, str) or re.fullmatch(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d+)?Z", value) is None:
        _fail(path, "must be RFC 3339 UTC with literal Z")
    try:
        datetime.fromisoformat(value[:-1] + "+00:00")
    except ValueError:
        _fail(path, "must be a real UTC timestamp")



def _typed_value(value: Any, path: str, depth: int = 1) -> None:
    """Validate Amendment 2's opaque typed-JSON value algebra without executing it."""
    if depth > 64:
        _fail(path, "typed value exceeds the supported structural depth")
    if value is None or isinstance(value, bool):
        return
    if isinstance(value, int):
        if value < SAFE_INTEGER_MIN or value > -SAFE_INTEGER_MIN:
            _fail(path, "integer is outside the safe JSON integer range")
        return
    if isinstance(value, str):
        try:
            encoded = value.encode("utf-8", errors="strict")
        except UnicodeEncodeError:
            _fail(path, "string contains an invalid Unicode scalar value")
        if len(encoded) > 1024 * 1024:
            _fail(path, "string exceeds the V1 UTF-8 byte limit")
        return
    if isinstance(value, list):
        for i, item in enumerate(value):
            _typed_value(item, f"{path}[{i}]", depth + 1)
        return
    if isinstance(value, dict):
        for key, item in value.items():
            if not isinstance(key, str):
                _fail(path, "typed object keys must be strings")
            _typed_value(item, f"{path}.{key}", depth + 1)
        return
    _fail(path, "must be a typed JSON value (null, boolean, safe integer, string, array, or object)")


def _validate_backup_set(snapshot: dict) -> None:
    path = "payload.snapshot"
    members = _array(snapshot["members"], path + ".members", 1)
    roles: list[str] = []
    main_db_count = 0
    for i, raw in enumerate(members):
        member_path = f"{path}.members[{i}]"
        if not isinstance(raw, dict):
            _fail(member_path, "must be an object")
        present = raw.get("present")
        if present is True:
            item = _exact(raw, member_path, {"role", "logical_name", "present", "byte_length", "sha256"})
            _int(item["byte_length"], member_path + ".byte_length")
            _sha(item["sha256"], member_path + ".sha256")
        elif present is False:
            item = _exact(raw, member_path, {"role", "logical_name", "present"})
        else:
            _fail(member_path + ".present", "must be boolean")
        role = _enum(item["role"], member_path + ".role", {
            "MAIN_DB", "WAL", "SHM", "OTHER_REQUIRED_SIDEcar"
        })
        roles.append(role)
        _str(item["logical_name"], member_path + ".logical_name")
        _bool(item["present"], member_path + ".present")
        if role == "MAIN_DB":
            main_db_count += 1
            if item["present"] is not True:
                _fail(member_path + ".present", "MAIN_DB must be present")
    if len(roles) != len(set(roles)):
        _fail(path + ".members", "each backup-set role may occur at most once")
    if roles != sorted(roles, key=lambda value: value.encode("utf-8")):
        _fail(path + ".members", "members must be ordered by role")
    if main_db_count != 1:
        _fail(path + ".members", "exactly one present MAIN_DB member is required")
    manifest = {"backup_set_id": snapshot["backup_set_id"], "members": members}
    try:
        expected_digest = hashlib.sha256(canonical_json_bytes(manifest, artifact_key="backup_set_manifest")).hexdigest()
    except ArtifactInputError as exc:
        _fail(path + ".members", "backup-set manifest cannot be canonicalized: " + exc.check_id)
    if snapshot["set_manifest_sha256"] != expected_digest:
        _fail(path + ".set_manifest_sha256", "does not match the canonical backup-set manifest")


def _validate_history_observation(history: Any) -> None:
    p = "payload.history_observation"
    item = _exact(history, p, {
        "table_present", "table_schema_sql", "row_count", "raw_rows", "parsed_rows", "read_status",
        "classification", "legacy_prefix_evidence_ids", "diagnostic_code", "ordering_deterministic",
    })
    _bool(item["table_present"], p + ".table_present")
    if item["table_schema_sql"] is not None:
        _str(item["table_schema_sql"], p + ".table_schema_sql", 0)
    if item["row_count"] is not None:
        _int(item["row_count"], p + ".row_count")
    raw_rows = _array(item["raw_rows"], p + ".raw_rows")
    parseable_ordinals: list[int] = []
    for i, raw in enumerate(raw_rows):
        row_path = f"{p}.raw_rows[{i}]"
        row = _exact(raw, row_path, {"row_ordinal", "version_value", "migration_name_value", "raw_row_sha256"})
        ordinal = _int(row["row_ordinal"], row_path + ".row_ordinal")
        if ordinal != i:
            _fail(row_path + ".row_ordinal", "must be contiguous, zero-based, and preserve raw query order")
        _typed_value(row["version_value"], row_path + ".version_value")
        _typed_value(row["migration_name_value"], row_path + ".migration_name_value")
        _sha(row["raw_row_sha256"], row_path + ".raw_row_sha256")
        typed_row = {
            "row_ordinal": ordinal,
            "version_value": row["version_value"],
            "migration_name_value": row["migration_name_value"],
        }
        expected_row_digest = hashlib.sha256(
            canonical_json_bytes(typed_row, artifact_key="history_raw_row")
        ).hexdigest()
        if row["raw_row_sha256"] != expected_row_digest:
            _fail(row_path + ".raw_row_sha256", "does not match the canonical typed raw row")
        if isinstance(row["version_value"], int) and not isinstance(row["version_value"], bool) and row["version_value"] >= 0 and isinstance(row["migration_name_value"], str):
            parseable_ordinals.append(ordinal)
    if item["row_count"] is not None and item["row_count"] != len(raw_rows):
        _fail(p + ".row_count", "must equal the number of preserved raw rows")
    parsed_rows = _array(item["parsed_rows"], p + ".parsed_rows")
    parsed_ordinals: list[int] = []
    for i, raw in enumerate(parsed_rows):
        row_path = f"{p}.parsed_rows[{i}]"
        row = _exact(raw, row_path, {"raw_row_ordinal", "version", "migration_name"})
        ordinal = _int(row["raw_row_ordinal"], row_path + ".raw_row_ordinal")
        if ordinal >= len(raw_rows):
            _fail(row_path + ".raw_row_ordinal", "must reference an existing raw row")
        if parsed_ordinals and ordinal <= parsed_ordinals[-1]:
            _fail(row_path + ".raw_row_ordinal", "parsed projection must preserve raw-row order without duplicate references")
        raw_row = raw_rows[ordinal]
        if not (isinstance(raw_row["version_value"], int) and not isinstance(raw_row["version_value"], bool) and raw_row["version_value"] >= 0 and isinstance(raw_row["migration_name_value"], str)):
            _fail(row_path, "parsed row must reference a raw row with unambiguous integer/string values")
        _int(row["version"], row_path + ".version")
        _str(row["migration_name"], row_path + ".migration_name")
        if row["version"] != raw_row["version_value"] or row["migration_name"] != raw_row["migration_name_value"]:
            _fail(row_path, "parsed values must exactly project the referenced raw row")
        parsed_ordinals.append(ordinal)
    if parsed_ordinals != parseable_ordinals:
        _fail(p + ".parsed_rows", "must project every unambiguous raw row exactly once and in raw order")
    _enum(item["read_status"], p + ".read_status", {"READ", "ABSENT", "ERROR"})
    classification = _enum(item["classification"], p + ".classification", {
        "EMPTY_DATABASE", "KNOWN_CLEAN", "KNOWN_LEGACY_V9", "HISTORY_ABSENT_SCHEMA_PRESENT",
        "HISTORY_PARTIAL_OR_MALFORMED", "UNKNOWN_SCHEMA", "UNREADABLE_OR_UNSTABLE",
    })
    parseable_versions = [
        raw_rows[ordinal]["version_value"] for ordinal in parseable_ordinals
    ]
    has_duplicate_versions = len(parseable_versions) != len(set(parseable_versions))
    has_malformed_rows = len(parseable_ordinals) != len(raw_rows)
    if (
        (has_duplicate_versions or has_malformed_rows)
        and classification not in {"HISTORY_PARTIAL_OR_MALFORMED", "UNKNOWN_SCHEMA"}
    ):
        _fail(
            p + ".classification",
            "duplicate versions or malformed raw rows require HISTORY_PARTIAL_OR_MALFORMED or UNKNOWN_SCHEMA",
        )
    _strings(item["legacy_prefix_evidence_ids"], p + ".legacy_prefix_evidence_ids")
    if item["diagnostic_code"] is not None:
        _str(item["diagnostic_code"], p + ".diagnostic_code")
    _bool(item["ordering_deterministic"], p + ".ordering_deterministic")


def _validate_variances(items: Any, path: str) -> None:
    """Validate Amendment 2 variance-entry structure without resolving G4 field paths."""
    seen: set[str] = set()
    for i, raw in enumerate(_array(items, path)):
        item_path = f"{path}[{i}]"
        item = _exact(raw, item_path, {
            "variance_id", "field_path", "value_type", "expected_value", "allowed_values", "rationale",
        })
        variance_id = _str(item["variance_id"], item_path + ".variance_id", 1, 128)
        if variance_id in seen:
            _fail(item_path + ".variance_id", "must be unique within the descriptor")
        seen.add(variance_id)
        field_path = _str(item["field_path"], item_path + ".field_path")
        if any(not segment.isidentifier() for segment in field_path.split(".")):
            _fail(item_path + ".field_path", "must be dot-separated identifier segments")
        value_type = _enum(item["value_type"], item_path + ".value_type", {"NULL", "BOOLEAN", "INTEGER", "STRING"})
        expected = item["expected_value"]
        _typed_value(expected, item_path + ".expected_value")
        allowed = _array(item["allowed_values"], item_path + ".allowed_values", 1)
        def matches_type(value: Any) -> bool:
            if value_type == "NULL":
                return value is None
            if value_type == "BOOLEAN":
                return isinstance(value, bool)
            if value_type == "INTEGER":
                return isinstance(value, int) and not isinstance(value, bool) and SAFE_INTEGER_MIN <= value <= -SAFE_INTEGER_MIN
            return isinstance(value, str)
        if not matches_type(expected):
            _fail(item_path + ".expected_value", "must exactly match value_type")
        seen_values: list[Any] = []
        for j, value in enumerate(allowed):
            _typed_value(value, f"{item_path}.allowed_values[{j}]")
            if not matches_type(value):
                _fail(f"{item_path}.allowed_values[{j}]", "must exactly match value_type")
            if value == expected:
                _fail(item_path + ".allowed_values", "must not contain expected_value")
            if any(type(value) is type(previous) and value == previous for previous in seen_values):
                _fail(item_path + ".allowed_values", "values must be unique")
            seen_values.append(value)
        _str(item["rationale"], item_path + ".rationale", 1, 2048)


def _validate_canonical_definition(kind: str, value: Any, path: str) -> None:
    """Validate Amendment 2's closed-world canonical-definition shape only."""
    if kind == "table":
        obj = _exact(value, path, {"columns", "constraints", "without_rowid", "strict", "raw_sql"})
        _bool(obj["without_rowid"], path + ".without_rowid")
        _bool(obj["strict"], path + ".strict")
        _str(obj["raw_sql"], path + ".raw_sql")
        columns = _array(obj["columns"], path + ".columns", 1)
        declared_column_names: list[str] = []
        primary_key_columns: list[tuple[int, str]] = []
        for i, raw in enumerate(columns):
            p = f"{path}.columns[{i}]"
            col = _exact(raw, p, {"ordinal", "name", "declared_type", "not_null", "default_sql", "primary_key_ordinal", "hidden_code", "collation", "generated_kind"})
            _int(col["ordinal"], p + ".ordinal")
            column_name = _str(col["name"], p + ".name")
            if column_name in declared_column_names:
                _fail(p + ".name", "table column names must be unique")
            declared_column_names.append(column_name)
            _str(col["declared_type"], p + ".declared_type", 0)
            _bool(col["not_null"], p + ".not_null")
            if col["default_sql"] is not None:
                _str(col["default_sql"], p + ".default_sql", 0)
            primary_key_ordinal = _int(col["primary_key_ordinal"], p + ".primary_key_ordinal")
            if primary_key_ordinal:
                primary_key_columns.append((primary_key_ordinal, column_name))
            _int(col["hidden_code"], p + ".hidden_code")
            if col["collation"] is not None:
                _str(col["collation"], p + ".collation")
            _enum(col["generated_kind"], p + ".generated_kind", {"NONE", "VIRTUAL", "STORED"})
            if col["ordinal"] != i:
                _fail(p + ".ordinal", "must be contiguous and zero-based")
        if sorted(ordinal for ordinal, _ in primary_key_columns) != list(range(1, len(primary_key_columns) + 1)):
            _fail(path + ".columns", "primary_key_ordinal values must be unique and contiguous from one")
        constraints = _array(obj["constraints"], path + ".constraints")
        primary_key_constraints: list[list[str]] = []
        for i, raw in enumerate(constraints):
            p = f"{path}.constraints[{i}]"
            con = _exact(raw, p, {"ordinal", "kind", "raw_sql", "columns", "details", "name"})
            if _int(con["ordinal"], p + ".ordinal") != i:
                _fail(p + ".ordinal", "must be contiguous and zero-based")
            ckind = _enum(con["kind"], p + ".kind", {"CHECK", "UNIQUE", "PRIMARY_KEY", "FOREIGN_KEY"})
            if con["raw_sql"] is not None:
                _str(con["raw_sql"], p + ".raw_sql", 0)
            constraint_columns = _strings(con["columns"], p + ".columns")
            unknown_columns = [name for name in constraint_columns if name not in declared_column_names]
            if unknown_columns:
                _fail(p + ".columns", "must reference only declared table columns")
            if con["name"] is not None:
                _str(con["name"], p + ".name")
            details = con["details"]
            if ckind == "CHECK":
                d = _exact(details, p + ".details", {"expression_raw"})
                _str(d["expression_raw"], p + ".details.expression_raw", 0)
            elif ckind in {"UNIQUE", "PRIMARY_KEY"}:
                d = _exact(details, p + ".details", {"conflict_clause", "key_terms"})
                if d["conflict_clause"] is not None:
                    _enum(d["conflict_clause"], p + ".details.conflict_clause", {"ROLLBACK", "ABORT", "FAIL", "IGNORE", "REPLACE"})
                terms = _array(d["key_terms"], p + ".details.key_terms", 1)
                for j, term_raw in enumerate(terms):
                    tp = f"{p}.details.key_terms[{j}]"
                    term = _exact(term_raw, tp, {"ordinal", "column_name", "collation", "descending"})
                    if _int(term["ordinal"], tp + ".ordinal") != j:
                        _fail(tp + ".ordinal", "must be contiguous and zero-based")
                    term_column_name = _str(term["column_name"], tp + ".column_name")
                    if term_column_name not in declared_column_names:
                        _fail(tp + ".column_name", "must reference a declared table column")
                    if term["collation"] is not None:
                        _str(term["collation"], tp + ".collation")
                    _bool(term["descending"], tp + ".descending")
                if constraint_columns != [term["column_name"] for term in terms]:
                    _fail(p + ".columns", "must preserve the ordered key_terms column projection")
                if ckind == "PRIMARY_KEY":
                    primary_key_constraints.append([term["column_name"] for term in terms])
            else:
                d = _exact(details, p + ".details", {"parent_table", "column_pairs", "on_update", "on_delete", "match_name", "deferrable", "initially_deferred"})
                _str(d["parent_table"], p + ".details.parent_table")
                pairs = _array(d["column_pairs"], p + ".details.column_pairs", 1)
                for j, pair_raw in enumerate(pairs):
                    pp = f"{p}.details.column_pairs[{j}]"
                    pair = _exact(pair_raw, pp, {"ordinal", "child_column", "parent_column"})
                    if _int(pair["ordinal"], pp + ".ordinal") != j:
                        _fail(pp + ".ordinal", "must be contiguous and zero-based")
                    child_column = _str(pair["child_column"], pp + ".child_column")
                    if child_column not in declared_column_names:
                        _fail(pp + ".child_column", "must reference a declared child-table column")
                    if pair["parent_column"] is not None:
                        _str(pair["parent_column"], pp + ".parent_column")
                if constraint_columns != [pair["child_column"] for pair in pairs]:
                    _fail(p + ".columns", "must preserve the ordered foreign-key child-column projection")
                actions = {"NO ACTION", "RESTRICT", "SET NULL", "SET DEFAULT", "CASCADE"}
                _enum(d["on_update"], p + ".details.on_update", actions)
                _enum(d["on_delete"], p + ".details.on_delete", actions)
                if d["match_name"] is not None:
                    _str(d["match_name"], p + ".details.match_name")
                deferrable = _bool(d["deferrable"], p + ".details.deferrable")
                initially_deferred = _bool(d["initially_deferred"], p + ".details.initially_deferred")
                if initially_deferred and not deferrable:
                    _fail(p + ".details.initially_deferred", "cannot be true when deferrable is false")
        if len(primary_key_constraints) > 1:
            _fail(path + ".constraints", "a table may contain only one PRIMARY_KEY constraint")
        expected_primary_key_columns = [
            name for _, name in sorted(primary_key_columns, key=lambda item: item[0])
        ]
        if primary_key_constraints:
            if primary_key_constraints[0] != expected_primary_key_columns:
                _fail(path + ".constraints", "PRIMARY_KEY key_terms must agree with column primary_key_ordinal metadata")
        elif expected_primary_key_columns:
            _fail(path + ".columns", "primary_key_ordinal metadata requires a matching PRIMARY_KEY constraint")
    elif kind == "index":
        obj = _exact(value, path, {"unique", "origin", "partial", "key_terms", "auxiliary_terms", "where_sql", "raw_sql"})
        _bool(obj["unique"], path + ".unique")
        origin = _str(obj["origin"], path + ".origin")
        _bool(obj["partial"], path + ".partial")
        all_seqnos: list[int] = []
        for field, expected_key in (("key_terms", True), ("auxiliary_terms", False)):
            terms = _array(obj[field], path + "." + field, 1 if expected_key else 0)
            previous_seqno = -1
            for i, raw in enumerate(terms):
                p = f"{path}.{field}[{i}]"
                term = _exact(raw, p, {"ordinal", "seqno", "cid", "term_kind", "name", "expression_sql", "collation", "descending", "is_key", "desc", "key"})
                if _int(term["ordinal"], p + ".ordinal") != i:
                    _fail(p + ".ordinal", "must be contiguous and zero-based within its term class")
                seqno = _int(term["seqno"], p + ".seqno")
                if seqno <= previous_seqno:
                    _fail(p + ".seqno", "must preserve strictly increasing raw catalog order")
                previous_seqno = seqno
                all_seqnos.append(seqno)
                cid = _int(term["cid"], p + ".cid", -2)
                term_kind = _enum(term["term_kind"], p + ".term_kind", {"COLUMN", "EXPRESSION"})
                if term["name"] is not None:
                    _str(term["name"], p + ".name")
                if term["expression_sql"] is not None:
                    _str(term["expression_sql"], p + ".expression_sql", 0)
                if term["collation"] is not None:
                    _str(term["collation"], p + ".collation")
                if cid == -2:
                    if term_kind != "EXPRESSION" or term["name"] is not None or term["expression_sql"] is None:
                        _fail(p, "cid=-2 expression marker requires EXPRESSION kind, null name, and expression_sql")
                elif (
                    term_kind != "COLUMN"
                    or term["expression_sql"] is not None
                    or (cid >= 0 and term["name"] is None)
                    or (cid == -1 and term["name"] is not None)
                ):
                    _fail(
                        p,
                        "column/rowid cid metadata must agree with COLUMN kind and name/expression fields",
                    )
                if _bool(term["descending"], p + ".descending") is not _bool(term["desc"], p + ".desc"):
                    _fail(p, "descending must preserve raw desc metadata")
                if _bool(term["is_key"], p + ".is_key") is not expected_key or _bool(term["key"], p + ".key") is not expected_key:
                    _fail(p, "is_key/key metadata does not agree with key_terms/auxiliary_terms membership")
        if all_seqnos != sorted(set(all_seqnos)):
            _fail(path, "key and auxiliary terms must preserve one unique, globally increasing raw seqno order")
        if obj["where_sql"] is not None:
            _str(obj["where_sql"], path + ".where_sql", 1)
        if obj["partial"] is not (obj["where_sql"] is not None):
            _fail(path + ".partial", "must agree with presence of where_sql")
        if origin in {"u", "pk"} and not obj["unique"]:
            _fail(path + ".unique", "constraint-origin indexes must be unique")
        # Unknown raw origin values are preserved, never coerced to c/u/pk.
        # The enclosing canonical-parser gate keeps the Artifact unsupported.
        _str(obj["raw_sql"], path + ".raw_sql", 0)
    elif kind == "trigger":
        obj = _exact(value, path, {"attached_table", "timing", "event", "update_of_columns", "when_sql", "body_sql", "raw_sql"})
        _str(obj["attached_table"], path + ".attached_table")
        _enum(obj["timing"], path + ".timing", {"BEFORE", "AFTER", "INSTEAD_OF"})
        _enum(obj["event"], path + ".event", {"INSERT", "UPDATE", "DELETE"})
        _strings(obj["update_of_columns"], path + ".update_of_columns")
        for field in ("when_sql",):
            if obj[field] is not None:
                _str(obj[field], path + "." + field, 0)
        for field in ("body_sql", "raw_sql"):
            _str(obj[field], path + "." + field, 0)
    elif kind == "view":
        obj = _exact(value, path, {"raw_sql", "select_sql"})
        _str(obj["raw_sql"], path + ".raw_sql", 0)
        _str(obj["select_sql"], path + ".select_sql", 0)
    elif kind == "sequence":
        obj = _exact(value, path, {"table_name", "sequence_value"})
        _str(obj["table_name"], path + ".table_name")
        _int(obj["sequence_value"], path + ".sequence_value")
    elif kind == "virtual_table":
        obj = _exact(value, path, {"module_name", "module_arguments_raw", "create_sql_raw", "module_identity"})
        _str(obj["module_name"], path + ".module_name")
        _str(obj["module_arguments_raw"], path + ".module_arguments_raw", 0)
        _str(obj["create_sql_raw"], path + ".create_sql_raw", 0)
        identity = _exact(obj["module_identity"], path + ".module_identity", {"module_name", "implementation_id", "implementation_version", "safe_read_profile_id", "trusted_registration_evidence_id"})
        _str(identity["module_name"], path + ".module_identity.module_name")
        for field in ("implementation_id", "implementation_version", "safe_read_profile_id", "trusted_registration_evidence_id"):
            if identity[field] is not None:
                _str(identity[field], path + ".module_identity." + field)
        if identity["module_name"] != obj["module_name"]:
            _fail(path + ".module_identity.module_name", "must match module_name")
    elif kind == "shadow_table":
        obj = _exact(value, path, {"owning_virtual_table", "module_name", "classification_source", "raw_sql", "observed_columns"})
        _str(obj["owning_virtual_table"], path + ".owning_virtual_table")
        _str(obj["module_name"], path + ".module_name")
        _enum(obj["classification_source"], path + ".classification_source", {"TABLE_LIST", "MODULE_DECLARATION", "OWNER_EVIDENCE"})
        if obj["raw_sql"] is not None:
            _str(obj["raw_sql"], path + ".raw_sql", 0)
        _typed_value(obj["observed_columns"], path + ".observed_columns")
        if not isinstance(obj["observed_columns"], list):
            _fail(path + ".observed_columns", "must be an array")
    else:
        _fail(path, "unsupported canonical object type")


def _validate_manifest(payload: Any) -> None:
    unsupported: list[str] = []
    p = _exact(payload, "payload", {
        "manifest_id", "manifest_version", "status", "target_lineage", "source_evidence",
        "sqlite_compatibility", "canonicalization", "expected_inventory", "data_invariants",
        "integrity_baseline", "postconditions", "recovery_scope", "backup_restore",
        "verifier_requirement", "approval_policy",
    })
    _str(p["manifest_id"], "payload.manifest_id", 1, 128)
    _str(p["manifest_version"], "payload.manifest_version", 1, 64)
    _enum(p["status"], "payload.status", {"DRAFT", "REVIEWED", "APPROVED_FOR_MATCHING", "RETIRED"})
    _str(p["target_lineage"], "payload.target_lineage", 1, 128)
    _validate_source_evidence(p["source_evidence"])

    q = _exact(p["sqlite_compatibility"], "payload.sqlite_compatibility", {
        "minimum_version", "maximum_version", "required_compile_options",
        "forbidden_compile_options", "required_capabilities",
    })
    _str(q["minimum_version"], "payload.sqlite_compatibility.minimum_version")
    if q["maximum_version"] is not None:
        _str(q["maximum_version"], "payload.sqlite_compatibility.maximum_version")
    for name in ("required_compile_options", "forbidden_compile_options", "required_capabilities"):
        _strings(q[name], "payload.sqlite_compatibility." + name, sorted_unique=True)

    q = _exact(p["canonicalization"], "payload.canonicalization", {
        "profile_id", "profile_version", "algorithm", "inventory_algorithm",
        "object_digest_algorithm", "object_domain_prefix",
    })
    for name in ("profile_id", "profile_version", "inventory_algorithm"):
        _str(q[name], "payload.canonicalization." + name)
    if q["algorithm"] != "RFC8785-JCS" or q["object_digest_algorithm"] != "SHA-256":
        _fail("payload.canonicalization", "algorithm profile is not V1")
    if q["object_domain_prefix"] != "ANALYZER-SQLITE-OBJECT-V1\n":
        _fail("payload.canonicalization.object_domain_prefix", "does not match V1")

    inv = _exact(p["expected_inventory"], "payload.expected_inventory", {"objects", "unknown_object_policy"})
    if inv["unknown_object_policy"] != "REJECT_UNLESS_EXPLICITLY_LISTED":
        _fail("payload.expected_inventory.unknown_object_policy", "unsupported policy")
    seen_objects: list[tuple[str, str]] = []
    attached_references: list[tuple[str, str, str]] = []
    canonical_owner_references: list[tuple[str, str, str]] = []
    for i, raw in enumerate(_array(inv["objects"], "payload.expected_inventory.objects", 1)):
        path = f"payload.expected_inventory.objects[{i}]"
        item = _exact(raw, path, {
            "object_type", "object_name", "attached_to", "requiredness", "canonical_definition",
            "definition_sha256", "variance_policy", "allowed_variances",
        })
        kind = _enum(item["object_type"], path + ".object_type", {
            "table", "index", "trigger", "view", "sequence", "virtual_table", "shadow_table"
        })
        name = _str(item["object_name"], path + ".object_name")
        seen_objects.append((kind, name))
        if kind in {"index", "trigger"}:
            attached_to = _str(item["attached_to"], path + ".attached_to")
            attached_references.append((kind, name, attached_to))
        elif item["attached_to"] is not None:
            _fail(path + ".attached_to", "must be null for object types other than index or trigger")
        requiredness = _enum(item["requiredness"], path + ".requiredness", {"REQUIRED", "OPTIONAL", "FORBIDDEN"})
        if requiredness == "FORBIDDEN":
            if item["canonical_definition"] is not None or item["definition_sha256"] is not None:
                _fail(path, "FORBIDDEN object must have null definition and digest")
        else:
            if not isinstance(item["canonical_definition"], dict):
                _fail(path + ".canonical_definition", "must be an object")
            _validate_canonical_definition(kind, item["canonical_definition"], path + ".canonical_definition")
            if kind == "sequence":
                canonical_owner_references.append((kind, name, item["canonical_definition"]["table_name"]))
            elif kind == "shadow_table":
                canonical_owner_references.append((kind, name, item["canonical_definition"]["owning_virtual_table"]))
            _sha(item["definition_sha256"], path + ".definition_sha256")
            # Shape is checked here; canonical parser identity and semantic equivalence remain registry-gated.
            unsupported.append(f"{path}.canonical_definition requires the approved versioned canonical parser profile (G4/G10)")
        _enum(item["variance_policy"], path + ".variance_policy", {"EXACT_ONLY", "ALLOWLISTED_VARIANCE"})
        variances = _array(item["allowed_variances"], path + ".allowed_variances")
        if item["variance_policy"] == "EXACT_ONLY" and variances:
            _fail(path + ".allowed_variances", "must be empty under EXACT_ONLY")
        if item["variance_policy"] == "ALLOWLISTED_VARIANCE" and not variances:
            _fail(path + ".allowed_variances", "must be non-empty under ALLOWLISTED_VARIANCE")
        _validate_variances(variances, path + ".allowed_variances")
        if variances:
            unsupported.append(path + ".allowed_variances requires the approved versioned field-path allowlist (G4)")
    if seen_objects != sorted(set(seen_objects), key=lambda pair: (pair[0].encode("utf-8"), pair[1].encode("utf-8"))):
        _fail("payload.expected_inventory.objects", "descriptors must be unique and sorted by (object_type, object_name)")

    object_types_by_name: dict[str, set[str]] = {}
    for object_type, object_name in seen_objects:
        object_types_by_name.setdefault(object_name, set()).add(object_type)
    for source_type, source_name, target_name in attached_references:
        allowed_targets = {"table"} if source_type == "index" else {"table", "view"}
        if not object_types_by_name.get(target_name, set()).intersection(allowed_targets):
            _fail(
                f"payload.expected_inventory.{source_type}:{source_name}.attached_to",
                "must reference an inventoried table (index) or table/view (trigger)",
            )
    for source_type, source_name, target_name in canonical_owner_references:
        allowed_target = "table" if source_type == "sequence" else "virtual_table"
        if allowed_target not in object_types_by_name.get(target_name, set()):
            _fail(
                f"payload.expected_inventory.{source_type}:{source_name}.canonical_definition",
                f"must reference an inventoried {allowed_target}",
            )

    # Validate the complete structural invariant contract before applying the G2 registry gate.
    invariant_ids: set[str] = set()
    for i, raw in enumerate(_array(p["data_invariants"], "payload.data_invariants")):
        path = f"payload.data_invariants[{i}]"
        item = _exact(raw, path, {
            "invariant_id", "query_id", "query_version", "read_only", "parameters",
            "expected_result", "comparator", "tolerance", "description",
        })
        invariant_id = _str(item["invariant_id"], path + ".invariant_id")
        if invariant_id in invariant_ids:
            _fail(path + ".invariant_id", "must be unique within Manifest")
        invariant_ids.add(invariant_id)
        _str(item["query_id"], path + ".query_id")
        _str(item["query_version"], path + ".query_version")
        if item["read_only"] is not True:
            _fail(path + ".read_only", "must be exactly true")
        for field in ("parameters", "expected_result"):
            if not isinstance(item[field], dict):
                _fail(path + "." + field, "must be a typed JSON object")
            _typed_value(item[field], path + "." + field)
        comparator = _enum(item["comparator"], path + ".comparator", {"EXACT", "EQUALS", "COUNT_EQUALS", "SET_EQUALS"})
        if item["tolerance"] is not None:
            _int(item["tolerance"], path + ".tolerance")
        if comparator == "EXACT" and item["tolerance"] is not None:
            _fail(path + ".tolerance", "must be null for EXACT comparator")
        _str(item["description"], path + ".description", 1, 1024)
        unsupported.append(path + " requires the approved query registry (G2)")

    base = _exact(p["integrity_baseline"], "payload.integrity_baseline", {
        "integrity_check_expected", "foreign_key_check_expected", "comparison_policy", "baseline_id",
    })
    if base["integrity_check_expected"] != ["ok"] or base["foreign_key_check_expected"] != [] or base["comparison_policy"] != "EXACT":
        _fail("payload.integrity_baseline", "does not match the exact V1 baseline")
    _str(base["baseline_id"], "payload.integrity_baseline.baseline_id")

    post_ids: list[str] = []
    for i, raw in enumerate(_array(p["postconditions"], "payload.postconditions")):
        path = f"payload.postconditions[{i}]"
        item = _exact(raw, path, {"postcondition_id", "check_id", "parameters", "expected_result", "description"})
        post_ids.append(_str(item["postcondition_id"], path + ".postcondition_id"))
        _str(item["check_id"], path + ".check_id")
        if not isinstance(item["parameters"], dict) or not isinstance(item["expected_result"], dict):
            _fail(path, "parameters and expected_result must be typed JSON objects")
        _str(item["description"], path + ".description")
    if len(post_ids) != len(set(post_ids)):
        _fail("payload.postconditions", "postcondition_id must be unique")

    scope = _exact(p["recovery_scope"], "payload.recovery_scope", {"target_lineage", "operations", "forbidden_operations"})
    if scope["target_lineage"] != p["target_lineage"]:
        _fail("payload.recovery_scope.target_lineage", "must equal Manifest target_lineage")
    operations = _array(scope["operations"], "payload.recovery_scope.operations", 1)
    operation_ids: list[str] = []
    for i, raw in enumerate(operations):
        path = f"payload.recovery_scope.operations[{i}]"
        item = _exact(raw, path, {"operation_id", "operation_type", "target_objects", "inputs", "preconditions", "postconditions", "description"})
        operation_ids.append(_str(item["operation_id"], path + ".operation_id"))
        _str(item["operation_type"], path + ".operation_type")
        _strings(item["target_objects"], path + ".target_objects")
        if not isinstance(item["inputs"], dict):
            _fail(path + ".inputs", "must be an object")
        for field in ("preconditions", "postconditions"):
            _array(item[field], path + "." + field)
        _str(item["description"], path + ".description")
    if len(operation_ids) != len(set(operation_ids)):
        _fail("payload.recovery_scope.operations", "operation_id must be unique")
    _strings(scope["forbidden_operations"], "payload.recovery_scope.forbidden_operations", sorted_unique=True)
    required_forbidden = {"INFER_MIGRATION_HISTORY", "INSERT_SYNTHETIC_HISTORY", "DELETE_UNKNOWN_OBJECT", "OVERWRITE_SOURCE_BACKUP"}
    if not required_forbidden.issubset(set(scope["forbidden_operations"])):
        _fail("payload.recovery_scope.forbidden_operations", "required forbidden operation is absent")

    backup = _exact(p["backup_restore"], "payload.backup_restore", {
        "restore_plan_id", "backup_method_id", "wal_policy", "backup_retention",
        "restore_method_id", "rollback_required", "source_backup_immutable",
    })
    _str(backup["restore_plan_id"], "payload.backup_restore.restore_plan_id")
    _str(backup["backup_method_id"], "payload.backup_restore.backup_method_id")
    _enum(backup["wal_policy"], "payload.backup_restore.wal_policy", {"SQLITE_CONSISTENT_SNAPSHOT_REQUIRED"})
    _str(backup["backup_retention"], "payload.backup_restore.backup_retention")
    _str(backup["restore_method_id"], "payload.backup_restore.restore_method_id")
    if backup["rollback_required"] is not True or backup["source_backup_immutable"] is not True:
        _fail("payload.backup_restore", "rollback_required and source_backup_immutable must be true")

    verifier = _exact(p["verifier_requirement"], "payload.verifier_requirement", {
        "verifier_id", "minimum_version", "accepted_build_sha256", "capability_profile_id",
    })
    _str(verifier["verifier_id"], "payload.verifier_requirement.verifier_id")
    _str(verifier["minimum_version"], "payload.verifier_requirement.minimum_version")
    hashes = _strings(verifier["accepted_build_sha256"], "payload.verifier_requirement.accepted_build_sha256", 1, sorted_unique=True)
    for i, digest in enumerate(hashes):
        _sha(digest, f"payload.verifier_requirement.accepted_build_sha256[{i}]")
    _str(verifier["capability_profile_id"], "payload.verifier_requirement.capability_profile_id")

    policy = _exact(p["approval_policy"], "payload.approval_policy", {
        "required_approver_count", "allowed_identity_schemes", "variance_approval_required", "approval_scope",
    })
    _int(policy["required_approver_count"], "payload.approval_policy.required_approver_count", 1)
    _strings(policy["allowed_identity_schemes"], "payload.approval_policy.allowed_identity_schemes", 1, sorted_unique=True)
    if policy["variance_approval_required"] is not True:
        _fail("payload.approval_policy.variance_approval_required", "must be true")
    if policy["approval_scope"] != "EXACT_SNAPSHOT_AND_OPERATION_SET":
        _fail("payload.approval_policy.approval_scope", "unsupported approval scope")

    # No runtime registries are loaded by Milestone A. A syntactically valid
    # identifier cannot be promoted to a trusted lineage/capability/operation/
    # backup/verifier/identity profile merely because it is a non-empty string.
    unsupported.append(
        "Manifest requires the independently approved G1/G3/G4/G5/G6/G10 registries; "
        "structural field checks do not establish registry membership"
    )
    raise _UnsupportedComponent("; ".join(unsupported))


def _validate_report(payload: Any) -> None:
    unsupported: list[str] = []
    p = _exact(payload, "payload", {
        "preflight_id", "snapshot", "environment", "manifest_reference", "observed_inventory",
        "schema_fingerprint", "object_results", "data_invariant_results", "integrity_results",
        "history_observation", "limitations", "match_result", "recommendation", "authorization_reference",
    })
    _str(p["preflight_id"], "payload.preflight_id")
    snap = _exact(p["snapshot"], "payload.snapshot", {
        "snapshot_id", "source_locator", "backup_artifact_id", "byte_length", "sha256_before",
        "sha256_after", "stabilized_at_utc", "backup_method_id", "wal_sidecar_state",
        "snapshot_consistency_evidence_id", "backup_set_id", "members", "set_manifest_sha256",
    })
    for field in ("snapshot_id", "source_locator", "backup_artifact_id", "backup_method_id", "snapshot_consistency_evidence_id", "backup_set_id"):
        _str(snap[field], "payload.snapshot." + field)
    _sha(snap["set_manifest_sha256"], "payload.snapshot.set_manifest_sha256")
    _validate_backup_set(snap)
    _int(snap["byte_length"], "payload.snapshot.byte_length")
    _sha(snap["sha256_before"], "payload.snapshot.sha256_before")
    _sha(snap["sha256_after"], "payload.snapshot.sha256_after")
    if snap["sha256_before"] != snap["sha256_after"]:
        _fail("payload.snapshot", "sha256_before and sha256_after must match")
    _utc(snap["stabilized_at_utc"], "payload.snapshot.stabilized_at_utc")
    _enum(snap["wal_sidecar_state"], "payload.snapshot.wal_sidecar_state", {
        "NOT_APPLICABLE", "COORDINATED_SET_INCLUDED", "CHECKPOINTED_BY_APPROVED_METHOD", "UNKNOWN"
    })

    env = _exact(p["environment"], "payload.environment", {
        "os_name", "os_version", "runtime_name", "runtime_version", "sqlite_version",
        "sqlite_source_id", "sqlite_compile_options", "verifier_id", "verifier_version",
        "verifier_build_sha256", "capability_profile_id", "capability_results",
    })
    for field in ("os_name", "os_version", "runtime_name", "runtime_version", "sqlite_version", "verifier_id", "verifier_version", "capability_profile_id"):
        _str(env[field], "payload.environment." + field)
    if env["sqlite_source_id"] is not None:
        _str(env["sqlite_source_id"], "payload.environment.sqlite_source_id")
    _strings(env["sqlite_compile_options"], "payload.environment.sqlite_compile_options", sorted_unique=True)
    _sha(env["verifier_build_sha256"], "payload.environment.verifier_build_sha256")
    capability_ids: list[str] = []
    for i, raw in enumerate(_array(env["capability_results"], "payload.environment.capability_results")):
        path = f"payload.environment.capability_results[{i}]"
        item = _exact(raw, path, {"capability_id", "available", "evidence"})
        capability_ids.append(_str(item["capability_id"], path + ".capability_id"))
        _bool(item["available"], path + ".available")
        if item["evidence"] is not None:
            _str(item["evidence"], path + ".evidence")
    if capability_ids != sorted(set(capability_ids), key=lambda s: s.encode("utf-8")):
        _fail("payload.environment.capability_results", "must be unique and sorted by capability_id")

    ref = _exact(p["manifest_reference"], "payload.manifest_reference", {"manifest_id", "manifest_version", "artifact_id", "artifact_sha256"})
    for field in ("manifest_id", "manifest_version", "artifact_id"):
        _str(ref[field], "payload.manifest_reference." + field)
    _sha(ref["artifact_sha256"], "payload.manifest_reference.artifact_sha256")

    inv = _exact(p["observed_inventory"], "payload.observed_inventory", {"raw_capture", "canonical_objects", "capture_complete"})
    raw_capture = _exact(inv["raw_capture"], "payload.observed_inventory.raw_capture", {
        "encoding", "media_type", "canonical_json", "raw_capture_sha256", "capture_complete", "capture_method_id",
    })
    if raw_capture["encoding"] != "UTF-8" or raw_capture["media_type"] != "application/json":
        _fail("payload.observed_inventory.raw_capture", "unsupported raw-capture encoding or media type")
    if not isinstance(raw_capture["canonical_json"], dict):
        _fail("payload.observed_inventory.raw_capture.canonical_json", "must be a typed JSON object")
    _typed_value(raw_capture["canonical_json"], "payload.observed_inventory.raw_capture.canonical_json")
    declared_capture_digest = _sha(raw_capture["raw_capture_sha256"], "payload.observed_inventory.raw_capture.raw_capture_sha256")
    actual_capture_digest = hashlib.sha256(canonical_json_bytes(raw_capture["canonical_json"])).hexdigest()
    if declared_capture_digest != actual_capture_digest:
        _fail("payload.observed_inventory.raw_capture.raw_capture_sha256", "does not match JCS bytes of canonical_json", "DIGEST_MISMATCH")
    _bool(raw_capture["capture_complete"], "payload.observed_inventory.raw_capture.capture_complete")
    _str(raw_capture["capture_method_id"], "payload.observed_inventory.raw_capture.capture_method_id")
    _bool(inv["capture_complete"], "payload.observed_inventory.capture_complete")
    if raw_capture["capture_complete"] is not inv["capture_complete"]:
        _fail("payload.observed_inventory.capture_complete", "must match raw_capture.capture_complete")
    unsupported.append("payload.observed_inventory.raw_capture requires the approved capture-method registry (G5)")
    canonical_keys: list[tuple[str, str]] = []
    for i, raw in enumerate(_array(inv["canonical_objects"], "payload.observed_inventory.canonical_objects")):
        path = f"payload.observed_inventory.canonical_objects[{i}]"
        item = _exact(raw, path, {"object_type", "object_name", "object_sha256", "canonical_definition"})
        kind = _enum(item["object_type"], path + ".object_type", {"table", "index", "trigger", "view", "sequence", "virtual_table", "shadow_table"})
        name = _str(item["object_name"], path + ".object_name")
        canonical_keys.append((kind, name))
        _sha(item["object_sha256"], path + ".object_sha256")
        if not isinstance(item["canonical_definition"], dict):
            _fail(path + ".canonical_definition", "must be an object")
        _validate_canonical_definition(kind, item["canonical_definition"], path + ".canonical_definition")
        unsupported.append(path + ".canonical_definition requires the approved canonical parser profile (G4/G10)")
    if canonical_keys != sorted(set(canonical_keys), key=lambda pair: (pair[0].encode("utf-8"), pair[1].encode("utf-8"))):
        _fail("payload.observed_inventory.canonical_objects", "must be unique and sorted")

    fp = _exact(p["schema_fingerprint"], "payload.schema_fingerprint", {
        "algorithm", "canonicalizer_id", "canonicalizer_version", "object_count", "root_sha256", "complete",
    })
    if fp["algorithm"] != "SHA-256":
        _fail("payload.schema_fingerprint.algorithm", "must be SHA-256")
    _str(fp["canonicalizer_id"], "payload.schema_fingerprint.canonicalizer_id")
    _str(fp["canonicalizer_version"], "payload.schema_fingerprint.canonicalizer_version")
    _int(fp["object_count"], "payload.schema_fingerprint.object_count")
    _sha(fp["root_sha256"], "payload.schema_fingerprint.root_sha256")
    _bool(fp["complete"], "payload.schema_fingerprint.complete")

    # Validate closed-world result rows; semantic comparison remains registry-gated.
    object_pairs: list[tuple[str, str]] = []
    object_result_statuses: list[str] = []
    not_checked_diagnostics: list[str] = []
    for i, raw in enumerate(_array(p["object_results"], "payload.object_results")):
        path = f"payload.object_results[{i}]"
        item = _exact(raw, path, {
            "object_type", "object_name", "expected_definition_sha256", "observed_definition_sha256",
            "status", "variance_ids", "diagnostic_code", "evidence_ref",
        })
        kind = _enum(item["object_type"], path + ".object_type", {"table", "index", "trigger", "view", "sequence", "virtual_table", "shadow_table"})
        name = _str(item["object_name"], path + ".object_name")
        object_pairs.append((kind, name))
        for field in ("expected_definition_sha256", "observed_definition_sha256"):
            if item[field] is not None:
                _sha(item[field], path + "." + field)
        object_status = _enum(item["status"], path + ".status", {
            "MATCH", "EXPLAINED_VARIANCE", "MISMATCH", "MISSING", "UNEXPECTED", "UNSUPPORTED", "NOT_CHECKED",
        })
        object_result_statuses.append(object_status)
        variance_ids = _strings(item["variance_ids"], path + ".variance_ids")
        if object_status == "EXPLAINED_VARIANCE" and not variance_ids:
            _fail(path + ".variance_ids", "EXPLAINED_VARIANCE requires at least one variance_id")
        for field in ("diagnostic_code", "evidence_ref"):
            if item[field] is not None:
                _str(item[field], path + "." + field)
        if object_result_statuses[-1] == "NOT_CHECKED":
            if item["diagnostic_code"] is None:
                _fail(path + ".diagnostic_code", "NOT_CHECKED requires a diagnostic code linked to a Report limitation")
            not_checked_diagnostics.append(item["diagnostic_code"])
    if len(object_pairs) != len(set(object_pairs)):
        _fail("payload.object_results", "duplicate object result pair")

    limitations = _array(p["limitations"], "payload.limitations")
    limitation_ids: set[str] = set()
    limitation_diagnostics: list[str] = []
    for i, raw in enumerate(limitations):
        path = f"payload.limitations[{i}]"
        item = _exact(raw, path, {
            "limitation_id", "severity", "check_id", "diagnostic_code", "description",
        })
        limitation_id = _str(item["limitation_id"], path + ".limitation_id")
        if limitation_id in limitation_ids:
            _fail(path + ".limitation_id", "must be unique within Report")
        limitation_ids.add(limitation_id)
        _enum(item["severity"], path + ".severity", {"INFO", "WARNING", "BLOCKING"})
        _str(item["check_id"], path + ".check_id")
        if item["diagnostic_code"] is not None:
            limitation_diagnostics.append(_str(item["diagnostic_code"], path + ".diagnostic_code"))
        _str(item["description"], path + ".description")
    remaining_limitation_diagnostics = list(limitation_diagnostics)
    for diagnostic in not_checked_diagnostics:
        if diagnostic not in remaining_limitation_diagnostics:
            _fail(
                "payload.object_results",
                "each NOT_CHECKED result requires a Report limitation with the same diagnostic_code",
            )
        remaining_limitation_diagnostics.remove(diagnostic)

    data_results = _array(p["data_invariant_results"], "payload.data_invariant_results")
    data_result_ids: set[str] = set()
    data_result_statuses: list[str] = []
    for i, raw in enumerate(data_results):
        path = f"payload.data_invariant_results[{i}]"
        item = _exact(raw, path, {
            "invariant_id", "query_id", "query_version", "status", "expected_result_sha256",
            "actual_result_sha256", "row_count", "diagnostic_code", "evidence_ref",
        })
        invariant_id = _str(item["invariant_id"], path + ".invariant_id")
        if invariant_id in data_result_ids:
            _fail(path + ".invariant_id", "must be unique within Report")
        data_result_ids.add(invariant_id)
        for field in ("query_id", "query_version"):
            _str(item[field], path + "." + field)
        data_result_statuses.append(
            _enum(item["status"], path + ".status", {"PASS", "FAIL", "ERROR", "NOT_RUN", "UNSUPPORTED"})
        )
        for field in ("expected_result_sha256", "actual_result_sha256"):
            if item[field] is not None:
                _sha(item[field], path + "." + field)
        if item["row_count"] is not None:
            _int(item["row_count"], path + ".row_count")
        for field in ("diagnostic_code", "evidence_ref"):
            if item[field] is not None:
                _str(item[field], path + "." + field)
    if data_results:
        unsupported.append("payload.data_invariant_results requires the approved query registry (G2)")

    integrity = _exact(p["integrity_results"], "payload.integrity_results", {"integrity_check", "foreign_key_check", "baseline_comparison"})
    integrity_statuses: list[str] = []
    for check_name in ("integrity_check", "foreign_key_check"):
        check = _exact(integrity[check_name], "payload.integrity_results." + check_name, {
            "status", "rows", "diagnostic_code", "executed_capability_id",
        })
        check_status = _enum(
            check["status"],
            "payload.integrity_results." + check_name + ".status",
            {"PASS", "FAIL", "ERROR", "NOT_RUN"},
        )
        integrity_statuses.append(check_status)
        rows = _array(check["rows"], "payload.integrity_results." + check_name + ".rows")
        if check_name == "integrity_check":
            for i, row in enumerate(rows):
                _str(row, f"payload.integrity_results.integrity_check.rows[{i}]", 0)
            if check_status == "PASS" and rows != ["ok"]:
                _fail(
                    "payload.integrity_results.integrity_check.rows",
                    'PASS requires the exact successful result ["ok"]',
                )
            if check_status == "FAIL" and (not rows or rows == ["ok"]):
                _fail(
                    "payload.integrity_results.integrity_check.rows",
                    "FAIL requires a nonempty preserved result other than [\"ok\"]",
                )
        else:
            if check_status == "PASS" and rows:
                _fail(
                    "payload.integrity_results.foreign_key_check.rows",
                    "PASS requires an empty foreign_key_check result",
                )
            if check_status == "FAIL" and not rows:
                _fail(
                    "payload.integrity_results.foreign_key_check.rows",
                    "FAIL requires at least one preserved foreign-key violation row",
                )
            for i, row in enumerate(rows):
                row_path = f"payload.integrity_results.foreign_key_check.rows[{i}]"
                typed_row = _exact(row, row_path, {"table", "rowid", "parent", "fkid"})
                _str(typed_row["table"], row_path + ".table")
                if typed_row["rowid"] is not None:
                    _int(typed_row["rowid"], row_path + ".rowid", SAFE_INTEGER_MIN)
                _str(typed_row["parent"], row_path + ".parent")
                _int(typed_row["fkid"], row_path + ".fkid")
        if check["diagnostic_code"] is not None:
            _str(check["diagnostic_code"], "payload.integrity_results." + check_name + ".diagnostic_code")
        if check["executed_capability_id"] is not None:
            _str(check["executed_capability_id"], "payload.integrity_results." + check_name + ".executed_capability_id")
    baseline_comparison = _enum(
        integrity["baseline_comparison"],
        "payload.integrity_results.baseline_comparison",
        {"EXACT", "DIFFERENT", "UNAVAILABLE"},
    )

    _validate_history_observation(p["history_observation"])

    match_result = _enum(
        p["match_result"],
        "payload.match_result",
        {"EXACT_MATCH", "EXPLAINED_VARIANCE", "MISMATCH", "INDETERMINATE", "BLOCKED"},
    )
    if match_result == "EXACT_MATCH" and (
        any(status != "PASS" for status in data_result_statuses)
        or any(status != "PASS" for status in integrity_statuses)
        or baseline_comparison != "EXACT"
        or any(status != "MATCH" for status in object_result_statuses)
    ):
        _fail(
            "payload.match_result",
            "EXACT_MATCH requires all invariant/integrity checks and object results to PASS/MATCH and an EXACT baseline",
        )
    if match_result == "EXPLAINED_VARIANCE" and (
        not any(status == "EXPLAINED_VARIANCE" for status in object_result_statuses)
        or any(status != "PASS" for status in data_result_statuses)
        or any(status != "PASS" for status in integrity_statuses)
        or baseline_comparison != "EXACT"
        or any(status not in {"MATCH", "EXPLAINED_VARIANCE"} for status in object_result_statuses)
    ):
        _fail(
            "payload.match_result",
            "EXPLAINED_VARIANCE requires at least one variance result, passing invariant/integrity checks, an EXACT baseline, and only MATCH/EXPLAINED_VARIANCE object results",
        )
    if match_result in {"EXACT_MATCH", "EXPLAINED_VARIANCE"} and (
        any(status == "FAIL" for status in integrity_statuses)
        or baseline_comparison == "DIFFERENT"
    ):
        _fail(
            "payload.match_result",
            "integrity FAIL or a DIFFERENT baseline cannot produce a matching result",
        )
    rec = _exact(p["recommendation"], "payload.recommendation", {"action", "summary", "proposed_operation_ids"})
    _enum(rec["action"], "payload.recommendation.action", {"NO_ACTION", "REVIEW_REQUIRED", "STOP"})
    _str(rec["summary"], "payload.recommendation.summary", 1, 2048)
    _strings(rec["proposed_operation_ids"], "payload.recommendation.proposed_operation_ids")
    if p["authorization_reference"] is not None:
        auth_ref = _exact(p["authorization_reference"], "payload.authorization_reference", {
            "authorization_id", "artifact_id", "artifact_sha256", "decision", "received_at_utc",
        })
        _str(auth_ref["authorization_id"], "payload.authorization_reference.authorization_id")
        _str(auth_ref["artifact_id"], "payload.authorization_reference.artifact_id")
        _sha(auth_ref["artifact_sha256"], "payload.authorization_reference.artifact_sha256")
        _enum(auth_ref["decision"], "payload.authorization_reference.decision", {"APPROVE_EXACT_SCOPE", "REJECT"})
        _utc(auth_ref["received_at_utc"], "payload.authorization_reference.received_at_utc")
        unsupported.append("payload.authorization_reference is association-only and requires cross-artifact binding")
    if unsupported:
        raise _UnsupportedComponent("; ".join(unsupported))


def _validate_authorization(payload: Any) -> None:
    p = _exact(payload, "payload", {
        "authorization_id", "authorization_version", "decision", "approver_identity",
        "approved_at_utc", "expires_at_utc", "identity_evidence", "snapshot_binding",
        "manifest_binding", "preflight_binding", "operation_binding", "postcondition_binding",
        "restore_plan_binding", "target_lineage", "approved_variance_ids", "decision_rationale",
    })
    _str(p["authorization_id"], "payload.authorization_id")
    _str(p["authorization_version"], "payload.authorization_version")
    _enum(p["decision"], "payload.decision", {"APPROVE_EXACT_SCOPE", "REJECT"})
    identity = _exact(p["approver_identity"], "payload.approver_identity", {
        "identity_scheme", "subject_id", "issuer", "display_name",
    })
    for field in ("identity_scheme", "subject_id", "issuer"):
        _str(identity[field], "payload.approver_identity." + field)
    if identity["display_name"] is not None:
        _str(identity["display_name"], "payload.approver_identity.display_name")
    _utc(p["approved_at_utc"], "payload.approved_at_utc")
    _utc(p["expires_at_utc"], "payload.expires_at_utc")
    evidence = _exact(p["identity_evidence"], "payload.identity_evidence", {
        "evidence_type", "evidence_locator", "evidence_sha256", "verification_profile_id",
    })
    _enum(evidence["evidence_type"], "payload.identity_evidence.evidence_type", {
        "SIGNED_ATTESTATION_REFERENCE", "AUDIT_RECORD_REFERENCE", "MANUAL_ATTESTATION_REFERENCE",
    })
    _str(evidence["evidence_locator"], "payload.identity_evidence.evidence_locator")
    _sha(evidence["evidence_sha256"], "payload.identity_evidence.evidence_sha256")
    _str(evidence["verification_profile_id"], "payload.identity_evidence.verification_profile_id")

    bindings = {
        "snapshot_binding": ({"snapshot_id", "backup_set_id", "backup_set_manifest_sha256"}, {"snapshot_id", "backup_set_id"}),
        "manifest_binding": ({"manifest_id", "manifest_version", "manifest_artifact_id", "manifest_sha256"}, set()),
        "preflight_binding": ({"preflight_id", "report_artifact_id", "report_sha256", "match_result"}, set()),
        "operation_binding": ({"operation_ids", "operation_set_sha256"}, set()),
        "postcondition_binding": ({"postcondition_ids", "postcondition_set_sha256"}, set()),
        "restore_plan_binding": ({"restore_plan_id", "restore_plan_sha256"}, set()),
    }
    for name, (required, optional) in bindings.items():
        item = _obj(p[name], "payload." + name, required, optional)
        for key, value in item.items():
            if key.endswith("_sha256"):
                _sha(value, "payload." + name + "." + key)
            elif key.endswith("_ids"):
                _strings(value, "payload." + name + "." + key)
            else:
                _str(value, "payload." + name + "." + key)
    _enum(p["preflight_binding"]["match_result"], "payload.preflight_binding.match_result", {
        "EXACT_MATCH", "EXPLAINED_VARIANCE", "MISMATCH", "INDETERMINATE", "BLOCKED",
    })
    if p["decision"] == "APPROVE_EXACT_SCOPE" and p["preflight_binding"]["match_result"] not in {"EXACT_MATCH", "EXPLAINED_VARIANCE"}:
        _fail("payload.preflight_binding.match_result", "approval decision cannot approve this match result")
    _str(p["target_lineage"], "payload.target_lineage")
    _strings(p["approved_variance_ids"], "payload.approved_variance_ids", sorted_unique=True)
    _str(p["decision_rationale"], "payload.decision_rationale", 1, 2048)
    # Structural claims are checked; identity, expiry authority and binding to supplied artifacts are not.
    raise _UnsupportedComponent("Authorization requires G6/G7 trust and cross-artifact verification; no authorization status is issued")



def validate_report_manifest_binding(
    report_artifact: Mapping[str, Any],
    manifest_artifact: Mapping[str, Any],
) -> str:
    """Verify the explicit Report -> Manifest reference without asserting trust.

    This checks only the DB-DES-035/039 structural reference contract:
    Manifest identity, version, envelope artifact_id, and envelope integrity.digest.
    It does not validate either nested payload in full, resolve registries, authenticate
    a producer, assess a snapshot, or authorize any operation.
    """
    validate_artifact_envelope(report_artifact)
    validate_artifact_envelope(manifest_artifact)

    if report_artifact.get("artifact_type") != "preflight_report":
        _fail("report.artifact_type", "must be preflight_report")
    if manifest_artifact.get("artifact_type") != "recovery_manifest":
        _fail("manifest.artifact_type", "must be recovery_manifest")

    report_payload = report_artifact.get("payload")
    if not isinstance(report_payload, Mapping):
        _fail("report.payload", "must be an object")
    reference = _exact(
        report_payload.get("manifest_reference"),
        "report.payload.manifest_reference",
        {"manifest_id", "manifest_version", "artifact_id", "artifact_sha256"},
    )
    manifest_payload = manifest_artifact.get("payload")
    if not isinstance(manifest_payload, Mapping):
        _fail("manifest.payload", "must be an object")

    expected = {
        "manifest_id": _str(manifest_payload.get("manifest_id"), "manifest.payload.manifest_id"),
        "manifest_version": _str(manifest_payload.get("manifest_version"), "manifest.payload.manifest_version"),
        "artifact_id": _str(manifest_artifact.get("artifact_id"), "manifest.artifact_id"),
        "artifact_sha256": _sha(
            (manifest_artifact.get("integrity") or {}).get("digest")
            if isinstance(manifest_artifact.get("integrity"), Mapping) else None,
            "manifest.integrity.digest",
        ),
    }
    for field, expected_value in expected.items():
        actual_value = reference[field]
        if field == "artifact_sha256":
            _sha(actual_value, "report.payload.manifest_reference." + field)
        else:
            _str(actual_value, "report.payload.manifest_reference." + field)
        if actual_value != expected_value:
            _fail(
                "report.payload.manifest_reference." + field,
                "does not match the supplied Manifest",
                "ARTIFACT_BINDING_MISMATCH",
            )
    return "STRUCTURAL_REFERENCE_MATCH"


def validate_authorization_artifact_binding(
    authorization_artifact: Mapping[str, Any],
    report_artifact: Mapping[str, Any],
    manifest_artifact: Mapping[str, Any],
) -> str:
    """Check Authorization -> Report/Manifest structural bindings only.

    Local schemas are checked first. Registry-dependent unsupported findings are
    retained as a separate gate; this function never authenticates identity,
    evaluates expiry, or returns an authorization/Recovery decision.
    """
    for artifact, expected_type, label in (
        (authorization_artifact, "recovery_authorization", "authorization"),
        (report_artifact, "preflight_report", "report"),
        (manifest_artifact, "recovery_manifest", "manifest"),
    ):
        validate_artifact_envelope(artifact)
        if artifact.get("artifact_type") != expected_type:
            _fail(label + ".artifact_type", "has the wrong Artifact type")

    # Run all local closed-world shape checks. Their registry-dependent outcomes
    # are intentionally not promoted, but malformed structures still raise.
    validate_report_manifest_binding(report_artifact, manifest_artifact)
    for validator, payload in (
        (_validate_manifest, manifest_artifact["payload"]),
        (_validate_report, report_artifact["payload"]),
        (_validate_authorization, authorization_artifact["payload"]),
    ):
        try:
            validator(payload)
        except _UnsupportedComponent:
            pass

    auth = authorization_artifact["payload"]
    report = report_artifact["payload"]
    manifest = manifest_artifact["payload"]

    # A Report that embeds the Authorization artifact digest while Authorization
    # embeds this Report digest would create a circular hash dependency.
    if report["authorization_reference"] is not None:
        _fail(
            "report.payload.authorization_reference",
            "cannot be jointly bound to this Authorization without a separate non-circular reference contract",
            "UNSUPPORTED_SCHEMA_COMPONENT",
        )

    # Variance approval needs a source-to-observed-variance projection that is
    # not yet available in the supported structural contract.
    if (
        auth["decision"] == "APPROVE_EXACT_SCOPE"
        and report["match_result"] == "EXPLAINED_VARIANCE"
    ):
        _fail(
            "authorization.payload.approved_variance_ids",
            "EXPLAINED_VARIANCE approval requires an unavailable observed-variance binding",
            "UNSUPPORTED_SCHEMA_COMPONENT",
        )
    if (
        auth["decision"] == "APPROVE_EXACT_SCOPE"
        and report["match_result"] == "EXACT_MATCH"
        and auth["approved_variance_ids"]
    ):
        _fail(
            "authorization.payload.approved_variance_ids",
            "EXACT_MATCH approval cannot include variance IDs",
            "ARTIFACT_BINDING_MISMATCH",
        )

    # Report result rows must cover exactly the expected and observed inventory
    # identities, and invariant rows must bind one-to-one to Manifest invariants.
    expected_pairs = {
        (item["object_type"], item["object_name"])
        for item in manifest["expected_inventory"]["objects"]
    }
    observed_pairs = {
        (item["object_type"], item["object_name"])
        for item in report["observed_inventory"]["canonical_objects"]
    }
    result_pairs = {
        (item["object_type"], item["object_name"])
        for item in report["object_results"]
    }
    if result_pairs != expected_pairs | observed_pairs:
        _fail(
            "report.payload.object_results",
            "must contain exactly one result for every expected descriptor and observed object",
            "ARTIFACT_BINDING_MISMATCH",
        )
    manifest_invariants = {
        item["invariant_id"]: (item["query_id"], item["query_version"])
        for item in manifest["data_invariants"]
    }
    report_invariants = {
        item["invariant_id"]: (item["query_id"], item["query_version"])
        for item in report["data_invariant_results"]
    }
    if report_invariants != manifest_invariants:
        _fail(
            "report.payload.data_invariant_results",
            "must bind exactly once to each Manifest invariant and match its query identity/version",
            "ARTIFACT_BINDING_MISMATCH",
        )

    snapshot = report["snapshot"]
    operations = manifest["recovery_scope"]["operations"]
    postconditions = manifest["postconditions"]
    restore_plan = manifest["backup_restore"]

    checks = (
        (auth["snapshot_binding"]["snapshot_id"], snapshot["snapshot_id"], "snapshot_binding.snapshot_id"),
        (auth["snapshot_binding"]["backup_set_id"], snapshot["backup_set_id"], "snapshot_binding.backup_set_id"),
        (auth["snapshot_binding"]["backup_set_manifest_sha256"], snapshot["set_manifest_sha256"], "snapshot_binding.backup_set_manifest_sha256"),
        (auth["manifest_binding"]["manifest_id"], manifest["manifest_id"], "manifest_binding.manifest_id"),
        (auth["manifest_binding"]["manifest_version"], manifest["manifest_version"], "manifest_binding.manifest_version"),
        (auth["manifest_binding"]["manifest_artifact_id"], manifest_artifact["artifact_id"], "manifest_binding.manifest_artifact_id"),
        (auth["manifest_binding"]["manifest_sha256"], manifest_artifact["integrity"]["digest"], "manifest_binding.manifest_sha256"),
        (auth["preflight_binding"]["preflight_id"], report["preflight_id"], "preflight_binding.preflight_id"),
        (auth["preflight_binding"]["report_artifact_id"], report_artifact["artifact_id"], "preflight_binding.report_artifact_id"),
        (auth["preflight_binding"]["report_sha256"], report_artifact["integrity"]["digest"], "preflight_binding.report_sha256"),
        (auth["preflight_binding"]["match_result"], report["match_result"], "preflight_binding.match_result"),
        (auth["operation_binding"]["operation_ids"], [item["operation_id"] for item in operations], "operation_binding.operation_ids"),
        (auth["operation_binding"]["operation_set_sha256"], composite_digest("operation_set_sha256", operations), "operation_binding.operation_set_sha256"),
        (auth["postcondition_binding"]["postcondition_ids"], [item["postcondition_id"] for item in postconditions], "postcondition_binding.postcondition_ids"),
        (auth["postcondition_binding"]["postcondition_set_sha256"], composite_digest("postcondition_set_sha256", postconditions), "postcondition_binding.postcondition_set_sha256"),
        (auth["restore_plan_binding"]["restore_plan_id"], restore_plan["restore_plan_id"], "restore_plan_binding.restore_plan_id"),
        (auth["restore_plan_binding"]["restore_plan_sha256"], composite_digest("restore_plan_sha256", restore_plan), "restore_plan_binding.restore_plan_sha256"),
        (auth["target_lineage"], manifest["target_lineage"], "target_lineage"),
    )
    for actual, expected, path in checks:
        if actual != expected:
            _fail("authorization.payload." + path, "does not match the supplied Report/Manifest", "ARTIFACT_BINDING_MISMATCH")
    return "STRUCTURAL_AUTHORIZATION_BINDING_MATCH"



def validate_artifact_structure(artifact: Mapping[str, Any]) -> str:
    """Validate envelope and known V1 payload shape without granting trust.

    VALID is returned only when every required registry-backed component is available.
    No such registries are loaded in this Milestone A module, so registry-dependent
    Artifacts fail closed with UNSUPPORTED_SCHEMA_COMPONENT. Authorization never
    receives an approved/authorized status here.
    """
    validate_artifact_envelope(artifact)
    artifact_type = artifact["artifact_type"]
    try:
        if artifact_type == "recovery_manifest":
            _validate_manifest(artifact["payload"])
        elif artifact_type == "preflight_report":
            _validate_report(artifact["payload"])
        elif artifact_type == "recovery_authorization":
            _validate_authorization(artifact["payload"])
        else:
            _fail("artifact_type", "unsupported Artifact type", "UNSUPPORTED_ARTIFACT_TYPE")
    except _UnsupportedComponent as exc:
        raise ArtifactInputError(
            "UNSUPPORTED_SCHEMA_COMPONENT", str(exc)
        ) from None
    return "VALID"

def validate_artifact_bundle(raw_artifacts: Mapping[str, bytes | str]) -> str:
    """Parse and structurally bind one raw Manifest/Report/Authorization bundle.

    This is the supported bounded-input entry point for the three-artifact
    structural binding check. It enforces the G9 parser profile before envelope,
    payload-shape, and cross-artifact checks. Callers that invoke lower-level
    Mapping-based validators directly remain responsible for their own input
    boundary. Its return value is deliberately
    limited to the existing structural-binding result; it never returns VALID
    or an authorization/Recovery decision.
    """
    parsed = parse_artifact_bundle(raw_artifacts)
    expected_types = {
        "recovery_manifest",
        "preflight_report",
        "recovery_authorization",
    }
    by_type: dict[str, Mapping[str, Any]] = {}
    for item in parsed:
        artifact = item.value
        if not isinstance(artifact, dict):
            _fail("bundle", "each artifact root must be an object", "INVALID_BUNDLE")
        artifact_type = artifact.get("artifact_type")
        if not isinstance(artifact_type, str) or artifact_type not in expected_types:
            _fail("bundle", "bundle contains an unsupported artifact_type", "UNSUPPORTED_ARTIFACT_TYPE")
        if artifact_type in by_type:
            _fail("bundle", "bundle contains more than one artifact of the same type", "INVALID_BUNDLE")
        by_type[artifact_type] = artifact

    missing = expected_types - set(by_type)
    if missing:
        _fail(
            "bundle",
            "bundle is missing required artifact types: " + ",".join(sorted(missing)),
            "INVALID_BUNDLE",
        )

    return validate_authorization_artifact_binding(
        by_type["recovery_authorization"],
        by_type["preflight_report"],
        by_type["recovery_manifest"],
    )

