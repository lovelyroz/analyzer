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


def test_share_history_ui_commits_start_date_and_observation_for_reopened_sessions(monkeypatch):
    from sqlalchemy import create_engine, select
    from sqlalchemy.orm import Session, sessionmaker

    from src.migrations.runner import MigrationRunner
    from src.models.canonical_share import CanonicalShareObservation, CompanySoftwareLifecycle
    from src.models.entity import Company, Industry

    engine = create_engine("sqlite:///:memory:")
    assert MigrationRunner(engine).upgrade() == 26
    factory = sessionmaker(bind=engine, expire_on_commit=False)
    with factory() as session:
        industry = Industry(industry_code="BANK", industry_name="Bank")
        session.add(industry)
        session.flush()
        company = Company(
            ticker="SHAREUI", company_name="Share UI Test",
            industry_id=industry.industry_id, is_active=True,
        )
        session.add(company)
        session.commit()
        company_id = company.company_id

    class Value:
        def __init__(self, value):
            self.value = value

        def get(self):
            return self.value

        def set(self, value):
            self.value = value

    class Window:
        pass

    ui = share_history.ShareHistoryWindow.__new__(share_history.ShareHistoryWindow)
    ui.session_factory = factory
    ui.window = Window()
    ui.companies = {"Share UI Test (SHAREUI)": company_id}
    ui.company_var = Value("Share UI Test (SHAREUI)")
    ui.start_var = Value("1404-01-01")
    ui.count_var = Value("1250000")
    ui.effective_var = Value("1404-01-01")
    ui.supersedes_var = Value("")
    ui.recorded_by_var = Value("owner-operator")
    ui.reason_var = Value("manual share-count update")
    ui._company_changed = lambda: None

    monkeypatch.setattr(share_history.messagebox, "showinfo", lambda *args, **kwargs: None)
    monkeypatch.setattr(share_history.messagebox, "showerror", lambda *args, **kwargs: None)

    ui._save_start()
    with Session(engine) as verification:
        lifecycle = verification.get(CompanySoftwareLifecycle, company_id)
        assert lifecycle is not None
        assert (
            lifecycle.software_use_start_jalali_year,
            lifecycle.software_use_start_jalali_month,
            lifecycle.software_use_start_jalali_day,
        ) == (1404, 1, 1)

    ui._save_observation()
    with Session(engine) as verification:
        observation = verification.scalar(select(CanonicalShareObservation).where(
            CanonicalShareObservation.company_id == company_id,
        ))
        assert observation is not None
        assert observation.shares_outstanding == 1_250_000
        assert observation.recorded_by == "owner-operator"
        assert observation.change_reason == "manual share-count update"
        assert (
            observation.effective_jalali_year,
            observation.effective_jalali_month,
            observation.effective_jalali_day,
        ) == (1404, 1, 1)
    engine.dispose()
