"""Password authentication and role authorization for the local desktop app."""
from __future__ import annotations

import hashlib
import hmac
import os
import re
import secrets
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone

from src.core.service_operation_logging import service_operation
from sqlalchemy import func, select, update
from sqlalchemy.orm import Session

from src.models.application_user import ApplicationUser
from src.models.application_session import ApplicationSession

_PASSWORD_ITERATIONS = 310_000
_LOCK_AFTER_FAILURES = 5
_LOCK_DURATION = timedelta(minutes=15)
_SESSION_DURATION = timedelta(hours=8)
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
    session_token: str

    def has_permission(self, permission: str) -> bool:
        permissions = {
            "ADMIN": {"market.correction", "users.manage", "company.manage", "feed_profile.approve", "feed_profile.manage", "logs.view"},
            "MARKET_APPROVER": {"market.correction", "feed_profile.approve"},
            "VIEWER": set(),
        }
        return permission in permissions.get(self.role, set())


class AuthenticationError(ValueError):
    pass


@service_operation("authentication.create_initial_admin")
def create_initial_admin(
    session: Session, *, username: str, display_name: str, password: str
) -> None:
    if session.scalar(select(func.count()).select_from(ApplicationUser)):
        raise AuthenticationError("INITIAL_ADMIN_ALREADY_EXISTS")
    _create_user(
        session, username=username, display_name=display_name,
        password=password, role="ADMIN",
    )


def _create_user(
    session: Session, *, username: str, display_name: str,
    password: str, role: str,
) -> ApplicationUser:
    username = username.strip().lower() if isinstance(username, str) else ""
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


@service_operation("authentication.create_user_as_admin")
def create_user_as_admin(
    session: Session, *, actor: AuthenticatedPrincipal,
    username: str, display_name: str, password: str, role: str,
) -> ApplicationUser:
    if not isinstance(actor, AuthenticatedPrincipal):
        raise PermissionError("USERS_MANAGE_PERMISSION_DENIED")
    _require_live_principal(session, actor, permission="users.manage")
    return _create_user(
        session, username=username, display_name=display_name,
        password=password, role=role,
    )



def _revoke_user_sessions(session: Session, user_id: int) -> None:
    session.execute(
        update(ApplicationSession)
        .where(
            ApplicationSession.user_id == user_id,
            ApplicationSession.revoked_at.is_(None),
        )
        .values(revoked_at=_utcnow())
    )


@service_operation("authentication.update_user_as_admin")
def update_user_as_admin(
    session: Session, *, actor: AuthenticatedPrincipal, user_id: int,
    username: str, display_name: str, role: str,
    new_password: str | None = None, allow_short_password: bool = False,
) -> ApplicationUser:
    _require_live_principal(session, actor, permission="users.manage")
    user = session.get(ApplicationUser, user_id)
    if user is None:
        raise AuthenticationError("USER_NOT_FOUND")
    if user.user_id == actor.user_id:
        raise AuthenticationError("USE_SELF_ACCOUNT_SETTINGS")
    normalized_username = username.strip().lower() if isinstance(username, str) else ""
    normalized_display = display_name.strip() if isinstance(display_name, str) else ""
    if not _USERNAME.fullmatch(normalized_username):
        raise AuthenticationError("USERNAME_FORMAT_INVALID")
    if not normalized_display or len(normalized_display) > 120:
        raise AuthenticationError("DISPLAY_NAME_INVALID")
    if role not in {"ADMIN", "MARKET_APPROVER", "VIEWER"}:
        raise AuthenticationError("USER_ROLE_INVALID")
    if user.is_active and user.role == "ADMIN" and role != "ADMIN":
        active_admins = session.scalar(
            select(func.count()).select_from(ApplicationUser).where(
                ApplicationUser.is_active.is_(True),
                ApplicationUser.role == "ADMIN",
            )
        ) or 0
        if active_admins <= 1:
            raise AuthenticationError("LAST_ACTIVE_ADMIN_REQUIRED")
    if new_password is not None:
        minimum = 1 if allow_short_password else 12
        if not isinstance(new_password, str) or not minimum <= len(new_password) <= 256:
            raise AuthenticationError("PASSWORD_LENGTH_INVALID")
        salt = bytes.fromhex(user.password_salt)
        user.password_hash = _password_material(new_password, salt)
        user.failed_login_attempts = 0
        user.locked_until = None
    user.username = normalized_username
    user.display_name = normalized_display
    user.role = role
    user.updated_at = _utcnow()
    _revoke_user_sessions(session, user.user_id)
    session.flush()
    return user


