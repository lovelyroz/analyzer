(analyzer) PS D:\winprojects\analyzer> .\.venv\Scripts\python.exe -m pytest -q src\tests\test_company_fiscal_year.py src\tests\test_company_fiscal_calendar_service.py src\tests\test_canonical_writer.py
.............F........EEF..E...EEEEEEEEEEEEEEEEEEEEEEEEEEE                                                    [100%]
====================================================== ERRORS ======================================================
______________ ERROR at setup of test_synthetic_xlsx_runs_reader_match_admission_writer_and_readback _______________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-201/test_synthetic_xlsx_runs_reade0')

    @pytest.fixture
    def db(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'canonical.sqlite'}")

        @event.listens_for(engine, "connect")
        def enable_foreign_keys(connection, _record):
            connection.execute("PRAGMA foreign_keys=ON")

>       assert MigrationRunner(engine).upgrade() == 17
E       assert 18 == 17
E        +  where 18 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x0000019A2D2B2F30>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x0000019A2D2B2F30> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-201\test_synthetic_xlsx_runs_reade0\canonical.sqlite))

src\tests\test_canonical_writer.py:64: AssertionError
______________ ERROR at setup of test_migration_ten_is_repeatable_and_preserves_supported_legacy_rows ______________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-201/test_migration_ten_is_repeatab0')

    @pytest.fixture
    def db(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'canonical.sqlite'}")

        @event.listens_for(engine, "connect")
        def enable_foreign_keys(connection, _record):
            connection.execute("PRAGMA foreign_keys=ON")

>       assert MigrationRunner(engine).upgrade() == 17
E       assert 18 == 17
E        +  where 18 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x0000019A2D36F920>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x0000019A2D36F920> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-201\test_migration_ten_is_repeatab0\canonical.sqlite))

src\tests\test_canonical_writer.py:64: AssertionError
__________ ERROR at setup of test_migration_ten_adds_jalali_keys_scope_and_source_token_and_is_idempotent __________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-201/test_migration_ten_adds_jalali0')

    @pytest.fixture
    def db(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'canonical.sqlite'}")

        @event.listens_for(engine, "connect")
        def enable_foreign_keys(connection, _record):
            connection.execute("PRAGMA foreign_keys=ON")

>       assert MigrationRunner(engine).upgrade() == 17
E       assert 18 == 17
E        +  where 18 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x0000019A2DB31880>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x0000019A2DB31880> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-201\test_migration_ten_adds_jalali0\canonical.sqlite))

src\tests\test_canonical_writer.py:64: AssertionError
______ ERROR at setup of test_migration_nine_enforces_unique_company_symbols_but_allows_missing_codal_symbol _______

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-201/test_migration_nine_enforces_u0')

    @pytest.fixture
    def db(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'canonical.sqlite'}")

        @event.listens_for(engine, "connect")
        def enable_foreign_keys(connection, _record):
            connection.execute("PRAGMA foreign_keys=ON")

>       assert MigrationRunner(engine).upgrade() == 17
E       assert 18 == 17
E        +  where 18 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x0000019A2DA77A70>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x0000019A2DA77A70> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-201\test_migration_nine_enforces_u0\canonical.sqlite))

src\tests\test_canonical_writer.py:64: AssertionError
__________ ERROR at setup of test_shared_bank_template_root_is_industry_scoped_and_unique_per_report_type __________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-201/test_shared_bank_template_root0')

    @pytest.fixture
    def db(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'canonical.sqlite'}")

        @event.listens_for(engine, "connect")
        def enable_foreign_keys(connection, _record):
            connection.execute("PRAGMA foreign_keys=ON")

>       assert MigrationRunner(engine).upgrade() == 17
E       assert 18 == 17
E        +  where 18 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x0000019A2D2FA270>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x0000019A2D2FA270> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-201\test_shared_bank_template_root0\canonical.sqlite))

