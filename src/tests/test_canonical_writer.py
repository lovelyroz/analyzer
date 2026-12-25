"""Owner-run integration coverage for migration 9 and canonical Excel writes.

These tests use temporary SQLite databases and are intentionally not run by
the implementer for DB-IMPL-001.
"""
from dataclasses import replace
from datetime import datetime, timezone
from decimal import Decimal
from hashlib import sha256
from io import BytesIO
import json
from types import SimpleNamespace

import pytest
from sqlalchemy import create_engine, event, inspect, select, text
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import sessionmaker
from openpyxl import Workbook

from src.forecast.canonical_queries import (
    CanonicalQueryError, load_canonical_financial_facts,
)
from src.forecast.canonical_adapter import (
    CanonicalMetricBinding, CanonicalReadError, load_stage5_input,
)
from src.forecast import service as forecast_service
from src.ingestion.canonical_admission import RevisionContext
from src.ingestion.canonical_admission import (
    CanonicalPersistencePlan, PlannedFact, ValueOrigin,
)
from src.ingestion.canonical_writer import (
    CanonicalWriteError, ReportWriteMetadata, ingest_excel_source, write_canonical_plan,
)
from src.ingestion.excel.canonical_input import (
    ApprovedSelection, CanonicalInputSpec, DurationBasis, JalaliPeriod, TemporalType,
)
from src.ingestion.excel.deterministic_matcher import TableRule, TemplateVersion
from src.ingestion.excel.template_repository import TemplateCatalogRepository
from src.ingestion.excel.template_lifecycle import TemplateLifecycleService
from src.migrations.runner import MigrationRunner
from src.migrations import runner as migration_runner
from src.models.audit import IngestionRun
from src.models.canonical import (
    CanonicalApproval, CanonicalCompanyFiscalCalendar, CanonicalDimensionSet,
    CanonicalFinancialFact, CanonicalIngestionAudit,
    CanonicalFactProvenance, CanonicalFinancialPeriod, CanonicalIdentityBinding,
    CanonicalReport, CanonicalReportVersion,
)
from src.models.canonical_share import CanonicalShareObservation, CompanySoftwareLifecycle
from src.models.entity import Company, Industry
from src.models.normalized import FinancialMetric
from src.models.period import FinancialPeriod
from src.models.template_catalog import CompanyTableTemplate, CompanyTableTemplateVersion


@pytest.fixture
def db(tmp_path):
    engine = create_engine(f"sqlite:///{tmp_path / 'canonical.sqlite'}")

    @event.listens_for(engine, "connect")
    def enable_foreign_keys(connection, _record):
        connection.execute("PRAGMA foreign_keys=ON")

    assert MigrationRunner(engine).upgrade() == 29
    factory = sessionmaker(bind=engine, expire_on_commit=False)
    with factory.begin() as session:
        industry = Industry(industry_code="BANK", industry_name="Bank")
        session.add(industry)
        session.flush()
        company = Company(ticker="TST", company_name="Test Bank", industry_id=industry.industry_id,
                          codal_symbol="company-1")
        session.add(company)
        session.flush()
        session.add(CompanySoftwareLifecycle(
            company_id=company.company_id, software_use_start_jalali_year=1404,
            software_use_start_jalali_month=1, software_use_start_jalali_day=1,
        ))
        # The share-observation insert guard requires the lifecycle row to
        # exist before the initial baseline is inserted.
        session.flush()
        session.add(CanonicalShareObservation(
            company_id=company.company_id, shares_outstanding=1000,
            effective_jalali_year=1404, effective_jalali_month=1,
            effective_jalali_day=1, recorded_at=datetime(2025, 3, 22),
            recorded_by="test-fixture",
            change_reason="initial test baseline",
        ))
        fiscal_approval = CanonicalApproval(
            approval_kind="fiscal_year_start_month", external_identity="company-1:1",
            approval_ref="approval-fiscal-start-1", is_active=True,
            scope_json=json.dumps({"company_id": "company-1", "industry_code": "BANK"}, sort_keys=True, separators=(",", ":")),
        )
        session.add(fiscal_approval)
        session.flush()
        session.add(CanonicalCompanyFiscalCalendar(company_id=company.company_id,
                                                    fiscal_year_start_month=1,
                                                    source_identity="approved-company-calendar",
                                                    approval_ref="approval-fiscal-start-1"))
        session.add(CanonicalApproval(approval_kind="scenario", external_identity="ACTUAL",
                                      approval_ref="approval-scenario-actual", is_active=True))
        metric = FinancialMetric(metric_code="BANK_REV", metric_name="Revenue", category="BANK",
                                 flow_or_stock="FLOW")
        session.add(metric)
        session.flush()
        seeded_approvals = set()
        for kind, identity, ref in (_approval_rows("version-1") + _approval_rows("version-2")
                                    + _approval_rows("version-3")):
            if (kind, identity, ref) in seeded_approvals:
                continue
            seeded_approvals.add((kind, identity, ref))
            session.add(CanonicalApproval(approval_kind=kind, external_identity=identity,
                                          approval_ref=ref, is_active=True,
                                          scope_json=json.dumps(_approval_scope(kind, "PERIODIC_FINANCIAL", identity), sort_keys=True, separators=(",", ":"))))
        session.add_all([
            CanonicalIdentityBinding(identity_kind="company", external_identity="company-1",
                                     internal_id=company.company_id, approval_ref="approval-company", is_active=True),
            CanonicalIdentityBinding(identity_kind="industry", external_identity="BANK",
                                     internal_id=industry.industry_id, approval_ref="approval-industry", is_active=True),
            CanonicalIdentityBinding(identity_kind="metric", external_identity="metric-sales",
                                     internal_id=metric.metric_id, approval_ref="approval-metric", is_active=True),
        ])
        template_ref = "approval-template"
        session.add(CompanyTableTemplate(template_id="template-fixture", scope_type="INDUSTRY",
            company_id=None, industry_code="BANK",
            report_type_id="PERIODIC_FINANCIAL", created_by="test-fixture"))
        session.flush()
        session.add(CompanyTableTemplateVersion(template_id="template-fixture", version_number=1,
            version_label="1", status="APPROVED", source_workbook_sha256="a" * 64,
            template_sha256="b" * 64, template_schema_version=1,
            created_by="test-fixture", approved_at=datetime(2025, 1, 1), approved_by="test-fixture",
            approval_ref=template_ref))
        monthly_ref = "approval-template-monthly_activity"
        session.add(CanonicalApproval(approval_kind="template",
            external_identity="template-monthly:1:" + "b" * 64, approval_ref=monthly_ref,
            is_active=True, scope_json=json.dumps(_approval_scope("template", "MONTHLY_ACTIVITY"),
                sort_keys=True, separators=(",", ":"))))
        session.add(CompanyTableTemplate(template_id="template-monthly", scope_type="INDUSTRY",
            company_id=None, industry_code="BANK",
            report_type_id="MONTHLY_ACTIVITY", created_by="test-fixture"))
        session.flush()
        session.add(CompanyTableTemplateVersion(template_id="template-monthly", version_number=1,
            version_label="1", status="APPROVED", source_workbook_sha256="a" * 64,
            template_sha256="b" * 64, template_schema_version=1, created_by="test-fixture",
            approved_at=datetime(2025, 1, 1), approved_by="test-fixture", approval_ref=monthly_ref))
    yield engine, factory
    engine.dispose()


def _approval_rows(version="version-1", report_type_id="PERIODIC_FINANCIAL"):
    suffix = "" if report_type_id == "PERIODIC_FINANCIAL" else f"-{report_type_id.lower()}"
    rows = [
        ("company", "company-1", "approval-company"),
        ("industry", "BANK", "approval-industry"),
        ("report_type", report_type_id, "approval-report-type" if report_type_id == "PERIODIC_FINANCIAL" else f"approval-report-type-{report_type_id.lower()}"),
        ("report_version", version, f"approval-{version}{suffix}"),
        ("metric", "metric-sales", "approval-metric"),
        ("source_unit", "unit-rial", "approval-unit"),
        ("source_currency", "currency-irr", "approval-currency"),
        ("source_scale", "scale-unit", "approval-scale"),
        ("period_mapping", "period-map-q1", f"approval-period{suffix}"),
        ("source_label", "label-sales", f"approval-label-sales{suffix}"),
        ("source_header", "header-current", f"approval-header-current{suffix}"),
        ("extraction_standard", "standard-v1", f"approval-standard-v1{suffix}"),
        ("template", f"{_template_id(report_type_id)}:1:" + "b" * 64, f"approval-template{suffix}"),
    ]
    return rows


def _approval_scope(kind, report_type_id, identity=None):
    template_id = _template_id(report_type_id)
    return {
        "company": {"industry_code": "BANK"},
        "industry": {},
        "report_type": {"company_id": "company-1"},
        "report_version": {"company_id": "company-1", "report_type_id": report_type_id, "report_version_id": identity or "version-1"},
        "metric": {"industry_code": "BANK"},
        "source_unit": {"metric_id": "metric-sales"},
        "source_currency": {"metric_id": "metric-sales"},
        "source_scale": {"metric_id": "metric-sales"},
        "period_mapping": {"report_type_id": report_type_id, "temporal_type": "DURATION", "duration_basis": "YTD"},
        "source_label": {"report_type_id": report_type_id, "template_id": template_id, "template_version": "1", "template_sha256": "b" * 64},
        "source_header": {"report_type_id": report_type_id, "template_id": template_id, "template_version": "1", "template_sha256": "b" * 64},
        "extraction_standard": {"industry_code": "BANK", "report_type_id": report_type_id},
        "template": {"industry_code": "BANK", "report_type_id": report_type_id, "template_id": template_id, "template_version": "1", "template_sha256": "b" * 64},
    }.get(kind, {})


def _plan(*, version="version-1", source_revision="revision-1", amount=12, supersedes=None, report_type_id="PERIODIC_FINANCIAL", period_identity=("DURATION", (1404, 1, 1), (1404, 3, 31))):
    standard_ref = "approval-standard-v1" if report_type_id == "PERIODIC_FINANCIAL" else f"approval-standard-v1-{report_type_id.lower()}"
    fact = PlannedFact(
        company_id="company-1", report_type_id=report_type_id, report_id="report-1",
        report_version_id=version,
        period_identity=period_identity,
        metric_id="metric-sales", dimensions=(), source_value_decimal=Decimal(amount),
        value_integer=amount, value_origin=ValueOrigin.SOURCE_REPORTED,
        source_unit="unit-rial", source_currency="currency-irr", source_scale="scale-unit",
        duration_basis="YTD", extraction_standard_id="standard-v1",
        extraction_standard_approval_ref=standard_ref, source_identity="source-1",
        revision_identity=source_revision, source_artifact_sha256="a" * 64,
        template_id=_template_id(report_type_id), template_version="1", template_sha256="b" * 64,
        extraction_owner="test-table", approval_references=tuple([
            (kind, identity, ref) for kind, identity, ref in _approval_rows(version, report_type_id)
            if kind not in {"extraction_standard", "template"}
        ]),
        worksheet_ordinal=1, worksheet_name="Annual", source_coordinate="B2",
        source_value_kind="PRESENT_TEXT",
    )
    return CanonicalPersistencePlan(
        report_id="report-1", report_version_id=version,
        source_identity="source-1", revision_identity=source_revision,
        source_artifact_sha256="a" * 64, extraction_standard_id="standard-v1",
        extraction_standard_approval_ref=standard_ref, supersedes_version_id=supersedes,
        facts=(fact,), duplicate_count=0, unchanged_existing_count=0,
        preserved_report_version_ids=(), execution_allowed=True,
        physical_persistence_compatible=True, persistence_block_code=None,
    )


def _template_id(report_type_id):
    return "template-monthly" if report_type_id == "MONTHLY_ACTIVITY" else "template-fixture"


def _metadata(version=1, publication=datetime(2025, 4, 1, tzinfo=timezone.utc),
              *, is_audited=False, is_restated=False):
    return ReportWriteMetadata(title="Periodic report", version_number=version,
                              publication_datetime=publication,
                              is_audited=is_audited, is_restated=is_restated,
                              scenario_approval_ref="approval-scenario-actual",
                              scenario="ACTUAL")


def test_readiness_rejects_company_without_initial_share_baseline(db):
    _engine, factory = db
    with factory.begin() as session:
        industry_id = session.scalar(select(Industry.industry_id).where(
            Industry.industry_code == "BANK"))
        incomplete = Company(
            ticker="TST-NO-SHARES", company_name="Incomplete Test Bank",
            industry_id=industry_id, codal_symbol="company-no-shares",
        )
        session.add(incomplete)
        session.flush()
        session.add_all([
            CanonicalApproval(
                approval_kind="company", external_identity="company-no-shares",
                approval_ref="approval-no-shares", is_active=True,
                scope_json=json.dumps({"industry_code": "BANK"}, sort_keys=True, separators=(",", ":")),
            ),
            CanonicalApproval(
                approval_kind="fiscal_year_start_month", external_identity="company-no-shares:1",
                approval_ref="approval-fiscal-no-shares", is_active=True,
                scope_json=json.dumps({"company_id": "company-no-shares", "industry_code": "BANK"}, sort_keys=True, separators=(",", ":")),
            ),
            CanonicalIdentityBinding(
                identity_kind="company", external_identity="company-no-shares",
                internal_id=incomplete.company_id, approval_ref="approval-no-shares",
                is_active=True,
            ),
            CanonicalCompanyFiscalCalendar(
                company_id=incomplete.company_id, fiscal_year_start_month=1,
                source_identity="test-no-shares", approval_ref="approval-fiscal-no-shares",
            ),
            CompanySoftwareLifecycle(
                company_id=incomplete.company_id, software_use_start_jalali_year=1404,
                software_use_start_jalali_month=1, software_use_start_jalali_day=1,
            ),
        ])
        from src.companies.service import (
            CompanyConfigurationError, require_company_report_readiness,
        )
        with pytest.raises(CompanyConfigurationError, match="COMPANY_PRE_REGISTRATION_INCOMPLETE"):
            require_company_report_readiness(session, incomplete.company_id)


