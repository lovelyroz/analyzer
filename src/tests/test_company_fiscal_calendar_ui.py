from src.ui import company_fiscal_calendar


def test_company_fiscal_calendar_menu_attaches_to_host_without_creating_root(monkeypatch):
    calls = {}

    class Menu:
        def add_command(self, **kwargs):
            calls.update(kwargs)

    class Window:
        def __init__(self, parent):
            calls["parent"] = parent

    parent = object()
    monkeypatch.setattr(
        company_fiscal_calendar, "CompanyFiscalCalendarWindow", Window,
    )
    company_fiscal_calendar.register_company_fiscal_calendar_menu_action(
        Menu(), parent,
    )
    calls["command"]()
    assert calls["parent"] is parent
    assert calls["label"] == "تنظیم تقویم مالی شرکت"


def test_company_fiscal_calendar_ui_loads_and_explicitly_updates_saved_month(monkeypatch):
    from sqlalchemy import create_engine
    from sqlalchemy.orm import Session, sessionmaker

    from src.companies.service import register_company
    from src.migrations.runner import MigrationRunner
    from src.models.canonical import CanonicalCompanyFiscalCalendar
    from src.models.entity import Industry

    engine = create_engine("sqlite:///:memory:")
    assert MigrationRunner(engine).upgrade() == 17
    factory = sessionmaker(bind=engine, expire_on_commit=False)
    with factory() as session:
        industry = Industry(industry_code="BANK", industry_name="Bank")
        session.add(industry)
        session.commit()
        company = register_company(
            session,
            ticker="CALUI",
            company_name="Calendar UI Bank",
            industry_id=industry.industry_id,
            codal_symbol="calendar-ui-codal",
            fiscal_year_start_month=1,
        )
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

    ui = company_fiscal_calendar.CompanyFiscalCalendarWindow.__new__(
        company_fiscal_calendar.CompanyFiscalCalendarWindow,
    )
    ui.session_factory = factory
    ui.companies = {"Calendar UI Bank (CALUI)": company_id}
    ui.company_var = Value("Calendar UI Bank (CALUI)")
    ui.month_var = Value("")
    ui.status_var = Value("")
    ui.window = Window()

    monkeypatch.setattr(
        company_fiscal_calendar.messagebox, "showinfo",
        lambda *args, **kwargs: None,
    )
    monkeypatch.setattr(
        company_fiscal_calendar.messagebox, "showerror",
        lambda *args, **kwargs: None,
    )

    ui._company_changed()
    assert ui.month_var.get() == "فروردین"
    ui.month_var.set("تیر")
    ui._save()
    assert ui.month_var.get() == "تیر"

    with Session(engine) as verification:
        calendar = verification.get(CanonicalCompanyFiscalCalendar, company_id)
        assert calendar is not None
        assert calendar.fiscal_year_start_month == 4
        assert calendar.source_identity == "USER_INPUT"
    engine.dispose()
