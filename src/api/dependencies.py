from __future__ import annotations

import logging
from collections.abc import Generator
from typing import Callable

from fastapi import Depends, HTTPException, Request, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy import event
from sqlalchemy.orm import Session

from src.authentication import (
    AuthenticatedPrincipal,
    AuthenticationError,
    require_permission_actor,
    resolve_session_principal,
)
from src.core.database import SessionLocal

_bearer = HTTPBearer(auto_error=False)
database_logger = logging.getLogger("analyzer.api.database")


def get_db(request: Request) -> Generator[Session, None, None]:
    """Own and audit one SQLAlchemy session for the lifetime of an API request."""
    request_id = getattr(request.state, "request_id", "unavailable")
    method = request.method
    path = request.url.path
    session = SessionLocal()

    def transaction_committed(current: Session) -> None:
        database_logger.info(
            "db_transaction_committed request_id=%s method=%s path=%s",
            request_id, method, path,
        )

    def transaction_rolled_back(current: Session) -> None:
        database_logger.warning(
            "db_transaction_rolled_back request_id=%s method=%s path=%s",
            request_id, method, path,
        )

    event.listen(session, "after_commit", transaction_committed)
    event.listen(session, "after_rollback", transaction_rolled_back)
    database_logger.info(
        "db_session_opened request_id=%s method=%s path=%s",
        request_id, method, path,
    )
    try:
        yield session
    finally:
        try:
            session.close()
        except Exception as exc:
            database_logger.error(
                "db_session_close_failed request_id=%s method=%s path=%s exception_type=%s",
                request_id, method, path, type(exc).__name__,
            )
            raise
        finally:
            database_logger.info(
                "db_session_closed request_id=%s method=%s path=%s",
                request_id, method, path,
            )


def get_current_principal(
    credentials: HTTPAuthorizationCredentials | None = Depends(_bearer),
    session: Session = Depends(get_db),
) -> AuthenticatedPrincipal:
    if credentials is None or credentials.scheme.lower() != "bearer":
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="AUTHENTICATION_REQUIRED",
            headers={"WWW-Authenticate": "Bearer"},
        )
    try:
        return resolve_session_principal(session, credentials.credentials)
    except AuthenticationError as exc:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=str(exc),
            headers={"WWW-Authenticate": "Bearer"},
        ) from exc


def require_permission(permission: str) -> Callable[..., AuthenticatedPrincipal]:
    """Build a dependency that checks a live principal's role permission."""

    def dependency(
        principal: AuthenticatedPrincipal = Depends(get_current_principal),
        session: Session = Depends(get_db),
    ) -> AuthenticatedPrincipal:
        try:
            require_permission_actor(session, principal, permission=permission)
        except PermissionError as exc:
            code = str(exc)
            http_status = (
                status.HTTP_403_FORBIDDEN
                if code == "APPLICATION_PERMISSION_DENIED"
                else status.HTTP_401_UNAUTHORIZED
            )
            raise HTTPException(status_code=http_status, detail=code) from exc
        return principal

    return dependency
