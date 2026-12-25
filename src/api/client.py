from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Mapping

import httpx


class ApiClientError(RuntimeError):
    def __init__(self, status_code: int, code: str) -> None:
        super().__init__(code)
        self.status_code = status_code
        self.code = code


@dataclass(frozen=True)
class ApiPrincipal:
    user_id: int
    username: str
    display_name: str
    role: str


class ApiClient:
    """Synchronous HTTP boundary used by the desktop frontend."""

    def __init__(self, base_url: str, *, timeout: float = 30.0) -> None:
        self._http = httpx.Client(
            base_url=base_url.rstrip("/"),
            timeout=timeout,
            follow_redirects=False,
            trust_env=False,
        )
        self._session_token: str | None = None

    def _request(self, method: str, path: str, **kwargs: Any) -> Any:
        headers = dict(kwargs.pop("headers", {}))
        if self._session_token:
            headers["Authorization"] = f"Bearer {self._session_token}"
        try:
            response = self._http.request(method, path, headers=headers, **kwargs)
        except httpx.HTTPError as exc:
            raise ApiClientError(0, "API_UNAVAILABLE") from exc
        try:
            payload = response.json()
        except ValueError:
            payload = {}
        if not response.is_success:
            detail = payload.get("detail", "API_REQUEST_FAILED") if isinstance(payload, dict) else "API_REQUEST_FAILED"
            raise ApiClientError(response.status_code, str(detail))
        return payload

    def login(self, username: str, password: str) -> ApiPrincipal:
        payload = self._request(
            "POST",
            "/api/v1/auth/login",
            json={"username": username, "password": password},
        )
        self._session_token = str(payload["session_token"])
        return ApiPrincipal(
            user_id=int(payload["user_id"]),
            username=str(payload["username"]),
            display_name=str(payload["display_name"]),
            role=str(payload["role"]),
        )

    def current_principal(self) -> ApiPrincipal:
        payload = self._request("GET", "/api/v1/auth/me")
        return ApiPrincipal(
            user_id=int(payload["user_id"]),
            username=str(payload["username"]),
            display_name=str(payload["display_name"]),
            role=str(payload["role"]),
        )

    def logout(self) -> None:
        try:
            self._request("POST", "/api/v1/auth/logout")
        finally:
            self._session_token = None

    def update_own_credentials(
        self, current_password: str, new_password: str,
        new_username: str | None = None,
    ) -> None:
        payload = {
            "current_password": current_password,
            "new_password": new_password,
        }
        if new_username and new_username.strip():
            payload["new_username"] = new_username.strip()
        self._request("PUT", "/api/v1/auth/me/credentials", json=payload)
        self._session_token = None

    def create_database_backup(self) -> dict[str, Any]:
        return self._request("POST", "/api/v1/system/backup")

    def list_industries(self) -> list[dict[str, Any]]:
        return self._request("GET", "/api/v1/industries")

    def list_companies(self) -> list[dict[str, Any]]:
        return self._request("GET", "/api/v1/companies")

    def list_inactive_companies(self) -> list[dict[str, Any]]:
        return self._request("GET", "/api/v1/companies/inactive")

    def deactivate_company(self, company_id: int) -> dict[str, Any]:
        return self._request(
            "POST", f"/api/v1/companies/{company_id}/deactivate"
        )

    def activate_company(self, company_id: int) -> dict[str, Any]:
        return self._request(
            "POST", f"/api/v1/companies/{company_id}/activate"
        )

    def create_company(self, payload: Mapping[str, Any]) -> dict[str, Any]:
        return self._request("POST", "/api/v1/companies", json=dict(payload))

    def update_company_profile(
        self, company_id: int, *, ticker: str, company_name: str
    ) -> dict[str, Any]:
        return self._request(
            "PUT",
            f"/api/v1/companies/{company_id}",
            json={"ticker": ticker, "company_name": company_name},
        )

    def preview_company_csv(self, source: str) -> dict[str, Any]:
        return self._request(
            "POST", "/api/v1/companies/csv/preview", json={"source": source}
        )

    def commit_company_csv(self, source: str, source_sha256: str) -> list[int]:
        payload = self._request(
            "POST",
            "/api/v1/companies/csv/commit",
            json={"source": source, "source_sha256": source_sha256},
        )
        return [int(company_id) for company_id in payload["company_ids"]]

    def get_fiscal_calendar(self, company_id: int) -> dict[str, Any]:
        return self._request("GET", f"/api/v1/companies/{company_id}/fiscal-calendar")

    def update_fiscal_calendar(
        self, company_id: int, fiscal_year_start_month: int
    ) -> dict[str, Any]:
        return self._request(
            "PUT",
            f"/api/v1/companies/{company_id}/fiscal-calendar",
            json={"fiscal_year_start_month": fiscal_year_start_month},
        )

    def list_users(self) -> list[dict[str, Any]]:
        return self._request("GET", "/api/v1/users")

    def create_user(self, payload: Mapping[str, Any]) -> dict[str, Any]:
        return self._request("POST", "/api/v1/users", json=dict(payload))

    def update_user(self, user_id: int, payload: Mapping[str, Any]) -> dict[str, Any]:
        return self._request("PUT", f"/api/v1/users/{user_id}", json=dict(payload))

    def deactivate_user(self, user_id: int) -> dict[str, Any]:
        return self._request("POST", f"/api/v1/users/{user_id}/deactivate")

    def list_share_history(self, company_id: int) -> list[dict[str, Any]]:
        return self._request(
            "GET", f"/api/v1/companies/{company_id}/share-history"
        )

    def create_share_observation(
        self, company_id: int, payload: Mapping[str, Any]
    ) -> dict[str, Any]:
        return self._request(
            "POST",
            f"/api/v1/companies/{company_id}/share-history",
            json=dict(payload),
        )

    def void_share_observation(
        self, company_id: int, observation_id: int, reason: str
    ) -> dict[str, Any]:
        return self._request(
            "POST",
            f"/api/v1/companies/{company_id}/share-history/{observation_id}/void",
            json={"reason": reason},
        )

    def set_software_use_start(
        self, company_id: int, start_jalali_date: tuple[int, int, int]
    ) -> dict[str, Any]:
        return self._request(
            "PUT",
            f"/api/v1/companies/{company_id}/software-use-start",
            json={"start_jalali_date": list(start_jalali_date)},
        )

    def get_software_use_start(self, company_id: int) -> dict[str, Any]:
        return self._request(
            "GET", f"/api/v1/companies/{company_id}/software-use-start"
        )

    def upload_market_csv(
        self, filename: str, content: bytes, *, profile_key: str, version_number: int
    ) -> dict[str, Any]:
        return self._request(
            "POST",
            "/api/v1/ingestion/market-csv",
            params={
                "filename": filename,
                "profile_key": profile_key,
                "version_number": version_number,
            },
            content=content,
        )

    def upload_fx_xlsx(
        self, filename: str, content: bytes, *, profile_key: str, version_number: int
    ) -> dict[str, Any]:
        return self._request(
            "POST",
            "/api/v1/ingestion/fx-xlsx",
            params={
                "filename": filename,
                "profile_key": profile_key,
                "version_number": version_number,
            },
            content=content,
        )

    def codal_options(self) -> dict[str, Any]:
        return self._request("GET", "/api/v1/ingestion/codal/options")

    def create_codal_draft(
        self, filename: str, content: bytes, *, company_id: int, report_type_id: str
    ) -> dict[str, Any]:
        return self._request(
            "POST",
            "/api/v1/ingestion/codal/drafts",
            params={
                "filename": filename,
                "company_id": company_id,
                "report_type_id": report_type_id,
            },
            content=content,
        )

    def codal_mapping_options(
        self,
        draft_id: str,
        *,
        metric_id: str | None = None,
        temporal_type: str = "DURATION",
        duration_basis: str = "YTD",
    ) -> dict[str, Any]:
        params: dict[str, Any] = {
            "temporal_type": temporal_type,
            "duration_basis": duration_basis,
        }
        if metric_id is not None:
            params["metric_id"] = metric_id
        return self._request(
            "GET", f"/api/v1/ingestion/codal/drafts/{draft_id}/mapping-options",
            params=params,
        )

    def validate_codal_draft(
        self, draft_id: str, *, metadata: Mapping[str, str],
        selections_by_coordinate: Mapping[str, Mapping[str, str]],
    ) -> dict[str, Any]:
        return self._request(
            "POST", f"/api/v1/ingestion/codal/drafts/{draft_id}/validate",
            json={
                "metadata": dict(metadata),
                "selections_by_coordinate": {
                    coordinate: dict(values)
                    for coordinate, values in selections_by_coordinate.items()
                },
            },
        )

    def commit_codal_draft(
        self, draft_id: str, *, metadata: Mapping[str, str],
        selections_by_coordinate: Mapping[str, Mapping[str, str]],
    ) -> dict[str, Any]:
        return self._request(
            "POST", f"/api/v1/ingestion/codal/drafts/{draft_id}/commit",
            json={
                "metadata": dict(metadata),
                "selections_by_coordinate": {
                    coordinate: dict(values)
                    for coordinate, values in selections_by_coordinate.items()
                },
            },
        )

    def close(self) -> None:
        self._http.close()
