"""CODAL shared persistence contracts using already parsed source rows."""

import ast
from datetime import date, datetime, timedelta
from pathlib import Path
from decimal import Decimal
from types import SimpleNamespace

import pytest
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker

from src.core.database import Base
from src.core.point_in_time import (
    choose_legacy_report_version, select_report_version,
)
from src.ingestion.service import RawLineInput, ingest_codal_report
from src.ingestion import ingest_codal_report_with_session_factory
from src.companies.service import register_company
from src.migrations.runner import MigrationRunner
from src.models.audit import IngestionRun
from src.models.entity import Company, Industry
from src.models.normalized import RawFinancialFact
from src.models.period import FinancialPeriod
from src.models.report import Report, ReportVersion


def _register_test_company(session, *, ticker: str, company_name: str, codal_symbol: str):
    industry = session.query(Industry).filter_by(industry_code="BANK").one()
    return register_company(
        session,
        ticker=ticker,
        company_name=company_name,
        industry_id=industry.industry_id,
        codal_symbol=codal_symbol,
        fiscal_year_start_month=1,
        initial_shares_outstanding=1000,
        initial_share_effective_jalali_date=(1404, 1, 1),
        software_use_start_jalali_date=(1404, 1, 1),
        recorded_by="test-fixture",
    )


@pytest.fixture
def session():
    engine = create_engine("sqlite:///:memory:")
    Base.metadata.create_all(engine)
    MigrationRunner(engine).upgrade()
    session = sessionmaker(bind=engine)()
    industry = Industry(industry_code="BANK", industry_name="Bank")
    session.add(industry)
    session.flush()
    company = _register_test_company(
        session, ticker="TEST", company_name="Test Co", codal_symbol="TEST",
    )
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
    session.commit()
    session.test_company_id = company.company_id
    session.test_period_id = period.period_id
    yield session
    session.close()
    engine.dispose()


def _ingest(session, *, published, lines, tracking="CODAL-CONTRACT-1", company_id=None, period_id=None,
            title="Quarterly report", source_url="https://example.test/report/123"):
    return ingest_codal_report(
        session,
        company_id=company_id or session.test_company_id,
        period_id=period_id or session.test_period_id,
        report_type="QUARTERLY",
        title=title,
        publication_datetime=published,
        codal_tracking_id=tracking,
        source_url=source_url,
        raw_lines=lines,
    )


def test_codal_ingestion_refuses_pending_caller_changes(session):
    unrelated = Industry(industry_code="OTHER", industry_name="Unrelated")
    session.add(unrelated)

    with pytest.raises(ValueError, match="CODAL_SESSION_HAS_PENDING_CALLER_CHANGES"):
        _ingest(
            session,
            published=datetime(2024, 4, 15, 10),
            lines=[RawLineInput(item_name="revenue", value=Decimal("125.50"))],
        )

    assert unrelated in session.new
    assert not any(isinstance(item, IngestionRun) for item in session.new)


def test_raw_persistence_preserves_null_zero_digits_and_provenance(session):
    result = _ingest(
        session,
        published=datetime(2024, 4, 15, 10),
        lines=[
            RawLineInput(item_name="مبلغ ۱۲۳", value=None, item_code="کد ۴۵", unit="واحد ۶", currency="ریال ۷", source_section="بخش ۸", source_row=9, source_column="ستون ۱۰"),
            RawLineInput(item_name="صفر", value=Decimal("0"), source_column="۲"),
        ],
    )
    report = session.get(Report, result.report_id)
    version = session.get(ReportVersion, result.report_version_id)
    facts = session.query(RawFinancialFact).filter_by(report_version_id=version.report_version_id).order_by(RawFinancialFact.raw_fact_id).all()
    run = session.get(IngestionRun, result.ingestion_id)

    assert report.source_url == "https://example.test/report/123"
    assert version.version_number == 1 and version.is_current_version is True
    assert facts[0].raw_item_name == "مبلغ 123"
    assert facts[0].raw_item_code == "کد 45"
    assert facts[0].unit == "واحد 6" and facts[0].currency == "ریال 7"
    assert facts[0].source_section == "بخش 8" and facts[0].source_row == 9
    assert facts[0].source_column == "ستون 10" and facts[0].value is None
    assert facts[1].value == Decimal("0")
    assert run.source == "CODAL" and run.status == "COMPLETED"
    assert run.records_inserted == 2 and result.raw_fact_count == 2