def test_synthetic_xlsx_runs_reader_match_admission_writer_and_readback(db):
    _engine, factory = db
    workbook = Workbook()
    sheet = workbook.active
    sheet.title = "Annual"
    sheet["A1"] = "Revenue"
    sheet["B1"] = "Amount"
    sheet["B2"] = "125.50"
    stream = BytesIO()
    workbook.save(stream)
    source = stream.getvalue()
    source_hash = sha256(source).hexdigest()
    template = TemplateVersion(
        template_id="template-fixture", version="2", approved=True,
        source_workbook_sha256="a" * 64, worksheet_name="Annual", worksheet_ordinal=1,
        tables=(TableRule(code="income", title_cell="A1", title_text="Revenue",
                          bounds="A1:B2", header_cells=(("B1", "Amount"),),
                          owned_ranges=("B2:B2",)),),
    )
    with factory.begin() as session:
        catalog = TemplateCatalogRepository(session)
        prior_template_version_id = session.scalar(select(CompanyTableTemplateVersion.template_version_id).where(
            CompanyTableTemplateVersion.template_id == "template-fixture",
            CompanyTableTemplateVersion.version_label == "1"))
        template_version = catalog.create_draft(template_id=template.template_id,
            company_id=session.scalar(select(Company.company_id).where(Company.codal_symbol == "company-1")),
            report_type_id="PERIODIC_FINANCIAL", version_label=template.version,
            source_workbook_sha256=template.source_workbook_sha256, actor="test-fixture",
            definition=template, supersedes_version_id=prior_template_version_id)
        session.add(CanonicalApproval(
            approval_kind="template",
            external_identity=f"{template.template_id}:{template.version}:{template.template_sha256}",
            approval_ref="approval-template-e2e", is_active=True,
            scope_json=json.dumps({"industry_code": "BANK", "report_type_id": "PERIODIC_FINANCIAL",
                                   "template_id": template.template_id, "template_version": template.version,
                                   "template_sha256": template.template_sha256}, sort_keys=True, separators=(",", ":")),
        ))
        # Header/label approvals are bound to the exact template fingerprint;
        # the shared fixture's b*64 placeholder is not this workbook's hash.
        template_scope = {
            "report_type_id": "PERIODIC_FINANCIAL",
            "template_id": template.template_id,
            "template_version": template.version,
            "template_sha256": template.template_sha256.lower(),
        }
        for approval_ref in ("approval-label-sales", "approval-header-current"):
            approval = session.query(CanonicalApproval).filter_by(approval_ref=approval_ref).one()
            approval.scope_json = json.dumps(template_scope, sort_keys=True, separators=(",", ":"))
        session.flush()
        TemplateLifecycleService(session).approve(template_version.template_version_id,
            actor="test-fixture", approval_ref="approval-template-e2e",
            company_external_id="company-1")

    def approved(identity, reference):
        return ApprovedSelection(identity=identity, approved=True, candidate_count=1,
                                 approval_ref=reference)

    spec = CanonicalInputSpec(
        company=approved("company-1", "approval-company"),
        report_type=approved("PERIODIC_FINANCIAL", "approval-report-type"),
        report_version=approved("version-1", "approval-version-1"),
        metric=approved("metric-sales", "approval-metric"),
        source_unit=approved("unit-rial", "approval-unit"),
        source_currency=approved("currency-irr", "approval-currency"),
        source_scale=approved("scale-unit", "approval-scale"),
        period=JalaliPeriod(TemporalType.DURATION, (1404, 1, 1), (1404, 3, 31), DurationBasis.YTD),
        period_mapping=approved("period-map-q1", "approval-period"),
        source_label=approved("label-sales", "approval-label-sales"),
        source_header=approved("header-current", "approval-header-current"),
    )
    revision = RevisionContext(
        report_id="report-1", report_version_id="version-1", company_id="company-1",
        source_identity="source-e2e", revision_identity="revision-e2e",
        source_artifact_sha256=source_hash, extraction_standard_id="standard-v1",
        extraction_standard_approval_ref="approval-standard-v1",
    )
    adapted, result = ingest_excel_source(
        source,
        company_id="company-1",
        report_type_id="PERIODIC_FINANCIAL",
        selections_by_coordinate={"B2": spec},
        revision=revision, metadata=_metadata(), session_factory=factory,
        expected_source_sha256=source_hash,
    )
    assert adapted.accepted and result.inserted_count == 1
    assert adapted.template_version_id is not None
    with factory() as session:
        stored_version = session.get(CanonicalReportVersion, result.report_version_id)
        assert stored_version.template_version_id == adapted.template_version_id
        facts = load_canonical_financial_facts(session, 1, cutoff=datetime(2025, 5, 1))
        assert len(facts) == 1
        assert facts[0].value_integer == 125_500_000
        assert facts[0].start_jalali == (1404, 1, 1)
        assert facts[0].end_jalali == (1404, 3, 31)
        assert facts[0].duration_basis == "YTD"
        assert facts[0].source_coordinate == "B2"
        provenance = session.scalar(select(CanonicalFactProvenance))
        assert provenance.source_decimal_text == "125.50"
        assert provenance.source_value_kind == "PRESENT_TEXT"
        run = session.get(IngestionRun, result.ingestion_id)
        audit = session.get(CanonicalIngestionAudit, result.ingestion_id)
        assert run.status == "COMPLETED"
        assert (audit.records_accepted, audit.records_duplicate, audit.records_rejected) == (1, 0, 0)


def test_migration_ten_is_repeatable_and_preserves_supported_legacy_rows(db):
    engine, _factory = db
    with engine.begin() as connection:
        connection.execute(text("CREATE TABLE preserved_legacy (id INTEGER PRIMARY KEY, value TEXT NOT NULL)"))
        connection.execute(text("INSERT INTO preserved_legacy VALUES (1, 'keep')"))
    assert MigrationRunner(engine).upgrade() == 29
    with engine.connect() as connection:
        assert connection.execute(text("SELECT value FROM preserved_legacy WHERE id=1")).scalar_one() == "keep"
        assert connection.execute(text("SELECT COUNT(*) FROM schema_migrations WHERE version=9")).scalar_one() == 1


def test_supported_v8_database_receives_additive_migration_nine(monkeypatch, tmp_path):
    engine = create_engine(f"sqlite:///{tmp_path / 'supported-v8.sqlite'}")
    migrations = tuple(migration_runner._migration_list())
    monkeypatch.setattr(migration_runner, "_migration_list", lambda: migrations[:8])
    assert MigrationRunner(engine).upgrade() == 8
    with engine.begin() as connection:
        connection.execute(text("CREATE TABLE legacy_sentinel (id INTEGER PRIMARY KEY, payload TEXT NOT NULL)"))
        connection.execute(text("INSERT INTO legacy_sentinel VALUES (1, 'preserve')"))
    monkeypatch.setattr(migration_runner, "_migration_list", lambda: migrations)
    assert MigrationRunner(engine).upgrade() == 29
    with engine.connect() as connection:
        assert connection.execute(text("SELECT payload FROM legacy_sentinel WHERE id=1")).scalar_one() == "preserve"
        assert connection.execute(text("SELECT COUNT(*) FROM schema_migrations WHERE version=9")).scalar_one() == 1
        assert {item["name"] for item in inspect(engine).get_indexes("companies")} >= {
            "uq_company_ticker", "uq_company_codal_symbol",
        }
    engine.dispose()


def test_failed_migration_nine_keeps_duplicate_legacy_rows_and_is_not_recorded(monkeypatch, tmp_path):
    engine = create_engine(f"sqlite:///{tmp_path / 'duplicate-symbols.sqlite'}")
    all_migrations = tuple(migration_runner._migration_list())
    monkeypatch.setattr(migration_runner, "_migration_list", lambda: all_migrations[:8])
    assert MigrationRunner(engine).upgrade() == 8
    with engine.begin() as connection:
        # Reproduce a legacy v1-v8 installation whose unique indexes have not
        # yet been installed. The migration-9 preflight must detect duplicate
        # values before attempting to create these indexes.
        connection.execute(text("DROP INDEX IF EXISTS uq_company_ticker"))
        connection.execute(text("DROP INDEX IF EXISTS uq_company_codal_symbol"))
        connection.execute(text("INSERT INTO industries (industry_code, industry_name) VALUES ('BANK','Bank')"))
        connection.execute(text("INSERT INTO companies (ticker, company_name, industry_id, codal_symbol, status, is_active) VALUES ('DUP1','One',1,'DUP-CODAL','ACTIVE',1),('DUP2','Two',1,'DUP-CODAL','ACTIVE',1)"))
    monkeypatch.setattr(migration_runner, "_migration_list", lambda: all_migrations)
    with pytest.raises(RuntimeError, match="duplicate legacy values"):
        MigrationRunner(engine).upgrade()
    with engine.connect() as connection:
        assert connection.execute(text("SELECT COUNT(*) FROM companies WHERE codal_symbol='DUP-CODAL'")).scalar_one() == 2
        assert connection.execute(text("SELECT COUNT(*) FROM schema_migrations WHERE version=9")).scalar_one() == 0
        assert "canonical_approvals" not in inspect(engine).get_table_names()
    engine.dispose()


def test_migration_nine_legacy_lineage_recovers_from_v9_marker(tmp_path, monkeypatch):
    engine = create_engine(f"sqlite:///{tmp_path / 'historic-v9.sqlite'}")
    migrations = tuple(migration_runner._migration_list())

    # Construct a valid clean v1-v8 prefix, then add the historical v9 marker.
    # This lineage intentionally continues with the recovery migrations at
    # versions 10-29; it must not be subjected to the clean-lineage v10 preflight.
    monkeypatch.setattr(migration_runner, "_migration_list", lambda: migrations[:8])
    assert MigrationRunner(engine).upgrade() == 8
    with engine.begin() as connection:
        connection.execute(text(
            "INSERT INTO schema_migrations(version,name,applied_at) "
            "VALUES (9, 'codal_excel_source_metadata', '2026-01-01')"
        ))

    monkeypatch.setattr(migration_runner, "_migration_list", lambda: migrations)
    assert MigrationRunner(engine).upgrade() == 30
    with engine.connect() as connection:
        ledger = connection.execute(text(
            "SELECT version, name FROM schema_migrations ORDER BY version"
        )).all()
        assert [version for version, _name in ledger] == list(range(1, 31))
        assert ledger[8] == (9, "codal_excel_source_metadata")
        assert ledger[9][1] == "canonical_jalali_excel_writer_after_legacy_v9"
        assert ledger[10][1] == "market_fx_approval_scope_schema_after_legacy_v9"
        assert {"canonical_approvals", "canonical_fact_provenance", "market_daily", "fx_rates"}.issubset(
            set(inspect(engine).get_table_names())
        )
    engine.dispose()


def test_migration_ten_adds_jalali_keys_scope_and_source_token_and_is_idempotent(db):
    engine, _factory = db
    with engine.connect() as connection:
        indexes = {item["name"] for item in inspect(engine).get_indexes("market_daily")}
        fx_indexes = {item["name"] for item in inspect(engine).get_indexes("fx_rates")}
        approval_columns = {item["name"] for item in inspect(engine).get_columns("canonical_approvals")}
        provenance_columns = {item["name"] for item in inspect(engine).get_columns("canonical_fact_provenance")}
        versions = connection.execute(text("SELECT version FROM schema_migrations ORDER BY version")).scalars().all()
    assert "uq_market_daily_jalali_identity" in indexes
    assert "uq_fx_jalali_identity" in fx_indexes
    assert "scope_json" in approval_columns and "source_token" in provenance_columns
    assert versions == list(range(1, 30))
    assert MigrationRunner(engine).upgrade() == 29


@pytest.mark.parametrize("table_name,drop_index,insert_sql", [
    ("market_daily", "uq_market_daily_jalali_identity",
     "INSERT INTO market_daily (company_id,jalali_year,jalali_month,jalali_day) VALUES (1,1404,1,1),(1,1404,1,1)"),
    ("fx_rates", "uq_fx_jalali_identity",
     "INSERT INTO fx_rates (jalali_year,jalali_month,jalali_day,currency_from,currency_to,rate,rate_type) "
     "VALUES (1404,1,1,'USD','IRR',100,'FREE_MARKET'),(1404,1,1,'USD','IRR',101,'FREE_MARKET')"),
])
def test_migration_ten_duplicate_preflight_rolls_back_and_preserves_rows(
    monkeypatch, tmp_path, table_name, drop_index, insert_sql,
):
    engine = create_engine(f"sqlite:///{tmp_path / (table_name + '-duplicate.sqlite')}")
    migrations = tuple(migration_runner._migration_list())
    monkeypatch.setattr(migration_runner, "_migration_list", lambda: migrations[:9])
    assert MigrationRunner(engine).upgrade() == 9
    if table_name == "market_daily":
        with engine.begin() as connection:
            connection.execute(text("INSERT INTO industries (industry_code,industry_name) VALUES ('BANK','Bank')"))
            connection.execute(text("INSERT INTO companies (ticker,company_name,industry_id,status,is_active) VALUES ('DUP','Duplicate',1,'ACTIVE',1)"))
    with engine.begin() as connection:
        connection.execute(text(f'DROP INDEX "{drop_index}"'))
        connection.execute(text(insert_sql))
    monkeypatch.setattr(migration_runner, "_migration_list", lambda: migrations)
    with pytest.raises(RuntimeError, match="duplicate MarketDaily or FX natural keys"):
        MigrationRunner(engine).upgrade()
    with engine.connect() as connection:
        assert connection.execute(text(f"SELECT COUNT(*) FROM {table_name}")).scalar_one() == 2
        assert connection.execute(text("SELECT COUNT(*) FROM schema_migrations WHERE version=10")).scalar_one() == 0
    assert drop_index not in {item["name"] for item in inspect(engine).get_indexes(table_name)}
    engine.dispose()


