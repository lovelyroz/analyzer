"""Revocable local desktop authentication sessions."""
from sqlalchemy import Column, DateTime, ForeignKey, Integer, String, text
from src.core.database import Base


class ApplicationSession(Base):
    __tablename__ = "application_sessions"

    session_id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(
        Integer, ForeignKey("application_users.user_id", ondelete="RESTRICT"),
        nullable=False, index=True,
    )
    token_sha256 = Column(String(64), nullable=False, unique=True)
    created_at = Column(DateTime, nullable=False, server_default=text("CURRENT_TIMESTAMP"))
    expires_at = Column(DateTime, nullable=False)
    revoked_at = Column(DateTime, nullable=True)
