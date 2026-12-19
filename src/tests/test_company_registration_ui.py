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


def test_company_registration_ui_commit_persists_company_binding_and_fiscal_calendar(monkeypatch):
    from sqlalchemy import create_engine, select
    from sqlalchemy.orm import Session, sessionmaker

    from src.migrations.runner import MigrationRunner
    from src.models.canonical import CanonicalCompanyFiscalCalendar, CanonicalIdentityBinding
    from src.models.entity import Company, Industry

    engine = create_engine("sqlite:///:memory:")
    assert MigrationRunner(engine).upgrade() == 27
    factory = sessionmaker(bind=engine, expire_on_commit=False)
    with factory() as session:
        industry = Industry(industry_code="BANK", industry_name="Bank")
        session.add(industry)
        session.commit()
        industry_id = industry.industry_id

    class Value:
        def __init__(self, value):
            self.value = value

        def get(self):
            return self.value

    class Window:
        destroyed = False

        def destroy(self):
            self.destroyed = True

    ui = company_registration.CompanyRegistrationWindow.__new__(
        company_registration.CompanyRegistrationWindow,
    )
    ui.session_factory = factory
    ui.industry_ids = {"Bank (BANK)": industry_id}
    ui.ticker_var = Value("PERSIST")
    ui.name_var = Value("Persistence Test Bank")
    ui.codal_var = Value("codal-persist")
    ui.national_id_var = Value("")
    ui.industry_var = Value("Bank (BANK)")
    ui.month_var = Value(company_registration.JALALI_MONTH_NAMES[0])
    ui.initial_shares_var = Value("1,250,000")
    ui.share_effective_date_var = Value("1404/01/01")
    ui.software_start_date_var = Value("1404/01/01")
    ui.recorded_by_var = Value("test-operator")
    ui.window = Window()
    ui.on_registered = None

    monkeypatch.setattr(company_registration.messagebox, "showinfo", lambda *args, **kwargs: None)
    monkeypatch.setattr(company_registration.messagebox, "showerror", lambda *args, **kwargs: None)

    ui._save()

    assert ui.window.destroyed is True
    with Session(engine) as verification:
        company = verification.scalar(select(Company).where(Company.ticker == "PERSIST"))
        assert company is not None
        assert company.company_name == "Persistence Test Bank"
        binding = verification.scalar(select(CanonicalIdentityBinding).where(
            CanonicalIdentityBinding.internal_id == company.company_id,
            CanonicalIdentityBinding.identity_kind == "company",
        ))
        assert binding is not None
        calendar = verification.get(CanonicalCompanyFiscalCalendar, company.company_id)
        assert calendar is not None
        assert calendar.fiscal_year_start_month == 1
        from src.models.canonical_share import CanonicalShareObservation, CompanySoftwareLifecycle
        baseline = verification.scalar(select(CanonicalShareObservation).where(
            CanonicalShareObservation.company_id == company.company_id,
        ))
        assert baseline.shares_outstanding == 1250000
        assert (baseline.effective_jalali_year, baseline.effective_jalali_month,
                baseline.effective_jalali_day) == (1404, 1, 1)
        lifecycle = verification.get(CompanySoftwareLifecycle, company.company_id)
        assert lifecycle.software_use_start_jalali_year == 1404
    engine.dispose()


def test_company_registration_industry_is_not_implicitly_defaulted():
    class Value:
        def __init__(self):
            self.value = "unexpected-default"

        def set(self, value):
            self.value = value

        def get(self):
            return self.value

    class Combo:
        values = None

        def configure(self, **kwargs):
            self.values = kwargs["values"]

    class Result:
        def all(self):
            return [type("IndustryRow", (), {
                "industry_name": "Bank", "industry_code": "BANK", "industry_id": 7,
            })()]

    class Session:
        def __enter__(self):
            return self

        def __exit__(self, *args):
            return False

        def close(self):
            pass

        def scalars(self, statement):
            return Result()

    ui = company_registration.CompanyRegistrationWindow.__new__(
        company_registration.CompanyRegistrationWindow,
    )
    ui.session_factory = Session
    ui.industry_ids = {}
    ui.industry_var = Value()
    ui.industry_box = Combo()
    ui.window = object()

    ui._load_industries()

    assert ui.industry_box.values == ["Bank (BANK)"]
    assert ui.industry_var.get() == ""
    assert ui.industry_ids == {"Bank (BANK)": 7}
