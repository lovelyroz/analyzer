"""OHLC format adapters (CSV today; XLSX can be added without touching core)."""

from __future__ import annotations

import csv
from dataclasses import dataclass, field
from decimal import Decimal
from pathlib import Path
from typing import List, Optional, Union

from src.ingestion.common.parsing import (
    normalize_header,
    parse_jalali_components,
    to_decimal,
)


@dataclass(frozen=True)
class OhlcRow:
    ticker: str
    jalali_year: int
    jalali_month: int
    jalali_day: int
    open_price: Optional[Decimal]
    high_price: Optional[Decimal]
    low_price: Optional[Decimal]
    close_price: Optional[Decimal]
    adjusted_close: Optional[Decimal]
    volume: Optional[int]
    value: Optional[Decimal]
    trade_count: Optional[int]
    line_no: int
    source_name: Optional[str] = None
    source_jalali_date: Optional[str] = None
    source_final: Optional[str] = None
    source_market: Optional[str] = None


@dataclass
class OhlcCsvParseResult:
    """Adapter output: DTOs + parse diagnostics (no DB)."""

    rows: List[OhlcRow] = field(default_factory=list)
    records_found: int = 0
    errors: List[str] = field(default_factory=list)
    source_columns: tuple[str, ...] = ()


def load_ohlc_csv_rows(path: Union[str, Path]) -> OhlcCsvParseResult:
    """Parse Iranian-market OHLC CSV into OhlcRow DTOs (no DB access)."""
    path = Path(path)
    result = OhlcCsvParseResult()

    with path.open(encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        if not reader.fieldnames:
            return result

        result.source_columns = tuple(reader.fieldnames)
        # Persist every owner-approved source field except Final and Market.
        header_map = {
            "jdate": "jdate", "ticker": "ticker", "name": "source_name",
            "open": "open", "high": "high", "low": "low", "close": "close",
            "volume": "volume", "no": "trade_count", "value": "value",
        }
        colmap = {}
        mapped_headers = {}
        for h in reader.fieldnames:
            key = normalize_header(h)
            if key in header_map:
                canonical = header_map[key]
                if canonical in mapped_headers:
                    raise ValueError(f"CSV has duplicate approved column {canonical!r}: {mapped_headers[canonical]!r}, {h!r}")
                mapped_headers[canonical] = h
                colmap[canonical] = h

        required = ("jdate", "ticker", "close", "volume", "trade_count", "value")
        missing = [name for name in required if name not in colmap]
        if missing:
            raise ValueError(f"CSV missing approved required columns: {missing}")

        raw_rows = list(reader)
        result.records_found = len(raw_rows)
        seen = {}

        for line_no, row in enumerate(raw_rows, start=2):
            if None in row:
                result.errors.append(f"line {line_no}: row has more fields than the header")
                continue
            if any(row.get(h) is None for h in reader.fieldnames):
                result.errors.append(f"line {line_no}: row has fewer fields than the header")
                continue
            jdate_raw = (row.get(colmap["jdate"]) or "").strip()
            ticker = (row.get(colmap["ticker"]) or "").strip()
            if not jdate_raw or not ticker:
                result.errors.append(f"line {line_no}: missing date or ticker")
                continue

            components = parse_jalali_components(jdate_raw)
            if components is None:
                result.errors.append(f"line {line_no}: invalid Jalali date {jdate_raw!r}")
                continue

            jy, jm, jd = components
            close_p = to_decimal(row.get(colmap["close"]))
            open_p = to_decimal(row.get(colmap["open"])) if "open" in colmap else None
            high_p = to_decimal(row.get(colmap["high"])) if "high" in colmap else None
            low_p = to_decimal(row.get(colmap["low"])) if "low" in colmap else None
            volume_n = to_decimal(row.get(colmap["volume"]))
            value = to_decimal(row.get(colmap["value"]))
            count_n = to_decimal(row.get(colmap["trade_count"]))
            optional_prices = (
                ("Open", open_p, row.get(colmap["open"]) if "open" in colmap else ""),
                ("High", high_p, row.get(colmap["high"]) if "high" in colmap else ""),
                ("Low", low_p, row.get(colmap["low"]) if "low" in colmap else ""),
            )
            optional_invalid = any(raw.strip() and (value is None or not value.is_finite())
                                   for _name, value, raw in optional_prices)
            if (optional_invalid or close_p is None or not close_p.is_finite()
                    or volume_n is None or not volume_n.is_finite() or volume_n != volume_n.to_integral_value()
                    or value is None or not value.is_finite()
                    or count_n is None or not count_n.is_finite() or count_n != count_n.to_integral_value()):
                result.errors.append(f"line {line_no}: invalid Close, Volume, No, or Value")
                continue
            volume, trade_count = int(volume_n), int(count_n)
            key = (ticker, jy, jm, jd)
            if key in seen:
                result.errors.append(
                    f"line {line_no}: duplicate economic key for {ticker} {jdate_raw}; "
                    f"prior line {seen[key]}"
                )
                continue
            seen[key] = line_no

            result.rows.append(
                OhlcRow(
                    ticker=ticker,
                    jalali_year=jy,
                    jalali_month=jm,
                    jalali_day=jd,
                    open_price=open_p,
                    high_price=high_p,
                    low_price=low_p,
                    close_price=close_p,
                    adjusted_close=None,
                    volume=volume,
                    value=value,
                    trade_count=trade_count,
                    line_no=line_no,
                    source_name=(row.get(colmap["source_name"]) or "").strip() or None
                    if "source_name" in colmap else None,
                    source_jalali_date=jdate_raw,
                )
            )

    return result
