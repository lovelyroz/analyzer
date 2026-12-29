"""Stage 1 core persistence functions (CHANGE-007).

Format-specific adapters live under:
  src/ingestion/codal/
  src/ingestion/market/
  src/ingestion/fx/
Shared helpers live under:
  src/ingestion/common/

This module keeps the public core API stable for existing tests and callers.
Core responsibilities here:
  - DTOs (RawLineInput, FxRateInput, result types)
  - CODAL raw persistence (ingest_codal_report)
  - FX rate persistence from DTOs (ingest_fx_rates)
  - Thin facades that delegate format parsing to domain adapters
"""

from src.core.service_operation_logging import service_operation

import logging

_logger = logging.getLogger("analyzer.ingestion.fx")


from dataclasses import dataclass
from collections import Counter
from datetime import date, datetime, timezone
from decimal import Decimal
from pathlib import Path
from typing import Callable, Optional, Sequence, Tuple, Union

from sqlalchemy.orm import Session

from src.core.database import install_session_transaction_logging

from src.ingestion.codal.numbers import normalize_digits
from src.ingestion.common.atomic import (
    IngestionAuditError,
    create_started_run,
    finish_completed_run,
    finish_failed_run,
)
from src.ingestion.common.identity import find_fx_existing
from src.ingestion.common.parsing import parse_jalali_components as _parse_jalali_components
from src.ingestion.common.validation import VALID_FX_RATE_TYPES
from src.core.jalali import is_valid_jalali_components
from src.models.audit import IngestionRun
from src.authentication import AuthenticatedPrincipal
from src.models.fx import FXRate
from src.models.normalized import RawFinancialFact
from src.models.period import FinancialPeriod
from src.models.report import Report, ReportVersion

# Backward-compatible alias used by older tests/imports
_VALID_FX_RATE_TYPES = VALID_FX_RATE_TYPES
# Keep type validation stable when callers patch this module's clock class.
_DATETIME_TYPE = datetime


@dataclass(frozen=True)
class RawLineInput:
    """One extracted source line; numeric text is ASCII-normalized at CODAL persistence."""

    item_name: str
    value: Optional[Decimal] = None
    item_code: Optional[str] = None
    unit: Optional[str] = None
    currency: Optional[str] = None
    source_section: Optional[str] = None
    source_row: Optional[int] = None
    source_column: Optional[str] = None
    period_id: Optional[int] = None


def _ascii_text(value: Optional[str]) -> Optional[str]:
    """Normalize numeric characters in CODAL text fields before DB persistence."""
    if value is None:
        return None
    return normalize_digits(value)


def _utc_naive(value: datetime) -> datetime:
    if not isinstance(value, _DATETIME_TYPE):
        raise ValueError("CODAL_PUBLICATION_INVALID")
    if value.tzinfo is None:
        return value
    return value.astimezone(timezone.utc).replace(tzinfo=None)


def _raw_line_signature(line: RawLineInput, period_id: int) -> tuple[object, ...]:
    return (
        period_id,
        _ascii_text(line.item_name) or "",
        _ascii_text(line.item_code),
        line.value,
        _ascii_text(line.unit),
        _ascii_text(line.currency),
        _ascii_text(line.source_section),
        line.source_row,
        _ascii_text(line.source_column),
    )


def _stored_raw_fact_signature(fact: RawFinancialFact) -> tuple[object, ...]:
    return (
        fact.period_id,
        fact.raw_item_name,
        fact.raw_item_code,
        fact.value,
        fact.unit,
        fact.currency,
        fact.source_section,
        fact.source_row,
        fact.source_column,
    )


def _codal_failure_code(exc: Exception) -> str:
    allowed = {
        "CODAL_TRACKING_ID_REQUIRED", "CODAL_PUBLICATION_INVALID",
        "CODAL_REPORT_TYPE_REQUIRED", "FINANCIAL_PERIOD_NOT_FOUND",
        "FINANCIAL_PERIOD_COMPANY_MISMATCH", "CODAL_TRACKING_ID_CONFLICT",
        "CODAL_REPLAY_CONFLICT", "CODAL_LATE_ARRIVAL_UNRESOLVED",
        "CODAL_RESTATEMENT_STATUS_INVALID", "COMPANY_PRE_REGISTRATION_INCOMPLETE",
    }
    message = str(exc)
    return message if message in allowed else "CODAL_PERSISTENCE_FAILED"


