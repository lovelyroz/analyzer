from src.ui import share_history


def test_share_history_registers_in_host_menu_without_creating_root(monkeypatch):
    calls = {}

    class Menu:
        def add_command(self, **kwargs):
            calls.update(kwargs)

    class Window:
        def __init__(self, parent):
            calls["opened_with"] = parent

    parent = object()
    monkeypatch.setattr(share_history, "ShareHistoryWindow", Window)

    share_history.register_share_history_menu_action(Menu(), parent)
    calls["command"]()

    assert calls["opened_with"] is parent
    assert "سهام" in calls["label"]