src\tests\test_canonical_writer.py:64: AssertionError
_________________ ERROR at setup of test_shared_bank_template_approval_trigger_uses_industry_scope _________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-201/test_shared_bank_template_appr0')

    @pytest.fixture
    def db(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'canonical.sqlite'}")

        @event.listens_for(engine, "connect")
        def enable_foreign_keys(connection, _record):
            connection.execute("PRAGMA foreign_keys=ON")

>       assert MigrationRunner(engine).upgrade() == 17
E       assert 18 == 17
E        +  where 18 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x0000019A2DA98C50>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x0000019A2DA98C50> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-201\test_shared_bank_template_appr0\canonical.sqlite))

src\tests\test_canonical_writer.py:64: AssertionError
_________________ ERROR at setup of test_same_shared_bank_template_version_resolves_for_two_banks __________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-201/test_same_shared_bank_template0')

    @pytest.fixture
    def db(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'canonical.sqlite'}")

        @event.listens_for(engine, "connect")
        def enable_foreign_keys(connection, _record):
            connection.execute("PRAGMA foreign_keys=ON")

>       assert MigrationRunner(engine).upgrade() == 17
E       assert 18 == 17
E        +  where 18 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x0000019A2DAA8680>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x0000019A2DAA8680> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-201\test_same_shared_bank_template0\canonical.sqlite))

src\tests\test_canonical_writer.py:64: AssertionError
___________ ERROR at setup of test_writer_keeps_company_identity_while_reusing_one_bank_template_version ___________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-201/test_writer_keeps_company_iden0')

    @pytest.fixture
    def db(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'canonical.sqlite'}")

        @event.listens_for(engine, "connect")
        def enable_foreign_keys(connection, _record):
            connection.execute("PRAGMA foreign_keys=ON")

>       assert MigrationRunner(engine).upgrade() == 17
E       assert 18 == 17
E        +  where 18 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x0000019A2DAA9670>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x0000019A2DAA9670> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-201\test_writer_keeps_company_iden0\canonical.sqlite))

src\tests\test_canonical_writer.py:64: AssertionError
_______________ ERROR at setup of test_writer_persists_jalali_ytd_integer_fact_and_exact_provenance ________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-201/test_writer_persists_jalali_yt0')

    @pytest.fixture
    def db(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'canonical.sqlite'}")

        @event.listens_for(engine, "connect")
        def enable_foreign_keys(connection, _record):
            connection.execute("PRAGMA foreign_keys=ON")

>       assert MigrationRunner(engine).upgrade() == 17
E       assert 18 == 17
E        +  where 18 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x0000019A2DA99EE0>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x0000019A2DA99EE0> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-201\test_writer_persists_jalali_yt0\canonical.sqlite))

src\tests\test_canonical_writer.py:64: AssertionError
________________ ERROR at setup of test_writer_rejects_impossible_jalali_date_without_partial_rows _________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-201/test_writer_rejects_impossible0')

    @pytest.fixture
    def db(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'canonical.sqlite'}")

        @event.listens_for(engine, "connect")
        def enable_foreign_keys(connection, _record):
            connection.execute("PRAGMA foreign_keys=ON")

>       assert MigrationRunner(engine).upgrade() == 17
E       assert 18 == 17
E        +  where 18 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x0000019A2DA74DA0>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x0000019A2DA74DA0> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-201\test_writer_rejects_impossible0\canonical.sqlite))

src\tests\test_canonical_writer.py:64: AssertionError
_____________ ERROR at setup of test_monthly_activity_ytd_is_not_subject_to_periodic_quarter_alignment _____________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-201/test_monthly_activity_ytd_is_n0')

    @pytest.fixture
    def db(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'canonical.sqlite'}")

        @event.listens_for(engine, "connect")
        def enable_foreign_keys(connection, _record):
            connection.execute("PRAGMA foreign_keys=ON")

>       assert MigrationRunner(engine).upgrade() == 17
E       assert 18 == 17
E        +  where 18 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x0000019A2DA760C0>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x0000019A2DA760C0> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-201\test_monthly_activity_ytd_is_n0\canonical.sqlite))

