from __future__ import annotations

from src.api.operation_logging import log_api_failure

from datetime import timezone
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from src.api.dependencies import get_db, require_permission
from src.api.schemas import ShareObservationCreateRequest, ShareObservationResponse
from src.authentication import AuthenticatedPrincipal
from src.ingestion.share_history import ShareObservationError, record_share_observation
from src.models.canonical_share import CanonicalShareObservation
from src.models.entity import Company

router = APIRouter(prefix="/companies/{company_id}/share-history", tags=["share history"])


def _require_active_company(session: Session, company_id: int) -> Company:
    company = session.get(Company, company_id)
    if company is None or not company.is_active:
        raise HTTPException(status_code=404, detail="COMPANY_NOT_FOUND")
    return company


def _response(row: CanonicalShareObservation) -> ShareObservationResponse:
    recorded_at = row.recorded_at
    if recorded_at.tzinfo is None:
        recorded_at_text = recorded_at.replace(tzinfo=timezone.utc).isoformat()
    else:
        recorded_at_text = recorded_at.isoformat()
    return ShareObservationResponse(
        share_observation_id=row.share_observation_id,
        company_id=row.company_id,
        shares_outstanding=row.shares_outstanding,
        effective_jalali_date=(
            row.effective_jalali_year,
            row.effective_jalali_month,
            row.effective_jalali_day,
        ),
        recorded_at_utc=recorded_at_text,
        recorded_by=row.recorded_by,
        change_reason=row.change_reason,
        supersedes_observation_id=row.supersedes_observation_id,
    )


@router.get("", response_model=list[ShareObservationResponse])
def list_share_history(
    company_id: int,
    session: Session = Depends(get_db),
    _principal: AuthenticatedPrincipal = Depends(require_permission("company.manage")),
) -> list[ShareObservationResponse]:
    _require_active_company(session, company_id)
    rows = session.scalars(
        select(CanonicalShareObservation)
        .where(CanonicalShareObservation.company_id == company_id)
        .order_by(
            CanonicalShareObservation.effective_jalali_year,
            CanonicalShareObservation.effective_jalali_month,
            CanonicalShareObservation.effective_jalali_day,
            CanonicalShareObservation.share_observation_id,
        )
    ).all()
    return [_response(row) for row in rows]


@router.post("", response_model=ShareObservationResponse, status_code=201)
def create_share_observation(
    company_id: int,
    payload: ShareObservationCreateRequest,
    session: Session = Depends(get_db),
    principal: AuthenticatedPrincipal = Depends(require_permission("company.manage")),
) -> ShareObservationResponse:
    _require_active_company(session, company_id)
    try:
        receipt = record_share_observation(
            session,
            company_id=company_id,
            shares_outstanding=payload.shares_outstanding,
            effective_jalali_date=payload.effective_jalali_date,
            recorded_by=f"user:{principal.user_id}:{principal.username}",
            change_reason=payload.change_reason,
            supersedes_observation_id=payload.supersedes_observation_id,
        )
        session.commit()
        row = session.get(
            CanonicalShareObservation, receipt.share_observation_id
        )
        if row is None:
            raise HTTPException(status_code=500, detail="SHARE_OBSERVATION_WRITE_FAILED")
        return _response(row)
    except ShareObservationError as exc:
        log_api_failure("shares.create_observation", exc, exc_traceback=exc.__traceback__)
        session.rollback()
        conflicts = {
            "SHARE_OBSERVATION_EXISTS_CORRECTION_REQUIRED",
            "SHARE_OBSERVATION_ALREADY_SUPERSEDED",
            "SHARE_OBSERVATION_DUPLICATE_VALUE",
            "SHARE_OBSERVATION_CONFLICT",
        }
        raise HTTPException(
            status_code=409 if exc.code in conflicts else 422,
            detail=exc.code,
        ) from exc
    except IntegrityError as exc:
        log_api_failure("shares.create_observation", exc, exc_traceback=exc.__traceback__)
        session.rollback()
        raise HTTPException(status_code=409, detail="SHARE_OBSERVATION_CONFLICT") from exc
