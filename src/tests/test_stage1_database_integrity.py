from datetime import date, datetime

import pytest
from sqlalchemy import create_engine, inspect, text
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import sessionmaker

from src.core.database import Base
from src.migrations import runner as migration_runner
from src.migrations.runner import MigrationRunner, _apply_remove_forecast_output_persistence_final
from src.models.audit import IngestionRun  # noqa: F401
from src.models.entity import Company, Industry
from src.models.fx import FXConversionRule, FXRate  # noqa: F401
from src.models.market import MarketDaily  # noqa: F401
from src.models.normalized import (
    DerivedFinancialFact,
    DerivedFinancialFactInput,
    FinancialMetric,
    MappingDecision,
    MappingRule,
    NormalizedFinancialFact,
    RawFinancialFact,
)
from src.models.normalized_provenance import NormalizedFinancialFactInput
from src.models.period import FinancialPeriod
from src.models.report import Report, ReportVersion
from src.models.share_action import CorporateAction, ShareCountHistory  # noqa: F401
from src.models.forecast import LegacyForecastBase


def test_clean_install_migrations_reach_version_twenty_one_without_forecast_tables():
    engine = create_engine("sqlite:///:memory:")
    runner = MigrationRunner(engine)

    assert runner.upgrade() == 21
    assert runner.upgrade() == 21
    tables = set(inspect(engine).get_table_names())
    assert "normalized_financial_fact_inputs" in tables
    assert not ({"forecast_versions", "forecast_input_refs"} & tables)
    assert "canonical_financial_facts" in tables
    assert "canonical_financial_periods" in tables
    market_cols = {c["name"] for c in inspect(engine).get_columns("market_daily")}
    assert {"jalali_year", "jalali_month", "jalali_day"}.issubset(market_cols)
    fx_cols = {c["name"] for c in inspect(engine).get_columns("fx_rates")}
    assert {"jalali_year", "jalali_month", "jalali_day"}.issubset(fx_cols)

    with engine.connect() as connection:
        versions = connection.execute(text("SELECT version FROM schema_migrations ORDER BY version")).scalars().all()
    assert versions == list(range(1, 22))
    fiscal_calendar_cols = {
        c["name"]
        for c in inspect(engine).get_columns("canonical_company_fiscal_calendars")
    }
    assert "fiscal_year_start_month" in fiscal_calendar_cols


def test_clean_v17_final_migration_preserves_source_sentinels(monkeypatch):
    engine = create_engine("sqlite:///:memory:")
    migrations = tuple(migration_runner._migration_list())
    monkeypatch.setattr(migration_runner, "_migration_list", lambda: migrations[:17])
    runner = MigrationRunner(engine)
    assert runner.upgrade() == 17

    LegacyForecastBase.metadata.create_all(bind=engine, tables=[
        LegacyForecastBase.metadata.tables["forecast_versions"],
        LegacyForecastBase.metadata.tables["forecast_input_refs"],
    ])
    with engine.begin() as connection:
        connection.execute(text(
            "INSERT INTO raw_financial_facts "
            "(company_id, report_version_id, period_id, raw_item_name) "
            "VALUES (1, 1, 1, 'task056-raw-sentinel')"
        ))
        connection.execute(text(
            "INSERT INTO normalized_financial_facts "
            "(company_id, period_id, metric_id, raw_fact_id, value_irr, "
            "source_report_version_id, quality_status) "
            "VALUES (1, 1, 1, 1, 456, 1, 'VALID')"
        ))
        connection.execute(text(
            "INSERT INTO forecast_versions "
            "(company_id, forecast_period_id, forecast_horizon, scenario, "
            "version_number, forecast_timestamp, data_cutoff_datetime, "
            "model_version, forecast_method, data_quality, baseline_method, industry_code) "
            "VALUES (1, 1, '12M', 'BASE', 1, '2026-01-01', '2025-12-31', "
            "'V1', 'test', 'VALID', 'test', 'TEST')"
        ))
        forecast_id = connection.execute(text(
            "SELECT forecast_version_id FROM forecast_versions"
        )).scalar_one()
        connection.execute(text(
            "INSERT INTO forecast_input_refs (forecast_version_id, fact_key) "
            "VALUES (:forecast_id, 'REVENUE')"
        ), {"forecast_id": forecast_id})

    monkeypatch.setattr(migration_runner, "_migration_list", lambda: migrations)
    assert runner.upgrade() == 21
    assert runner.upgrade() == 21
    tables = set(inspect(engine).get_table_names())
    assert not ({"forecast_versions", "forecast_input_refs"} & tables)
    with engine.connect() as connection:
        assert connection.execute(text(
            "SELECT raw_item_name FROM raw_financial_facts WHERE raw_item_name='task056-raw-sentinel'"
        )).scalar_one() == "task056-raw-sentinel"
        assert connection.execute(text(
            "SELECT value_irr FROM normalized_financial_facts WHERE value_irr=456"
        )).scalar_one() == 456


