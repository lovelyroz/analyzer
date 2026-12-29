"""Read-only industry-wide market acquisition planning and execution.

This layer downloads/classifies symbol histories but deliberately does not
write MarketDaily or extraction-state tables. Persistence and watermark
advancement are separate, explicit transaction steps.
"""
from __future__ import annotations

from dataclasses import dataclass
import logging
from datetime import date, datetime, timedelta
from zoneinfo import ZoneInfo
from typing import Callable

import jdatetime
from sqlalchemy.orm import Session

from src.ingestion.market.tsetmc_provider import (
    StrictSymbolResult,
    fetch_tsetmc_symbol_history,
)
from src.core.service_operation_logging import service_operation
from src.models.entity import Company, Industry
from src.models.market_extraction import (
    MarketIndustryExtractionState,
    MarketSymbolExtractionState,
)

_logger = logging.getLogger("analyzer.ingestion.market.acquisition")


def _format_jalali(value: jdatetime.date) -> str:
    return f"{value.year:04}-{value.month:02}-{value.day:02}"


def _next_jalali(year: int, month: int, day: int) -> jdatetime.date:
    return jdatetime.date(year, month, day) + timedelta(days=1)


def _jalali_from_gregorian(value: date) -> jdatetime.date:
    return jdatetime.date.fromgregorian(date=value)


@dataclass(frozen=True)
class SymbolAcquisition:
    company_id: int
    ticker: str
    start_date: str
    end_date: str
    status: str
    provider_result: StrictSymbolResult | None
    detail: str | None = None


@dataclass(frozen=True)
class IndustryAcquisition:
    industry_id: int
    start_date: str
    end_date: str
    symbols_expected: int
    symbols_resolved: int
    extraction_status: str
    persistence_status: str
    symbols: tuple[SymbolAcquisition, ...]
    detail: str | None = None


def extraction_end_date(*, today: date | None = None) -> str:
    """Return Tehran-calendar today minus two Gregorian calendar days."""
    current = today or datetime.now(ZoneInfo("Asia/Tehran")).date()
    return _format_jalali(_jalali_from_gregorian(current - timedelta(days=2)))


