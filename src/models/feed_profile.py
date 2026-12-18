"""Versioned, approval-gated Feed Profile catalog."""
from datetime import datetime, timezone

from sqlalchemy import (
    Boolean, CheckConstraint, Column, DateTime, ForeignKey, Index,
    Integer, String, Text, UniqueConstraint, text,
)

from src.core.database import Base


def _utc_now_naive() -> datetime:
    return datetime.now(timezone.utc).replace(tzinfo=None)


class FeedProfile(Base):
    __tablename__ = "feed_profiles"

    feed_profile_id = Column(Integer, primary_key=True, autoincrement=True)
    domain = Column(String(16), nullable=False)
    profile_key = Column(String(120), nullable=False)
    company_id = Column(Integer, ForeignKey("companies.company_id", ondelete="RESTRICT"), nullable=True)
    created_at = Column(DateTime, nullable=False, default=_utc_now_naive)
    created_by = Column(String(120), nullable=False)

    __table_args__ = (
        UniqueConstraint("domain", "profile_key", name="uq_feed_profile_domain_key"),
        CheckConstraint("domain IN ('MARKET','FX')", name="chk_feed_profile_domain"),
        CheckConstraint(
            "(domain='MARKET' AND company_id IS NOT NULL) OR (domain='FX' AND company_id IS NULL)",
            name="chk_feed_profile_company_scope",
        ),
        Index(
            "uq_feed_profile_market_company", "company_id", unique=True,
            sqlite_where=text("domain = 'MARKET'"),
        ),
        CheckConstraint("length(trim(profile_key)) BETWEEN 1 AND 120", name="chk_feed_profile_key"),
        CheckConstraint("length(trim(created_by)) BETWEEN 1 AND 120", name="chk_feed_profile_created_by"),
    )


class FeedProfileVersion(Base):
    __tablename__ = "feed_profile_versions"

    feed_profile_version_id = Column(Integer, primary_key=True, autoincrement=True)
    feed_profile_id = Column(Integer, ForeignKey("feed_profiles.feed_profile_id", ondelete="RESTRICT"), nullable=False)
    version_number = Column(Integer, nullable=False)
    config_schema_version = Column(Integer, nullable=False, default=1, server_default=text("1"))
    config_sha256 = Column(String(64), nullable=False)
    status = Column(String(12), nullable=False, default="DRAFT", server_default=text("'DRAFT'"))
    approval_ref = Column(String(200), ForeignKey("canonical_approvals.approval_ref", ondelete="RESTRICT"), nullable=True)
    approved_by = Column(String(120), nullable=True)
    approved_at = Column(DateTime, nullable=True)
    retired_by = Column(String(120), nullable=True)
    retired_at = Column(DateTime, nullable=True)
    supersedes_version_id = Column(Integer, ForeignKey("feed_profile_versions.feed_profile_version_id", ondelete="RESTRICT"), nullable=True)
    created_at = Column(DateTime, nullable=False, default=_utc_now_naive)
    created_by = Column(String(120), nullable=False)

    __table_args__ = (
        UniqueConstraint("feed_profile_id", "version_number", name="uq_feed_profile_version_number"),
        UniqueConstraint("feed_profile_id", "supersedes_version_id", name="uq_feed_profile_single_successor"),
        CheckConstraint("version_number > 0", name="chk_feed_profile_version_positive"),
        CheckConstraint("config_schema_version > 0", name="chk_feed_profile_schema_version_positive"),
        CheckConstraint("length(config_sha256) = 64", name="chk_feed_profile_digest_length"),
        CheckConstraint("status IN ('DRAFT','APPROVED','RETIRED')", name="chk_feed_profile_version_status"),
        CheckConstraint(
            "(status='DRAFT' AND approval_ref IS NULL AND approved_by IS NULL AND approved_at IS NULL AND retired_by IS NULL AND retired_at IS NULL) OR "
            "(status='APPROVED' AND approval_ref IS NOT NULL AND approved_by IS NOT NULL AND approved_at IS NOT NULL AND retired_by IS NULL AND retired_at IS NULL) OR "
            "(status='RETIRED' AND approval_ref IS NOT NULL AND approved_by IS NOT NULL AND approved_at IS NOT NULL AND retired_by IS NOT NULL AND retired_at IS NOT NULL)",
            name="chk_feed_profile_version_lifecycle",
        ),
        Index(
            "uq_feed_profile_one_approved_version", "feed_profile_id",
            unique=True, sqlite_where=text("status = 'APPROVED'"),
        ),
    )


class FeedProfileMarketConfig(Base):
    __tablename__ = "feed_profile_market_config"

    feed_profile_version_id = Column(
        Integer, ForeignKey("feed_profile_versions.feed_profile_version_id", ondelete="RESTRICT"),
        primary_key=True,
    )
    company_id = Column(Integer, ForeignKey("companies.company_id", ondelete="RESTRICT"), nullable=False)
    ticker = Column(String(100), nullable=False)
    market_identity = Column(String(80), nullable=False)
    source_identity = Column(String(120), nullable=False)
    calendar = Column(String(12), nullable=False, default="JALALI", server_default=text("'JALALI'"))
    config_json = Column(Text, nullable=False)

    __table_args__ = (
        CheckConstraint("length(trim(ticker)) BETWEEN 1 AND 100", name="chk_feed_market_ticker"),
        CheckConstraint("length(trim(market_identity)) BETWEEN 1 AND 80", name="chk_feed_market_identity"),
        CheckConstraint("calendar = 'JALALI'", name="chk_feed_market_calendar"),
    )


class FeedProfileFxConfig(Base):
    __tablename__ = "feed_profile_fx_config"

    feed_profile_version_id = Column(
        Integer, ForeignKey("feed_profile_versions.feed_profile_version_id", ondelete="RESTRICT"),
        primary_key=True,
    )
    source_identity = Column(String(120), nullable=False)
    rate_type = Column(String(30), nullable=False)
    currency_from = Column(String(3), nullable=False)
    currency_to = Column(String(3), nullable=False)
    quote_side = Column(String(8), nullable=False)
    input_unit = Column(String(12), nullable=False)
    canonical_unit = Column(String(12), nullable=False)
    multiplier = Column(Integer, nullable=False)
    calendar = Column(String(12), nullable=False, default="JALALI", server_default=text("'JALALI'"))
    config_json = Column(Text, nullable=False)

    __table_args__ = (
        CheckConstraint("rate_type IN ('FREE_MARKET','EXCHANGE_CENTER')", name="chk_feed_fx_v1_rate_type"),
        CheckConstraint("currency_from='USD' AND currency_to='IRR'", name="chk_feed_fx_currency_pair"),
        CheckConstraint("quote_side='SELL'", name="chk_feed_fx_quote_side"),
        CheckConstraint(
            "(rate_type='FREE_MARKET' AND input_unit='TOMAN' AND canonical_unit='RIAL' AND multiplier=10) OR "
            "(rate_type='EXCHANGE_CENTER' AND input_unit='RIAL' AND canonical_unit='RIAL' AND multiplier=1)",
            name="chk_feed_fx_conversion",
        ),
        CheckConstraint("calendar='JALALI'", name="chk_feed_fx_calendar"),
    )
