"""CSV-only industry extraction audit; canonical market prices remain untouched."""
from __future__ import annotations
from datetime import datetime, timezone
from sqlalchemy.orm import Session
from src.core.service_operation_logging import service_operation
from src.ingestion.market.acquisition import IndustryAcquisition
from src.ingestion.market.persistence import _record_extraction_audit, RESOLVED_STATUSES
from src.models.market_extraction import MarketExtractionRun, MarketExtractionSymbolResult

@service_operation("ingestion.market.record_industry_csv_export")
def record_industry_csv_export(session: Session, outcome: IndustryAcquisition) -> int:
    """Record extraction/review results as exported, without persisting price rows."""
    if session.new or session.dirty or session.deleted:
        raise ValueError("DEDICATED_CLEAN_SESSION_REQUIRED")
    run_id = _record_extraction_audit(session, outcome)
    run = session.get(MarketExtractionRun, run_id)
    if run is None:
        raise RuntimeError("MARKET_EXTRACTION_AUDIT_RUN_MISSING")
    run.persistence_status = "CSV_PENDING_SAVE"
    run.rows_inserted = 0
    run.rows_duplicated = 0
    run.industry_watermark_advanced = False
    run.finished_at = datetime.now(timezone.utc).replace(tzinfo=None)
    for record in session.query(MarketExtractionSymbolResult).filter_by(run_id=run_id).all():
        record.persistence_status = "CSV_PENDING_SAVE" if record.classification in RESOLVED_STATUSES else "BLOCKED_EXTRACTION"
    session.commit()
    return run_id


@service_operation("ingestion.market.finalize_industry_csv_export")
def finalize_industry_csv_export(session: Session, run_id: int, *, saved: bool) -> None:
    """Finalize the CSV audit only after the desktop confirms the file operation."""
    run = session.get(MarketExtractionRun, run_id)
    if run is None:
        raise ValueError("MARKET_EXTRACTION_RUN_NOT_FOUND")
    target = "CSV_READY" if saved else "CSV_SAVE_FAILED"
    if run.persistence_status not in {"CSV_PENDING_SAVE", target}:
        raise ValueError("MARKET_EXTRACTION_CSV_SAVE_ALREADY_FINALIZED")
    run.persistence_status = target
    for record in session.query(MarketExtractionSymbolResult).filter_by(run_id=run_id).all():
        if record.classification in RESOLVED_STATUSES:
            record.persistence_status = target
    session.commit()
