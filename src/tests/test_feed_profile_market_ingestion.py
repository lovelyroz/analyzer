from decimal import Decimal

import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from src.core.database import Base
from src.authentication import authenticate, create_initial_admin
from src.models.application_session import ApplicationSession
from src.models.application_user import ApplicationUser
from src.ingestion.approval_catalog import canonical_scope_json
from src.ingestion.feed_profile_repository import create_draft_version, create_profile
from src.ingestion.market.ingestion import ingest_ohlc_csv_for_profile
from src.models.audit import IngestionRun
from src.models.canonical import CanonicalApproval
from src.models.entity import Company, Industry
from src.models.market import MarketDaily


HEADER = "J-Date,Open,High,Low,Close,Final,Volume,Value,No,Ticker,Name,Market"


@pytest.fixture
def session():
    engine = create_engine("sqlite:///:memory:")
    Base.metadata.create_all(engine)
    factory = sessionmaker(bind=engine)
    with factory() as db:
        industry = Industry(industry_code="TEST", industry_name="Test")
        db.add(industry)
        db.flush()
        company = Company(
            ticker="SAMAN", codal_symbol="SAMAN",
            company_name="Saman", industry_id=industry.industry_id,
        )
        db.add(company)
        db.commit()
        create_initial_admin(
            db, username="feed.admin", display_name="Feed Admin",
            password="feed-profile-test-password",
        )
        db.commit()
        db.info["principal"] = authenticate(
            db, username="feed.admin", password="feed-profile-test-password",
        )
        yield db, company
    engine.dispose()


def _market_profile(session, company):
    profile = create_profile(
        session, domain="MARKET", profile_key="market.saman",
        actor=session.info["principal"], company_id=company.company_id,
    )
    config = {
        "company_id": company.company_id,
        "ticker": "SAMAN",
        "market_identity": "IRX",
        "calendar": "JALALI",
        "source_identity": "SAMAN_MARKET_CSV",
        "input_columns": [
            "J-Date", "Open", "High", "Low", "Close",
            "Volume", "Value", "No", "Ticker", "Name",
        ],
        "ignored_columns": ["Final", "Market"],
    }
    version = create_draft_version(
        session, feed_profile_id=profile.feed_profile_id,
        config=config, actor=session.info["principal"],
    )
    scope = {
        "config_sha256": version.config_sha256,
        "domain": "MARKET",
        "feed_profile_id": str(profile.feed_profile_id),
        "version_number": str(version.version_number),
    }
    session.add(CanonicalApproval(
        approval_ref="market-approved-v1",
        approval_kind="feed_profile_version",
        external_identity=f"{profile.feed_profile_id}:{version.version_number}",
        scope_json=canonical_scope_json(scope),
        is_active=True,
    ))
    session.flush()
    from src.ingestion.feed_profile_repository import approve_version
    approve_version(
        session, feed_profile_version_id=version.feed_profile_version_id,
        approval_ref="market-approved-v1", actor=session.info["principal"],
    )
    session.commit()
    return profile, version


def _csv(path, rows):
    path.write_text(HEADER + "\n" + "\n".join(rows) + "\n", encoding="utf-8")
    return path


def test_profile_ingestion_persists_all_approved_source_fields(session, tmp_path):
    db, company = session
    _profile, version = _market_profile(db, company)
    path = _csv(tmp_path / "market.csv", [
        "1403-02-10,101,110,99,105,999,1000,100000,12,SAMAN,بانک سامان,بازار-نادیده"
    ])

    result = ingest_ohlc_csv_for_profile(
        db, path, profile_key="market.saman", version_number=1,
    )

    assert result.status == "COMPLETED"
    assert result.records_inserted == 1
    row = db.query(MarketDaily).one()
    assert row.company_id == company.company_id
    assert row.jalali_year == 1403 and row.jalali_month == 2 and row.jalali_day == 10
    assert row.source_jalali_date == "1403-02-10"
    assert row.open_price == Decimal("101")
    assert row.high_price == Decimal("110")
    assert row.low_price == Decimal("99")
    assert row.close_price == Decimal("105")
    assert row.volume == 1000
    assert row.value == Decimal("100000")
    assert row.trade_count == 12
    assert row.source_ticker == "SAMAN"
    assert row.source_name == "بانک سامان"
    assert row.source == "SAMAN_MARKET_CSV"
    run = db.query(IngestionRun).one()
    assert run.feed_profile_version_id == version.feed_profile_version_id


def test_profile_ticker_mismatch_never_redirects_company(session, tmp_path):
    db, company = session
    _market_profile(db, company)
    path = _csv(tmp_path / "wrong-ticker.csv", [
        "1403-02-10,101,110,99,105,999,1000,100000,12,OTHER,Other Company,ignored"
    ])

    result = ingest_ohlc_csv_for_profile(
        db, path, profile_key="market.saman", version_number=1,
    )

    assert result.status == "FAILED"
    assert result.records_inserted == 0
    assert db.query(MarketDaily).count() == 0
    run = db.query(IngestionRun).one()
    assert run.feed_profile_version_id is not None


def test_historical_gap_backfill_is_accepted_after_newer_date_exists(session, tmp_path):
    db, company = session
    _market_profile(db, company)
    db.add(MarketDaily(
        company_id=company.company_id, trade_date=None,
        jalali_year=1403, jalali_month=2, jalali_day=10,
        close_price=Decimal("105"), source="existing",
    ))
    db.commit()
    path = _csv(tmp_path / "backfill.csv", [
        "1402-01-01,90,95,88,92,92,500,45000,4,SAMAN,بانک سامان,ignored"
    ])

    result = ingest_ohlc_csv_for_profile(
        db, path, profile_key="market.saman", version_number=1,
    )

    assert result.status == "COMPLETED"
    assert result.records_inserted == 1
    assert db.query(MarketDaily).count() == 2


def test_existing_key_rejects_batch_without_persisting_other_rows(session, tmp_path):
    db, company = session
    _market_profile(db, company)
    db.add(MarketDaily(
        company_id=company.company_id, trade_date=None,
        jalali_year=1403, jalali_month=2, jalali_day=10,
        close_price=Decimal("105"), source="existing",
    ))
    db.commit()
    path = _csv(tmp_path / "mixed.csv", [
        "1403-02-10,101,110,99,105,999,1000,100000,12,SAMAN,بانک سامان,ignored",
        "1403-02-11,102,111,100,106,999,1001,100100,13,SAMAN,بانک سامان,ignored",
    ])

    result = ingest_ohlc_csv_for_profile(
        db, path, profile_key="market.saman", version_number=1,
    )

    assert result.status == "FAILED"
    assert result.records_inserted == 0
    assert result.records_duplicated == 1
    assert result.records_invalid == 0
    assert db.query(MarketDaily).count() == 1
