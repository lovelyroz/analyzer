# Stage 1 — Data Foundation & Data Model tests
from datetime import date, datetime, timezone
from decimal import Decimal

import pytest
from sqlalchemy import create_engine, event, inspect, text
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import sessionmaker

from src.core.database import Base
from src.core.point_in_time import select_report_version
from src.ingestion.service import RawLineInput, ingest_codal_report
from src.models.audit import IngestionRun
from src.models.entity import Company, Industry
from src.models.fx import FXConversionRule, FXRate
from src.models.market import MarketDaily
from src.models.normalized import (
    FinancialMetric,
    DerivedFinancialFact,
    DerivedFinancialFactInput,
    MappingDecision,
    MappingRule,
    NormalizedFinancialFact,
    RawFinancialFact,
)
from src.models.period import FinancialPeriod
from src.models.report import Report, ReportVersion
from src.models.share_action import CorporateAction, ShareCountHistory
from src.models.canonical import (
    CanonicalApproval, CanonicalCompanyFiscalCalendar, CanonicalIdentityBinding,
)
from src.models.canonical_share import CanonicalShareObservation, CompanySoftwareLifecycle
from src.migrations.runner import MigrationRunner


@pytest.fixture(scope="function")
def db_session():
    # Each test must use a disposable in-memory database. Importing the
    # application's global engine here would target ./tehran_stock.db, and
    # drop_all() would erase the user's real application tables after a test.
    test_engine = create_engine("sqlite:///:memory:")

    @event.listens_for(test_engine, "connect")
    def _enable_test_foreign_keys(dbapi_connection, connection_record):
        cursor = dbapi_connection.cursor()
        cursor.execute("PRAGMA foreign_keys=ON")
        cursor.close()

    Base.metadata.create_all(bind=test_engine)
    session_factory = sessionmaker(bind=test_engine)
    session = session_factory()
    try:
        yield session
    finally:
        session.close()
        test_engine.dispose()


def seed_company(session):
    industry = Industry(industry_code="BANK", industry_name="Bank")
    session.add(industry)
    session.flush()
    company = Company(
        ticker="TEST",
        company_name="Test Company",
        industry_id=industry.industry_id,
        codal_symbol="TEST",
    )
    session.add(company)
    session.flush()
    company_approval = CanonicalApproval(
        approval_ref="test-company-approval", approval_kind="company",
        external_identity="TEST", scope_json='{"industry_code":"BANK"}',
        is_active=True,
    )
    fiscal_approval = CanonicalApproval(
        approval_ref="test-fiscal-approval", approval_kind="fiscal_year_start_month",
        external_identity="TEST:1", scope_json='{"company_id":"TEST","industry_code":"BANK"}',
        is_active=True,
    )
    session.add_all([company_approval, fiscal_approval])
    session.flush()
    session.add_all([
        CanonicalIdentityBinding(
            identity_kind="company", external_identity="TEST",
            internal_id=company.company_id, approval_ref="test-company-approval",
            is_active=True,
        ),
        CanonicalCompanyFiscalCalendar(
            company_id=company.company_id, fiscal_year_start_month=1,
            source_identity="TEST", approval_ref="test-fiscal-approval",
        ),
    ])
    session.add(CompanySoftwareLifecycle(
        company_id=company.company_id,
        software_use_start_jalali_year=1403,
        software_use_start_jalali_month=1,
        software_use_start_jalali_day=1,
    ))
    session.flush()
    session.add(CanonicalShareObservation(
        company_id=company.company_id, shares_outstanding=1_000_000,
        effective_jalali_year=1403, effective_jalali_month=1,
        effective_jalali_day=1, recorded_by="test-fixture",
        change_reason="initial test baseline",
    ))
    session.flush()
    return company, industry


def seed_period(session, company_id, period_type="QUARTER"):
    period = FinancialPeriod(
        company_id=company_id,
        period_type=period_type,
        start_date=date(2024, 1, 1),
        end_date=date(2024, 3, 31),
        fiscal_year=1403,
        fiscal_quarter=1,
        months_length=3,
        is_ytd=False,
    )
    session.add(period)
    session.flush()
    return period


def test_all_stage1_tables_create(db_session):
    expected = {
        "companies", "industries", "financial_periods", "reports", "report_versions",
        "raw_financial_facts", "financial_metrics", "mapping_rules", "mapping_decisions",
        "normalized_financial_facts", "normalized_financial_fact_inputs",
        "derived_financial_facts", "derived_financial_fact_inputs",
        "fx_rates", "fx_conversion_rules", "market_daily", "share_count_history",
        "corporate_actions", "ingestion_runs",
    }
    assert expected.issubset(set(Base.metadata.tables))


