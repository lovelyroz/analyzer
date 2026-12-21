"""FX observation validation before persistence."""

from __future__ import annotations

from datetime import date
from decimal import Decimal
from typing import List, Optional

from src.core.jalali import is_valid_jalali_components
from src.ingestion.common.validation import validate_fx_rate_type
from src.ingestion.service import FxRateInput


def validate_fx_input(item: FxRateInput) -> Optional[str]:
    """Return an error message unless the complete date identity is valid."""
    if not validate_fx_rate_type(item.rate_type):
        return f"invalid rate_type={item.rate_type!r}"
    try:
        rate_val = Decimal(item.rate)
    except Exception:
        return "rate not numeric"
    if not rate_val.is_finite() or rate_val <= 0:
        return "rate must be finite and positive"

    parts = (item.jalali_year, item.jalali_month, item.jalali_day)
    has_any_jalali = any(value is not None for value in parts)
    has_full_jalali = all(value is not None for value in parts)
    if has_any_jalali and not has_full_jalali:
        return "incomplete Jalali date identity"
    if has_full_jalali:
        if any(type(value) is not int for value in parts):
            return "invalid Jalali date component type"
        if not is_valid_jalali_components(*parts):
            return "invalid Jalali date"
        if item.rate_date is not None:
            return "ambiguous date identity"
        return None
    if type(item.rate_date) is not date:
        return "need valid Jalali components or Gregorian rate_date"
    return None


def validate_fx_inputs(items: List[FxRateInput]) -> List[str]:
    return [msg for item in items if (msg := validate_fx_input(item)) is not None]