def test_migration_ten_refuses_a_reserved_temporary_table_without_dropping_it(tmp_path):
    engine = create_engine(f"sqlite:///{tmp_path / 'reserved-name.sqlite'}")
    with engine.begin() as connection:
        connection.execute(text(
            "CREATE TABLE fx_rates (fx_rate_id INTEGER PRIMARY KEY, rate_type TEXT NOT NULL, "
            "CONSTRAINT chk_fx_rate_type CHECK (rate_type IN ('FREE_MARKET','OPERATIONAL','OFFICIAL','ESTIMATED','MANUAL_OPERATOR')))"
        ))
        connection.execute(text("INSERT INTO fx_rates VALUES (1,'FREE_MARKET')"))
        connection.execute(text("CREATE TABLE fx_rates__migration10 (payload TEXT NOT NULL)"))
        connection.execute(text("INSERT INTO fx_rates__migration10 VALUES ('preserve')"))
    with engine.connect() as connection:
        with pytest.raises(RuntimeError, match="reserved temporary name"):
            migration_runner._sqlite_rebuild_rate_type_check(connection, "fx_rates")
    with engine.connect() as connection:
        assert connection.execute(text("SELECT payload FROM fx_rates__migration10")).scalar_one() == "preserve"
    engine.dispose()


def test_migration_nine_enforces_unique_company_symbols_but_allows_missing_codal_symbol(db):
    _engine, factory = db
    with factory() as session:
        session.add(Company(ticker="TST", company_name="Duplicate ticker", industry_id=1))
        with pytest.raises(IntegrityError):
            session.flush()
        session.rollback()
        session.add(Company(ticker="OTHER", company_name="Duplicate CODAL symbol",
                            industry_id=1, codal_symbol="company-1"))
        with pytest.raises(IntegrityError):
            session.flush()
        session.rollback()
        session.add_all([
            Company(ticker="NULL1", company_name="No CODAL 1", industry_id=1),
            Company(ticker="NULL2", company_name="No CODAL 2", industry_id=1),
        ])
        session.commit()



def test_shared_bank_template_root_is_industry_scoped_and_unique_per_report_type(db):
    engine, factory = db
    with factory.begin() as session:
        periodic = session.scalar(select(CompanyTableTemplate).where(
            CompanyTableTemplate.report_type_id == "PERIODIC_FINANCIAL"))
        monthly = session.scalar(select(CompanyTableTemplate).where(
            CompanyTableTemplate.report_type_id == "MONTHLY_ACTIVITY"))
        assert periodic.scope_type == monthly.scope_type == "INDUSTRY"
        assert periodic.industry_code == monthly.industry_code == "BANK"
        assert periodic.template_id != monthly.template_id
        duplicate = CompanyTableTemplate(
            template_id="shared-bank-periodic-duplicate", scope_type="INDUSTRY",
            company_id=None, industry_code="BANK",
            report_type_id="PERIODIC_FINANCIAL", created_by="test-fixture",
        )
        with pytest.raises(IntegrityError):
            with session.begin_nested():
                session.add(duplicate)
                session.flush()
    with engine.connect() as connection:
        columns = {item["name"] for item in inspect(connection).get_columns("company_table_template")}
        assert {"scope_type", "company_id", "industry_code"}.issubset(columns)
        indexes = {item["name"] for item in inspect(connection).get_indexes("company_table_template")}
        assert {"uq_company_template_report_type", "uq_industry_template_report_type"}.issubset(indexes)


def test_shared_bank_template_approval_trigger_uses_industry_scope(db):
    _engine, factory = db
    with factory.begin() as session:
        template = session.get(CompanyTableTemplate, "template-fixture")
        prior_version_id = session.scalar(select(
            CompanyTableTemplateVersion.template_version_id).where(
                CompanyTableTemplateVersion.template_id == template.template_id,
                CompanyTableTemplateVersion.version_label == "1"))
        definition = TemplateVersion(
            template_id=template.template_id, version="2", approved=False,
            source_workbook_sha256="d" * 64, worksheet_name="Annual",
            worksheet_ordinal=1,
            tables=(TableRule("income", "A1", "Revenue", "A1:B2",
                              header_cells=(("B1", "Amount"),),
                              owned_ranges=("B2:B2",)),),
        )
        digest = definition.template_sha256
        identity = f"{template.template_id}:2:{digest}"
        scope = {
            "industry_code": "BANK", "report_type_id": "PERIODIC_FINANCIAL",
            "template_id": template.template_id, "template_version": "2",
            "template_sha256": digest,
        }
        approval_ref = "approval-shared-bank-template"
        session.add(CanonicalApproval(
            approval_kind="template", external_identity=identity,
            approval_ref=approval_ref, is_active=True,
            scope_json=json.dumps(scope, sort_keys=True, separators=(",", ":")),
        ))
        session.flush()
        version = TemplateCatalogRepository(session).create_draft(
            template_id=template.template_id, industry_code="BANK",
            report_type_id="PERIODIC_FINANCIAL", version_label="2",
            source_workbook_sha256=definition.source_workbook_sha256,
            actor="test-fixture", definition=definition,
            supersedes_version_id=prior_version_id,
        )
        TemplateLifecycleService(session).approve(
            version.template_version_id, actor="test-approver",
            approval_ref=approval_ref, industry_code="BANK",
        )
        assert version.status == "APPROVED"
        assert session.get(CompanyTableTemplateVersion, prior_version_id).status == "RETIRED"



def test_same_shared_bank_template_version_resolves_for_two_banks(db):
    _engine, factory = db
    definition = TemplateVersion(
        template_id="template-fixture", version="2", approved=False,
        source_workbook_sha256="a" * 64, worksheet_name="Annual", worksheet_ordinal=1,
        tables=(TableRule(
            code="income", title_cell="A1", title_text="Revenue", bounds="A1:B2",
            header_cells=(("B1", "Amount"),), owned_ranges=("B2:B2",),
        ),),
    )
    with factory.begin() as session:
        industry_id = session.scalar(select(Industry.industry_id).where(
            Industry.industry_code == "BANK"))
        second = Company(
            ticker="TST2", company_name="Second Test Bank",
            industry_id=industry_id, codal_symbol="company-2",
        )
        session.add(second)
        session.flush()
        session.add(CompanySoftwareLifecycle(
            company_id=second.company_id, software_use_start_jalali_year=1404,
            software_use_start_jalali_month=1, software_use_start_jalali_day=1,
        ))
        session.flush()
        session.add(CanonicalShareObservation(
            company_id=second.company_id, shares_outstanding=2000,
            effective_jalali_year=1404, effective_jalali_month=1,
            effective_jalali_day=1, recorded_by="test-fixture",
            change_reason="initial test baseline",
        ))
        session.add(CanonicalApproval(
            approval_kind="company", external_identity="company-2",
            approval_ref="approval-company-2", is_active=True,
            scope_json=json.dumps({"industry_code": "BANK"}, sort_keys=True, separators=(",", ":")),
        ))
        session.add(CanonicalIdentityBinding(
            identity_kind="company", external_identity="company-2",
            internal_id=second.company_id, approval_ref="approval-company-2", is_active=True,
        ))
        repository = TemplateCatalogRepository(session)
        predecessor_id = session.scalar(select(
            CompanyTableTemplateVersion.template_version_id).where(
                CompanyTableTemplateVersion.template_id == definition.template_id,
                CompanyTableTemplateVersion.version_label == "1"))
        version = repository.create_draft(
            template_id=definition.template_id, industry_code="BANK",
            report_type_id="PERIODIC_FINANCIAL", version_label="2",
            source_workbook_sha256=definition.source_workbook_sha256,
            actor="test-operator", definition=definition,
            supersedes_version_id=predecessor_id,
        )
        digest = definition.template_sha256.lower()
        approval_ref = "approval-shared-resolve-template"
        scope = {
            "industry_code": "BANK", "report_type_id": "PERIODIC_FINANCIAL",
            "template_id": definition.template_id, "template_version": "2",
            "template_sha256": digest,
        }
        session.add(CanonicalApproval(
            approval_kind="template",
            external_identity=f"{definition.template_id}:2:{digest}",
            approval_ref=approval_ref, is_active=True,
            scope_json=json.dumps(scope, sort_keys=True, separators=(",", ":")),
        ))
        session.flush()
        TemplateLifecycleService(session).approve(
            version.template_version_id, actor="test-operator",
            approval_ref=approval_ref, industry_code="BANK",
        )
        first_version, _ = repository.resolve(
            company_external_id="company-1", report_type_id="PERIODIC_FINANCIAL")
        second_version, _ = repository.resolve(
            company_external_id="company-2", report_type_id="PERIODIC_FINANCIAL")
        assert first_version.template_version_id == second_version.template_version_id
        assert first_version.template_version_id == version.template_version_id



def test_writer_keeps_company_identity_while_reusing_one_bank_template_version(db):
    _engine, factory = db
    with factory.begin() as session:
        industry = session.scalar(select(Industry).where(Industry.industry_code == "BANK"))
        second_company = Company(
            ticker="TST2", company_name="Second Test Bank",
            industry_id=industry.industry_id, codal_symbol="company-2",
        )
        session.add(second_company)
        session.flush()
        session.add(CompanySoftwareLifecycle(
            company_id=second_company.company_id, software_use_start_jalali_year=1404,
            software_use_start_jalali_month=1, software_use_start_jalali_day=1,
        ))
        session.flush()
        session.add(CanonicalShareObservation(
            company_id=second_company.company_id, shares_outstanding=2000,
            effective_jalali_year=1404, effective_jalali_month=1,
            effective_jalali_day=1, recorded_by="test-fixture",
            change_reason="initial test baseline",
        ))
        session.add_all([
            CanonicalApproval(
                approval_kind="company", external_identity="company-2",
                approval_ref="approval-company-2", is_active=True,
                scope_json=json.dumps({"industry_code": "BANK"}, sort_keys=True, separators=(",", ":")),
            ),
            CanonicalIdentityBinding(
                identity_kind="company", external_identity="company-2",
                internal_id=second_company.company_id,
                approval_ref="approval-company-2", is_active=True,
            ),
            CanonicalApproval(
                approval_kind="report_type", external_identity="PERIODIC_FINANCIAL",
                approval_ref="approval-report-type-company-2", is_active=True,
                scope_json=json.dumps({"company_id": "company-2"}, sort_keys=True, separators=(",", ":")),
            ),
            CanonicalApproval(
                approval_kind="report_version", external_identity="bank2-version",
                approval_ref="approval-report-version-company-2", is_active=True,
                scope_json=json.dumps({
                    "company_id": "company-2", "report_type_id": "PERIODIC_FINANCIAL",
                    "report_version_id": "bank2-version",
                }, sort_keys=True, separators=(",", ":")),
            ),
            CanonicalApproval(
                approval_kind="fiscal_year_start_month", external_identity="company-2:1",
                approval_ref="approval-fiscal-company-2", is_active=True,
                scope_json=json.dumps({"company_id": "company-2", "industry_code": "BANK"},
                                      sort_keys=True, separators=(",", ":")),
            ),
            CanonicalCompanyFiscalCalendar(
                company_id=second_company.company_id, fiscal_year_start_month=1,
                source_identity="company-2-approved-calendar",
                approval_ref="approval-fiscal-company-2",
            ),
        ])
        shared_template_version_id = session.scalar(select(
            CompanyTableTemplateVersion.template_version_id).where(
                CompanyTableTemplateVersion.template_id == "template-fixture",
                CompanyTableTemplateVersion.version_label == "1",
            ))

    first_result = write_canonical_plan(
        _plan(), _metadata(), factory,
        template_version_id=shared_template_version_id,
    )
    base_plan = _plan()
    base_fact = base_plan.facts[0]
    changed_refs = []
    for kind, identity, reference in base_fact.approval_references:
        if kind == "company":
            changed_refs.append((kind, "company-2", "approval-company-2"))
        elif kind == "report_type":
            changed_refs.append((kind, identity, "approval-report-type-company-2"))
        elif kind == "report_version":
            changed_refs.append((kind, "bank2-version", "approval-report-version-company-2"))
        else:
            changed_refs.append((kind, identity, reference))
    second_fact = replace(
        base_fact, company_id="company-2", report_id="report-bank2",
        report_version_id="bank2-version", source_identity="source-bank2",
        revision_identity="revision-bank2", approval_references=tuple(changed_refs),
    )
    second_plan = replace(
        base_plan, report_id="report-bank2", report_version_id="bank2-version",
        source_identity="source-bank2", revision_identity="revision-bank2",
        facts=(second_fact,),
    )
    second_result = write_canonical_plan(
        second_plan, _metadata(), factory,
        template_version_id=shared_template_version_id,
    )
    with factory() as session:
        first_version = session.get(CanonicalReportVersion, first_result.report_version_id)
        second_version = session.get(CanonicalReportVersion, second_result.report_version_id)
        first_report = session.get(CanonicalReport, first_version.canonical_report_id)
        second_report = session.get(CanonicalReport, second_version.canonical_report_id)
        assert first_report.company_id != second_report.company_id
        assert first_version.template_version_id == shared_template_version_id
        assert second_version.template_version_id == shared_template_version_id


