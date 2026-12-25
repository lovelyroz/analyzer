from __future__ import annotations

import sys

import pytest

from src.api.lifecycle import ApiStartupError, ManagedApiProcess


def test_managed_api_process_starts_healthy_and_stops_child_process():
    manager = ManagedApiProcess(startup_timeout=15, poll_interval=0.05)
    base_url = manager.start()
    process = manager.process
    try:
        assert base_url.startswith("http://127.0.0.1:")
        assert process is not None and process.poll() is None
    finally:
        manager.stop()
    assert manager.process is None
    assert process is not None and process.poll() is not None


def test_managed_api_process_reports_child_exit_and_captures_stderr(tmp_path):
    log_path = tmp_path / "logs" / "api.log"
    manager = ManagedApiProcess(
        startup_timeout=1,
        poll_interval=0.01,
        command=(sys.executable, "-c", "import sys; print('diagnostic-child-error', file=sys.stderr); raise SystemExit(7)"),
        log_path=log_path,
    )
    with pytest.raises(ApiStartupError, match="API_PROCESS_EXITED_DURING_STARTUP"):
        manager.start()
    assert manager.process is None
    assert "diagnostic-child-error" in log_path.read_text(encoding="utf-8")


def test_managed_api_process_rejects_invalid_timeout():
    with pytest.raises(ValueError, match="API_LIFECYCLE_TIMEOUT_INVALID"):
        ManagedApiProcess(startup_timeout=0)


def test_managed_api_process_handles_port_collision_without_orphan(monkeypatch):
    import socket
    with socket.socket(socket.AF_INET,socket.SOCK_STREAM) as listener:
        listener.bind(("127.0.0.1",0))
        listener.listen()
        occupied_port=listener.getsockname()[1]
        monkeypatch.setattr(
            ManagedApiProcess,"_available_loopback_port",staticmethod(lambda:occupied_port)
        )
        manager=ManagedApiProcess(startup_timeout=2,poll_interval=0.02)
        with pytest.raises(ApiStartupError) as error:
            manager.start()
        assert error.value.args[0] in {
            "API_HEALTH_TIMEOUT",
            "API_PROCESS_EXITED_DURING_STARTUP",
        }
        assert manager.process is None


def test_managed_api_process_terminates_child_after_health_timeout(tmp_path):
    manager=ManagedApiProcess(
        startup_timeout=0.2,
        poll_interval=0.02,
        command=(sys.executable,"-c","import time; time.sleep(30)"),
        log_path=tmp_path / "api.log",
    )
    with pytest.raises(ApiStartupError,match="API_HEALTH_TIMEOUT"):
        manager.start()
    assert manager.process is None