@dataclass(frozen=True)
class ReportIngestionResult:
    ingestion_id: int
    report_id: int
    report_version_id: int
    raw_fact_count: int
    records_duplicated: int = 0


@dataclass(frozen=True)
class OhlcIngestionResult:
    ingestion_id: int
    records_found: int
    records_inserted: int
    records_updated: int
    records_failed: int
    status: str
    records_duplicated: int = 0
    records_invalid: int = 0


@dataclass(frozen=True)
class FxRateInput:
    """One FX observation. rate_type must distinguish FREE_MARKET vs OPERATIONAL.

    CHANGE-001: free-market and operational FX are never silently substituted.
    Date policy (same as market_daily / CHANGE-005 / CHANGE-006):
    - Prefer jalali_year/month/day from source Jalali string (no calendar conversion).
    - rate_date (Gregorian) is optional and left NULL for Jalali-sourced rows.
    - Identity for Jalali rows: (jalali_year, jalali_month, jalali_day, currency_from, currency_to, rate_type).
    - Identity for Gregorian-only rows: (rate_date, currency_from, currency_to, rate_type).
    """

    rate: Decimal
    rate_type: str
    rate_date: Optional[date] = None
    jalali_year: Optional[int] = None
    jalali_month: Optional[int] = None
    jalali_day: Optional[int] = None
    currency_from: str = "USD"
    currency_to: str = "IRR"
    source: Optional[str] = None


@dataclass(frozen=True)
class FxIngestionResult:
    ingestion_id: int
    records_found: int
    records_inserted: int
    records_updated: int
    records_failed: int
    status: str
    records_duplicated: int = 0
    records_invalid: int = 0


