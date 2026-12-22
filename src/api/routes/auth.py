from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from src.api.dependencies import get_current_principal, get_db
from src.api.schemas import LoginRequest, LoginResponse, PrincipalResponse, StatusResponse
from src.authentication import (
    AuthenticatedPrincipal,
    AuthenticationError,
    authenticate,
    revoke_session,
)

router = APIRouter(prefix="/auth", tags=["authentication"])


def _principal_response(principal: AuthenticatedPrincipal) -> PrincipalResponse:
    return PrincipalResponse(
        user_id=principal.user_id,
        username=principal.username,
        display_name=principal.display_name,
        role=principal.role,
    )


@router.post("/login", response_model=LoginResponse)
def login(payload: LoginRequest, session: Session = Depends(get_db)) -> LoginResponse:
    try:
        principal = authenticate(
            session, username=payload.username, password=payload.password
        )
    except AuthenticationError as exc:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=str(exc),
            headers={"WWW-Authenticate": "Bearer"},
        ) from exc
    return LoginResponse(
        **_principal_response(principal).model_dump(),
        session_token=principal.session_token,
    )


@router.get("/me", response_model=PrincipalResponse)
def current_principal(
    principal: AuthenticatedPrincipal = Depends(get_current_principal),
) -> PrincipalResponse:
    return _principal_response(principal)


@router.post("/logout", response_model=StatusResponse)
def logout(
    principal: AuthenticatedPrincipal = Depends(get_current_principal),
    session: Session = Depends(get_db),
) -> StatusResponse:
    revoke_session(session, principal)
    return StatusResponse(status="revoked")
