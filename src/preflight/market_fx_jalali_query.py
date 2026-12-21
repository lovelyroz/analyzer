"""Synthetic-only Market/FX Jalali tuple query.

The public entry point creates and closes its own in-memory SQLite fixture.
It accepts no connection, path, SQL, identifiers, or comparator from callers.
"""
from __future__ import annotations

import json
import math
import sqlite3
from types import MappingProxyType
from typing import Any

from src.core.jalali import is_valid_jalali_components


QUERY_ID = "G2.MARKET_FX.JALALI_TUPLE_CURRENT_STATE"
QUERY_VERSION = "1.0.0-draft.4"
SCOPE = "SYNTHETIC_CURRENT_STATE"
EVIDENCE_CLASS = "SYNTHETIC_ONLY"
SELECTION_SCOPE = "NON_NULL_JALALI_TUPLE_ONLY"
COMPARATOR = "SET_EQUALS"
STATEMENT_ID = "stmt.market_fx_jalali_current_state.v1"

_TABLES: tuple[tuple[str, str], ...] = (
    ("market_daily", "market_data_id"),
    ("fx_rates", "fx_rate_id"),
)
_COMPONENTS = ("jalali_year", "jalali_month", "jalali_day")
_REQUIRED_COLUMNS = {
    table: (key, *_COMPONENTS) for table, key in _TABLES
}
_FIXED_SELECTS = MappingProxyType({
    "market_daily": (
        "SELECT market_data_id, jalali_year, jalali_month, jalali_day "
        "FROM market_daily "
        "WHERE jalali_year IS NOT NULL OR jalali_month IS NOT NULL "
        "OR jalali_day IS NOT NULL ORDER BY market_data_id ASC"
    ),
    "fx_rates": (
        "SELECT fx_rate_id, jalali_year, jalali_month, jalali_day "
        "FROM fx_rates "
        "WHERE jalali_year IS NOT NULL OR jalali_month IS NOT NULL "
        "OR jalali_day IS NOT NULL ORDER BY fx_rate_id ASC"
    ),
})
_QUERY_ALLOWLIST = MappingProxyType({
    (QUERY_ID, QUERY_VERSION): MappingProxyType({
        "statement_id": STATEMENT_ID,
        "statements": _FIXED_SELECTS,
    })
})

_DENIED_ACTION_NAMES = (
    "SQLITE_INSERT", "SQLITE_UPDATE", "SQLITE_DELETE",
    "SQLITE_CREATE_INDEX", "SQLITE_CREATE_TABLE", "SQLITE_CREATE_TEMP_INDEX",
    "SQLITE_CREATE_TEMP_TABLE", "SQLITE_CREATE_TEMP_TRIGGER", "SQLITE_CREATE_TEMP_VIEW",
    "SQLITE_CREATE_TRIGGER", "SQLITE_CREATE_VIEW", "SQLITE_DROP_INDEX",
    "SQLITE_DROP_TABLE", "SQLITE_DROP_TEMP_INDEX", "SQLITE_DROP_TEMP_TABLE",
    "SQLITE_DROP_TEMP_TRIGGER", "SQLITE_DROP_TEMP_VIEW", "SQLITE_DROP_TRIGGER",
    "SQLITE_DROP_VIEW", "SQLITE_ALTER_TABLE", "SQLITE_REINDEX", "SQLITE_ANALYZE",
    "SQLITE_ATTACH", "SQLITE_DETACH", "SQLITE_TRANSACTION", "SQLITE_SAVEPOINT",
)
_DENIED_ACTIONS = {
    getattr(sqlite3, name) for name in _DENIED_ACTION_NAMES if hasattr(sqlite3, name)
}
_ALLOWED_READ_PRAGMAS = {"table_xinfo", "query_only"}


class _Blocked(Exception):
    def __init__(self, diagnostic: str) -> None:
        super().__init__(diagnostic)
        self.diagnostic = diagnostic


class _QueryFailure(Exception):
    def __init__(self, diagnostic: str) -> None:
        super().__init__(diagnostic)
        self.diagnostic = diagnostic


class _SyntheticConnection(sqlite3.Connection):
    """Connection subclass reserved for internally created synthetic fixtures."""


def _create_synthetic_connection() -> sqlite3.Connection:
    """Create the only connection type admitted by the query evaluator."""
    connection = sqlite3.connect(":memory:", factory=_SyntheticConnection)
    connection.executescript(
        """
        CREATE TABLE market_daily (
            market_data_id INTEGER,
            jalali_year INTEGER,
            jalali_month INTEGER,
            jalali_day INTEGER
        );
        CREATE TABLE fx_rates (
            fx_rate_id INTEGER,
            jalali_year INTEGER,
            jalali_month INTEGER,
            jalali_day INTEGER,
            rate_date TEXT
        );
        """
    )
    connection.commit()
    return connection