def test_writer_persists_jalali_ytd_integer_fact_and_exact_provenance(db):
    _engine, factory = db
    result = write_canonical_plan(_plan(), _metadata(), factory)
    assert result.inserted_count == 1
    with factory() as session:
        fact = session.scalar(select(CanonicalFinancialFact))
        period = session.get(CanonicalFinancialPeriod, fact.period_id)
        assert fact.value_integer == 12_000_000
        assert fact.value_conversion_policy == "BANK_MONETARY_MILLION_RIAL_TO_RIAL_V1"
        assert fact.temporal_type == "DURATION" and fact.duration_basis == "YTD"
        assert (period.start_year, period.start_month, period.start_day) == (1404, 1, 1)
        assert period.months_length == 3


def test_writer_rejects_impossible_jalali_date_without_partial_rows(db):
    _engine, factory = db
    plan = _plan()
    invalid = replace(plan.facts[0], period_identity=("DURATION", (1404, 1, 1), (1402, 12, 30)))
    with pytest.raises(CanonicalWriteError, match="JALALI_DATE_INVALID"):
        write_canonical_plan(replace(plan, facts=(invalid,)), _metadata(), factory)
    with factory() as session:
        assert session.query(CanonicalFinancialFact).count() == 0


def test_monthly_activity_ytd_is_not_subject_to_periodic_quarter_alignment(db):
    _engine, factory = db
    with factory.begin() as session:
        shared_kinds = {"company", "industry", "metric", "source_unit", "source_currency", "source_scale"}
        for kind, identity, reference in _approval_rows("version-1", "MONTHLY_ACTIVITY"):
            if kind in shared_kinds or kind == "template":
                continue
            session.add(CanonicalApproval(
                approval_kind=kind, external_identity=identity, approval_ref=reference,
                is_active=True,
                scope_json=json.dumps(_approval_scope(kind, "MONTHLY_ACTIVITY", identity),
                                      sort_keys=True, separators=(",", ":")),
            ))
    plan = _plan(
        report_type_id="MONTHLY_ACTIVITY",
        period_identity=("DURATION", (1404, 1, 1), (1404, 2, 31)),
    )
    result = write_canonical_plan(plan, _metadata(), factory)
    with factory() as session:
        stored = session.scalar(select(CanonicalFinancialFact))
        period = session.get(CanonicalFinancialPeriod, stored.period_id)
        assert result.inserted_count == 1
        assert stored.duration_basis == "YTD"
        assert (period.start_month, period.end_month, period.end_day) == (1, 2, 31)


def test_monthly_activity_ytd_rejects_start_outside_company_fiscal_month(db):
    _engine, factory = db
    with factory.begin() as session:
        shared_kinds = {"company", "industry", "metric", "source_unit", "source_currency", "source_scale"}
        for kind, identity, reference in _approval_rows("version-1", "MONTHLY_ACTIVITY"):
            if kind in shared_kinds or kind == "template":
                continue
            session.add(CanonicalApproval(
                approval_kind=kind, external_identity=identity, approval_ref=reference,
                is_active=True,
                scope_json=json.dumps(_approval_scope(kind, "MONTHLY_ACTIVITY", identity),
                                      sort_keys=True, separators=(",", ":")),
            ))
    plan = _plan(
        report_type_id="MONTHLY_ACTIVITY",
        period_identity=("DURATION", (1404, 2, 1), (1404, 2, 31)),
    )
    with pytest.raises(CanonicalWriteError, match="YTD_START_MISMATCH"):
        write_canonical_plan(plan, _metadata(), factory)
    with factory() as session:
        assert session.query(CanonicalFinancialFact).count() == 0


def test_monthly_activity_ytd_rejects_period_crossing_company_fiscal_year(db):
    _engine, factory = db
    with factory.begin() as session:
        shared_kinds = {"company", "industry", "metric", "source_unit", "source_currency", "source_scale"}
        for kind, identity, reference in _approval_rows("version-1", "MONTHLY_ACTIVITY"):
            if kind in shared_kinds or kind == "template":
                continue
            session.add(CanonicalApproval(
                approval_kind=kind, external_identity=identity, approval_ref=reference,
                is_active=True,
                scope_json=json.dumps(_approval_scope(kind, "MONTHLY_ACTIVITY", identity),
                                      sort_keys=True, separators=(",", ":")),
            ))
    # The start is Farvardin 1, but the end falls in Farvardin of the next
    # fiscal year. Monthly reports do not use quarter alignment, but YTD may
    # never cross the configured twelve-month company fiscal year.
    plan = _plan(
        report_type_id="MONTHLY_ACTIVITY",
        period_identity=("DURATION", (1404, 1, 1), (1405, 1, 31)),
    )
    with pytest.raises(CanonicalWriteError, match="YTD_START_MISMATCH"):
        write_canonical_plan(plan, _metadata(), factory)
    with factory() as session:
        assert session.query(CanonicalFinancialFact).count() == 0


def test_monthly_activity_ytd_fails_closed_without_company_fiscal_calendar(db):
    _engine, factory = db
    with factory.begin() as session:
        shared_kinds = {"company", "industry", "metric", "source_unit", "source_currency", "source_scale"}
        for kind, identity, reference in _approval_rows("version-1", "MONTHLY_ACTIVITY"):
            if kind in shared_kinds or kind == "template":
                continue
            session.add(CanonicalApproval(
                approval_kind=kind, external_identity=identity, approval_ref=reference,
                is_active=True,
                scope_json=json.dumps(_approval_scope(kind, "MONTHLY_ACTIVITY", identity),
                                      sort_keys=True, separators=(",", ":")),
            ))
        session.delete(session.get(CanonicalCompanyFiscalCalendar, 1))
    plan = _plan(
        report_type_id="MONTHLY_ACTIVITY",
        period_identity=("DURATION", (1404, 1, 1), (1404, 2, 31)),
    )
    with pytest.raises(CanonicalWriteError, match="FISCAL_YEAR_START_UNKNOWN"):
        write_canonical_plan(plan, _metadata(), factory)
    with factory() as session:
        assert session.query(CanonicalFinancialFact).count() == 0


def test_periodic_financial_ytd_still_requires_three_six_nine_or_twelve_months(db):
    _engine, factory = db
    plan = _plan(period_identity=("DURATION", (1404, 1, 1), (1404, 2, 31)))
    with pytest.raises(CanonicalWriteError, match="BANK_YTD_PERIOD_ALIGNMENT_INVALID"):
        write_canonical_plan(plan, _metadata(), factory)
    with factory() as session:
        assert session.query(CanonicalFinancialFact).count() == 0


def test_writer_rejects_standalone_duration_for_bank_periodic_report(db):
    _engine, factory = db
    plan = _plan()
    standalone = replace(
        plan.facts[0],
        period_identity=("DURATION", (1404, 4, 1), (1404, 6, 31)),
        duration_basis="STANDALONE",
    )
    with pytest.raises(
        CanonicalWriteError,
        match="BANK_PERIODIC_DURATION_MUST_BE_YTD",
    ):
        write_canonical_plan(replace(plan, facts=(standalone,)), _metadata(), factory)
    with factory() as session:
        assert session.query(CanonicalFinancialFact).count() == 0


def test_writer_accepts_explicit_non_calendar_fiscal_start_and_ytd_period(db):
    _engine, factory = db
    with factory.begin() as session:
        session.add(CanonicalApproval(
            approval_kind="fiscal_year_start_month", external_identity="company-1:7",
            approval_ref="approval-fiscal-start-7", is_active=True,
            scope_json=json.dumps({"company_id": "company-1", "industry_code": "BANK"}, sort_keys=True, separators=(",", ":")),
        ))
        session.flush()
        calendar = session.get(CanonicalCompanyFiscalCalendar, 1)
        calendar.fiscal_year_start_month = 7
        calendar.approval_ref = "approval-fiscal-start-7"
    plan = _plan()
    non_calendar = replace(plan.facts[0],
                           period_identity=("DURATION", (1404, 7, 1), (1404, 9, 30)))
    result = write_canonical_plan(replace(plan, facts=(non_calendar,)), _metadata(), factory)
    with factory() as session:
        period = session.scalar(select(CanonicalFinancialPeriod))
        assert result.inserted_count == 1
        assert (period.start_year, period.start_month, period.end_month) == (1404, 7, 9)


def test_writer_persists_only_approved_blank_zero_fallback_as_fallback(db):
    _engine, factory = db
    with factory.begin() as session:
        session.add(CanonicalApproval(approval_kind="zero_fallback_rule",
                                      external_identity="rule-zero", approval_ref="approval-zero",
                                      is_active=True,
                                      scope_json=json.dumps({"report_type_id": "PERIODIC_FINANCIAL", "metric_id": "metric-sales"}, sort_keys=True, separators=(",", ":"))))
    plan = _plan()
    fact = replace(
        plan.facts[0], source_value_decimal=Decimal(0), value_integer=0,
        value_origin=ValueOrigin.ZERO_FALLBACK, source_value_kind="BLANK",
        approval_references=plan.facts[0].approval_references
        + (("zero_fallback_rule", "rule-zero", "approval-zero"),),
    )
    result = write_canonical_plan(replace(plan, facts=(fact,)), _metadata(), factory)
    with factory() as session:
        stored = session.scalar(select(CanonicalFinancialFact))
        provenance = session.scalar(select(CanonicalFactProvenance))
        assert result.inserted_count == 1
        assert stored.value_state == "ZERO_FALLBACK" and stored.value_integer == 0
        assert provenance.source_value_kind == "BLANK"


def test_identical_version_replay_is_duplicate_and_changed_payload_conflicts(db):
    _engine, factory = db
    first = write_canonical_plan(_plan(), _metadata(), factory)
    replay = write_canonical_plan(_plan(), _metadata(), factory)
    assert replay.inserted_count == 0 and replay.duplicate_count == 1
    with pytest.raises(CanonicalWriteError, match="REPORT_VERSION_CONFLICT"):
        write_canonical_plan(_plan(amount=13), _metadata(), factory)
    with factory() as session:
        assert session.query(CanonicalFinancialFact).count() == 1
        first_audit = session.get(CanonicalIngestionAudit, first.ingestion_id)
        replay_audit = session.get(CanonicalIngestionAudit, replay.ingestion_id)
        assert (first_audit.records_accepted, first_audit.records_duplicate, first_audit.records_rejected) == (1, 0, 0)
        assert (replay_audit.records_accepted, replay_audit.records_duplicate, replay_audit.records_rejected) == (0, 1, 0)


def test_identical_version_replay_rejects_different_report_identity(db):
    _engine, factory = db
    write_canonical_plan(_plan(), _metadata(), factory)
    plan = _plan()
    other_report_id = "different-report"
    conflicting_replay = replace(
        plan,
        report_id=other_report_id,
        facts=tuple(replace(fact, report_id=other_report_id) for fact in plan.facts),
    )

    with pytest.raises(CanonicalWriteError, match="REPORT_VERSION_CONFLICT"):
        write_canonical_plan(conflicting_replay, _metadata(), factory)

    with factory() as session:
        report = session.scalar(select(CanonicalReport))
        versions = session.scalars(select(CanonicalReportVersion)).all()
        facts = session.scalars(select(CanonicalFinancialFact)).all()
        assert report.external_report_id == plan.report_id
        assert len(versions) == 1
        assert len(facts) == 1


def test_identical_version_replay_rejects_different_extraction_owner(db):
    _engine, factory = db
    write_canonical_plan(_plan(), _metadata(), factory)
    plan = _plan()
    conflicting_replay = replace(
        plan,
        facts=tuple(replace(fact, extraction_owner="different-owner") for fact in plan.facts),
    )

    with pytest.raises(CanonicalWriteError, match="REPORT_VERSION_CONFLICT"):
        write_canonical_plan(conflicting_replay, _metadata(), factory)

    with factory() as session:
        assert session.query(CanonicalReportVersion).count() == 1
        assert session.query(CanonicalFinancialFact).count() == 1


@pytest.mark.parametrize(
    ("changed_field", "changed_value"),
    (("revision_identity", "revision-2"), ("source_artifact_sha256", "c" * 64)),
)
def test_identical_version_replay_rejects_changed_revision_or_artifact(db, changed_field, changed_value):
    _engine, factory = db
    write_canonical_plan(_plan(), _metadata(), factory)
    plan = _plan()
    changed_fact = replace(plan.facts[0], **{changed_field: changed_value})
    conflicting_replay = replace(
        plan,
        **{changed_field: changed_value},
        facts=(changed_fact,),
    )

    with pytest.raises(CanonicalWriteError, match="REPORT_VERSION_CONFLICT"):
        write_canonical_plan(conflicting_replay, _metadata(), factory)

    with factory() as session:
        assert session.query(CanonicalReportVersion).count() == 1
        assert session.query(CanonicalFinancialFact).count() == 1


def test_identical_version_replay_rejects_unresolved_supersession_target(db):
    _engine, factory = db
    write_canonical_plan(_plan(), _metadata(), factory)

    conflicting_replay = _plan(supersedes="missing-version")
    with pytest.raises(CanonicalWriteError, match="REPORT_VERSION_CONFLICT"):
        write_canonical_plan(conflicting_replay, _metadata(), factory)

    with factory() as session:
        versions = session.scalars(select(CanonicalReportVersion)).all()
        assert len(versions) == 1
        assert versions[0].supersedes_version_id is None


