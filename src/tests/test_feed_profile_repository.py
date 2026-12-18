import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from src.authentication import authenticate, create_initial_admin, create_user_as_admin
from src.ingestion.approval_catalog import ApprovalResolutionError, canonical_scope_json
from src.ingestion.feed_profile_repository import (
    FeedProfileRepositoryError,
    approve_version,
    create_draft_version,
    create_profile,
    resolve_profile,
    retire_version,
)
from src.models.application_session import ApplicationSession
from src.models.application_user import ApplicationUser
from src.models.canonical import CanonicalApproval
from src.models.entity import Company, Industry
from src.models.feed_profile import (
    FeedProfile,
    FeedProfileFxConfig,
    FeedProfileMarketConfig,
    FeedProfileVersion,
)


@pytest.fixture
def session():
    engine = create_engine("sqlite:///:memory:")
    for table in (
        Industry.__table__, Company.__table__, CanonicalApproval.__table__,
        FeedProfile.__table__, FeedProfileVersion.__table__,
        FeedProfileMarketConfig.__table__, FeedProfileFxConfig.__table__,
        ApplicationUser.__table__, ApplicationSession.__table__,
    ):
        table.create(engine)
    factory = sessionmaker(bind=engine)
    with factory() as db:
        industry = Industry(industry_code="TEST", industry_name="Test")
        db.add(industry)
        db.flush()
        db.add(Company(
            ticker="SAMAN", company_name="Saman", industry_id=industry.industry_id,
        ))
        db.commit()
        create_initial_admin(db, username="root.admin", display_name="Root Admin", password="a-very-long-password")
        db.commit()
        db.info["admin_principal"] = authenticate(db, username="root.admin", password="a-very-long-password")
        yield db
    engine.dispose()


