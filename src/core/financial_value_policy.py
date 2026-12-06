"""Versioned normalization policy for canonical BANK financial values."""

MONETARY_VALUE_TYPE = "CURRENCY_IRR"
NON_MONETARY_VALUE_TYPES = frozenset({
    "PER_SHARE_IRR", "PERCENTAGE", "SHARES", "SHARE_COUNT", "COUNT", "TRADE_COUNT",
})

MONETARY_MILLION_RIAL_POLICY = "BANK_MONETARY_MILLION_RIAL_TO_RIAL_V1"
NON_MONETARY_POLICY = "BANK_NON_MONETARY_NO_SCALE_V1"


def conversion_policy_for_value_type(value_type: str) -> str:
    if value_type == MONETARY_VALUE_TYPE:
        return MONETARY_MILLION_RIAL_POLICY
    if value_type in NON_MONETARY_VALUE_TYPES:
        return NON_MONETARY_POLICY
    raise ValueError("METRIC_VALUE_TYPE_UNSUPPORTED")