def test_writer_and_pit_reject_predecessor_from_another_report(db):
    _engine, factory = db
    write_canonical_plan(_plan(), _metadata(), factory)
    foreign_plan = _plan(version="version-3")
    foreign_plan = replace(
        foreign_plan,
        report_id="report-2",
        facts=tuple(replace(fact, report_id="report-2") for fact in foreign_plan.facts),
    )
    write_canonical_plan(foreign_plan, _metadata(), factory)

    correction = _plan(
        version="version-2", source_revision="revision-2", amount=15,
        supersedes="version-3",
    )
    with pytest.raises(CanonicalWriteError, match="SUPERSESSION_TARGET_MISSING"):
        write_canonical_plan(
            correction,
            _metadata(2, datetime(2025, 6, 1, tzinfo=timezone.utc), is_restated=True),
            factory,
        )

    with pytest.raises(CanonicalWriteError, match="REPORT_VERSION_CONFLICT"):
        write_canonical_plan(_plan(supersedes="version-3"), _metadata(), factory)

    with factory() as session:
        first = session.scalar(select(CanonicalReportVersion).where(
            CanonicalReportVersion.external_version_id == "version-1"))
        foreign = session.scalar(select(CanonicalReportVersion).where(
            CanonicalReportVersion.external_version_id == "version-3"))
        first.supersedes_version_id = foreign.canonical_report_version_id
        session.commit()

    with factory() as session:
        with pytest.raises(CanonicalQueryError, match="CANONICAL_SUPERSESSION_LINEAGE_INVALID"):
            load_canonical_financial_facts(
                session, 1, cutoff=datetime(2025, 5, 1, tzinfo=timezone.utc),
            )

    with factory() as session:
        assert session.query(CanonicalReportVersion).count() == 2
        assert session.query(CanonicalFinancialFact).count() == 2


def test_correction_appends_a_report_version_and_pit_uses_publication_time(db):
    _engine, factory = db
    write_canonical_plan(_plan(), _metadata(), factory)
    correction = _plan(version="version-2", source_revision="revision-2", amount=15,
                       supersedes="version-1")
    write_canonical_plan(correction, _metadata(
        2, datetime(2025, 6, 1, tzinfo=timezone.utc), is_restated=True,
    ), factory)
    with factory() as session:
        before = load_canonical_financial_facts(session, 1, cutoff=datetime(2025, 5, 1))
        after = load_canonical_financial_facts(session, 1, cutoff=datetime(2025, 7, 1))
        assert before[0].value_integer == 12_000_000
        assert before[0].value_state == "REPORTED_VALUE"
        assert before[0].value_origin == "SOURCE_REPORTED"
        assert after[0].value_integer == 15_000_000
        assert session.query(CanonicalReportVersion).count() == 2


def test_correction_allows_adding_fact_with_new_period_identity(db):
    _engine, factory = db
    write_canonical_plan(_plan(), _metadata(), factory)
    correction = _plan(
        version="version-2", source_revision="revision-2", amount=15,
        supersedes="version-1",
    )
    added_fact = replace(
        correction.facts[0],
        period_identity=("DURATION", (1404, 1, 1), (1404, 6, 31)),
        source_coordinate="C3",
        source_value_decimal=Decimal(17),
        value_integer=17,
    )

    result = write_canonical_plan(
        replace(correction, facts=(correction.facts[0], added_fact)),
        _metadata(2, datetime(2025, 6, 1, tzinfo=timezone.utc), is_restated=True),
        factory,
    )

    assert result.inserted_count == 2
    with factory() as session:
        versions = session.scalars(select(CanonicalReportVersion).order_by(
            CanonicalReportVersion.version_number,
        )).all()
        assert len(versions) == 2
        assert session.query(CanonicalFinancialFact).filter(
            CanonicalFinancialFact.report_version_id == versions[1].canonical_report_version_id,
        ).count() == 2



def test_writer_rejects_correction_snapshot_that_omits_predecessor_fact(db):
    _engine, factory = db
    initial = _plan()
    additional_fact = replace(
        initial.facts[0],
        period_identity=("DURATION", (1404, 1, 1), (1404, 6, 31)),
        source_coordinate="B3",
    )
    complete_initial = replace(
        initial, facts=(initial.facts[0], additional_fact),
    )
    write_canonical_plan(complete_initial, _metadata(), factory)

    partial_correction = _plan(
        version="version-2", source_revision="revision-2", amount=15,
        supersedes="version-1",
    )
    with pytest.raises(CanonicalWriteError, match="CORRECTION_SNAPSHOT_INCOMPLETE"):
        write_canonical_plan(
            partial_correction,
            _metadata(2, datetime(2025, 6, 1, tzinfo=timezone.utc), is_restated=True),
            factory,
        )

    with factory() as session:
        versions = session.scalars(select(CanonicalReportVersion).order_by(
            CanonicalReportVersion.version_number,
        )).all()
        assert [row.external_version_id for row in versions] == ["version-1"]
        assert session.query(CanonicalFinancialFact).filter(
            CanonicalFinancialFact.report_version_id == versions[0].canonical_report_version_id,
        ).count() == 2


def test_writer_rejects_unresolvable_predecessor_fact_identity(db):
    _engine, factory = db
    write_canonical_plan(_plan(), _metadata(), factory)

    with factory() as session:
        fact = session.scalar(select(CanonicalFinancialFact))
        dimension_set = session.get(CanonicalDimensionSet, fact.dimension_set_id)
        dimension_set.canonical_key = ""
        session.commit()

    with pytest.raises(CanonicalWriteError, match="CORRECTION_SNAPSHOT_IDENTITY_UNRESOLVED"):
        write_canonical_plan(
            _plan(version="version-2", source_revision="revision-2", amount=15,
                  supersedes="version-1"),
            _metadata(2, datetime(2025, 6, 1, tzinfo=timezone.utc), is_restated=True),
            factory,
        )

    with factory() as session:
        assert session.query(CanonicalReportVersion).count() == 1
        assert session.query(CanonicalFinancialFact).count() == 1


def test_writer_rejects_append_after_persisted_predecessor_snapshot_is_damaged(db):
    _engine, factory = db
    initial = _plan()
    additional_fact = replace(
        initial.facts[0],
        period_identity=("DURATION", (1404, 1, 1), (1404, 6, 31)),
        source_coordinate="B3",
    )
    write_canonical_plan(
        replace(initial, facts=(initial.facts[0], additional_fact)),
        _metadata(), factory,
    )
    correction = _plan(
        version="version-2", source_revision="revision-2", amount=15,
        supersedes="version-1",
    )
    correction_additional_fact = replace(
        correction.facts[0],
        period_identity=additional_fact.period_identity,
        source_coordinate="B3",
        source_value_decimal=Decimal(17),
        value_integer=17,
    )
    write_canonical_plan(
        replace(correction, facts=(correction.facts[0], correction_additional_fact)),
        _metadata(2, datetime(2025, 6, 1, tzinfo=timezone.utc), is_restated=True),
        factory,
    )

    with factory() as session:
        stored = session.scalars(select(CanonicalFinancialFact).join(
            CanonicalReportVersion,
            CanonicalReportVersion.canonical_report_version_id
            == CanonicalFinancialFact.report_version_id,
        ).where(
            CanonicalReportVersion.external_version_id == "version-2",
        ).order_by(
            CanonicalFinancialFact.fact_id,
        )).all()
        session.delete(stored[0])
        session.commit()

    third_version = _plan(
        version="version-3", source_revision="revision-3", amount=20,
        supersedes="version-2",
    )
    third_additional_fact = replace(
        third_version.facts[0],
        period_identity=additional_fact.period_identity,
        source_coordinate="B3",
        source_value_decimal=Decimal(22),
        value_integer=22,
    )
    with pytest.raises(CanonicalWriteError, match="CANONICAL_VERSION_SNAPSHOT_INCOMPLETE"):
        write_canonical_plan(
            replace(third_version, facts=(third_version.facts[0], third_additional_fact)),
            _metadata(3, datetime(2025, 7, 1, tzinfo=timezone.utc), is_restated=True),
            factory,
        )

    with factory() as session:
        assert session.query(CanonicalReportVersion).count() == 2


def test_writer_rejects_forked_report_version_supersession(db):
    _engine, factory = db
    write_canonical_plan(_plan(), _metadata(), factory)
    write_canonical_plan(
        _plan(version="version-2", source_revision="revision-2", amount=15,
              supersedes="version-1"),
        _metadata(2, datetime(2025, 6, 1, tzinfo=timezone.utc), is_restated=True),
        factory,
    )
    fork = _plan(version="version-3", source_revision="revision-3", amount=18,
                 supersedes="version-1")
    with pytest.raises(CanonicalWriteError, match="SUPERSESSION_TARGET_ALREADY_SUPERSEDED"):
        write_canonical_plan(
            fork,
            _metadata(3, datetime(2025, 7, 1, tzinfo=timezone.utc)),
            factory,
        )
    with factory() as session:
        versions = session.scalars(select(CanonicalReportVersion).order_by(
            CanonicalReportVersion.version_number,
        )).all()
        assert [row.external_version_id for row in versions] == ["version-1", "version-2"]
        assert versions[1].supersedes_version_id == versions[0].canonical_report_version_id


def test_writer_rejects_blank_supersession_identity_without_creating_version(db):
    _engine, factory = db
    correction = _plan(
        version="version-2", source_revision="revision-2", supersedes="",
    )

    with pytest.raises(CanonicalWriteError, match="SUPERSESSION_IDENTITY_INVALID"):
        write_canonical_plan(
            correction,
            _metadata(2, datetime(2025, 6, 1, tzinfo=timezone.utc)),
            factory,
        )

    with factory() as session:
        assert session.query(CanonicalReport).count() == 0
        assert session.query(CanonicalReportVersion).count() == 0
        assert session.query(CanonicalFinancialFact).count() == 0


def test_writer_rejects_second_root_for_existing_report(db):
    _engine, factory = db
    write_canonical_plan(_plan(), _metadata(), factory)

    with pytest.raises(
        CanonicalWriteError,
        match="CANONICAL_SUPERSESSION_LINEAGE_DISCONNECTED",
    ):
        write_canonical_plan(
            _plan(version="version-2", source_revision="revision-2", amount=15),
            _metadata(2, datetime(2025, 6, 1, tzinfo=timezone.utc)),
            factory,
        )

    with factory() as session:
        assert session.query(CanonicalReportVersion).count() == 1
        assert session.query(CanonicalFinancialFact).count() == 1


@pytest.mark.parametrize("identity_kind", ("period", "dimension_set"))
def test_writer_rejects_correction_when_predecessor_identity_row_is_missing(
    db, identity_kind,
):
    engine, factory = db
    write_canonical_plan(_plan(), _metadata(), factory)
    with factory() as session:
        fact = session.scalar(select(CanonicalFinancialFact))
        identity_id = (fact.period_id if identity_kind == "period"
                       else fact.dimension_set_id)

    table_name = ("canonical_financial_periods" if identity_kind == "period"
                  else "canonical_dimension_sets")
    column_name = "period_id" if identity_kind == "period" else "dimension_set_id"
    # Simulate direct-SQL corruption in this isolated database while leaving
    # production foreign-key constraints untouched.
    with engine.connect() as connection:
        connection.exec_driver_sql("PRAGMA foreign_keys=OFF")
        try:
            connection.execute(
                text(f"DELETE FROM {table_name} WHERE {column_name} = :identity_id"),
                {"identity_id": identity_id},
            )
            connection.commit()
        finally:
            connection.exec_driver_sql("PRAGMA foreign_keys=ON")

    expected_error = (
        "CANONICAL_FACT_SCOPE_INVALID" if identity_kind == "period"
        else "CORRECTION_SNAPSHOT_IDENTITY_UNRESOLVED"
    )
    with pytest.raises(CanonicalWriteError, match=expected_error):
        write_canonical_plan(
            _plan(version="version-2", source_revision="revision-2", amount=15,
                  supersedes="version-1"),
            _metadata(2, datetime(2025, 6, 1, tzinfo=timezone.utc), is_restated=True),
            factory,
        )

    with factory() as session:
        assert session.query(CanonicalReportVersion).count() == 1


@pytest.mark.parametrize(
    ("corruption", "error_code"),
    (("fork", "CANONICAL_SUPERSESSION_LINEAGE_FORKED"),
     ("cycle", "CANONICAL_SUPERSESSION_LINEAGE_CYCLE")),
)
def test_writer_rejects_new_version_when_existing_report_lineage_is_corrupt(
    db, corruption, error_code,
):
    _engine, factory = db
    write_canonical_plan(_plan(), _metadata(), factory)
    write_canonical_plan(
        _plan(version="version-2", source_revision="revision-2", amount=15,
              supersedes="version-1"),
        _metadata(2, datetime(2025, 6, 1, tzinfo=timezone.utc), is_restated=True),
        factory,
    )
    write_canonical_plan(
        _plan(version="version-3", source_revision="revision-3", amount=18,
              supersedes="version-2"),
        _metadata(3, datetime(2025, 7, 1, tzinfo=timezone.utc)),
        factory,
    )

    with factory() as session:
        first = session.scalar(select(CanonicalReportVersion).where(
            CanonicalReportVersion.external_version_id == "version-1"))
        third = session.scalar(select(CanonicalReportVersion).where(
            CanonicalReportVersion.external_version_id == "version-3"))
        if corruption == "fork":
            third.supersedes_version_id = first.canonical_report_version_id
        else:
            first.supersedes_version_id = third.canonical_report_version_id
        session.commit()

    with pytest.raises(CanonicalWriteError, match=error_code):
        write_canonical_plan(
            _plan(version="version-3", source_revision="revision-3", amount=18,
                  supersedes="version-2"),
            _metadata(3, datetime(2025, 7, 1, tzinfo=timezone.utc)),
            factory,
        )

    with factory() as session:
        assert session.query(CanonicalReportVersion).count() == 3
        assert session.query(CanonicalReportVersion).filter(
            CanonicalReportVersion.external_version_id == "version-3",
        ).count() == 1


