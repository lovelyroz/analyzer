"""Compatibility adapter for the owner-approved stock_price_history.py workflow."""
from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal
from typing import Callable

from src.ingestion.common.parsing import normalize_header, parse_jalali_components, to_decimal
from src.ingestion.market.adapter import OhlcRow


@dataclass
class ProviderSymbolResult:
    ticker: str
    status: str
    rows: list[OhlcRow] = field(default_factory=list)
    records_found: int = 0
    zero_trade_observations: list[tuple[int, int, int]] = field(default_factory=list)
    detail: str | None = None


def _decimal(raw: object) -> Decimal | None:
    # Match the DataFrame values produced by the approved finpy_tse script.
    # Decimal(str(...)) avoids importing binary floating-point artifacts.
    if raw is None or isinstance(raw, bool):
        return None
    return to_decimal(str(raw))


def _integer(raw: object) -> int | None:
    value = _decimal(raw)
    if value is None or not value.is_finite() or value != value.to_integral_value() or value < 0:
        return None
    return int(value)


def fetch_symbol_history(
    ticker: str, start_date: str, end_date: str, *,
    provider: Callable | None = None,
) -> ProviderSymbolResult:
    """Fetch one symbol and normalize only approved fields into OhlcRow DTOs."""
    if provider is None:
        try:
            import finpy_tse as fpy
            provider = fpy.Get_Price_History
        except Exception as exc:
            return ProviderSymbolResult(ticker, "PROVIDER_ERROR",
                                         detail=f"FINPY_TSE_UNAVAILABLE:{type(exc).__name__}")
    try:
        frame = provider(
            stock=ticker, start_date=start_date, end_date=end_date,
            ignore_date=False, adjust_price=False,
            show_weekday=False, double_date=False,
        )
    except Exception as exc:
        return ProviderSymbolResult(ticker, "PROVIDER_ERROR",
                                    detail=f"PROVIDER_REQUEST_FAILED:{type(exc).__name__}")

    if frame is None or isinstance(frame, bool) or not hasattr(frame, "columns") or not hasattr(frame, "iterrows"):
        return ProviderSymbolResult(ticker, "INVALID_RESPONSE", detail="PROVIDER_RETURNED_NON_DATAFRAME")
    try:
        if bool(getattr(frame, "empty", False)):
            return ProviderSymbolResult(ticker, "AMBIGUOUS_EMPTY", detail="EMPTY_RESPONSE_REQUIRES_REVIEW")

        columns = {}
        for original in frame.columns:
            key = normalize_header(str(original))
            if key in {"jdate", "ticker", "name", "open", "high", "low", "close", "final", "volume", "no", "value", "market"}:
                if key in columns:
                    raise ValueError(f"DUPLICATE_PROVIDER_COLUMN:{key}")
                columns[key] = original

        required = {"ticker", "close", "volume", "no", "value"}
        missing = sorted(required - set(columns))
        if missing:
            return ProviderSymbolResult(ticker, "INVALID_RESPONSE",
                                        detail="PROVIDER_COLUMNS_MISSING:" + ",".join(missing))

        output, seen = [], set()
        for line_no, (index_value, record) in enumerate(frame.iterrows(), start=1):
            raw_date = record[columns["jdate"]] if "jdate" in columns else index_value
            date_text = str(raw_date).strip()
            components = parse_jalali_components(date_text)
            row_ticker = str(record[columns["ticker"]]).strip()
            if components is None or row_ticker != ticker:
                return ProviderSymbolResult(ticker, "INVALID_RESPONSE",
                                            detail=f"INVALID_DATE_OR_TICKER_AT_ROW:{line_no}")
            if components in seen:
                return ProviderSymbolResult(ticker, "INVALID_RESPONSE",
                                            detail=f"DUPLICATE_PROVIDER_DATE:{date_text}")
            seen.add(components)

            close = _decimal(record[columns["close"]])
            volume = _integer(record[columns["volume"]])
            trade_count = _integer(record[columns["no"]])
            value = _decimal(record[columns["value"]])
            if (close is None or not close.is_finite() or volume is None or trade_count is None
                    or value is None or not value.is_finite()):
                return ProviderSymbolResult(ticker, "INVALID_RESPONSE",
                                            detail=f"INVALID_REQUIRED_VALUE_AT_ROW:{line_no}")

            optional = {}
            for name in ("open", "high", "low"):
                raw = record[columns[name]] if name in columns else None
                if raw is None or str(raw).strip() == "":
                    optional[name] = None
                else:
                    parsed = _decimal(raw)
                    if parsed is None or not parsed.is_finite():
                        return ProviderSymbolResult(ticker, "INVALID_RESPONSE",
                                                    detail=f"INVALID_{name.upper()}_AT_ROW:{line_no}")
                    optional[name] = parsed

            source_name = str(record[columns["name"]]).strip() if (
                "name" in columns and record[columns["name"]] is not None
            ) else None
            jy, jm, jd = components
            output.append(OhlcRow(
                ticker=ticker, jalali_year=jy, jalali_month=jm, jalali_day=jd,
                open_price=optional["open"], high_price=optional["high"], low_price=optional["low"],
                close_price=close, adjusted_close=None, volume=volume, value=value,
                trade_count=trade_count, line_no=line_no,
                source_name=source_name or None, source_jalali_date=date_text,
                source_final=(
                    str(record[columns["final"]]).strip()
                    if "final" in columns and str(record[columns["final"]]).strip().lower() not in {"", "nan", "none", "<na>"}
                    else None
                ),
                source_market=(
                    str(record[columns["market"]]).strip()
                    if "market" in columns and str(record[columns["market"]]).strip().lower() not in {"", "nan", "none", "<na>"}
                    else None
                ),
            ))
        if not output:
            return ProviderSymbolResult(ticker, "AMBIGUOUS_EMPTY", detail="EMPTY_RESPONSE_REQUIRES_REVIEW")
        return ProviderSymbolResult(ticker, "SUCCESS", rows=output, records_found=len(output))
    except Exception as exc:
        return ProviderSymbolResult(ticker, "INVALID_RESPONSE",
                                    detail=f"PROVIDER_RESPONSE_PARSE_FAILED:{type(exc).__name__}")
