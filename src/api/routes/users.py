from __future__ import annotations

from src.api.operation_logging import log_api_failure

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from src.api.dependencies import get_db, require_permission
from src.api.schemas import UserCreateRequest, UserResponse, UserUpdateRequest
from src.authentication import (
    AuthenticatedPrincipal,
    AuthenticationError,
    create_user_as_admin,
    update_user_as_admin,
    deactivate_user_as_admin,
)
from src.models.application_user import ApplicationUser

router = APIRouter(prefix="/users", tags=["users"])


def _integrity_error_detail(exc: IntegrityError, *, operation: str) -> str:
    message = str(getattr(exc, "orig", exc)).lower()
    if "unique constraint failed: application_users.username" in message:
        return "USERNAME_ALREADY_EXISTS"
    return f"USER_{operation}_CONSTRAINT_VIOLATION"


@router.get("", response_model=list[UserResponse])
def list_users(
    session: Session = Depends(get_db),
    _principal: AuthenticatedPrincipal = Depends(require_permission("users.manage")),
) -> list[UserResponse]:
    users = session.scalars(
        select(ApplicationUser).order_by(
            ApplicationUser.username, ApplicationUser.user_id
        )
    ).all()
    return [
        UserResponse(
            user_id=user.user_id,
            username=user.username,
            display_name=user.display_name,
            role=user.role,
            is_active=bool(user.is_active),
        )
        for user in users
    ]


@router.post("", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def create_user(
    payload: UserCreateRequest,
    session: Session = Depends(get_db),
    principal: AuthenticatedPrincipal = Depends(require_permission("users.manage")),
) -> UserResponse:
    try:
        user = create_user_as_admin(
            session,
            actor=principal,
            username=payload.username,
            display_name=payload.display_name,
            password=payload.password,
            role=payload.role,
        )
        session.commit()
        session.refresh(user)
    except AuthenticationError as exc:
        log_api_failure("users.create", exc, exc_traceback=exc.__traceback__)
        session.rollback()
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    except PermissionError as exc:
        log_api_failure("users.create", exc, exc_traceback=exc.__traceback__)
        session.rollback()
        raise HTTPException(status_code=403, detail=str(exc)) from exc
    except IntegrityError as exc:
        log_api_failure("users.create", exc, exc_traceback=exc.__traceback__)
        session.rollback()
        raise HTTPException(status_code=409, detail=_integrity_error_detail(exc, operation="CREATE")) from exc

    return UserResponse(
        user_id=user.user_id,
        username=user.username,
        display_name=user.display_name,
        role=user.role,
        is_active=bool(user.is_active),
    )



@router.put("/{user_id}", response_model=UserResponse)
def update_user(
    user_id: int,
    payload: UserUpdateRequest,
    session: Session = Depends(get_db),
    principal: AuthenticatedPrincipal = Depends(require_permission("users.manage")),
) -> UserResponse:
    import os

    try:
        user = update_user_as_admin(
            session, actor=principal, user_id=user_id,
            username=payload.username, display_name=payload.display_name,
            role=payload.role, new_password=payload.new_password,
            allow_short_password=os.environ.get("ANALYZER_ENV", "development").strip().lower() in {"development", "test"},
        )
        session.commit()
        session.refresh(user)
    except AuthenticationError as exc:
        log_api_failure("users.update", exc, exc_traceback=exc.__traceback__)
        session.rollback()
        code = str(exc)
        http_status = 404 if code == "USER_NOT_FOUND" else 422
        raise HTTPException(status_code=http_status, detail=code) from exc
    except PermissionError as exc:
        log_api_failure("users.update", exc, exc_traceback=exc.__traceback__)
        session.rollback()
        raise HTTPException(status_code=403, detail=str(exc)) from exc
    except IntegrityError as exc:
        log_api_failure("users.update", exc, exc_traceback=exc.__traceback__)
        session.rollback()
        raise HTTPException(status_code=409, detail=_integrity_error_detail(exc, operation="UPDATE")) from exc
    return UserResponse(
        user_id=user.user_id, username=user.username,
        display_name=user.display_name, role=user.role,
        is_active=bool(user.is_active),
    )


@router.post("/{user_id}/deactivate", response_model=UserResponse)
def deactivate_user(
    user_id: int,
    session: Session = Depends(get_db),
    principal: AuthenticatedPrincipal = Depends(require_permission("users.manage")),
) -> UserResponse:
    try:
        user = deactivate_user_as_admin(session, actor=principal, user_id=user_id)
        session.commit()
        session.refresh(user)
    except AuthenticationError as exc:
        log_api_failure("users.deactivate", exc, exc_traceback=exc.__traceback__)
        session.rollback()
        code = str(exc)
        http_status = 404 if code == "USER_NOT_FOUND" else 409
        raise HTTPException(status_code=http_status, detail=code) from exc
    except PermissionError as exc:
        log_api_failure("users.deactivate", exc, exc_traceback=exc.__traceback__)
        session.rollback()
        raise HTTPException(status_code=403, detail=str(exc)) from exc
    return UserResponse(
        user_id=user.user_id, username=user.username,
        display_name=user.display_name, role=user.role,
        is_active=bool(user.is_active),
    )
