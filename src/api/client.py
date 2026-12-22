from __future__ import annotations

from dataclasses import dataclass
from typing import Any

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
    """Small synchronous HTTP client for the Tkinter frontend."""

    def __init__(self, base_url: str, *, timeout: float = 30.0) -> None:
        self._http = httpx.Client(
            base_url=base_url.rstrip("/"),
            timeout=timeout,
            follow_redirects=False,
        )
        self._session_token: str | None = None

    def _request(self, method: str, path: str, **kwargs: Any) -> dict[str, Any]:
        headers = dict(kwargs.pop("headers", {}))
        if self._session_token:
            headers["Authorization"] = f"Bearer {self._session_token}"
        response = self._http.request(method, path, headers=headers, **kwargs)
        try:
            payload = response.json()
        except ValueError:
            payload = {}
        if not response.is_success:
            detail = payload.get("detail", "API_REQUEST_FAILED")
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

    def close(self) -> None:
        self._http.close()
