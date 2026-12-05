"""Strict locale-aware Decimal parsing for financial source tokens.

Approved contract (Task 014A, DB-ING-001):

* Digits: ASCII, Persian (U+06F0-U+06F9) and Arabic-Indic (U+0660-U+0669).
* Sign: one leading ASCII ``+`` or ``-``, or exactly one balanced pair of
  ASCII parentheses enclosing the whole token (accounting negative). No sign
  may appear inside parentheses; nested or unbalanced parentheses are invalid.
* Decimals: one ASCII dot (U+002E) or Arabic decimal separator (U+066B).
* Grouping: one symbol only (ASCII comma, Arabic thousands separator U+066C,
  or Arabic comma U+060C) in groups of exactly three digits, before the
  decimal separator. Mixed grouping symbols and ambiguous layouts are
  rejected.
* Whitespace: only the explicit edge-trim allowlist (U+0020, U+0009, U+00A0,
  U+202F) may surround a token. Any internal whitespace or invisible/format
  character is rejected; the raw ``source_token`` is always preserved
  verbatim, untrimmed.
* ``source_kind`` is validated before any blank detection, so an unknown kind
  is always ``INVALID_SOURCE_KIND`` rather than ``BLANK``.
* Real zero stays a real zero (``NUMERIC_ZERO`` for native numeric sources,
  ``TEXT_ZERO`` for text sources) and is never converted into a
  ``ZERO_FALLBACK``; that requires an explicit approved rule elsewhere.
* No rounding is performed and no binary float is ever accepted.
"""
from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal, InvalidOperation


_DIGITS = str.maketrans(
    "۰۱۲۳۴۵۶۷۸۹٠١٢٣٤٥٦٧٨٩", "01234567890123456789"
)
_GROUPS = {",", "٬", "،"}
_DECIMALS = {".", "٫"}
_EDGE_TRIM = frozenset(" \t\u00a0\u202f")
_SOURCE_KINDS = frozenset({"TEXT", "NUMERIC"})
_ASCII_DIGITS = frozenset("0123456789")


@dataclass(frozen=True, slots=True)
class FinancialNumber:
    value: Decimal | None
    source_token: str | None
    value_kind: str
    diagnostic_code: str | None = None


def _trim_edges(text: str) -> str:
    """Trim only the approved edge characters; never ``str.strip()``."""
    start, end = 0, len(text)
    while start < end and text[start] in _EDGE_TRIM:
        start += 1
    while end > start and text[end - 1] in _EDGE_TRIM:
        end -= 1
    return text[start:end]


def parse_financial_number(raw: object, *, source_kind: str = "TEXT") -> FinancialNumber:
    """Parse one source token without float arithmetic or implicit rounding."""
    if source_kind not in _SOURCE_KINDS:
        token = None if raw is None else str(raw)
        return FinancialNumber(None, token, "INVALID", "INVALID_SOURCE_KIND")
    if raw is None:
        return FinancialNumber(None, None, "BLANK")
    if isinstance(raw, bool):
        return FinancialNumber(None, str(raw), "INVALID", "INVALID_NUMERIC_TOKEN")
    if isinstance(raw, float):
        return FinancialNumber(None, str(raw), "INVALID", "BINARY_FLOAT_UNSUPPORTED")
    if not isinstance(raw, (str, int, Decimal)):
        return FinancialNumber(None, str(raw), "INVALID", "INVALID_NUMERIC_TOKEN")
    token = str(raw)
    text = _trim_edges(token)
    if not text:
        return FinancialNumber(None, token, "BLANK")

    normalized = text.translate(_DIGITS)
    negative = False
    if normalized.startswith("(") or normalized.endswith(")"):
        if not (normalized.startswith("(") and normalized.endswith(")")):
            return FinancialNumber(None, token, "INVALID", "INVALID_NUMERIC_TOKEN")
        negative = True
        normalized = normalized[1:-1]
        if normalized.startswith(("+", "-")):
            return FinancialNumber(None, token, "INVALID", "INVALID_NUMERIC_TOKEN")
    elif normalized[:1] in {"+", "-"}:
        negative = normalized[0] == "-"
        normalized = normalized[1:]
    if not normalized:
        return FinancialNumber(None, token, "INVALID", "INVALID_NUMERIC_TOKEN")
    if any(char not in _ASCII_DIGITS and char not in _GROUPS and char not in _DECIMALS
           for char in normalized):
        return FinancialNumber(None, token, "INVALID", "INVALID_NUMERIC_TOKEN")

    decimals = [char for char in normalized if char in _DECIMALS]
    if len(decimals) > 1:
        return FinancialNumber(None, token, "AMBIGUOUS", "AMBIGUOUS_SEPARATOR")
    decimal_separator = decimals[0] if decimals else None
    if decimal_separator:
        whole, fraction = normalized.split(decimal_separator, 1)
        if not fraction or any(char in _GROUPS or char in _DECIMALS for char in fraction):
            return FinancialNumber(None, token, "INVALID", "INVALID_NUMERIC_TOKEN")
        if not fraction.isdigit():
            return FinancialNumber(None, token, "INVALID", "INVALID_NUMERIC_TOKEN")
    else:
        whole, fraction = normalized, ""

    used_groups = {char for char in whole if char in _GROUPS}
    if len(used_groups) > 1:
        return FinancialNumber(None, token, "AMBIGUOUS", "AMBIGUOUS_SEPARATOR")
    if used_groups:
        separator = next(iter(used_groups))
        groups = whole.split(separator)
        if (not groups[0].isdigit() or not 1 <= len(groups[0]) <= 3
                or any(not group.isdigit() or len(group) != 3 for group in groups[1:])):
            return FinancialNumber(None, token, "AMBIGUOUS", "AMBIGUOUS_SEPARATOR")
        whole_digits = "".join(groups)
    else:
        if not whole.isdigit():
            return FinancialNumber(None, token, "INVALID", "INVALID_NUMERIC_TOKEN")
        whole_digits = whole
    canonical = whole_digits + ("." + fraction if decimal_separator else "")
    try:
        value = Decimal(canonical)
    except InvalidOperation:
        return FinancialNumber(None, token, "INVALID", "INVALID_NUMERIC_TOKEN")
    if negative:
        value = -value
    if not value.is_finite():
        return FinancialNumber(None, token, "INVALID", "INVALID_NUMERIC_TOKEN")
    if value == 0:
        # A real zero is never a ZERO_FALLBACK and never keeps a negative sign.
        value = value.copy_abs()
        kind = "NUMERIC_ZERO" if source_kind == "NUMERIC" else "TEXT_ZERO"
    elif value < 0:
        kind = "NEGATIVE"
    else:
        kind = "NUMBER"
    return FinancialNumber(value, token, kind)
