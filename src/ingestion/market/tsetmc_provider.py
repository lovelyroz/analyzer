"""Strict TSETMC transport adapter.

Uses the same public TSETMC endpoints consumed by finpy_tse, but keeps request
failures visible, applies finite timeouts, and preserves No == 0 rows so an
explicit no-trade response is not discarded by the library's DataFrame filter.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date
from decimal import Decimal
from typing import Callable
from urllib.parse import quote

from src.ingestion.market.adapter import OhlcRow
from src.ingestion.common.parsing import parse_jalali_components


@dataclass
class StrictSymbolResult:
    ticker: str
    status: str
    rows: list[OhlcRow] = field(default_factory=list)
    zero_trade_observations: list[tuple[int, int, int]] = field(default_factory=list)
    detail: str | None = None


def _normalize_symbol(value: object) -> str:
    return str(value or "").replace("\u200c", "").replace("ي", "ی").replace("ك", "ک").strip()


def _to_int(value: object) -> int | None:
    if isinstance(value, bool) or value is None:
        return None
    try:
        number = Decimal(str(value).strip().replace(",", ""))
    except Exception:
        return None
    if not number.is_finite() or number != number.to_integral_value() or number < 0:
        return None
    return int(number)


def _to_decimal(value: object) -> Decimal | None:
    if isinstance(value, bool) or value is None:
        return None
    try:
        number = Decimal(str(value).strip().replace(",", ""))
    except Exception:
        return None
    return number if number.is_finite() else None


def _jalali_from_tsetmc_date(raw: object) -> tuple[int, int, int] | None:
    from jdatetime import date as jdate

    digits = str(raw or "").strip()
    if len(digits) != 8 or not digits.isdigit():
        return None
    try:
        gregorian = date(int(digits[:4]), int(digits[4:6]), int(digits[6:8]))
        converted = jdate.fromgregorian(date=gregorian)
        return parse_jalali_components(f"{converted.year:04}-{converted.month:02}-{converted.day:02}")
    except Exception:
        return None


def fetch_tsetmc_symbol_history(
    ticker: str,
    start_date: str,
    end_date: str,
    *,
    http_get: Callable | None = None,
    timeout_seconds: float = 15.0,
) -> StrictSymbolResult:
    """Fetch exact symbol history, preserving explicit zero-trade records."""
    start = parse_jalali_components(start_date)
    end = parse_jalali_components(end_date)
    if start is None or end is None or start > end:
        return StrictSymbolResult(ticker, "INVALID_REQUEST", detail="INVALID_JALALI_RANGE")
    if not ticker or timeout_seconds <= 0:
        return StrictSymbolResult(ticker, "INVALID_REQUEST", detail="INVALID_TICKER_OR_TIMEOUT")

    if http_get is None:
        try:
            import requests
            http_get = requests.get
        except Exception as exc:
            return StrictSymbolResult(ticker, "PROVIDER_ERROR",
                                      detail=f"HTTP_CLIENT_UNAVAILABLE:{type(exc).__name__}")

    headers = {"User-Agent": "Mozilla/5.0 AnalyzerMarketData/1.0"}
    try:
        search_url = "https://cdn.tsetmc.com/api/Instrument/GetInstrumentSearch/" + quote(ticker, safe="")
        search_response = http_get(search_url, headers=headers, timeout=timeout_seconds)
        search_response.raise_for_status()
        search_payload = search_response.json()
        instruments = search_payload.get("instrumentSearch") if isinstance(search_payload, dict) else None
        if not isinstance(instruments, list):
            return StrictSymbolResult(ticker, "INVALID_RESPONSE", detail="INSTRUMENT_SEARCH_SCHEMA_INVALID")

        matches = [
            item for item in instruments
            if isinstance(item, dict) and _normalize_symbol(item.get("lVal18AFC")) == _normalize_symbol(ticker)
        ]
        if not matches:
            return StrictSymbolResult(ticker, "INVALID_RESPONSE", detail="EXACT_TICKER_NOT_FOUND")
        dated = []
        for item in matches:
            web_id = str(item.get("insCode", "")).strip()
            active_date = _to_int(item.get("lastDate"))
            if web_id.isdigit() and active_date is not None:
                dated.append((active_date, web_id, item))
        if not dated:
            return StrictSymbolResult(ticker, "INVALID_RESPONSE", detail="INSTRUMENT_ID_INVALID")
        newest = max(item[0] for item in dated)
        current = [item for item in dated if item[0] == newest]
        if len({item[1] for item in current}) != 1:
            return StrictSymbolResult(ticker, "AMBIGUOUS_SYMBOL", detail="MULTIPLE_EXACT_INSTRUMENT_IDS")
        web_id = current[0][1]

        history_url = f"https://cdn.tsetmc.com/api/ClosingPrice/GetClosingPriceDailyList/{web_id}/0"
        history_response = http_get(history_url, headers=headers, timeout=timeout_seconds)
        history_response.raise_for_status()
        history_payload = history_response.json()
        daily = history_payload.get("closingPriceDaily") if isinstance(history_payload, dict) else None
        if not isinstance(daily, list):
            return StrictSymbolResult(ticker, "INVALID_RESPONSE", detail="CLOSING_PRICE_SCHEMA_INVALID")
        if not daily:
            return StrictSymbolResult(ticker, "AMBIGUOUS_EMPTY", detail="EMPTY_RESPONSE_REQUIRES_REVIEW")

        rows: list[OhlcRow] = []
        zero_trade: list[tuple[int, int, int]] = []
        seen: set[tuple[int, int, int]] = set()
        for row_number, raw in enumerate(daily, 1):
            if not isinstance(raw, dict):
                return StrictSymbolResult(ticker, "INVALID_RESPONSE",
                                          detail=f"INVALID_DAILY_ROW:{row_number}")
            components = _jalali_from_tsetmc_date(raw.get("dEven"))
            if components is None:
                return StrictSymbolResult(ticker, "INVALID_RESPONSE",
                                          detail=f"INVALID_PROVIDER_DATE:{row_number}")
            if components < start or components > end:
                continue
            if components in seen:
                return StrictSymbolResult(ticker, "INVALID_RESPONSE",
                                          detail=f"DUPLICATE_PROVIDER_DATE:{row_number}")
            seen.add(components)

            trades = _to_int(raw.get("zTotTran"))
            if trades is None:
                return StrictSymbolResult(ticker, "INVALID_RESPONSE",
                                          detail=f"INVALID_TRADE_COUNT:{row_number}")
            if trades == 0:
                zero_trade.append(components)
                continue

            close = _to_decimal(raw.get("pDrCotVal"))
            volume = _to_int(raw.get("qTotTran5J"))
            value = _to_decimal(raw.get("qTotCap"))
            open_price = _to_decimal(raw.get("priceFirst"))
            high = _to_decimal(raw.get("priceMax"))
            low = _to_decimal(raw.get("priceMin"))
            if any(value is None for value in (close, volume, value, open_price, high, low)):
                return StrictSymbolResult(ticker, "INVALID_RESPONSE",
                                          detail=f"INVALID_MARKET_VALUE:{row_number}")
            rows.append(OhlcRow(
                ticker=ticker, jalali_year=components[0], jalali_month=components[1],
                jalali_day=components[2], open_price=open_price, high_price=high,
                low_price=low, close_price=close, adjusted_close=None, volume=volume,
                value=value, trade_count=trades, line_no=row_number,
                source_name=None,
                source_jalali_date=f"{components[0]:04}-{components[1]:02}-{components[2]:02}",
            ))

        if not rows and not zero_trade:
            return StrictSymbolResult(ticker, "AMBIGUOUS_EMPTY", detail="NO_ROWS_IN_REQUESTED_RANGE")
        return StrictSymbolResult(ticker, "SUCCESS", rows, zero_trade)
    except Exception as exc:
        return StrictSymbolResult(ticker, "PROVIDER_ERROR",
                                  detail=f"TSETMC_REQUEST_FAILED:{type(exc).__name__}")