def test_active_metadata_does_not_recreate_forecast_output_tables():
    engine = create_engine("sqlite:///:memory:")
    Base.metadata.create_all(bind=engine)
    tables = set(inspect(engine).get_table_names())
    assert "forecast_versions" not in tables
    assert "forecast_input_refs" not in tables


def test_version_seven_upgrade_removes_only_legacy_forecast_tables_and_rows():
    engine = create_engine("sqlite:///:memory:")
    Base.metadata.create_all(bind=engine)
    LegacyForecastBase.metadata.create_all(bind=engine)
    with engine.begin() as connection:
        connection.execute(text("CREATE TABLE schema_migrations (version INTEGER PRIMARY KEY, name VARCHAR(200) NOT NULL, applied_at DATETIME NOT NULL)"))
        for migration in migration_runner._migration_list():
            if migration.version > 7:
                break
            connection.execute(
                text("INSERT INTO schema_migrations (version, name, applied_at) VALUES (:v, :n, '2024-01-01')"),
                {"v": migration.version, "n": migration.name},
            )
        connection.execute(text("INSERT INTO raw_financial_facts (company_id, report_version_id, period_id, raw_item_name) VALUES (1, 1, 1, 'preserve-me')"))
        connection.execute(text("INSERT INTO normalized_financial_facts (company_id, period_id, metric_id, raw_fact_id, value_irr, source_report_version_id, quality_status) VALUES (1, 1, 1, 1, 123, 1, 'VALID')"))
        connection.execute(text("INSERT INTO reports (company_id, report_type, title, financial_period_id, is_correction) VALUES (1, 'QUARTERLY', 'preserve-report', 1, 0)"))
        connection.execute(text("INSERT INTO report_versions (report_id, version_number, publication_datetime, is_current_version, is_restated) VALUES (1, 1, '2024-01-01', 1, 0)"))
        connection.execute(text("INSERT INTO share_count_history (company_id, effective_date, shares_outstanding, capital, source) VALUES (1, '2024-01-01', 1000, 1000, 'preserve-share')"))
        connection.execute(text("INSERT INTO corporate_actions (company_id, effective_date, action_type, source) VALUES (1, '2024-02-01', 'SPLIT', 'preserve-action')"))
        connection.execute(text("INSERT INTO forecast_versions (company_id, forecast_period_id, forecast_horizon, scenario, version_number, forecast_timestamp, data_cutoff_datetime, model_version, forecast_method, data_quality, baseline_method, industry_code) VALUES (1, 1, '12M', 'BASE', 1, '2024-01-01', '2023-12-31', 'V1', 'test', 'OK', 'test', 'T')"))
        forecast_id = connection.execute(text("SELECT forecast_version_id FROM forecast_versions")).scalar_one()
        connection.execute(text("INSERT INTO forecast_input_refs (forecast_version_id, fact_key) VALUES (:id, 'REV')"), {"id": forecast_id})

    runner = MigrationRunner(engine)
    assert runner.upgrade() == 21
    assert runner.upgrade() == 21
    tables = set(inspect(engine).get_table_names())
    assert not ({"forecast_versions", "forecast_input_refs"} & tables)
    assert "normalized_financial_fact_inputs" in tables
    with engine.connect() as connection:
        assert connection.execute(text("SELECT raw_item_name FROM raw_financial_facts")).scalar_one() == "preserve-me"
        assert connection.execute(text("SELECT value_irr FROM normalized_financial_facts")).scalar_one() == 123
        assert connection.execute(text("SELECT title FROM reports")).scalar_one() == "preserve-report"
        assert connection.execute(text("SELECT version_number FROM report_versions")).scalar_one() == 1
        assert connection.execute(text("SELECT shares_outstanding FROM share_count_history")).scalar_one() == 1000
        assert connection.execute(text("SELECT source FROM corporate_actions")).scalar_one() == "preserve-action"
        versions = connection.execute(text("SELECT version FROM schema_migrations ORDER BY version")).scalars().all()
    assert versions == list(range(1, 22))


