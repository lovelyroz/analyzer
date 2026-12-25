"""Supervise the loopback API child process owned by the desktop launcher."""
from __future__ import annotations

import socket
import subprocess
from pathlib import Path
import sys
import time
from typing import Sequence

import httpx


class ApiStartupError(RuntimeError):
    """Raised when the local API cannot become healthy before the deadline."""


class ManagedApiProcess:
    def __init__(
        self,
        *,
        startup_timeout: float = 12.0,
        poll_interval: float = 0.1,
        command: Sequence[str] | None = None,
        log_path: str | Path | None = None,
    ) -> None:
        if startup_timeout <= 0 or poll_interval <= 0:
            raise ValueError("API_LIFECYCLE_TIMEOUT_INVALID")
        self.startup_timeout = startup_timeout
        self.poll_interval = poll_interval
        self.command = tuple(command) if command is not None else None
        self.log_path = Path(log_path) if log_path is not None else Path(__file__).resolve().parents[2] / "logs" / "api.log"
        self.process: subprocess.Popen[bytes] | None = None
        self.base_url: str | None = None

    @staticmethod
    def _available_loopback_port() -> int:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as listener:
            listener.bind(("127.0.0.1", 0))
            return int(listener.getsockname()[1])

    def start(self) -> str:
        if self.process is not None and self.process.poll() is None:
            raise RuntimeError("API_PROCESS_ALREADY_STARTED")
        port = self._available_loopback_port()
        base_url = f"http://127.0.0.1:{port}"
        command = self.command or (
            sys.executable,
            "-m",
            "src.api.server",
            "--port",
            str(port),
        )
        creation_flags = getattr(subprocess, "CREATE_NEW_PROCESS_GROUP", 0)
        try:
            self.log_path.parent.mkdir(parents=True, exist_ok=True)
            with self.log_path.open("a", encoding="utf-8", buffering=1) as log_handle:
                log_handle.write("\n--- Analyzer API process starting ---\n")
                log_handle.flush()
                self.process = subprocess.Popen(
                    command,
                    stdin=subprocess.DEVNULL,
                    stdout=log_handle,
                    stderr=subprocess.STDOUT,
                    creationflags=creation_flags,
                )
        except OSError as exc:
            raise ApiStartupError("API_PROCESS_START_FAILED") from exc

        deadline = time.monotonic() + self.startup_timeout
        with httpx.Client(timeout=0.35, trust_env=False) as client:
            while time.monotonic() < deadline:
                if self.process.poll() is not None:
                    self.stop()
                    raise ApiStartupError("API_PROCESS_EXITED_DURING_STARTUP")
                try:
                    response = client.get(f"{base_url}/health")
                    if response.status_code == 200 and response.json() == {"status": "ok"}:
                        self.base_url = base_url
                        return base_url
                except (httpx.HTTPError, ValueError):
                    pass
                time.sleep(self.poll_interval)

        self.stop()
        raise ApiStartupError("API_HEALTH_TIMEOUT")

    def stop(self) -> None:
        process = self.process
        self.process = None
        self.base_url = None
        if process is None or process.poll() is not None:
            return
        process.terminate()
        try:
            process.wait(timeout=5)
        except subprocess.TimeoutExpired:
            process.kill()
            process.wait(timeout=5)

