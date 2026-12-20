from __future__ import annotations

import json
import sqlite3

import pytest

from src.preflight import sqlite_schema_inventory as inventory


def _fixture() -> sqlite3.Connection:
    connection = sqlite3.connect(":memory:")
    connection.execute("PRAGMA foreign_keys=ON")
    connection.executescript(
        """
        CREATE TABLE parent (
            parent_a INTEGER NOT NULL,
            parent_b INTEGER NOT NULL,
            code TEXT NOT NULL UNIQUE,
            PRIMARY KEY(parent_a, parent_b)
        );
        CREATE TABLE child (
            child_id INTEGER PRIMARY KEY,
            parent_a INTEGER NOT NULL,
            parent_b INTEGER NOT NULL,
            amount INTEGER,
            amount_twice INTEGER GENERATED ALWAYS AS (amount * 2) VIRTUAL,
            FOREIGN KEY(parent_a, parent_b)
                REFERENCES parent(parent_a, parent_b)
        );
        CREATE INDEX ix_child_partial_expr
            ON child(parent_a, amount + 1) WHERE amount IS NOT NULL;
        CREATE VIEW child_view AS SELECT child_id, parent_a FROM child;
        CREATE TRIGGER child_audit
            AFTER INSERT ON child
            BEGIN UPDATE parent SET code = code WHERE parent_a = NEW.parent_a AND parent_b = NEW.parent_b; END;
        """
    )
    connection.commit()
    return connection


def test_inventory_reports_runtime_catalog_and_clean_integrity() -> None:
    connection = _fixture()
    try:
        report = inventory.inventory_connection(connection)
        assert report["scope"] == "SYNTHETIC_FIXTURE_ONLY"
        assert report["status"] in {
            "INVENTORY_COMPLETE_FOR_FIXTURE", "INDETERMINATE"
        }
        assert report["runtime"]["python_version"]
        assert report["runtime"]["sqlite_runtime_version"] == sqlite3.sqlite_version
        assert report["runtime"]["sqlite_source_id"]
        assert report["capabilities"]["query_only_enforced"] is True
        assert report["integrity_check"] == ["ok"]
        assert report["foreign_key_check"] == []
        kinds = {item["type"] for item in report["catalog"]}
        assert {"table", "index", "view", "trigger"}.issubset(kinds)
        assert report["catalog_counts"]["table"] >= 2
        assert report["catalog_counts"]["view"] == 1
        assert all("sql" in item for item in report["catalog"])
    finally:
        connection.close()


def test_inventory_enables_and_verifies_query_only() -> None:
    connection = _fixture()
    try:
        report = inventory.inventory_connection(connection)
        assert report["capabilities"]["query_only_enforced"] is True
        with pytest.raises(sqlite3.OperationalError):
            connection.execute("INSERT INTO parent(parent_a, parent_b, code) VALUES (1, 1, 'x')")
    finally:
        connection.close()


def test_composite_foreign_key_and_index_terms_are_preserved() -> None:
    connection = _fixture()
    try:
        report = inventory.inventory_connection(connection)
        child = next(item for item in report["tables"]
                     if item["definition"]["name"] == "child")
        assert len(child["foreign_keys"]) == 2
        assert {row["seq"] for row in child["foreign_keys"]} == {0, 1}
        index = next(item for item in child["indexes"]
                     if item["definition"]["name"] == "ix_child_partial_expr")
        assert index["definition"]["partial"] == 1
        assert len(index["terms"]) >= 2
    finally:
        connection.close()


def test_generated_column_metadata_is_retained_when_supported() -> None:
    connection = _fixture()
    try:
        report = inventory.inventory_connection(connection)
        child = next(item for item in report["tables"]
                     if item["definition"]["name"] == "child")
        generated = next(column for column in child["columns"]
                         if column["name"] == "amount_twice")
        assert generated["hidden"] in {2, 3}
    finally:
        connection.close()


def test_foreign_key_violations_are_distinct_mismatch() -> None:
    connection = sqlite3.connect(":memory:")
    try:
        connection.executescript(
            """
            CREATE TABLE parent(id INTEGER PRIMARY KEY);
            CREATE TABLE child(parent_id INTEGER REFERENCES parent(id));
            INSERT INTO child(parent_id) VALUES (404);
            """
        )
        report = inventory.inventory_connection(connection)
        assert report["status"] == "MISMATCH"
        assert report["integrity_check"] == ["ok"]
        assert report["foreign_key_check"]
        assert "FOREIGN_KEY_CHECK_VIOLATIONS" in report["diagnostics"]
    finally:
        connection.close()


def test_required_capability_failure_fails_closed(monkeypatch: pytest.MonkeyPatch) -> None:
    connection = _fixture()
    original = inventory._pragma_rows

    def missing_table_list(conn: sqlite3.Connection, pragma: str,
                           identifier: str | None = None):
        if pragma == "table_list":
            raise sqlite3.OperationalError("unsupported")
        return original(conn, pragma, identifier)

    monkeypatch.setattr(inventory, "_pragma_rows", missing_table_list)
    try:
        report = inventory.inventory_connection(connection)
        assert report["status"] == "BLOCKED"
        assert report["diagnostics"] == [
            "INVENTORY_QUERY_FAILED:OperationalError"
        ]
    finally:
        connection.close()


