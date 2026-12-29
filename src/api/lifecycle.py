"""Supervise the loopback API child process owned by the desktop launcher."""
from __future__ import annotations

import logging
import os
import socket
import subprocess
from pathlib import Path
import sys
import time
from typing import Sequence

import httpx


logger = logging.getLogger("analyzer.api.lifecycle")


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
        # Kept for API compatibility; child operational logs use logs/api-<pid>.log.
        self._custom_log_path = log_path is not None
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
            sys.executable, "-m", "src.api.server", "--port", str(port),
        )
        creation_flags = getattr(subprocess, "CREATE_NEW_PROCESS_GROUP", 0)
        try:
            self.log_path.parent.mkdir(parents=True, exist_ok=True)
            bootstrap_path = self.log_path if self._custom_log_path else self.log_path.with_name(f"api-bootstrap-{os.getpid()}.log")
            with bootstrap_path.open("a", encoding="utf-8", buffering=1) as bootstrap_log:
                bootstrap_log.write("\n--- Analyzer API bootstrap ---\n")
                bootstrap_log.flush()
                self.process = subprocess.Popen(
                    command,
                    stdin=subprocess.DEVNULL,
                    stdout=bootstrap_log,
                    stderr=subprocess.STDOUT,
                    creationflags=creation_flags,
                )
            logger.info("api_child_started pid=%s port=%s", self.process.pid, port)
        except OSError:
            logger.exception("api_child_start_failed port=%s", port)
            raise ApiStartupError("API_PROCESS_START_FAILED") from None

        deadline = time.monotonic() + self.startup_timeout
        with httpx.Client(timeout=0.35, trust_env=False) as client:
            while time.monotonic() < deadline:
                if self.process.poll() is not None:
                    exit_code = self.process.returncode
                    logger.error("api_child_exited_during_startup exit_code=%s", exit_code)
                    self.stop()
                    raise ApiStartupError("API_PROCESS_EXITED_DURING_STARTUP")
                try:
                    response = client.get(f"{base_url}/health")
                    if response.status_code == 200 and response.json() == {"status": "ok"}:
                        self.base_url = base_url
                        logger.info("api_child_ready pid=%s port=%s", self.process.pid, port)
                        return base_url
                except (httpx.HTTPError, ValueError):
                    pass
                time.sleep(self.poll_interval)

        logger.error("api_child_health_timeout port=%s timeout_seconds=%s", port, self.startup_timeout)
        self.stop()
        raise ApiStartupError("API_HEALTH_TIMEOUT")

    def stop(self) -> None:
        process = self.process
        self.process = None
        self.base_url = None
        if process is None or process.poll() is not None:
            return
        logger.info("api_child_stopping pid=%s", process.pid)
        process.terminate()
        try:
            process.wait(timeout=5)
        except subprocess.TimeoutExpired:
            logger.warning("api_child_terminate_timeout pid=%s; killing", process.pid)
            process.kill()
            process.wait(timeout=5)
        logger.info("api_child_stopped pid=%s exit_code=%s", process.pid, process.returncode)
