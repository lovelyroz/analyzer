from sqlalchemy import Column, Integer, BigInteger, Date, Numeric, ForeignKey, UniqueConstraint, String, CheckConstraint, Index, text, DateTime
from src.core.database import Base


class MarketDaily(Base):
    __tablename__ = "market_daily"

    market_data_id = Column(Integer, primary_key=True, autoincrement=True)
    company_id = Column(Integer, ForeignKey("companies.company_id"), nullable=False)
    trade_date = Column(Date, nullable=True)  # retained for backward compatibility; may be null for Jalali-sourced rows
    # Jalali components (source calendar). Month is independent of year for cross-year same-month analysis.
    jalali_year = Column(Integer, nullable=True)
    jalali_month = Column(Integer, nullable=True)  # 1..12
    jalali_day = Column(Integer, nullable=True)
    open_price = Column(Numeric(precision=18, scale=2), nullable=True)
    high_price = Column(Numeric(precision=18, scale=2), nullable=True)
    low_price = Column(Numeric(precision=18, scale=2), nullable=True)
    close_price = Column(Numeric(precision=18, scale=2), nullable=True)
    adjusted_close = Column(Numeric(precision=18, scale=2), nullable=True)
    # Trading volume can exceed signed 32-bit range; BigInteger supports 64-bit counts.
    volume = Column(BigInteger, nullable=True)
    value = Column(Numeric(precision=24, scale=2), nullable=True)
    trade_count = Column(Integer, nullable=True)
    source_jalali_date = Column(String(20), nullable=True)
    source_ticker = Column(String(100), nullable=True)
    source_name = Column(String(200), nullable=True)
    source = Column(String(100), nullable=True)

    __table_args__ = (
        UniqueConstraint("company_id", "trade_date", name="uq_company_trade_date"),
        CheckConstraint(
            "jalali_month IS NULL OR (jalali_month >= 1 AND jalali_month <= 12)",
            name="chk_jalali_month",
        ),
        CheckConstraint(
            "jalali_day IS NULL OR (jalali_day >= 1 AND jalali_day <= 31)",
            name="chk_jalali_day",
        ),
        CheckConstraint(
            "(jalali_year IS NULL AND jalali_month IS NULL AND jalali_day IS NULL) OR "
            "(jalali_year IS NOT NULL AND jalali_month IS NOT NULL AND jalali_day IS NOT NULL)",
            name="chk_market_jalali_identity_complete",
        ),
        Index("uq_market_daily_jalali_identity", "company_id", "jalali_year", "jalali_month", "jalali_day",
              unique=True,
              sqlite_where=text("jalali_year IS NOT NULL AND jalali_month IS NOT NULL AND jalali_day IS NOT NULL")),
    )


class MarketDailyCorrection(Base):
    """Append-only audit record authorizing one exact MarketDaily payload correction."""

    __tablename__ = "market_daily_corrections"

    correction_id = Column(Integer, primary_key=True, autoincrement=True)
    market_data_id = Column(
        Integer, ForeignKey("market_daily.market_data_id", ondelete="RESTRICT"),
        nullable=False, index=True,
    )
    prior_payload_json = Column(String, nullable=False)
    corrected_payload_json = Column(String, nullable=False)
    reason = Column(String(500), nullable=False)
    authorized_actor = Column(String(120), nullable=False)
    recorded_at = Column(DateTime, nullable=False, server_default=text("CURRENT_TIMESTAMP"))

    __table_args__ = (
        CheckConstraint("length(trim(reason)) > 0 AND length(reason) <= 500",
                        name="chk_market_correction_reason"),
        CheckConstraint("length(trim(authorized_actor)) > 0 AND length(authorized_actor) <= 120",
                        name="chk_market_correction_actor"),
        CheckConstraint("prior_payload_json != corrected_payload_json",
                        name="chk_market_correction_changes_payload"),
        UniqueConstraint("market_data_id", "prior_payload_json",
                         name="uq_market_correction_prior_payload"),
    )