@service_operation("authentication.deactivate_user_as_admin")
def deactivate_user_as_admin(
    session: Session, *, actor: AuthenticatedPrincipal, user_id: int,
) -> ApplicationUser:
    _require_live_principal(session, actor, permission="users.manage")
    user = session.get(ApplicationUser, user_id)
    if user is None:
        raise AuthenticationError("USER_NOT_FOUND")
    if user.user_id == actor.user_id:
        raise AuthenticationError("CANNOT_DEACTIVATE_CURRENT_USER")
    if not user.is_active:
        raise AuthenticationError("USER_ALREADY_INACTIVE")
    if user.role == "ADMIN":
        active_admins = session.scalar(
            select(func.count()).select_from(ApplicationUser).where(
                ApplicationUser.is_active.is_(True),
                ApplicationUser.role == "ADMIN",
            )
        ) or 0
        if active_admins <= 1:
            raise AuthenticationError("LAST_ACTIVE_ADMIN_REQUIRED")
    user.is_active = False
    user.updated_at = _utcnow()
    _revoke_user_sessions(session, user.user_id)
    session.flush()
    return user



@service_operation("authentication.change_own_credentials")
def change_own_credentials(
    session: Session, *, principal: AuthenticatedPrincipal,
    current_password: str, new_password: str,
    allow_short_password: bool = False,
) -> None:
    user = _require_live_principal(session, principal, permission=None)
    supplied = _password_material(current_password, bytes.fromhex(user.password_salt))
    if not hmac.compare_digest(supplied, user.password_hash):
        raise AuthenticationError("CURRENT_PASSWORD_INVALID")
    if not isinstance(new_password, str):
        raise AuthenticationError("PASSWORD_LENGTH_INVALID")
    minimum = 1 if allow_short_password else 12
    if len(new_password) < minimum or len(new_password) > 256:
        raise AuthenticationError("PASSWORD_LENGTH_INVALID")
    # The existing salt is immutable by the database audit trigger; rotating
    # it is unnecessary for a password change. Re-hash with the existing salt.
    salt = bytes.fromhex(user.password_salt)
    user.password_hash = _password_material(new_password, salt)
    user.failed_login_attempts = 0
    user.locked_until = None
    # Revoke every session, including this one; the user must authenticate again.
    session.execute(
        update(ApplicationSession)
        .where(
            ApplicationSession.user_id == user.user_id,
            ApplicationSession.revoked_at.is_(None),
        )
        .values(revoked_at=_utcnow())
    )

@service_operation("authentication.authenticate")
def authenticate(session: Session, *, username: str, password: str) -> AuthenticatedPrincipal:
    username = username.strip() if isinstance(username, str) else ""
    user = session.scalar(
        select(ApplicationUser).where(ApplicationUser.username == username)
    )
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
    raw_token = secrets.token_urlsafe(32)
    session.add(ApplicationSession(
        user_id=user.user_id,
        token_sha256=hashlib.sha256(raw_token.encode("ascii")).hexdigest(),
        expires_at=now + _SESSION_DURATION,
    ))
    session.commit()
    return AuthenticatedPrincipal(
        user_id=user.user_id, username=user.username,
        display_name=user.display_name, role=user.role,
        session_token=raw_token,
    )