def test_same_tracking_id_and_publication_replays_existing_version(session):
    published = datetime(2024, 4, 15, 10)
    lines = [RawLineInput(item_name="revenue", value=Decimal("125.50"))]
    first = _ingest(session, published=published, lines=lines)
    replay = _ingest(session, published=published, lines=lines)

    assert first.report_id == replay.report_id
    assert first.report_version_id == replay.report_version_id
    assert session.query(Report).count() == 1
    assert session.query(ReportVersion).count() == 1
    assert session.query(RawFinancialFact).count() == 1
    runs = session.query(IngestionRun).order_by(IngestionRun.ingestion_id).all()
    assert [run.status for run in runs] == ["COMPLETED", "COMPLETED"]
    assert runs[1].records_updated == 0 and runs[1].records_inserted == 0
    assert replay.records_duplicated == 1


def test_same_publication_with_changed_payload_is_rejected_as_conflicting_replay(session):
    published = datetime(2024, 4, 15, 10)
    first = _ingest(
        session, published=published,
        lines=[RawLineInput(item_name="revenue", value=Decimal("125.50"))],
    )

    with pytest.raises(ValueError, match="CODAL_REPLAY_CONFLICT"):
        _ingest(
            session, published=published,
            lines=[RawLineInput(item_name="revenue", value=Decimal("999.00"))],
        )

    assert session.query(Report).count() == 1
    assert session.query(ReportVersion).count() == 1
    stored = session.query(RawFinancialFact).one()
    assert stored.report_version_id == first.report_version_id
    assert stored.value == Decimal("125.50")
    assert session.query(IngestionRun).filter_by(status="FAILED").count() == 1


@pytest.mark.parametrize("changed_metadata", [
    {"title": "Corrected title"},
    {"source_url": "https://example.test/report/other"},
])
def test_same_publication_with_changed_report_metadata_is_rejected(session, changed_metadata):
    published = datetime(2024, 4, 15, 10)
    first = _ingest(
        session, published=published,
        lines=[RawLineInput(item_name="revenue", value=Decimal("125.50"))],
    )

    with pytest.raises(ValueError, match="CODAL_REPLAY_CONFLICT"):
        _ingest(
            session, published=published,
            lines=[RawLineInput(item_name="revenue", value=Decimal("125.50"))],
            **changed_metadata,
        )

    assert session.query(Report).count() == 1
    assert session.query(ReportVersion).count() == 1
    stored = session.query(RawFinancialFact).one()
    assert stored.report_version_id == first.report_version_id
    assert stored.value == Decimal("125.50")
    assert session.query(IngestionRun).filter_by(status="FAILED").count() == 1


@pytest.mark.parametrize("changed_metadata", [
    {"title": "Corrected title"},
    {"source_url": "https://example.test/report/other"},
])
def test_later_publication_with_unversioned_report_metadata_change_is_rejected(
        session, changed_metadata):
    first = _ingest(
        session, published=datetime(2024, 4, 15, 10),
        lines=[RawLineInput(item_name="revenue", value=Decimal("125.50"))],
    )

    with pytest.raises(ValueError, match="CODAL_TRACKING_ID_CONFLICT"):
        _ingest(
            session, published=datetime(2024, 5, 15, 10),
            lines=[RawLineInput(item_name="revenue", value=Decimal("126.00"))],
            **changed_metadata,
        )

    report = session.get(Report, first.report_id)
    versions = session.query(ReportVersion).filter_by(report_id=first.report_id).all()
    facts = session.query(RawFinancialFact).all()
    assert report.title == "Quarterly report"
    assert report.source_url == "https://example.test/report/123"
    assert len(versions) == 1 and versions[0].report_version_id == first.report_version_id
    assert len(facts) == 1 and facts[0].value == Decimal("125.50")
    assert session.query(IngestionRun).filter_by(status="FAILED").count() == 1


