from __future__ import annotations

from pathlib import Path

import pytest

from src.core.log_diagnostics import read_log_events, _format_tehran_timestamp


@pytest.mark.parametrize(
    ("utc_timestamp", "expected"),
    [
        ("2021-01-15T08:00:00Z", "2021-01-15 11:30:00+03:30"),
        ("2021-07-15T08:00:00Z", "2021-07-15 12:30:00+04:30"),
        ("2026-07-15T08:00:00Z", "2026-07-15 11:30:00+03:30"),
        ("2026-12-29T10:00:00.125Z", "2026-12-29 13:30:00.125000+03:30"),
    ],
)
def test_utc_timestamp_is_converted_to_tehran_local_time(utc_timestamp, expected):
    assert _format_tehran_timestamp(utc_timestamp) == expected


def test_log_reader_preserves_utc_timestamp_and_adds_tehran_display_value(tmp_path: Path):
    _write_log(
        tmp_path / "api-41001.log",
        [
            "2026-12-29T10:00:00Z INFO analyzer.api pid=41001 "
            "thread=MainThread api_request_completed status=200",
        ],
    )
    event = read_log_events(log_directory=tmp_path, component="api")[0]
    assert event["timestamp"] == "2026-12-29T10:00:00Z"
    assert event["display_timestamp"] == "2026-12-29 13:30:00+03:30"


def test_log_reader_skips_invalid_calendar_timestamp_without_failing(tmp_path: Path):
    _write_log(
        tmp_path / "api-41001.log",
        [
            "2026-99-99T10:00:00Z INFO analyzer.api pid=41001 "
            "thread=MainThread invalid_timestamp_event status=200",
        ],
    )
    assert read_log_events(log_directory=tmp_path, component="api") == []


def _write_log(path: Path, lines: list[str]) -> None:
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def _symlink_or_skip(link: Path, target: Path, *, target_is_directory: bool = False) -> None:
    try:
        link.symlink_to(target, target_is_directory=target_is_directory)
    except OSError as exc:
        if getattr(exc, "winerror", None) == 1314:
            pytest.skip("Creating symlinks requires the Windows symlink privilege")
        raise


def test_log_reader_returns_only_allowlisted_metadata(tmp_path: Path) -> None:
    _write_log(tmp_path / "api-41001.log", [
        "2026-12-29T10:00:00Z INFO analyzer.api.requests pid=41001 thread=MainThread api_request_completed request_id=req-42 operation_id=ingest.market status=200 path=/api/v1/market password=super-secret detail=private-payload",
        "Traceback (most recent call last):",
        "RuntimeError: private-exception-message token=private-token",
    ])
    events = read_log_events(log_directory=tmp_path, component="api")
    assert len(events) == 1
    event = events[0]
    assert event["event"] == "api_request_completed"
    assert event["pid"] == 41001
    assert "request_id" not in event
    assert event["operation_id"] == "ingest.market"
    assert event["status"] == "200"
    assert "password" not in event
    assert "detail" not in event
    assert "private" not in repr(event)
    assert "super-secret" not in repr(event)


def test_log_reader_exposes_only_safe_admin_diagnostics_audit_metadata(tmp_path: Path) -> None:
    _write_log(tmp_path / "api-41001.log", [
        "2026-12-29T10:03:00Z INFO analyzer.api.diagnostics pid=41001 thread=MainThread log_diagnostics_accessed actor_user_id=7 component=desktop filter_severity=ERROR filter_pid=41002 filter_operation_id=market.ingest filter_request_id=0123456789abcdef0123456789abcdef returned_count=12 request_id=untrusted-client-value password=secret",
    ])
    events = read_log_events(log_directory=tmp_path, component="api")
    assert len(events) == 1
    event = events[0]
    assert event["event"] == "log_diagnostics_accessed"
    assert event["actor_user_id"] == "7"
    assert event["component"] == "desktop"
    assert event["filter_severity"] == "ERROR"
    assert event["filter_pid"] == "41002"
    assert event["filter_operation_id"] == "market.ingest"
    assert event["filter_request_id"] == "0123456789abcdef0123456789abcdef"
    assert event["returned_count"] == "12"
    assert "request_id" not in event
    assert "path" not in event
    assert "password" not in event
    assert "untrusted-client-value" not in repr(event)
    assert "secret" not in repr(event)



def test_log_reader_exposes_and_filters_only_uuid_server_request_ids(tmp_path: Path) -> None:
    trusted = "0123456789abcdef0123456789abcdef"
    _write_log(tmp_path / "api-41001.log", [
        f"2026-12-29T10:04:00Z INFO analyzer.api.requests pid=41001 thread=MainThread api_request_completed request_id={trusted} method=GET status=200",
        "2026-12-29T10:05:00Z INFO analyzer.api.requests pid=41001 thread=MainThread api_request_completed request_id=caller-controlled method=GET status=200",
    ])
    events = read_log_events(log_directory=tmp_path, component="api")
    assert len(events) == 2
    trusted_event = next(event for event in events if event["event"] == "api_request_completed" and event.get("request_id") == trusted)
    untrusted_event = next(event for event in events if event["event"] == "api_request_completed" and "request_id" not in event)
    assert trusted_event["request_id"] == trusted
    assert "request_id" not in untrusted_event
    filtered = read_log_events(log_directory=tmp_path, component="api", request_id=trusted)
    assert filtered == [trusted_event]

