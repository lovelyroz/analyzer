from src.api.client import ApiPrincipal
from src.ui import application


class Menu:
    def __init__(self, *_args, **_kwargs): self.commands=[]; self.cascades=[]
    def add_command(self, **kwargs): self.commands.append(kwargs)
    def add_cascade(self, **kwargs): self.cascades.append(kwargs)
    def add_separator(self): pass


class Widget:
    def __init__(self, *_args, **_kwargs): pass
    def pack(self, **_kwargs): pass


class Root:
    def __init__(self): self.calls=[]; self.destroyed=False
    def title(self, value): self.calls.append(("title", value))
    def geometry(self, value): self.calls.append(("geometry", value))
    def minsize(self, *values): self.calls.append(("minsize", values))
    def configure(self, **kwargs): self.calls.append(("configure", kwargs))
    def after(self, *_args): pass
    def destroy(self): self.destroyed=True


def setup(monkeypatch, principal):
    root=Root(); menus=[]; registered=[]
    class Capture(Menu):
        def __init__(self,*args,**kwargs): super().__init__(*args,**kwargs); menus.append(self)
    monkeypatch.setattr(application.tk,"Menu",Capture)
    monkeypatch.setattr(application.ttk,"Frame",Widget)
    monkeypatch.setattr(application.ttk,"Label",Widget)
    for name in ("register_report_import_menu_action","register_company_menu_action",
                 "register_company_fiscal_calendar_menu_action","register_share_history_menu_action",
                 "register_user_management_menu_action","register_market_fx_import_menu_action"):
        monkeypatch.setattr(application,name,lambda *args,_name=name,**kwargs: registered.append((_name,args)))
    client=type("Client",(),{"logout":lambda self: setattr(self,"logged_out",True)})()
    application.AnalyzerApplication(root,principal,client)
    return root, menus, registered, client


def test_application_shell_hosts_screens_through_shared_api_client(monkeypatch):
    principal=ApiPrincipal(1,"admin","Admin","ADMIN")
    root,menus,registered,client=setup(monkeypatch,principal)
    assert len(registered)==6
    assert all(item[1][-1] is client for item in registered)
    assert ("title","سامانه تحلیل مالی") in root.calls
    assert any(item[0]=="configure" for item in root.calls)


def test_application_shell_logout_revokes_api_session_and_closes_root(monkeypatch):
    principal=ApiPrincipal(1,"admin","Admin","ADMIN")
    root,menus,_registered,client=setup(monkeypatch,principal)
    application_menu=menus[-1]
    next(x for x in application_menu.commands if x["label"]=="خروج")["command"]()
    assert client.logged_out is True
    assert root.destroyed is True


def test_non_admin_does_not_receive_management_menu(monkeypatch):
    root,menus,registered,_client=setup(monkeypatch,ApiPrincipal(2,"viewer","Viewer","VIEWER"))
    assert len(menus)==3
    assert [item[0] for item in registered]==["register_report_import_menu_action"]


def test_market_approver_receives_market_fx_menu_without_admin_management(monkeypatch):
    root,menus,registered,_client=setup(
        monkeypatch,ApiPrincipal(3,"market","Market Approver","MARKET_APPROVER")
    )
    assert len(menus)==4
    assert [item[0] for item in registered]==[
        "register_report_import_menu_action",
        "register_market_fx_import_menu_action",
    ]
    assert any(
        item.get("label")=="ورود اطلاعات بازار و ارز"
        for item in menus[0].cascades
    )