def test_older_late_arrival_is_rejected_without_changing_current_version(session):
    latest = _ingest(
        session, published=datetime(2024, 5, 15, 10),
        lines=[RawLineInput(item_name="revenue", value=Decimal("12"))],
    )

    with pytest.raises(ValueError, match="CODAL_LATE_ARRIVAL_UNRESOLVED"):
        _ingest(
            session, published=datetime(2024, 4, 15, 10),
            lines=[RawLineInput(item_name="revenue", value=Decimal("10"))],
        )

    versions = session.query(ReportVersion).all()
    assert len(versions) == 1
    assert versions[0].report_version_id == latest.report_version_id
    assert versions[0].is_current_version is True
    assert session.query(RawFinancialFact).count() == 1


def test_each_raw_fact_can_keep_its_explicit_period(session):
    second_period = FinancialPeriod(
        company_id=session.test_company_id,
        period_type="SEMI_ANNUAL",
        start_date=date(2024, 1, 1),
        end_date=date(2024, 6, 30),
        fiscal_year=1403,
        fiscal_quarter=2,
        months_length=6,
        is_ytd=True,
    )
    session.add(second_period)
    session.commit()

    result = _ingest(
        session,
        published=datetime(2024, 7, 15, 10),
        lines=[
            RawLineInput(item_name="q1", value=Decimal("10")),
            RawLineInput(
                item_name="half_year", value=Decimal("21"),
                period_id=second_period.period_id,
            ),
        ],
    )
    facts = session.query(RawFinancialFact).filter_by(
        report_version_id=result.report_version_id,
    ).order_by(RawFinancialFact.raw_fact_id).all()
    assert [fact.period_id for fact in facts] == [
        session.test_period_id, second_period.period_id,
    ]


def test_later_publication_preserves_version_history_and_point_in_time_selection(session):
    first_time = datetime(2024, 4, 15, 10)
    second_time = datetime(2024, 5, 15, 10)
    first = _ingest(session, published=first_time, lines=[RawLineInput(item_name="revenue", value=Decimal("10"))])
    second = _ingest(session, published=second_time, lines=[RawLineInput(item_name="revenue", value=Decimal("12"))])
    versions = session.query(ReportVersion).filter_by(report_id=first.report_id).order_by(ReportVersion.version_number).all()

    assert len(versions) == 2
    assert versions[0].is_current_version is False
    assert versions[1].is_current_version is True and versions[1].version_number == 2
    assert versions[1].supersedes_version_id == versions[0].report_version_id
    assert session.query(RawFinancialFact).filter_by(report_version_id=versions[0].report_version_id).one().value == Decimal("10")
    assert session.query(RawFinancialFact).filter_by(report_version_id=versions[1].report_version_id).one().value == Decimal("12")
    assert select_report_version(session, first.report_id, first_time - timedelta(seconds=1)) is None
    assert select_report_version(session, first.report_id, first_time).report_version_id == first.report_version_id
    with pytest.raises(ValueError, match="REPORT_VERSION_AUDIT_STATUS_UNKNOWN"):
        select_report_version(session, second.report_id, second_time)


def test_wrong_company_period_fails_without_partial_business_rows(session):
    industry = session.query(Industry).one()
    other = _register_test_company(
        session, ticker="OTHER", company_name="Other Co", codal_symbol="OTHER",
    )
    other_period = FinancialPeriod(
        company_id=other.company_id, period_type="QUARTER", start_date=date(2024, 1, 1),
        end_date=date(2024, 3, 31), fiscal_year=1403, fiscal_quarter=1, months_length=3, is_ytd=False,
    )
    session.add(other_period)
    session.commit()

    with pytest.raises(ValueError, match="FINANCIAL_PERIOD_COMPANY_MISMATCH"):
        _ingest(session, published=datetime(2024, 4, 15), lines=[RawLineInput(item_name="row")], period_id=other_period.period_id)

    assert session.query(Report).count() == 0
    assert session.query(ReportVersion).count() == 0
    assert session.query(RawFinancialFact).count() == 0
    assert session.query(IngestionRun).filter_by(status="FAILED").count() == 1


