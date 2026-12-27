from __future__ import annotations

import base64
import csv
import io
import json

from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import Response
from sqlalchemy.orm import Session

from src.api.dependencies import get_db, require_permission
from src.api.schemas import MarketExtractionRequest
from src.authentication import AuthenticatedPrincipal
from src.ingestion.market.acquisition import acquire_industry
from src.models.entity import Industry

router = APIRouter(prefix="/market-extraction", tags=["market extraction"])


@router.post("/industries/{industry_id}/csv")
def export_industry_market_csv(
    industry_id: int,
    payload: MarketExtractionRequest,
    session: Session = Depends(get_db),
    _principal: AuthenticatedPrincipal = Depends(require_permission("market.correction")),
) -> Response:
    """Download an industry CSV. This endpoint is strictly read-only."""
    if session.get(Industry, industry_id) is None:
        raise HTTPException(status_code=404, detail="INDUSTRY_NOT_FOUND")
    try:
        outcome = acquire_industry(
            session, industry_id, initial_start_date=payload.initial_start_date
        )
    except ValueError as exc:
        session.rollback()
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    except Exception as exc:
        session.rollback()
        raise HTTPException(
            status_code=502,
            detail=f"MARKET_EXTRACTION_EXECUTION_FAILED:{type(exc).__name__}",
        ) from exc

    buffer = io.StringIO(newline="")
    writer = csv.writer(buffer)
    writer.writerow([
        "J-Date", "Open", "High", "Low", "Close", "Final",
        "Volume", "Value", "No", "Ticker", "Name", "Market",
    ])
    row_count = 0
    for symbol in outcome.symbols:
        if symbol.status != "RESOLVED" or symbol.provider_result is None:
            continue
        for row in symbol.provider_result.rows:
            writer.writerow([
                row.source_jalali_date or (
                    f"{row.jalali_year:04}-{row.jalali_month:02}-{row.jalali_day:02}"
                ),
                row.open_price if row.open_price is not None else "",
                row.high_price if row.high_price is not None else "",
                row.low_price if row.low_price is not None else "",
                row.close_price,
                getattr(row, "source_final", None) or "",
                row.volume,
                row.value,
                row.trade_count,
                row.ticker,
                row.source_name or "",
                getattr(row, "source_market", None) or "",
            ])
            row_count += 1

    failed = [
        symbol.ticker for symbol in outcome.symbols
        if symbol.status not in {"RESOLVED", "UP_TO_DATE"}
    ]
    failed_header = base64.urlsafe_b64encode(
        json.dumps(failed[:50], ensure_ascii=False).encode("utf-8")
    ).decode("ascii")
    content = buffer.getvalue().encode("utf-8-sig")
    headers = {
        "Content-Disposition": f'attachment; filename="industry_{industry_id}_price_history.csv"',
        "X-Extraction-Status": outcome.extraction_status,
        "X-Symbols-Expected": str(outcome.symbols_expected),
        "X-Symbols-Resolved": str(outcome.symbols_resolved),
        "X-Rows-Downloaded": str(row_count),
        "X-Failed-Symbols": failed_header,
        "X-Failed-Symbols-Count": str(len(failed)),
        "X-Extraction-Start-Date": outcome.start_date,
        "X-Extraction-End-Date": outcome.end_date,
    }
    return Response(content=content, media_type="text/csv", headers=headers)