def test_pit_reader_rejects_forked_supersession_lineage_from_direct_sql_state(db):
    _engine, factory = db
    write_canonical_plan(_plan(), _metadata(), factory)
    write_canonical_plan(
        _plan(version="version-2", source_revision="revision-2", amount=15,
              supersedes="version-1"),
        _metadata(2, datetime(2025, 6, 1, tzinfo=timezone.utc), is_restated=True),
        factory,
    )
    write_canonical_plan(
        _plan(version="version-3", source_revision="revision-3", amount=18,
              supersedes="version-2"),
        _metadata(3, datetime(2025, 7, 1, tzinfo=timezone.utc)),
        factory,
    )

    with factory() as session:
        first = session.scalar(select(CanonicalReportVersion).where(
            CanonicalReportVersion.external_version_id == "version-1"))
        third = session.scalar(select(CanonicalReportVersion).where(
            CanonicalReportVersion.external_version_id == "version-3"))
        third.supersedes_version_id = first.canonical_report_version_id
        session.commit()

    with factory() as session:
        with pytest.raises(CanonicalQueryError, match="CANONICAL_SUPERSESSION_LINEAGE_FORKED"):
            load_canonical_financial_facts(session, 1, cutoff=datetime(2025, 8, 1))


def test_pit_reader_rejects_persisted_report_with_two_roots(db):
    _engine, factory = db
    write_canonical_plan(_plan(), _metadata(), factory)
    write_canonical_plan(
        _plan(version="version-2", source_revision="revision-2", amount=15,
              supersedes="version-1"),
        _metadata(2, datetime(2025, 6, 1, tzinfo=timezone.utc), is_restated=True),
        factory,
    )

    with factory.begin() as session:
        second = session.scalar(select(CanonicalReportVersion).where(
            CanonicalReportVersion.external_version_id == "version-2",
        ))
        second.supersedes_version_id = None

    with factory() as session:
        with pytest.raises(
            CanonicalQueryError,
            match="CANONICAL_SUPERSESSION_LINEAGE_DISCONNECTED",
        ):
            load_canonical_financial_facts(session, 1, cutoff=datetime(2025, 7, 1))



def test_pit_reader_rejects_future_fork_outside_cutoff(db):
    _engine, factory = db
    write_canonical_plan(_plan(), _metadata(), factory)
    write_canonical_plan(
        _plan(version="version-2", source_revision="revision-2", amount=15,
              supersedes="version-1"),
        _metadata(2, datetime(2025, 6, 1, tzinfo=timezone.utc), is_restated=True),
        factory,
    )
    write_canonical_plan(
        _plan(version="version-3", source_revision="revision-3", amount=18,
              supersedes="version-2"),
        _metadata(3, datetime(2025, 7, 1, tzinfo=timezone.utc)),
        factory,
    )

    with factory() as session:
        first = session.scalar(select(CanonicalReportVersion).where(
            CanonicalReportVersion.external_version_id == "version-1"))
        third = session.scalar(select(CanonicalReportVersion).where(
            CanonicalReportVersion.external_version_id == "version-3"))
        third.supersedes_version_id = first.canonical_report_version_id
        session.commit()

    with factory() as session:
        with pytest.raises(CanonicalQueryError, match="CANONICAL_SUPERSESSION_LINEAGE_FORKED"):
            load_canonical_financial_facts(
                session, 1, cutoff=datetime(2025, 6, 15, tzinfo=timezone.utc),
            )


def test_pit_reader_rejects_future_cycle_outside_cutoff(db):
    _engine, factory = db
    write_canonical_plan(_plan(), _metadata(), factory)
    write_canonical_plan(
        _plan(version="version-2", source_revision="revision-2", amount=15,
              supersedes="version-1"),
        _metadata(2, datetime(2025, 6, 1, tzinfo=timezone.utc), is_restated=True),
        factory,
    )

    with factory() as session:
        first = session.scalar(select(CanonicalReportVersion).where(
            CanonicalReportVersion.external_version_id == "version-1"))
        second = session.scalar(select(CanonicalReportVersion).where(
            CanonicalReportVersion.external_version_id == "version-2"))
        first.supersedes_version_id = second.canonical_report_version_id
        session.commit()

    with factory() as session:
        with pytest.raises(CanonicalQueryError, match="CANONICAL_SUPERSESSION_LINEAGE_CYCLE"):
            load_canonical_financial_facts(
                session, 1, cutoff=datetime(2025, 5, 1, tzinfo=timezone.utc),
            )


def test_pit_quality_order_prefers_audited_initial_over_later_unaudited_restatement(db):
    _engine, factory = db
    write_canonical_plan(_plan(), _metadata(), factory)
    correction = _plan(version="version-2", source_revision="revision-2", amount=15,
                       supersedes="version-1")
    write_canonical_plan(correction, _metadata(
        2, datetime(2025, 6, 1, tzinfo=timezone.utc), is_restated=True,
    ), factory)
    audited = _plan(version="version-3", source_revision="revision-3", amount=18,
                    supersedes="version-2")
    write_canonical_plan(audited, _metadata(
        3, datetime(2025, 7, 1, tzinfo=timezone.utc), is_audited=True,
    ), factory)
    with factory() as session:
        rows = load_canonical_financial_facts(session, 1, cutoff=datetime(2025, 8, 1))
        assert rows[0].value_integer == 18_000_000
        assert rows[0].is_audited is True and rows[0].is_restated is False


def test_canonical_query_fails_closed_on_unresolved_version_tie(db):
    _engine, factory = db
    publication = datetime(2025, 4, 1, tzinfo=timezone.utc)
    write_canonical_plan(_plan(), _metadata(publication=publication), factory)
    write_canonical_plan(
        _plan(version="version-2", source_revision="revision-2", amount=15,
              supersedes="version-1"),
        _metadata(2, publication=publication), factory,
    )
    with factory() as session:
        with pytest.raises(CanonicalQueryError, match="CANONICAL_VERSION_AMBIGUOUS"):
            load_canonical_financial_facts(
                session, 1, cutoff=datetime(2025, 5, 1),
            )


def test_canonical_query_fails_closed_instead_of_falling_back_from_empty_newer_version(db):
    _engine, factory = db
    write_canonical_plan(_plan(), _metadata(), factory)
    second = _plan(version="version-2", source_revision="revision-2", amount=15,
                   supersedes="version-1")
    write_canonical_plan(second, _metadata(2, datetime(2025, 6, 1)), factory)

    with factory() as session:
        newer_version = session.scalar(select(CanonicalReportVersion).where(
            CanonicalReportVersion.external_version_id == "version-2"))
        newer_fact = session.scalar(select(CanonicalFinancialFact).where(
            CanonicalFinancialFact.report_version_id == newer_version.canonical_report_version_id))
        provenance = session.scalar(select(CanonicalFactProvenance).where(
            CanonicalFactProvenance.fact_id == newer_fact.fact_id))
        session.delete(provenance)
        session.delete(newer_fact)
        session.commit()

    with factory() as session:
        with pytest.raises(CanonicalQueryError, match="CANONICAL_VERSION_SNAPSHOT_INCOMPLETE"):
            load_canonical_financial_facts(
                session, 1, cutoff=datetime(2025, 7, 1),
            )


def test_canonical_query_rejects_partial_correction_snapshot(db):
    _engine, factory = db
    initial = _plan()
    additional_fact = replace(
        initial.facts[0],
        period_identity=("DURATION", (1404, 1, 1), (1404, 6, 31)),
        source_coordinate="B3",
    )
    write_canonical_plan(
        replace(initial, facts=(initial.facts[0], additional_fact)),
        _metadata(), factory,
    )
    correction = _plan(
        version="version-2", source_revision="revision-2", amount=15,
        supersedes="version-1",
    )
    correction_additional_fact = replace(
        correction.facts[0],
        period_identity=additional_fact.period_identity,
        source_coordinate="B3",
        source_value_decimal=Decimal(17),
        value_integer=17,
    )
    write_canonical_plan(
        replace(correction, facts=(correction.facts[0], correction_additional_fact)),
        _metadata(2, datetime(2025, 6, 1, tzinfo=timezone.utc), is_restated=True),
        factory,
    )

    with factory() as session:
        newer = session.scalar(select(CanonicalReportVersion).where(
            CanonicalReportVersion.external_version_id == "version-2"))
        newer_facts = session.scalars(select(CanonicalFinancialFact).where(
            CanonicalFinancialFact.report_version_id == newer.canonical_report_version_id,
        )).all()
        assert len(newer_facts) == 2
        session.delete(newer_facts[0])
        session.commit()

    with factory() as session:
        with pytest.raises(CanonicalQueryError, match="CANONICAL_VERSION_SNAPSHOT_INCOMPLETE"):
            load_canonical_financial_facts(
                session, 1, cutoff=datetime(2025, 7, 1),
            )


def test_canonical_query_rejects_fact_provenance_from_another_version(db):
    _engine, factory = db
    write_canonical_plan(_plan(), _metadata(), factory)

    with factory() as session:
        provenance = session.scalar(select(CanonicalFactProvenance))
        provenance.source_identity = "different-source"
        session.commit()

    with factory() as session:
        with pytest.raises(CanonicalQueryError, match="CANONICAL_FACT_PROVENANCE_VERSION_MISMATCH"):
            load_canonical_financial_facts(
                session, 1, cutoff=datetime(2025, 5, 1),
            )


def test_canonical_query_fails_closed_when_two_logical_reports_claim_same_fact_identity(db):
    _engine, factory = db
    write_canonical_plan(_plan(), _metadata(), factory)
    second_version_id = "report-2-version-1"
    second_approval_ref = "approval-report-2-version-1"
    with factory.begin() as session:
        session.add(CanonicalApproval(
            approval_kind="report_version",
            external_identity=second_version_id,
            approval_ref=second_approval_ref,
            is_active=True,
            scope_json=json.dumps(
                _approval_scope("report_version", "PERIODIC_FINANCIAL", second_version_id),
                sort_keys=True, separators=(",", ":"),
            ),
        ))
    second_base = _plan(version=second_version_id, source_revision="revision-2")
    second = replace(
        second_base,
        report_id="report-2",
        report_version_id="report-2-version-1",
        facts=tuple(replace(
            fact,
            report_id="report-2",
            report_version_id="report-2-version-1",
        ) for fact in second_base.facts),
    )
    write_canonical_plan(second, _metadata(), factory)

    with factory() as session:
        with pytest.raises(CanonicalQueryError, match="CANONICAL_REPORT_IDENTITY_AMBIGUOUS"):
            load_canonical_financial_facts(
                session, 1, cutoff=datetime(2025, 5, 1),
            )


