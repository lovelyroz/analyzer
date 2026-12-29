from __future__ import annotations

import pytest

from src.api import client as api_client_module
from src.api.client import ApiClient, ApiClientError


class FakeResponse:
    def __init__(self, payload, status_code=200, *, content=b"", headers=None):
        self._payload = payload
        self.status_code = status_code
        self.is_success = 200 <= status_code < 300
        self.content = content
        self.headers = headers or {}

    def json(self):
        if isinstance(self._payload, BaseException):
            raise self._payload
        return self._payload


class FakeHttp:
    def __init__(self, **kwargs):
        self.calls = []
        self.responses = []
        self.closed = False

    def request(self, method, path, *, headers, **kwargs):
        self.calls.append((method, path, headers, kwargs))
        return self.responses.pop(0)

    def close(self):
        self.closed = True


@pytest.fixture
def fake_http(monkeypatch):
    instances = []

    def factory(**kwargs):
        instance = FakeHttp(**kwargs)
        instances.append(instance)
        return instance

    monkeypatch.setattr(api_client_module.httpx, "Client", factory)
    return instances


def test_api_client_authenticates_and_attaches_bearer_to_business_requests(fake_http):
    client = ApiClient("http://127.0.0.1:8765/")
    http = fake_http[0]
    http.responses.extend([
        FakeResponse({
            "user_id": 7,
            "username": "root.admin",
            "display_name": "Root Admin",
            "role": "ADMIN",
            "session_token": "opaque-token",
        }),
        FakeResponse([{"industry_id": 1, "industry_code": "BANK"}]),
        FakeResponse({"user_id": 7, "username": "root.admin"}),
    ])

    principal = client.login("root.admin", "long-password")
    industries = client.list_industries()
    user = client.create_user({
        "username": "market.op",
        "display_name": "Market Operator",
        "password": "another-long-password",
        "role": "MARKET_APPROVER",
    })

    assert principal.user_id == 7
    assert industries[0]["industry_code"] == "BANK"
    assert user["username"] == "root.admin"
    assert http.calls[0][1] == "/api/v1/auth/login"
    assert http.calls[1][2]["Authorization"] == "Bearer opaque-token"
    assert http.calls[2][1] == "/api/v1/users"
    assert http.calls[2][3]["json"]["username"] == "market.op"


def test_api_client_exposes_company_calendar_and_share_workflows(fake_http):
    client = ApiClient("http://127.0.0.1:8765")
    http = fake_http[0]
    http.responses.extend([
        FakeResponse([{"company_id": 3}]),
        FakeResponse({"company_id": 3, "fiscal_year_start_month": 1}),
        FakeResponse({"company_id": 3, "fiscal_year_start_month": 7}),
        FakeResponse([{"share_observation_id": 9}]),
        FakeResponse({"share_observation_id": 10}),
    ])

    assert client.list_companies()[0]["company_id"] == 3
    assert client.get_fiscal_calendar(3)["fiscal_year_start_month"] == 1
    assert client.update_fiscal_calendar(3, 7)["fiscal_year_start_month"] == 7
    assert client.list_share_history(3)[0]["share_observation_id"] == 9
    created = client.create_share_observation(3, {
        "shares_outstanding": 1200,
        "effective_jalali_date": [1404, 1, 1],
        "change_reason": "Correction",
    })

    assert created["share_observation_id"] == 10
    assert [call[1] for call in http.calls] == [
        "/api/v1/companies",
        "/api/v1/companies/3/fiscal-calendar",
        "/api/v1/companies/3/fiscal-calendar",
        "/api/v1/companies/3/share-history",
        "/api/v1/companies/3/share-history",
    ]
    assert http.calls[2][0] == "PUT"
    assert http.calls[2][3]["json"] == {"fiscal_year_start_month": 7}


