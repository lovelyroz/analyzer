from src.ui import company_registration


def test_company_registration_menu_attaches_to_host_without_creating_root(monkeypatch):
    calls = {}

    class Menu:
        def add_command(self, **kwargs):
            calls.update(kwargs)

    class Window:
        def __init__(self, parent, on_registered=None):
            calls["parent"] = parent
            calls["on_registered"] = on_registered

    parent = object()
    callback = lambda company_id: None
    monkeypatch.setattr(company_registration, "CompanyRegistrationWindow", Window)

    company_registration.register_company_menu_action(
        Menu(), parent, on_registered=callback,
    )
    calls["command"]()

    assert calls["parent"] is parent
    assert calls["on_registered"] is callback
    assert calls["label"] == "ثبت شرکت جدید"