def test_generate_forecast_runs_real_canonical_query_adapter_and_service(db, monkeypatch):
    """Exercise the real SQLite read path through the Forecast service boundary."""
    _engine, factory = db
    import jdatetime

    keys = ("REVENUE", "OPERATING_PROFIT", "NET_PROFIT", "TOTAL_EQUITY")
    versions = {}
    with factory.begin() as session:
        company_id = session.scalar(select(Company.company_id).where(
            Company.codal_symbol == "company-1"))
        bank_industry_id = session.scalar(select(Industry.industry_id).where(
            Industry.industry_code == "BANK"))
        other_company = Company(
            ticker="TST2", company_name="Second Test Bank", industry_id=bank_industry_id,
            codal_symbol="company-2",
        )
        session.add(other_company)
        session.flush()
        other_company_id = other_company.company_id
        session.add_all([
            CanonicalApproval(
                approval_kind="company", external_identity="company-2",
                approval_ref="integration-company-2", is_active=True,
                scope_json=json.dumps({"industry_code": "BANK"}, sort_keys=True,
                                      separators=(",", ":")),
            ),
            CanonicalApproval(
                approval_kind="fiscal_year_start_month", external_identity="company-2:1",
                approval_ref="integration-fiscal-2", is_active=True,
                scope_json=json.dumps({"company_id": "company-2", "industry_code": "BANK"},
                                      sort_keys=True, separators=(",", ":")),
            ),
            CanonicalIdentityBinding(
                identity_kind="company", external_identity="company-2",
                internal_id=other_company_id, approval_ref="integration-company-2", is_active=True,
            ),
            CanonicalCompanyFiscalCalendar(
                company_id=other_company_id, fiscal_year_start_month=1,
                source_identity="integration-company-2-calendar",
                approval_ref="integration-fiscal-2",
            ),
        ])
        metrics = {}
        for key in keys:
            metric = FinancialMetric(
                metric_code="IT_" + key, metric_name="Integration " + key,
                category="BANK", flow_or_stock="STOCK" if key == "TOTAL_EQUITY" else "FLOW",
            )
            session.add(metric)
            session.flush()
            metrics[key] = metric.metric_id
            external_identity = "integration-metric:" + key
            approval_ref = "integration-approval:" + key
            session.add(CanonicalApproval(
                approval_kind="metric", external_identity=external_identity,
                approval_ref=approval_ref, is_active=True,
                scope_json=json.dumps({"industry_code": "BANK"}, sort_keys=True,
                                      separators=(",", ":")),
            ))
            session.add(CanonicalIdentityBinding(
                identity_kind="metric", external_identity=external_identity,
                internal_id=metric.metric_id, approval_ref=approval_ref, is_active=True,
            ))
        session.flush()

        report = CanonicalReport(
            external_report_id="forecast-integration-report", company_id=company_id,
            report_type_id="PERIODIC_FINANCIAL", title="Synthetic integration report",
        )
        dimension_set = CanonicalDimensionSet(canonical_key="forecast-integration-empty-dimensions")
        session.add_all([report, dimension_set])
        session.flush()
        dimension_set_id = dimension_set.dimension_set_id

        periods_by_month = {}
        for month, day in ((3, 31), (6, 31), (9, 30)):
            duration_period = CanonicalFinancialPeriod(
                company_id=company_id, temporal_type="DURATION",
                start_year=1404, start_month=1, start_day=1,
                end_year=1404, end_month=month, end_day=day, months_length=month,
            )
            instant_period = CanonicalFinancialPeriod(
                company_id=company_id, temporal_type="INSTANT",
                start_year=1404, start_month=month, start_day=day,
                end_year=1404, end_month=month, end_day=day, months_length=0,
            )
            session.add_all([duration_period, instant_period])
            session.flush()
            periods_by_month[month] = (duration_period, instant_period)
        q1_duration_period_id = periods_by_month[3][0].period_id

        version_specs = (
            ("version-1", 1, datetime(2025, 3, 1), False, False, 100),
            ("version-2", 2, datetime(2025, 4, 1), True, True, 110),
            # This higher-quality row is deliberately outside the PIT cutoff.
            ("version-3", 3, datetime(2025, 5, 1), True, True, 999),
        )
        for external_id, number, publication, audited, restated, amount in version_specs:
            version = CanonicalReportVersion(
                canonical_report_id=report.canonical_report_id,
                external_version_id="forecast-integration-" + external_id,
                supersedes_version_id=(
                    versions.get(f"version-{number - 1}")
                    if number > 1 else None
                ),
                version_number=number, publication_datetime=publication,
                is_audited=audited, is_restated=restated,
                scenario_approval_ref="approval-scenario-actual",
                source_identity="forecast-integration-source",
                revision_identity="forecast-integration-" + external_id,
                source_artifact_sha256=("c" if number == 1 else "d" if number == 2 else "e") * 64,
                extraction_standard_id="standard-v1",
                extraction_standard_approval_ref="approval-standard-v1",
                template_id="template-fixture", template_version="1",
                template_sha256="b" * 64, template_approval_ref="approval-template",
                extraction_owner="integration-test",
            )
            session.add(version)
            session.flush()
            versions[external_id] = version.canonical_report_version_id

            for month, day, base in ((3, 31, amount), (6, 31, amount * 2), (9, 30, amount * 3)):
                duration_period, instant_period = periods_by_month[month]
                values = {
                    "REVENUE": base,
                    "OPERATING_PROFIT": base // 5,
                    "NET_PROFIT": base // 10,
                    "TOTAL_EQUITY": base * 2,
                }
                for key, value in values.items():
                    period = instant_period if key == "TOTAL_EQUITY" else duration_period
                    fact = CanonicalFinancialFact(
                        report_version_id=version.canonical_report_version_id,
                        period_id=period.period_id, metric_id=metrics[key],
                        dimension_set_id=dimension_set.dimension_set_id,
                        temporal_type=period.temporal_type,
                        duration_basis=None if key == "TOTAL_EQUITY" else "YTD",
                        value_integer=value * 1_000_000,
                        value_conversion_policy="BANK_MONETARY_MILLION_RIAL_TO_RIAL_V1",
                        value_state="REPORTED_VALUE",
                        value_origin="SOURCE_REPORTED", source_unit="unit-rial",
                        source_currency="currency-irr", source_scale="scale-unit",
                        scenario="ACTUAL",
                    )
                    session.add(fact)
                    session.flush()
                    session.add(CanonicalFactProvenance(
                        fact_id=fact.fact_id, source_identity=version.source_identity,
                        revision_identity=version.revision_identity,
                        source_artifact_sha256=version.source_artifact_sha256,
                        worksheet_ordinal=1, worksheet_name="Annual",
                        source_coordinate=f"{key}:{month}", source_value_kind="PRESENT_TEXT",
                        extraction_owner="integration-test", source_decimal_text=str(value),
                        source_token=str(value), approval_references_json="[]",
                    ))

        # The common fixture baseline is recorded before the PIT cutoff;
        # do not insert a duplicate observation for the same effective date.
        target_start = jdatetime.date(1404, 7, 1).togregorian()
        target_end = jdatetime.date(1404, 9, 30).togregorian()
        target_period = FinancialPeriod(
            company_id=company_id, period_type="QUARTER",
            start_date=target_start, end_date=target_end,
            fiscal_year=1404, fiscal_quarter=3, months_length=3, is_ytd=False,
        )
        session.add(target_period)
        other_target_period = FinancialPeriod(
            company_id=other_company_id, period_type="QUARTER",
            start_date=target_start, end_date=target_end,
            fiscal_year=1404, fiscal_quarter=3, months_length=3, is_ytd=False,
        )
        session.add(other_target_period)
        session.flush()
        forecast_period_id = target_period.period_id
        other_forecast_period_id = other_target_period.period_id

    bindings = {
        key: CanonicalMetricBinding(
            input_key=key, metric_id=metrics[key],
            temporal_type="INSTANT" if key == "TOTAL_EQUITY" else "DURATION",
            source_unit="unit-rial", source_currency="currency-irr",
            source_scale="scale-unit", duration_basis=None if key == "TOTAL_EQUITY" else "YTD",
            duration_aggregation=None if key == "TOTAL_EQUITY" else "ADDITIVE_YTD",
        )
        for key in keys
    }
    captured = {}
    actual_legacy_facts = forecast_service.load_financial_facts
    actual_legacy_periods = forecast_service.load_financial_fact_periods
    actual_legacy_shares = forecast_service.load_share_history

    def fail_legacy(*_args, **_kwargs):
        pytest.fail("Canonical service attempted a legacy financial/share read")

    monkeypatch.setattr(forecast_service, "load_financial_facts", fail_legacy)
    monkeypatch.setattr(forecast_service, "load_financial_fact_periods", fail_legacy)
    monkeypatch.setattr(forecast_service, "load_share_history", fail_legacy)

    def capture_engine(_self, company_id_arg, period_id_arg, industry_code, context, **kwargs):
        captured.update({"company_id": company_id_arg, "period_id": period_id_arg,
                         "industry_code": industry_code, "context": context,
                         "kwargs": kwargs})
        chains = [SimpleNamespace(assumptions={}) for _ in range(3)]
        return SimpleNamespace(
            assumptions={},
            scenario_forecasts=SimpleNamespace(bear=chains[0], base=chains[1], bull=chains[2]),
        )

    monkeypatch.setattr(forecast_service.ForecastEngine, "generate_forecast", capture_engine)
    cutoff = datetime(2025, 4, 15, tzinfo=timezone.utc)

    def run_service(selected_bindings=bindings, selected_company_id=company_id,
                    selected_period_id=forecast_period_id):
        with factory() as session:
            return forecast_service.generate_forecast(
                session, selected_company_id, selected_period_id, trend_result=None,
                data_cutoff_datetime=cutoff, calculation_timestamp=cutoff,
                canonical_metric_bindings=selected_bindings,
                canonical_target_period_start_jalali=(1404, 7, 1),
                canonical_target_period_end_jalali=(1404, 9, 30),
            )

    forecast_result = run_service()
    share_audit = forecast_result.assumptions["canonical_share_history"]
    assert share_audit["window_start_jalali"] == (1404, 7, 1)
    assert share_audit["window_end_jalali"] == (1404, 9, 30)

    context = captured["context"]
    refs = context["input_refs"]
    assert captured["industry_code"] == "BANK"
    assert captured["period_id"] == forecast_period_id
    assert context["recent_run_rate_revenue"] == 110_000_000
    assert context["forecast_weighted_average_shares"] == 1_000
    assert {ref.source for ref in refs if ref.fact_key in keys} == {"canonical_financial_facts"}
    assert any(ref.source == "derived_from_canonical_financial_facts" for ref in refs)
    derived_operating_ref = next(
        ref for ref in refs if ref.fact_key == "DERIVED_OPERATING_MARGIN"
    )
    assert derived_operating_ref.available_at == datetime(2025, 4, 1)
    assert len(derived_operating_ref.source_refs) == 4
    assert all(":source:forecast-integration-source:revision:forecast-integration-version-2:coordinate:" in source_ref
               for source_ref in derived_operating_ref.source_refs)
    assert {ref.source for ref in refs if ref.source == "canonical_share_history"} == {
        "canonical_share_history",
    }
    financial_refs = [ref for ref in refs if ref.source == "canonical_financial_facts"]
    assert financial_refs
    assert versions["version-2"] in {ref.report_version_id for ref in financial_refs}
    assert versions["version-3"] not in {ref.report_version_id for ref in financial_refs}
    assert all(ref.available_at is not None and ref.available_at <= cutoff.replace(tzinfo=None)
               for ref in financial_refs)
    assert all(ref.source_refs and all(item.startswith("canonical_report_version:")
                                       for item in ref.source_refs)
               for ref in financial_refs)
    assert any(":source:forecast-integration-source:revision:forecast-integration-version-2:coordinate:" in source_ref
               for ref in financial_refs for source_ref in ref.source_refs)
    assert all(ref.source != "normalized_financial_facts" for ref in refs)

    with pytest.raises(CanonicalReadError, match="CANONICAL_STAGE5_MAPPING_INCOMPLETE"):
        run_service({key: value for key, value in bindings.items() if key != "TOTAL_EQUITY"})
    # The SQL company filter prevents one bank's canonical facts from leaking
    # into another bank's service result.
    with pytest.raises(CanonicalReadError, match="CANONICAL_FACTS_MISSING"):
        run_service(selected_company_id=other_company_id,
                    selected_period_id=other_forecast_period_id)

    def copy_snapshot(session, source_version_id, target_version, *, zero_fallback=False):
        source_facts = session.scalars(select(CanonicalFinancialFact).where(
            CanonicalFinancialFact.report_version_id == source_version_id,
        ).order_by(CanonicalFinancialFact.fact_id)).all()
        for index, source_fact in enumerate(source_facts):
            source_provenance = session.scalar(select(CanonicalFactProvenance).where(
                CanonicalFactProvenance.fact_id == source_fact.fact_id,
            ))
            assert source_provenance is not None
            use_zero_fallback = zero_fallback and index == 0
            copied_fact = CanonicalFinancialFact(
                report_version_id=target_version.canonical_report_version_id,
                period_id=source_fact.period_id, metric_id=source_fact.metric_id,
                dimension_set_id=source_fact.dimension_set_id,
                temporal_type=source_fact.temporal_type,
                duration_basis=source_fact.duration_basis,
                value_integer=0 if use_zero_fallback else source_fact.value_integer,
                value_conversion_policy=source_fact.value_conversion_policy,
                value_state="ZERO_FALLBACK" if use_zero_fallback else source_fact.value_state,
                value_origin="ZERO_FALLBACK" if use_zero_fallback else source_fact.value_origin,
                source_unit=source_fact.source_unit,
                source_currency=source_fact.source_currency,
                source_scale=source_fact.source_scale, scenario=source_fact.scenario,
            )
            session.add(copied_fact)
            session.flush()
            session.add(CanonicalFactProvenance(
                fact_id=copied_fact.fact_id,
                source_identity=target_version.source_identity,
                revision_identity=target_version.revision_identity,
                source_artifact_sha256=target_version.source_artifact_sha256,
                worksheet_ordinal=source_provenance.worksheet_ordinal,
                worksheet_name=source_provenance.worksheet_name,
                source_coordinate=source_provenance.source_coordinate,
                source_value_kind=("BLANK" if use_zero_fallback
                                   else source_provenance.source_value_kind),
                extraction_owner=source_provenance.extraction_owner,
                source_decimal_text=("0" if use_zero_fallback
                                     else source_provenance.source_decimal_text),
                source_token=(None if use_zero_fallback else source_provenance.source_token),
                approval_references_json=source_provenance.approval_references_json,
            ))

    # The same service path fails closed when two rows tie on every approved
    # business-priority field; the database ID cannot select a winner.
    with factory.begin() as session:
        tie_version = CanonicalReportVersion(
            canonical_report_id=session.scalar(select(CanonicalReport.canonical_report_id).where(
                CanonicalReport.external_report_id == "forecast-integration-report")),
            external_version_id="forecast-integration-tie-version", version_number=4,
            supersedes_version_id=versions["version-3"],
            publication_datetime=datetime(2025, 5, 1), is_audited=True, is_restated=True,
            scenario_approval_ref="approval-scenario-actual",
            source_identity="forecast-integration-tie-source",
            revision_identity="forecast-integration-tie-revision",
            source_artifact_sha256="a" * 64, extraction_standard_id="standard-v1",
            extraction_standard_approval_ref="approval-standard-v1",
            template_id="template-fixture", template_version="1",
            template_sha256="b" * 64, template_approval_ref="approval-template",
            extraction_owner="integration-test",
        )
        session.add(tie_version)
        session.flush()
        copy_snapshot(session, versions["version-3"], tie_version)
    cutoff = datetime(2025, 5, 15, tzinfo=timezone.utc)
    with pytest.raises(CanonicalQueryError, match="CANONICAL_VERSION_AMBIGUOUS"):
        run_service()

    with factory.begin() as session:
        removed_version_ids = (versions["version-3"], tie_version.canonical_report_version_id)
        session.query(CanonicalFactProvenance).filter(
            CanonicalFactProvenance.fact_id.in_(select(CanonicalFinancialFact.fact_id).where(
                CanonicalFinancialFact.report_version_id.in_(removed_version_ids),
            )),
        ).delete(synchronize_session=False)
        session.query(CanonicalFinancialFact).filter(
            CanonicalFinancialFact.report_version_id.in_(removed_version_ids),
        ).delete(synchronize_session=False)
        session.query(CanonicalReportVersion).filter(
            CanonicalReportVersion.canonical_report_version_id.in_(removed_version_ids),
        ).delete(synchronize_session=False)
        fallback_version = CanonicalReportVersion(
            canonical_report_id=session.scalar(select(CanonicalReport.canonical_report_id).where(
                CanonicalReport.external_report_id == "forecast-integration-report")),
            external_version_id="forecast-integration-fallback-version", version_number=5,
            supersedes_version_id=versions["version-2"],
            publication_datetime=datetime(2025, 4, 10), is_audited=True, is_restated=True,
            scenario_approval_ref="approval-scenario-actual",
            source_identity="forecast-integration-fallback-source",
            revision_identity="forecast-integration-fallback-revision",
            source_artifact_sha256="b" * 64, extraction_standard_id="standard-v1",
            extraction_standard_approval_ref="approval-standard-v1",
            template_id="template-fixture", template_version="1",
            template_sha256="b" * 64, template_approval_ref="approval-template",
            extraction_owner="integration-test",
        )
        session.add(fallback_version)
        session.flush()
        copy_snapshot(
            session, versions["version-2"], fallback_version, zero_fallback=True,
        )
    with pytest.raises(CanonicalReadError, match="CANONICAL_ZERO_FALLBACK_UNSUPPORTED"):
        run_service()

    with factory.begin() as session:
        session.query(CanonicalFactProvenance).delete(synchronize_session=False)
        session.query(CanonicalFinancialFact).delete(synchronize_session=False)
    with pytest.raises(CanonicalQueryError, match="CANONICAL_VERSION_SNAPSHOT_INCOMPLETE"):
        run_service()

    # No bindings preserve the legacy default. These are the actual legacy
    # service readers, wrapped only to prove dispatch and then delegated to.
    legacy_calls = []
    legacy_facts = actual_legacy_facts
    legacy_periods = actual_legacy_periods
    legacy_shares = actual_legacy_shares

    def track_legacy(name, function):
        def tracked(*args, **kwargs):
            legacy_calls.append(name)
            return function(*args, **kwargs)
        return tracked

    monkeypatch.setattr(forecast_service, "load_financial_facts",
                        track_legacy("facts", legacy_facts))
    monkeypatch.setattr(forecast_service, "load_financial_fact_periods",
                        track_legacy("periods", legacy_periods))
    monkeypatch.setattr(forecast_service, "load_share_history",
                        track_legacy("shares", legacy_shares))
    with factory() as session:
        forecast_service.generate_forecast(
            session, company_id, forecast_period_id, trend_result=None,
            data_cutoff_datetime=cutoff, calculation_timestamp=cutoff,
        )
    # Canonical share observations take precedence over the legacy
    # ShareCountHistory/CorporateAction reader, even in default financial mode.
    assert legacy_calls == ["facts", "periods"]