def _require_live_principal(
    session: Session, principal: AuthenticatedPrincipal, *, permission: str | None
) -> ApplicationUser:
    if not isinstance(principal, AuthenticatedPrincipal):
        raise PermissionError("APPLICATION_PRINCIPAL_REQUIRED")
    try:
        token_hash = hashlib.sha256(principal.session_token.encode("ascii")).hexdigest()
    except (AttributeError, UnicodeEncodeError):
        raise PermissionError("APPLICATION_SESSION_INVALID_OR_EXPIRED")
    auth_session = session.scalar(
        select(ApplicationSession).where(
            ApplicationSession.user_id == principal.user_id,
            ApplicationSession.token_sha256 == token_hash,
            ApplicationSession.revoked_at.is_(None),
            ApplicationSession.expires_at > _utcnow(),
        )
    )
    user = session.get(ApplicationUser, principal.user_id)
    if auth_session is None or user is None or not user.is_active:
        raise PermissionError("APPLICATION_SESSION_INVALID_OR_EXPIRED")
    if user.username != principal.username or user.role != principal.role:
        raise PermissionError("APPLICATION_PRINCIPAL_STALE")
    if permission is not None and not principal.has_permission(permission):
        raise PermissionError("APPLICATION_PERMISSION_DENIED")
    return user



def require_permission_actor(
    session: Session, principal: AuthenticatedPrincipal, *, permission: str
) -> str:
    """Return a stable actor ID only after validating the live session and permission."""
    user = _require_live_principal(session, principal, permission=permission)
    return f"user:{user.user_id}:{user.username}"


def validate_principal(session: Session, principal: AuthenticatedPrincipal) -> None:
    _require_live_principal(session, principal, permission=None)


class PrincipalMarketCorrectionAuthorizer:
    """Bind correction permission to a live, database-backed login session."""

    def __init__(self, principal: AuthenticatedPrincipal):
        if not isinstance(principal, AuthenticatedPrincipal):
            raise TypeError("AUTHENTICATED_PRINCIPAL_REQUIRED")
        self.principal = principal

    def authorize_market_correction(self, session: Session, *, market_data_id: int) -> str:
        user = _require_live_principal(
            session, self.principal, permission="market.correction"
        )
        return f"user:{user.user_id}:{user.username}"


@service_operation("authentication.revoke_session")
def revoke_session(session: Session, principal: AuthenticatedPrincipal) -> None:
    token_hash = hashlib.sha256(principal.session_token.encode("ascii")).hexdigest()
    auth_session = session.scalar(
        select(ApplicationSession).where(
            ApplicationSession.user_id == principal.user_id,
            ApplicationSession.token_sha256 == token_hash,
            ApplicationSession.revoked_at.is_(None),
        )
    )
    if auth_session is not None:
        auth_session.revoked_at = _utcnow()
        session.commit()


def resolve_session_principal(
    session: Session, session_token: str
) -> AuthenticatedPrincipal:
    """Resolve an opaque API bearer token to a live database-backed principal."""
    if not isinstance(session_token, str) or not session_token:
        raise AuthenticationError("APPLICATION_SESSION_INVALID_OR_EXPIRED")
    try:
        token_hash = hashlib.sha256(session_token.encode("ascii")).hexdigest()
    except UnicodeEncodeError as exc:
        raise AuthenticationError("APPLICATION_SESSION_INVALID_OR_EXPIRED") from exc

    auth_session = session.scalar(
        select(ApplicationSession).where(
            ApplicationSession.token_sha256 == token_hash,
            ApplicationSession.revoked_at.is_(None),
            ApplicationSession.expires_at > _utcnow(),
        )
    )
    if auth_session is None:
        raise AuthenticationError("APPLICATION_SESSION_INVALID_OR_EXPIRED")

    user = session.get(ApplicationUser, auth_session.user_id)
    if user is None or not user.is_active:
        raise AuthenticationError("APPLICATION_SESSION_INVALID_OR_EXPIRED")

    principal = AuthenticatedPrincipal(
        user_id=user.user_id,
        username=user.username,
        display_name=user.display_name,
        role=user.role,
        session_token=session_token,
    )
    try:
        validate_principal(session, principal)
    except PermissionError as exc:
        raise AuthenticationError(str(exc)) from exc
    return principal
