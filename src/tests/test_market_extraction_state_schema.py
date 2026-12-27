from sqlalchemy import create_engine, inspect, text

from src.migrations.runner import _apply_market_industry_extraction_state_connection


def test_market_extraction_state_migration_creates_expected_tables_and_foreign_keys():
    engine = create_engine("sqlite:///:memory:")
    with engine.begin() as connection:
        connection.exec_driver_sql(
            "CREATE TABLE industries (industry_id INTEGER PRIMARY KEY, industry_code TEXT UNIQUE NOT NULL)"
        )
        connection.exec_driver_sql(
            "CREATE TABLE companies (company_id INTEGER PRIMARY KEY, industry_id INTEGER NOT NULL "
            "REFERENCES industries(industry_id))"
        )
        connection.exec_driver_sql(
            "CREATE TABLE market_daily (market_data_id INTEGER PRIMARY KEY, company_id INTEGER NOT NULL)"
        )
        _apply_market_industry_extraction_state_connection(connection)

        tables = set(inspect(connection).get_table_names())
        expected = {
            "market_industry_extraction_state",
            "market_symbol_extraction_state",
            "market_extraction_runs",
            "market_extraction_symbol_results",
            "market_extraction_review_items",
        }
        assert expected.issubset(tables)

        columns = {
            column["name"]
            for column in inspect(connection).get_columns("market_extraction_runs")
        }
        assert {"extraction_status", "persistence_status", "industry_id", "industry_watermark_advanced"}.issubset(columns)
        symbol_result_columns = {
            column["name"]
            for column in inspect(connection).get_columns("market_extraction_symbol_results")
        }
        assert "zero_trade_observations_json" in symbol_result_columns

        fk_errors = connection.exec_driver_sql("PRAGMA foreign_key_check").all()
        assert fk_errors == []

    engine.dispose()


def test_market_extraction_review_items_reject_unknown_status():
    engine = create_engine("sqlite:///:memory:")
    with engine.begin() as connection:
        connection.exec_driver_sql(
            "CREATE TABLE industries (industry_id INTEGER PRIMARY KEY, industry_code TEXT UNIQUE NOT NULL)"
        )
        connection.exec_driver_sql(
            "CREATE TABLE companies (company_id INTEGER PRIMARY KEY, industry_id INTEGER NOT NULL "
            "REFERENCES industries(industry_id))"
        )
        connection.exec_driver_sql(
            "CREATE TABLE market_daily (market_data_id INTEGER PRIMARY KEY, company_id INTEGER NOT NULL)"
        )
        _apply_market_industry_extraction_state_connection(connection)
        connection.exec_driver_sql("INSERT INTO industries(industry_id,industry_code) VALUES (1,'TEST')")
        connection.exec_driver_sql("INSERT INTO companies(company_id,industry_id) VALUES (1,1)")
        try:
            connection.exec_driver_sql(
                "INSERT INTO market_extraction_review_items "
                "(industry_id,company_id,start_year,start_month,start_day,end_year,end_month,end_day,"
                "classification,reason,status,first_seen_at,last_seen_at) "
                "VALUES (1,1,1405,1,1,1405,1,2,'AMBIGUOUS','test','IGNORED',"
                "CURRENT_TIMESTAMP,CURRENT_TIMESTAMP)"
            )
        except Exception as exc:
            assert "chk_market_extraction_review_status" in str(exc) or "CHECK constraint failed" in str(exc)
        else:
            raise AssertionError("invalid review status was accepted")

    engine.dispose()
