(analyzer) PS D:\winprojects\analyzer> .\.venv\Scripts\python.exe -m pytest -q src\tests\test_company_registration_ui.py src\tests\test_company_fiscal_calendar.py src\tests\test_company_fiscal_calendar_service.py src\tests\test_company_fiscal_year.py src\tests\test_approval_catalog.py src\tests\test_canonical_writer.py
........F.....F.......................................................................                        [100%]
===================================================== FAILURES =====================================================
______________________ test_fiscal_start_requires_registered_company_binding_and_is_canonical ______________________

company_session = (<sqlalchemy.orm.session.Session object at 0x00000220E228FAD0>, 1)

    def test_fiscal_start_requires_registered_company_binding_and_is_canonical(company_session):
        session, industry_id = company_session
        company = _create_company(session, industry_id)

        with pytest.raises(CompanyConfigurationError) as exc:
            set_company_fiscal_year_start_month(session, company.company_id, 1)
        assert exc.value.code == "COMPANY_IDENTITY_BINDING_MISSING"

>       _approve_company_identity(session, company)
        ^^^^^^^^^^^^^^^^^^^^^^^^^
E       NameError: name '_approve_company_identity' is not defined

src\tests\test_company_fiscal_calendar.py:107: NameError
________________________ test_register_company_rejects_already_registered_external_identity ________________________

company_session = (<sqlalchemy.orm.session.Session object at 0x00000220E2330590>, 1)

    def test_register_company_rejects_already_registered_external_identity(company_session):
        session, industry_id = company_session
        existing = _create_company(session, industry_id)
>       _approve_company_identity(session, existing)
        ^^^^^^^^^^^^^^^^^^^^^^^^^
E       NameError: name '_approve_company_identity' is not defined

src\tests\test_company_fiscal_calendar.py:235: NameError
============================================= short test summary info ==============================================
FAILED src/tests/test_company_fiscal_calendar.py::test_fiscal_start_requires_registered_company_binding_and_is_canonical - NameError: name '_approve_company_identity' is not defined
FAILED src/tests/test_company_fiscal_calendar.py::test_register_company_rejects_already_registered_external_identity - NameError: name '_approve_company_identity' is not defined
2 failed, 84 passed in 13.69s