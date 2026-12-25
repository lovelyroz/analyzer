from src.ui import share_history


class Value:
    def __init__(self,value=""): self.value=value
    def get(self): return self.value
    def set(self,value): self.value=value


class Client:
    def __init__(self): self.calls=[]
    def list_companies(self): return [{"company_id":9,"ticker":"BANK","company_name":"Bank"}]
    def get_software_use_start(self,company_id): return {"start_jalali_date":[1404,1,1]}
    def list_share_history(self,company_id): return []
    def set_software_use_start(self,company_id,start): self.calls.append(("start",company_id,start)); return {"start_jalali_date":list(start)}
    def create_share_observation(self,company_id,payload): self.calls.append(("share",company_id,payload)); return {"share_observation_id":31,"recorded_at_utc":"2026-12-22T00:00:00Z"}


def test_share_history_menu_uses_shared_api_client(monkeypatch):
    calls={}
    class Menu:
        def add_command(self,**kwargs): calls.update(kwargs)
    class Window:
        def __init__(self,parent,api_client): calls.update(parent=parent,client=api_client)
    monkeypatch.setattr(share_history,"ShareHistoryWindow",Window)
    parent=object(); client=object()
    share_history.register_share_history_menu_action(Menu(),parent,client)
    calls["command"]()
    assert calls["parent"] is parent and calls["client"] is client


def test_selecting_correction_target_syncs_effective_date_and_count():
    ui = share_history.ShareHistoryWindow.__new__(share_history.ShareHistoryWindow)
    ui.supersedes_var = Value("31 — 1404-01-01 — 1000000")
    ui.effective_var = Value("1405-01-01")
    ui.count_var = Value("2000000")
    ui._share_rows_by_id = {
        31: {
            "share_observation_id": 31,
            "effective_jalali_date": [1404, 1, 1],
            "shares_outstanding": 1000000,
        }
    }

    ui._correction_target_changed()

    assert ui.effective_var.get() == "1404-01-01"
    assert ui.count_var.get() == "1000000"


def test_share_history_saves_lifecycle_and_share_observation_via_api(monkeypatch):
    client=Client(); ui=share_history.ShareHistoryWindow.__new__(share_history.ShareHistoryWindow)
    ui.api_client=client; ui.window=object(); ui.companies={"Bank (BANK)":9}; ui.company_var=Value("Bank (BANK)")
    ui.start_var=Value("1404-01-01"); ui.count_var=Value("1250000"); ui.effective_var=Value("1404-01-01")
    ui.supersedes_var=Value(""); ui.reason_var=Value("operator correction"); ui._company_changed=lambda:None
    monkeypatch.setattr(share_history.messagebox,"showinfo",lambda *a,**k:None)
    monkeypatch.setattr(share_history.messagebox,"showerror",lambda *a,**k:None)
    ui._save_start(); ui._save_observation()
    assert client.calls[0]==("start",9,(1404,1,1))
    assert client.calls[1][0:2]==("share",9)
    assert client.calls[1][2]["shares_outstanding"]==1250000
