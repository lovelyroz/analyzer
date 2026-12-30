"""Durable audit and atomic persistence for industry-wide market extraction.

The acquisition result is committed as an audit record before canonical market
persistence starts. Market rows, per-symbol progress, and the industry
watermark are then committed in one transaction. A duplicate rejects the
entire proposed industry batch; no upsert is performed.
"""
from __future__ import annotations

from datetime import datetime, timezone
import json
from decimal import Decimal
from typing import Iterable

from sqlalchemy import tuple_
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

import logging
from src.core.service_operation_logging import service_operation
from src.core.jalali import is_valid_jalali_components
from src.ingestion.market.acquisition import IndustryAcquisition
from src.models.entity import Company
from src.models.market import MarketDaily
from src.models.market_extraction import (
    MarketExtractionReviewItem,
    MarketExtractionRun,
    MarketExtractionSymbolResult,
    MarketIndustryExtractionState,
    MarketSymbolExtractionState,
)


_logger = logging.getLogger("analyzer.ingestion.market.persistence")


RESOLVED_STATUSES = {"RESOLVED", "UP_TO_DATE"}
SOURCE_LABEL = "TSETMC"
MAX_MARKET_VOLUME = 9_223_372_036_854_775_807
MAX_TRADE_COUNT = 2_147_483_647


def _now() -> datetime:
    return datetime.now(timezone.utc).replace(tzinfo=None)


def _parts(value: str) -> tuple[int, int, int]:
    parts = value.split("-")
    if len(parts) != 3:
        raise ValueError("INVALID_JALALI_DATE")
    result = tuple(int(part) for part in parts)
    if not is_valid_jalali_components(*result):
        raise ValueError("INVALID_JALALI_DATE")
    return result


def _last_price_date(symbol) -> tuple[int, int, int] | None:
    rows = getattr(getattr(symbol, "provider_result", None), "rows", ()) or ()
    dates = [
        (row.jalali_year, row.jalali_month, row.jalali_day)
        for row in rows
    ]
    return max(dates) if dates else None


def _fits_numeric(value, *, max_integer_digits: int, scale: int) -> bool:
    if value is None:
        return False
    try:
        number = Decimal(str(value))
    except Exception:
        return False
    if not number.is_finite() or number < 0:
        return False
    normalized = number.normalize()
    exponent = normalized.as_tuple().exponent
    fractional_digits = max(0, -exponent)
    integer_digits = max(0, len(normalized.as_tuple().digits) + exponent)
    return fractional_digits <= scale and integer_digits <= max_integer_digits


def _valid_market_row(row) -> bool:
    if not _fits_numeric(row.close_price, max_integer_digits=16, scale=2):
        return False
    if not _fits_numeric(row.value, max_integer_digits=22, scale=2):
        return False
    for value in (row.open_price, row.high_price, row.low_price):
        if value is not None and not _fits_numeric(
            value, max_integer_digits=16, scale=2
        ):
            return False
    if type(row.volume) is not int or not 0 <= row.volume <= MAX_MARKET_VOLUME:
        return False
    if type(row.trade_count) is not int or not 0 <= row.trade_count <= MAX_TRADE_COUNT:
        return False
    if (row.high_price is not None and row.low_price is not None
            and row.high_price < row.low_price):
        return False
    return True

def _market_row_validation_detail(row) -> str | None:
    checks = (
        ("close_price", row.close_price, 16, 2),
        ("value", row.value, 22, 2),
        ("open_price", row.open_price, 16, 2),
        ("high_price", row.high_price, 16, 2),
        ("low_price", row.low_price, 16, 2),
    )

    for field, value, digits, scale in checks:
        if value is None and field in {"close_price", "value"}:
            return f"{field}=NULL"

        if value is not None and not _fits_numeric(
            value,
            max_integer_digits=digits,
            scale=scale,
        ):
            return (
                f"{field}=INVALID"
                f";value={str(value)[:80]}"
                f";max_integer_digits={digits}"
                f";scale={scale}"
            )

    for field, value, maximum in (
        ("volume", row.volume, MAX_MARKET_VOLUME),
        ("trade_count", row.trade_count, MAX_TRADE_COUNT),
    ):
        if type(value) is not int or not 0 <= value <= maximum:
            return f"{field}=INVALID;value={str(value)[:80]};max={maximum}"

    if (
        row.high_price is not None
        and row.low_price is not None
        and row.high_price < row.low_price
    ):
        return "high_price_less_than_low_price"

    return None


def _review_reason(symbol) -> str:
    detail = (symbol.detail or symbol.status or "UNRESOLVED").strip()
    return detail[:500] or "UNRESOLVED"


