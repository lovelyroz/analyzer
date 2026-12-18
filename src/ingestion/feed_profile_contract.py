"""Strict V1 Feed Profile configuration contract and deterministic fingerprinting.

Persistence, lifecycle, approval, and server-side resolution live in the
Feed Profile catalog. This module deliberately contains only pure contract
validation so the same rules can be used by catalog writes and ingestion.
"""
from __future__ import annotations

import hashlib
import json
import re
from typing import Any, Mapping


class FeedProfileContractError(ValueError):
    """Raised when a V1 Feed Profile configuration is invalid."""

    def __init__(self, code: str):
        self.code = code
        super().__init__(code)


MARKET_CSV_COLUMNS = (
    "J-Date", "Open", "High", "Low", "Close",
    "Volume", "Value", "No", "Ticker", "Name",
)
MARKET_IGNORED_COLUMNS = ("Final", "Market")
MARKET_CSV_SOURCE_COLUMNS = (
    "J-Date", "Open", "High", "Low", "Close", "Final",
    "Volume", "Value", "No", "Ticker", "Name", "Market",
)
V1_FX_RATE_TYPES = frozenset({"FREE_MARKET", "EXCHANGE_CENTER"})
V1_FX_CURRENCY_FROM = "USD"
V1_FX_CURRENCY_TO = "IRR"
V1_FX_QUOTE_SIDE = "SELL"

_MARKET_KEYS = frozenset({
    "company_id", "ticker", "market_identity", "calendar",
    "source_identity", "input_columns", "ignored_columns",
})
_FX_KEYS = frozenset({
    "source_identity", "rate_type", "currency_from", "currency_to",
    "quote_side", "input_unit", "canonical_unit", "multiplier",
    "calendar",
})
_PROFILE_KEY_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._:-]{0,119}$")
_SHA256_RE = re.compile(r"^[0-9a-f]{64}$")


def _require_text(value: Any, code: str, *, maximum: int = 200) -> str:
    if not isinstance(value, str) or not value.strip() or len(value) > maximum:
        raise FeedProfileContractError(code)
    return value.strip()


def _reject_non_json_numbers(value: Any) -> None:
    """Reject floats (including NaN/Infinity) to avoid unstable config hashes."""
    if isinstance(value, float):
        raise FeedProfileContractError("FEED_PROFILE_FLOAT_NOT_ALLOWED")
    if isinstance(value, Mapping):
        for key, item in value.items():
            if not isinstance(key, str):
                raise FeedProfileContractError("FEED_PROFILE_CONFIG_KEY_INVALID")
            _reject_non_json_numbers(item)
    elif isinstance(value, (list, tuple)):
        for item in value:
            _reject_non_json_numbers(item)
    elif value is not None and not isinstance(value, (str, int, bool)):
        raise FeedProfileContractError("FEED_PROFILE_CONFIG_VALUE_INVALID")


def canonical_config_json(config: Mapping[str, Any]) -> str:
    """Serialize a validated config deterministically as UTF-8-compatible JSON."""
    if not isinstance(config, Mapping):
        raise FeedProfileContractError("FEED_PROFILE_CONFIG_INVALID")
    _reject_non_json_numbers(config)
    try:
        return json.dumps(
            dict(config), ensure_ascii=False, sort_keys=True,
            separators=(",", ":"), allow_nan=False,
        )
    except (TypeError, ValueError):
        raise FeedProfileContractError("FEED_PROFILE_CONFIG_INVALID") from None


def config_sha256(config: Mapping[str, Any]) -> str:
    return hashlib.sha256(canonical_config_json(config).encode("utf-8")).hexdigest()


def validate_profile_key(profile_key: str) -> str:
    value = _require_text(profile_key, "FEED_PROFILE_KEY_INVALID", maximum=120)
    if not _PROFILE_KEY_RE.fullmatch(value):
        raise FeedProfileContractError("FEED_PROFILE_KEY_INVALID")
    return value


