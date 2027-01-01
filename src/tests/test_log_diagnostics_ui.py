from __future__ import annotations

import pytest

from src.api.client import ApiPrincipal
from src.ui.log_diagnostics import (
    LogDiagnosticsWindow,
    _display_event_values,
    register_log_diagnostics_menu_action,
)


def test_treeview_uses_tehran_timestamp_without_changing_other_columns():
    fields = ("timestamp", "severity", "event", "error_code")
    event = {
        "timestamp": "2026-12-29T10:00:00Z",
        "display_timestamp": "2026-12-29 13:30:00+03:30",
        "severity": "ERROR",
        "event": "service_operation_failed",
        "error_code": "INGEST_FAILED",
    }
    assert _display_event_values(event, fields) == (
        "2026-12-29 13:30:00+03:30",
        "ERROR",
        "service_operation_failed",
        "INGEST_FAILED",
    )


class FakeMenu:
    def __init__(self):
        self.commands = []

    def add_command(self, **kwargs):
        self.commands.append(kwargs)


def test_log_diagnostics_window_rejects_non_admin_before_creating_window():
    principal = ApiPrincipal(
        user_id=4, username="viewer", display_name="Viewer", role="VIEWER"
    )
    with pytest.raises(PermissionError, match="LOGS_VIEW_PERMISSION_DENIED"):
        LogDiagnosticsWindow(None, principal, None)


def test_log_diagnostics_menu_is_registered_only_for_admin():
    admin_menu = FakeMenu()
    admin = ApiPrincipal(
        user_id=1, username="admin", display_name="Admin", role="ADMIN"
    )
    register_log_diagnostics_menu_action(admin_menu, None, admin, None)
    assert len(admin_menu.commands) == 1
    assert admin_menu.commands[0]["label"] == "گزارش رخدادهای سامانه"

    viewer_menu = FakeMenu()
    viewer = ApiPrincipal(
        user_id=2, username="viewer", display_name="Viewer", role="VIEWER"
    )
    register_log_diagnostics_menu_action(viewer_menu, None, viewer, None)
    assert viewer_menu.commands == []
