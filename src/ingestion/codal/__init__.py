"""CODAL persistence facade for already parsed report rows."""

from src.ingestion.codal.ingestion import (
    ingest_codal_report,
    ingest_codal_report_with_session_factory,
)

__all__ = ["ingest_codal_report", "ingest_codal_report_with_session_factory"]