@service_operation("ingestion.service.ingest_codal_report")
def ingest_codal_report(
    session: Session,
    *,
    company_id: int,
    period_id: int,
    report_type: str,
    title: str,
    publication_datetime: datetime,
    raw_lines: Sequence[RawLineInput],
    codal_tracking_id: Optional[str] = None,
    source_url: Optional[str] = None,
    is_restated: bool = False,
) -> ReportIngestionResult:
    """Persist one CODAL report and extracted raw lines atomically.

    LEGACY SESSION-OWNING API: this function commits and rolls back the
    supplied Session. Callers must pass a dedicated, clean Session that is
    not shared with request handling or unrelated ORM/Core work. New
    operational integrations should use
    ingest_codal_report_with_session_factory with a factory that returns
    a fresh Session per call.

    All textual CODAL fields persisted here are normalized so Persian/Arabic
    digits cannot enter the database. Numeric values remain Decimal. The
    original source-file parsing is outside this persistence function.
    """
    # This legacy service commits/rolls back its own ingestion boundary. Refuse
    # to start if the caller already owns pending work, so the initial flush or
    # a later failure cannot persist or discard unrelated caller changes.
    if session.new or session.dirty or session.deleted:
        raise ValueError("CODAL_SESSION_HAS_PENDING_CALLER_CHANGES")

    raw_lines = tuple(raw_lines)
    run = IngestionRun(source="CODAL", status="STARTED", records_found=len(raw_lines))
    session.add(run)
    session.flush()
    started_run_id = run.ingestion_id

    # CODAL owns this Session's transaction boundary (the clean-session guard
    # above is mandatory). Make STARTED durable before touching business rows,
    # so a later rollback can transition this exact audit row to FAILED.
    try:
        session.commit()
    except Exception as start_exc:
        session.rollback()
        # If STARTED itself could not be committed, preserve the legacy
        # best-effort fallback: record a separate FAILED audit row.
        failed_run = IngestionRun(
            source="CODAL",
            status="FAILED",
            records_found=len(raw_lines),
            records_failed=len(raw_lines),
            error_log=_codal_failure_code(start_exc),
            finished_at=datetime.now(timezone.utc).replace(tzinfo=None),
        )
        try:
            session.add(failed_run)
            session.commit()
        except Exception:
            session.rollback()
            raise RuntimeError("CODAL_INGESTION_AUDIT_PERSISTENCE_FAILED") from start_exc
        raise

    try:
        normalized_report_type = _ascii_text(report_type) or ""
        normalized_title = _ascii_text(title) or ""
        normalized_tracking_id = _ascii_text(codal_tracking_id)
        normalized_source_url = _ascii_text(source_url)
        publication_datetime = _utc_naive(publication_datetime)

        if not normalized_tracking_id or not normalized_tracking_id.strip():
            raise ValueError("CODAL_TRACKING_ID_REQUIRED")
        if not normalized_report_type.strip():
            raise ValueError("CODAL_REPORT_TYPE_REQUIRED")
        if type(is_restated) is not bool:
            raise ValueError("CODAL_RESTATEMENT_STATUS_INVALID")

        requested_period_ids = {period_id}
        for line in raw_lines:
            if line.period_id is not None:
                if type(line.period_id) is not int:
                    raise ValueError("FINANCIAL_PERIOD_NOT_FOUND")
                requested_period_ids.add(line.period_id)
        for requested_period_id in requested_period_ids:
            period = session.get(FinancialPeriod, requested_period_id)
            if period is None:
                raise ValueError("FINANCIAL_PERIOD_NOT_FOUND")
            if period.company_id != company_id:
                raise ValueError("FINANCIAL_PERIOD_COMPANY_MISMATCH")

        from src.companies.service import (
            CompanyConfigurationError, require_company_report_readiness,
        )
        try:
            require_company_report_readiness(session, company_id)
        except CompanyConfigurationError as exc:
            raise ValueError("COMPANY_PRE_REGISTRATION_INCOMPLETE") from exc

        report = session.query(Report).filter_by(
            codal_tracking_id=normalized_tracking_id,
        ).one_or_none()

        if report is not None and (
            report.company_id != company_id
            or report.financial_period_id != period_id
            or report.report_type != normalized_report_type
        ):
            raise ValueError("CODAL_TRACKING_ID_CONFLICT")

        if report is None:
            report = Report(
                company_id=company_id,
                report_type=normalized_report_type,
                codal_tracking_id=normalized_tracking_id,
                title=normalized_title,
                financial_period_id=period_id,
                source_url=normalized_source_url,
            )
            session.add(report)
            session.flush()

        existing_versions = session.query(ReportVersion).filter_by(
            report_id=report.report_id,
        ).all()
        exact_publication = [
            version for version in existing_versions
            if _utc_naive(version.publication_datetime) == publication_datetime
        ]
        if len(exact_publication) > 1:
            raise ValueError("CODAL_REPLAY_CONFLICT")
        if exact_publication:
            existing_version = exact_publication[0]
            existing_facts = session.query(RawFinancialFact).filter_by(
                report_version_id=existing_version.report_version_id,
            ).all()
            expected = Counter(
                _raw_line_signature(
                    line, line.period_id if line.period_id is not None else period_id,
                )
                for line in raw_lines
            )
            actual = Counter(
                _stored_raw_fact_signature(fact) for fact in existing_facts
            )
            if (
                expected != actual
                or existing_version.is_restated != is_restated
                or report.title != normalized_title
                or report.source_url != normalized_source_url
            ):
                raise ValueError("CODAL_REPLAY_CONFLICT")
            run = session.get(IngestionRun, started_run_id)
            if run is None:
                raise RuntimeError("CODAL_STARTED_AUDIT_MISSING")
            run.status = "COMPLETED"
            run.records_inserted = 0
            run.records_updated = 0
            run.records_failed = 0
            run.finished_at = datetime.now(timezone.utc).replace(tzinfo=None)
            session.commit()
            return ReportIngestionResult(
                ingestion_id=started_run_id,
                report_id=report.report_id,
                report_version_id=existing_version.report_version_id,
                raw_fact_count=len(existing_facts),
                records_duplicated=len(existing_facts),
            )

        if report.title != normalized_title or report.source_url != normalized_source_url:
            raise ValueError("CODAL_TRACKING_ID_CONFLICT")

        latest_publication = max(
            (_utc_naive(version.publication_datetime) for version in existing_versions),
            default=None,
        )
        if latest_publication is not None and publication_datetime < latest_publication:
            raise ValueError("CODAL_LATE_ARRIVAL_UNRESOLVED")

        current_versions = [
            version for version in existing_versions if version.is_current_version
        ]
        if len(current_versions) > 1:
            raise ValueError("CODAL_REPLAY_CONFLICT")
        if current_versions:
            current_versions[0].is_current_version = False

        version_number = max(
            (version.version_number for version in existing_versions), default=0,
        ) + 1
        supersedes = max(
            existing_versions,
            key=lambda version: _utc_naive(version.publication_datetime),
            default=None,
        )
        version = ReportVersion(
            report_id=report.report_id,
            version_number=version_number,
            publication_datetime=publication_datetime,
            is_current_version=True,
            is_restated=is_restated,
            supersedes_version_id=None if supersedes is None else supersedes.report_version_id,
        )
        session.add(version)
        session.flush()

        facts = [
            RawFinancialFact(
                company_id=company_id,
                report_version_id=version.report_version_id,
                period_id=(line.period_id if line.period_id is not None else period_id),
                raw_item_name=_ascii_text(line.item_name) or "",
                raw_item_code=_ascii_text(line.item_code),
                value=line.value,
                unit=_ascii_text(line.unit),
                currency=_ascii_text(line.currency),
                source_section=_ascii_text(line.source_section),
                source_row=line.source_row,
                source_column=_ascii_text(line.source_column),
            )
            for line in raw_lines
        ]
        session.add_all(facts)
        run = session.get(IngestionRun, started_run_id)
        if run is None:
            raise RuntimeError("CODAL_STARTED_AUDIT_MISSING")
        run.status = "COMPLETED"
        run.records_inserted = len(facts)
        run.records_updated = 0
        run.records_failed = 0
        run.finished_at = datetime.now(timezone.utc).replace(tzinfo=None)
        session.commit()

        return ReportIngestionResult(
            ingestion_id=started_run_id,
            report_id=report.report_id,
            report_version_id=version.report_version_id,
            raw_fact_count=len(facts),
        )
    except Exception as exc:
        session.rollback()
        try:
            failed_run = session.get(IngestionRun, started_run_id)
            if failed_run is None:
                raise RuntimeError("CODAL_STARTED_AUDIT_MISSING")
            failed_run.status = "FAILED"
            failed_run.records_inserted = 0
            failed_run.records_updated = 0
            failed_run.records_failed = len(raw_lines)
            failed_run.error_log = _codal_failure_code(exc)
            failed_run.finished_at = datetime.now(timezone.utc).replace(tzinfo=None)
            session.commit()
        except Exception as audit_exc:
            session.rollback()
            raise RuntimeError("CODAL_INGESTION_AUDIT_PERSISTENCE_FAILED") from audit_exc
        raise



