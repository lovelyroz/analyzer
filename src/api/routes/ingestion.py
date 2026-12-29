from __future__ import annotations

import csv
import hashlib
import os
import tempfile
import zipfile
from pathlib import Path

from fastapi import APIRouter, Depends, HTTPException, Query, Request
from sqlalchemy.orm import Session

from src.api.dependencies import get_db, require_permission
from src.api.schemas import IngestionResultResponse
from src.authentication import AuthenticatedPrincipal
from src.ingestion.fx.ingestion import ingest_fx_xlsx_for_profile
from src.ingestion.market.adapter import load_ohlc_csv_rows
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
    except Exception:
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
        session.rollback()
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    finally:
        path.unlink(missing_ok=True)


@router.post("/market-csv-batch", response_model=IngestionResultResponse)
async def ingest_market_csv_batch(
    request: Request,
    filename: str = Query(min_length=1, max_length=255),
    session: Session = Depends(get_db),
    principal: AuthenticatedPrincipal = Depends(require_permission("market.correction")),
) -> IngestionResultResponse:
    """Validate every CSV in a ZIP, then ingest the complete set atomically."""
    if Path(filename).suffix.lower() != ".zip":
        raise HTTPException(status_code=415, detail="MARKET_CSV_ZIP_REQUIRED")
    archive_path, digest, length = await _save_upload(request, suffix=".zip")
    merged_path: Path | None = None
    try:
        try:
            archive = zipfile.ZipFile(archive_path)
        except zipfile.BadZipFile as exc:
            raise HTTPException(status_code=422, detail="INVALID_MARKET_CSV_ARCHIVE") from exc

        with archive:
            members = [item for item in archive.infolist() if not item.is_dir()]
            if not members or len(members) > 100:
                raise HTTPException(status_code=422, detail="MARKET_CSV_BATCH_FILE_COUNT_INVALID")
            names: set[str] = set()
            total_uncompressed = 0
            parsed_files = []
            with tempfile.TemporaryDirectory(prefix="analyzer-market-batch-") as temp_dir:
                root = Path(temp_dir)
                for member in members:
                    member_name = member.filename
                    if (
                        Path(member_name).name != member_name
                        or "/" in member_name
                        or "\\" in member_name
                        or member_name in names
                    ):
                        raise HTTPException(status_code=422, detail="MARKET_CSV_ARCHIVE_PATH_INVALID")
                    names.add(member_name)
                    _validate_market_filename(member_name)
                    total_uncompressed += member.file_size
                    if total_uncompressed > 100 * 1024 * 1024:
                        raise HTTPException(status_code=413, detail="MARKET_CSV_BATCH_UNCOMPRESSED_TOO_LARGE")
                    raw = archive.read(member)
                    csv_path = root / member_name
                    csv_path.write_bytes(raw)
                    parsed = load_ohlc_csv_rows(csv_path)
                    if parsed.errors or not parsed.rows:
                        raise HTTPException(
                            status_code=422,
                            detail=f"MARKET_CSV_FILE_INVALID:{member_name}:"
                                   f"{len(parsed.errors) + (0 if parsed.rows else 1)}_ISSUES",
                        )
                    parsed_files.append((member_name, parsed.rows))

                # Normalize all source files into one canonical CSV. The
                # existing ingestion service then checks cross-file keys and
                # DB keys in one transaction; any duplicate rejects all rows.
                merged_path = root / "market_batch_price_history.csv"
                with merged_path.open("w", encoding="utf-8-sig", newline="") as handle:
                    writer = csv.writer(handle)
                    writer.writerow([
                        "J-Date", "Open", "High", "Low", "Close",
                        "Volume", "Value", "No", "Ticker", "Name",
                    ])
                    for _name, rows in parsed_files:
                        for row in rows:
                            writer.writerow([
                                row.source_jalali_date or (
                                    f"{row.jalali_year:04}-{row.jalali_month:02}-{row.jalali_day:02}"
                                ),
                                row.open_price if row.open_price is not None else "",
                                row.high_price if row.high_price is not None else "",
                                row.low_price if row.low_price is not None else "",
                                row.close_price,
                                row.volume,
                                row.value,
                                row.trade_count,
                                row.ticker,
                                row.source_name or "",
                            ])
                result = ingest_ohlc_csv(session, merged_path, principal=principal)
                return _response(result, sha256=digest, byte_length=length)
    except HTTPException:
        session.rollback()
        raise
    except ValueError as exc:
        session.rollback()
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    finally:
        archive_path.unlink(missing_ok=True)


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
        session.rollback()
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    finally:
        path.unlink(missing_ok=True)