src\tests\test_canonical_writer.py:64: AssertionError
______________ ERROR at setup of test_monthly_activity_ytd_rejects_start_outside_company_fiscal_month ______________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-201/test_monthly_activity_ytd_reje0')

    @pytest.fixture
    def db(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'canonical.sqlite'}")

        @event.listens_for(engine, "connect")
        def enable_foreign_keys(connection, _record):
            connection.execute("PRAGMA foreign_keys=ON")

>       assert MigrationRunner(engine).upgrade() == 17
E       assert 18 == 17
E        +  where 18 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x0000019A2DAC01A0>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x0000019A2DAC01A0> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-201\test_monthly_activity_ytd_reje0\canonical.sqlite))

src\tests\test_canonical_writer.py:64: AssertionError
_____________ ERROR at setup of test_monthly_activity_ytd_rejects_period_crossing_company_fiscal_year ______________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-201/test_monthly_activity_ytd_reje1')

    @pytest.fixture
    def db(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'canonical.sqlite'}")

        @event.listens_for(engine, "connect")
        def enable_foreign_keys(connection, _record):
            connection.execute("PRAGMA foreign_keys=ON")

>       assert MigrationRunner(engine).upgrade() == 17
E       assert 18 == 17
E        +  where 18 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x0000019A2DA95370>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x0000019A2DA95370> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-201\test_monthly_activity_ytd_reje1\canonical.sqlite))

src\tests\test_canonical_writer.py:64: AssertionError
_____________ ERROR at setup of test_monthly_activity_ytd_fails_closed_without_company_fiscal_calendar _____________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-201/test_monthly_activity_ytd_fail0')

    @pytest.fixture
    def db(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'canonical.sqlite'}")

        @event.listens_for(engine, "connect")
        def enable_foreign_keys(connection, _record):
            connection.execute("PRAGMA foreign_keys=ON")

>       assert MigrationRunner(engine).upgrade() == 17
E       assert 18 == 17
E        +  where 18 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x0000019A2DA95610>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x0000019A2DA95610> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-201\test_monthly_activity_ytd_fail0\canonical.sqlite))

src\tests\test_canonical_writer.py:64: AssertionError
___________ ERROR at setup of test_periodic_financial_ytd_still_requires_three_six_nine_or_twelve_months ___________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-201/test_periodic_financial_ytd_st0')

    @pytest.fixture
    def db(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'canonical.sqlite'}")

        @event.listens_for(engine, "connect")
        def enable_foreign_keys(connection, _record):
            connection.execute("PRAGMA foreign_keys=ON")

>       assert MigrationRunner(engine).upgrade() == 17
E       assert 18 == 17
E        +  where 18 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x0000019A2DB0B200>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x0000019A2DB0B200> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-201\test_periodic_financial_ytd_st0\canonical.sqlite))

src\tests\test_canonical_writer.py:64: AssertionError
_____________ ERROR at setup of test_writer_accepts_explicit_non_calendar_fiscal_start_and_ytd_period ______________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-201/test_writer_accepts_explicit_n0')

    @pytest.fixture
    def db(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'canonical.sqlite'}")

        @event.listens_for(engine, "connect")
        def enable_foreign_keys(connection, _record):
            connection.execute("PRAGMA foreign_keys=ON")

>       assert MigrationRunner(engine).upgrade() == 17
E       assert 18 == 17
E        +  where 18 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x0000019A2DB0B950>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x0000019A2DB0B950> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-201\test_writer_accepts_explicit_n0\canonical.sqlite))

src\tests\test_canonical_writer.py:64: AssertionError
_______________ ERROR at setup of test_writer_persists_only_approved_blank_zero_fallback_as_fallback _______________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-201/test_writer_persists_only_appr0')

    @pytest.fixture
    def db(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'canonical.sqlite'}")

        @event.listens_for(engine, "connect")
        def enable_foreign_keys(connection, _record):
            connection.execute("PRAGMA foreign_keys=ON")

>       assert MigrationRunner(engine).upgrade() == 17
E       assert 18 == 17
E        +  where 18 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x0000019A2DAB0230>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x0000019A2DAB0230> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-201\test_writer_persists_only_appr0\canonical.sqlite))