@service_operation("ingestion.market.acquire_industry")
def acquire_industry(
    session: Session,
    industry_id: int,
    *,
    initial_start_date: str,
    provider: Callable[..., StrictSymbolResult] = fetch_tsetmc_symbol_history,
    today: date | None = None,
) -> IndustryAcquisition:
    """Acquire every active company in one industry without persisting anything."""
    if session.new or session.dirty or session.deleted:
        raise ValueError("DEDICATED_CLEAN_SESSION_REQUIRED")
    initial = jdatetime.date.fromgregorian(date=_jalali_to_gregorian(initial_start_date))
    end_text = extraction_end_date(today=today)
    end = jdatetime.date.fromgregorian(date=_jalali_to_gregorian(end_text))

    industry = session.get(Industry, industry_id)
    if industry is None:
        raise ValueError("INDUSTRY_NOT_FOUND")

    industry_state = session.get(MarketIndustryExtractionState, industry_id)
    industry_start = (
        _next_jalali(industry_state.watermark_year, industry_state.watermark_month,
                     industry_state.watermark_day)
        if industry_state is not None and industry_state.watermark_year is not None
        else initial
    )
    companies = (
        session.query(Company)
        .filter(
            Company.industry_id == industry_id,
            Company.is_active.is_(True),
            Company.status == "ACTIVE",
        )
        .order_by(Company.company_id)
        .all()
    )

    symbol_states = {
        row.company_id: (
            row.resolved_year, row.resolved_month, row.resolved_day
        )
        for row in session.query(MarketSymbolExtractionState).filter(
            MarketSymbolExtractionState.company_id.in_(
                [company.company_id for company in companies]
            )
        ).all()
    } if companies else {}
    company_snapshots = [
        (company.company_id, company.ticker) for company in companies
    ]
    # End the read transaction before network I/O. Snapshot primitive values
    # first because rollback expires ORM instances in the default sessionmaker.
    session.rollback()

    results: list[SymbolAcquisition] = []
    for company_id, ticker in company_snapshots:
        symbol_progress = symbol_states.get(company_id)
        symbol_start = (
            _next_jalali(*symbol_progress)
            if symbol_progress is not None and symbol_progress[0] is not None
            else industry_start
        )
        start = max(industry_start, symbol_start)
        start_text = _format_jalali(start)
        if start > end:
            results.append(SymbolAcquisition(
                company_id=company_id, ticker=ticker,
                start_date=start_text, end_date=end_text,
                status="UP_TO_DATE", provider_result=None,
            ))
            continue

        try:
            fetched = provider(ticker, start_text, end_text)
        except Exception as exc:
            _logger.error(
                "market_acquisition_provider_failed operation=market.acquisition.acquire_industry "
                "failure_code=PROVIDER_CALL_RAISED exception_type=%s",
                type(exc).__name__,
            )
            fetched = StrictSymbolResult(
                ticker, "PROVIDER_ERROR",
                detail=f"PROVIDER_CALL_RAISED:{type(exc).__name__}",
            )
        if fetched.status != "SUCCESS":
            results.append(SymbolAcquisition(
                company_id=company_id, ticker=ticker,
                start_date=start_text, end_date=end_text,
                status=fetched.status, provider_result=fetched,
                detail=fetched.detail,
            ))
            continue

        # A valid provider response is authoritative for the requested
        # history interval. Do not infer exchange sessions or missing prices
        # from a calendar: dates without returned records remain absent.
        results.append(SymbolAcquisition(
            company_id=company_id, ticker=ticker,
            start_date=start_text, end_date=end_text,
            status="RESOLVED", provider_result=fetched,
        ))

    resolved = sum(item.status in {"RESOLVED", "UP_TO_DATE"} for item in results)
    all_resolved = bool(results) and resolved == len(results)
    if all_resolved:
        extraction_status = "COMPLETED"
    elif resolved:
        extraction_status = "PARTIAL"
    else:
        extraction_status = "FAILED"

    return IndustryAcquisition(
        industry_id=industry_id,
        start_date=_format_jalali(industry_start),
        end_date=end_text,
        symbols_expected=len(companies),
        symbols_resolved=resolved,
        extraction_status=extraction_status,
        persistence_status="NOT_ATTEMPTED",
        symbols=tuple(results),
    )


def _jalali_to_gregorian(value: str) -> date:
    parts = value.strip().replace("/", "-").split("-")
    if len(parts) != 3 or not all(part.isdigit() for part in parts):
        raise ValueError("INVALID_INITIAL_JALALI_DATE")
    try:
        return jdatetime.date(*(int(part) for part in parts)).togregorian()
    except Exception as exc:
        raise ValueError("INVALID_INITIAL_JALALI_DATE") from exc


@service_operation("ingestion.market.acquire_all_industries")
def acquire_all_industries(
    session: Session,
    *,
    initial_start_date: str,
    provider: Callable[..., StrictSymbolResult] = fetch_tsetmc_symbol_history,
    today: date | None = None,
) -> tuple[IndustryAcquisition, ...]:
    """Run each industry independently; one industry's failure does not stop others."""
    industry_ids = [
        row[0] for row in session.query(Industry.industry_id)
        .order_by(Industry.industry_id).all()
    ]
    outcomes: list[IndustryAcquisition] = []
    initial = jdatetime.date.fromgregorian(date=_jalali_to_gregorian(initial_start_date))
    initial_text = _format_jalali(initial)
    end_text = extraction_end_date(today=today)
    for industry_id in industry_ids:
        try:
            outcome = acquire_industry(
                session,
                industry_id,
                initial_start_date=initial_text,
                provider=provider,
                today=today,
            )
        except Exception as exc:
            _logger.error(
                "market_acquisition_industry_failed operation=market.acquisition.acquire_all_industries "
                "failure_code=INDUSTRY_ACQUISITION_FAILED exception_type=%s",
                type(exc).__name__,
            )
            outcomes.append(IndustryAcquisition(
                industry_id=industry_id,
                start_date=initial_text,
                end_date=end_text,
                symbols_expected=0,
                symbols_resolved=0,
                extraction_status="FAILED",
                persistence_status="NOT_ATTEMPTED",
                symbols=(),
                detail=f"INDUSTRY_ACQUISITION_FAILED:{type(exc).__name__}",
            ))
            continue
        outcomes.append(outcome)
    return tuple(outcomes)