@service_operation("ingestion.service.ingest_codal_report_with_session_factory")
def ingest_codal_report_with_session_factory(
    session_factory: Callable[[], Session],
    *,
    company_id: int,
    period_id: int,
    report_type: str,
    title: str,
    publication_datetime: datetime,
    raw_lines: Sequence[RawLineInput],
    codal_tracking_id: Optional[str] = None,
    source_url: Optional[str] = None,
    is_restated: bool = False,
) -> ReportIngestionResult:
    """Persist CODAL through a fresh, service-owned Session.

    This is the preferred entry point when the caller has its own Session or
    transaction. The supplied factory must create a new Session for each call;
    that Session is always closed here. Caller-owned ORM/Core work is never
    committed or rolled back by this function.
    """
    install_session_transaction_logging(session_factory)
    owned_session = session_factory()
    try:
        return ingest_codal_report(
            owned_session,
            company_id=company_id,
            period_id=period_id,
            report_type=report_type,
            title=title,
            publication_datetime=publication_datetime,
            raw_lines=raw_lines,
            codal_tracking_id=codal_tracking_id,
            source_url=source_url,
            is_restated=is_restated,
        )
    finally:
        owned_session.close()



@service_operation("ingestion.service.ingest_ohlc_csv")
def ingest_ohlc_csv(
    session: Session,
    path: Union[str, Path],
    *,
    source_label: str = "CSV_OHLC",
    principal: AuthenticatedPrincipal | None = None,
) -> OhlcIngestionResult:
    """Facade: CSV parsing in market.adapter; persistence in market.ingestion."""
    from src.ingestion.market.ingestion import ingest_ohlc_csv as _market_ingest

    result = _market_ingest(session, path, source_label=source_label, principal=principal)
    return OhlcIngestionResult(
        ingestion_id=result.ingestion_id,
        records_found=result.records_found,
        records_inserted=result.records_inserted,
        records_updated=result.records_updated,
        records_failed=result.records_failed,
        status=result.status,
        records_duplicated=result.records_duplicated,
        records_invalid=result.records_invalid,
    )