def test_legacy_v9_lineage_removes_forecast_tables_at_version_nineteen():
    engine = create_engine("sqlite:///:memory:")
    runner = MigrationRunner(engine)
    assert runner.upgrade() == 21
    with engine.begin() as connection:
        # Use the runner's exact legacy-v9 history names for the shared suffix.
        connection.execute(text(
            "UPDATE schema_migrations SET name='codal_excel_source_metadata' WHERE version=9"
        ))
        for version, name in (
            (10, "canonical_jalali_excel_writer_after_legacy_v9"),
            (11, "market_fx_approval_scope_schema_after_legacy_v9"),
            (12, "canonical_share_history_after_legacy_v9"),
            (13, "valid_jalali_and_derived_input_guards_after_legacy_v9"),
            (14, "company_report_template_catalog_after_legacy_v9"),
            (15, "template_catalog_guard_hardening_after_legacy_v9"),
            (16, "template_catalog_mutation_hardening_after_legacy_v9"),
            (17, "canonical_value_conversion_policy_after_legacy_v9"),
            (18, "shared_bank_template_scope_after_legacy_v9"),
        ):
            connection.execute(text(
                "UPDATE schema_migrations SET name=:name WHERE version=:version"
            ), {"name": name, "version": version})
        # Rewind the recorded suffix to v18 so the legacy-v9 v19 removal
        # migration runs against the legacy forecast tables created below.
        connection.exec_driver_sql("DROP TRIGGER IF EXISTS trg_industry_catalog_seed_history_no_update")
        connection.exec_driver_sql("DROP TRIGGER IF EXISTS trg_industry_catalog_seed_history_no_delete")
        connection.exec_driver_sql("DROP TABLE industry_catalog_seed_history")
        connection.execute(text("DELETE FROM schema_migrations WHERE version IN (19,20,21)"))
    LegacyForecastBase.metadata.create_all(bind=engine)
    with engine.begin() as connection:
        connection.execute(text(
            "INSERT INTO raw_financial_facts "
            "(company_id, report_version_id, period_id, raw_item_name) "
            "VALUES (1, 1, 1, 'task056-legacy-raw-sentinel')"
        ))
        connection.execute(text(
            "INSERT INTO normalized_financial_facts "
            "(company_id, period_id, metric_id, raw_fact_id, value_irr, "
            "source_report_version_id, quality_status) "
            "VALUES (1, 1, 1, 1, 789, 1, 'VALID')"
        ))
    assert runner.upgrade() == 22
    assert runner.upgrade() == 22
    assert not ({"forecast_versions", "forecast_input_refs"} & set(inspect(engine).get_table_names()))
    with engine.connect() as connection:
        assert connection.execute(text(
            "SELECT version FROM schema_migrations ORDER BY version"
        )).scalars().all() == list(range(1, 23))
        assert connection.execute(text(
            "SELECT name FROM schema_migrations WHERE version=19"
        )).scalar_one() == "forecast_output_persistence_removed_final_after_legacy_v9"
        assert connection.execute(text(
            "SELECT raw_item_name FROM raw_financial_facts "
            "WHERE raw_item_name='task056-legacy-raw-sentinel'"
        )).scalar_one() == "task056-legacy-raw-sentinel"
        assert connection.execute(text(
            "SELECT value_irr FROM normalized_financial_facts WHERE value_irr=789"
        )).scalar_one() == 789


def test_final_forecast_removal_is_noop_when_target_tables_are_absent():
    engine = create_engine("sqlite:///:memory:")
    _apply_remove_forecast_output_persistence_final(engine)
    _apply_remove_forecast_output_persistence_final(engine)
    assert not ({"forecast_versions", "forecast_input_refs"} & set(inspect(engine).get_table_names()))


def test_final_forecast_removal_preserves_unrelated_source_data():
    engine = create_engine("sqlite:///:memory:")
    LegacyForecastBase.metadata.create_all(bind=engine, tables=[
        LegacyForecastBase.metadata.tables["forecast_versions"],
        LegacyForecastBase.metadata.tables["forecast_input_refs"],
    ])
    with engine.begin() as connection:
        connection.execute(text("CREATE TABLE preserved_source (id INTEGER PRIMARY KEY, value TEXT NOT NULL)"))
        connection.execute(text("INSERT INTO preserved_source (id, value) VALUES (1, 'keep-me')"))

    _apply_remove_forecast_output_persistence_final(engine)
    with engine.connect() as connection:
        assert connection.execute(text("SELECT value FROM preserved_source WHERE id=1")).scalar_one() == "keep-me"
    assert "preserved_source" in set(inspect(engine).get_table_names())
    assert not ({"forecast_versions", "forecast_input_refs"} & set(inspect(engine).get_table_names()))