def market_config(company_id):
    return {
        "company_id": company_id,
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


def fx_config(rate_type="FREE_MARKET"):
    return {
        "source_identity": "USD_FX_XLSX",
        "rate_type": rate_type,
        "currency_from": "USD",
        "currency_to": "IRR",
        "quote_side": "SELL",
        "input_unit": "TOMAN" if rate_type == "FREE_MARKET" else "RIAL",
        "canonical_unit": "RIAL",
        "multiplier": 10 if rate_type == "FREE_MARKET" else 1,
        "calendar": "JALALI",
    }


def _add_approval(session, profile, version, *, ref="feed-approval-1", active=True):
    scope = {
        "config_sha256": version.config_sha256,
        "domain": profile.domain,
        "feed_profile_id": str(profile.feed_profile_id),
        "version_number": str(version.version_number),
    }
    row = CanonicalApproval(
        approval_ref=ref,
        approval_kind="feed_profile_version",
        external_identity=f"{profile.feed_profile_id}:{version.version_number}",
        scope_json=canonical_scope_json(scope),
        is_active=active,
    )
    session.add(row)
    session.flush()
    return row


def test_market_profile_exact_approval_and_resolution(session):
    company = session.query(Company).one()
    profile = create_profile(
        session, domain="MARKET", profile_key="market.saman", actor=session.info["admin_principal"],
        company_id=company.company_id
    )
    version = create_draft_version(
        session, feed_profile_id=profile.feed_profile_id,
        config=market_config(company.company_id), actor=session.info["admin_principal"],
    )
    _add_approval(session, profile, version)
    approve_version(
        session, feed_profile_version_id=version.feed_profile_version_id,
        approval_ref="feed-approval-1", actor=session.info["admin_principal"],
    )
    resolved = resolve_profile(
        session, domain="MARKET", profile_key="market.saman", version_number=1,
    )
    assert resolved.feed_profile_version_id == version.feed_profile_version_id
    assert resolved.config["company_id"] == company.company_id
    assert resolved.config["market_identity"] == "IRX"


def test_resolution_fails_closed_for_missing_or_revoked_approval(session):
    company = session.query(Company).one()
    profile = create_profile(
        session, domain="MARKET", profile_key="market.revoked", actor=session.info["admin_principal"],
        company_id=company.company_id
    )
    version = create_draft_version(
        session, feed_profile_id=profile.feed_profile_id,
        config=market_config(company.company_id), actor=session.info["admin_principal"],
    )
    _add_approval(session, profile, version, active=False)
    with pytest.raises(ApprovalResolutionError, match="APPROVAL_REVOKED"):
        approve_version(
            session, feed_profile_version_id=version.feed_profile_version_id,
            approval_ref="feed-approval-1", actor=session.info["admin_principal"],
        )


def test_approval_scope_is_bound_to_exact_config_digest(session):
    company = session.query(Company).one()
    profile = create_profile(
        session, domain="MARKET", profile_key="market.scope", actor=session.info["admin_principal"],
        company_id=company.company_id
    )
    version = create_draft_version(
        session, feed_profile_id=profile.feed_profile_id,
        config=market_config(company.company_id), actor=session.info["admin_principal"],
    )
    _add_approval(session, profile, version)
    approval = session.query(CanonicalApproval).one()
    approval.scope_json = canonical_scope_json({"feed_profile_id": "wrong"})
    session.flush()
    with pytest.raises(ApprovalResolutionError, match="APPROVAL_SCOPE_MISMATCH"):
        approve_version(
            session, feed_profile_version_id=version.feed_profile_version_id,
            approval_ref="feed-approval-1", actor=session.info["admin_principal"],
        )


@pytest.mark.parametrize("rate_type", ["FREE_MARKET", "EXCHANGE_CENTER"])
def test_fx_v1_profile_persists_only_approved_rate_contract(session, rate_type):
    profile = create_profile(
        session, domain="FX", profile_key=f"fx.usd.{rate_type.lower()}", actor=session.info["admin_principal"]
    )
    version = create_draft_version(
        session, feed_profile_id=profile.feed_profile_id,
        config=fx_config(rate_type), actor=session.info["admin_principal"],
    )
    subtype = session.get(FeedProfileFxConfig, version.feed_profile_version_id)
    assert subtype.rate_type == rate_type
    assert subtype.multiplier == (10 if rate_type == "FREE_MARKET" else 1)


def test_retired_version_is_not_resolvable(session):
    company = session.query(Company).one()
    profile = create_profile(
        session, domain="MARKET", profile_key="market.retired", actor=session.info["admin_principal"],
        company_id=company.company_id
    )
    version = create_draft_version(
        session, feed_profile_id=profile.feed_profile_id,
        config=market_config(company.company_id), actor=session.info["admin_principal"],
    )
    _add_approval(session, profile, version)
    approve_version(
        session, feed_profile_version_id=version.feed_profile_version_id,
        approval_ref="feed-approval-1", actor=session.info["admin_principal"],
    )
    retire_version(
        session, feed_profile_version_id=version.feed_profile_version_id,
        actor=session.info["admin_principal"],
    )
    with pytest.raises(FeedProfileRepositoryError, match="VERSION_NOT_APPROVED"):
        resolve_profile(
            session, domain="MARKET", profile_key="market.retired", version_number=1,
        )


def test_profile_resolution_requires_explicit_version_number(session):
    with pytest.raises(FeedProfileRepositoryError, match="VERSION_REQUIRED"):
        resolve_profile(
            session, domain="MARKET", profile_key="missing", version_number=0,
        )



def test_new_approved_version_must_supersede_and_retires_previous_version(session):
    company = session.query(Company).one()
    profile = create_profile(
        session, domain="MARKET", profile_key="market.versioned", actor=session.info["admin_principal"],
        company_id=company.company_id
    )
    first = create_draft_version(
        session, feed_profile_id=profile.feed_profile_id,
        config=market_config(company.company_id), actor=session.info["admin_principal"],
    )
    _add_approval(session, profile, first, ref="feed-approval-v1")
    approve_version(
        session, feed_profile_version_id=first.feed_profile_version_id,
        approval_ref="feed-approval-v1", actor=session.info["admin_principal"],
    )

    second_config = dict(market_config(company.company_id), market_identity="TSE")
    second = create_draft_version(
        session, feed_profile_id=profile.feed_profile_id,
        config=second_config, actor=session.info["admin_principal"],
        supersedes_version_id=first.feed_profile_version_id,
    )
    _add_approval(session, profile, second, ref="feed-approval-v2")
    approve_version(
        session, feed_profile_version_id=second.feed_profile_version_id,
        approval_ref="feed-approval-v2", actor=session.info["admin_principal"],
    )

    session.refresh(first)
    assert first.status == "RETIRED"
    assert first.retired_by.startswith("user:")
    assert second.status == "APPROVED"
    resolved = resolve_profile(
        session, domain="MARKET", profile_key="market.versioned", version_number=2,
    )
    assert resolved.config["market_identity"] == "TSE"


def test_approval_cannot_replace_active_version_without_explicit_supersession(session):
    company = session.query(Company).one()
    profile = create_profile(
        session, domain="MARKET", profile_key="market.no-implicit", actor=session.info["admin_principal"],
        company_id=company.company_id
    )
    first = create_draft_version(
        session, feed_profile_id=profile.feed_profile_id,
        config=market_config(company.company_id), actor=session.info["admin_principal"],
    )
    _add_approval(session, profile, first, ref="feed-approval-first")
    approve_version(
        session, feed_profile_version_id=first.feed_profile_version_id,
        approval_ref="feed-approval-first", actor=session.info["admin_principal"],
    )

    second = create_draft_version(
        session, feed_profile_id=profile.feed_profile_id,
        config=dict(market_config(company.company_id), market_identity="TSE"),
        actor=session.info["admin_principal"],
    )
    _add_approval(session, profile, second, ref="feed-approval-second")
    with pytest.raises(FeedProfileRepositoryError, match="ACTIVE_VERSION_REQUIRES_SUPERSESSION"):
        approve_version(
            session, feed_profile_version_id=second.feed_profile_version_id,
            approval_ref="feed-approval-second", actor=session.info["admin_principal"],
        )


def test_feed_profile_approval_rejects_missing_or_viewer_principal(session):
    company = session.query(Company).one()
    profile = create_profile(
        session, domain="MARKET", profile_key="market.authz", actor=session.info["admin_principal"],
        company_id=company.company_id,
    )
    version = create_draft_version(
        session, feed_profile_id=profile.feed_profile_id,
        config=market_config(company.company_id), actor=session.info["admin_principal"],
    )
    _add_approval(session, profile, version, ref="feed-approval-authz")
    with pytest.raises(PermissionError):
        approve_version(
            session, feed_profile_version_id=version.feed_profile_version_id,
            approval_ref="feed-approval-authz", actor=None,
        )
    create_user_as_admin(
        session, actor=session.info["admin_principal"], username="read.only",
        display_name="Read Only", password="viewer-long-password", role="VIEWER",
    )
    session.commit()
    viewer_principal = authenticate(
        session, username="read.only", password="viewer-long-password",
    )
    with pytest.raises(PermissionError, match="APPLICATION_PERMISSION_DENIED"):
        approve_version(
            session, feed_profile_version_id=version.feed_profile_version_id,
            approval_ref="feed-approval-authz", actor=viewer_principal,
        )


def test_market_approver_can_approve_but_cannot_manage_profiles(session):
    create_user_as_admin(
        session, actor=session.info["admin_principal"], username="market.approver",
        display_name="Market Approver", password="approver-long-password",
        role="MARKET_APPROVER",
    )
    session.commit()
    approver = authenticate(
        session, username="market.approver", password="approver-long-password",
    )
    company = session.query(Company).one()
    with pytest.raises(PermissionError, match="APPLICATION_PERMISSION_DENIED"):
        create_profile(
            session, domain="MARKET", profile_key="market.denied",
            actor=approver, company_id=company.company_id,
        )
    profile = create_profile(
        session, domain="MARKET", profile_key="market.approved",
        actor=session.info["admin_principal"], company_id=company.company_id,
    )
    version = create_draft_version(
        session, feed_profile_id=profile.feed_profile_id,
        config=market_config(company.company_id),
        actor=session.info["admin_principal"],
    )
    _add_approval(session, profile, version, ref="feed-approval-market-approver")
    approved = approve_version(
        session, feed_profile_version_id=version.feed_profile_version_id,
        approval_ref="feed-approval-market-approver", actor=approver,
    )
    assert approved.status == "APPROVED"
    assert approved.approved_by.startswith("user:")
