"""Durable state and audit trail for automated market-price extraction."""
from datetime import datetime, timezone

from sqlalchemy import (
    Boolean, CheckConstraint, Column, DateTime, ForeignKey, Index, Integer,
    String, Text, UniqueConstraint, text,
)
from src.core.database import Base


def _utc_now_naive() -> datetime:
    return datetime.now(timezone.utc).replace(tzinfo=None)


class MarketIndustryExtractionState(Base):
    __tablename__ = "market_industry_extraction_state"

    industry_id = Column(Integer, ForeignKey("industries.industry_id", ondelete="RESTRICT"), primary_key=True)
    watermark_year = Column(Integer, nullable=True)
    watermark_month = Column(Integer, nullable=True)
    watermark_day = Column(Integer, nullable=True)
    updated_at = Column(DateTime, nullable=False, default=_utc_now_naive)

    __table_args__ = (
        CheckConstraint(
            "(watermark_year IS NULL AND watermark_month IS NULL AND watermark_day IS NULL) OR "
            "(watermark_year IS NOT NULL AND watermark_month IS NOT NULL "
            "AND watermark_month BETWEEN 1 AND 12 AND watermark_day IS NOT NULL "
            "AND watermark_day BETWEEN 1 AND 31)",
            name="chk_market_industry_watermark_complete",
        ),
    )


class MarketSymbolExtractionState(Base):
    __tablename__ = "market_symbol_extraction_state"

    company_id = Column(Integer, ForeignKey("companies.company_id", ondelete="RESTRICT"), primary_key=True)
    industry_id = Column(Integer, ForeignKey("industries.industry_id", ondelete="RESTRICT"), nullable=False)
    resolved_year = Column(Integer, nullable=True)
    resolved_month = Column(Integer, nullable=True)
    resolved_day = Column(Integer, nullable=True)
    last_price_year = Column(Integer, nullable=True)
    last_price_month = Column(Integer, nullable=True)
    last_price_day = Column(Integer, nullable=True)
    last_outcome = Column(String(30), nullable=False)
    updated_at = Column(DateTime, nullable=False, default=_utc_now_naive)

    __table_args__ = (
        Index("ix_market_symbol_state_industry", "industry_id"),
        CheckConstraint(
            "(resolved_year IS NULL AND resolved_month IS NULL AND resolved_day IS NULL) OR "
            "(resolved_year IS NOT NULL AND resolved_month IS NOT NULL "
            "AND resolved_month BETWEEN 1 AND 12 AND resolved_day IS NOT NULL "
            "AND resolved_day BETWEEN 1 AND 31)",
            name="chk_market_symbol_resolved_date_complete",
        ),
        CheckConstraint(
            "(last_price_year IS NULL AND last_price_month IS NULL AND last_price_day IS NULL) OR "
            "(last_price_year IS NOT NULL AND last_price_month IS NOT NULL "
            "AND last_price_month BETWEEN 1 AND 12 AND last_price_day IS NOT NULL "
            "AND last_price_day BETWEEN 1 AND 31)",
            name="chk_market_symbol_last_price_date_complete",
        ),
    )


class MarketExtractionRun(Base):
    __tablename__ = "market_extraction_runs"

    run_id = Column(Integer, primary_key=True, autoincrement=True)
    industry_id = Column(Integer, ForeignKey("industries.industry_id", ondelete="RESTRICT"), nullable=False)
    start_year = Column(Integer, nullable=False)
    start_month = Column(Integer, nullable=False)
    start_day = Column(Integer, nullable=False)
    end_year = Column(Integer, nullable=False)
    end_month = Column(Integer, nullable=False)
    end_day = Column(Integer, nullable=False)
    extraction_status = Column(String(30), nullable=False)
    persistence_status = Column(String(30), nullable=False, default="NOT_ATTEMPTED")
    symbols_expected = Column(Integer, nullable=False, default=0)
    symbols_resolved = Column(Integer, nullable=False, default=0)
    rows_downloaded = Column(Integer, nullable=False, default=0)
    rows_inserted = Column(Integer, nullable=False, default=0)
    rows_duplicated = Column(Integer, nullable=False, default=0)
    industry_watermark_advanced = Column(Boolean, nullable=False, default=False)
    error_detail = Column(String, nullable=True)
    started_at = Column(DateTime, nullable=False, default=_utc_now_naive)
    finished_at = Column(DateTime, nullable=True)

    __table_args__ = (
        CheckConstraint("start_month BETWEEN 1 AND 12 AND start_day BETWEEN 1 AND 31",
                        name="chk_market_run_start_date"),
        CheckConstraint("end_month BETWEEN 1 AND 12 AND end_day BETWEEN 1 AND 31",
                        name="chk_market_run_end_date"),
        Index("ix_market_extraction_runs_industry", "industry_id", "started_at"),
    )


