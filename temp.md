=== RUNNING APP PROCESSES ===


ProcessId       : 23744
ParentProcessId : 20612
CommandLine     : "D:\winprojects\analyzer\Scripts\python.exe" run_app.py

ProcessId       : 1532
ParentProcessId : 23744
CommandLine     : "C:\Users\Papa\AppData\Local\Programs\Python\Python312\python.exe" run_app.py

ProcessId       : 9296
ParentProcessId : 1532
CommandLine     : D:\winprojects\analyzer\Scripts\python.exe -m src.api.server --port 54918

ProcessId       : 11128
ParentProcessId : 9296
CommandLine     : "C:\Users\Papa\AppData\Local\Programs\Python\Python312\python.exe" -m src.api.server --port 54918




=== API CLIENT CONFIGURATION ===

  src\ui\application.py:4:Database lifecycle remains an explicit operational responsibility.
  src\ui\application.py:5:"""
> src\ui\application.py:6:from __future__ import annotations
  src\ui\application.py:7:
> src\ui\application.py:8:import os
> src\ui\application.py:9:import tkinter as tk
> src\ui\application.py:10:from tkinter import ttk, messagebox
  src\ui\application.py:11:
> src\ui\application.py:12:from src.api.client import ApiClient, ApiClientError, ApiPrincipal
> src\ui\application.py:13:from src.api.lifecycle import ApiStartupError, ManagedApiProcess
> src\ui\application.py:14:from src.ui.company_fiscal_calendar import register_company_fiscal_calendar_menu_action
> src\ui\application.py:15:from src.ui.company_registration import register_company_menu_action
> src\ui\application.py:16:from src.ui.company_management import CompanyManagementWindow
> src\ui\application.py:17:from src.ui.share_history import register_share_history_menu_action
> src\ui\application.py:18:from src.ui.report_import import register_report_import_menu_action
> src\ui\application.py:19:from src.ui.login import LoginDialog
> src\ui\application.py:20:from src.ui.account_settings import AccountSettingsDialog
> src\ui\application.py:21:from src.ui.user_management import register_user_management_menu_action
> src\ui\application.py:22:from src.ui.market_fx_import import register_market_fx_import_menu_action
  src\ui\application.py:23:
  src\ui\application.py:24:
  src\ui\application.py:27:
  src\ui\application.py:28:    def __init__(
> src\ui\application.py:29:        self, root: tk.Tk, principal: ApiPrincipal, api_client: ApiClient
  src\ui\application.py:30:    ) -> None:
  src\ui\application.py:31:        self.root = root
  src\ui\application.py:45:        menu_bar = tk.Menu(self.root)
  src\ui\application.py:46:
> src\ui\application.py:47:        reports_menu = tk.Menu(menu_bar, tearoff=False)
> src\ui\application.py:48:        register_report_import_menu_action(reports_menu, self.root, self.api_client)
> src\ui\application.py:49:        menu_bar.add_cascade(label="گزارش‌ها", menu=reports_menu)
  src\ui\application.py:50:
  src\ui\application.py:51:        if self.principal.role == "ADMIN":
  src\ui\application.py:67:                management_menu, self.root, self.principal, self.api_client
  src\ui\application.py:68:            )
> src\ui\application.py:69:            register_market_fx_import_menu_action(
  src\ui\application.py:70:                management_menu, self.root, self.principal, self.api_client
  src\ui\application.py:71:            )
  src\ui\application.py:79:        elif self.principal.role == "MARKET_APPROVER":
  src\ui\application.py:80:            market_menu = tk.Menu(menu_bar, tearoff=False)
> src\ui\application.py:81:            register_market_fx_import_menu_action(
  src\ui\application.py:82:                market_menu, self.root, self.principal, self.api_client
  src\ui\application.py:83:            )
  src\ui\application.py:109:        try:
  src\ui\application.py:110:            result = self.api_client.create_database_backup()
> src\ui\application.py:111:        except ApiClientError as exc:
  src\ui\application.py:112:            messagebox.showerror(
  src\ui\application.py:113:                "پشتیبان‌گیری ناموفق",
  src\ui\application.py:148:            and not self._company_refresh_pending
  src\ui\application.py:149:        ):
> src\ui\application.py:150:            # CSV import can notify once per company; coalesce those notifications
  src\ui\application.py:151:            # into one list request after the registration callback batch.
  src\ui\application.py:152:            self._company_refresh_pending = True
  src\ui\application.py:163:            current = self.api_client.current_principal()
  src\ui\application.py:164:            if current.user_id != self.principal.user_id:
> src\ui\application.py:165:                raise ApiClientError(401, "APPLICATION_SESSION_INVALID_OR_EXPIRED")
> src\ui\application.py:166:        except ApiClientError:
  src\ui\application.py:167:            messagebox.showwarning(
  src\ui\application.py:168:                "پایان نشست",
  src\ui\application.py:193:        ).pack(pady=(36, 12))
  src\ui\application.py:194:
> src\ui\application.py:195:        # The UI reads launch configuration without importing database infrastructure.
  src\ui\application.py:196:        # The managed API validates the environment before the desktop UI is shown.
  src\ui\application.py:197:        database_environment = os.environ.get("ANALYZER_ENV",
"development").strip().lower()
  src\ui\application.py:220:def main() -> None:
  src\ui\application.py:221:    """Start the desktop event loop exactly once."""
> src\ui\application.py:222:    api_process = ManagedApiProcess()
  src\ui\application.py:223:    try:
> src\ui\application.py:224:        base_url = api_process.start()
  src\ui\application.py:225:    except ApiStartupError as exc:
  src\ui\application.py:226:        root = tk.Tk()
  src\ui\application.py:234:        return
  src\ui\application.py:235:
> src\ui\application.py:236:    api_client = ApiClient(base_url)
  src\ui\application.py:237:    root = tk.Tk()
  src\ui\application.py:238:    try:
  src\api\lifecycle.py:1:"""Supervise the loopback API child process owned by the desktop launcher."""
> src\api\lifecycle.py:2:from __future__ import annotations
  src\api\lifecycle.py:3:
> src\api\lifecycle.py:4:import socket
> src\api\lifecycle.py:5:import subprocess
> src\api\lifecycle.py:6:from pathlib import Path
> src\api\lifecycle.py:7:import sys
> src\api\lifecycle.py:8:import time
> src\api\lifecycle.py:9:from typing import Sequence
  src\api\lifecycle.py:10:
> src\api\lifecycle.py:11:import httpx
  src\api\lifecycle.py:12:
  src\api\lifecycle.py:13:
  src\api\lifecycle.py:16:
  src\api\lifecycle.py:17:
> src\api\lifecycle.py:18:class ManagedApiProcess:
  src\api\lifecycle.py:19:    def __init__(
  src\api\lifecycle.py:20:        self,
  src\api\lifecycle.py:32:        self.log_path = Path(log_path) if log_path is not None else
Path(__file__).resolve().parents[2] / "logs" / "api.log"
  src\api\lifecycle.py:33:        self.process: subprocess.Popen[bytes] | None = None
> src\api\lifecycle.py:34:        self.base_url: str | None = None
  src\api\lifecycle.py:35:
  src\api\lifecycle.py:36:    @staticmethod
> src\api\lifecycle.py:37:    def _available_loopback_port() -> int:
  src\api\lifecycle.py:38:        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as listener:
  src\api\lifecycle.py:39:            listener.bind(("127.0.0.1", 0))
  src\api\lifecycle.py:43:        if self.process is not None and self.process.poll() is None:
  src\api\lifecycle.py:44:            raise RuntimeError("API_PROCESS_ALREADY_STARTED")
> src\api\lifecycle.py:45:        port = self._available_loopback_port()
> src\api\lifecycle.py:46:        base_url = f"http://127.0.0.1:{port}"
  src\api\lifecycle.py:47:        command = self.command or (
  src\api\lifecycle.py:48:            sys.executable,
  src\api\lifecycle.py:49:            "-m",
  src\api\lifecycle.py:50:            "src.api.server",
> src\api\lifecycle.py:51:            "--port",
> src\api\lifecycle.py:52:            str(port),
  src\api\lifecycle.py:53:        )
  src\api\lifecycle.py:54:        creation_flags = getattr(subprocess, "CREATE_NEW_PROCESS_GROUP", 0)
  src\api\lifecycle.py:75:                    raise ApiStartupError("API_PROCESS_EXITED_DURING_STARTUP")
  src\api\lifecycle.py:76:                try:
> src\api\lifecycle.py:77:                    response = client.get(f"{base_url}/health")
  src\api\lifecycle.py:78:                    if response.status_code == 200 and response.json() == {"status": "ok"}:
> src\api\lifecycle.py:79:                        self.base_url = base_url
> src\api\lifecycle.py:80:                        return base_url
  src\api\lifecycle.py:81:                except (httpx.HTTPError, ValueError):
  src\api\lifecycle.py:82:                    pass
  src\api\lifecycle.py:89:        process = self.process
  src\api\lifecycle.py:90:        self.process = None
> src\api\lifecycle.py:91:        self.base_url = None
  src\api\lifecycle.py:92:        if process is None or process.poll() is not None:
  src\api\lifecycle.py:93:            return
> src\api\client.py:1:from __future__ import annotations
  src\api\client.py:2:
> src\api\client.py:3:from dataclasses import dataclass
> src\api\client.py:4:from typing import Any, Mapping
  src\api\client.py:5:
> src\api\client.py:6:import httpx
  src\api\client.py:7:
  src\api\client.py:8:
> src\api\client.py:9:class ApiClientError(RuntimeError):
  src\api\client.py:10:    def __init__(self, status_code: int, code: str) -> None:
  src\api\client.py:11:        message = f"HTTP {status_code}: {code}" if status_code else code
  src\api\client.py:23:
  src\api\client.py:24:
> src\api\client.py:25:class ApiClient:
  src\api\client.py:26:    """Synchronous HTTP boundary used by the desktop frontend."""
  src\api\client.py:27:
> src\api\client.py:28:    def __init__(self, base_url: str, *, timeout: float = 30.0) -> None:
  src\api\client.py:29:        self._http = httpx.Client(
> src\api\client.py:30:            base_url=base_url.rstrip("/"),
  src\api\client.py:31:            timeout=timeout,
  src\api\client.py:32:            follow_redirects=False,
  src\api\client.py:42:            response = self._http.request(method, path, headers=headers, **kwargs)
  src\api\client.py:43:        except httpx.HTTPError as exc:
> src\api\client.py:44:            raise ApiClientError(0, "API_UNAVAILABLE") from exc
  src\api\client.py:45:        try:
  src\api\client.py:46:            payload = response.json()
  src\api\client.py:57:                detail = "HTTP_ERROR_WITHOUT_DETAIL"
  src\api\client.py:58:            detail = detail.replace("\r", " ").replace("\n", " ")[:300]
> src\api\client.py:59:            raise ApiClientError(response.status_code, detail)
  src\api\client.py:60:        return payload
  src\api\client.py:61:
  src\api\client.py:250:
  src\api\client.py:251:    def create_codal_draft(
> src\api\client.py:252:        self, filename: str, content: bytes, *, company_id: int, report_type_id: str
  src\api\client.py:253:    ) -> dict[str, Any]:
  src\api\client.py:254:        return self._request(
  src\api\client.py:258:                "filename": filename,
  src\api\client.py:259:                "company_id": company_id,
> src\api\client.py:260:                "report_type_id": report_type_id,
  src\api\client.py:261:            },
  src\api\client.py:262:            content=content,