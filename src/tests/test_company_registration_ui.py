from src.ui import company_registration


class Value:
    def __init__(self,value=""): self.value=value
    def get(self): return self.value
    def set(self,value): self.value=value


class Client:
    def __init__(self): self.payload=None
    def list_industries(self): return [{"industry_id":7,"industry_code":"BANK","industry_name":"Bank"}]
    def create_company(self,payload): self.payload=payload; return {"company_id":21}


def test_company_registration_menu_uses_shared_api_client(monkeypatch):
    calls={}
    class Menu:
        def add_command(self,**kwargs): calls.update(kwargs)
    class Window:
        def __init__(self,parent,api_client,on_registered=None): calls.update(parent=parent,client=api_client,callback=on_registered)
    monkeypatch.setattr(company_registration,"CompanyRegistrationWindow",Window)
    parent=object(); client=object(); callback=lambda _id:None
    company_registration.register_company_menu_action(Menu(),parent,client,on_registered=callback)
    calls["command"]()
    assert calls["parent"] is parent and calls["client"] is client and calls["callback"] is callback


def test_company_registration_submits_explicit_values_to_api(monkeypatch):
    client=Client(); ui=company_registration.CompanyRegistrationWindow.__new__(company_registration.CompanyRegistrationWindow)
    ui.api_client=client; ui.industry_ids={"Bank (BANK)":7}; ui.ticker_var=Value("PERSIST")
    ui.name_var=Value("Persistence Test Bank"); ui.codal_var=Value("codal-persist")
    ui.national_id_var=Value(""); ui.industry_var=Value("Bank (BANK)")
    ui.month_var=Value(company_registration.JALALI_MONTH_NAMES[0]); ui.initial_shares_var=Value("1,250,000")
    ui.share_effective_date_var=Value("1404/01/01"); ui.software_start_date_var=Value("1404/01/01")
    class Window:
        destroyed=False
        def destroy(self): self.destroyed=True
    ui.window=Window(); ui.on_registered=None
    monkeypatch.setattr(company_registration.messagebox,"showinfo",lambda *a,**k:None)
    monkeypatch.setattr(company_registration.messagebox,"showerror",lambda *a,**k:None)
    ui._save()
    assert ui.window.destroyed
    assert client.payload["ticker"]=="PERSIST"
    assert client.payload["initial_shares_outstanding"]==1250000
    assert client.payload["initial_share_effective_jalali_date"]==[1404,1,1]


def test_company_registration_does_not_default_industry():
    class Combo:
        def configure(self,**kwargs): self.values=kwargs["values"]
    ui=company_registration.CompanyRegistrationWindow.__new__(company_registration.CompanyRegistrationWindow)
    ui.api_client=Client(); ui.industry_ids={}; ui.industry_var=Value("unexpected")
    ui.industry_box=Combo(); ui.window=object()
    ui._load_industries()
    assert ui.industry_box.values==["Bank (BANK)"]
    assert ui.industry_var.get()=="" and ui.industry_ids=={"Bank (BANK)":7}
