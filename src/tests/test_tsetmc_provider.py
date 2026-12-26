from decimal import Decimal

import jdatetime

from src.ingestion.market.tsetmc_provider import fetch_tsetmc_symbol_history


class FakeResponse:
    def __init__(self, payload):
        self.payload = payload

    def raise_for_status(self):
        return None

    def json(self):
        return self.payload


def gregorian_digits(year, month, day):
    value = jdatetime.date(year, month, day).togregorian()
    return f"{value.year:04}{value.month:02}{value.day:02}"


def test_strict_provider_preserves_zero_trade_dates_and_ignores_final_market():
    calls = []

    def http_get(url, **kwargs):
        calls.append((url, kwargs))
        if "GetInstrumentSearch" in url:
            return FakeResponse({"instrumentSearch": [{
                "lVal18AFC": "سامان", "insCode": "123456", "lastDate": "20261220",
            }]})
        return FakeResponse({"closingPriceDaily": [
            {
                "dEven": gregorian_digits(1405, 1, 5),
                "priceMax": 1300, "priceMin": 1190, "pClosing": 1270,
                "pDrCotVal": 1250, "priceFirst": 1200, "priceYesterday": 1180,
                "qTotCap": 12500000, "qTotTran5J": 10000, "zTotTran": 42,
            },
            {
                "dEven": gregorian_digits(1405, 1, 6),
                "priceMax": 0, "priceMin": 0, "pClosing": 0,
                "pDrCotVal": 0, "priceFirst": 0, "priceYesterday": 1250,
                "qTotCap": 0, "qTotTran5J": 0, "zTotTran": 0,
            },
        ]})

    result = fetch_tsetmc_symbol_history(
        "سامان", "1405-01-01", "1405-01-10", http_get=http_get,
    )

    assert result.status == "SUCCESS"
    assert len(result.rows) == 1
    assert result.rows[0].close_price == Decimal("1250")
    assert result.rows[0].adjusted_close is None
    assert result.confirmed_no_trade_dates == [(1405, 1, 6)]
    assert len(calls) == 2
    assert all(call[0].startswith("https://") for call in calls)
    assert all(call[1]["timeout"] == 15.0 for call in calls)


def test_strict_provider_surfaces_transport_failure():
    def failed(*args, **kwargs):
        raise TimeoutError()

    result = fetch_tsetmc_symbol_history(
        "سامان", "1405-01-01", "1405-01-10", http_get=failed,
    )
    assert result.status == "PROVIDER_ERROR"
    assert result.detail == "TSETMC_REQUEST_FAILED:TimeoutError"


def test_strict_provider_rejects_multiple_exact_instrument_ids():
    def http_get(url, **kwargs):
        return FakeResponse({"instrumentSearch": [
            {"lVal18AFC": "سامان", "insCode": "123", "lastDate": "20261220"},
            {"lVal18AFC": "سامان", "insCode": "456", "lastDate": "20261220"},
        ]})

    result = fetch_tsetmc_symbol_history(
        "سامان", "1405-01-01", "1405-01-10", http_get=http_get,
    )
    assert result.status == "AMBIGUOUS_SYMBOL"
    assert result.detail == "MULTIPLE_EXACT_INSTRUMENT_IDS"
