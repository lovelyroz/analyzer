import os
from pathlib import Path

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from src.ui import application
from src.authentication import AuthenticatedPrincipal
from src.core import database


class _FakeMenu:
    def __init__(self, _parent, **_kwargs):
        self.cascades = []
        self.commands = []

    def add_cascade(self, **kwargs):
        self.cascades.append(kwargs)

    def add_command(self, **kwargs):
        self.commands.append(kwargs)


class _FakeWidget:
    def __init__(self, *_args, **_kwargs):
        self.packed = []

    def pack(self, **kwargs):
        self.packed.append(kwargs)


class _FakeRoot:
    def __init__(self):
        self.calls = []
        self.destroyed = False

    def title(self, value):
        self.calls.append(("title", value))

    def geometry(self, value):
        self.calls.append(("geometry", value))

    def minsize(self, width, height):
        self.calls.append(("minsize", width, height))

    def configure(self, **kwargs):
        self.calls.append(("configure", kwargs))

    def destroy(self):
        self.destroyed = True


def test_application_shell_hosts_existing_screens_without_creating_another_root(monkeypatch):
    root = _FakeRoot()
    registered = []
    monkeypatch.setattr(application, "get_runtime_database_identity", lambda: {"pid": 1, "databases": []})

    monkeypatch.setattr(application.tk, "Menu", _FakeMenu)
    monkeypatch.setattr(application.ttk, "Frame", _FakeWidget)
    monkeypatch.setattr(application.ttk, "Label", _FakeWidget)
    monkeypatch.setattr(
        application,
        "register_company_menu_action",
        lambda menu, parent, **kwargs: registered.append(("company", menu, parent)),
    )
    monkeypatch.setattr(
        application,
        "register_company_fiscal_calendar_menu_action",
        lambda menu, parent: registered.append(("fiscal_calendar", menu, parent)),
    )
    monkeypatch.setattr(
        application,
        "register_share_history_menu_action",
        lambda menu, parent: registered.append(("shares", menu, parent)),
    )
    monkeypatch.setattr(
        application,
        "register_report_import_menu_action",
        lambda menu, parent: registered.append(("reports", menu, parent)),
    )

    monkeypatch.setattr(application, "register_user_management_menu_action", lambda menu, parent, principal: registered.append(("users", menu, parent)))
    principal = AuthenticatedPrincipal(1, "admin", "Admin", "ADMIN", "test-session-token")
    application.AnalyzerApplication(root, principal)

    assert [item[0] for item in registered] == ["reports", "company", "fiscal_calendar", "shares", "users"]
    assert all(item[2] is root for item in registered)
    assert ("title", "سامانه تحلیل مالی") in root.calls
    assert any(call[0] == "configure" for call in root.calls)


def test_application_shell_exit_command_closes_host_root(monkeypatch):
    root = _FakeRoot()
    menus = []
    monkeypatch.setattr(application, "get_runtime_database_identity", lambda: {"pid": 1, "databases": []})

    class CapturingMenu(_FakeMenu):
        def __init__(self, parent, **kwargs):
            super().__init__(parent, **kwargs)
            menus.append(self)

    monkeypatch.setattr(application.tk, "Menu", CapturingMenu)
    monkeypatch.setattr(application.ttk, "Frame", _FakeWidget)
    monkeypatch.setattr(application.ttk, "Label", _FakeWidget)
    monkeypatch.setattr(application, "register_company_menu_action", lambda *_args, **_kwargs: None)
    monkeypatch.setattr(application, "register_company_fiscal_calendar_menu_action", lambda *_args: None)
    monkeypatch.setattr(application, "register_share_history_menu_action", lambda *_args: None)
    monkeypatch.setattr(application, "register_report_import_menu_action", lambda *_args: None)

    monkeypatch.setattr(application, "register_user_management_menu_action", lambda *_args: None)
    principal = AuthenticatedPrincipal(1, "admin", "Admin", "ADMIN", "test-session-token")
    application.AnalyzerApplication(root, principal)

    class FakeSession:
        def close(self):
            pass
    monkeypatch.setattr(application, "SessionLocal", lambda: FakeSession())
    monkeypatch.setattr(application, "revoke_session", lambda *_args: None)
    application_menu = menus[-1]
    exit_command = next(command for command in application_menu.commands if command["label"] == "خروج")
    exit_command["command"]()

    assert root.destroyed is True



def test_non_admin_does_not_receive_management_menu(monkeypatch):
    root = _FakeRoot()
    menus = []
    monkeypatch.setattr(application, "get_runtime_database_identity", lambda: {"pid": 1, "databases": []})
    class CapturingMenu(_FakeMenu):
        def __init__(self, parent, **kwargs):
            super().__init__(parent, **kwargs)
            menus.append(self)
    monkeypatch.setattr(application.tk, "Menu", CapturingMenu)
    monkeypatch.setattr(application.ttk, "Frame", _FakeWidget)
    monkeypatch.setattr(application.ttk, "Label", _FakeWidget)
    principal = AuthenticatedPrincipal(2, "viewer", "Viewer", "VIEWER", "viewer-session")
    application.AnalyzerApplication(root, principal)
    assert len(menus) == 3  # menu bar, shared Reports menu, and application menu


def test_application_shell_reports_live_database_identity_from_its_process(monkeypatch, capsys):
    root = _FakeRoot()
    monkeypatch.setattr(application.tk, "Menu", _FakeMenu)
    monkeypatch.setattr(application.ttk, "Frame", _FakeWidget)
    monkeypatch.setattr(application.ttk, "Label", _FakeWidget)
    monkeypatch.setattr(application, "register_company_menu_action", lambda *_args, **_kwargs: None)
    monkeypatch.setattr(application, "register_company_fiscal_calendar_menu_action", lambda *_args: None)
    monkeypatch.setattr(application, "register_share_history_menu_action", lambda *_args: None)
    monkeypatch.setattr(application, "register_report_import_menu_action", lambda *_args: None)
    monkeypatch.setattr(application, "register_user_management_menu_action", lambda *_args: None)
    monkeypatch.setattr(
        application,
        "get_runtime_database_identity",
        lambda: {"pid": 1234, "databases": [{"sequence": 0, "name": "main", "file": "C:/data/tehran_stock.db"}]},
    )

    principal = AuthenticatedPrincipal(1, "admin", "Admin", "ADMIN", "test-session-token")
    application.AnalyzerApplication(root, principal)

    output = capsys.readouterr().out
    assert "ANALYZER_DB_RUNTIME_IDENTITY " in output
    assert '"pid": 1234' in output
    assert "C:/data/tehran_stock.db" in output



def test_runtime_database_identity_uses_the_open_sqlite_connection(tmp_path, monkeypatch):
    database_path = tmp_path / "runtime-identity.db"
    probe_engine = create_engine(f"sqlite:///{database_path.as_posix()}")
    monkeypatch.setattr(database, "engine", probe_engine)
    session_factory = sessionmaker(bind=probe_engine)

    try:
        identity = database.get_runtime_database_identity(session_factory)
    finally:
        probe_engine.dispose()

    assert identity["pid"] == os.getpid()
    assert identity["configured_url"].endswith("runtime-identity.db")
    assert len(identity["databases"]) == 1
    actual_database = identity["databases"][0]
    assert actual_database["sequence"] == 0
    assert actual_database["name"] == "main"
    assert Path(actual_database["file"]).resolve() == database_path.resolve()
