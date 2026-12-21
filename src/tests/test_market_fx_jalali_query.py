from __future__ import annotations

import sqlite3

import pytest

from src.preflight import market_fx_jalali_query as query


def _connection(*, fx_declared: str = "INTEGER", include_fx: bool = True,
                include_market_day: bool = True) -> sqlite3.Connection:
    connection = sqlite3.connect(":memory:", factory=query._SyntheticConnection)
    connection.execute(
        "CREATE TABLE market_daily ("
        "market_data_id INTEGER, jalali_year INTEGER, jalali_month INTEGER"
        + (", jalali_day INTEGER" if include_market_day else "")
        + ")"
    )
    if include_fx:
        connection.execute(
            "CREATE TABLE fx_rates ("
            "fx_rate_id INTEGER, jalali_year INTEGER, jalali_month INTEGER, "
            f"jalali_day {fx_declared}, rate_date TEXT)"
        )
    connection.commit()
    return connection


def _insert_market(connection: sqlite3.Connection, key: int,
                   year, month, day) -> None:
    connection.execute(
        "INSERT INTO market_daily VALUES (?, ?, ?, ?)",
        (key, year, month, day),
    )
    connection.commit()


def _insert_fx(connection: sqlite3.Connection, key: int,
               year, month, day, rate_date=None) -> None:
    connection.execute(
        "INSERT INTO fx_rates VALUES (?, ?, ?, ?, ?)",
        (key, year, month, day, rate_date),
    )
    connection.commit()


def _run(connection: sqlite3.Connection):
    return query._evaluate_connection(connection)


def _assert_empty_failure(result: dict, status: str) -> None:
    assert result == {
        "query_id": query.QUERY_ID,
        "query_version": query.QUERY_VERSION,
        "scope": query.SCOPE,
        "status": status,
        "tables": [],
        "total_violations": 0,
        "evidence_class": query.EVIDENCE_CLASS,
    }


def test_c01_market_all_null_tuple_is_not_selected() -> None:
    connection = _connection()
    try:
        _insert_market(connection, 1, None, None, None)
        result, diagnostic = _run(connection)
        assert diagnostic is None
        assert result["status"] == "PASS"
        assert result["tables"][0]["rows_scanned"] == 0
        assert result["tables"][0]["compliant_count"] == 0
        assert result["tables"][0]["violations"] == []
        assert result["tables"][1]["rows_scanned"] == 0
        assert "not_applicable_count" not in result["tables"][0]
    finally:
        connection.close()


def test_c02_fx_gregorian_only_row_is_not_selected() -> None:
    connection = _connection()
    try:
        _insert_fx(connection, 1, None, None, None, "2024-03-20")
        result, diagnostic = _run(connection)
        assert diagnostic is None
        assert result["status"] == "PASS"
        assert result["tables"][0]["rows_scanned"] == 0
        assert result["tables"][1]["rows_scanned"] == 0
        assert result["total_violations"] == 0
    finally:
        connection.close()


def test_c03_market_partial_tuple_is_violation() -> None:
    connection = _connection()
    try:
        _insert_market(connection, 11, 1403, None, None)
        result, diagnostic = _run(connection)
        assert diagnostic is None
        assert result["status"] == "VIOLATION"
        assert result["tables"][0]["violations"] == [{
            "row_key": 11,
            "reason_code": "JALALI_TUPLE_INCOMPLETE",
            "year": 1403,
            "month": None,
            "day": None,
        }]
        assert result["total_violations"] == 1
    finally:
        connection.close()


def test_c04_fx_partial_tuple_is_violation() -> None:
    connection = _connection()
    try:
        _insert_fx(connection, 21, 1403, 12, None)
        result, diagnostic = _run(connection)
        assert diagnostic is None
        assert result["status"] == "VIOLATION"
        assert result["tables"][1]["violations"] == [{
            "row_key": 21,
            "reason_code": "JALALI_TUPLE_INCOMPLETE",
            "year": 1403,
            "month": 12,
            "day": None,
        }]
        assert result["total_violations"] == 1
    finally:
        connection.close()


