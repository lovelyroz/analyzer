"""Password authentication and role authorization for the local desktop app."""
from __future__ import annotations

import hashlib
import hmac
import os
import re
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from src.models.application_user import ApplicationUser

_PASSWORD_ITERATIONS = 310_000
_LOCK_AFTER_FAILURES = 5
_LOCK_DURATION = timedelta(minutes=15)
_USERNAME = re.compile(r"^[A-Za-z0-9_.-]{3,80}$")


def _utcnow() -> datetime:
    return datetime.now(timezone.utc).replace(tzinfo=None)


def _password_material(password: str, salt: bytes) -> str:
    return hashlib.pbkdf2_hmac(
        "sha256", password.encode("utf-8"), salt, _PASSWORD_ITERATIONS
    ).hex()


@dataclass(frozen=True)
class AuthenticatedPrincipal:
    user_id: int
    username: str
    display_name: str
    role: str

    def has_permission(self, permission: str) -> bool:
        permissions = {
            "ADMIN": {"market.correction", "users.manage"},
            "MARKET_APPROVER": {"market.correction"},
            "VIEWER": set(),
        }
        return permission in permissions.get(self.role, set())


class AuthenticationError(ValueError):
    pass


def create_initial_admin(
    session: Session, *, username: str, display_name: str, password: str
) -> None:
    if session.scalar(select(func.count()).select_from(ApplicationUser)):
        raise AuthenticationError("INITIAL_ADMIN_ALREADY_EXISTS")
    create_user(
        session, username=username, display_name=display_name,
        password=password, role="ADMIN",
    )


def create_user(
    session: Session, *, username: str, display_name: str,
    password: str, role: str,
) -> ApplicationUser:
    username = username.strip() if isinstance(username, str) else ""
    display_name = display_name.strip() if isinstance(display_name, str) else ""
    if not _USERNAME.fullmatch(username):
        raise AuthenticationError("USERNAME_FORMAT_INVALID")
    if not display_name or len(display_name) > 120:
        raise AuthenticationError("DISPLAY_NAME_INVALID")
    if not isinstance(password, str) or len(password) < 12 or len(password) > 256:
        raise AuthenticationError("PASSWORD_LENGTH_INVALID")
    if role not in {"ADMIN", "MARKET_APPROVER", "VIEWER"}:
        raise AuthenticationError("USER_ROLE_INVALID")
    salt = os.urandom(24)
    user = ApplicationUser(
        username=username, display_name=display_name,
        password_salt=salt.hex(), password_hash=_password_material(password, salt),
        role=role, is_active=True, failed_login_attempts=0,
    )
    session.add(user)
    session.flush()
    return user


def authenticate(session: Session, *, username: str, password: str) -> AuthenticatedPrincipal:
    username = username.strip() if isinstance(username, str) else ""
    user = session.scalar(
        select(ApplicationUser).where(ApplicationUser.username == username)
    )
    # Perform a real PBKDF2 calculation for unknown users as well.
    if user is None:
        _password_material(password if isinstance(password, str) else "", b"\0" * 24)
        raise AuthenticationError("INVALID_CREDENTIALS")
    now = _utcnow()
    if not user.is_active:
        raise AuthenticationError("ACCOUNT_INACTIVE")
    if user.locked_until is not None and user.locked_until > now:
        raise AuthenticationError("ACCOUNT_TEMPORARILY_LOCKED")

    supplied = _password_material(password, bytes.fromhex(user.password_salt)) if isinstance(password, str) else ""
    if not hmac.compare_digest(supplied, user.password_hash):
        user.failed_login_attempts += 1
        if user.failed_login_attempts >= _LOCK_AFTER_FAILURES:
            user.locked_until = now + _LOCK_DURATION
            user.failed_login_attempts = 0
        session.commit()
        raise AuthenticationError("INVALID_CREDENTIALS")

    user.failed_login_attempts = 0
    user.locked_until = None
    user.last_login_at = now
    session.commit()
    return AuthenticatedPrincipal(
        user_id=user.user_id, username=user.username,
        display_name=user.display_name, role=user.role,
    )


class PrincipalMarketCorrectionAuthorizer:
    """Bind correction permission to a principal produced by authenticate()."""

    def __init__(self, principal: AuthenticatedPrincipal):
        if not isinstance(principal, AuthenticatedPrincipal):
            raise TypeError("AUTHENTICATED_PRINCIPAL_REQUIRED")
        self.principal = principal

    def authorize_market_correction(self, session: Session, *, market_data_id: int) -> str:
        if not self.principal.has_permission("market.correction"):
            raise PermissionError("MARKET_CORRECTION_PERMISSION_DENIED")
        user = session.get(ApplicationUser, self.principal.user_id)
        if user is None or not user.is_active or user.username != self.principal.username:
            raise PermissionError("APPLICATION_ACCOUNT_INACTIVE")
        if user.role != self.principal.role or not self.principal.has_permission("market.correction"):
            raise PermissionError("MARKET_CORRECTION_PERMISSION_DENIED")
        return f"user:{user.user_id}:{user.username}"
