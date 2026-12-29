from decimal import Decimal

from src.ingestion.market.provider_adapter import fetch_symbol_history


class FakeFrame:
    def __init__(self, rows, columns=None):
        self._rows = rows
        self.columns = columns or (list(rows[0][1].keys()) if rows else [])
        self.empty = not rows

    def iterrows(self):
        return iter(self._rows)


def sample_frame(ticker="سامان", date="1405-01-05"):
    row = {
        "Ticker": ticker, "Close": 1250, "Volume": 10000, "No": 42,
        "Value": 12500000, "Open": 1200, "High": 1300, "Low": 1190,
        "Name": "شرکت نمونه", "Final": 1240, "Market": "فرابورس",
    }
    return FakeFrame([(date, row)])


def test_provider_maps_only_approved_fields_and_ignores_final_market():
    calls = []

    def provider(**kwargs):
        calls.append(kwargs)
        return sample_frame()

    result = fetch_symbol_history("سامان", "1405-01-01", "1405-01-10", provider=provider)

    assert result.status == "SUCCESS"
    assert result.records_found == 1
    assert result.rows[0].close_price == Decimal("1250")
    assert result.rows[0].adjusted_close is None
    assert result.rows[0].source_name == "شرکت نمونه"
    assert result.rows[0].source_jalali_date == "1405-01-05"
    assert result.rows[0].source_final == "1240"
    assert result.rows[0].source_market == "فرابورس"
    assert calls[0] == {
        "stock": "سامان",
        "start_date": "1405-01-01",
        "end_date": "1405-01-10",
        "ignore_date": False,
        "adjust_price": False,
        "show_weekday": False,
        "double_date": False,
    }


def test_empty_provider_result_is_ambiguous_not_no_trade():
    result = fetch_symbol_history("سامان", "1405-01-01", "1405-01-10",
                                  provider=lambda **_: FakeFrame([]))
    assert result.status == "AMBIGUOUS_EMPTY"
    assert result.detail == "EMPTY_RESPONSE_REQUIRES_REVIEW"


def test_provider_exception_is_separate_from_empty_result():
    def broken(**_):
        raise TimeoutError("network timeout")

    result = fetch_symbol_history("سامان", "1405-01-01", "1405-01-10", provider=broken)
    assert result.status == "PROVIDER_ERROR"
    assert result.detail == "PROVIDER_REQUEST_FAILED:TimeoutError"


def test_invalid_schema_fails_closed():
    bad = FakeFrame([("1405-01-05", {"Ticker": "سامان", "Close": 10})])
    result = fetch_symbol_history("سامان", "1405-01-01", "1405-01-10",
                                  provider=lambda **_: bad)
    assert result.status == "INVALID_RESPONSE"
    assert result.detail.startswith("PROVIDER_COLUMNS_MISSING")


def test_duplicate_provider_dates_fail_closed():
    first = sample_frame()._rows[0]
    second = (first[0], dict(first[1], Close=1260))
    result = fetch_symbol_history("سامان", "1405-01-01", "1405-01-10",
                                  provider=lambda **_: FakeFrame([first, second]))
    assert result.status == "INVALID_RESPONSE"
    assert result.detail.startswith("DUPLICATE_PROVIDER_DATE")


def test_dataframe_float_scalars_are_normalized_without_binary_artifacts():
    index, row = sample_frame()._rows[0]
    bad = FakeFrame([(index, dict(row, Close=1250.0))])
    result = fetch_symbol_history("سامان", "1405-01-01", "1405-01-10",
                                  provider=lambda **_: bad)
    assert result.status == "SUCCESS"
    assert result.rows[0].close_price == Decimal("1250.0")


def test_csv_duplicate_diagnostics_are_not_counted_as_invalid_rows():
    from src.ingestion.market.ingestion import _safe_parse_codes

    invalid, codes, duplicates = _safe_parse_codes([
        "line 3: duplicate economic key for سامان 1405-01-05; prior line 2",
        "line 4: invalid Jalali date '1405-13-01'",
    ])
    assert duplicates == 1
    assert invalid == 1
    assert codes == ["ROW_1_IN_BATCH_DUPLICATE_KEY", "ROW_2_INVALID_JALALI_DATE"]



def test_default_provider_uses_exact_stock_price_history_finpy_entrypoint(monkeypatch):
    import sys
    from types import SimpleNamespace

    calls = []
    expected = sample_frame()

    def get_price_history(**kwargs):
        calls.append(kwargs)
        return expected

    monkeypatch.setitem(
        sys.modules,
        "finpy_tse",
        SimpleNamespace(Get_Price_History=get_price_history),
    )

    result = fetch_symbol_history("سامان", "1405-01-01", "1405-01-10")

    assert result.status == "SUCCESS"
    assert len(result.rows) == 1
    assert calls == [{
        "stock": "سامان",
        "start_date": "1405-01-01",
        "end_date": "1405-01-10",
        "ignore_date": False,
        "adjust_price": False,
        "show_weekday": False,
        "double_date": False,
    }]
