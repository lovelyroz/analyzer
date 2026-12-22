from src.ui import company_fiscal_calendar


class Value:
    def __init__(self,value=""): self.value=value
    def get(self): return self.value
    def set(self,value): self.value=value


class Client:
    def __init__(self): self.updated=None
    def list_companies(self): return [{"company_id":11,"ticker":"CAL","company_name":"Calendar Bank"}]
    def get_fiscal_calendar(self,_company_id): return {"fiscal_year_start_month":1}
    def update_fiscal_calendar(self,company_id,month):
        self.updated=(company_id,month); return {"fiscal_year_start_month":month}


def test_company_fiscal_calendar_menu_uses_shared_client(monkeypatch):
    calls={}
    class Menu:
        def add_command(self,**kwargs): calls.update(kwargs)
    class Window:
        def __init__(self,parent,api_client): calls.update(parent=parent,client=api_client)
    monkeypatch.setattr(company_fiscal_calendar,"CompanyFiscalCalendarWindow",Window)
    parent=object(); client=object()
    company_fiscal_calendar.register_company_fiscal_calendar_menu_action(Menu(),parent,client)
    calls["command"]()
    assert calls["parent"] is parent and calls["client"] is client


def test_company_fiscal_calendar_load_and_update_use_api(monkeypatch):
    client=Client(); ui=company_fiscal_calendar.CompanyFiscalCalendarWindow.__new__(company_fiscal_calendar.CompanyFiscalCalendarWindow)
    ui.api_client=client; ui.companies={"Calendar Bank (CAL)":11}; ui.company_var=Value("Calendar Bank (CAL)")
    ui.month_var=Value(""); ui.status_var=Value(""); ui.window=object()
    monkeypatch.setattr(company_fiscal_calendar.messagebox,"showinfo",lambda *a,**k:None)
    monkeypatch.setattr(company_fiscal_calendar.messagebox,"showerror",lambda *a,**k:None)
    ui._company_changed()
    assert ui.month_var.get()=="فروردین"
    ui.month_var.set("تیر"); ui._save()
    assert client.updated==(11,4)


def test_company_fiscal_calendar_does_not_select_a_company_implicitly():
    class Combo:
        def configure(self,**kwargs): self.values=kwargs["values"]
    ui=company_fiscal_calendar.CompanyFiscalCalendarWindow.__new__(company_fiscal_calendar.CompanyFiscalCalendarWindow)
    ui.api_client=Client(); ui.companies={}; ui.company_var=Value("stale")
    ui.month_var=Value("تیر"); ui.status_var=Value(); ui.company_box=Combo(); ui.window=object()
    ui._load_companies()
    assert ui.company_var.get()=="" and ui.month_var.get()==""
    assert list(ui.companies.values())==[11]