def _is_private_memory_database(connection: sqlite3.Connection) -> bool:
    # A plain caller-created sqlite3.Connection (even :memory:) is not admitted.
    if type(connection) is not _SyntheticConnection:
        return False
    rows = connection.execute("PRAGMA database_list").fetchall()
    return (
        len(rows) == 1
        and rows[0][1] == "main"
        and rows[0][2] == ""
    )


def _sqlite_authorizer(
    action: int,
    arg1: str | None,
    arg2: str | None,
    database_name: str | None,
    trigger_name: str | None,
) -> int:
    if action in _DENIED_ACTIONS:
        return sqlite3.SQLITE_DENY
    if action == getattr(sqlite3, "SQLITE_PRAGMA", -1):
        pragma = (arg1 or "").lower()
        if pragma == "table_xinfo" and arg2 in {
            "market_daily", "fx_rates"
        }:
            return sqlite3.SQLITE_OK
        if pragma == "query_only" and arg2 is None:
            return sqlite3.SQLITE_OK
        return sqlite3.SQLITE_DENY
    if action == getattr(sqlite3, "SQLITE_FUNCTION", -1):
        function_name = (arg2 or arg1 or "").lower()
        if function_name == "load_extension":
            return sqlite3.SQLITE_DENY
    return sqlite3.SQLITE_OK


def _install_read_only_guards(connection: sqlite3.Connection) -> None:
    connection.execute("PRAGMA query_only=ON")
    row = connection.execute("PRAGMA query_only").fetchone()
    if row is None or row[0] != 1:
        raise _Blocked("QUERY_ONLY_NOT_ENFORCED")
    try:
        connection.enable_load_extension(False)
    except (AttributeError, sqlite3.NotSupportedError):
        # Extension loading is disabled by default when this API is unavailable;
        # the authorizer independently denies the load_extension SQL function.
        pass
    connection.set_authorizer(_sqlite_authorizer)


def _verify_schema(connection: sqlite3.Connection, table_name: str) -> None:
    object_row = connection.execute(
        "SELECT type FROM sqlite_schema WHERE name=?",
        (table_name,),
    ).fetchone()
    if object_row is None or object_row[0] != "table":
        raise _Blocked("REQUIRED_TABLE_MISSING")

    try:
        columns = connection.execute(
            f'PRAGMA table_xinfo("{table_name}")'
        ).fetchall()
        names = [item[1] for item in columns]
        declared_types = {item[1]: str(item[2] or "").strip().upper() for item in columns}
    except sqlite3.Error as exc:
        raise _Blocked("SCHEMA_INSPECTION_FAILED") from exc

    required = _REQUIRED_COLUMNS[table_name]
    if any(name not in names for name in required):
        raise _Blocked("REQUIRED_COLUMN_MISSING")
    if any(declared_types.get(name) != "INTEGER" for name in required):
        raise _Blocked("DECLARED_TYPE_MISMATCH")


def _fetch_rows(
    connection: sqlite3.Connection,
    table_name: str,
) -> list[tuple[Any, Any, Any, Any]]:
    entry = _QUERY_ALLOWLIST.get((QUERY_ID, QUERY_VERSION))
    if entry is None:
        raise _Blocked("QUERY_ID_VERSION_NOT_ALLOWLISTED")
    statement = entry["statements"].get(table_name)
    if statement is None:
        raise _Blocked("STATEMENT_ID_NOT_ALLOWLISTED")
    cursor = connection.execute(statement)
    expected_names = _REQUIRED_COLUMNS[table_name]
    actual_names = tuple(item[0] for item in (cursor.description or ()))
    if actual_names != expected_names:
        raise _QueryFailure("QUERY_RESULT_SHAPE_INVALID")
    try:
        return cursor.fetchall()
    except sqlite3.Error as exc:
        raise _QueryFailure("QUERY_EXECUTION_FAILED") from exc


def _is_json_scalar(value: Any) -> bool:
    if value is None or type(value) in (str, int):
        return True
    if type(value) is float:
        return math.isfinite(value)
    return False


def _classify_row(
    table_name: str,
    row: tuple[Any, Any, Any, Any],
    seen_keys: set[int],
) -> tuple[bool, dict[str, Any] | None]:
    if len(row) != 4:
        raise _QueryFailure("QUERY_RESULT_SHAPE_INVALID")

    row_key, year, month, day = row
    if type(row_key) is not int:
        raise _QueryFailure("ROW_KEY_TYPE_INVALID")
    if row_key in seen_keys:
        raise _QueryFailure("DUPLICATE_ROW_KEY")
    seen_keys.add(row_key)

    raw_components = (year, month, day)
    if any(isinstance(value, (bytes, bytearray, memoryview)) for value in raw_components):
        raise _QueryFailure("COMPONENT_BLOB_UNSERIALIZABLE")
    if any(not _is_json_scalar(value) for value in raw_components):
        raise _QueryFailure("COMPONENT_NOT_JSON_SERIALIZABLE")

    non_integer_values = [
        value for value in raw_components
        if value is not None and type(value) is not int
    ]
    if non_integer_values:
        return False, {
            "row_key": row_key,
            "reason_code": "JALALI_COMPONENT_TYPE_INVALID",
            "year": year,
            "month": month,
            "day": day,
        }

    if any(value is None for value in raw_components):
        return False, {
            "row_key": row_key,
            "reason_code": "JALALI_TUPLE_INCOMPLETE",
            "year": year,
            "month": month,
            "day": day,
        }

    if not is_valid_jalali_components(year, month, day):
        return False, {
            "row_key": row_key,
            "reason_code": "JALALI_DATE_INVALID",
            "year": year,
            "month": month,
            "day": day,
        }
    return True, None