@pytest.mark.parametrize("dependency_ddl,expected_error", [
    (
        "CREATE TABLE external_forecast_ref (id INTEGER PRIMARY KEY, forecast_id INTEGER "
        "REFERENCES forecast_versions(forecast_version_id))",
        "FORECAST_OUTPUT_DROP_EXTERNAL_FOREIGN_KEY",
    ),
    (
        "CREATE VIEW external_forecast_view AS SELECT forecast_version_id FROM forecast_versions",
        "FORECAST_OUTPUT_DROP_EXTERNAL_VIEW",
    ),
    (
        "CREATE TRIGGER external_forecast_trigger AFTER INSERT ON external_trigger_host "
        "BEGIN SELECT forecast_version_id FROM forecast_versions LIMIT 1; END",
        "FORECAST_OUTPUT_DROP_EXTERNAL_TRIGGER",
    ),
    (
        "CREATE TRIGGER external_forecast_insert_trigger AFTER INSERT ON external_trigger_host "
        "BEGIN INSERT INTO forecast_versions (company_id, forecast_period_id, forecast_horizon, scenario, version_number, forecast_timestamp, data_cutoff_datetime, model_version, forecast_method, data_quality, baseline_method, industry_code) VALUES (1, 1, '12M', 'BASE', 1, '2026-01-01', '2025-12-31', 'V1', 'test', 'VALID', 'test', 'TEST'); END",
        "FORECAST_OUTPUT_DROP_EXTERNAL_TRIGGER",
    ),
    (
        "CREATE TRIGGER external_forecast_input_insert_trigger AFTER INSERT ON external_trigger_host "
        "BEGIN INSERT INTO forecast_input_refs (forecast_version_id, fact_key) VALUES (1, 'REVENUE'); END",
        "FORECAST_OUTPUT_DROP_EXTERNAL_TRIGGER",
    ),
    (
        "CREATE TRIGGER external_forecast_update_trigger AFTER INSERT ON external_trigger_host "
        "BEGIN UPDATE forecast_versions SET forecast_version_id=forecast_version_id; END",
        "FORECAST_OUTPUT_DROP_EXTERNAL_TRIGGER",
    ),
    (
        "CREATE TRIGGER external_forecast_delete_trigger AFTER INSERT ON external_trigger_host "
        "BEGIN DELETE FROM forecast_input_refs; END",
        "FORECAST_OUTPUT_DROP_EXTERNAL_TRIGGER",
    ),
])
def test_final_forecast_removal_fails_closed_on_external_dependencies(dependency_ddl, expected_error):
    engine = create_engine("sqlite:///:memory:")
    LegacyForecastBase.metadata.create_all(bind=engine, tables=[
        LegacyForecastBase.metadata.tables["forecast_versions"],
        LegacyForecastBase.metadata.tables["forecast_input_refs"],
    ])
    with engine.begin() as connection:
        connection.execute(text("CREATE TABLE external_trigger_host (id INTEGER PRIMARY KEY)"))
        connection.execute(text("INSERT INTO external_trigger_host (id) VALUES (1)"))
        connection.execute(text(dependency_ddl))
    with pytest.raises(RuntimeError, match=expected_error):
        _apply_remove_forecast_output_persistence_final(engine)
    assert {"forecast_versions", "forecast_input_refs"}.issubset(set(inspect(engine).get_table_names()))
    with engine.connect() as connection:
        assert connection.execute(
            text("SELECT COUNT(*) FROM external_trigger_host WHERE id=1")
        ).scalar_one() == 1


def test_current_report_version_unique_index_is_present_on_bootstrap():
    engine = create_engine("sqlite:///:memory:")
    Base.metadata.create_all(bind=engine)
    indexes = inspect(engine).get_indexes("report_versions")
    assert any(index["name"] == "uq_report_current_version" and index["unique"] for index in indexes)


def test_current_report_version_constraint_rejects_two_current_versions():
    engine = create_engine("sqlite:///:memory:")
    Base.metadata.create_all(bind=engine)
    Session = sessionmaker(bind=engine)
    session = Session()

    industry = Industry(industry_code="TEST", industry_name="Test")
    session.add(industry)
    session.flush()
    company = Company(ticker="T", company_name="Test", industry_id=industry.industry_id)
    session.add(company)
    session.flush()
    period = FinancialPeriod(
        company_id=company.company_id,
        period_type="QUARTER",
        start_date=date(2024, 1, 1),
        end_date=date(2024, 3, 31),
        fiscal_year=1403,
        fiscal_quarter=1,
        months_length=3,
        is_ytd=False,
    )
    session.add(period)
    session.flush()
    report = Report(
        company_id=company.company_id,
        report_type="QUARTERLY",
        title="Test",
        financial_period_id=period.period_id,
    )
    session.add(report)
    session.flush()

    session.add_all(
        [
            ReportVersion(
                report_id=report.report_id,
                version_number=1,
                publication_datetime=datetime(2024, 4, 15),
                is_current_version=True,
            ),
            ReportVersion(
                report_id=report.report_id,
                version_number=2,
                publication_datetime=datetime(2024, 5, 15),
                is_current_version=True,
            ),
        ]
    )

    with pytest.raises(IntegrityError):
        session.commit()

    session.rollback()
    session.close()