src\tests\test_canonical_writer.py:64: AssertionError
____________ ERROR at setup of test_identical_version_replay_is_duplicate_and_changed_payload_conflicts ____________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-201/test_identical_version_replay_0')

    @pytest.fixture
    def db(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'canonical.sqlite'}")

        @event.listens_for(engine, "connect")
        def enable_foreign_keys(connection, _record):
            connection.execute("PRAGMA foreign_keys=ON")

>       assert MigrationRunner(engine).upgrade() == 17
E       assert 18 == 17
E        +  where 18 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x0000019A2DA9B8F0>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x0000019A2DA9B8F0> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-201\test_identical_version_replay_0\canonical.sqlite))

src\tests\test_canonical_writer.py:64: AssertionError
_____________ ERROR at setup of test_correction_appends_a_report_version_and_pit_uses_publication_time _____________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-201/test_correction_appends_a_repo0')

    @pytest.fixture
    def db(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'canonical.sqlite'}")

        @event.listens_for(engine, "connect")
        def enable_foreign_keys(connection, _record):
            connection.execute("PRAGMA foreign_keys=ON")

>       assert MigrationRunner(engine).upgrade() == 17
E       assert 18 == 17
E        +  where 18 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x0000019A2DAB8DA0>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x0000019A2DAB8DA0> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-201\test_correction_appends_a_repo0\canonical.sqlite))

src\tests\test_canonical_writer.py:64: AssertionError
________ ERROR at setup of test_pit_quality_order_prefers_audited_initial_over_later_unaudited_restatement _________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-201/test_pit_quality_order_prefers0')

    @pytest.fixture
    def db(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'canonical.sqlite'}")

        @event.listens_for(engine, "connect")
        def enable_foreign_keys(connection, _record):
            connection.execute("PRAGMA foreign_keys=ON")

>       assert MigrationRunner(engine).upgrade() == 17
E       assert 18 == 17
E        +  where 18 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x0000019A2DAB8080>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x0000019A2DAB8080> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-201\test_pit_quality_order_prefers0\canonical.sqlite))

src\tests\test_canonical_writer.py:64: AssertionError
__________________ ERROR at setup of test_canonical_query_fails_closed_on_unresolved_version_tie ___________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-201/test_canonical_query_fails_clo0')

    @pytest.fixture
    def db(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'canonical.sqlite'}")

        @event.listens_for(engine, "connect")
        def enable_foreign_keys(connection, _record):
            connection.execute("PRAGMA foreign_keys=ON")

>       assert MigrationRunner(engine).upgrade() == 17
E       assert 18 == 17
E        +  where 18 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x0000019A2DA98DD0>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x0000019A2DA98DD0> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-201\test_canonical_query_fails_clo0\canonical.sqlite))

src\tests\test_canonical_writer.py:64: AssertionError
______________ ERROR at setup of test_generate_forecast_runs_real_canonical_query_adapter_and_service ______________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-201/test_generate_forecast_runs_re0')

    @pytest.fixture
    def db(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'canonical.sqlite'}")

        @event.listens_for(engine, "connect")
        def enable_foreign_keys(connection, _record):
            connection.execute("PRAGMA foreign_keys=ON")

>       assert MigrationRunner(engine).upgrade() == 17
E       assert 18 == 17
E        +  where 18 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x0000019A2DAB3F50>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x0000019A2DAB3F50> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-201\test_generate_forecast_runs_re0\canonical.sqlite))

src\tests\test_canonical_writer.py:64: AssertionError
_________________ ERROR at setup of test_canonical_read_query_supports_explicit_report_type_filter _________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-201/test_canonical_read_query_supp0')

    @pytest.fixture
    def db(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'canonical.sqlite'}")

        @event.listens_for(engine, "connect")
        def enable_foreign_keys(connection, _record):
            connection.execute("PRAGMA foreign_keys=ON")

