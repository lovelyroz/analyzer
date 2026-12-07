(analyzer) PS D:\winprojects\analyzer> .\.venv\Scripts\python.exe -m pytest -q
............................................................................................................. [  4%]
............................................................................................................. [  9%]
............................................................................................................. [ 14%]
............................................................................................................. [ 19%]
............................................................................................................. [ 23%]
.......................F.F.............F..................................................................... [ 28%]
............................................................................................................. [ 33%]
............................................................................................................. [ 38%]
............................................................................................................. [ 43%]
............................................................................................................. [ 47%]
............................................................................................................. [ 52%]
............................................................................................................. [ 57%]
............................................................................................................. [ 62%]
............................................................................................................. [ 66%]
............................................................................................................. [ 71%]
............................................................................................................. [ 76%]
............................................................................................................. [ 81%]
............................................................................................................. [ 86%]
............................................................................................................. [ 90%]
............................................................................................................. [ 95%]
.............................................................................FF...............E.EE            [100%]
====================================================== ERRORS ======================================================
____________________ ERROR at setup of test_historical_v9_lineage_enforces_span_mutation_guards ____________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-185/test_historical_v9_lineage_enf0')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x0000018AA20BFB30>

    @pytest.fixture
    def historical_catalog_session(tmp_path, monkeypatch):
        engine = create_engine(f"sqlite:///{tmp_path / 'historical_template_catalog.sqlite'}")
        migrations = tuple(migration_runner._migration_list())
        monkeypatch.setattr(migration_runner, "_migration_list", lambda: migrations[:8])
        assert MigrationRunner(engine).upgrade() == 8
        with engine.begin() as connection:
            connection.execute(text(
                "INSERT INTO schema_migrations(version,name,applied_at) "
                "VALUES (9,'codal_excel_source_metadata','2026-11-07 11:15:36')"))
        monkeypatch.setattr(migration_runner, "_migration_list", lambda: migrations)
>       assert MigrationRunner(engine).upgrade() == 16
E       assert 17 == 16
E        +  where 17 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x0000018AA1FA4410>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x0000018AA1FA4410> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-185\test_historical_v9_lineage_enf0\historical_template_catalog.sqlite))

src\tests\test_template_catalog_repository.py:106: AssertionError
______________ ERROR at setup of test_historical_v9_direct_sql_cross_node_span_guards_are_behavioral _______________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-185/test_historical_v9_direct_sql_0')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x0000018AA305E390>

    @pytest.fixture
    def historical_catalog_session(tmp_path, monkeypatch):
        engine = create_engine(f"sqlite:///{tmp_path / 'historical_template_catalog.sqlite'}")
        migrations = tuple(migration_runner._migration_list())
        monkeypatch.setattr(migration_runner, "_migration_list", lambda: migrations[:8])
        assert MigrationRunner(engine).upgrade() == 8
        with engine.begin() as connection:
            connection.execute(text(
                "INSERT INTO schema_migrations(version,name,applied_at) "
                "VALUES (9,'codal_excel_source_metadata','2026-11-07 11:15:36')"))
        monkeypatch.setattr(migration_runner, "_migration_list", lambda: migrations)
>       assert MigrationRunner(engine).upgrade() == 16
E       assert 17 == 16
E        +  where 17 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x0000018AA0B05970>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x0000018AA0B05970> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-185\test_historical_v9_direct_sql_0\historical_template_catalog.sqlite))

src\tests\test_template_catalog_repository.py:106: AssertionError
_______ ERROR at setup of test_historical_v9_combined_slot_identity_mutation_is_rejected_with_inherited_span _______

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-185/test_historical_v9_combined_sl0')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x0000018AA30EE0C0>

    @pytest.fixture
    def historical_catalog_session(tmp_path, monkeypatch):
        engine = create_engine(f"sqlite:///{tmp_path / 'historical_template_catalog.sqlite'}")
        migrations = tuple(migration_runner._migration_list())
        monkeypatch.setattr(migration_runner, "_migration_list", lambda: migrations[:8])
        assert MigrationRunner(engine).upgrade() == 8
        with engine.begin() as connection:
            connection.execute(text(
                "INSERT INTO schema_migrations(version,name,applied_at) "
                "VALUES (9,'codal_excel_source_metadata','2026-11-07 11:15:36')"))
        monkeypatch.setattr(migration_runner, "_migration_list", lambda: migrations)
>       assert MigrationRunner(engine).upgrade() == 16
E       assert 17 == 16
E        +  where 17 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x0000018AA31B4320>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x0000018AA31B4320> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-185\test_historical_v9_combined_sl0\historical_template_catalog.sqlite))

src\tests\test_template_catalog_repository.py:106: AssertionError
===================================================== FAILURES =====================================================
___________________ test_migration_reaches_version_ten_without_forecast_tables_and_is_idempotent ___________________

    def test_migration_reaches_version_ten_without_forecast_tables_and_is_idempotent():
        engine = create_engine("sqlite:///:memory:")
        runner = MigrationRunner(engine)

>       assert runner.upgrade() == 13
E       assert 16 == 13
E        +  where 16 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x0000018AA1F747A0>.upgrade

