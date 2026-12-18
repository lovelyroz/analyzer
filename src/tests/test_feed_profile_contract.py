import pytest

from src.ingestion.feed_profile_contract import (
    FeedProfileContractError,
    canonical_config_json,
    config_sha256,
    validate_config_digest,
    validate_fx_config,
    validate_market_config,
    validate_profile_key,
)


def market_config():
    return {
        "company_id": 17,
        "ticker": "سامان",
        "market_identity": "IRX",
        "calendar": "JALALI",
        "source_identity": "SAMPLE_MARKET_CSV",
        "input_columns": [
            "J-Date", "Open", "High", "Low", "Close",
            "Volume", "Value", "No", "Ticker", "Name",
        ],
        "ignored_columns": ["Final", "Market"],
    }


def fx_config(rate_type="FREE_MARKET"):
    return {
        "source_identity": "SAMPLE_FX_XLSX",
        "rate_type": rate_type,
        "currency_from": "USD",
        "currency_to": "IRR",
        "quote_side": "SELL",
        "input_unit": "TOMAN" if rate_type == "FREE_MARKET" else "RIAL",
        "canonical_unit": "RIAL",
        "multiplier": 10 if rate_type == "FREE_MARKET" else 1,
        "calendar": "JALALI",
    }


def test_canonical_json_and_digest_are_order_independent():
    left = {"ticker": "سامان", "company_id": 17}
    right = {"company_id": 17, "ticker": "سامان"}
    assert canonical_config_json(left) == canonical_config_json(right)
    assert config_sha256(left) == config_sha256(right)


def test_digest_changes_when_behavioral_config_changes():
    original = market_config()
    changed = dict(original, market_identity="TSE")
    assert config_sha256(original) != config_sha256(changed)


def test_canonical_config_rejects_float_and_non_json_values():
    with pytest.raises(FeedProfileContractError, match="FLOAT_NOT_ALLOWED"):
        canonical_config_json({"multiplier": 10.0})
    with pytest.raises(FeedProfileContractError, match="CONFIG_VALUE_INVALID"):
        canonical_config_json({"value": object()})


def test_profile_key_is_bounded_and_opaque():
    assert validate_profile_key("market.saman.v1") == "market.saman.v1"
    with pytest.raises(FeedProfileContractError, match="KEY_INVALID"):
        validate_profile_key("bad key")


def test_market_contract_requires_exact_columns_and_single_company_identity():
    normalized = validate_market_config(market_config())
    assert normalized["company_id"] == 17
    assert normalized["input_columns"][-2:] == ["Ticker", "Name"]
    assert normalized["ignored_columns"] == ["Final", "Market"]

    bad = dict(market_config(), input_columns=market_config()["input_columns"][:-1])
    with pytest.raises(FeedProfileContractError, match="INPUT_COLUMNS_MISMATCH"):
        validate_market_config(bad)

    bad = dict(market_config(), unexpected=True)
    with pytest.raises(FeedProfileContractError, match="CONFIG_KEYS_INVALID"):
        validate_market_config(bad)


@pytest.mark.parametrize(
    ("rate_type", "input_unit", "multiplier"),
    [("FREE_MARKET", "TOMAN", 10), ("EXCHANGE_CENTER", "RIAL", 1)],
)
def test_fx_v1_contract_has_exact_usd_irr_sell_conversion(rate_type, input_unit, multiplier):
    config = fx_config(rate_type)
    assert config["input_unit"] == input_unit
    assert config["multiplier"] == multiplier
    assert validate_fx_config(config)["rate_type"] == rate_type


def test_fx_v1_rejects_generic_rate_types_without_narrowing_core_contract():
    bad = fx_config()
    bad["rate_type"] = "OPERATIONAL"
    with pytest.raises(FeedProfileContractError, match="RATE_TYPE_UNSUPPORTED"):
        validate_fx_config(bad)


def test_fx_v1_rejects_wrong_side_pair_and_conversion():
    for key, value, code in (
        ("quote_side", "BUY", "QUOTE_SIDE_UNSUPPORTED"),
        ("currency_to", "USD", "CURRENCY_PAIR_UNSUPPORTED"),
        ("multiplier", 1, "UNIT_CONVERSION_MISMATCH"),
        ("multiplier", True, "UNIT_CONVERSION_MISMATCH"),
    ):
        bad = fx_config()
        bad[key] = value
        with pytest.raises(FeedProfileContractError, match=code):
            validate_fx_config(bad)


def test_digest_verification_rejects_mismatch_and_malformed_hash():
    config = market_config()
    validate_config_digest(config, config_sha256(config))
    with pytest.raises(FeedProfileContractError, match="DIGEST_MISMATCH"):
        validate_config_digest(config, "0" * 64)
    with pytest.raises(FeedProfileContractError, match="DIGEST_INVALID"):
        validate_config_digest(config, "not-a-hash")
