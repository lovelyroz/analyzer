from __future__ import annotations

from src.api.operation_logging import log_api_failure

import hashlib
import os
import tempfile
from pathlib import Path

from fastapi import APIRouter, Depends, HTTPException, Query, Request
from sqlalchemy.orm import Session

from src.api.dependencies import get_db, require_permission
from src.api.schemas import IngestionResultResponse
from src.authentication import AuthenticatedPrincipal
from src.ingestion.fx.ingestion import ingest_fx_xlsx_for_profile
from src.ingestion.market.ingestion import ingest_ohlc_csv

router = APIRouter(prefix="/ingestion", tags=["ingestion"])
MAX_UPLOAD_BYTES = 20 * 1024 * 1024


def _validate_market_filename(filename: str) -> None:
    source_path = Path(filename)
    if source_path.suffix.lower() != ".csv":
        raise HTTPException(status_code=415, detail="MARKET_CSV_REQUIRED")
    if not source_path.stem.lower().endswith("_price_history"):
        raise HTTPException(status_code=422, detail="MARKET_PRICE_HISTORY_FILENAME_REQUIRED")


async def _save_upload(request: Request, *, suffix: str) -> tuple[Path, str, int]:
    descriptor, raw_path = tempfile.mkstemp(prefix="analyzer-ingest-", suffix=suffix)
    path = Path(raw_path)
    digest = hashlib.sha256()
    length = 0
    try:
        with os.fdopen(descriptor, "wb") as handle:
            async for chunk in request.stream():
                length += len(chunk)
                if length > MAX_UPLOAD_BYTES:
                    raise HTTPException(status_code=413, detail="UPLOAD_TOO_LARGE")
                handle.write(chunk)
                digest.update(chunk)
        if length == 0:
            raise HTTPException(status_code=422, detail="UPLOAD_EMPTY")
    except Exception as exc:
        log_api_failure("ingestion.stage_upload", exc, exc_traceback=exc.__traceback__)
        path.unlink(missing_ok=True)
        raise
    return path, digest.hexdigest(), length


def _response(result: object, *, sha256: str, byte_length: int) -> IngestionResultResponse:
    return IngestionResultResponse(
        ingestion_id=int(result.ingestion_id),
        status=str(result.status),
        records_found=int(result.records_found),
        records_inserted=int(result.records_inserted),
        records_failed=int(result.records_failed),
        records_duplicated=int(getattr(result, "records_duplicated", 0)),
        records_invalid=int(getattr(result, "records_invalid", 0)),
        source_sha256=sha256,
        source_byte_length=byte_length,
    )


@router.post("/market-csv", response_model=IngestionResultResponse)
async def ingest_market_csv(
    request: Request,
    filename: str = Query(min_length=1, max_length=255),
    session: Session = Depends(get_db),
    principal: AuthenticatedPrincipal = Depends(require_permission("market.correction")),
) -> IngestionResultResponse:
    _validate_market_filename(filename)
    path, digest, length = await _save_upload(request, suffix=".csv")
    try:
        result = ingest_ohlc_csv(session, path, principal=principal)
        return _response(result, sha256=digest, byte_length=length)
    except ValueError as exc:
        log_api_failure("ingestion.market_csv", exc, exc_traceback=exc.__traceback__)
        session.rollback()
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    finally:
        path.unlink(missing_ok=True)


@router.post("/fx-xlsx", response_model=IngestionResultResponse)
async def ingest_fx_xlsx(
    request: Request,
    filename: str = Query(min_length=1, max_length=255),
    profile_key: str = Query(min_length=1, max_length=100),
    version_number: int = Query(ge=1),
    session: Session = Depends(get_db),
    principal: AuthenticatedPrincipal = Depends(require_permission("market.correction")),
) -> IngestionResultResponse:
    if Path(filename).suffix.lower() != ".xlsx":
        raise HTTPException(status_code=415, detail="FX_XLSX_REQUIRED")
    path, digest, length = await _save_upload(request, suffix=".xlsx")
    try:
        result = ingest_fx_xlsx_for_profile(
            session,
            path,
            profile_key=profile_key,
            version_number=version_number,
            principal=principal,
        )
        return _response(result, sha256=digest, byte_length=length)
    except ValueError as exc:
        log_api_failure("ingestion.fx_xlsx", exc, exc_traceback=exc.__traceback__)
        session.rollback()
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    finally:
        path.unlink(missing_ok=True)