def test_api_client_maps_http_errors_and_clears_session_on_logout_failure(fake_http):
    client = ApiClient("http://127.0.0.1:8765")
    http = fake_http[0]
    http.responses.extend([
        FakeResponse({
            "user_id": 7,
            "username": "root.admin",
            "display_name": "Root Admin",
            "role": "ADMIN",
            "session_token": "opaque-token",
        }),
        FakeResponse({"detail": "APPLICATION_SESSION_INVALID_OR_EXPIRED"}, 401),
    ])
    client.login("root.admin", "long-password")

    with pytest.raises(ApiClientError) as error:
        client.current_principal()
    assert error.value.status_code == 401
    assert error.value.code == "APPLICATION_SESSION_INVALID_OR_EXPIRED"

    http.responses.append(FakeResponse({"detail": "LOGOUT_FAILED"}, 503))
    with pytest.raises(ApiClientError):
        client.logout()

    http.responses.append(FakeResponse({"detail": "AUTHENTICATION_REQUIRED"}, 401))
    with pytest.raises(ApiClientError):
        client.current_principal()

    assert "Authorization" not in http.calls[-1][2]
    assert len(http.calls[-1][2]["X-Request-ID"]) == 32
    client.close()
    assert http.closed


def test_api_client_uploads_market_and_fx_bytes_through_http(fake_http):
    client = ApiClient("http://127.0.0.1:8765")
    http = fake_http[0]
    http.responses.extend([
        FakeResponse({"status": "COMPLETED"}),
        FakeResponse({"status": "COMPLETED"}),
    ])

    market = client.upload_market_csv(
        "all_companies_price_history.csv", b"date,ticker\n"
    )
    fx = client.upload_fx_xlsx(
        "fx.xlsx", b"xlsx bytes", profile_key="fx-v1", version_number=3
    )

    assert market["status"] == fx["status"] == "COMPLETED"
    assert http.calls[0][3]["content"] == b"date,ticker\n"
    assert http.calls[0][3]["params"] == {
        "filename": "all_companies_price_history.csv"
    }
    assert http.calls[1][3]["content"] == b"xlsx bytes"


def test_api_client_reports_status_when_error_response_is_not_json(fake_http):
    client = ApiClient("http://127.0.0.1:8765")
    fake_http[0].responses.append(FakeResponse(ValueError("not json"), 500))

    with pytest.raises(ApiClientError) as error:
        client.list_companies()

    assert error.value.status_code == 500
    assert error.value.code == "NON_JSON_ERROR_RESPONSE"
    assert str(error.value) == "HTTP 500: NON_JSON_ERROR_RESPONSE"

def test_api_client_downloads_industry_csv_without_json_decoding(fake_http):
    client = ApiClient("http://127.0.0.1:8765")
    http = fake_http[0]
    http.responses.append(FakeResponse(
        {},
        content=b"J-Date,Ticker,Close\\n",
        headers={"X-Extraction-Status": "COMPLETED", "X-Request-ID": "server-id"},
    ))

    content, headers = client.run_market_extraction(7, "1405-01-01")

    assert content == b"J-Date,Ticker,Close\\n"
    assert headers["X-Extraction-Status"] == "COMPLETED"
    assert http.calls[0][0] == "POST"
    assert http.calls[0][1] == "/api/v1/market-extraction/industries/7/csv"
    assert http.calls[0][3]["json"] == {"initial_start_date": "1405-01-01"}
    assert http.calls[0][3]["timeout"] == 1800.0
    assert len(http.calls[0][2]["X-Request-ID"]) == 32


def test_api_client_uploads_grouped_market_csv_archive(fake_http):
    client = ApiClient("http://127.0.0.1:8765")
    http = fake_http[0]
    http.responses.append(FakeResponse({"status": "COMPLETED"}))

    result = client.upload_market_csv_batch("market_price_history_batch.zip", b"zip bytes")

    assert result["status"] == "COMPLETED"
    assert http.calls[0][1] == "/api/v1/ingestion/market-csv-batch"
    assert http.calls[0][3]["params"] == {"filename": "market_price_history_batch.zip"}
    assert http.calls[0][3]["content"] == b"zip bytes"
    assert http.calls[0][3]["timeout"] == 1800.0
\n