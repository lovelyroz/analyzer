(analyzer) PS D:\winprojects\analyzer> .\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_wave_w2 src\tests\test_task017_model_constraints.py src\tests\test_stage1_database_integrity.py src\tests\test_historical_v9_recovery_lineage.py src\tests\test_migration_12_constraints.py src\tests\test_schema_integrity_parity.py src\tests\test_company_registration_ui.py src\tests\test_company_fiscal_calendar_service.py src\tests\test_company_fiscal_calendar.py src\tests\test_company_fiscal_year.py src\tests\test_canonical_writer.py src\tests\test_excel_adapter.py src\tests\test_excel_canonical_ingestion_integration.py src\tests\test_excel_canonical_input.py src\tests\test_excel_source_reader.py src\tests\test_excel_template_catalog.py src\tests\test_excel_template_matching.py src\tests\test_canonical_ingestion_admission.py src\tests\test_template_catalog_repository.py src\tests\test_stage1_database_architecture.py
............................................................................................................. [ 33%]
.......F..................................................................................................... [ 67%]
..........................................................................................................    [100%]
===================================================== FAILURES =====================================================
_________________ test_company_registration_ui_commit_persists_company_binding_and_fiscal_calendar _________________

monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001B5384BF140>

    def test_company_registration_ui_commit_persists_company_binding_and_fiscal_calendar(monkeypatch):
        from sqlalchemy import create_engine, select
        from sqlalchemy.orm import Session, sessionmaker

        from src.migrations.runner import MigrationRunner
        from src.models.canonical import CanonicalCompanyFiscalCalendar, CanonicalIdentityBinding
        from src.models.entity import Company, Industry

        engine = create_engine("sqlite:///:memory:")
>       assert MigrationRunner(engine).upgrade() == 17
E       AssertionError: assert 19 == 17
E        +  where 19 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001B5386A4D70>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001B5386A4D70> = <class 'src.migrations.runner.MigrationRunner'>(Engine(sqlite:///:memory:))

src\tests\test_company_registration_ui.py:39: AssertionError
============================================= short test summary info ==============================================
FAILED src/tests/test_company_registration_ui.py::test_company_registration_ui_commit_persists_company_binding_and_fiscal_calendar - AssertionError: assert 19 == 17
1 failed, 323 passed in 4613.62s (1:16:53)