>       assert MigrationRunner(engine).upgrade() == 17
E       assert 18 == 17
E        +  where 18 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x0000019A2DB0BE90>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x0000019A2DB0BE90> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-201\test_canonical_read_query_supp0\canonical.sqlite))

src\tests\test_canonical_writer.py:64: AssertionError
___________ ERROR at setup of test_stage5_loader_requires_approved_company_calendar_and_metric_bindings ____________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-201/test_stage5_loader_requires_ap0')

    @pytest.fixture
    def db(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'canonical.sqlite'}")

        @event.listens_for(engine, "connect")
        def enable_foreign_keys(connection, _record):
            connection.execute("PRAGMA foreign_keys=ON")

>       assert MigrationRunner(engine).upgrade() == 17
E       assert 18 == 17
E        +  where 18 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x0000019A2DB0AD50>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x0000019A2DB0AD50> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-201\test_stage5_loader_requires_ap0\canonical.sqlite))

src\tests\test_canonical_writer.py:64: AssertionError
____________________ ERROR at setup of test_invalid_fact_rolls_back_entire_report_version_batch ____________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-201/test_invalid_fact_rolls_back_e0')

    @pytest.fixture
    def db(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'canonical.sqlite'}")

        @event.listens_for(engine, "connect")
        def enable_foreign_keys(connection, _record):
            connection.execute("PRAGMA foreign_keys=ON")

>       assert MigrationRunner(engine).upgrade() == 17
E       assert 18 == 17
E        +  where 18 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x0000019A2DA9C950>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x0000019A2DA9C950> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-201\test_invalid_fact_rolls_back_e0\canonical.sqlite))

src\tests\test_canonical_writer.py:64: AssertionError
______ ERROR at setup of test_database_fact_identity_and_value_state_constraints_reject_null_dimension_bypass ______

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-201/test_database_fact_identity_an0')

    @pytest.fixture
    def db(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'canonical.sqlite'}")

        @event.listens_for(engine, "connect")
        def enable_foreign_keys(connection, _record):
            connection.execute("PRAGMA foreign_keys=ON")

>       assert MigrationRunner(engine).upgrade() == 17
E       assert 18 == 17
E        +  where 18 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x0000019A2DA9CDD0>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x0000019A2DA9CDD0> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-201\test_database_fact_identity_an0\canonical.sqlite))

src\tests\test_canonical_writer.py:64: AssertionError
__________________ ERROR at setup of test_writer_scales_only_monetary_metrics_and_records_policy ___________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-201/test_writer_scales_only_moneta0')

    @pytest.fixture
    def db(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'canonical.sqlite'}")

        @event.listens_for(engine, "connect")
        def enable_foreign_keys(connection, _record):
            connection.execute("PRAGMA foreign_keys=ON")

>       assert MigrationRunner(engine).upgrade() == 17
E       assert 18 == 17
E        +  where 18 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x0000019A2DAC2930>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x0000019A2DAC2930> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-201\test_writer_scales_only_moneta0\canonical.sqlite))

src\tests\test_canonical_writer.py:64: AssertionError
____________ ERROR at setup of test_writer_rejects_unknown_metric_value_type_and_scaled_int64_overflow _____________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-201/test_writer_rejects_unknown_me0')

    @pytest.fixture
    def db(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'canonical.sqlite'}")

        @event.listens_for(engine, "connect")
        def enable_foreign_keys(connection, _record):
            connection.execute("PRAGMA foreign_keys=ON")

>       assert MigrationRunner(engine).upgrade() == 17
E       assert 18 == 17
E        +  where 18 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x0000019A2DB08500>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x0000019A2DB08500> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-201\test_writer_rejects_unknown_me0\canonical.sqlite))

src\tests\test_canonical_writer.py:64: AssertionError
_____________ ERROR at setup of test_database_rejects_conversion_policy_inconsistent_with_metric_type ______________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-201/test_database_rejects_conversi0')

    @pytest.fixture
    def db(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'canonical.sqlite'}")

        @event.listens_for(engine, "connect")
        def enable_foreign_keys(connection, _record):
            connection.execute("PRAGMA foreign_keys=ON")