@service_operation("ingestion.service.ingest_fx_rates")
def ingest_fx_rates(
    session: Session,
    rates: Sequence[FxRateInput],
    *,
    source_label: str = "FX",
    _prevalidation_errors: Sequence[str] = (),
    _records_found: Optional[int] = None,
    _parser_duplicate_count: int = 0,
    _feed_profile_version_id: int | None = None,
    principal: AuthenticatedPrincipal | None = None,
) -> FxIngestionResult:
    """Validate and persist a whole FX batch atomically; never overwrite."""
    items = list(rates)
    found = len(items) if _records_found is None else _records_found
    run_id, can_continue = create_started_run(
        session, "FX", found,
        feed_profile_version_id=_feed_profile_version_id,
        principal=principal,
    )
    if not can_continue:
        return FxIngestionResult(run_id, found, 0, 0, found, "FAILED", 0, 0)

    invalid: list[str] = []
    duplicate_count = _parser_duplicate_count
    prepared: list[FXRate] = []
    seen: dict[tuple, Decimal] = {}
    try:
        run = session.get(IngestionRun, run_id)
        if run is None:
            raise IngestionAuditError("started FX audit row is missing")
        if _prevalidation_errors or not items:
            if not items and not _prevalidation_errors:
                invalid.append("EMPTY_BATCH")
            for idx, message in enumerate(_prevalidation_errors, 1):
                if "conflicting duplicate" in message:
                    code = "IN_BATCH_CONFLICT"
                elif "invalid Jalali date" in message:
                    code = "INVALID_JALALI_DATE"
                elif "invalid sell rate" in message:
                    code = "INVALID_RATE"
                elif "no row containing" in message:
                    code = "FX_HEADER_NOT_FOUND"
                else:
                    code = "FX_SOURCE_ROW_INVALID"
                invalid.append(f"ROW_{idx}_{code}")
            session.rollback()
            finish_failed_run(session, run_id, records_found=found,
                              duplicate_count=duplicate_count, invalid_count=len(invalid), codes=invalid)
            return FxIngestionResult(run_id, found, 0, 0, found, "FAILED", duplicate_count, len(invalid))
        for idx, item in enumerate(items, 1):
            code = None
            if not isinstance(item.rate_type, str) or item.rate_type not in VALID_FX_RATE_TYPES:
                code = "INVALID_RATE_TYPE"
            try:
                rate = Decimal(item.rate) if item.rate is not None else None
            except Exception:
                rate = None
            if code is None and (rate is None or not rate.is_finite() or rate <= 0):
                code = "INVALID_RATE"
            if code is None and rate is not None:
                scale = max(0, -rate.as_tuple().exponent)
                integer_digits = max(0, len(rate.as_tuple().digits) - scale)
                if scale > 4 or integer_digits > 14:
                    code = "RATE_PRECISION_OUT_OF_RANGE"
            has_any_jalali = any(v is not None for v in (item.jalali_year, item.jalali_month, item.jalali_day))
            has_full_jalali = all(v is not None for v in (item.jalali_year, item.jalali_month, item.jalali_day))
            if code is None:
                if has_any_jalali and not has_full_jalali:
                    code = "INCOMPLETE_JALALI_IDENTITY"
                elif has_full_jalali:
                    parts = (item.jalali_year, item.jalali_month, item.jalali_day)
                    if any(type(v) is not int for v in parts) or not is_valid_jalali_components(*parts):
                        code = "INVALID_JALALI_DATE"
                    elif item.rate_date is not None:
                        code = "AMBIGUOUS_DATE_IDENTITY"
                elif type(item.rate_date) is not date:
                    code = "MISSING_OR_INVALID_DATE_IDENTITY"
            c_from = item.currency_from.strip().upper() if isinstance(item.currency_from, str) else ""
            c_to = item.currency_to.strip().upper() if isinstance(item.currency_to, str) else ""
            src = item.source if item.source is not None else source_label
            if code is None and (not c_from or not c_to or len(c_from) > 10 or len(c_to) > 10):
                code = "INVALID_CURRENCY_PAIR"
            if code is None and src is not None and (not isinstance(src, str) or len(src) > 100):
                code = "SOURCE_LABEL_TOO_LONG"
            if code is not None:
                invalid.append(f"ROW_{idx}_{code}")
                continue

            jy, jm, jd = (item.jalali_year, item.jalali_month, item.jalali_day) if has_full_jalali else (None, None, None)
            rdate = None if has_full_jalali else item.rate_date
            key = (jy, jm, jd, rdate, c_from, c_to, item.rate_type)
            if key in seen:
                if seen[key] == rate:
                    duplicate_count += 1
                else:
                    invalid.append(f"ROW_{idx}_IN_BATCH_CONFLICT")
                continue
            seen[key] = rate

            existing = find_fx_existing(session, rate_type=item.rate_type, c_from=c_from,
                c_to=c_to, rate_date=rdate, jy=jy, jm=jm, jd=jd)
            if existing is not None:
                if Decimal(existing.rate) == rate:
                    duplicate_count += 1
                else:
                    invalid.append(f"ROW_{idx}_EXISTING_KEY_CONFLICT")
                continue
            prepared.append(FXRate(rate_date=rdate, jalali_year=jy, jalali_month=jm,
                jalali_day=jd, currency_from=c_from, currency_to=c_to, rate=rate,
                rate_type=item.rate_type, source=src))

        if invalid:
            session.rollback()
            finish_failed_run(session, run_id, records_found=found,
                              duplicate_count=duplicate_count, invalid_count=len(invalid), codes=invalid)
            return FxIngestionResult(run_id, found, 0, 0, found, "FAILED", duplicate_count, len(invalid))

        session.add_all(prepared)
        finish_completed_run(run, records_found=found, records_inserted=len(prepared),
                             duplicate_count=duplicate_count)
        session.flush()
        session.commit()
        return FxIngestionResult(run_id, found, len(prepared), 0, 0, "COMPLETED", duplicate_count, 0)
    except IngestionAuditError:
        session.rollback()
        raise
    except Exception:
        session.rollback()
        finish_failed_run(session, run_id, records_found=found,
                          duplicate_count=duplicate_count, invalid_count=len(invalid),
                          codes=invalid + ["CANONICAL_TRANSACTION_FAILED"])
        return FxIngestionResult(run_id, found, 0, 0, found, "FAILED", duplicate_count, len(invalid))