def test_tracking_id_cannot_be_reused_for_another_company_or_period(session):
    _ingest(session, published=datetime(2024, 4, 15), lines=[RawLineInput(item_name="row")], tracking="CODAL-IDENTITY")
    industry = session.query(Industry).one()
    other = _register_test_company(
        session, ticker="OTHER", company_name="Other Co", codal_symbol="OTHER",
    )
    period = FinancialPeriod(
        company_id=other.company_id, period_type="QUARTER", start_date=date(2024, 1, 1),
        end_date=date(2024, 3, 31), fiscal_year=1403, fiscal_quarter=1, months_length=3, is_ytd=False,
    )
    session.add(period)
    session.commit()

    with pytest.raises(ValueError, match="CODAL_TRACKING_ID_CONFLICT"):
        _ingest(session, published=datetime(2024, 5, 15), lines=[RawLineInput(item_name="row")], tracking="CODAL-IDENTITY", company_id=other.company_id, period_id=period.period_id)

    assert session.query(Report).count() == 1
    assert session.query(ReportVersion).count() == 1
    assert session.query(RawFinancialFact).count() == 1
    assert session.query(IngestionRun).filter_by(status="FAILED").count() == 1


def test_commit_failure_rolls_back_business_rows_and_records_failed_run(session, monkeypatch):
    original_commit = session.commit
    calls = 0

    def fail_first_commit():
        nonlocal calls
        calls += 1
        if calls == 1:
            raise RuntimeError("simulated commit failure")
        return original_commit()

    monkeypatch.setattr(session, "commit", fail_first_commit)
    with pytest.raises(RuntimeError, match="simulated commit failure"):
        _ingest(
            session,
            published=datetime(2024, 4, 15),
            lines=[RawLineInput(item_name="row", value=Decimal("1"))],
            tracking="CODAL-ROLLBACK",
        )

    assert session.query(Report).count() == 0
    assert session.query(ReportVersion).count() == 0
    assert session.query(RawFinancialFact).count() == 0
    failed = session.query(IngestionRun).filter_by(status="FAILED").one()
    assert failed.error_log == "CODAL_PERSISTENCE_FAILED"


def test_tracking_id_is_required_for_idempotent_codal_ingestion(session):
    with pytest.raises(ValueError, match="CODAL_TRACKING_ID_REQUIRED"):
        _ingest(
            session,
            published=datetime(2024, 4, 15),
            lines=[RawLineInput(item_name="revenue", value=Decimal("10"))],
            tracking=None,
        )
    assert session.query(Report).count() == 0
    assert session.query(ReportVersion).count() == 0
    failed_runs = session.query(IngestionRun).all()
    assert len(failed_runs) == 1
    assert failed_runs[0].status == "FAILED"
    assert failed_runs[0].records_failed == 1
    assert failed_runs[0].error_log == "CODAL_TRACKING_ID_REQUIRED"


def test_legacy_version_selection_fails_when_audit_status_is_unavailable(session):
    first_time = datetime(2024, 4, 15, 10)
    first = _ingest(
        session, published=first_time,
        lines=[RawLineInput(item_name="revenue", value=Decimal("10"))],
    )
    _ingest(
        session,
        published=datetime(2024, 5, 15, 10),
        lines=[RawLineInput(item_name="revenue", value=Decimal("12"))],
    )

    with pytest.raises(ValueError, match="REPORT_VERSION_AUDIT_STATUS_UNKNOWN"):
        select_report_version(session, first.report_id, datetime(2024, 6, 1))


def test_legacy_version_selection_fails_on_publication_tie_without_source_tiebreak(session):
    publication = datetime(2024, 4, 15, 10)
    versions = [
        SimpleNamespace(
            report_version_id=1, publication_datetime=publication,
            is_restated=False, is_audited=False,
        ),
        SimpleNamespace(
            report_version_id=2, publication_datetime=publication,
            is_restated=False, is_audited=False,
        ),
    ]
    with pytest.raises(ValueError, match="REPORT_VERSION_PUBLICATION_AMBIGUOUS"):
        choose_legacy_report_version(versions)