def _record_extraction_audit(session: Session, outcome: IndustryAcquisition) -> int:
    start = _parts(outcome.start_date)
    end = _parts(outcome.end_date)
    run = MarketExtractionRun(
        industry_id=outcome.industry_id,
        start_year=start[0], start_month=start[1], start_day=start[2],
        end_year=end[0], end_month=end[1], end_day=end[2],
        extraction_status=outcome.extraction_status,
        persistence_status="NOT_ATTEMPTED",
        symbols_expected=outcome.symbols_expected,
        symbols_resolved=outcome.symbols_resolved,
        rows_downloaded=sum(
            len(getattr(item.provider_result, "rows", ()) or ())
            for item in outcome.symbols
        ),
        error_detail=(outcome.detail or None),
    )
    session.add(run)
    session.flush()

    for item in outcome.symbols:
        symbol_start = _parts(item.start_date)
        symbol_end = _parts(item.end_date)
        last_price = _last_price_date(item)
        session.add(MarketExtractionSymbolResult(
            run_id=run.run_id,
            industry_id=outcome.industry_id,
            company_id=item.company_id,
            ticker=item.ticker,
            start_year=symbol_start[0], start_month=symbol_start[1], start_day=symbol_start[2],
            end_year=symbol_end[0], end_month=symbol_end[1], end_day=symbol_end[2],
            classification=item.status,
            rows_downloaded=len(getattr(item.provider_result, "rows", ()) or ()),
            zero_trade_observations_json=json.dumps(
                [list(day) for day in (getattr(item.provider_result, "zero_trade_observations", ()) or ())],
                separators=(",", ":"),
            ),
            last_price_year=last_price[0] if last_price else None,
            last_price_month=last_price[1] if last_price else None,
            last_price_day=last_price[2] if last_price else None,
            persistence_status="NOT_ATTEMPTED",
            detail=(item.detail or getattr(item.provider_result, "detail", None)),
        ))
        if item.status in RESOLVED_STATUSES:
            # Preserve the review history, but close matching open work once
            # this exact interval has subsequently become fully resolved.
            prior_reviews = session.query(MarketExtractionReviewItem).filter_by(
                industry_id=outcome.industry_id,
                company_id=item.company_id,
                start_year=symbol_start[0], start_month=symbol_start[1], start_day=symbol_start[2],
                end_year=symbol_end[0], end_month=symbol_end[1], end_day=symbol_end[2],
                status="OPEN",
            ).all()
            for prior in prior_reviews:
                prior.status = "RESOLVED"
                prior.resolved_at = _now()
                prior.resolved_by = "SYSTEM_AUTOMATED_EXTRACTION"
                prior.resolution_note = "The requested interval was subsequently resolved by a valid provider response."
        else:
            existing = session.query(MarketExtractionReviewItem).filter_by(
                industry_id=outcome.industry_id,
                company_id=item.company_id,
                start_year=symbol_start[0], start_month=symbol_start[1], start_day=symbol_start[2],
                end_year=symbol_end[0], end_month=symbol_end[1], end_day=symbol_end[2],
                status="OPEN",
            ).order_by(MarketExtractionReviewItem.review_id.desc()).first()
            if existing is None:
                session.add(MarketExtractionReviewItem(
                    industry_id=outcome.industry_id, company_id=item.company_id,
                    start_year=symbol_start[0], start_month=symbol_start[1], start_day=symbol_start[2],
                    end_year=symbol_end[0], end_month=symbol_end[1], end_day=symbol_end[2],
                    classification=item.status, reason=_review_reason(item),
                    status="OPEN",
                ))
            else:
                existing.classification = item.status
                existing.reason = _review_reason(item)
                existing.last_seen_at = _now()
    session.commit()
    return run.run_id