def validate_market_config(config: Mapping[str, Any]) -> dict[str, Any]:
    """Validate the owner-approved single-company, single-market V1 contract."""
    if not isinstance(config, Mapping) or set(config) != _MARKET_KEYS:
        raise FeedProfileContractError("MARKET_PROFILE_CONFIG_KEYS_INVALID")
    _reject_non_json_numbers(config)
    company_id = config.get("company_id")
    if type(company_id) is not int or company_id <= 0:
        raise FeedProfileContractError("MARKET_PROFILE_COMPANY_INVALID")
    ticker = _require_text(config.get("ticker"), "MARKET_PROFILE_TICKER_INVALID", maximum=100)
    market_identity = _require_text(
        config.get("market_identity"), "MARKET_PROFILE_MARKET_IDENTITY_INVALID", maximum=80
    )
    source_identity = _require_text(
        config.get("source_identity"), "MARKET_PROFILE_SOURCE_IDENTITY_INVALID", maximum=120
    )
    if config.get("calendar") != "JALALI":
        raise FeedProfileContractError("MARKET_PROFILE_CALENDAR_UNSUPPORTED")
    input_columns = config.get("input_columns")
    ignored_columns = config.get("ignored_columns")
    if not isinstance(input_columns, (list, tuple)) or tuple(input_columns) != MARKET_CSV_COLUMNS:
        raise FeedProfileContractError("MARKET_PROFILE_INPUT_COLUMNS_MISMATCH")
    if not isinstance(ignored_columns, (list, tuple)) or tuple(ignored_columns) != MARKET_IGNORED_COLUMNS:
        raise FeedProfileContractError("MARKET_PROFILE_IGNORED_COLUMNS_MISMATCH")
    # Return a fresh normalized structure; caller-owned mutable objects are not retained.
    return {
        "calendar": "JALALI",
        "company_id": company_id,
        "ignored_columns": list(MARKET_IGNORED_COLUMNS),
        "input_columns": list(MARKET_CSV_COLUMNS),
        "market_identity": market_identity,
        "source_identity": source_identity,
        "ticker": ticker,
    }


def validate_fx_config(config: Mapping[str, Any]) -> dict[str, Any]:
    """Validate V1 USD/IRR sell profiles without narrowing generic FX persistence."""
    if not isinstance(config, Mapping) or set(config) != _FX_KEYS:
        raise FeedProfileContractError("FX_PROFILE_CONFIG_KEYS_INVALID")
    _reject_non_json_numbers(config)
    source_identity = _require_text(
        config.get("source_identity"), "FX_PROFILE_SOURCE_IDENTITY_INVALID", maximum=120
    )
    rate_type = config.get("rate_type")
    if not isinstance(rate_type, str) or rate_type not in V1_FX_RATE_TYPES:
        raise FeedProfileContractError("FX_PROFILE_RATE_TYPE_UNSUPPORTED")
    if config.get("currency_from") != V1_FX_CURRENCY_FROM or config.get("currency_to") != V1_FX_CURRENCY_TO:
        raise FeedProfileContractError("FX_PROFILE_CURRENCY_PAIR_UNSUPPORTED")
    if config.get("quote_side") != V1_FX_QUOTE_SIDE:
        raise FeedProfileContractError("FX_PROFILE_QUOTE_SIDE_UNSUPPORTED")
    if config.get("calendar") != "JALALI":
        raise FeedProfileContractError("FX_PROFILE_CALENDAR_UNSUPPORTED")

    expected = (
        ("TOMAN", "RIAL", 10)
        if rate_type == "FREE_MARKET"
        else ("RIAL", "RIAL", 1)
    )
    multiplier = config.get("multiplier")
    if type(multiplier) is not int:
        raise FeedProfileContractError("FX_PROFILE_UNIT_CONVERSION_MISMATCH")
    actual = (config.get("input_unit"), config.get("canonical_unit"), multiplier)
    if actual != expected:
        raise FeedProfileContractError("FX_PROFILE_UNIT_CONVERSION_MISMATCH")
    return {
        "calendar": "JALALI",
        "canonical_unit": expected[1],
        "currency_from": V1_FX_CURRENCY_FROM,
        "currency_to": V1_FX_CURRENCY_TO,
        "input_unit": expected[0],
        "multiplier": expected[2],
        "quote_side": V1_FX_QUOTE_SIDE,
        "rate_type": rate_type,
        "source_identity": source_identity,
    }


def validate_config_digest(config: Mapping[str, Any], expected_sha256: str) -> None:
    if not isinstance(expected_sha256, str) or not _SHA256_RE.fullmatch(expected_sha256):
        raise FeedProfileContractError("FEED_PROFILE_DIGEST_INVALID")
    if config_sha256(config) != expected_sha256:
        raise FeedProfileContractError("FEED_PROFILE_DIGEST_MISMATCH")
