import sqlite3

import pytest

from src.scripts.inspect_company_industry_state import (
    _collect_company_industry_evidence,
)


CATALOG = [
    {"industry_code": "BANK", "industry_name": "Banks"},
    {"industry_code": "FOOD", "industry_name": "Food"},
]


def _database():
    connection = sqlite3.connect(":memory:")
    connection.row_factory = sqlite3.Row
    connection.executescript("""
        CREATE TABLE industries (
            industry_id INTEGER PRIMARY KEY,
            industry_code TEXT NOT NULL,
            industry_name TEXT NOT NULL,
            parent_industry_id INTEGER
        );
        CREATE TABLE companies (
            company_id INTEGER PRIMARY KEY,
            ticker TEXT,
            codal_symbol TEXT,
            national_id TEXT,
            status TEXT,
            is_active INTEGER,
            created_at TEXT,
            industry_id INTEGER
        );
        CREATE UNIQUE INDEX uq_company_ticker ON companies(ticker);
        CREATE UNIQUE INDEX uq_company_codal_symbol
            ON companies(codal_symbol) WHERE codal_symbol IS NOT NULL;
        INSERT INTO industries VALUES (1, 'BANK', 'Banks', NULL);
        INSERT INTO industries VALUES (2, 'FOOD', 'Food', 1);
        INSERT INTO industries VALUES (3, 'EXTRA', 'Unexpected', NULL);
        INSERT INTO companies VALUES (1, 'AAA', 'CODAL_A', 'N1', 'ACTIVE', 1, 'now', 1);
        INSERT INTO companies VALUES (2, '', NULL, NULL, 'INACTIVE', 0, NULL, 2);
        INSERT INTO companies VALUES (3, 'BBB', 'CODAL_B', NULL, NULL, 1, 'now', 1);
    """)
    return connection


def test_company_industry_inspector_emits_aggregate_counts_and_catalog_drift():
    connection = _database()
    try:
        result = _collect_company_industry_evidence(connection, CATALOG)

        assert result["industry_catalog"]["approved_v1"] == [
            {
                "industry_code": "BANK",
                "industry_name": "Banks",
                "observed_row_count": 1,
                "observed_name_matches_approved": True,
            },
            {
                "industry_code": "FOOD",
                "industry_name": "Food",
                "observed_row_count": 1,
                "observed_name_matches_approved": True,
            },
        ]
        assert result["industry_catalog"]["unexpected_codes"] == [
            {"industry_code": "EXTRA", "row_count": 1}
        ]
        assert result["company"]["row_count"] == 3
        assert result["company"]["blank_or_null_ticker_rows"] == 1
        assert result["company"]["ticker_duplicates"] == {
            "duplicate_value_groups": 0, "excess_rows": 0
        }
        assert result["company"]["legacy_field_non_null_rows"] == {
            "national_id": 1,
            "status": 2,
            "is_active": 3,
            "created_at": 2,
        }
        assert result["industry_hierarchy"]["parent_industry_id_non_null_rows"] == 1
        assert result["expected_company_indexes"]["uq_company_ticker"]["exists"] is True
        assert result["expected_company_indexes"]["uq_company_codal_symbol"]["exists"] is True
        rendered = repr(result)
        assert "AAA" not in rendered
        assert "CODAL_A" not in rendered
        assert "N1" not in rendered
    finally:
        connection.close()



def test_company_industry_inspector_flags_approved_code_name_drift():
    connection = _database()
    try:
        connection.execute(
            "UPDATE industries SET industry_name = 'Changed name' "
            "WHERE industry_code = 'BANK'"
        )
        result = _collect_company_industry_evidence(connection, CATALOG)
        bank = next(
            item for item in result["industry_catalog"]["approved_v1"]
            if item["industry_code"] == "BANK"
        )
        assert bank["observed_row_count"] == 1
        assert bank["observed_name_matches_approved"] is False
    finally:
        connection.close()

def test_company_industry_inspector_reports_absent_optional_columns():
    connection = sqlite3.connect(":memory:")
    connection.row_factory = sqlite3.Row
    connection.executescript("""
        CREATE TABLE industries (
            industry_id INTEGER PRIMARY KEY,
            industry_code TEXT,
            industry_name TEXT
        );
        CREATE TABLE companies (
            company_id INTEGER PRIMARY KEY,
            ticker TEXT
        );
        INSERT INTO industries VALUES (1, 'BANK', 'Banks');
        INSERT INTO companies VALUES (1, 'AAA');
    """)
    try:
        result = _collect_company_industry_evidence(connection, CATALOG)
        assert result["company"]["codal_symbol_duplicates"] is None
        assert result["company"]["legacy_field_non_null_rows"] == {
            "national_id": "COLUMN_ABSENT",
            "status": "COLUMN_ABSENT",
            "is_active": "COLUMN_ABSENT",
            "created_at": "COLUMN_ABSENT",
        }
        assert result["industry_hierarchy"]["parent_industry_id_non_null_rows"] == (
            "COLUMN_ABSENT"
        )
        assert result["expected_company_indexes"]["uq_company_ticker"]["exists"] is False
    finally:
        connection.close()


def test_company_industry_inspector_refuses_missing_required_tables():
    connection = sqlite3.connect(":memory:")
    connection.row_factory = sqlite3.Row
    connection.execute("CREATE TABLE companies (company_id INTEGER PRIMARY KEY)")
    try:
        with pytest.raises(RuntimeError, match="Required companies/industries table"):
            _collect_company_industry_evidence(connection, CATALOG)
    finally:
        connection.close()
