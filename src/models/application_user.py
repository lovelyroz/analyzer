"""Local application accounts for the desktop Analyzer client."""
from sqlalchemy import Boolean, CheckConstraint, Column, DateTime, Integer, String, text
from src.core.database import Base


class ApplicationUser(Base):
    __tablename__ = "application_users"
    __table_args__ = (
        CheckConstraint("role IN ('ADMIN','MARKET_APPROVER','VIEWER')",
                        name="ck_application_user_role"),
        CheckConstraint("length(trim(username)) BETWEEN 3 AND 80",
                        name="ck_application_user_username"),
        CheckConstraint("length(password_salt) >= 16 AND length(password_hash) = 64",
                        name="ck_application_user_password_material"),
    )

    user_id = Column(Integer, primary_key=True, autoincrement=True)
    username = Column(String(80), nullable=False, unique=True, index=True)
    display_name = Column(String(120), nullable=False)
    password_salt = Column(String(64), nullable=False)
    password_hash = Column(String(64), nullable=False)
    role = Column(String(30), nullable=False, default="VIEWER")
    is_active = Column(Boolean, nullable=False, default=True)
    failed_login_attempts = Column(Integer, nullable=False, default=0, server_default="0")
    locked_until = Column(DateTime, nullable=True)
    created_at = Column(DateTime, nullable=False, server_default=text("CURRENT_TIMESTAMP"))
    updated_at = Column(DateTime, nullable=False, server_default=text("CURRENT_TIMESTAMP"))
    last_login_at = Column(DateTime, nullable=True)
