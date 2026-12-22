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
    assert MigrationRunner(engine).upgrade() == 28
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
            initial_shares_outstanding=1000,
            initial_share_effective_jalali_date=(1404, 1, 1),
            software_use_start_jalali_date=(1404, 1, 1),
            recorded_by="test-fixture",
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


def test_company_fiscal_calendar_ui_does_not_implicitly_select_first_company(monkeypatch):
    class Value:
        def __init__(self, value=""):
            self.value = value

        def get(self):
            return self.value

        def set(self, value):
            self.value = value

    class Combo:
        def __init__(self):
            self.values = None

        def configure(self, **kwargs):
            self.values = kwargs["values"]

    class Result:
        def all(self):
            return [
                type("CompanyRow", (), {
                    "company_name": "First Bank", "ticker": "FIRST",
                    "company_id": 11,
                })(),
                type("CompanyRow", (), {
                    "company_name": "Second Bank", "ticker": "SECOND",
                    "company_id": 12,
                })(),
            ]

    class Session:
        def __enter__(self):
            return self

        def __exit__(self, *_args):
            return False

        def scalars(self, _statement):
            return Result()

    class Window:
        pass

    ui = company_fiscal_calendar.CompanyFiscalCalendarWindow.__new__(
        company_fiscal_calendar.CompanyFiscalCalendarWindow,
    )
    ui.session_factory = Session
    ui.companies = {}
    ui.company_var = Value("stale selection")
    ui.month_var = Value("تیر")
    ui.status_var = Value()
    ui.company_box = Combo()
    ui.window = Window()
    changed = []
    ui._company_changed = lambda: changed.append(True)

    ui._load_companies()

    assert list(ui.companies.values()) == [11, 12]
    assert len(ui.company_box.values) == 2
    assert ui.company_var.get() == ""
    assert ui.month_var.get() == ""
    assert ui.status_var.get() == "شرکت موردنظر را صریحاً انتخاب کنید."
    assert changed == []
