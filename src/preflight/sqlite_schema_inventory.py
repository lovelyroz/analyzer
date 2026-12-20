"""Synthetic-fixture-only SQLite schema inventory.

This module never opens database paths. Callers must provide an already-open
sqlite3 connection to a test-owned synthetic fixture.
"""
from __future__ import annotations

import json
from pathlib import Path
import sqlite3
import tempfile
from typing import Any


REPORT_SCHEMA_VERSION = 1
SCOPE = "SYNTHETIC_FIXTURE_ONLY"
_ALLOWED_STATUSES = {
    "INVENTORY_COMPLETE_FOR_FIXTURE",
    "INDETERMINATE",
    "BLOCKED",
    "MISMATCH",
}


class InventoryError(RuntimeError):
    """Raised for malformed internal inventory operations."""


def _rows(connection: sqlite3.Connection, sql: str,
          parameters: tuple[Any, ...] = ()) -> list[dict[str, Any]]:
    cursor = connection.execute(sql, parameters)
    names = [item[0] for item in (cursor.description or ())]
    return [dict(zip(names, row)) for row in cursor.fetchall()]


def _pragma_rows(connection: sqlite3.Connection, pragma: str,
                 identifier: str | None = None) -> list[dict[str, Any]]:
    if pragma not in {
        "compile_options", "database_list", "table_list", "table_xinfo", "index_list",
        "index_xinfo", "foreign_key_list", "integrity_check",
        "foreign_key_check",
    }:
        raise InventoryError("PRAGMA_NOT_ALLOWLISTED")
    if identifier is None:
        sql = f"PRAGMA {pragma}"
    else:
        quoted = '"' + identifier.replace('"', '""') + '"'
        sql = f"PRAGMA {pragma}({quoted})"
    return _rows(connection, sql)


def _blocked(diagnostic: str, *, runtime: dict[str, Any] | None = None) -> dict[str, Any]:
    return {
        "schema_version": REPORT_SCHEMA_VERSION,
        "scope": SCOPE,
        "status": "BLOCKED",
        "runtime": runtime or {},
        "capabilities": {},
        "catalog": [],
        "catalog_counts": {},
        "tables": [],
        "integrity_check": [],
        "foreign_key_check": [],
        "limitations": [],
        "diagnostics": [diagnostic],
    }


def _fixture_scope_ok(connection: sqlite3.Connection) -> bool:
    """Allow only in-memory DBs or files in this CLI's private temp namespace."""
    databases = _pragma_rows(connection, "database_list")
    if len(databases) != 1 or databases[0].get("name") != "main":
        return False
    filename = databases[0].get("file") or ""
    if not filename:
        return True
    try:
        resolved = Path(str(filename)).resolve(strict=True)
        temp_root = Path(tempfile.gettempdir()).resolve(strict=True)
        if resolved.parent.parent != temp_root:
            return False
        return resolved.parent.name.startswith("analyzer-synthetic-sqlite-")
    except (OSError, RuntimeError):
        return False