def test_null_value_preservation_and_raw_provenance(db_session):
    company, _ = seed_company(db_session)
    period = seed_period(db_session, company.company_id)
    report = Report(company_id=company.company_id, report_type="QUARTERLY", title="Test report", financial_period_id=period.period_id)
    db_session.add(report)
    db_session.flush()
    version = ReportVersion(report_id=report.report_id, version_number=1, publication_datetime=datetime(2024, 4, 15, 10, 0))
    db_session.add(version)
    db_session.flush()
    raw = RawFinancialFact(
        company_id=company.company_id, report_version_id=version.report_version_id, period_id=period.period_id,
        raw_item_name="اقلام متفرقه", raw_item_code="X01", value=None, unit="IRR", currency="IRR",
        source_section="Income Statement", source_row=12, source_column="D",
    )
    db_session.add(raw)
    db_session.commit()
    saved = db_session.get(RawFinancialFact, raw.raw_fact_id)
    assert saved.value is None
    assert saved.raw_item_code == "X01"
    assert saved.source_section == "Income Statement"
    assert saved.source_row == 12
    assert saved.source_column == "D"


def test_financial_period_fk_and_type_constraints(db_session):
    company, _ = seed_company(db_session)
    period = seed_period(db_session, company.company_id, "TTM")
    assert period.period_type == "TTM"
    invalid_type = FinancialPeriod(company_id=company.company_id, period_type="INVALID", start_date=date(2024, 1, 1), end_date=date(2024, 3, 31), fiscal_year=1403, months_length=3)
    db_session.add(invalid_type)
    with pytest.raises(IntegrityError):
        db_session.commit()
    db_session.rollback()
    invalid_company = FinancialPeriod(company_id=999999, period_type="MONTH", start_date=date(2024, 1, 1), end_date=date(2024, 1, 31), fiscal_year=1403, months_length=1)
    db_session.add(invalid_company)
    with pytest.raises(IntegrityError):
        db_session.commit()


def test_report_version_uniqueness_and_restatement_chain(db_session):
    company, _ = seed_company(db_session)
    period = seed_period(db_session, company.company_id)
    report = Report(company_id=company.company_id, report_type="QUARTERLY", title="Test report", financial_period_id=period.period_id)
    db_session.add(report)
    db_session.flush()
    v1 = ReportVersion(report_id=report.report_id, version_number=1, publication_datetime=datetime(2024, 4, 15), is_current_version=False)
    db_session.add(v1)
    db_session.flush()
    v2 = ReportVersion(report_id=report.report_id, version_number=2, publication_datetime=datetime(2024, 5, 20), is_current_version=True, is_restated=True, supersedes_version_id=v1.report_version_id)
    db_session.add(v2)
    db_session.commit()
    assert v2.supersedes_version_id == v1.report_version_id
    duplicate = ReportVersion(report_id=report.report_id, version_number=2, publication_datetime=datetime(2024, 6, 1))
    db_session.add(duplicate)
    with pytest.raises(IntegrityError):
        db_session.commit()


def test_point_in_time_selector_never_uses_future_version(db_session):
    company, _ = seed_company(db_session)
    period = seed_period(db_session, company.company_id)
    report = Report(company_id=company.company_id, report_type="QUARTERLY", title="PIT report", financial_period_id=period.period_id)
    db_session.add(report)
    db_session.flush()
    v1 = ReportVersion(report_id=report.report_id, version_number=1, publication_datetime=datetime(2024, 4, 15), is_current_version=False)
    v2 = ReportVersion(report_id=report.report_id, version_number=2, publication_datetime=datetime(2024, 5, 20), is_current_version=True, is_restated=True, supersedes_version_id=1)
    db_session.add_all([v1, v2])
    db_session.commit()
    before_v2 = select_report_version(db_session, report.report_id, datetime(2024, 5, 1))
    with pytest.raises(ValueError, match="REPORT_VERSION_AUDIT_STATUS_UNKNOWN"):
        select_report_version(db_session, report.report_id, datetime(2024, 6, 1))
    before_first = select_report_version(db_session, report.report_id, datetime(2024, 4, 1))
    assert before_v2.version_number == 1
    assert before_first is None


def test_fx_free_and_operational_are_distinct(db_session):
    today = date(2024, 4, 1)
    db_session.add_all([
        FXRate(rate_date=today, currency_from="USD", currency_to="IRR", rate=600000, rate_type="FREE_MARKET", source="TEST"),
        FXRate(rate_date=today, currency_from="USD", currency_to="IRR", rate=420000, rate_type="OPERATIONAL", source="TEST"),
    ])
    db_session.commit()
    assert db_session.query(FXRate).count() == 2