@service_operation("ingestion.service.ingest_fx_xlsx")
def ingest_fx_xlsx(
    session: Session,
    path: Union[str, Path],
    *,
    rate_type: str,
    rates_in_toman: bool = False,
    source_label: Optional[str] = None,
) -> FxIngestionResult:
    """Facade: XLSX parsing in fx.adapter; persistence via ingest_fx_rates."""
    from src.ingestion.fx.adapter import parse_fx_xlsx

    label = source_label or f"XLSX_{rate_type}"
    if rates_in_toman and rate_type != "FREE_MARKET":
        raise ValueError("Toman conversion is only valid for FREE_MARKET")
    if rate_type not in {"FREE_MARKET", "EXCHANGE_CENTER"}:
        raise ValueError("rate_type must be FREE_MARKET or EXCHANGE_CENTER")
    try:
        parsed = parse_fx_xlsx(path, rate_type=rate_type, source_label=label)
    except Exception as exc:
        _logger.error(
            "fx_xlsx_parse_failed operation=ingestion.service.ingest_fx_xlsx "
            "failure_code=FX_WORKBOOK_READ_FAILED exception_type=%s",
            type(exc).__name__,
        )
        return ingest_fx_rates(session, [], source_label=label,
                               _prevalidation_errors=("FX_WORKBOOK_READ_FAILED",), _records_found=0)
    identical_duplicates = sum("identical duplicate" in e for e in parsed["errors"])
    hard_errors = tuple(e for e in parsed["errors"] if "identical duplicate" not in e)
    return ingest_fx_rates(session, parsed["inputs"], source_label=label,
                           _prevalidation_errors=hard_errors,
                           _records_found=parsed["records_found"],
                           _parser_duplicate_count=identical_duplicates)


def parse_jalali_components(s: str) -> Optional[Tuple[int, int, int]]:
    """Re-export for tests/callers that import from service."""
    return _parse_jalali_components(s)