def test_c05_market_valid_boundary_dates_are_compliant() -> None:
    connection = _connection()
    try:
        _insert_market(connection, 12, 1403, 1, 1)
        _insert_market(connection, 13, 1403, 12, 30)
        result, diagnostic = _run(connection)
        assert diagnostic is None
        assert result["status"] == "PASS"
        assert result["tables"][0]["rows_scanned"] == 2
        assert result["tables"][0]["compliant_count"] == 2
        assert result["tables"][0]["violations"] == []
    finally:
        connection.close()


def test_c06_fx_valid_jalali_dates_are_compliant() -> None:
    connection = _connection()
    try:
        _insert_fx(connection, 22, 1402, 1, 1)
        _insert_fx(connection, 23, 1403, 12, 30)
        result, diagnostic = _run(connection)
        assert diagnostic is None
        assert result["status"] == "PASS"
        assert result["tables"][1]["rows_scanned"] == 2
        assert result["tables"][1]["compliant_count"] == 2
        assert result["tables"][1]["violations"] == []
    finally:
        connection.close()


def test_c07_out_of_range_components_are_invalid() -> None:
    connection = _connection()
    try:
        for key, year, month, day in (
            (31, 1403, 0, 10),
            (32, 1403, 13, 1),
            (33, 1403, 1, 0),
            (34, 1403, 1, 32),
        ):
            _insert_market(connection, key, year, month, day)
        result, diagnostic = _run(connection)
        assert diagnostic is None
        assert result["status"] == "VIOLATION"
        assert result["tables"][0]["violations"] == [
            {"row_key": 31, "reason_code": "JALALI_DATE_INVALID",
             "year": 1403, "month": 0, "day": 10},
            {"row_key": 32, "reason_code": "JALALI_DATE_INVALID",
             "year": 1403, "month": 13, "day": 1},
            {"row_key": 33, "reason_code": "JALALI_DATE_INVALID",
             "year": 1403, "month": 1, "day": 0},
            {"row_key": 34, "reason_code": "JALALI_DATE_INVALID",
             "year": 1403, "month": 1, "day": 32},
        ]
        assert result["total_violations"] == 4
    finally:
        connection.close()


def test_c08_non_leap_esfand_30_is_invalid() -> None:
    connection = _connection()
    try:
        _insert_market(connection, 41, 1402, 12, 30)
        result, diagnostic = _run(connection)
        assert diagnostic is None
        assert result["status"] == "VIOLATION"
        assert result["tables"][0]["violations"][0]["reason_code"] == "JALALI_DATE_INVALID"
    finally:
        connection.close()


def test_c09_leap_esfand_30_is_compliant() -> None:
    connection = _connection()
    try:
        _insert_market(connection, 42, 1403, 12, 30)
        result, diagnostic = _run(connection)
        assert diagnostic is None
        assert result["status"] == "PASS"
        assert result["tables"][0]["compliant_count"] == 1
        assert result["tables"][0]["violations"] == []
    finally:
        connection.close()


@pytest.mark.parametrize(
    ("year_value", "expected_year"),
    [("1403x", "1403x"), (1403.5, 1403.5)],
)
def test_c10_text_and_real_components_are_violations(
    year_value, expected_year
) -> None:
    connection = _connection()
    try:
        _insert_market(connection, 51, year_value, 1, 1)
        result, diagnostic = _run(connection)
        assert diagnostic is None
        assert result["status"] == "VIOLATION"
        assert result["tables"][0]["violations"] == [{
            "row_key": 51,
            "reason_code": "JALALI_COMPONENT_TYPE_INVALID",
            "year": expected_year,
            "month": 1,
            "day": 1,
        }]
        assert result["total_violations"] == 1
    finally:
        connection.close()


@pytest.mark.parametrize(
    ("schema_kind", "expected_diagnostic"),
    [
        ("missing_table", "REQUIRED_TABLE_MISSING"),
        ("missing_column", "REQUIRED_COLUMN_MISSING"),
        ("declared_type", "DECLARED_TYPE_MISMATCH"),
    ],
)
def test_c11_schema_mismatch_is_blocked(schema_kind, expected_diagnostic) -> None:
    if schema_kind == "missing_table":
        connection = _connection(include_fx=False)
    elif schema_kind == "missing_column":
        connection = _connection(include_market_day=False)
    else:
        connection = _connection(fx_declared="TEXT")
    try:
        result, diagnostic = _run(connection)
        _assert_empty_failure(result, "BLOCKED")
        assert diagnostic == expected_diagnostic
    finally:
        connection.close()