def test_serialization_is_deterministic_and_rejects_production_status() -> None:
    connection = _fixture()
    try:
        report = inventory.inventory_connection(connection)
        first = inventory.serialize_report(report)
        second = inventory.serialize_report(report)
        assert first == second
        assert json.loads(first)["scope"] == "SYNTHETIC_FIXTURE_ONLY"
        report["status"] = "EXACT_MATCH"
        with pytest.raises(ValueError):
            inventory.serialize_report(report)
    finally:
        connection.close()


def test_cli_creates_and_inventories_only_its_own_synthetic_fixture(capsys) -> None:
    from src.scripts.inventory_synthetic_sqlite_schema import main

    assert main([]) == 0
    output = capsys.readouterr().out.splitlines()
    report = json.loads(output[0])
    assert report["scope"] == "SYNTHETIC_FIXTURE_ONLY"
    assert report["status"] in {
        "INVENTORY_COMPLETE_FOR_FIXTURE", "INDETERMINATE"
    }
    assert output[1] == "SYNTHETIC_FIXTURE_ONLY=1"


def test_cli_rejects_any_user_supplied_database_path() -> None:
    from src.scripts.inventory_synthetic_sqlite_schema import main

    with pytest.raises(SystemExit):
        main([r"D:\\winprojects\\analyzer\\tehran_stock.db"])


def test_file_connection_outside_private_fixture_namespace_is_blocked(tmp_path) -> None:
    database = tmp_path / "not_a_synthetic_fixture.db"
    connection = sqlite3.connect(database)
    try:
        connection.execute("CREATE TABLE sample(id INTEGER PRIMARY KEY)")
        connection.commit()
        report = inventory.inventory_connection(connection)
        assert report["status"] == "BLOCKED"
        assert report["diagnostics"] == ["FIXTURE_CONNECTION_OUTSIDE_ALLOWED_SCOPE"]
        assert connection.execute("PRAGMA query_only").fetchone()[0] == 0
    finally:
        connection.close()


def test_attached_database_connection_is_blocked_before_query_only() -> None:
    connection = sqlite3.connect(":memory:")
    try:
        connection.execute("ATTACH DATABASE ':memory:' AS attached_fixture")
        report = inventory.inventory_connection(connection)
        assert report["status"] == "BLOCKED"
        assert report["diagnostics"] == ["FIXTURE_CONNECTION_OUTSIDE_ALLOWED_SCOPE"]
        assert connection.execute("PRAGMA query_only").fetchone()[0] == 0
    finally:
        connection.close()


def test_table_list_missing_required_output_field_fails_closed(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    connection = _fixture()
    original = inventory._pragma_rows

    def malformed_table_list(conn: sqlite3.Connection, pragma: str,
                              identifier: str | None = None):
        if pragma == "table_list":
            return [{"schema": "main", "name": "sample", "type": "table"}]
        return original(conn, pragma, identifier)

    monkeypatch.setattr(inventory, "_pragma_rows", malformed_table_list)
    try:
        report = inventory.inventory_connection(connection)
        assert report["status"] == "BLOCKED"
        assert report["diagnostics"] == [
            "REQUIRED_CAPABILITY_TABLE_LIST_UNAVAILABLE_OR_INVALID"
        ]
    finally:
        connection.close()


def test_additive_table_list_output_field_is_forward_compatible(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    connection = _fixture()
    original = inventory._pragma_rows

    def additive_table_list(conn: sqlite3.Connection, pragma: str,
                             identifier: str | None = None):
        rows = original(conn, pragma, identifier)
        if pragma == "table_list":
            return [dict(row, future_extension_column="ignored") for row in rows]
        return rows

    monkeypatch.setattr(inventory, "_pragma_rows", additive_table_list)
    try:
        report = inventory.inventory_connection(connection)
        assert report["status"] in {
            "INVENTORY_COMPLETE_FOR_FIXTURE", "INDETERMINATE"
        }
    finally:
        connection.close()


def test_table_xinfo_missing_required_field_fails_closed(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    connection = _fixture()
    original = inventory._pragma_rows

    def malformed_table_xinfo(conn: sqlite3.Connection, pragma: str,
                               identifier: str | None = None):
        if pragma == "table_xinfo":
            return [{"cid": 0, "name": "partial"}]
        return original(conn, pragma, identifier)

    monkeypatch.setattr(inventory, "_pragma_rows", malformed_table_xinfo)
    try:
        report = inventory.inventory_connection(connection)
        assert report["status"] == "BLOCKED"
        assert report["diagnostics"] == ["TABLE_XINFO_RESULT_SHAPE_INVALID"]
    finally:
        connection.close()