def inventory_connection(connection: sqlite3.Connection) -> dict[str, Any]:
    """Inventory schema metadata on an already-open synthetic SQLite connection."""
    runtime: dict[str, Any] = {}
    try:
        version = _rows(connection, "SELECT sqlite_version() AS sqlite_version, "
                                    "sqlite_source_id() AS sqlite_source_id")[0]
        runtime = {
            "python_sqlite_module_version": getattr(sqlite3, "version", None),
            "python_sqlite_runtime_version": sqlite3.sqlite_version,
            "sqlite_version": version["sqlite_version"],
            "sqlite_source_id": version["sqlite_source_id"],
        }
        if not _fixture_scope_ok(connection):
            return _blocked("FIXTURE_CONNECTION_OUTSIDE_ALLOWED_SCOPE", runtime=runtime)
        connection.execute("PRAGMA query_only=ON")
        query_only = _rows(connection, "PRAGMA query_only")
        if not query_only or query_only[0].get("query_only") != 1:
            return _blocked("QUERY_ONLY_NOT_ENFORCED", runtime=runtime)

        compile_options = _pragma_rows(connection, "compile_options")
        runtime["compile_options"] = sorted(
            str(row.get("compile_options", "")) for row in compile_options
        )

        table_list = _pragma_rows(connection, "table_list")
        if not table_list or not {"schema", "name", "type", "ncol", "wr", "strict"}.issubset(table_list[0]):
            return _blocked("REQUIRED_CAPABILITY_TABLE_LIST_UNAVAILABLE_OR_INVALID", runtime=runtime)
        runtime["table_list_available"] = True

        catalog = _rows(
            connection,
            "SELECT type, name, tbl_name, sql FROM sqlite_schema "
            "WHERE name NOT LIKE 'sqlite_%' "
            "ORDER BY type, name, tbl_name",
        )
        expected_catalog_fields = {"type", "name", "tbl_name", "sql"}
        if catalog and not expected_catalog_fields.issubset(catalog[0]):
            return _blocked("CATALOG_RESULT_SHAPE_INVALID", runtime=runtime)

        tables: list[dict[str, Any]] = []
        limitations: list[str] = []
        for table in table_list:
            if str(table.get("name", "")).startswith("sqlite_"):
                continue
            object_type = table.get("type")
            if object_type not in {"table", "virtual"}:
                if object_type == "shadow":
                    limitations.append("SHADOW_TABLE_CATALOG_ONLY")
                continue
            name = str(table["name"])
            try:
                columns = _pragma_rows(connection, "table_xinfo", name)
            except sqlite3.Error:
                return _blocked("REQUIRED_CAPABILITY_TABLE_XINFO_FAILED", runtime=runtime)
            if columns and not {"cid", "name", "type", "notnull", "dflt_value", "pk", "hidden"}.issubset(columns[0]):
                return _blocked("TABLE_XINFO_RESULT_SHAPE_INVALID", runtime=runtime)
            try:
                indexes = _pragma_rows(connection, "index_list", name)
                foreign_keys = _pragma_rows(connection, "foreign_key_list", name)
            except sqlite3.Error:
                return _blocked("TABLE_METADATA_QUERY_FAILED", runtime=runtime)

            index_details: list[dict[str, Any]] = []
            for index in indexes:
                index_name = str(index.get("name", ""))
                try:
                    terms = _pragma_rows(connection, "index_xinfo", index_name)
                except sqlite3.Error:
                    limitations.append("INDEX_XINFO_UNAVAILABLE:" + index_name)
                    terms = []
                index_details.append({"definition": index, "terms": terms})
            table_record = {
                "definition": table,
                "columns": columns,
                "indexes": index_details,
                "foreign_keys": foreign_keys,
            }
            if object_type == "virtual":
                table_record["content_read"] = False
                limitations.append("VIRTUAL_TABLE_CATALOG_ONLY:" + name)
            tables.append(table_record)

        integrity_rows = _pragma_rows(connection, "integrity_check")
        integrity_values = [next(iter(row.values())) for row in integrity_rows]
        fk_rows = _pragma_rows(connection, "foreign_key_check")

        status = "INVENTORY_COMPLETE_FOR_FIXTURE"
        diagnostics: list[str] = []
        if integrity_values != ["ok"]:
            status = "MISMATCH"
            diagnostics.append("INTEGRITY_CHECK_NOT_OK")
        if fk_rows:
            status = "MISMATCH"
            diagnostics.append("FOREIGN_KEY_CHECK_VIOLATIONS")
        if limitations and status != "MISMATCH":
            status = "INDETERMINATE"

        catalog_counts = {
            kind: sum(1 for item in catalog if item.get("type") == kind)
            for kind in sorted({str(item.get("type")) for item in catalog})
        }
        report = {
            "schema_version": REPORT_SCHEMA_VERSION,
            "scope": SCOPE,
            "status": status,
            "runtime": runtime,
            "capabilities": {
                "query_only_enforced": True,
                "table_list": True,
                "table_xinfo": True,
                "index_list": True,
                "index_xinfo": True,
                "foreign_key_list": True,
                "integrity_check": True,
                "foreign_key_check": True,
            },
            "catalog": catalog,
            "catalog_counts": catalog_counts,
            "tables": sorted(tables, key=lambda item: item["definition"]["name"]),
            "integrity_check": integrity_values,
            "foreign_key_check": fk_rows,
            "limitations": sorted(set(limitations)),
            "diagnostics": diagnostics,
        }
        if report["status"] not in _ALLOWED_STATUSES:
            raise InventoryError("INTERNAL_STATUS_OUTSIDE_ALLOWLIST")
        return report
    except (sqlite3.Error, KeyError, IndexError, TypeError, InventoryError) as exc:
        return _blocked("INVENTORY_QUERY_FAILED:" + type(exc).__name__, runtime=runtime)


def serialize_report(report: dict[str, Any]) -> str:
    """Serialize a report deterministically; reject production-like statuses."""
    if report.get("scope") != SCOPE or report.get("status") not in _ALLOWED_STATUSES:
        raise ValueError("Report scope/status is not permitted for this prototype.")
    return json.dumps(report, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