>       assert MigrationRunner(engine).upgrade() == 17
E       assert 18 == 17
E        +  where 18 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x0000019A2DA75400>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x0000019A2DA75400> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-201\test_database_rejects_conversi0\canonical.sqlite))

src\tests\test_canonical_writer.py:64: AssertionError
___________________ ERROR at setup of test_writer_rounds_after_million_rial_scaling_with_half_up ___________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-201/test_writer_rounds_after_milli0')

    @pytest.fixture
    def db(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'canonical.sqlite'}")

        @event.listens_for(engine, "connect")
        def enable_foreign_keys(connection, _record):
            connection.execute("PRAGMA foreign_keys=ON")

>       assert MigrationRunner(engine).upgrade() == 17
E       assert 18 == 17
E        +  where 18 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x0000019A2DA9A150>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x0000019A2DA9A150> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-201\test_writer_rounds_after_milli0\canonical.sqlite))

src\tests\test_canonical_writer.py:64: AssertionError
===================================================== FAILURES =====================================================
_________________________ test_company_fiscal_calendar_is_created_from_explicit_user_input _________________________

session = (<sqlalchemy.orm.session.Session object at 0x0000019A2D50DCA0>, 1)

    def test_company_fiscal_calendar_is_created_from_explicit_user_input(session):
        db, company_id = session
        with db.begin():
            calendar = set_company_fiscal_year_start_month(
                db, company_id=company_id, fiscal_year_start_month=1,
            )
            assert calendar.company_id == company_id
            assert calendar.fiscal_year_start_month == 1
            assert calendar.source_identity == "USER_INPUT"
            approval = db.get(CanonicalApproval, calendar.approval_ref)
>           assert approval.approval_kind == "fiscal_year_start_month"
                   ^^^^^^^^^^^^^^^^^^^^^^
E           AttributeError: 'NoneType' object has no attribute 'approval_kind'

src\tests\test_company_fiscal_calendar_service.py:77: AttributeError
___________________________ test_supported_v8_database_receives_additive_migration_nine ____________________________

monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x0000019A2D2F9A00>
tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-201/test_supported_v8_database_rec0')

    def test_supported_v8_database_receives_additive_migration_nine(monkeypatch, tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'supported-v8.sqlite'}")
        migrations = tuple(migration_runner._migration_list())
        monkeypatch.setattr(migration_runner, "_migration_list", lambda: migrations[:8])
        assert MigrationRunner(engine).upgrade() == 8
        with engine.begin() as connection:
            connection.execute(text("CREATE TABLE legacy_sentinel (id INTEGER PRIMARY KEY, payload TEXT NOT NULL)"))
            connection.execute(text("INSERT INTO legacy_sentinel VALUES (1, 'preserve')"))
        monkeypatch.setattr(migration_runner, "_migration_list", lambda: migrations)
>       assert MigrationRunner(engine).upgrade() == 17
E       assert 18 == 17
E        +  where 18 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x0000019A2DA74170>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x0000019A2DA74170> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-201\test_supported_v8_database_rec0\supported-v8.sqlite))