def test_fx_conversion_rule_contracts(db_session):
    rules = [
        FXConversionRule(metric_type="FLOW", conversion_method="PERIOD_AVG", rate_type="OPERATIONAL", description="Flow uses period average operational FX"),
        FXConversionRule(metric_type="STOCK", conversion_method="PERIOD_END", rate_type="OPERATIONAL", description="Stock uses period-end operational FX"),
        FXConversionRule(metric_type="MARKET_VALUE", conversion_method="SAME_DATE", rate_type="FREE_MARKET", description="Market value uses same-date free-market FX"),
    ]
    db_session.add_all(rules)
    db_session.commit()
    saved = db_session.query(FXConversionRule).order_by(FXConversionRule.rule_id).all()
    assert [(r.metric_type, r.conversion_method, r.rate_type) for r in saved] == [
        ("FLOW", "PERIOD_AVG", "OPERATIONAL"),
        ("STOCK", "PERIOD_END", "OPERATIONAL"),
        ("MARKET_VALUE", "SAME_DATE", "FREE_MARKET"),
    ]


def test_quality_status_and_eps_metadata(db_session):
    company, _ = seed_company(db_session)
    period = seed_period(db_session, company.company_id)
    metric = FinancialMetric(metric_code="EPS", metric_name="Earnings per Share", category="PROFITABILITY", value_type="PER_SHARE_IRR", flow_or_stock="FLOW")
    db_session.add(metric)
    db_session.flush()
    report = Report(company_id=company.company_id, report_type="QUARTERLY", title="EPS source", financial_period_id=period.period_id)
    db_session.add(report)
    db_session.flush()
    version = ReportVersion(report_id=report.report_id, version_number=1, publication_datetime=datetime(2024, 4, 15))
    db_session.add(version)
    db_session.flush()
    fact = NormalizedFinancialFact(company_id=company.company_id, period_id=period.period_id, metric_id=metric.metric_id, value_irr=1000, source_report_version_id=version.report_version_id, quality_status="VALID")
    db_session.add(fact)
    db_session.commit()
    saved = db_session.get(NormalizedFinancialFact, fact.fact_id)
    assert saved.source_report_version_id == version.report_version_id
    assert saved.quality_status == "VALID"
    assert metric.value_type == "PER_SHARE_IRR"

    bad = NormalizedFinancialFact(company_id=company.company_id, period_id=period.period_id, metric_id=metric.metric_id, source_report_version_id=version.report_version_id, quality_status="BAD_STATUS")
    db_session.add(bad)
    with pytest.raises(IntegrityError):
        db_session.commit()


def test_market_daily_allows_missing_adjusted_close_and_keeps_source(db_session):
    company, _ = seed_company(db_session)
    row = MarketDaily(company_id=company.company_id, trade_date=date(2024, 4, 1), close_price=1000, adjusted_close=None, source="TEST_OHLC")
    db_session.add(row)
    db_session.commit()
    saved = db_session.query(MarketDaily).one()
    assert saved.adjusted_close is None
    assert saved.source == "TEST_OHLC"


def test_share_history_and_corporate_action_fields(db_session):
    company, _ = seed_company(db_session)
    shares = ShareCountHistory(company_id=company.company_id, effective_date=date(2024, 4, 1), shares_outstanding=1_000_000, capital=10_000_000_000, source="TEST")
    action = CorporateAction(company_id=company.company_id, announcement_date=date(2024, 3, 20), effective_date=date(2024, 4, 1), action_type="CAPITAL_INCREASE", old_share_count=1_000_000, new_share_count=1_500_000, ratio=0.5, source="TEST")
    db_session.add_all([shares, action])
    db_session.commit()
    assert action.new_share_count == 1_500_000
    assert action.ratio == 0.5


def test_ingestion_run_contract(db_session):
    run = IngestionRun(source="CODAL", status="COMPLETED", records_found=10, records_inserted=9, records_updated=1, records_failed=0, finished_at=datetime.now(timezone.utc).replace(tzinfo=None))
    db_session.add(run)
    db_session.commit()
    saved = db_session.get(IngestionRun, run.ingestion_id)
    assert saved.source == "CODAL"
    assert saved.records_found == 10
    assert saved.records_inserted == 9
    assert saved.started_at.tzinfo is None
    assert saved.finished_at.tzinfo is None


def test_codal_ingestion_timestamps_are_frozen_naive_utc(db_session, monkeypatch):
    import src.ingestion.service as ingestion_service

    company, _ = seed_company(db_session)
    period = seed_period(db_session, company.company_id)
    frozen = datetime(2024, 5, 6, 7, 8, 9)

    class FrozenUtcClock:
        @staticmethod
        def now(tz):
            assert tz is timezone.utc
            return frozen.replace(tzinfo=tz)

    monkeypatch.setattr(ingestion_service, "datetime", FrozenUtcClock)
    ingest_codal_report(
        db_session,
        company_id=company.company_id,
        period_id=period.period_id,
        report_type="QUARTERLY",
        title="Frozen clock ingestion regression",
        publication_datetime=datetime(2024, 4, 15, 10, 0),
        codal_tracking_id="CODAL-FROZEN-CLOCK",
        raw_lines=[],
    )

    run = db_session.query(IngestionRun).one()
    assert run.finished_at == frozen
    assert run.started_at.tzinfo is None
    assert run.finished_at.tzinfo is None