class MarketExtractionSymbolResult(Base):
    __tablename__ = "market_extraction_symbol_results"

    result_id = Column(Integer, primary_key=True, autoincrement=True)
    run_id = Column(Integer, ForeignKey("market_extraction_runs.run_id", ondelete="RESTRICT"), nullable=False)
    industry_id = Column(Integer, ForeignKey("industries.industry_id", ondelete="RESTRICT"), nullable=False)
    company_id = Column(Integer, ForeignKey("companies.company_id", ondelete="RESTRICT"), nullable=False)
    ticker = Column(String(50), nullable=False)
    start_year = Column(Integer, nullable=False)
    start_month = Column(Integer, nullable=False)
    start_day = Column(Integer, nullable=False)
    end_year = Column(Integer, nullable=False)
    end_month = Column(Integer, nullable=False)
    end_day = Column(Integer, nullable=False)
    classification = Column(String(30), nullable=False)
    rows_downloaded = Column(Integer, nullable=False, default=0)
    zero_trade_observations_json = Column(Text, nullable=False, default="[]")
    last_price_year = Column(Integer, nullable=True)
    last_price_month = Column(Integer, nullable=True)
    last_price_day = Column(Integer, nullable=True)
    persistence_status = Column(String(30), nullable=False, default="NOT_ATTEMPTED")
    detail = Column(String, nullable=True)
    recorded_at = Column(DateTime, nullable=False, default=_utc_now_naive)

    __table_args__ = (
        UniqueConstraint("run_id", "company_id", name="uq_market_extraction_run_company"),
        Index("ix_market_extraction_symbol_classification", "classification", "recorded_at"),
    )


class MarketExtractionReviewItem(Base):
    __tablename__ = "market_extraction_review_items"

    review_id = Column(Integer, primary_key=True, autoincrement=True)
    industry_id = Column(Integer, ForeignKey("industries.industry_id", ondelete="RESTRICT"), nullable=False)
    company_id = Column(Integer, ForeignKey("companies.company_id", ondelete="RESTRICT"), nullable=False)
    start_year = Column(Integer, nullable=False)
    start_month = Column(Integer, nullable=False)
    start_day = Column(Integer, nullable=False)
    end_year = Column(Integer, nullable=False)
    end_month = Column(Integer, nullable=False)
    end_day = Column(Integer, nullable=False)
    classification = Column(String(30), nullable=False)
    reason = Column(String(500), nullable=False)
    status = Column(String(20), nullable=False, default="OPEN")
    first_seen_at = Column(DateTime, nullable=False, default=_utc_now_naive)
    last_seen_at = Column(DateTime, nullable=False, default=_utc_now_naive)
    resolved_at = Column(DateTime, nullable=True)
    resolved_by = Column(String(120), nullable=True)
    resolution_note = Column(String(500), nullable=True)

    __table_args__ = (
        CheckConstraint("status IN ('OPEN','RESOLVED')", name="chk_market_extraction_review_status"),
        CheckConstraint("length(trim(reason)) BETWEEN 1 AND 500", name="chk_market_extraction_review_reason"),
        Index("ix_market_extraction_review_open", "status", "industry_id", "company_id"),
    )
