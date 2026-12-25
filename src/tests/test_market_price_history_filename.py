import pytest
from fastapi import HTTPException

from src.api.routes.ingestion import _validate_market_filename


@pytest.mark.parametrize(
    "filename",
    [
        "saman_price_history.csv",
        "all_companies_price_history.CSV",
        "portfolio_2026_price_history.csv",
    ],
)
def test_market_price_history_filename_is_accepted(filename):
    _validate_market_filename(filename)


@pytest.mark.parametrize(
    ("filename", "status_code", "detail"),
    [
        ("saman.csv", 422, "MARKET_PRICE_HISTORY_FILENAME_REQUIRED"),
        ("saman_price_history.xlsx", 415, "MARKET_CSV_REQUIRED"),
        ("price_history_saman.csv", 422, "MARKET_PRICE_HISTORY_FILENAME_REQUIRED"),
    ],
)
def test_market_filename_contract_rejects_other_names_and_formats(
    filename, status_code, detail
):
    with pytest.raises(HTTPException) as exc:
        _validate_market_filename(filename)
    assert exc.value.status_code == status_code
    assert exc.value.detail == detail