def test_canonical_read_query_supports_explicit_report_type_filter(db):
    _engine, factory = db
    write_canonical_plan(_plan(), _metadata(), factory)
    with factory() as session:
        periodic = load_canonical_financial_facts(
            session, 1, cutoff=datetime(2025, 5, 1),
            report_type_id="PERIODIC_FINANCIAL",
        )
        monthly = load_canonical_financial_facts(
            session, 1, cutoff=datetime(2025, 5, 1),
            report_type_id="MONTHLY_ACTIVITY",
        )
    assert len(periodic) == 1 and periodic[0].report_type_id == "PERIODIC_FINANCIAL"
    assert monthly == []


def test_stage5_loader_requires_approved_company_calendar_and_metric_bindings(db):
    _engine, factory = db
    write_canonical_plan(_plan(), _metadata(), factory)
    with factory() as session:
        company_id = session.scalar(select(Company.company_id))
        revenue_id = session.scalar(select(FinancialMetric.metric_id).where(
            FinancialMetric.metric_code == "BANK_REV"
        ))
        ids = {"REVENUE": revenue_id}
        for key, code, flow_or_stock in (
            ("OPERATING_PROFIT", "BANK_OP", "FLOW"),
            ("NET_PROFIT", "BANK_NET", "FLOW"),
            ("TOTAL_EQUITY", "BANK_EQ", "STOCK"),
        ):
            metric = FinancialMetric(metric_code=code, metric_name=key,
                                     category="BANK", flow_or_stock=flow_or_stock)
            session.add(metric)
            session.flush()
            ref = f"approval-reader-{key.lower()}"
            external = f"reader-{key.lower()}"
            session.add(CanonicalApproval(
                approval_kind="metric", external_identity=external,
                approval_ref=ref, is_active=True,
                scope_json=json.dumps({"industry_code": "BANK"}, sort_keys=True, separators=(",", ":")),
            ))
            session.add(CanonicalIdentityBinding(
                identity_kind="metric", external_identity=external,
                internal_id=metric.metric_id, approval_ref=ref, is_active=True,
            ))
            ids[key] = metric.metric_id
        session.commit()
        bindings = {
            key: CanonicalMetricBinding(
                input_key=key, metric_id=ids[key],
                temporal_type="INSTANT" if key == "TOTAL_EQUITY" else "DURATION",
                duration_basis=None if key == "TOTAL_EQUITY" else "YTD",
                duration_aggregation=None if key == "TOTAL_EQUITY" else "ADDITIVE_YTD",
                source_unit="unit-rial", source_currency="currency-irr",
                source_scale="scale-unit",
            )
            for key in ("REVENUE", "OPERATING_PROFIT", "NET_PROFIT", "TOTAL_EQUITY")
        }
        result = load_stage5_input(
            session, company_id, cutoff=datetime(2025, 5, 1), bindings=bindings,
        )
        assert result.facts["REVENUE"] == 12_000_000

        approval = session.scalar(select(CanonicalApproval).where(
            CanonicalApproval.approval_ref == "approval-reader-operating_profit"
        ))
        approval.is_active = False
        session.commit()
        with pytest.raises(CanonicalReadError, match="APPROVAL_REVOKED"):
            load_stage5_input(
                session, company_id, cutoff=datetime(2025, 5, 1), bindings=bindings,
            )


def test_invalid_fact_rolls_back_entire_report_version_batch(db):
    _engine, factory = db
    plan = _plan()
    invalid = replace(plan.facts[0], metric_id="unbound-metric")
    with pytest.raises(CanonicalWriteError, match="IDENTITY_BINDING_NOT_RESOLVED") as error:
        write_canonical_plan(replace(plan, facts=(plan.facts[0], invalid)), _metadata(), factory)
    with factory() as session:
        assert session.query(CanonicalFinancialFact).count() == 0
        assert session.query(CanonicalReportVersion).count() == 0
        assert session.query(CanonicalDimensionSet).count() == 0
        failed_run = session.scalar(select(IngestionRun).where(IngestionRun.status == "FAILED"))
        audit = session.get(CanonicalIngestionAudit, failed_run.ingestion_id)
        assert audit.records_accepted == 0 and audit.records_rejected == 2
        assert audit.error_code == error.value.code


def test_database_fact_identity_and_value_state_constraints_reject_null_dimension_bypass(db):
    engine, _factory = db
    assert "uq_canonical_fact_identity" in {constraint.get("name") for constraint in inspect(engine).get_unique_constraints("canonical_financial_facts")}
    with engine.connect() as connection:
        columns = {item["name"] for item in inspect(connection).get_columns("canonical_financial_facts")}
        assert "dimension_set_id" in columns and "value_state" in columns
        assert "value_conversion_policy" in columns
    _result = write_canonical_plan(_plan(), _metadata(), _factory)
    with _factory() as session:
        stored = session.scalar(select(CanonicalFinancialFact))
        duplicate = CanonicalFinancialFact(
            report_version_id=stored.report_version_id, period_id=stored.period_id,
            metric_id=stored.metric_id, dimension_set_id=stored.dimension_set_id,
            temporal_type=stored.temporal_type, duration_basis=stored.duration_basis,
            value_integer=stored.value_integer,
            value_conversion_policy=stored.value_conversion_policy,
            value_state=stored.value_state,
            value_origin=stored.value_origin, source_unit=stored.source_unit,
            source_currency=stored.source_currency, source_scale=stored.source_scale,
            scenario=stored.scenario,
        )
        session.add(duplicate)
        with pytest.raises(IntegrityError):
            session.flush()
        session.rollback()
        other_set = CanonicalDimensionSet(canonical_key="c" * 64)
        session.add(other_set)
        session.flush()
        invalid_state = CanonicalFinancialFact(
            report_version_id=stored.report_version_id, period_id=stored.period_id,
            metric_id=stored.metric_id, dimension_set_id=other_set.dimension_set_id,
            temporal_type="DURATION", duration_basis="YTD",
            value_integer=None, value_state="REPORTED_VALUE", value_origin="SOURCE_REPORTED",
            source_unit="unit-rial", source_currency="currency-irr", source_scale="scale-unit",
            scenario="ACTUAL",
        )
        session.add(invalid_state)
        with pytest.raises(IntegrityError):
            session.flush()
        session.rollback()
        null_dimensions = CanonicalFinancialFact(
            report_version_id=stored.report_version_id, period_id=stored.period_id,
            metric_id=stored.metric_id, dimension_set_id=None,
            temporal_type="DURATION", duration_basis="YTD",
            value_integer=1, value_state="REPORTED_VALUE", value_origin="SOURCE_REPORTED",
            source_unit="unit-rial", source_currency="currency-irr", source_scale="scale-unit",
            scenario="ACTUAL",
        )
        session.add(null_dimensions)
        with pytest.raises(IntegrityError):
            session.flush()



def test_writer_scales_only_monetary_metrics_and_records_policy(db):
    _engine, factory = db
    with factory.begin() as session:
        metric = session.scalar(select(FinancialMetric).where(
            FinancialMetric.metric_code == "BANK_REV"
        ))
        metric.value_type = "PER_SHARE_IRR"
    result = write_canonical_plan(_plan(amount=12), _metadata(), factory)
    with factory() as session:
        fact = session.scalar(select(CanonicalFinancialFact))
        assert result.inserted_count == 1
        assert fact.value_integer == 12
        assert fact.value_conversion_policy == "BANK_NON_MONETARY_NO_SCALE_V1"


def test_writer_rejects_unknown_metric_value_type_and_scaled_int64_overflow(db):
    _engine, factory = db
    with factory.begin() as session:
        metric = session.scalar(select(FinancialMetric).where(
            FinancialMetric.metric_code == "BANK_REV"
        ))
        metric.value_type = "UNRECOGNIZED_VALUE_TYPE"
    with pytest.raises(CanonicalWriteError, match="METRIC_VALUE_TYPE_UNSUPPORTED"):
        write_canonical_plan(_plan(), _metadata(), factory)
    with factory() as session:
        assert session.query(CanonicalFinancialFact).count() == 0

    with factory.begin() as session:
        metric = session.scalar(select(FinancialMetric).where(
            FinancialMetric.metric_code == "BANK_REV"
        ))
        metric.value_type = "CURRENCY_IRR"
    with pytest.raises(CanonicalWriteError, match="INTEGER_RANGE_EXCEEDED"):
        write_canonical_plan(_plan(amount=10**13), _metadata(), factory)
    with factory() as session:
        assert session.query(CanonicalFinancialFact).count() == 0


def test_database_rejects_conversion_policy_inconsistent_with_metric_type(db):
    _engine, factory = db
    write_canonical_plan(_plan(), _metadata(), factory)
    with factory() as session:
        stored = session.scalar(select(CanonicalFinancialFact))
        other_dimensions = CanonicalDimensionSet(canonical_key="d" * 64)
        session.add(other_dimensions)
        session.flush()
        invalid = CanonicalFinancialFact(
            report_version_id=stored.report_version_id,
            period_id=stored.period_id, metric_id=stored.metric_id,
            dimension_set_id=other_dimensions.dimension_set_id,
            temporal_type=stored.temporal_type, duration_basis=stored.duration_basis,
            value_integer=stored.value_integer,
            value_conversion_policy="BANK_NON_MONETARY_NO_SCALE_V1",
            value_state=stored.value_state, value_origin=stored.value_origin,
            source_unit=stored.source_unit, source_currency=stored.source_currency,
            source_scale=stored.source_scale, scenario=stored.scenario,
        )
        session.add(invalid)
        with pytest.raises(IntegrityError, match="CANONICAL_VALUE_CONVERSION_POLICY_INVALID"):
            session.flush()


def test_writer_rounds_after_million_rial_scaling_with_half_up(db):
    _engine, factory = db
    plan = _plan(amount=1)
    source_fact = replace(
        plan.facts[0], source_value_decimal=Decimal("1.0000005"),
        value_integer=1,
    )
    write_canonical_plan(replace(plan, facts=(source_fact,)), _metadata(), factory)
    with factory() as session:
        stored = session.scalar(select(CanonicalFinancialFact))
        provenance = session.scalar(select(CanonicalFactProvenance))
        assert stored.value_integer == 1_000_001
        assert stored.value_conversion_policy == "BANK_MONETARY_MILLION_RIAL_TO_RIAL_V1"
        assert provenance.source_decimal_text == "1.0000005"