def test_incomplete_company_pre_registration_cannot_create_codal_report_version(session):
    """Legacy CODAL persistence must enforce the same onboarding gate as Excel."""
    import json

    from src.models.canonical import (
        CanonicalApproval,
        CanonicalCompanyFiscalCalendar,
        CanonicalIdentityBinding,
    )
    from src.models.canonical_share import CompanySoftwareLifecycle

    industry = session.query(Industry).filter_by(industry_code="BANK").one()
    incomplete = Company(
        ticker="NOBASELINE",
        company_name="Incomplete Test Bank",
        industry_id=industry.industry_id,
        codal_symbol="company-no-baseline",
    )
    session.add(incomplete)
    session.flush()

    company_approval_ref = "approval-company-no-baseline"
    fiscal_approval_ref = "approval-fiscal-no-baseline"
    session.add_all([
        CanonicalApproval(
            approval_ref=company_approval_ref,
            approval_kind="company",
            external_identity="company-no-baseline",
            scope_json=json.dumps(
                {"industry_code": "BANK"}, sort_keys=True, separators=(",", ":"),
            ),
            is_active=True,
        ),
        CanonicalApproval(
            approval_ref=fiscal_approval_ref,
            approval_kind="fiscal_year_start_month",
            external_identity="company-no-baseline:1",
            scope_json=json.dumps(
                {"company_id": "company-no-baseline", "industry_code": "BANK"},
                sort_keys=True, separators=(",", ":"),
            ),
            is_active=True,
        ),
        CanonicalIdentityBinding(
            identity_kind="company",
            external_identity="company-no-baseline",
            internal_id=incomplete.company_id,
            approval_ref=company_approval_ref,
            is_active=True,
        ),
        CanonicalCompanyFiscalCalendar(
            company_id=incomplete.company_id,
            fiscal_year_start_month=1,
            source_identity="test-no-baseline",
            approval_ref=fiscal_approval_ref,
        ),
        CompanySoftwareLifecycle(
            company_id=incomplete.company_id,
            software_use_start_jalali_year=1404,
            software_use_start_jalali_month=1,
            software_use_start_jalali_day=1,
        ),
    ])
    period = FinancialPeriod(
        company_id=incomplete.company_id,
        period_type="QUARTER",
        start_date=date(2024, 1, 1),
        end_date=date(2024, 3, 31),
        fiscal_year=1403,
        fiscal_quarter=1,
        months_length=3,
        is_ytd=False,
    )
    session.add(period)
    session.commit()

    with pytest.raises(ValueError, match="COMPANY_PRE_REGISTRATION_INCOMPLETE"):
        _ingest(
            session,
            published=datetime(2024, 4, 15, 10),
            lines=[RawLineInput(item_name="revenue", value=Decimal("10"))],
            tracking="CODAL-INCOMPLETE-REGISTRATION",
            company_id=incomplete.company_id,
            period_id=period.period_id,
        )

    assert session.query(Report).count() == 0
    assert session.query(ReportVersion).count() == 0
    assert session.query(RawFinancialFact).count() == 0
    failed_run = session.query(IngestionRun).filter_by(status="FAILED").one()
    assert failed_run.error_log == "COMPANY_PRE_REGISTRATION_INCOMPLETE"




def test_codal_factory_entrypoint_keeps_caller_orm_state_out_of_ingestion_transaction(session):
    unrelated = Industry(industry_code="CALLER", industry_name="Caller-owned")
    session.add(unrelated)
    factory = sessionmaker(bind=session.get_bind())

    result = ingest_codal_report_with_session_factory(
        factory,
        company_id=session.test_company_id,
        period_id=session.test_period_id,
        report_type="QUARTERLY",
        title="Quarterly report",
        publication_datetime=datetime(2024, 4, 15, 10),
        codal_tracking_id="CODAL-FACTORY-OWNED-SESSION",
        source_url="https://example.test/report/factory",
        raw_lines=[RawLineInput(item_name="revenue", value=Decimal("125.50"))],
    )

    assert unrelated in session.new
    assert result.ingestion_id > 0
    with factory() as verification:
        run = verification.get(IngestionRun, result.ingestion_id)
        assert run is not None and run.status == "COMPLETED"
        assert verification.query(Report).filter_by(
            codal_tracking_id="CODAL-FACTORY-OWNED-SESSION",
        ).count() == 1



