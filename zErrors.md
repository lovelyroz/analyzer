(analyzer) PS D:\winprojects\analyzer> .\.venv\Scripts\python.exe -m pytest -q src\tests\test_application_shell.py src\tests\test_company_registration_ui.py src\tests\test_share_history_ui.py src\tests\test_company_fiscal_calendar.py src\tests\test_company_fiscal_calendar_service.py src\tests\test_company_fiscal_year.py src\tests\test_approval_catalog.py src\tests\test_canonical_writer.py
...F.F.....................................................................................                   [100%]
===================================================== FAILURES =====================================================
_________________ test_company_registration_ui_commit_persists_company_binding_and_fiscal_calendar _________________

monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x0000018E9D9AA600>

    def test_company_registration_ui_commit_persists_company_binding_and_fiscal_calendar(monkeypatch):
        from sqlalchemy import create_engine, select
        from sqlalchemy.orm import Session, sessionmaker

        from src.migrations.runner import MigrationRunner
        from src.models.canonical import CanonicalCompanyFiscalCalendar, CanonicalIdentityBinding
        from src.models.entity import Company, Industry

        engine = create_engine("sqlite:///:memory:")
        assert MigrationRunner(engine).upgrade() == 17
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
        ui.window = Window()

        monkeypatch.setattr(company_registration.messagebox, "showinfo", lambda *args, **kwargs: None)
        monkeypatch.setattr(company_registration.messagebox, "showerror", lambda *args, **kwargs: None)

>       ui._save()

src\tests\test_company_registration_ui.py:75:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <src.ui.company_registration.CompanyRegistrationWindow object at 0x0000018E9D9AB260>

    def _save(self) -> None:
        industry_id = self.industry_ids.get(self.industry_var.get())
        month_name = self.month_var.get()
        try:
            if industry_id is None:
                raise CompanyConfigurationError("COMPANY_INDUSTRY_REQUIRED")
            if month_name not in JALALI_MONTH_NAMES:
                raise CompanyConfigurationError("FISCAL_YEAR_START_MONTH_REQUIRED")
            session = self.session_factory()
            try:
                company = register_company(
                    session,
                    ticker=self.ticker_var.get(),
                    company_name=self.name_var.get(),
                    industry_id=industry_id,
                    codal_symbol=self.codal_var.get(),
                    national_id=self.national_id_var.get().strip() or None,
                    fiscal_year_start_month=JALALI_MONTH_NAMES.index(month_name) + 1,
                )
                session.commit()
                company_id = company.company_id
            except Exception:
                session.rollback()
                raise
            finally:
                session.close()
        except CompanyConfigurationError as exc:
            messagebox.showerror(
                "خطای ثبت شرکت", str(exc), parent=self.window,
            )
            return
        except SQLAlchemyError:
            messagebox.showerror(
                "خطا", "ثبت شرکت انجام نشد؛ تراکنش بازگردانی شد.",
                parent=self.window,
            )
            return

        messagebox.showinfo(
            "ثبت شد", f"شرکت با شناسهٔ {company_id} ثبت شد.",
            parent=self.window,
        )
>       if self.on_registered is not None:
           ^^^^^^^^^^^^^^^^^^
E       AttributeError: 'CompanyRegistrationWindow' object has no attribute 'on_registered'

src\ui\company_registration.py:146: AttributeError
__________________ test_share_history_ui_commits_start_date_and_observation_for_reopened_sessions __________________

monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x0000018EA0CFECC0>

    def test_share_history_ui_commits_start_date_and_observation_for_reopened_sessions(monkeypatch):
        from sqlalchemy import create_engine, select
        from sqlalchemy.orm import Session, sessionmaker

        from src.migrations.runner import MigrationRunner
        from src.models.canonical_share import CanonicalShareObservation, CompanySoftwareLifecycle
        from src.models.entity import Company, Industry

        engine = create_engine("sqlite:///:memory:")
        assert MigrationRunner(engine).upgrade() == 17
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

        ui = share_history.ShareHistoryWindow.__new__(share_history.ShareHistoryWindow)
        ui.session_factory = factory
        ui.companies = {"Share UI Test (SHAREUI)": company_id}
        ui.company_var = Value("Share UI Test (SHAREUI)")
        ui.start_var = Value("1404-01-01")
        ui.count_var = Value("1250000")
        ui.effective_var = Value("1404-01-01")
        ui.supersedes_var = Value("")
        ui._company_changed = lambda: None

        monkeypatch.setattr(share_history.messagebox, "showinfo", lambda *args, **kwargs: None)
        monkeypatch.setattr(share_history.messagebox, "showerror", lambda *args, **kwargs: None)

>       ui._save_start()

src\tests\test_share_history_ui.py:70:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <src.ui.share_history.ShareHistoryWindow object at 0x0000018EA0CFF770>

    def _save_start(self) -> None:
        company_id = self._selected_company_id()
        if company_id is None:
            messagebox.showerror("خطا", "ابتدا شرکت را انتخاب کنید", parent=self.window)
            return
        try:
            start = _parse_jalali(self.start_var.get())
            with self.session_factory() as session:
                result = set_company_software_use_start(
                    session, company_id=company_id, start_jalali_date=start,
                )
                session.commit()
            self.start_var.set("%04d-%02d-%02d" % result)
>           messagebox.showinfo("ثبت شد", "تاریخ شروع استفاده ذخیره شد", parent=self.window)
                                                                                ^^^^^^^^^^^
E           AttributeError: 'ShareHistoryWindow' object has no attribute 'window'

src\ui\share_history.py:189: AttributeError
============================================= short test summary info ==============================================
FAILED src/tests/test_company_registration_ui.py::test_company_registration_ui_commit_persists_company_binding_and_fiscal_calendar - AttributeError: 'CompanyRegistrationWindow' object has no attribute 'on_registered'
FAILED src/tests/test_share_history_ui.py::test_share_history_ui_commits_start_date_and_observation_for_reopened_sessions - AttributeError: 'ShareHistoryWindow' object has no attribute 'window'
2 failed, 89 passed in 13.61s