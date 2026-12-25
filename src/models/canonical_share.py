"""Append-only, company-total canonical share observations."""
from sqlalchemy import (
    BigInteger, CheckConstraint, Column, DateTime, ForeignKey, Index, Integer,
    String, UniqueConstraint, text,
)

from src.core.database import Base


class CanonicalShareObservation(Base):
    __tablename__ = "canonical_share_observations"

    share_observation_id = Column(Integer, primary_key=True, autoincrement=True)
    company_id = Column(Integer, ForeignKey("companies.company_id", ondelete="CASCADE"), nullable=False)
    shares_outstanding = Column(BigInteger, nullable=False)
    effective_jalali_year = Column(Integer, nullable=False)
    effective_jalali_month = Column(Integer, nullable=False)
    effective_jalali_day = Column(Integer, nullable=False)
    recorded_at = Column(DateTime, nullable=False,
                         server_default=text("CURRENT_TIMESTAMP"))
    # Nullable only for historical rows predating migration 22; new inserts are
    # guarded by a database trigger requiring both audit fields.
    recorded_by = Column(String(120), nullable=True)
    change_reason = Column(String(500), nullable=True)
    supersedes_observation_id = Column(
        Integer,
        ForeignKey("canonical_share_observations.share_observation_id"),
        nullable=True,
    )
    voided_at = Column(DateTime, nullable=True)
    voided_by = Column(String(120), nullable=True)
    void_reason = Column(String(500), nullable=True)

    __table_args__ = (
        CheckConstraint("shares_outstanding >= 0", name="chk_share_observation_nonnegative"),
        CheckConstraint("effective_jalali_year > 0", name="chk_share_observation_year"),
        CheckConstraint("effective_jalali_month BETWEEN 1 AND 12", name="chk_share_observation_month"),
        CheckConstraint("effective_jalali_day BETWEEN 1 AND 31", name="chk_share_observation_day"),
        UniqueConstraint("supersedes_observation_id", name="uq_share_observation_successor"),
        Index(
            "uq_share_observation_root_identity",
            "company_id", "effective_jalali_year", "effective_jalali_month", "effective_jalali_day",
            unique=True,
            sqlite_where=text("supersedes_observation_id IS NULL"),
        ),
    )


class CompanySoftwareLifecycle(Base):
    """Explicit company-use start date; no historical value is inferred."""
    __tablename__ = "company_software_lifecycle"

    company_id = Column(Integer, ForeignKey("companies.company_id", ondelete="CASCADE"), primary_key=True)
    software_use_start_jalali_year = Column(Integer, nullable=False)
    software_use_start_jalali_month = Column(Integer, nullable=False)
    software_use_start_jalali_day = Column(Integer, nullable=False)

    __table_args__ = (
        CheckConstraint("software_use_start_jalali_year > 0", name="chk_software_start_year"),
        CheckConstraint("software_use_start_jalali_month BETWEEN 1 AND 12", name="chk_software_start_month"),
        CheckConstraint("software_use_start_jalali_day BETWEEN 1 AND 31", name="chk_software_start_day"),
    )
