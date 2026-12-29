from __future__ import annotations

import pytest

from src.api.client import ApiPrincipal
from src.ui.log_diagnostics import (
    LogDiagnosticsWindow,
    register_log_diagnostics_menu_action,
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
