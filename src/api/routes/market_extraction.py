from __future__ import annotations

from src.api.operation_logging import log_api_failure

import csv
import io
import json

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy import select
from sqlalchemy.orm import Session

from src.api.dependencies import get_db, require_permission
from src.api.schemas import (
    MarketExtractionRequest,
    MarketExtractionCsvSaveRequest,
    MarketExtractionRunResponse,
    MarketExtractionSymbolResponse,
)
from src.authentication import AuthenticatedPrincipal
from src.ingestion.market.acquisition import acquire_industry
from src.ingestion.market.export import record_industry_csv_export, finalize_industry_csv_export
from src.models.entity import Company, Industry
from src.models.market_extraction import (
    MarketExtractionReviewItem,
    MarketExtractionRun,
    MarketExtractionSymbolResult,
)

router = APIRouter(prefix="/market-extraction", tags=["market extraction"])


def _run_response(session: Session, run_id: int, *, csv_content: str | None = None, industry_name: str | None = None) -> MarketExtractionRunResponse:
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
        industry_name=industry_name,
        csv_content=csv_content,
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
    industry = session.get(Industry, industry_id)
    if industry is None:
        raise HTTPException(status_code=404, detail="INDUSTRY_NOT_FOUND")
    # acquire_industry ends its read transaction before provider I/O; retain
    # the scalar value because rollback may expire ORM instances.
    industry_name = industry.industry_name
    try:
        outcome = acquire_industry(
            session,
            industry_id,
            initial_start_date=payload.initial_start_date,
        )
        company_names = dict(
            session.query(Company.company_id, Company.company_name).filter(
                Company.company_id.in_([item.company_id for item in outcome.symbols])
            ).all()
        ) if outcome.symbols else {}
        buffer = io.StringIO(newline="")
        writer = csv.writer(buffer, lineterminator="\n")
        writer.writerow(["jdate", "ticker", "name", "open", "high", "low", "close", "volume", "no", "value"])
        for item in outcome.symbols:
            if item.status != "RESOLVED" or item.provider_result is None:
                continue
            for row in (item.provider_result.rows or []):
                if row.ticker != item.ticker:
                    raise ValueError("PROVIDER_TICKER_IDENTITY_MISMATCH")
                jdate = row.source_jalali_date or f"{row.jalali_year:04}-{row.jalali_month:02}-{row.jalali_day:02}"
                def number(value):
                    return "" if value is None else format(value, "f") if hasattr(value, "as_tuple") else str(value)
                writer.writerow([jdate, item.ticker, row.source_name or company_names.get(item.company_id, ""),
                    number(row.open_price), number(row.high_price), number(row.low_price),
                    number(row.close_price), row.volume, row.trade_count, number(row.value)])
        csv_content = buffer.getvalue()
        run_id = record_industry_csv_export(session, outcome)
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
    return _run_response(session, int(run_id), csv_content=csv_content, industry_name=industry_name)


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


@router.post("/runs/{run_id}/csv-save", response_model=MarketExtractionRunResponse)
def finalize_market_extraction_csv_save(
    run_id: int,
    payload: MarketExtractionCsvSaveRequest,
    session: Session = Depends(get_db),
    _principal: AuthenticatedPrincipal = Depends(require_permission("market.correction")),
) -> MarketExtractionRunResponse:
    try:
        finalize_industry_csv_export(session, run_id, saved=payload.saved)
    except ValueError as exc:
        session.rollback()
        code = str(exc)
        status_code = 404 if code == "MARKET_EXTRACTION_RUN_NOT_FOUND" else 409
        raise HTTPException(status_code=status_code, detail=code) from exc
    except Exception as exc:
        log_api_failure("market_extraction.finalize_csv_save", exc, exc_traceback=exc.__traceback__)
        session.rollback()
        raise HTTPException(status_code=500, detail="MARKET_EXTRACTION_CSV_SAVE_FINALIZATION_FAILED") from exc
    return _run_response(session, run_id)