@service_operation("ingestion.market.persist_industry_acquisition")
def persist_industry_acquisition(session: Session, outcome: IndustryAcquisition) -> dict:
    """Audit extraction, then atomically persist all resolved symbols.

    The caller must provide a dedicated Session with no unrelated pending
    writes: this function owns commits and rollbacks for both phases.
    """
    if session.new or session.dirty or session.deleted:
        raise ValueError("DEDICATED_CLEAN_SESSION_REQUIRED")

    run_id = _record_extraction_audit(session, outcome)
    result_rows = session.query(MarketExtractionSymbolResult).filter_by(run_id=run_id).all()
    result_by_company = {row.company_id: row for row in result_rows}

    # Validate the complete candidate set before adding any canonical row.
    candidates: list[tuple[object, object, tuple[int, int, int]]] = []
    batch_keys: set[tuple[int, int, int, int]] = set()
    duplicate_count = 0
    invalid_detail: str | None = None

    for symbol in outcome.symbols:
        if symbol.status not in RESOLVED_STATUSES:
            continue
        provider_rows = getattr(symbol.provider_result, "rows", ()) or ()
        for row in provider_rows:
            date_key = (row.jalali_year, row.jalali_month, row.jalali_day)
            if not is_valid_jalali_components(*date_key):
                invalid_detail = "INVALID_PROVIDER_JALALI_DATE"
                break
            validation_detail = _market_row_validation_detail(row)

            if validation_detail:
                invalid_detail = (
                    f"INVALID_PROVIDER_MARKET_VALUE:"
                    f"ticker={symbol.ticker}:"
                    f"date={row.jalali_year:04}-{row.jalali_month:02}-{row.jalali_day:02}:"
                    f"{validation_detail}"
                )

                audit_row = result_by_company.get(symbol.company_id)
                if audit_row:
                    audit_row.detail = invalid_detail

                break
                        
            key = (symbol.company_id, *date_key)
            if key in batch_keys:
                duplicate_count += 1
            batch_keys.add(key)
            candidates.append((symbol, row, date_key))
        if invalid_detail:
            break

    if duplicate_count:
        invalid_detail = "DUPLICATE_KEY_WITHIN_INDUSTRY_BATCH"

    if invalid_detail is None and candidates:
        company_ids = {item[0].company_id for item in candidates}
        companies = {
            company.company_id: company
            for company in session.query(Company).filter(Company.company_id.in_(company_ids)).all()
        }
        for symbol, row, _date_key in candidates:
            company = companies.get(symbol.company_id)
            if company is None or company.industry_id != outcome.industry_id:
                invalid_detail = "COMPANY_INDUSTRY_IDENTITY_MISMATCH"
                break
            if row.ticker != symbol.ticker:
                invalid_detail = "PROVIDER_TICKER_IDENTITY_MISMATCH"
                break

    if invalid_detail is None and candidates:
        keys = [(symbol.company_id, *date_key) for symbol, _row, date_key in candidates]
        existing = session.query(MarketDaily.company_id, MarketDaily.jalali_year,
                                 MarketDaily.jalali_month, MarketDaily.jalali_day).filter(
            tuple_(MarketDaily.company_id, MarketDaily.jalali_year,
                   MarketDaily.jalali_month, MarketDaily.jalali_day).in_(keys)
        ).all()
        if existing:
            duplicate_count = len(existing)
            invalid_detail = "EXISTING_MARKET_DAILY_DUPLICATE"

    # Mark extraction audit and persist a rejected status without touching prices.
    if invalid_detail:
        for record in result_rows:
            if record.classification not in RESOLVED_STATUSES:
                record.persistence_status = "BLOCKED_EXTRACTION"
            else:
                record.persistence_status = (
                    "REJECTED_DUPLICATE" if "DUPLICATE" in invalid_detail else "REJECTED_INVALID"
                )
        run = session.get(MarketExtractionRun, run_id)
        run.persistence_status = (
            "REJECTED_DUPLICATE" if "DUPLICATE" in invalid_detail else "REJECTED_INVALID"
        )
        run.rows_duplicated = duplicate_count
        run.industry_watermark_advanced = False
        run.error_detail = invalid_detail
        run.finished_at = _now()
        session.commit()
        return {
            "run_id": run_id, "extraction_status": outcome.extraction_status,
            "persistence_status": run.persistence_status, "rows_inserted": 0,
            "rows_duplicated": duplicate_count, "industry_watermark_advanced": False,
            "detail": invalid_detail,
        }

    try:
        inserted = [
            MarketDaily(
                company_id=symbol.company_id, trade_date=None,
                jalali_year=row.jalali_year, jalali_month=row.jalali_month,
                jalali_day=row.jalali_day,
                open_price=row.open_price, high_price=row.high_price,
                low_price=row.low_price, close_price=row.close_price,
                adjusted_close=None, volume=row.volume, value=row.value,
                trade_count=row.trade_count, source_jalali_date=row.source_jalali_date,
                source_ticker=symbol.ticker, source_name=row.source_name,
                source=SOURCE_LABEL,
            )
            for symbol, row, _date_key in candidates
        ]
        session.add_all(inserted)

        # Only symbols whose entire requested interval was resolved may advance.
        for symbol in outcome.symbols:
            if symbol.status not in RESOLVED_STATUSES:
                continue
            resolved = _parts(symbol.end_date)
            last_price = _last_price_date(symbol)
            state = session.get(MarketSymbolExtractionState, symbol.company_id)
            if state is None:
                state = MarketSymbolExtractionState(
                    company_id=symbol.company_id, industry_id=outcome.industry_id,
                    last_outcome=symbol.status,
                )
                session.add(state)
            state.industry_id = outcome.industry_id
            current_resolved = (
                (state.resolved_year, state.resolved_month, state.resolved_day)
                if state.resolved_year is not None else None
            )
            if current_resolved is None or current_resolved < resolved:
                state.resolved_year, state.resolved_month, state.resolved_day = resolved
            state.last_outcome = symbol.status
            if last_price:
                current_price = (
                    (state.last_price_year, state.last_price_month, state.last_price_day)
                    if state.last_price_year is not None else None
                )
                if current_price is None or current_price < last_price:
                    state.last_price_year, state.last_price_month, state.last_price_day = last_price

            audit_row = result_by_company.get(symbol.company_id)
            if audit_row:
                audit_row.persistence_status = "COMPLETED"

        for symbol in outcome.symbols:
            if symbol.status not in RESOLVED_STATUSES:
                audit_row = result_by_company.get(symbol.company_id)
                if audit_row:
                    audit_row.persistence_status = "BLOCKED_EXTRACTION"

        # Watermark advances only when every expected symbol has been resolved
        # and persisted; partial successes keep their per-symbol progress only.
        all_resolved = (
            bool(outcome.symbols)
            and len(outcome.symbols) == outcome.symbols_expected
            and all(item.status in RESOLVED_STATUSES for item in outcome.symbols)
        )
        watermark_advanced = False
        if all_resolved:
            end = _parts(outcome.end_date)
            state = session.get(MarketIndustryExtractionState, outcome.industry_id)
            if state is None:
                state = MarketIndustryExtractionState(industry_id=outcome.industry_id)
                session.add(state)
            current = (
                (state.watermark_year, state.watermark_month, state.watermark_day)
                if state.watermark_year is not None else None
            )
            if current is None or current < end:
                state.watermark_year, state.watermark_month, state.watermark_day = end
                watermark_advanced = True

        run = session.get(MarketExtractionRun, run_id)
        run.persistence_status = "COMPLETED" if all_resolved else (
            "PARTIAL" if candidates or outcome.symbols_resolved else "NO_ROWS"
        )
        run.rows_inserted = len(inserted)
        run.industry_watermark_advanced = watermark_advanced
        run.finished_at = _now()
        session.flush()
        session.commit()
        return {
            "run_id": run_id, "extraction_status": outcome.extraction_status,
            "persistence_status": run.persistence_status, "rows_inserted": len(inserted),
            "rows_duplicated": 0, "industry_watermark_advanced": watermark_advanced,
            "detail": None,
        }
    except IntegrityError as exc:
        _logger.error(
            "market_persistence_integrity_failed operation=market.persistence.persist_industry_acquisition "
            "failure_code=INTEGRITY_CONSTRAINT_FAILED exception_type=%s",
            type(exc).__name__,
        )
        session.rollback()
        # The independent extraction audit survives. Only a genuine unique-key
        # conflict is classified as a duplicate; CHECK/FK failures are errors.
        error_text = str(getattr(exc, "orig", exc)).lower()
        is_duplicate = (
            "unique constraint" in error_text
            or "duplicate key" in error_text
        )
        status = "REJECTED_DUPLICATE" if is_duplicate else "FAILED"
        detail = (
            "UNIQUE_CONSTRAINT_CONFLICT_DURING_PERSISTENCE"
            if is_duplicate else "INTEGRITY_CONSTRAINT_FAILED_DURING_PERSISTENCE"
        )
        run = session.get(MarketExtractionRun, run_id)
        if run is not None:
            run.persistence_status = status
            run.error_detail = detail
            run.industry_watermark_advanced = False
            run.finished_at = _now()
            run.rows_duplicated = max(1, duplicate_count) if is_duplicate else 0
            for record in session.query(MarketExtractionSymbolResult).filter_by(run_id=run_id):
                if record.classification in RESOLVED_STATUSES:
                    record.persistence_status = status
            session.commit()
        return {
            "run_id": run_id, "extraction_status": outcome.extraction_status,
            "persistence_status": status, "rows_inserted": 0,
            "rows_duplicated": max(1, duplicate_count) if is_duplicate else 0,
            "industry_watermark_advanced": False,
            "detail": detail,
        }
    except Exception as exc:
        _logger.error(
            "market_persistence_failed operation=market.persistence.persist_industry_acquisition "
            "failure_code=PERSISTENCE_FAILED exception_type=%s",
            type(exc).__name__,
        )
        session.rollback()
        run = session.get(MarketExtractionRun, run_id)
        if run is not None:
            run.persistence_status = "FAILED"
            run.error_detail = f"PERSISTENCE_FAILED:{type(exc).__name__}"
            run.industry_watermark_advanced = False
            run.finished_at = _now()
            for record in session.query(MarketExtractionSymbolResult).filter_by(run_id=run_id):
                if record.classification in RESOLVED_STATUSES:
                    record.persistence_status = "FAILED"
            session.commit()
        return {
            "run_id": run_id, "extraction_status": outcome.extraction_status,
            "persistence_status": "FAILED", "rows_inserted": 0,
            "rows_duplicated": 0, "industry_watermark_advanced": False,
            "detail": f"PERSISTENCE_FAILED:{type(exc).__name__}",
        }
