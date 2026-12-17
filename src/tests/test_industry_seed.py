import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from src.core.database import Base
from src.models.entity import Industry
from src.models.normalized import FinancialMetric
from src.scripts import seed_data


def _session_factory():
    engine = create_engine("sqlite:///:memory:")
    tables = [
        table for table in Base.metadata.sorted_tables
        if table.name in {"industries", "financial_metrics"}
    ]
    Base.metadata.create_all(bind=engine, tables=tables)
    return engine, sessionmaker(bind=engine)


def test_locked_industry_seed_is_versioned_and_idempotent(monkeypatch):
    engine, session_factory = _session_factory()
    monkeypatch.setattr(seed_data, "SessionLocal", session_factory)

    seed_data.seed_initial_data()
    with session_factory() as session:
        first = {
            row.industry_code: row.industry_name
            for row in session.query(Industry).all()
        }
        metric_count = session.query(FinancialMetric).count()

    seed_data.seed_initial_data()
    with session_factory() as session:
        second = {
            row.industry_code: row.industry_name
            for row in session.query(Industry).all()
        }
        assert second == first
        assert len(second) == 7
        assert session.query(FinancialMetric).count() == metric_count == 8

    assert seed_data.INDUSTRY_CATALOG_SEED_VERSION == 1
    engine.dispose()


def test_locked_industry_seed_fails_closed_on_approved_code_drift(monkeypatch):
    engine, session_factory = _session_factory()
    with session_factory() as session:
        session.add(Industry(
            industry_code="BANK",
            industry_name="Unapproved bank label",
        ))
        session.commit()

    monkeypatch.setattr(seed_data, "SessionLocal", session_factory)

    with pytest.raises(RuntimeError, match="INDUSTRY_CATALOG_SEED_DRIFT"):
        seed_data.seed_initial_data()

    with session_factory() as session:
        rows = session.query(Industry).all()
        assert len(rows) == 1
        assert rows[0].industry_code == "BANK"
        assert rows[0].industry_name == "Unapproved bank label"
        assert session.query(FinancialMetric).count() == 0

    engine.dispose()