def _result_envelope(
    status: str,
    tables: list[dict[str, Any]] | None = None,
    total_violations: int = 0,
) -> dict[str, Any]:
    return {
        "query_id": QUERY_ID,
        "query_version": QUERY_VERSION,
        "scope": SCOPE,
        "status": status,
        "tables": tables or [],
        "total_violations": total_violations,
        "evidence_class": EVIDENCE_CLASS,
    }


def _evaluate_connection(
    connection: sqlite3.Connection,
) -> tuple[dict[str, Any], str | None]:
    """Private test seam; public callers cannot supply a connection."""
    try:
        allowlist_entry = _QUERY_ALLOWLIST.get((QUERY_ID, QUERY_VERSION))
        if allowlist_entry is None or allowlist_entry.get("statement_id") != STATEMENT_ID:
            raise _Blocked("QUERY_ID_VERSION_NOT_ALLOWLISTED")
        if not _is_private_memory_database(connection):
            raise _Blocked("CONNECTION_OUTSIDE_PRIVATE_MEMORY_SCOPE")
        _install_read_only_guards(connection)

        table_results: list[dict[str, Any]] = []
        total_violations = 0
        for table_name, _stable_key in _TABLES:
            _verify_schema(connection, table_name)
            rows = _fetch_rows(connection, table_name)
            seen_keys: set[int] = set()
            violations: list[dict[str, Any]] = []
            compliant_count = 0
            for row in rows:
                compliant, violation = _classify_row(table_name, row, seen_keys)
                if compliant:
                    compliant_count += 1
                elif violation is not None:
                    violations.append(violation)
            if [item["row_key"] for item in violations] != sorted(
                item["row_key"] for item in violations
            ):
                raise _QueryFailure("RESULT_ORDER_NOT_DETERMINISTIC")
            rows_scanned = len(rows)
            if rows_scanned != compliant_count + len(violations):
                raise _QueryFailure("RESULT_COUNT_INVARIANT_FAILED")
            total_violations += len(violations)
            table_results.append(
                {
                    "table_name": table_name,
                    "rows_scanned": rows_scanned,
                    "compliant_count": compliant_count,
                    "violations": violations,
                    "selection_scope": SELECTION_SCOPE,
                }
            )

        status = "VIOLATION" if total_violations else "PASS"
        result = _result_envelope(status, table_results, total_violations)
        json.dumps(result, ensure_ascii=False, allow_nan=False)
        return result, None
    except _Blocked as exc:
        return _result_envelope("BLOCKED"), exc.diagnostic
    except _QueryFailure as exc:
        return _result_envelope("ERROR"), exc.diagnostic
    except (sqlite3.Error, TypeError, ValueError, OverflowError) as exc:
        return _result_envelope("ERROR"), "QUERY_EXECUTION_FAILED:" + type(exc).__name__


def _unsupported_public_input_diagnostic(
    args: tuple[Any, ...],
    kwargs: dict[str, Any],
) -> str | None:
    """Classify rejected caller inputs without inspecting or using their contents."""
    if args:
        if isinstance(args[0], sqlite3.Connection):
            return "UNSUPPORTED_CONNECTION_INPUT"
        if isinstance(args[0], (str, bytes, bytearray)):
            return "UNSUPPORTED_SQL_INPUT"
        return "UNSUPPORTED_SQL_INPUT"
    if kwargs:
        if "connection" in kwargs:
            return "UNSUPPORTED_CONNECTION_INPUT"
        if "path" in kwargs or "database_path" in kwargs:
            return "UNSUPPORTED_PATH_INPUT"
        return "UNSUPPORTED_SQL_INPUT"
    return None


def run_synthetic_market_fx_jalali_query(
    *args: Any,
    **kwargs: Any,
) -> dict[str, Any]:
    """Run the fixed synthetic query; reject every caller-supplied input.

    Variadic parameters exist only to convert forbidden attempts into the
    contract-required BLOCKED envelope. No supplied value is inspected beyond
    its argument category, opened, executed, or forwarded to SQLite.
    """
    if _unsupported_public_input_diagnostic(args, kwargs) is not None:
        return _result_envelope("BLOCKED")

    connection: sqlite3.Connection | None = None
    try:
        connection = _create_synthetic_connection()
        result, _diagnostic = _evaluate_connection(connection)
        return result
    except sqlite3.Error:
        return _result_envelope("ERROR")
    finally:
        if connection is not None:
            connection.close()
