(analyzer) PS D:\winprojects\analyzer> .\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_task018_writer_20261206 src\tests\test_canonical_writer.py
EEF..E...EEEEEEEEEEEEEE                                                                                       [100%]
====================================================== ERRORS ======================================================
______________ ERROR at setup of test_synthetic_xlsx_runs_reader_match_admission_writer_and_readback _______________

tmp_path = WindowsPath('D:/winprojects/analyzer/.pytest_task018_writer_20261206/test_synthetic_xlsx_runs_reade0')

    @pytest.fixture
    def db(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'canonical.sqlite'}")

        @event.listens_for(engine, "connect")
        def enable_foreign_keys(connection, _record):
            connection.execute("PRAGMA foreign_keys=ON")

>       assert MigrationRunner(engine).upgrade() == 13
E       assert 15 == 13
E        +  where 15 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x0000029B776239E0>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x0000029B776239E0> = MigrationRunner(Engine(sqlite:///D:\winprojects\analyzer\.pytest_task018_writer_20261206\test_synthetic_xlsx_runs_reade0\canonical.sqlite))

src\tests\test_canonical_writer.py:58: AssertionError
______________ ERROR at setup of test_migration_ten_is_repeatable_and_preserves_supported_legacy_rows ______________

tmp_path = WindowsPath('D:/winprojects/analyzer/.pytest_task018_writer_20261206/test_migration_ten_is_repeatab0')

    @pytest.fixture
    def db(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'canonical.sqlite'}")

        @event.listens_for(engine, "connect")
        def enable_foreign_keys(connection, _record):
            connection.execute("PRAGMA foreign_keys=ON")

>       assert MigrationRunner(engine).upgrade() == 13
E       assert 15 == 13
E        +  where 15 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x0000029B776D22D0>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x0000029B776D22D0> = MigrationRunner(Engine(sqlite:///D:\winprojects\analyzer\.pytest_task018_writer_20261206\test_migration_ten_is_repeatab0\canonical.sqlite))

src\tests\test_canonical_writer.py:58: AssertionError
__________ ERROR at setup of test_migration_ten_adds_jalali_keys_scope_and_source_token_and_is_idempotent __________

tmp_path = WindowsPath('D:/winprojects/analyzer/.pytest_task018_writer_20261206/test_migration_ten_adds_jalali0')

    @pytest.fixture
    def db(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'canonical.sqlite'}")

        @event.listens_for(engine, "connect")
        def enable_foreign_keys(connection, _record):
            connection.execute("PRAGMA foreign_keys=ON")

>       assert MigrationRunner(engine).upgrade() == 13
E       assert 15 == 13
E        +  where 15 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x0000029B778F6300>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x0000029B778F6300> = MigrationRunner(Engine(sqlite:///D:\winprojects\analyzer\.pytest_task018_writer_20261206\test_migration_ten_adds_jalali0\canonical.sqlite))

src\tests\test_canonical_writer.py:58: AssertionError
______ ERROR at setup of test_migration_nine_enforces_unique_company_symbols_but_allows_missing_codal_symbol _______

tmp_path = WindowsPath('D:/winprojects/analyzer/.pytest_task018_writer_20261206/test_migration_nine_enforces_u0')

    @pytest.fixture
    def db(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'canonical.sqlite'}")

        @event.listens_for(engine, "connect")
        def enable_foreign_keys(connection, _record):
            connection.execute("PRAGMA foreign_keys=ON")

>       assert MigrationRunner(engine).upgrade() == 13
E       assert 15 == 13
E        +  where 15 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x0000029B778B97F0>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x0000029B778B97F0> = MigrationRunner(Engine(sqlite:///D:\winprojects\analyzer\.pytest_task018_writer_20261206\test_migration_nine_enforces_u0\canonical.sqlite))

src\tests\test_canonical_writer.py:58: AssertionError
_______________ ERROR at setup of test_writer_persists_jalali_ytd_integer_fact_and_exact_provenance ________________

tmp_path = WindowsPath('D:/winprojects/analyzer/.pytest_task018_writer_20261206/test_writer_persists_jalali_yt0')

    @pytest.fixture
    def db(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'canonical.sqlite'}")

        @event.listens_for(engine, "connect")
        def enable_foreign_keys(connection, _record):
            connection.execute("PRAGMA foreign_keys=ON")

>       assert MigrationRunner(engine).upgrade() == 13
E       assert 15 == 13
E        +  where 15 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x0000029B77927140>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x0000029B77927140> = MigrationRunner(Engine(sqlite:///D:\winprojects\analyzer\.pytest_task018_writer_20261206\test_writer_persists_jalali_yt0\canonical.sqlite))

src\tests\test_canonical_writer.py:58: AssertionError
________________ ERROR at setup of test_writer_rejects_impossible_jalali_date_without_partial_rows _________________

tmp_path = WindowsPath('D:/winprojects/analyzer/.pytest_task018_writer_20261206/test_writer_rejects_impossible0')

    @pytest.fixture
    def db(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'canonical.sqlite'}")

        @event.listens_for(engine, "connect")
        def enable_foreign_keys(connection, _record):
            connection.execute("PRAGMA foreign_keys=ON")

>       assert MigrationRunner(engine).upgrade() == 13
E       assert 15 == 13
E        +  where 15 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x0000029B778F4A40>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x0000029B778F4A40> = MigrationRunner(Engine(sqlite:///D:\winprojects\analyzer\.pytest_task018_writer_20261206\test_writer_rejects_impossible0\canonical.sqlite))

src\tests\test_canonical_writer.py:58: AssertionError
_____________ ERROR at setup of test_monthly_activity_ytd_is_not_subject_to_periodic_quarter_alignment _____________

tmp_path = WindowsPath('D:/winprojects/analyzer/.pytest_task018_writer_20261206/test_monthly_activity_ytd_is_n0')

    @pytest.fixture
    def db(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'canonical.sqlite'}")

        @event.listens_for(engine, "connect")
        def enable_foreign_keys(connection, _record):
            connection.execute("PRAGMA foreign_keys=ON")

>       assert MigrationRunner(engine).upgrade() == 13
E       assert 15 == 13
E        +  where 15 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x0000029B778424E0>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x0000029B778424E0> = MigrationRunner(Engine(sqlite:///D:\winprojects\analyzer\.pytest_task018_writer_20261206\test_monthly_activity_ytd_is_n0\canonical.sqlite))

src\tests\test_canonical_writer.py:58: AssertionError
___________ ERROR at setup of test_periodic_financial_ytd_still_requires_three_six_nine_or_twelve_months ___________

tmp_path = WindowsPath('D:/winprojects/analyzer/.pytest_task018_writer_20261206/test_periodic_financial_ytd_st0')

    @pytest.fixture
    def db(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'canonical.sqlite'}")

        @event.listens_for(engine, "connect")
        def enable_foreign_keys(connection, _record):
            connection.execute("PRAGMA foreign_keys=ON")

>       assert MigrationRunner(engine).upgrade() == 13
E       assert 15 == 13
E        +  where 15 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x0000029B778B4710>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x0000029B778B4710> = MigrationRunner(Engine(sqlite:///D:\winprojects\analyzer\.pytest_task018_writer_20261206\test_periodic_financial_ytd_st0\canonical.sqlite))

src\tests\test_canonical_writer.py:58: AssertionError
_____________ ERROR at setup of test_writer_accepts_explicit_non_calendar_fiscal_start_and_ytd_period ______________

tmp_path = WindowsPath('D:/winprojects/analyzer/.pytest_task018_writer_20261206/test_writer_accepts_explicit_n0')

    @pytest.fixture
    def db(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'canonical.sqlite'}")

        @event.listens_for(engine, "connect")
        def enable_foreign_keys(connection, _record):
            connection.execute("PRAGMA foreign_keys=ON")

>       assert MigrationRunner(engine).upgrade() == 13
E       assert 15 == 13
E        +  where 15 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x0000029B77850CB0>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x0000029B77850CB0> = MigrationRunner(Engine(sqlite:///D:\winprojects\analyzer\.pytest_task018_writer_20261206\test_writer_accepts_explicit_n0\canonical.sqlite))

src\tests\test_canonical_writer.py:58: AssertionError
_______________ ERROR at setup of test_writer_persists_only_approved_blank_zero_fallback_as_fallback _______________

tmp_path = WindowsPath('D:/winprojects/analyzer/.pytest_task018_writer_20261206/test_writer_persists_only_appr0')

    @pytest.fixture
    def db(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'canonical.sqlite'}")

        @event.listens_for(engine, "connect")
        def enable_foreign_keys(connection, _record):
            connection.execute("PRAGMA foreign_keys=ON")

>       assert MigrationRunner(engine).upgrade() == 13
E       assert 15 == 13
E        +  where 15 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x0000029B77851F70>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x0000029B77851F70> = MigrationRunner(Engine(sqlite:///D:\winprojects\analyzer\.pytest_task018_writer_20261206\test_writer_persists_only_appr0\canonical.sqlite))

src\tests\test_canonical_writer.py:58: AssertionError
____________ ERROR at setup of test_identical_version_replay_is_duplicate_and_changed_payload_conflicts ____________

tmp_path = WindowsPath('D:/winprojects/analyzer/.pytest_task018_writer_20261206/test_identical_version_replay_0')

    @pytest.fixture
    def db(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'canonical.sqlite'}")

        @event.listens_for(engine, "connect")
        def enable_foreign_keys(connection, _record):
            connection.execute("PRAGMA foreign_keys=ON")

>       assert MigrationRunner(engine).upgrade() == 13
E       assert 15 == 13
E        +  where 15 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x0000029B778B58B0>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x0000029B778B58B0> = MigrationRunner(Engine(sqlite:///D:\winprojects\analyzer\.pytest_task018_writer_20261206\test_identical_version_replay_0\canonical.sqlite))

src\tests\test_canonical_writer.py:58: AssertionError
_____________ ERROR at setup of test_correction_appends_a_report_version_and_pit_uses_publication_time _____________

tmp_path = WindowsPath('D:/winprojects/analyzer/.pytest_task018_writer_20261206/test_correction_appends_a_repo0')

    @pytest.fixture
    def db(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'canonical.sqlite'}")

        @event.listens_for(engine, "connect")
        def enable_foreign_keys(connection, _record):
            connection.execute("PRAGMA foreign_keys=ON")

>       assert MigrationRunner(engine).upgrade() == 13
E       assert 15 == 13
E        +  where 15 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x0000029B77841070>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x0000029B77841070> = MigrationRunner(Engine(sqlite:///D:\winprojects\analyzer\.pytest_task018_writer_20261206\test_correction_appends_a_repo0\canonical.sqlite))

src\tests\test_canonical_writer.py:58: AssertionError
________ ERROR at setup of test_pit_quality_order_prefers_audited_initial_over_later_unaudited_restatement _________

tmp_path = WindowsPath('D:/winprojects/analyzer/.pytest_task018_writer_20261206/test_pit_quality_order_prefers0')

    @pytest.fixture
    def db(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'canonical.sqlite'}")

        @event.listens_for(engine, "connect")
        def enable_foreign_keys(connection, _record):
            connection.execute("PRAGMA foreign_keys=ON")

>       assert MigrationRunner(engine).upgrade() == 13
E       assert 15 == 13
E        +  where 15 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x0000029B778F4FE0>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x0000029B778F4FE0> = MigrationRunner(Engine(sqlite:///D:\winprojects\analyzer\.pytest_task018_writer_20261206\test_pit_quality_order_prefers0\canonical.sqlite))

src\tests\test_canonical_writer.py:58: AssertionError
_________________ ERROR at setup of test_canonical_read_query_supports_explicit_report_type_filter _________________

tmp_path = WindowsPath('D:/winprojects/analyzer/.pytest_task018_writer_20261206/test_canonical_read_query_supp0')

    @pytest.fixture
    def db(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'canonical.sqlite'}")

        @event.listens_for(engine, "connect")
        def enable_foreign_keys(connection, _record):
            connection.execute("PRAGMA foreign_keys=ON")

>       assert MigrationRunner(engine).upgrade() == 13
E       assert 15 == 13
E        +  where 15 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x0000029B77925C40>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x0000029B77925C40> = MigrationRunner(Engine(sqlite:///D:\winprojects\analyzer\.pytest_task018_writer_20261206\test_canonical_read_query_supp0\canonical.sqlite))

src\tests\test_canonical_writer.py:58: AssertionError
___________ ERROR at setup of test_stage5_loader_requires_approved_company_calendar_and_metric_bindings ____________

tmp_path = WindowsPath('D:/winprojects/analyzer/.pytest_task018_writer_20261206/test_stage5_loader_requires_ap0')

    @pytest.fixture
    def db(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'canonical.sqlite'}")

        @event.listens_for(engine, "connect")
        def enable_foreign_keys(connection, _record):
            connection.execute("PRAGMA foreign_keys=ON")

>       assert MigrationRunner(engine).upgrade() == 13
E       assert 15 == 13
E        +  where 15 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x0000029B7788F6E0>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x0000029B7788F6E0> = MigrationRunner(Engine(sqlite:///D:\winprojects\analyzer\.pytest_task018_writer_20261206\test_stage5_loader_requires_ap0\canonical.sqlite))

src\tests\test_canonical_writer.py:58: AssertionError
____________________ ERROR at setup of test_invalid_fact_rolls_back_entire_report_version_batch ____________________

tmp_path = WindowsPath('D:/winprojects/analyzer/.pytest_task018_writer_20261206/test_invalid_fact_rolls_back_e0')

    @pytest.fixture
    def db(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'canonical.sqlite'}")

        @event.listens_for(engine, "connect")
        def enable_foreign_keys(connection, _record):
            connection.execute("PRAGMA foreign_keys=ON")

>       assert MigrationRunner(engine).upgrade() == 13
E       assert 15 == 13
E        +  where 15 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x0000029B7788DD00>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x0000029B7788DD00> = MigrationRunner(Engine(sqlite:///D:\winprojects\analyzer\.pytest_task018_writer_20261206\test_invalid_fact_rolls_back_e0\canonical.sqlite))

src\tests\test_canonical_writer.py:58: AssertionError
______ ERROR at setup of test_database_fact_identity_and_value_state_constraints_reject_null_dimension_bypass ______

tmp_path = WindowsPath('D:/winprojects/analyzer/.pytest_task018_writer_20261206/test_database_fact_identity_an0')

    @pytest.fixture
    def db(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'canonical.sqlite'}")

        @event.listens_for(engine, "connect")
        def enable_foreign_keys(connection, _record):
            connection.execute("PRAGMA foreign_keys=ON")

>       assert MigrationRunner(engine).upgrade() == 13
E       assert 15 == 13
E        +  where 15 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x0000029B7788DAF0>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x0000029B7788DAF0> = MigrationRunner(Engine(sqlite:///D:\winprojects\analyzer\.pytest_task018_writer_20261206\test_database_fact_identity_an0\canonical.sqlite))

src\tests\test_canonical_writer.py:58: AssertionError
===================================================== FAILURES =====================================================
___________________________ test_supported_v8_database_receives_additive_migration_nine ____________________________

monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x0000029B778424B0>
tmp_path = WindowsPath('D:/winprojects/analyzer/.pytest_task018_writer_20261206/test_supported_v8_database_rec0')

    def test_supported_v8_database_receives_additive_migration_nine(monkeypatch, tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'supported-v8.sqlite'}")
        migrations = tuple(migration_runner._migration_list())
        monkeypatch.setattr(migration_runner, "_migration_list", lambda: migrations[:8])
        assert MigrationRunner(engine).upgrade() == 8
        with engine.begin() as connection:
            connection.execute(text("CREATE TABLE legacy_sentinel (id INTEGER PRIMARY KEY, payload TEXT NOT NULL)"))
            connection.execute(text("INSERT INTO legacy_sentinel VALUES (1, 'preserve')"))
        monkeypatch.setattr(migration_runner, "_migration_list", lambda: migrations)
>       assert MigrationRunner(engine).upgrade() == 13
E       assert 15 == 13
E        +  where 15 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x0000029B75F3BD10>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x0000029B75F3BD10> = MigrationRunner(Engine(sqlite:///D:\winprojects\analyzer\.pytest_task018_writer_20261206\test_supported_v8_database_rec0\supported-v8.sqlite))

src\tests\test_canonical_writer.py:335: AssertionError
============================================= short test summary info ==============================================
FAILED src/tests/test_canonical_writer.py::test_supported_v8_database_receives_additive_migration_nine - assert 15 == 13
ERROR src/tests/test_canonical_writer.py::test_synthetic_xlsx_runs_reader_match_admission_writer_and_readback - assert 15 == 13
ERROR src/tests/test_canonical_writer.py::test_migration_ten_is_repeatable_and_preserves_supported_legacy_rows - assert 15 == 13
ERROR src/tests/test_canonical_writer.py::test_migration_ten_adds_jalali_keys_scope_and_source_token_and_is_idempotent - assert 15 == 13
ERROR src/tests/test_canonical_writer.py::test_migration_nine_enforces_unique_company_symbols_but_allows_missing_codal_symbol - assert 15 == 13
ERROR src/tests/test_canonical_writer.py::test_writer_persists_jalali_ytd_integer_fact_and_exact_provenance - assert 15 == 13
ERROR src/tests/test_canonical_writer.py::test_writer_rejects_impossible_jalali_date_without_partial_rows - assert 15 == 13
ERROR src/tests/test_canonical_writer.py::test_monthly_activity_ytd_is_not_subject_to_periodic_quarter_alignment - assert 15 == 13
ERROR src/tests/test_canonical_writer.py::test_periodic_financial_ytd_still_requires_three_six_nine_or_twelve_months - assert 15 == 13
ERROR src/tests/test_canonical_writer.py::test_writer_accepts_explicit_non_calendar_fiscal_start_and_ytd_period - assert 15 == 13
ERROR src/tests/test_canonical_writer.py::test_writer_persists_only_approved_blank_zero_fallback_as_fallback - assert 15 == 13
ERROR src/tests/test_canonical_writer.py::test_identical_version_replay_is_duplicate_and_changed_payload_conflicts - assert 15 == 13
ERROR src/tests/test_canonical_writer.py::test_correction_appends_a_report_version_and_pit_uses_publication_time - assert 15 == 13
ERROR src/tests/test_canonical_writer.py::test_pit_quality_order_prefers_audited_initial_over_later_unaudited_restatement - assert 15 == 13
ERROR src/tests/test_canonical_writer.py::test_canonical_read_query_supports_explicit_report_type_filter - assert 15 == 13
ERROR src/tests/test_canonical_writer.py::test_stage5_loader_requires_approved_company_calendar_and_metric_bindings - assert 15 == 13
ERROR src/tests/test_canonical_writer.py::test_invalid_fact_rolls_back_entire_report_version_batch - assert 15 == 13
ERROR src/tests/test_canonical_writer.py::test_database_fact_identity_and_value_state_constraints_reject_null_dimension_bypass - assert 15 == 13
1 failed, 5 passed, 17 errors in 600.24s (0:10:00)