src\tests\test_stage1_database_integrity.py:34: AssertionError
_____________________ test_version_seven_upgrade_removes_only_legacy_forecast_tables_and_rows ______________________

    def test_version_seven_upgrade_removes_only_legacy_forecast_tables_and_rows():
        engine = create_engine("sqlite:///:memory:")
        Base.metadata.create_all(bind=engine)
        LegacyForecastBase.metadata.create_all(bind=engine)
        with engine.begin() as connection:
            connection.execute(text("CREATE TABLE schema_migrations (version INTEGER PRIMARY KEY, name VARCHAR(200) NOT NULL, applied_at DATETIME NOT NULL)"))
            for version in range(1, 8):
                connection.execute(text("INSERT INTO schema_migrations (version, name, applied_at) VALUES (:v, :n, '2024-01-01')"), {"v": version, "n": f"migration_{version}"})
            connection.execute(text("INSERT INTO raw_financial_facts (company_id, report_version_id, period_id, raw_item_name) VALUES (1, 1, 1, 'preserve-me')"))
            connection.execute(text("INSERT INTO normalized_financial_facts (company_id, period_id, metric_id, raw_fact_id, value_irr, source_report_version_id, quality_status) VALUES (1, 1, 1, 1, 123, 1, 'VALID')"))
            connection.execute(text("INSERT INTO reports (company_id, report_type, title, financial_period_id, is_correction) VALUES (1, 'QUARTERLY', 'preserve-report', 1, 0)"))
            connection.execute(text("INSERT INTO report_versions (report_id, version_number, publication_datetime, is_current_version, is_restated) VALUES (1, 1, '2024-01-01', 1, 0)"))
            connection.execute(text("INSERT INTO share_count_history (company_id, effective_date, shares_outstanding, capital, source) VALUES (1, '2024-01-01', 1000, 1000, 'preserve-share')"))
            connection.execute(text("INSERT INTO corporate_actions (company_id, effective_date, action_type, source) VALUES (1, '2024-02-01', 'SPLIT', 'preserve-action')"))
            connection.execute(text("INSERT INTO forecast_versions (company_id, forecast_period_id, forecast_horizon, scenario, version_number, forecast_timestamp, data_cutoff_datetime, model_version, forecast_method, data_quality, baseline_method, industry_code) VALUES (1, 1, '12M', 'BASE', 1, '2024-01-01', '2023-12-31', 'V1', 'test', 'OK', 'test', 'T')"))
            forecast_id = connection.execute(text("SELECT forecast_version_id FROM forecast_versions")).scalar_one()
            connection.execute(text("INSERT INTO forecast_input_refs (forecast_version_id, fact_key) VALUES (:id, 'REV')"), {"id": forecast_id})

        runner = MigrationRunner(engine)
>       assert runner.upgrade() == 13
E       assert 16 == 13
E        +  where 16 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x0000018AA1F93830>.upgrade

src\tests\test_stage1_database_integrity.py:78: AssertionError
_________________________ test_migration_runner_upgrades_empty_database_and_is_idempotent __________________________

    def test_migration_runner_upgrades_empty_database_and_is_idempotent():
        migration_engine = create_engine("sqlite:///:memory:")
        runner = MigrationRunner(migration_engine)
        assert runner.current_version() == 0
>       assert runner.upgrade() == 13
E       assert 16 == 13
E        +  where 16 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x0000018AA23F7D70>.upgrade

src\tests\test_stage1_rules.py:262: AssertionError
______________________ test_runner_empty_upgrade_repeated_upgrade_and_single_history_entries _______________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-185/test_runner_empty_upgrade_repe0')

    def test_runner_empty_upgrade_repeated_upgrade_and_single_history_entries(tmp_path):
        empty_engine = create_engine(f"sqlite:///{tmp_path / 'empty.sqlite'}")
        runner = MigrationRunner(empty_engine)
>       assert runner.upgrade() == runner.upgrade() == 13
E       assert 16 == 13
E        +  where 16 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x0000018AA2D0F410>.upgrade

src\tests\test_task017_model_constraints.py:213: AssertionError
________________________ test_runner_recognizes_legacy_baseline_without_losing_business_row ________________________

db = Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-185\test_runner_recognizes_legacy_0\constraints.sqlite)

    def test_runner_recognizes_legacy_baseline_without_losing_business_row(db):
        with db.begin() as c:
            c.execute(text("CREATE TABLE legacy_business (id INTEGER PRIMARY KEY, payload TEXT NOT NULL)"))
            c.execute(text("INSERT INTO legacy_business VALUES (1, 'keep')"))
>       assert MigrationRunner(db).upgrade() == 13
E       assert 16 == 13
E        +  where 16 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x0000018AA2DFACC0>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x0000018AA2DFACC0> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-185\test_runner_recognizes_legacy_0\constraints.sqlite))

src\tests\test_task017_model_constraints.py:224: AssertionError
============================================= short test summary info ==============================================
FAILED src/tests/test_stage1_database_integrity.py::test_migration_reaches_version_ten_without_forecast_tables_and_is_idempotent - assert 16 == 13
FAILED src/tests/test_stage1_database_integrity.py::test_version_seven_upgrade_removes_only_legacy_forecast_tables_and_rows - assert 16 == 13
FAILED src/tests/test_stage1_rules.py::test_migration_runner_upgrades_empty_database_and_is_idempotent - assert 16 == 13
FAILED src/tests/test_task017_model_constraints.py::test_runner_empty_upgrade_repeated_upgrade_and_single_history_entries - assert 16 == 13
FAILED src/tests/test_task017_model_constraints.py::test_runner_recognizes_legacy_baseline_without_losing_business_row - assert 16 == 13
ERROR src/tests/test_template_catalog_repository.py::test_historical_v9_lineage_enforces_span_mutation_guards - assert 17 == 16
ERROR src/tests/test_template_catalog_repository.py::test_historical_v9_direct_sql_cross_node_span_guards_are_behavioral - assert 17 == 16
ERROR src/tests/test_template_catalog_repository.py::test_historical_v9_combined_slot_identity_mutation_is_rejected_with_inherited_span - assert 17 == 16
5 failed, 2270 passed, 3 errors in 52.89s