@pytest.mark.parametrize("failure_kind", [
    "query_exception", "truncated", "duplicate_key", "blob",
])
def test_c12_execution_and_serialization_failures_are_error(
    monkeypatch: pytest.MonkeyPatch, failure_kind: str
) -> None:
    connection = _connection()
    try:
        if failure_kind == "query_exception":
            original = query._fetch_rows

            def broken_fetch(conn, table_name):
                if table_name == "market_daily":
                    raise sqlite3.OperationalError("synthetic query failure")
                return original(conn, table_name)

            monkeypatch.setattr(query, "_fetch_rows", broken_fetch)
        elif failure_kind == "truncated":
            original = query._fetch_rows

            def truncated_fetch(conn, table_name):
                if table_name == "market_daily":
                    raise query._QueryFailure("RESULT_TRUNCATED")
                return original(conn, table_name)

            monkeypatch.setattr(query, "_fetch_rows", truncated_fetch)
        elif failure_kind == "duplicate_key":
            _insert_market(connection, 7, 1403, None, None)
            _insert_market(connection, 7, 1403, None, None)
        elif failure_kind == "blob":
            _insert_market(connection, 8, sqlite3.Binary(b"raw"), 1, 1)

        result, diagnostic = _run(connection)
        _assert_empty_failure(result, "ERROR")
        if failure_kind == "query_exception":
            assert diagnostic == "QUERY_EXECUTION_FAILED:OperationalError"
        elif failure_kind == "truncated":
            assert diagnostic == "RESULT_TRUNCATED"
        elif failure_kind == "duplicate_key":
            assert diagnostic == "DUPLICATE_ROW_KEY"
        else:
            assert diagnostic == "COMPONENT_BLOB_UNSERIALIZABLE"
    finally:
        connection.close()


def test_c13_result_order_is_stable_and_ascending_by_row_key() -> None:
    outputs = []
    for _ in range(2):
        connection = _connection()
        try:
            _insert_market(connection, 9, 1403, None, None)
            _insert_market(connection, 2, 1403, None, None)
            _insert_market(connection, 5, 1403, None, None)
            result, diagnostic = _run(connection)
            assert diagnostic is None
            outputs.append(result["tables"][0]["violations"])
        finally:
            connection.close()
    assert outputs[0] == outputs[1]
    assert [item["row_key"] for item in outputs[0]] == [2, 5, 9]


def test_c14_read_only_authorizer_blocks_mutation_attach_and_extension() -> None:
    connection = _connection()
    try:
        _insert_market(connection, 99, 1403, 1, 1)
        result, diagnostic = _run(connection)
        assert diagnostic is None
        assert result["status"] == "PASS"
        attempts = [
            "CREATE TABLE forbidden_table (id INTEGER)",
            "INSERT INTO market_daily VALUES (1, 1403, 1, 1)",
            "UPDATE market_daily SET jalali_year=1404",
            "DELETE FROM market_daily",
            "ATTACH DATABASE ':memory:' AS forbidden_attachment",
            "PRAGMA user_version=9",
            "SELECT load_extension('not-a-real-extension')",
        ]
        for statement in attempts:
            with pytest.raises(sqlite3.DatabaseError):
                connection.execute(statement)
        with pytest.raises(sqlite3.DatabaseError):
            connection.execute("PRAGMA query_only=OFF")
        assert connection.execute("SELECT COUNT(*) FROM market_daily").fetchone()[0] == 1
    finally:
        connection.close()


def test_c14_public_api_returns_blocked_for_sql_path_and_connection_inputs() -> None:
    _assert_empty_failure(
        query.run_synthetic_market_fx_jalali_query("SELECT 1"),
        "BLOCKED",
    )
    assert query._unsupported_public_input_diagnostic(
        ("SELECT 1",), {}
    ) == "UNSUPPORTED_SQL_INPUT"

    _assert_empty_failure(
        query.run_synthetic_market_fx_jalali_query(database_path="owner.db"),
        "BLOCKED",
    )
    assert query._unsupported_public_input_diagnostic(
        (), {"database_path": "owner.db"}
    ) == "UNSUPPORTED_PATH_INPUT"

    connection = sqlite3.connect(":memory:")
    try:
        connection.execute("CREATE TABLE sentinel (value INTEGER)")
        connection.execute("INSERT INTO sentinel VALUES (7)")
        _assert_empty_failure(
            query.run_synthetic_market_fx_jalali_query(connection=connection),
            "BLOCKED",
        )
        assert query._unsupported_public_input_diagnostic(
            (), {"connection": connection}
        ) == "UNSUPPORTED_CONNECTION_INPUT"
        assert connection.execute(
            "SELECT value FROM sentinel"
        ).fetchone()[0] == 7
        assert connection.execute("PRAGMA query_only").fetchone()[0] == 0
    finally:
        connection.close()


