from __future__ import annotations

from src.api.operation_logging import log_api_failure

import json

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy import select
from sqlalchemy.orm import Session

from src.api.dependencies import get_db, require_permission
from src.api.schemas import (
    MarketExtractionRequest,
    MarketExtractionRunResponse,
    MarketExtractionSymbolResponse,
)
from src.authentication import AuthenticatedPrincipal
from src.ingestion.market.acquisition import acquire_industry
from src.ingestion.market.persistence import persist_industry_acquisition
from src.models.entity import Industry
from src.models.market_extraction import (
    MarketExtractionReviewItem,
    MarketExtractionRun,
    MarketExtractionSymbolResult,
)

router = APIRouter(prefix="/market-extraction", tags=["market extraction"])


def _run_response(session: Session, run_id: int) -> MarketExtractionRunResponse:
    run = session.get(MarketExtractionRun, run_id)
    if run is None:
        raise HTTPException(status_code=404, detail="MARKET_EXTRACTION_RUN_NOT_FOUND")
    symbol_rows = session.scalars(
        select(MarketExtractionSymbolResult)
        .where(MarketExtractionSymbolResult.run_id == run_id)
        .order_by(MarketExtractionSymbolResult.ticker, MarketExtractionSymbolResult.company_id)
    ).all()
    return MarketExtractionRunResponse(
        run_id=run.run_id,
        industry_id=run.industry_id,
        start_date=f"{run.start_year:04}-{run.start_month:02}-{run.start_day:02}",
        end_date=f"{run.end_year:04}-{run.end_month:02}-{run.end_day:02}",
        extraction_status=run.extraction_status,
        persistence_status=run.persistence_status,
        symbols_expected=run.symbols_expected,
        symbols_resolved=run.symbols_resolved,
        rows_downloaded=run.rows_downloaded,
        rows_inserted=run.rows_inserted,
        rows_duplicated=run.rows_duplicated,
        industry_watermark_advanced=bool(run.industry_watermark_advanced),
        detail=run.error_detail,
        symbols=[
            MarketExtractionSymbolResponse(
                company_id=row.company_id,
                ticker=row.ticker,
                start_date=f"{row.start_year:04}-{row.start_month:02}-{row.start_day:02}",
                end_date=f"{row.end_year:04}-{row.end_month:02}-{row.end_day:02}",
                classification=row.classification,
                rows_downloaded=row.rows_downloaded,
                zero_trade_observations=[
                    tuple(day) for day in json.loads(row.zero_trade_observations_json or "[]")
                ],
                persistence_status=row.persistence_status,
                detail=row.detail,
            )
            for row in symbol_rows
        ],
    )


@router.post(
    "/industries/{industry_id}/run",
    response_model=MarketExtractionRunResponse,
)
def run_industry_market_extraction(
    industry_id: int,
    payload: MarketExtractionRequest,
    session: Session = Depends(get_db),
    _principal: AuthenticatedPrincipal = Depends(require_permission("market.correction")),
) -> MarketExtractionRunResponse:
    if session.get(Industry, industry_id) is None:
        raise HTTPException(status_code=404, detail="INDUSTRY_NOT_FOUND")
    try:
        outcome = acquire_industry(
            session,
            industry_id,
            initial_start_date=payload.initial_start_date,
        )
        result = persist_industry_acquisition(session, outcome)
    except ValueError as exc:
        log_api_failure("market_extraction.run_industry", exc, exc_traceback=exc.__traceback__)
        session.rollback()
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    except Exception as exc:
        log_api_failure("market_extraction.run_industry", exc, exc_traceback=exc.__traceback__)
        session.rollback()
        raise HTTPException(
            status_code=502,
            detail=f"MARKET_EXTRACTION_EXECUTION_FAILED:{type(exc).__name__}",
        ) from exc
    return _run_response(session, int(result["run_id"]))


@router.get(
    "/runs/{run_id}",
    response_model=MarketExtractionRunResponse,
)
def get_market_extraction_run(
    run_id: int,
    session: Session = Depends(get_db),
    _principal: AuthenticatedPrincipal = Depends(require_permission("market.correction")),
) -> MarketExtractionRunResponse:
    return _run_response(session, run_id)


@router.get("/review-queue")
def list_market_extraction_review_queue(
    status: str = Query(default="OPEN", pattern=r"^(OPEN|RESOLVED|ALL)$"),
    limit: int = Query(default=200, ge=1, le=500),
    session: Session = Depends(get_db),
    _principal: AuthenticatedPrincipal = Depends(require_permission("market.correction")),
) -> list[dict[str, object]]:
    query = select(MarketExtractionReviewItem).order_by(
        MarketExtractionReviewItem.first_seen_at.desc(),
        MarketExtractionReviewItem.review_id.desc(),
    )
    if status != "ALL":
        query = query.where(MarketExtractionReviewItem.status == status)
    rows = session.scalars(query.limit(limit)).all()
    return [
        {
            "review_id": row.review_id,
            "industry_id": row.industry_id,
            "company_id": row.company_id,
            "start_date": f"{row.start_year:04}-{row.start_month:02}-{row.start_day:02}",
            "end_date": f"{row.end_year:04}-{row.end_month:02}-{row.end_day:02}",
            "classification": row.classification,
            "reason": row.reason,
            "status": row.status,
            "first_seen_at": row.first_seen_at.isoformat(),
            "last_seen_at": row.last_seen_at.isoformat(),
            "resolved_at": row.resolved_at.isoformat() if row.resolved_at else None,
            "resolved_by": row.resolved_by,
            "resolution_note": row.resolution_note,
        }
        for row in rows
    ]