def test_log_reader_filters_component_severity_pid_and_operation_id(tmp_path: Path) -> None:
    _write_log(tmp_path / "api-41001.log", [
        "2026-12-29T10:00:00Z INFO analyzer.service pid=41001 thread=MainThread service_operation_completed operation_id=company.update",
        "2026-12-29T10:01:00Z ERROR analyzer.service pid=41001 thread=MainThread service_operation_failed operation_id=market.ingest error_code=INGEST_FAILED",
    ])
    _write_log(tmp_path / "desktop-41002.log", [
        "2026-12-29T10:02:00Z ERROR analyzer.ui pid=41002 thread=MainThread ui_operation_failed operation_id=login error_code=LOGIN_FAILED",
    ])
    events = read_log_events(
        log_directory=tmp_path,
        component="api",
        severity="ERROR",
        pid=41001,
        operation_id="market.ingest",
    )
    assert len(events) == 1
    assert events[0]["event"] == "service_operation_failed"
    assert events[0]["error_code"] == "INGEST_FAILED"


def test_log_reader_rejects_symlink_log_directory(tmp_path: Path) -> None:
    outside = tmp_path / "outside"
    outside.mkdir()
    _write_log(outside / "api-41001.log", [
        "2026-12-29T10:00:00Z ERROR analyzer.api pid=41001 thread=MainThread api_failed error_code=FAILED",
    ])
    link = tmp_path / "logs-link"
    _symlink_or_skip(link, outside, target_is_directory=True)

    assert read_log_events(log_directory=link, component="api") == []


def test_log_reader_rejects_symlink_and_bootstrap_files(tmp_path: Path) -> None:
    target = tmp_path / "outside.log"
    target.write_text(
        "2026-12-29T10:00:00Z ERROR analyzer.api pid=41001 thread=MainThread api_failed error_code=FAILED\n",
        encoding="utf-8",
    )
    _symlink_or_skip(tmp_path / "api-41001.log", target)
    _write_log(tmp_path / "api-bootstrap-41001.log", [
        "2026-12-29T10:00:00Z ERROR analyzer.api pid=41001 thread=MainThread bootstrap_failed password=secret",
    ])
    assert read_log_events(log_directory=tmp_path, component="api") == []


@pytest.mark.parametrize(
    "kwargs",
    [
        {"component": "../logs"},
        {"severity": "TRACE"},
        {"pid": 0},
        {"operation_id": "../secret"},
        {"request_id": "untrusted"},
        {"limit": 501},
    ],
)
def test_log_reader_rejects_invalid_filters(tmp_path: Path, kwargs) -> None:
    with pytest.raises(ValueError):
        read_log_events(log_directory=tmp_path, **kwargs)


def test_log_reader_includes_rotated_process_log_files(tmp_path: Path) -> None:
    _write_log(tmp_path / "api-41001.log", [
        "2026-12-29T10:02:00Z INFO analyzer.api pid=41001 thread=MainThread api_request_completed request_id=current",
    ])
    _write_log(tmp_path / "api-41001.log.1", [
        "2026-12-29T10:01:00Z ERROR analyzer.api pid=41001 thread=MainThread api_request_failed request_id=rotated error_code=HTTP_500",
    ])
    events = read_log_events(log_directory=tmp_path, component="api", pid=41001)
    assert len(events) == 2
    assert all("request_id" not in event for event in events)
    assert [event["error_code"] for event in events if "error_code" in event] == ["HTTP_500"]



def test_logs_view_permission_is_granted_only_to_admin_role() -> None:
    from src.authentication import AuthenticatedPrincipal

    def principal(role: str) -> AuthenticatedPrincipal:
        return AuthenticatedPrincipal(
            user_id=1, username="test-user", display_name="Test User",
            role=role, session_token="test-session",
        )

    assert principal("ADMIN").has_permission("logs.view")
    assert not principal("MARKET_APPROVER").has_permission("logs.view")
    assert not principal("VIEWER").has_permission("logs.view")


def test_diagnostics_route_declares_logs_view_authorization_dependency() -> None:
    from src.api.routes.diagnostics import router

    route = next(route for route in router.routes if getattr(route, "path", None) == "/system/logs")
    dependencies = route.dependant.dependencies
    assert len(dependencies) == 1
    guarded_dependency = dependencies[0].call
    closure_values = {
        cell.cell_contents
        for cell in (getattr(guarded_dependency, "__closure__", None) or ())
    }
    assert "logs.view" in closure_values