def test_codal_report_ingestion_rejects_company_without_pre_registration_baseline(db_session):
    industry = Industry(industry_code="INSUFFICIENT", industry_name="Incomplete")
    db_session.add(industry)
    db_session.flush()
    incomplete = Company(
        ticker="INCOMPLETE", company_name="Incomplete Company",
        industry_id=industry.industry_id, codal_symbol="INCOMPLETE",
    )
    db_session.add(incomplete)
    db_session.flush()
    period = seed_period(db_session, incomplete.company_id)

    with pytest.raises(ValueError, match="COMPANY_PRE_REGISTRATION_INCOMPLETE"):
        ingest_codal_report(
            db_session,
            company_id=incomplete.company_id,
            period_id=period.period_id,
            report_type="QUARTERLY",
            title="Must be blocked",
            publication_datetime=datetime(2024, 4, 15, 10, 0),
            codal_tracking_id="CODAL-INCOMPLETE-COMPANY",
            raw_lines=[],
        )
    assert db_session.query(ReportVersion).count() == 0


def test_migration_runner_upgrades_empty_database_and_is_idempotent():
    migration_engine = create_engine("sqlite:///:memory:")
    runner = MigrationRunner(migration_engine)
    assert runner.current_version() == 0
    assert runner.upgrade() == 29
    assert runner.current_version() == 29
    tables = set(inspect(migration_engine).get_table_names())
    assert {"schema_migrations", "mapping_rules", "derived_financial_facts", "normalized_financial_fact_inputs"}.issubset(tables)
    assert runner.upgrade() == 29
    with migration_engine.connect() as connection:
        migration_rows = connection.execute(text("SELECT COUNT(*) FROM schema_migrations")).scalar_one()
        versions = connection.execute(text("SELECT version FROM schema_migrations ORDER BY version")).scalars().all()
    assert migration_rows == 29
    assert versions == list(range(1, 30))


def test_migration_runner_fails_closed_when_legacy_schema_lacks_migration10_prerequisites():
    migration_engine = create_engine("sqlite:///:memory:")
    with migration_engine.begin() as connection:
        connection.execute(text("CREATE TABLE financial_metrics (metric_id INTEGER PRIMARY KEY, metric_code VARCHAR(100) NOT NULL, metric_name VARCHAR(200) NOT NULL, category VARCHAR(50) NOT NULL, value_type VARCHAR(30) NOT NULL, flow_or_stock VARCHAR(10) NOT NULL)"))
        connection.execute(text("CREATE TABLE normalized_financial_facts (fact_id INTEGER PRIMARY KEY, company_id INTEGER NOT NULL, period_id INTEGER NOT NULL, metric_id INTEGER NOT NULL, value_irr NUMERIC, source_report_version_id INTEGER NOT NULL, normalization_rule_id INTEGER, quality_status VARCHAR(20) NOT NULL)"))
        connection.execute(text("CREATE TABLE report_versions (report_version_id INTEGER PRIMARY KEY, report_id INTEGER NOT NULL, version_number INTEGER NOT NULL, publication_datetime DATETIME NOT NULL, is_current_version BOOLEAN NOT NULL DEFAULT 1, is_restated BOOLEAN NOT NULL DEFAULT 0, supersedes_version_id INTEGER, created_at DATETIME)"))
    runner = MigrationRunner(migration_engine)
    with pytest.raises(RuntimeError, match="requires the completed v9 canonical/Market/FX schema"):
        runner.upgrade()
    columns = {column["name"] for column in inspect(migration_engine).get_columns("financial_metrics")}
    normalized_columns = {column["name"] for column in inspect(migration_engine).get_columns("normalized_financial_facts")}
    assert {"statement_type", "parent_metric_id", "sign_convention", "is_derived"}.issubset(columns)
    assert {"raw_fact_id", "mapping_decision_id"}.issubset(normalized_columns)
    assert "normalized_financial_fact_inputs" in inspect(migration_engine).get_table_names()
    assert any(index["name"] == "uq_report_current_version" and index["unique"] for index in inspect(migration_engine).get_indexes("report_versions"))
    assert "canonical_approvals" in inspect(migration_engine).get_table_names()
    assert "market_daily" not in inspect(migration_engine).get_table_names()
    with migration_engine.connect() as connection:
        versions = connection.execute(text("SELECT version FROM schema_migrations ORDER BY version")).scalars().all()
    assert versions == list(range(1, 10))
