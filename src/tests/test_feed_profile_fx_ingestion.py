from decimal import Decimal

import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from src.core.database import Base
from src.authentication import authenticate, create_initial_admin
from src.models.application_session import ApplicationSession
from src.models.application_user import ApplicationUser
from src.ingestion.approval_catalog import canonical_scope_json
from src.ingestion.feed_profile_repository import approve_version, create_draft_version, create_profile
from src.ingestion.fx.ingestion import ingest_fx_xlsx_for_profile
from src.ingestion.service import FxRateInput
from src.models.audit import IngestionRun
from src.models.canonical import CanonicalApproval
from src.models.fx import FXRate


@pytest.fixture
def session():
    engine = create_engine("sqlite:///:memory:")
    Base.metadata.create_all(engine)
    factory = sessionmaker(bind=engine)
    with factory() as db:
        create_initial_admin(
            db, username="feed.admin", display_name="Feed Admin",
            password="feed-profile-test-password",
        )
        db.commit()
        db.info["principal"] = authenticate(
            db, username="feed.admin", password="feed-profile-test-password",
        )
        yield db
    engine.dispose()


def _fx_profile(session, rate_type):
    profile = create_profile(
        session, domain="FX", profile_key=f"fx.usd.{rate_type.lower()}",
        actor=session.info["principal"],
    )
    config = {
        "source_identity": "USD_DAILY_XLSX",
        "rate_type": rate_type,
        "currency_from": "USD",
        "currency_to": "IRR",
        "quote_side": "SELL",
        "input_unit": "TOMAN" if rate_type == "FREE_MARKET" else "RIAL",
        "canonical_unit": "RIAL",
        "multiplier": 10 if rate_type == "FREE_MARKET" else 1,
        "calendar": "JALALI",
    }
    version = create_draft_version(
        session, feed_profile_id=profile.feed_profile_id,
        config=config, actor=session.info["principal"],
    )
    scope = {
        "config_sha256": version.config_sha256,
        "domain": "FX",
        "feed_profile_id": str(profile.feed_profile_id),
        "version_number": str(version.version_number),
    }
    session.add(CanonicalApproval(
        approval_ref="fx-approved-" + rate_type.lower(),
        approval_kind="feed_profile_version",
        external_identity=f"{profile.feed_profile_id}:{version.version_number}",
        scope_json=canonical_scope_json(scope),
        is_active=True,
    ))
    session.flush()
    approve_version(
        session, feed_profile_version_id=version.feed_profile_version_id,
        approval_ref="fx-approved-" + rate_type.lower(), actor=session.info["principal"],
    )
    session.commit()
    return profile, version


@pytest.mark.parametrize(
    ("rate_type", "rate", "factor"),
    [("FREE_MARKET", Decimal("950000"), "10"),
     ("EXCHANGE_CENTER", Decimal("900000"), "1")],
)
def test_fx_v1_ingestion_uses_profile_conversion_and_audit_binding(
    session, monkeypatch, tmp_path, rate_type, rate, factor,
):
    _profile, version = _fx_profile(session, rate_type)

    def fake_parse(_path, *, rate_type, source_label):
        return {
            "inputs": [FxRateInput(
                rate=rate, rate_type=rate_type,
                jalali_year=1403, jalali_month=2, jalali_day=10,
                source=source_label,
            )],
            "errors": [],
            "records_found": 1,
            "conversion_factor": factor,
        }

    monkeypatch.setattr("src.ingestion.fx.adapter.parse_fx_xlsx", fake_parse)
    path = tmp_path / "source.xlsx"
    path.write_bytes(b"fixture")

    result = ingest_fx_xlsx_for_profile(
        session, path, profile_key=f"fx.usd.{rate_type.lower()}",
        version_number=1,
    )

    assert result.status == "COMPLETED"
    stored = session.query(FXRate).one()
    assert stored.rate == rate
    assert stored.rate_type == rate_type
    assert stored.currency_from == "USD"
    assert stored.currency_to == "IRR"
    assert stored.source == "USD_DAILY_XLSX"
    run = session.query(IngestionRun).one()
    assert run.feed_profile_version_id == version.feed_profile_version_id


def test_fx_profile_rejects_adapter_conversion_that_disagrees_with_approved_config(
    session, monkeypatch, tmp_path,
):
    _fx_profile(session, "FREE_MARKET")

    def fake_parse(_path, *, rate_type, source_label):
        return {
            "inputs": [FxRateInput(
                rate=Decimal("950000"), rate_type=rate_type,
                jalali_year=1403, jalali_month=2, jalali_day=10,
                source=source_label,
            )],
            "errors": [],
            "records_found": 1,
            "conversion_factor": "1",
        }

    monkeypatch.setattr("src.ingestion.fx.adapter.parse_fx_xlsx", fake_parse)
    path = tmp_path / "source.xlsx"
    path.write_bytes(b"fixture")

    result = ingest_fx_xlsx_for_profile(
        session, path, profile_key="fx.usd.free_market", version_number=1,
    )

    assert result.status == "FAILED"
    assert session.query(FXRate).count() == 0
    run = session.query(IngestionRun).one()
    assert run.feed_profile_version_id is not None