src\tests\test_canonical_writer.py:343: AssertionError
============================================= short test summary info ==============================================
FAILED src/tests/test_company_fiscal_calendar_service.py::test_company_fiscal_calendar_is_created_from_explicit_user_input - AttributeError: 'NoneType' object has no attribute 'approval_kind'
FAILED src/tests/test_canonical_writer.py::test_supported_v8_database_receives_additive_migration_nine - assert 18 == 17
ERROR src/tests/test_canonical_writer.py::test_synthetic_xlsx_runs_reader_match_admission_writer_and_readback - assert 18 == 17
ERROR src/tests/test_canonical_writer.py::test_migration_ten_is_repeatable_and_preserves_supported_legacy_rows - assert 18 == 17
ERROR src/tests/test_canonical_writer.py::test_migration_ten_adds_jalali_keys_scope_and_source_token_and_is_idempotent - assert 18 == 17
ERROR src/tests/test_canonical_writer.py::test_migration_nine_enforces_unique_company_symbols_but_allows_missing_codal_symbol - assert 18 == 17
ERROR src/tests/test_canonical_writer.py::test_shared_bank_template_root_is_industry_scoped_and_unique_per_report_type - assert 18 == 17
ERROR src/tests/test_canonical_writer.py::test_shared_bank_template_approval_trigger_uses_industry_scope - assert 18 == 17
ERROR src/tests/test_canonical_writer.py::test_same_shared_bank_template_version_resolves_for_two_banks - assert 18 == 17
ERROR src/tests/test_canonical_writer.py::test_writer_keeps_company_identity_while_reusing_one_bank_template_version - assert 18 == 17
ERROR src/tests/test_canonical_writer.py::test_writer_persists_jalali_ytd_integer_fact_and_exact_provenance - assert 18 == 17
ERROR src/tests/test_canonical_writer.py::test_writer_rejects_impossible_jalali_date_without_partial_rows - assert 18 == 17
ERROR src/tests/test_canonical_writer.py::test_monthly_activity_ytd_is_not_subject_to_periodic_quarter_alignment - assert 18 == 17
ERROR src/tests/test_canonical_writer.py::test_monthly_activity_ytd_rejects_start_outside_company_fiscal_month - assert 18 == 17
ERROR src/tests/test_canonical_writer.py::test_monthly_activity_ytd_rejects_period_crossing_company_fiscal_year - assert 18 == 17
ERROR src/tests/test_canonical_writer.py::test_monthly_activity_ytd_fails_closed_without_company_fiscal_calendar - assert 18 == 17
ERROR src/tests/test_canonical_writer.py::test_periodic_financial_ytd_still_requires_three_six_nine_or_twelve_months - assert 18 == 17
ERROR src/tests/test_canonical_writer.py::test_writer_accepts_explicit_non_calendar_fiscal_start_and_ytd_period - assert 18 == 17
ERROR src/tests/test_canonical_writer.py::test_writer_persists_only_approved_blank_zero_fallback_as_fallback - assert 18 == 17
ERROR src/tests/test_canonical_writer.py::test_identical_version_replay_is_duplicate_and_changed_payload_conflicts - assert 18 == 17
ERROR src/tests/test_canonical_writer.py::test_correction_appends_a_report_version_and_pit_uses_publication_time - assert 18 == 17
ERROR src/tests/test_canonical_writer.py::test_pit_quality_order_prefers_audited_initial_over_later_unaudited_restatement - assert 18 == 17
ERROR src/tests/test_canonical_writer.py::test_canonical_query_fails_closed_on_unresolved_version_tie - assert 18 == 17
ERROR src/tests/test_canonical_writer.py::test_generate_forecast_runs_real_canonical_query_adapter_and_service - assert 18 == 17
ERROR src/tests/test_canonical_writer.py::test_canonical_read_query_supports_explicit_report_type_filter - assert 18 == 17
ERROR src/tests/test_canonical_writer.py::test_stage5_loader_requires_approved_company_calendar_and_metric_bindings - assert 18 == 17
ERROR src/tests/test_canonical_writer.py::test_invalid_fact_rolls_back_entire_report_version_batch - assert 18 == 17
ERROR src/tests/test_canonical_writer.py::test_database_fact_identity_and_value_state_constraints_reject_null_dimension_bypass - assert 18 == 17
ERROR src/tests/test_canonical_writer.py::test_writer_scales_only_monetary_metrics_and_records_policy - assert 18 == 17
ERROR src/tests/test_canonical_writer.py::test_writer_rejects_unknown_metric_value_type_and_scaled_int64_overflow - assert 18 == 17
ERROR src/tests/test_canonical_writer.py::test_database_rejects_conversion_policy_inconsistent_with_metric_type - assert 18 == 17
ERROR src/tests/test_canonical_writer.py::test_writer_rounds_after_million_rial_scaling_with_half_up - assert 18 == 17
2 failed, 26 passed, 30 errors in 13.95s