def test_codal_factory_does_not_commit_or_rollback_caller_core_connection(tmp_path):
    """CODAL's owned Session must not control a caller's direct Core transaction."""
    database_path = tmp_path / "codal_core_isolation.sqlite"
    engine = create_engine(f"sqlite:///{database_path}")
    Base.metadata.create_all(engine)
    MigrationRunner(engine).upgrade()
    factory = sessionmaker(bind=engine)

    try:
        with factory() as seed_session:
            seed_session.add(Industry(industry_code="BANK", industry_name="Bank"))
            seed_session.flush()
            company = _register_test_company(
                seed_session,
                ticker="CORE",
                company_name="Core Transaction Co",
                codal_symbol="CORE",
            )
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
            seed_session.add(period)
            seed_session.commit()
            company_id = company.company_id
            period_id = period.period_id

        # A file-backed engine gives this held connection a distinct physical
        # connection from the Session created by the CODAL factory.
        caller_connection = engine.connect()
        try:
            caller_connection.exec_driver_sql(
                "CREATE TEMP TABLE caller_core_state (value INTEGER NOT NULL)"
            )
            caller_connection.commit()
            caller_transaction = caller_connection.begin()
            caller_connection.execute(
                text("INSERT INTO caller_core_state (value) VALUES (:value)"),
                {"value": 7},
            )

            result = ingest_codal_report_with_session_factory(
                factory,
                company_id=company_id,
                period_id=period_id,
                report_type="QUARTERLY",
                title="Core isolation report",
                publication_datetime=datetime(2024, 4, 15, 10),
                codal_tracking_id="CODAL-CORE-CONNECTION-ISOLATION",
                source_url="https://example.test/report/core-isolation",
                raw_lines=[
                    RawLineInput(item_name="revenue", value=Decimal("125.50")),
                ],
            )

            assert caller_transaction.is_active
            assert caller_connection.in_transaction()
            assert caller_connection.execute(
                text("SELECT COUNT(*) FROM caller_core_state")
            ).scalar_one() == 1

            # Rolling back the caller's direct Core transaction must not undo
            # the independently committed CODAL ingestion.
            caller_transaction.rollback()
            assert caller_connection.execute(
                text("SELECT COUNT(*) FROM caller_core_state")
            ).scalar_one() == 0

            with factory() as verification:
                run = verification.get(IngestionRun, result.ingestion_id)
                assert run is not None and run.status == "COMPLETED"
                assert verification.query(Report).filter_by(
                    codal_tracking_id="CODAL-CORE-CONNECTION-ISOLATION",
                ).count() == 1
                assert verification.query(RawFinancialFact).count() == 1
        finally:
            caller_connection.close()
    finally:
        engine.dispose()


def test_production_code_does_not_call_or_import_legacy_codal_entrypoint():
    """Only compatibility/export layers may reference the Session-owning API."""
    source_root = Path(__file__).resolve().parents[1]
    compatibility_modules = {
        source_root / "ingestion" / "service.py",
        source_root / "ingestion" / "codal" / "ingestion.py",
        source_root / "ingestion" / "__init__.py",
        source_root / "ingestion" / "codal" / "__init__.py",
    }
    violations = []

    for path in source_root.rglob("*.py"):
        if "tests" in path.relative_to(source_root).parts:
            continue
        if path in compatibility_modules:
            continue
        tree = ast.parse(path.read_text(encoding="utf-8-sig"), filename=str(path))
        for node in ast.walk(tree):
            if isinstance(node, ast.ImportFrom):
                if any(alias.name == "ingest_codal_report" for alias in node.names):
                    violations.append(f"{path}:{node.lineno}: legacy import")
            elif isinstance(node, ast.Call):
                func = node.func
                if (
                    isinstance(func, ast.Name)
                    and func.id == "ingest_codal_report"
                ) or (
                    isinstance(func, ast.Attribute)
                    and func.attr == "ingest_codal_report"
                ):
                    violations.append(f"{path}:{node.lineno}: legacy call")

    assert violations == [], (
        "Production callers must use ingest_codal_report_with_session_factory; "
        "legacy API references are restricted to compatibility/export modules: "
        + "; ".join(violations)
    )