def test_public_entrypoint_creates_its_own_synthetic_memory_fixture() -> None:
    result = query.run_synthetic_market_fx_jalali_query()
    assert result["query_id"] == query.QUERY_ID
    assert result["query_version"] == "1.0.0-draft.4"
    assert result["scope"] == "SYNTHETIC_CURRENT_STATE"
    assert result["evidence_class"] == "SYNTHETIC_ONLY"
    assert result["status"] == "PASS"
    assert [table["table_name"] for table in result["tables"]] == [
        "market_daily", "fx_rates"
    ]
    assert query.COMPARATOR == "SET_EQUALS"


def test_c14_external_file_connection_is_blocked_before_query_only(tmp_path) -> None:
    database = tmp_path / "not_an_operational_database.db"
    connection = sqlite3.connect(database)
    try:
        connection.execute(
            "CREATE TABLE market_daily (market_data_id INTEGER, "
            "jalali_year INTEGER, jalali_month INTEGER, jalali_day INTEGER)"
        )
        connection.execute(
            "CREATE TABLE fx_rates (fx_rate_id INTEGER, jalali_year INTEGER, "
            "jalali_month INTEGER, jalali_day INTEGER)"
        )
        result, diagnostic = _run(connection)
        _assert_empty_failure(result, "BLOCKED")
        assert diagnostic == "CONNECTION_OUTSIDE_PRIVATE_MEMORY_SCOPE"
        assert connection.execute("PRAGMA query_only").fetchone()[0] == 0
    finally:
        connection.close()


def test_c14_attached_database_connection_is_blocked_before_query_only() -> None:
    connection = _connection()
    try:
        connection.execute("ATTACH DATABASE ':memory:' AS attached_fixture")
        result, diagnostic = _run(connection)
        _assert_empty_failure(result, "BLOCKED")
        assert diagnostic == "CONNECTION_OUTSIDE_PRIVATE_MEMORY_SCOPE"
        assert connection.execute("PRAGMA query_only").fetchone()[0] == 0
    finally:
        connection.close()


def test_fixed_query_identity_is_private_and_allowlisted() -> None:
    assert query._QUERY_ALLOWLIST[(query.QUERY_ID, query.QUERY_VERSION)]["statement_id"] == (
        "stmt.market_fx_jalali_current_state.v1"
    )
    assert set(query._QUERY_ALLOWLIST[(query.QUERY_ID, query.QUERY_VERSION)]["statements"]) == {
        "market_daily", "fx_rates"
    }

    with pytest.raises(TypeError):
        query._QUERY_ALLOWLIST[(query.QUERY_ID, query.QUERY_VERSION)] = {}
    with pytest.raises(TypeError):
        query._QUERY_ALLOWLIST[(query.QUERY_ID, query.QUERY_VERSION)]["statements"]["market_daily"] = "SELECT 1"

def test_c14_caller_created_in_memory_connection_is_blocked_before_query_only() -> None:
    connection = sqlite3.connect(":memory:")
    try:
        connection.execute(
            "CREATE TABLE market_daily (market_data_id INTEGER, "
            "jalali_year INTEGER, jalali_month INTEGER, jalali_day INTEGER)"
        )
        connection.execute(
            "CREATE TABLE fx_rates (fx_rate_id INTEGER, jalali_year INTEGER, "
            "jalali_month INTEGER, jalali_day INTEGER)"
        )
        result, diagnostic = _run(connection)
        _assert_empty_failure(result, "BLOCKED")
        assert diagnostic == "CONNECTION_OUTSIDE_PRIVATE_MEMORY_SCOPE"
        assert connection.execute("PRAGMA query_only").fetchone()[0] == 0
    finally:
        connection.close()
