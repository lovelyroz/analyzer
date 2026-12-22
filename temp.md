E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D1B82FC0>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D1B82FC0> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-290\test_writer_rejects_unknown_me0\canonical.sqlite))

src\tests\test_canonical_writer.py:64: AssertionError
_______________ ERROR at setup of test_database_rejects_conversion_policy_inconsistent_with_metric_type _______________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-290/test_database_rejects_conversi0')

    @pytest.fixture
    def db(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'canonical.sqlite'}")

        @event.listens_for(engine, "connect")
        def enable_foreign_keys(connection, _record):
            connection.execute("PRAGMA foreign_keys=ON")

>       assert MigrationRunner(engine).upgrade() == 27
E       assert 28 == 27
E        +  where 28 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D1AD45C0>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D1AD45C0> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-290\test_database_rejects_conversi0\canonical.sqlite))

src\tests\test_canonical_writer.py:64: AssertionError
____________________ ERROR at setup of test_writer_rounds_after_million_rial_scaling_with_half_up _____________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-290/test_writer_rounds_after_milli0')

    @pytest.fixture
    def db(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'canonical.sqlite'}")

        @event.listens_for(engine, "connect")
        def enable_foreign_keys(connection, _record):
            connection.execute("PRAGMA foreign_keys=ON")

>       assert MigrationRunner(engine).upgrade() == 27
E       assert 28 == 27
E        +  where 28 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D0786300>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D0786300> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-290\test_writer_rounds_after_milli0\canonical.sqlite))

src\tests\test_canonical_writer.py:64: AssertionError
___________________ ERROR at setup of test_correction_requires_formal_audit_and_preserves_identity ____________________

    @pytest.fixture
    def db():
        engine = create_engine("sqlite:///:memory:")
>       assert MigrationRunner(engine).upgrade() == 27
E       assert 28 == 27
E        +  where 28 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D3BB2060>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D3BB2060> = MigrationRunner(Engine(sqlite:///:memory:))

src\tests\test_market_daily_correction.py:32: AssertionError
_______________________ ERROR at setup of test_correction_rejects_missing_reason_actor_and_noop _______________________

    @pytest.fixture
    def db():
        engine = create_engine("sqlite:///:memory:")
>       assert MigrationRunner(engine).upgrade() == 27
E       assert 28 == 27
E        +  where 28 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D3AA09E0>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D3AA09E0> = MigrationRunner(Engine(sqlite:///:memory:))

src\tests\test_market_daily_correction.py:32: AssertionError
_______________________________ ERROR at setup of test_correction_audit_is_append_only ________________________________

    @pytest.fixture
    def db():
        engine = create_engine("sqlite:///:memory:")
>       assert MigrationRunner(engine).upgrade() == 27
E       assert 28 == 27
E        +  where 28 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D3BB1DF0>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D3BB1DF0> = MigrationRunner(Engine(sqlite:///:memory:))

src\tests\test_market_daily_correction.py:32: AssertionError
_____________________ ERROR at setup of test_correction_denied_by_host_authorizer_is_not_recorded _____________________

    @pytest.fixture
    def db():
        engine = create_engine("sqlite:///:memory:")
>       assert MigrationRunner(engine).upgrade() == 27
E       assert 28 == 27
E        +  where 28 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D3B83770>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D3B83770> = MigrationRunner(Engine(sqlite:///:memory:))

src\tests\test_market_daily_correction.py:32: AssertionError
___________________ ERROR at setup of test_correction_does_not_accept_caller_supplied_actor_string ____________________

    @pytest.fixture
    def db():
        engine = create_engine("sqlite:///:memory:")
>       assert MigrationRunner(engine).upgrade() == 27
E       assert 28 == 27
E        +  where 28 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D3BEE090>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D3BEE090> = MigrationRunner(Engine(sqlite:///:memory:))

src\tests\test_market_daily_correction.py:32: AssertionError
_______________ ERROR at setup of test_historical_share_effective_date_may_precede_software_onboarding ________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-290/test_historical_share_effectiv0')

    @pytest.fixture
    def migrated_db(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'migration12.sqlite'}")
>       assert MigrationRunner(engine).upgrade() == 27
E       assert 28 == 27
E        +  where 28 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D3BB2840>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D3BB2840> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-290\test_historical_share_effectiv0\migration12.sqlite))

src\tests\test_migration_12_constraints.py:14: AssertionError
_____________________ ERROR at setup of test_historical_share_guard_still_requires_lifecycle_row ______________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-290/test_historical_share_guard_st0')

    @pytest.fixture
    def migrated_db(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'migration12.sqlite'}")
>       assert MigrationRunner(engine).upgrade() == 27
E       assert 28 == 27
E        +  where 28 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D3B81D30>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D3B81D30> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-290\test_historical_share_guard_st0\migration12.sqlite))

src\tests\test_migration_12_constraints.py:14: AssertionError
_ ERROR at setup of test_migration12_partial_indexes_enforce_both_source_branches[normalized_fact_id-derived_input_fact_id] _

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-290/test_migration12_partial_index0')

    @pytest.fixture
    def migrated_db(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'migration12.sqlite'}")
>       assert MigrationRunner(engine).upgrade() == 27
E       assert 28 == 27
E        +  where 28 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D379FDD0>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D379FDD0> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-290\test_migration12_partial_index0\migration12.sqlite))

src\tests\test_migration_12_constraints.py:14: AssertionError
_ ERROR at setup of test_migration12_partial_indexes_enforce_both_source_branches[derived_input_fact_id-normalized_fact_id] _

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-290/test_migration12_partial_index1')

    @pytest.fixture
    def migrated_db(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'migration12.sqlite'}")
>       assert MigrationRunner(engine).upgrade() == 27
E       assert 28 == 27
E        +  where 28 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D3371B50>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D3371B50> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-290\test_migration12_partial_index1\migration12.sqlite))

src\tests\test_migration_12_constraints.py:14: AssertionError
_______________________ ERROR at setup of test_migration12_accepts_real_jalali_dates[1404-1-31] _______________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-290/test_migration12_accepts_real_0')

    @pytest.fixture
    def migrated_db(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'migration12.sqlite'}")
>       assert MigrationRunner(engine).upgrade() == 27
E       assert 28 == 27
E        +  where 28 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D092ECC0>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D092ECC0> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-290\test_migration12_accepts_real_0\migration12.sqlite))

src\tests\test_migration_12_constraints.py:14: AssertionError
_______________________ ERROR at setup of test_migration12_accepts_real_jalali_dates[1404-6-31] _______________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-290/test_migration12_accepts_real_1')

    @pytest.fixture
    def migrated_db(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'migration12.sqlite'}")
>       assert MigrationRunner(engine).upgrade() == 27
E       assert 28 == 27
E        +  where 28 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D1BBCDA0>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D1BBCDA0> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-290\test_migration12_accepts_real_1\migration12.sqlite))

src\tests\test_migration_12_constraints.py:14: AssertionError
_______________________ ERROR at setup of test_migration12_accepts_real_jalali_dates[1404-7-30] _______________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-290/test_migration12_accepts_real_2')

    @pytest.fixture
    def migrated_db(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'migration12.sqlite'}")
>       assert MigrationRunner(engine).upgrade() == 27
E       assert 28 == 27
E        +  where 28 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D3612BA0>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D3612BA0> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-290\test_migration12_accepts_real_2\migration12.sqlite))

src\tests\test_migration_12_constraints.py:14: AssertionError
______________________ ERROR at setup of test_migration12_accepts_real_jalali_dates[1404-11-30] _______________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-290/test_migration12_accepts_real_3')

    @pytest.fixture
    def migrated_db(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'migration12.sqlite'}")
>       assert MigrationRunner(engine).upgrade() == 27
E       assert 28 == 27
E        +  where 28 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D1C7AC60>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D1C7AC60> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-290\test_migration12_accepts_real_3\migration12.sqlite))

src\tests\test_migration_12_constraints.py:14: AssertionError
______________________ ERROR at setup of test_migration12_accepts_real_jalali_dates[1403-12-30] _______________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-290/test_migration12_accepts_real_4')

    @pytest.fixture
    def migrated_db(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'migration12.sqlite'}")
>       assert MigrationRunner(engine).upgrade() == 27
E       assert 28 == 27
E        +  where 28 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D31DF020>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D31DF020> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-290\test_migration12_accepts_real_4\migration12.sqlite))

src\tests\test_migration_12_constraints.py:14: AssertionError
______________________ ERROR at setup of test_migration12_accepts_real_jalali_dates[1404-12-29] _______________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-290/test_migration12_accepts_real_5')

    @pytest.fixture
    def migrated_db(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'migration12.sqlite'}")
>       assert MigrationRunner(engine).upgrade() == 27
E       assert 28 == 27
E        +  where 28 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D3B83830>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D3B83830> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-290\test_migration12_accepts_real_5\migration12.sqlite))

src\tests\test_migration_12_constraints.py:14: AssertionError
______________________ ERROR at setup of test_migration12_accepts_real_jalali_dates[1405-12-29] _______________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-290/test_migration12_accepts_real_6')

    @pytest.fixture
    def migrated_db(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'migration12.sqlite'}")
>       assert MigrationRunner(engine).upgrade() == 27
E       assert 28 == 27
E        +  where 28 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D3521B80>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D3521B80> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-290\test_migration12_accepts_real_6\migration12.sqlite))

src\tests\test_migration_12_constraints.py:14: AssertionError
______________________ ERROR at setup of test_migration12_accepts_real_jalali_dates[1406-12-29] _______________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-290/test_migration12_accepts_real_7')

    @pytest.fixture
    def migrated_db(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'migration12.sqlite'}")
>       assert MigrationRunner(engine).upgrade() == 27
E       assert 28 == 27
E        +  where 28 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D33EC1A0>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D33EC1A0> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-290\test_migration12_accepts_real_7\migration12.sqlite))

src\tests\test_migration_12_constraints.py:14: AssertionError
______________________ ERROR at setup of test_migration12_accepts_real_jalali_dates[1407-12-29] _______________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-290/test_migration12_accepts_real_8')

    @pytest.fixture
    def migrated_db(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'migration12.sqlite'}")
>       assert MigrationRunner(engine).upgrade() == 27
E       assert 28 == 27
E        +  where 28 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D326B080>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D326B080> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-290\test_migration12_accepts_real_8\migration12.sqlite))

src\tests\test_migration_12_constraints.py:14: AssertionError
______________________ ERROR at setup of test_migration12_accepts_real_jalali_dates[9377-12-30] _______________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-290/test_migration12_accepts_real_9')

    @pytest.fixture
    def migrated_db(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'migration12.sqlite'}")
>       assert MigrationRunner(engine).upgrade() == 27
E       assert 28 == 27
E        +  where 28 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D3B80800>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D3B80800> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-290\test_migration12_accepts_real_9\migration12.sqlite))

src\tests\test_migration_12_constraints.py:14: AssertionError
______________________ ERROR at setup of test_direct_sql_rejects_invalid_market_date[1404-7-31] _______________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-290/test_direct_sql_rejects_invali0')

    @pytest.fixture
    def migrated_db(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'migration12.sqlite'}")
>       assert MigrationRunner(engine).upgrade() == 27
E       assert 28 == 27
E        +  where 28 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D3823D10>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D3823D10> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-290\test_direct_sql_rejects_invali0\migration12.sqlite))

src\tests\test_migration_12_constraints.py:14: AssertionError
______________________ ERROR at setup of test_direct_sql_rejects_invalid_market_date[1404-11-31] ______________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-290/test_direct_sql_rejects_invali1')

    @pytest.fixture
    def migrated_db(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'migration12.sqlite'}")
>       assert MigrationRunner(engine).upgrade() == 27
E       assert 28 == 27
E        +  where 28 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D1A92690>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D1A92690> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-290\test_direct_sql_rejects_invali1\migration12.sqlite))

src\tests\test_migration_12_constraints.py:14: AssertionError
______________________ ERROR at setup of test_direct_sql_rejects_invalid_market_date[1405-12-30] ______________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-290/test_direct_sql_rejects_invali2')

    @pytest.fixture
    def migrated_db(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'migration12.sqlite'}")
>       assert MigrationRunner(engine).upgrade() == 27
E       assert 28 == 27
E        +  where 28 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D37C4DA0>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D37C4DA0> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-290\test_direct_sql_rejects_invali2\migration12.sqlite))

src\tests\test_migration_12_constraints.py:14: AssertionError
________________________ ERROR at setup of test_direct_sql_rejects_invalid_market_date[0-1-1] _________________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-290/test_direct_sql_rejects_invali3')

    @pytest.fixture
    def migrated_db(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'migration12.sqlite'}")
>       assert MigrationRunner(engine).upgrade() == 27
E       assert 28 == 27
E        +  where 28 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D3371880>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D3371880> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-290\test_direct_sql_rejects_invali3\migration12.sqlite))

src\tests\test_migration_12_constraints.py:14: AssertionError
_______________________ ERROR at setup of test_direct_sql_rejects_invalid_market_date[9378-1-1] _______________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-290/test_direct_sql_rejects_invali4')

    @pytest.fixture
    def migrated_db(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'migration12.sqlite'}")
>       assert MigrationRunner(engine).upgrade() == 27
E       assert 28 == 27
E        +  where 28 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D3D5E750>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D3D5E750> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-290\test_direct_sql_rejects_invali4\migration12.sqlite))

src\tests\test_migration_12_constraints.py:14: AssertionError
_______________________ ERROR at setup of test_direct_sql_rejects_invalid_market_date[1404-0-1] _______________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-290/test_direct_sql_rejects_invali5')

    @pytest.fixture
    def migrated_db(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'migration12.sqlite'}")
>       assert MigrationRunner(engine).upgrade() == 27
E       assert 28 == 27
E        +  where 28 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D3B0B890>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D3B0B890> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-290\test_direct_sql_rejects_invali5\migration12.sqlite))

src\tests\test_migration_12_constraints.py:14: AssertionError
______________________ ERROR at setup of test_direct_sql_rejects_invalid_market_date[1404-13-1] _______________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-290/test_direct_sql_rejects_invali6')

    @pytest.fixture
    def migrated_db(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'migration12.sqlite'}")
>       assert MigrationRunner(engine).upgrade() == 27
E       assert 28 == 27
E        +  where 28 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D3A121E0>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D3A121E0> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-290\test_direct_sql_rejects_invali6\migration12.sqlite))

src\tests\test_migration_12_constraints.py:14: AssertionError
_______________________ ERROR at setup of test_direct_sql_rejects_invalid_market_date[1404-1-0] _______________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-290/test_direct_sql_rejects_invali7')

    @pytest.fixture
    def migrated_db(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'migration12.sqlite'}")
>       assert MigrationRunner(engine).upgrade() == 27
E       assert 28 == 27
E        +  where 28 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D35B7FB0>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D35B7FB0> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-290\test_direct_sql_rejects_invali7\migration12.sqlite))

src\tests\test_migration_12_constraints.py:14: AssertionError
______________________ ERROR at setup of test_direct_sql_rejects_invalid_market_date[1404-1-32] _______________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-290/test_direct_sql_rejects_invali8')

    @pytest.fixture
    def migrated_db(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'migration12.sqlite'}")
>       assert MigrationRunner(engine).upgrade() == 27
E       assert 28 == 27
E        +  where 28 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D36110D0>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D36110D0> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-290\test_direct_sql_rejects_invali8\migration12.sqlite))

src\tests\test_migration_12_constraints.py:14: AssertionError
______________ ERROR at setup of test_jdatetime_leap_year_rule_matches_sqlite_for_entire_supported_range ______________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-290/test_jdatetime_leap_year_rule_0')

    @pytest.fixture
    def migrated_db(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'migration12.sqlite'}")
>       assert MigrationRunner(engine).upgrade() == 27
E       assert 28 == 27
E        +  where 28 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D3D45AF0>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D3D45AF0> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-290\test_jdatetime_leap_year_rule_0\migration12.sqlite))

src\tests\test_migration_12_constraints.py:14: AssertionError
_ ERROR at setup of test_direct_sql_insert_and_update_guards_cover_each_jalali_table[market_daily-INSERT INTO market_daily(company_id,jalali_year,jalali_month,jalali_day) VALUES (501,1404,1,1)-UPDATE market_daily SET jalali_month=7,jalali_day=31 WHERE company_id=501] _

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-290/test_direct_sql_insert_and_upd0')

    @pytest.fixture
    def migrated_db(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'migration12.sqlite'}")
>       assert MigrationRunner(engine).upgrade() == 27
E       assert 28 == 27
E        +  where 28 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D1EA8D10>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D1EA8D10> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-290\test_direct_sql_insert_and_upd0\migration12.sqlite))

src\tests\test_migration_12_constraints.py:14: AssertionError
_ ERROR at setup of test_direct_sql_insert_and_update_guards_cover_each_jalali_table[fx_rates-INSERT INTO fx_rates(jalali_year,jalali_month,jalali_day,currency_from,currency_to,rate,rate_type) VALUES (1404,1,1,'USD','IRR',1,'FREE_MARKET')-UPDATE fx_rates SET jalali_month=7,jalali_day=31 WHERE fx_rate_id=1] _

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-290/test_direct_sql_insert_and_upd1')

    @pytest.fixture
    def migrated_db(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'migration12.sqlite'}")
>       assert MigrationRunner(engine).upgrade() == 27
E       assert 28 == 27
E        +  where 28 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D19A4260>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D19A4260> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-290\test_direct_sql_insert_and_upd1\migration12.sqlite))

src\tests\test_migration_12_constraints.py:14: AssertionError
_ ERROR at setup of test_direct_sql_insert_and_update_guards_cover_each_jalali_table[canonical_financial_periods-INSERT INTO canonical_financial_periods(company_id,temporal_type,start_year,start_month,start_day,end_year,end_month,end_day,months_length) VALUES (502,'INSTANT',1404,1,1,1404,1,1,0)-UPDATE canonical_financial_periods SET start_month=7,start_day=31,end_month=7,end_day=31 WHERE period_id=1] _

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-290/test_direct_sql_insert_and_upd2')

    @pytest.fixture
    def migrated_db(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'migration12.sqlite'}")
>       assert MigrationRunner(engine).upgrade() == 27
E       assert 28 == 27
E        +  where 28 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D33ECA40>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D33ECA40> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-290\test_direct_sql_insert_and_upd2\migration12.sqlite))

src\tests\test_migration_12_constraints.py:14: AssertionError
_ ERROR at setup of test_direct_sql_insert_and_update_guards_cover_each_jalali_table[canonical_share_observations-INSERT INTO canonical_share_observations(company_id,shares_outstanding,effective_jalali_year,effective_jalali_month,effective_jalali_day,recorded_by,change_reason) VALUES (503,10,1404,1,1,'test-operator','Jalali guard fixture')-UPDATE canonical_share_observations SET effective_jalali_month=7,effective_jalali_day=31 WHERE share_observation_id=1] _

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-290/test_direct_sql_insert_and_upd3')

    @pytest.fixture
    def migrated_db(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'migration12.sqlite'}")
>       assert MigrationRunner(engine).upgrade() == 27
E       assert 28 == 27
E        +  where 28 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D3E697F0>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D3E697F0> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-290\test_direct_sql_insert_and_upd3\migration12.sqlite))

src\tests\test_migration_12_constraints.py:14: AssertionError
_ ERROR at setup of test_direct_sql_insert_and_update_guards_cover_each_jalali_table[company_software_lifecycle-INSERT INTO company_software_lifecycle(company_id,software_use_start_jalali_year,software_use_start_jalali_month,software_use_start_jalali_day) VALUES (504,1404,1,1)-UPDATE company_software_lifecycle SET software_use_start_jalali_month=7,software_use_start_jalali_day=31 WHERE company_id=504] _

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-290/test_direct_sql_insert_and_upd4')

    @pytest.fixture
    def migrated_db(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'migration12.sqlite'}")
>       assert MigrationRunner(engine).upgrade() == 27
E       assert 28 == 27
E        +  where 28 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D3D5DF70>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D3D5DF70> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-290\test_direct_sql_insert_and_upd4\migration12.sqlite))

src\tests\test_migration_12_constraints.py:14: AssertionError
___________________ ERROR at setup of test_migration12_period_order_trigger_rejects_reversed_dates ____________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-290/test_migration12_period_order_0')

    @pytest.fixture
    def migrated_db(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'migration12.sqlite'}")
>       assert MigrationRunner(engine).upgrade() == 27
E       assert 28 == 27
E        +  where 28 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D1BE4DA0>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D1BE4DA0> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-290\test_migration12_period_order_0\migration12.sqlite))

src\tests\test_migration_12_constraints.py:14: AssertionError
________ ERROR at setup of test_f02_null_variants_are_rejected_on_full_supported_schemas[clean-instant-months] ________

request = <SubRequest 'f02_lineage_engine' for <Function test_f02_null_variants_are_rejected_on_full_supported_schemas[clean-instant-months]>>
tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-290/test_f02_null_variants_are_rej6')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001C9D394BF20>

    @pytest.fixture(params=("metadata", "clean", "historical_v9"))
    def f02_lineage_engine(request, tmp_path, monkeypatch):
        from src.core.database import Base

        engine = create_engine(f"sqlite:///{tmp_path / f'f02_{request.param}.sqlite'}")
        if request.param == "metadata":
            Base.metadata.create_all(engine)
            migration_runner._apply_nullable_integrity_guards(engine)
        elif request.param == "clean":
>           assert MigrationRunner(engine).upgrade() == 27
E           assert 28 == 27
E            +  where 28 = upgrade()
E            +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D3337EC0>.upgrade
E            +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D3337EC0> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-290\test_f02_null_variants_are_rej6\f02_clean.sqlite))

src\tests\test_schema_integrity_parity.py:309: AssertionError
________ ERROR at setup of test_f02_null_variants_are_rejected_on_full_supported_schemas[clean-duration-basis] ________

request = <SubRequest 'f02_lineage_engine' for <Function test_f02_null_variants_are_rejected_on_full_supported_schemas[clean-duration-basis]>>
tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-290/test_f02_null_variants_are_rej7')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001C9D737F680>

    @pytest.fixture(params=("metadata", "clean", "historical_v9"))
    def f02_lineage_engine(request, tmp_path, monkeypatch):
        from src.core.database import Base

        engine = create_engine(f"sqlite:///{tmp_path / f'f02_{request.param}.sqlite'}")
        if request.param == "metadata":
            Base.metadata.create_all(engine)
            migration_runner._apply_nullable_integrity_guards(engine)
        elif request.param == "clean":
>           assert MigrationRunner(engine).upgrade() == 27
E           assert 28 == 27
E            +  where 28 = upgrade()
E            +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D737D670>.upgrade
E            +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D737D670> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-290\test_f02_null_variants_are_rej7\f02_clean.sqlite))

src\tests\test_schema_integrity_parity.py:309: AssertionError
_____ ERROR at setup of test_f02_null_variants_are_rejected_on_full_supported_schemas[clean-zero-fallback-value] ______

request = <SubRequest 'f02_lineage_engine' for <Function test_f02_null_variants_are_rejected_on_full_supported_schemas[clean-zero-fallback-value]>>
tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-290/test_f02_null_variants_are_rej8')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001C9D3E741A0>

    @pytest.fixture(params=("metadata", "clean", "historical_v9"))
    def f02_lineage_engine(request, tmp_path, monkeypatch):
        from src.core.database import Base

        engine = create_engine(f"sqlite:///{tmp_path / f'f02_{request.param}.sqlite'}")
        if request.param == "metadata":
            Base.metadata.create_all(engine)
            migration_runner._apply_nullable_integrity_guards(engine)
        elif request.param == "clean":
>           assert MigrationRunner(engine).upgrade() == 27
E           assert 28 == 27
E            +  where 28 = upgrade()
E            +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D3E76E70>.upgrade
E            +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D3E76E70> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-290\test_f02_null_variants_are_rej8\f02_clean.sqlite))

src\tests\test_schema_integrity_parity.py:309: AssertionError
________ ERROR at setup of test_f02_null_variants_are_rejected_on_full_supported_schemas[clean-industry-code] _________

request = <SubRequest 'f02_lineage_engine' for <Function test_f02_null_variants_are_rejected_on_full_supported_schemas[clean-industry-code]>>
tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-290/test_f02_null_variants_are_rej9')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001C9D3E89700>

    @pytest.fixture(params=("metadata", "clean", "historical_v9"))
    def f02_lineage_engine(request, tmp_path, monkeypatch):
        from src.core.database import Base

        engine = create_engine(f"sqlite:///{tmp_path / f'f02_{request.param}.sqlite'}")
        if request.param == "metadata":
            Base.metadata.create_all(engine)
            migration_runner._apply_nullable_integrity_guards(engine)
        elif request.param == "clean":
>           assert MigrationRunner(engine).upgrade() == 27
E           assert 28 == 27
E            +  where 28 = upgrade()
E            +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D3E899D0>.upgrade
E            +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D3E899D0> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-290\test_f02_null_variants_are_rej9\f02_clean.sqlite))

src\tests\test_schema_integrity_parity.py:309: AssertionError
________ ERROR at setup of test_f02_null_variants_are_rejected_on_full_supported_schemas[clean-approved-actor] ________

request = <SubRequest 'f02_lineage_engine' for <Function test_f02_null_variants_are_rejected_on_full_supported_schemas[clean-approved-actor]>>
tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-290/test_f02_null_variants_are_rej10')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001C9D33CB6B0>

    @pytest.fixture(params=("metadata", "clean", "historical_v9"))
    def f02_lineage_engine(request, tmp_path, monkeypatch):
        from src.core.database import Base

        engine = create_engine(f"sqlite:///{tmp_path / f'f02_{request.param}.sqlite'}")
        if request.param == "metadata":
            Base.metadata.create_all(engine)
            migration_runner._apply_nullable_integrity_guards(engine)
        elif request.param == "clean":
>           assert MigrationRunner(engine).upgrade() == 27
E           assert 28 == 27
E            +  where 28 = upgrade()
E            +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D33CB710>.upgrade
E            +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D33CB710> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-290\test_f02_null_variants_are_rej10\f02_clean.sqlite))

src\tests\test_schema_integrity_parity.py:309: AssertionError
________ ERROR at setup of test_f02_null_variants_are_rejected_on_full_supported_schemas[clean-retired-actor] _________

request = <SubRequest 'f02_lineage_engine' for <Function test_f02_null_variants_are_rejected_on_full_supported_schemas[clean-retired-actor]>>
tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-290/test_f02_null_variants_are_rej11')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001C9D3E77380>

    @pytest.fixture(params=("metadata", "clean", "historical_v9"))
    def f02_lineage_engine(request, tmp_path, monkeypatch):
        from src.core.database import Base

        engine = create_engine(f"sqlite:///{tmp_path / f'f02_{request.param}.sqlite'}")
        if request.param == "metadata":
            Base.metadata.create_all(engine)
            migration_runner._apply_nullable_integrity_guards(engine)
        elif request.param == "clean":
>           assert MigrationRunner(engine).upgrade() == 27
E           assert 28 == 27
E            +  where 28 = upgrade()
E            +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D3E75CA0>.upgrade
E            +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D3E75CA0> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-290\test_f02_null_variants_are_rej11\f02_clean.sqlite))

src\tests\test_schema_integrity_parity.py:309: AssertionError
____ ERROR at setup of test_f02_null_variants_are_rejected_on_full_supported_schemas[historical_v9-instant-months] ____

request = <SubRequest 'f02_lineage_engine' for <Function test_f02_null_variants_are_rejected_on_full_supported_schemas[historical_v9-instant-months]>>
tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-290/test_f02_null_variants_are_rej12')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001C9D3E884D0>

    @pytest.fixture(params=("metadata", "clean", "historical_v9"))
    def f02_lineage_engine(request, tmp_path, monkeypatch):
        from src.core.database import Base

        engine = create_engine(f"sqlite:///{tmp_path / f'f02_{request.param}.sqlite'}")
        if request.param == "metadata":
            Base.metadata.create_all(engine)
            migration_runner._apply_nullable_integrity_guards(engine)
        elif request.param == "clean":
            assert MigrationRunner(engine).upgrade() == 27
        else:
>           _upgrade_historical_v9_for_f02(engine, monkeypatch)

src\tests\test_schema_integrity_parity.py:311:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

engine = Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-290\test_f02_null_variants_are_rej12\f02_historical_v9.sqlite)
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001C9D3E884D0>

    def _upgrade_historical_v9_for_f02(engine, monkeypatch):
        migrations = tuple(migration_runner._migration_list())
        monkeypatch.setattr(migration_runner, "_migration_list", lambda: migrations[:8])
        assert MigrationRunner(engine).upgrade() == 8
        with engine.begin() as connection:
            connection.exec_driver_sql(
                "ALTER TABLE raw_financial_facts ADD COLUMN source_sheet VARCHAR(200)"
            )
            connection.exec_driver_sql(
                "ALTER TABLE raw_financial_facts ADD COLUMN source_column_header VARCHAR(200)"
            )
            connection.execute(text(
                "INSERT INTO schema_migrations(version,name,applied_at) "
                "VALUES (9,'codal_excel_source_metadata','2026-11-07 11:15:36')"
            ))
        monkeypatch.setattr(migration_runner, "_migration_list", lambda: migrations)
>       assert MigrationRunner(engine).upgrade() == 28
E       assert 29 == 28
E        +  where 29 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D737DCA0>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D737DCA0> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-290\test_f02_null_variants_are_rej12\f02_historical_v9.sqlite))

src\tests\test_schema_integrity_parity.py:297: AssertionError
____ ERROR at setup of test_f02_null_variants_are_rejected_on_full_supported_schemas[historical_v9-duration-basis] ____

request = <SubRequest 'f02_lineage_engine' for <Function test_f02_null_variants_are_rejected_on_full_supported_schemas[historical_v9-duration-basis]>>
tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-290/test_f02_null_variants_are_rej13')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001C9D55AD8E0>

    @pytest.fixture(params=("metadata", "clean", "historical_v9"))
    def f02_lineage_engine(request, tmp_path, monkeypatch):
        from src.core.database import Base

        engine = create_engine(f"sqlite:///{tmp_path / f'f02_{request.param}.sqlite'}")
        if request.param == "metadata":
            Base.metadata.create_all(engine)
            migration_runner._apply_nullable_integrity_guards(engine)
        elif request.param == "clean":
            assert MigrationRunner(engine).upgrade() == 27
        else:
>           _upgrade_historical_v9_for_f02(engine, monkeypatch)

src\tests\test_schema_integrity_parity.py:311:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

engine = Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-290\test_f02_null_variants_are_rej13\f02_historical_v9.sqlite)
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001C9D55AD8E0>

    def _upgrade_historical_v9_for_f02(engine, monkeypatch):
        migrations = tuple(migration_runner._migration_list())
        monkeypatch.setattr(migration_runner, "_migration_list", lambda: migrations[:8])
        assert MigrationRunner(engine).upgrade() == 8
        with engine.begin() as connection:
            connection.exec_driver_sql(
                "ALTER TABLE raw_financial_facts ADD COLUMN source_sheet VARCHAR(200)"
            )
            connection.exec_driver_sql(
                "ALTER TABLE raw_financial_facts ADD COLUMN source_column_header VARCHAR(200)"
            )
            connection.execute(text(
                "INSERT INTO schema_migrations(version,name,applied_at) "
                "VALUES (9,'codal_excel_source_metadata','2026-11-07 11:15:36')"
            ))
        monkeypatch.setattr(migration_runner, "_migration_list", lambda: migrations)
>       assert MigrationRunner(engine).upgrade() == 28
E       assert 29 == 28
E        +  where 29 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D339BAD0>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D339BAD0> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-290\test_f02_null_variants_are_rej13\f02_historical_v9.sqlite))

src\tests\test_schema_integrity_parity.py:297: AssertionError
_ ERROR at setup of test_f02_null_variants_are_rejected_on_full_supported_schemas[historical_v9-zero-fallback-value] __

request = <SubRequest 'f02_lineage_engine' for <Function test_f02_null_variants_are_rejected_on_full_supported_schemas[historical_v9-zero-fallback-value]>>
tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-290/test_f02_null_variants_are_rej14')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001C9D737E210>

    @pytest.fixture(params=("metadata", "clean", "historical_v9"))
    def f02_lineage_engine(request, tmp_path, monkeypatch):
        from src.core.database import Base

        engine = create_engine(f"sqlite:///{tmp_path / f'f02_{request.param}.sqlite'}")
        if request.param == "metadata":
            Base.metadata.create_all(engine)
            migration_runner._apply_nullable_integrity_guards(engine)
        elif request.param == "clean":
            assert MigrationRunner(engine).upgrade() == 27
        else:
>           _upgrade_historical_v9_for_f02(engine, monkeypatch)

src\tests\test_schema_integrity_parity.py:311:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

engine = Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-290\test_f02_null_variants_are_rej14\f02_historical_v9.sqlite)
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001C9D737E210>

    def _upgrade_historical_v9_for_f02(engine, monkeypatch):
        migrations = tuple(migration_runner._migration_list())
        monkeypatch.setattr(migration_runner, "_migration_list", lambda: migrations[:8])
        assert MigrationRunner(engine).upgrade() == 8
        with engine.begin() as connection:
            connection.exec_driver_sql(
                "ALTER TABLE raw_financial_facts ADD COLUMN source_sheet VARCHAR(200)"
            )
            connection.exec_driver_sql(
                "ALTER TABLE raw_financial_facts ADD COLUMN source_column_header VARCHAR(200)"
            )
            connection.execute(text(
                "INSERT INTO schema_migrations(version,name,applied_at) "
                "VALUES (9,'codal_excel_source_metadata','2026-11-07 11:15:36')"
            ))
        monkeypatch.setattr(migration_runner, "_migration_list", lambda: migrations)
>       assert MigrationRunner(engine).upgrade() == 28
E       assert 29 == 28
E        +  where 29 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D3DF0CE0>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D3DF0CE0> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-290\test_f02_null_variants_are_rej14\f02_historical_v9.sqlite))

src\tests\test_schema_integrity_parity.py:297: AssertionError
____ ERROR at setup of test_f02_null_variants_are_rejected_on_full_supported_schemas[historical_v9-industry-code] _____

request = <SubRequest 'f02_lineage_engine' for <Function test_f02_null_variants_are_rejected_on_full_supported_schemas[historical_v9-industry-code]>>
tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-290/test_f02_null_variants_are_rej15')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001C9D737E3F0>

    @pytest.fixture(params=("metadata", "clean", "historical_v9"))
    def f02_lineage_engine(request, tmp_path, monkeypatch):
        from src.core.database import Base

        engine = create_engine(f"sqlite:///{tmp_path / f'f02_{request.param}.sqlite'}")
        if request.param == "metadata":
            Base.metadata.create_all(engine)
            migration_runner._apply_nullable_integrity_guards(engine)
        elif request.param == "clean":
            assert MigrationRunner(engine).upgrade() == 27
        else:
>           _upgrade_historical_v9_for_f02(engine, monkeypatch)

src\tests\test_schema_integrity_parity.py:311:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

engine = Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-290\test_f02_null_variants_are_rej15\f02_historical_v9.sqlite)
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001C9D737E3F0>

    def _upgrade_historical_v9_for_f02(engine, monkeypatch):
        migrations = tuple(migration_runner._migration_list())
        monkeypatch.setattr(migration_runner, "_migration_list", lambda: migrations[:8])
        assert MigrationRunner(engine).upgrade() == 8
        with engine.begin() as connection:
            connection.exec_driver_sql(
                "ALTER TABLE raw_financial_facts ADD COLUMN source_sheet VARCHAR(200)"
            )
            connection.exec_driver_sql(
                "ALTER TABLE raw_financial_facts ADD COLUMN source_column_header VARCHAR(200)"
            )
            connection.execute(text(
                "INSERT INTO schema_migrations(version,name,applied_at) "
                "VALUES (9,'codal_excel_source_metadata','2026-11-07 11:15:36')"
            ))
        monkeypatch.setattr(migration_runner, "_migration_list", lambda: migrations)
>       assert MigrationRunner(engine).upgrade() == 28
E       assert 29 == 28
E        +  where 29 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D5638590>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D5638590> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-290\test_f02_null_variants_are_rej15\f02_historical_v9.sqlite))

src\tests\test_schema_integrity_parity.py:297: AssertionError
____ ERROR at setup of test_f02_null_variants_are_rejected_on_full_supported_schemas[historical_v9-approved-actor] ____

request = <SubRequest 'f02_lineage_engine' for <Function test_f02_null_variants_are_rejected_on_full_supported_schemas[historical_v9-approved-actor]>>
tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-290/test_f02_null_variants_are_rej16')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001C9D3E74680>

    @pytest.fixture(params=("metadata", "clean", "historical_v9"))
    def f02_lineage_engine(request, tmp_path, monkeypatch):
        from src.core.database import Base

        engine = create_engine(f"sqlite:///{tmp_path / f'f02_{request.param}.sqlite'}")
        if request.param == "metadata":
            Base.metadata.create_all(engine)
            migration_runner._apply_nullable_integrity_guards(engine)
        elif request.param == "clean":
            assert MigrationRunner(engine).upgrade() == 27
        else:
>           _upgrade_historical_v9_for_f02(engine, monkeypatch)

src\tests\test_schema_integrity_parity.py:311:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

engine = Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-290\test_f02_null_variants_are_rej16\f02_historical_v9.sqlite)
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001C9D3E74680>

    def _upgrade_historical_v9_for_f02(engine, monkeypatch):
        migrations = tuple(migration_runner._migration_list())
        monkeypatch.setattr(migration_runner, "_migration_list", lambda: migrations[:8])
        assert MigrationRunner(engine).upgrade() == 8
        with engine.begin() as connection:
            connection.exec_driver_sql(
                "ALTER TABLE raw_financial_facts ADD COLUMN source_sheet VARCHAR(200)"
            )
            connection.exec_driver_sql(
                "ALTER TABLE raw_financial_facts ADD COLUMN source_column_header VARCHAR(200)"
            )
            connection.execute(text(
                "INSERT INTO schema_migrations(version,name,applied_at) "
                "VALUES (9,'codal_excel_source_metadata','2026-11-07 11:15:36')"
            ))
        monkeypatch.setattr(migration_runner, "_migration_list", lambda: migrations)
>       assert MigrationRunner(engine).upgrade() == 28
E       assert 29 == 28
E        +  where 29 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D3E75910>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D3E75910> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-290\test_f02_null_variants_are_rej16\f02_historical_v9.sqlite))

src\tests\test_schema_integrity_parity.py:297: AssertionError
____ ERROR at setup of test_f02_null_variants_are_rejected_on_full_supported_schemas[historical_v9-retired-actor] _____

request = <SubRequest 'f02_lineage_engine' for <Function test_f02_null_variants_are_rejected_on_full_supported_schemas[historical_v9-retired-actor]>>
tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-290/test_f02_null_variants_are_rej17')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001C9D55C1F40>

    @pytest.fixture(params=("metadata", "clean", "historical_v9"))
    def f02_lineage_engine(request, tmp_path, monkeypatch):
        from src.core.database import Base

        engine = create_engine(f"sqlite:///{tmp_path / f'f02_{request.param}.sqlite'}")
        if request.param == "metadata":
            Base.metadata.create_all(engine)
            migration_runner._apply_nullable_integrity_guards(engine)
        elif request.param == "clean":
            assert MigrationRunner(engine).upgrade() == 27
        else:
>           _upgrade_historical_v9_for_f02(engine, monkeypatch)

src\tests\test_schema_integrity_parity.py:311:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

engine = Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-290\test_f02_null_variants_are_rej17\f02_historical_v9.sqlite)
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001C9D55C1F40>

    def _upgrade_historical_v9_for_f02(engine, monkeypatch):
        migrations = tuple(migration_runner._migration_list())
        monkeypatch.setattr(migration_runner, "_migration_list", lambda: migrations[:8])
        assert MigrationRunner(engine).upgrade() == 8
        with engine.begin() as connection:
            connection.exec_driver_sql(
                "ALTER TABLE raw_financial_facts ADD COLUMN source_sheet VARCHAR(200)"
            )
            connection.exec_driver_sql(
                "ALTER TABLE raw_financial_facts ADD COLUMN source_column_header VARCHAR(200)"
            )
            connection.execute(text(
                "INSERT INTO schema_migrations(version,name,applied_at) "
                "VALUES (9,'codal_excel_source_metadata','2026-11-07 11:15:36')"
            ))
        monkeypatch.setattr(migration_runner, "_migration_list", lambda: migrations)
>       assert MigrationRunner(engine).upgrade() == 28
E       assert 29 == 28
E        +  where 29 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D55C21B0>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D55C21B0> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-290\test_f02_null_variants_are_rej17\f02_historical_v9.sqlite))

src\tests\test_schema_integrity_parity.py:297: AssertionError
_______ ERROR at setup of test_f02_valid_controls_are_accepted_on_full_supported_schemas[clean-instant-control] _______

request = <SubRequest 'f02_lineage_engine' for <Function test_f02_valid_controls_are_accepted_on_full_supported_schemas[clean-instant-control]>>
tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-290/test_f02_valid_controls_are_ac6')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001C9D3E896D0>

    @pytest.fixture(params=("metadata", "clean", "historical_v9"))
    def f02_lineage_engine(request, tmp_path, monkeypatch):
        from src.core.database import Base

        engine = create_engine(f"sqlite:///{tmp_path / f'f02_{request.param}.sqlite'}")
        if request.param == "metadata":
            Base.metadata.create_all(engine)
            migration_runner._apply_nullable_integrity_guards(engine)
        elif request.param == "clean":
>           assert MigrationRunner(engine).upgrade() == 27
E           assert 28 == 27
E            +  where 28 = upgrade()
E            +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D3E88A70>.upgrade
E            +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D3E88A70> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-290\test_f02_valid_controls_are_ac6\f02_clean.sqlite))

src\tests\test_schema_integrity_parity.py:309: AssertionError
______ ERROR at setup of test_f02_valid_controls_are_accepted_on_full_supported_schemas[clean-duration-control] _______

request = <SubRequest 'f02_lineage_engine' for <Function test_f02_valid_controls_are_accepted_on_full_supported_schemas[clean-duration-control]>>
tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-290/test_f02_valid_controls_are_ac7')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001C9D737E810>

    @pytest.fixture(params=("metadata", "clean", "historical_v9"))
    def f02_lineage_engine(request, tmp_path, monkeypatch):
        from src.core.database import Base

        engine = create_engine(f"sqlite:///{tmp_path / f'f02_{request.param}.sqlite'}")
        if request.param == "metadata":
            Base.metadata.create_all(engine)
            migration_runner._apply_nullable_integrity_guards(engine)
        elif request.param == "clean":
>           assert MigrationRunner(engine).upgrade() == 27
E           assert 28 == 27
E            +  where 28 = upgrade()
E            +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D737F4A0>.upgrade
E            +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D737F4A0> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-290\test_f02_valid_controls_are_ac7\f02_clean.sqlite))

src\tests\test_schema_integrity_parity.py:309: AssertionError
____ ERROR at setup of test_f02_valid_controls_are_accepted_on_full_supported_schemas[clean-zero-fallback-control] ____

request = <SubRequest 'f02_lineage_engine' for <Function test_f02_valid_controls_are_accepted_on_full_supported_schemas[clean-zero-fallback-control]>>
tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-290/test_f02_valid_controls_are_ac8')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001C9D567AF90>

    @pytest.fixture(params=("metadata", "clean", "historical_v9"))
    def f02_lineage_engine(request, tmp_path, monkeypatch):
        from src.core.database import Base

        engine = create_engine(f"sqlite:///{tmp_path / f'f02_{request.param}.sqlite'}")
        if request.param == "metadata":
            Base.metadata.create_all(engine)
            migration_runner._apply_nullable_integrity_guards(engine)
        elif request.param == "clean":
>           assert MigrationRunner(engine).upgrade() == 27
E           assert 28 == 27
E            +  where 28 = upgrade()
E            +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D5678890>.upgrade
E            +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D5678890> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-290\test_f02_valid_controls_are_ac8\f02_clean.sqlite))

src\tests\test_schema_integrity_parity.py:309: AssertionError
______ ERROR at setup of test_f02_valid_controls_are_accepted_on_full_supported_schemas[clean-industry-control] _______

request = <SubRequest 'f02_lineage_engine' for <Function test_f02_valid_controls_are_accepted_on_full_supported_schemas[clean-industry-control]>>
tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-290/test_f02_valid_controls_are_ac9')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001C9D563B260>

    @pytest.fixture(params=("metadata", "clean", "historical_v9"))
    def f02_lineage_engine(request, tmp_path, monkeypatch):
        from src.core.database import Base

        engine = create_engine(f"sqlite:///{tmp_path / f'f02_{request.param}.sqlite'}")
        if request.param == "metadata":
            Base.metadata.create_all(engine)
            migration_runner._apply_nullable_integrity_guards(engine)
        elif request.param == "clean":
>           assert MigrationRunner(engine).upgrade() == 27
E           assert 28 == 27
E            +  where 28 = upgrade()
E            +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D563BF20>.upgrade
E            +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D563BF20> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-290\test_f02_valid_controls_are_ac9\f02_clean.sqlite))

src\tests\test_schema_integrity_parity.py:309: AssertionError
______ ERROR at setup of test_f02_valid_controls_are_accepted_on_full_supported_schemas[clean-approved-control] _______

request = <SubRequest 'f02_lineage_engine' for <Function test_f02_valid_controls_are_accepted_on_full_supported_schemas[clean-approved-control]>>
tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-290/test_f02_valid_controls_are_ac10')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001C9D55ACE60>

    @pytest.fixture(params=("metadata", "clean", "historical_v9"))
    def f02_lineage_engine(request, tmp_path, monkeypatch):
        from src.core.database import Base

        engine = create_engine(f"sqlite:///{tmp_path / f'f02_{request.param}.sqlite'}")
        if request.param == "metadata":
            Base.metadata.create_all(engine)
            migration_runner._apply_nullable_integrity_guards(engine)
        elif request.param == "clean":
>           assert MigrationRunner(engine).upgrade() == 27
E           assert 28 == 27
E            +  where 28 = upgrade()
E            +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D55AD220>.upgrade
E            +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D55AD220> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-290\test_f02_valid_controls_are_ac10\f02_clean.sqlite))

src\tests\test_schema_integrity_parity.py:309: AssertionError
_______ ERROR at setup of test_f02_valid_controls_are_accepted_on_full_supported_schemas[clean-retired-control] _______

request = <SubRequest 'f02_lineage_engine' for <Function test_f02_valid_controls_are_accepted_on_full_supported_schemas[clean-retired-control]>>
tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-290/test_f02_valid_controls_are_ac11')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001C9D7788800>

    @pytest.fixture(params=("metadata", "clean", "historical_v9"))
    def f02_lineage_engine(request, tmp_path, monkeypatch):
        from src.core.database import Base

        engine = create_engine(f"sqlite:///{tmp_path / f'f02_{request.param}.sqlite'}")
        if request.param == "metadata":
            Base.metadata.create_all(engine)
            migration_runner._apply_nullable_integrity_guards(engine)
        elif request.param == "clean":
>           assert MigrationRunner(engine).upgrade() == 27
E           assert 28 == 27
E            +  where 28 = upgrade()
E            +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D778B7A0>.upgrade
E            +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D778B7A0> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-290\test_f02_valid_controls_are_ac11\f02_clean.sqlite))

src\tests\test_schema_integrity_parity.py:309: AssertionError
___ ERROR at setup of test_f02_valid_controls_are_accepted_on_full_supported_schemas[historical_v9-instant-control] ___

request = <SubRequest 'f02_lineage_engine' for <Function test_f02_valid_controls_are_accepted_on_full_supported_schemas[historical_v9-instant-control]>>
tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-290/test_f02_valid_controls_are_ac12')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001C9D7788770>

    @pytest.fixture(params=("metadata", "clean", "historical_v9"))
    def f02_lineage_engine(request, tmp_path, monkeypatch):
        from src.core.database import Base

        engine = create_engine(f"sqlite:///{tmp_path / f'f02_{request.param}.sqlite'}")
        if request.param == "metadata":
            Base.metadata.create_all(engine)
            migration_runner._apply_nullable_integrity_guards(engine)
        elif request.param == "clean":
            assert MigrationRunner(engine).upgrade() == 27
        else:
>           _upgrade_historical_v9_for_f02(engine, monkeypatch)

src\tests\test_schema_integrity_parity.py:311:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

engine = Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-290\test_f02_valid_controls_are_ac12\f02_historical_v9.sqlite)
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001C9D7788770>

    def _upgrade_historical_v9_for_f02(engine, monkeypatch):
        migrations = tuple(migration_runner._migration_list())
        monkeypatch.setattr(migration_runner, "_migration_list", lambda: migrations[:8])
        assert MigrationRunner(engine).upgrade() == 8
        with engine.begin() as connection:
            connection.exec_driver_sql(
                "ALTER TABLE raw_financial_facts ADD COLUMN source_sheet VARCHAR(200)"
            )
            connection.exec_driver_sql(
                "ALTER TABLE raw_financial_facts ADD COLUMN source_column_header VARCHAR(200)"
            )
            connection.execute(text(
                "INSERT INTO schema_migrations(version,name,applied_at) "
                "VALUES (9,'codal_excel_source_metadata','2026-11-07 11:15:36')"
            ))
        monkeypatch.setattr(migration_runner, "_migration_list", lambda: migrations)
>       assert MigrationRunner(engine).upgrade() == 28
E       assert 29 == 28
E        +  where 29 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D77D1610>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D77D1610> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-290\test_f02_valid_controls_are_ac12\f02_historical_v9.sqlite))

src\tests\test_schema_integrity_parity.py:297: AssertionError
__ ERROR at setup of test_f02_valid_controls_are_accepted_on_full_supported_schemas[historical_v9-duration-control] ___

request = <SubRequest 'f02_lineage_engine' for <Function test_f02_valid_controls_are_accepted_on_full_supported_schemas[historical_v9-duration-control]>>
tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-290/test_f02_valid_controls_are_ac13')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001C9D3E8ACC0>

    @pytest.fixture(params=("metadata", "clean", "historical_v9"))
    def f02_lineage_engine(request, tmp_path, monkeypatch):
        from src.core.database import Base

        engine = create_engine(f"sqlite:///{tmp_path / f'f02_{request.param}.sqlite'}")
        if request.param == "metadata":
            Base.metadata.create_all(engine)
            migration_runner._apply_nullable_integrity_guards(engine)
        elif request.param == "clean":
            assert MigrationRunner(engine).upgrade() == 27
        else:
>           _upgrade_historical_v9_for_f02(engine, monkeypatch)

src\tests\test_schema_integrity_parity.py:311:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

engine = Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-290\test_f02_valid_controls_are_ac13\f02_historical_v9.sqlite)
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001C9D3E8ACC0>

    def _upgrade_historical_v9_for_f02(engine, monkeypatch):
        migrations = tuple(migration_runner._migration_list())
        monkeypatch.setattr(migration_runner, "_migration_list", lambda: migrations[:8])
        assert MigrationRunner(engine).upgrade() == 8
        with engine.begin() as connection:
            connection.exec_driver_sql(
                "ALTER TABLE raw_financial_facts ADD COLUMN source_sheet VARCHAR(200)"
            )
            connection.exec_driver_sql(
                "ALTER TABLE raw_financial_facts ADD COLUMN source_column_header VARCHAR(200)"
            )
            connection.execute(text(
                "INSERT INTO schema_migrations(version,name,applied_at) "
                "VALUES (9,'codal_excel_source_metadata','2026-11-07 11:15:36')"
            ))
        monkeypatch.setattr(migration_runner, "_migration_list", lambda: migrations)
>       assert MigrationRunner(engine).upgrade() == 28
E       assert 29 == 28
E        +  where 29 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D3E88920>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D3E88920> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-290\test_f02_valid_controls_are_ac13\f02_historical_v9.sqlite))

src\tests\test_schema_integrity_parity.py:297: AssertionError
_ ERROR at setup of test_f02_valid_controls_are_accepted_on_full_supported_schemas[historical_v9-zero-fallback-control] _

request = <SubRequest 'f02_lineage_engine' for <Function test_f02_valid_controls_are_accepted_on_full_supported_schemas[historical_v9-zero-fallback-control]>>
tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-290/test_f02_valid_controls_are_ac14')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001C9D3E75CD0>

    @pytest.fixture(params=("metadata", "clean", "historical_v9"))
    def f02_lineage_engine(request, tmp_path, monkeypatch):
        from src.core.database import Base

        engine = create_engine(f"sqlite:///{tmp_path / f'f02_{request.param}.sqlite'}")
        if request.param == "metadata":
            Base.metadata.create_all(engine)
            migration_runner._apply_nullable_integrity_guards(engine)
        elif request.param == "clean":
            assert MigrationRunner(engine).upgrade() == 27
        else:
>           _upgrade_historical_v9_for_f02(engine, monkeypatch)

src\tests\test_schema_integrity_parity.py:311:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

engine = Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-290\test_f02_valid_controls_are_ac14\f02_historical_v9.sqlite)
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001C9D3E75CD0>

    def _upgrade_historical_v9_for_f02(engine, monkeypatch):
        migrations = tuple(migration_runner._migration_list())
        monkeypatch.setattr(migration_runner, "_migration_list", lambda: migrations[:8])
        assert MigrationRunner(engine).upgrade() == 8
        with engine.begin() as connection:
            connection.exec_driver_sql(
                "ALTER TABLE raw_financial_facts ADD COLUMN source_sheet VARCHAR(200)"
            )
            connection.exec_driver_sql(
                "ALTER TABLE raw_financial_facts ADD COLUMN source_column_header VARCHAR(200)"
            )
            connection.execute(text(
                "INSERT INTO schema_migrations(version,name,applied_at) "
                "VALUES (9,'codal_excel_source_metadata','2026-11-07 11:15:36')"
            ))
        monkeypatch.setattr(migration_runner, "_migration_list", lambda: migrations)
>       assert MigrationRunner(engine).upgrade() == 28
E       assert 29 == 28
E        +  where 29 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D563BF20>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D563BF20> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-290\test_f02_valid_controls_are_ac14\f02_historical_v9.sqlite))

src\tests\test_schema_integrity_parity.py:297: AssertionError
__ ERROR at setup of test_f02_valid_controls_are_accepted_on_full_supported_schemas[historical_v9-industry-control] ___

request = <SubRequest 'f02_lineage_engine' for <Function test_f02_valid_controls_are_accepted_on_full_supported_schemas[historical_v9-industry-control]>>
tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-290/test_f02_valid_controls_are_ac15')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001C9D7817920>

    @pytest.fixture(params=("metadata", "clean", "historical_v9"))
    def f02_lineage_engine(request, tmp_path, monkeypatch):
        from src.core.database import Base

        engine = create_engine(f"sqlite:///{tmp_path / f'f02_{request.param}.sqlite'}")
        if request.param == "metadata":
            Base.metadata.create_all(engine)
            migration_runner._apply_nullable_integrity_guards(engine)
        elif request.param == "clean":
            assert MigrationRunner(engine).upgrade() == 27
        else:
>           _upgrade_historical_v9_for_f02(engine, monkeypatch)

src\tests\test_schema_integrity_parity.py:311:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

engine = Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-290\test_f02_valid_controls_are_ac15\f02_historical_v9.sqlite)
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001C9D7817920>

    def _upgrade_historical_v9_for_f02(engine, monkeypatch):
        migrations = tuple(migration_runner._migration_list())
        monkeypatch.setattr(migration_runner, "_migration_list", lambda: migrations[:8])
        assert MigrationRunner(engine).upgrade() == 8
        with engine.begin() as connection:
            connection.exec_driver_sql(
                "ALTER TABLE raw_financial_facts ADD COLUMN source_sheet VARCHAR(200)"
            )
            connection.exec_driver_sql(
                "ALTER TABLE raw_financial_facts ADD COLUMN source_column_header VARCHAR(200)"
            )
            connection.execute(text(
                "INSERT INTO schema_migrations(version,name,applied_at) "
                "VALUES (9,'codal_excel_source_metadata','2026-11-07 11:15:36')"
            ))
        monkeypatch.setattr(migration_runner, "_migration_list", lambda: migrations)
>       assert MigrationRunner(engine).upgrade() == 28
E       assert 29 == 28
E        +  where 29 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D781C380>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D781C380> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-290\test_f02_valid_controls_are_ac15\f02_historical_v9.sqlite))

src\tests\test_schema_integrity_parity.py:297: AssertionError
__ ERROR at setup of test_f02_valid_controls_are_accepted_on_full_supported_schemas[historical_v9-approved-control] ___

request = <SubRequest 'f02_lineage_engine' for <Function test_f02_valid_controls_are_accepted_on_full_supported_schemas[historical_v9-approved-control]>>
tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-290/test_f02_valid_controls_are_ac16')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001C9D3D467E0>

    @pytest.fixture(params=("metadata", "clean", "historical_v9"))
    def f02_lineage_engine(request, tmp_path, monkeypatch):
        from src.core.database import Base

        engine = create_engine(f"sqlite:///{tmp_path / f'f02_{request.param}.sqlite'}")
        if request.param == "metadata":
            Base.metadata.create_all(engine)
            migration_runner._apply_nullable_integrity_guards(engine)
        elif request.param == "clean":
            assert MigrationRunner(engine).upgrade() == 27
        else:
>           _upgrade_historical_v9_for_f02(engine, monkeypatch)

src\tests\test_schema_integrity_parity.py:311:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

engine = Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-290\test_f02_valid_controls_are_ac16\f02_historical_v9.sqlite)
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001C9D3D467E0>

    def _upgrade_historical_v9_for_f02(engine, monkeypatch):
        migrations = tuple(migration_runner._migration_list())
        monkeypatch.setattr(migration_runner, "_migration_list", lambda: migrations[:8])
        assert MigrationRunner(engine).upgrade() == 8
        with engine.begin() as connection:
            connection.exec_driver_sql(
                "ALTER TABLE raw_financial_facts ADD COLUMN source_sheet VARCHAR(200)"
            )
            connection.exec_driver_sql(
                "ALTER TABLE raw_financial_facts ADD COLUMN source_column_header VARCHAR(200)"
            )
            connection.execute(text(
                "INSERT INTO schema_migrations(version,name,applied_at) "
                "VALUES (9,'codal_excel_source_metadata','2026-11-07 11:15:36')"
            ))
        monkeypatch.setattr(migration_runner, "_migration_list", lambda: migrations)
>       assert MigrationRunner(engine).upgrade() == 28
E       assert 29 == 28
E        +  where 29 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D34978F0>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D34978F0> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-290\test_f02_valid_controls_are_ac16\f02_historical_v9.sqlite))

src\tests\test_schema_integrity_parity.py:297: AssertionError
___ ERROR at setup of test_f02_valid_controls_are_accepted_on_full_supported_schemas[historical_v9-retired-control] ___

request = <SubRequest 'f02_lineage_engine' for <Function test_f02_valid_controls_are_accepted_on_full_supported_schemas[historical_v9-retired-control]>>
tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-290/test_f02_valid_controls_are_ac17')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001C9D3E76D20>

    @pytest.fixture(params=("metadata", "clean", "historical_v9"))
    def f02_lineage_engine(request, tmp_path, monkeypatch):
        from src.core.database import Base

        engine = create_engine(f"sqlite:///{tmp_path / f'f02_{request.param}.sqlite'}")
        if request.param == "metadata":
            Base.metadata.create_all(engine)
            migration_runner._apply_nullable_integrity_guards(engine)
        elif request.param == "clean":
            assert MigrationRunner(engine).upgrade() == 27
        else:
>           _upgrade_historical_v9_for_f02(engine, monkeypatch)

src\tests\test_schema_integrity_parity.py:311:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

engine = Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-290\test_f02_valid_controls_are_ac17\f02_historical_v9.sqlite)
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001C9D3E76D20>

    def _upgrade_historical_v9_for_f02(engine, monkeypatch):
        migrations = tuple(migration_runner._migration_list())
        monkeypatch.setattr(migration_runner, "_migration_list", lambda: migrations[:8])
        assert MigrationRunner(engine).upgrade() == 8
        with engine.begin() as connection:
            connection.exec_driver_sql(
                "ALTER TABLE raw_financial_facts ADD COLUMN source_sheet VARCHAR(200)"
            )
            connection.exec_driver_sql(
                "ALTER TABLE raw_financial_facts ADD COLUMN source_column_header VARCHAR(200)"
            )
            connection.execute(text(
                "INSERT INTO schema_migrations(version,name,applied_at) "
                "VALUES (9,'codal_excel_source_metadata','2026-11-07 11:15:36')"
            ))
        monkeypatch.setattr(migration_runner, "_migration_list", lambda: migrations)
>       assert MigrationRunner(engine).upgrade() == 28
E       assert 29 == 28
E        +  where 29 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D3E75C70>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D3E75C70> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-290\test_f02_valid_controls_are_ac17\f02_historical_v9.sqlite))

src\tests\test_schema_integrity_parity.py:297: AssertionError
_____________________ ERROR at setup of test_historical_v9_lineage_enforces_span_mutation_guards ______________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-290/test_historical_v9_lineage_enf0')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001C9D5A0ACF0>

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
>       assert MigrationRunner(engine).upgrade() == 28
E       assert 29 == 28
E        +  where 29 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D58FF110>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D58FF110> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-290\test_historical_v9_lineage_enf0\historical_template_catalog.sqlite))

src\tests\test_template_catalog_repository.py:112: AssertionError
________________ ERROR at setup of test_historical_v9_direct_sql_cross_node_span_guards_are_behavioral ________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-290/test_historical_v9_direct_sql_0')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001C9D5B8BB90>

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
>       assert MigrationRunner(engine).upgrade() == 28
E       assert 29 == 28
E        +  where 29 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D58C5A30>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D58C5A30> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-290\test_historical_v9_direct_sql_0\historical_template_catalog.sqlite))

src\tests\test_template_catalog_repository.py:112: AssertionError
___________ ERROR at setup of test_historical_v9_approved_definition_round_trip_preserves_partition_binding ___________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-290/test_historical_v9_approved_de0')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001C9D5A6CE30>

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
>       assert MigrationRunner(engine).upgrade() == 28
E       assert 29 == 28
E        +  where 29 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D5A6E8A0>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D5A6E8A0> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-290\test_historical_v9_approved_de0\historical_template_catalog.sqlite))

src\tests\test_template_catalog_repository.py:112: AssertionError
________ ERROR at setup of test_historical_v9_combined_slot_identity_mutation_is_rejected_with_inherited_span _________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-290/test_historical_v9_combined_sl0')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001C9D53A3920>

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
>       assert MigrationRunner(engine).upgrade() == 28
E       assert 29 == 28
E        +  where 29 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D54EABD0>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D54EABD0> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-290\test_historical_v9_combined_sl0\historical_template_catalog.sqlite))

src\tests\test_template_catalog_repository.py:112: AssertionError
====================================================== FAILURES =======================================================
____________________________ test_migration_eleven_adds_empty_append_only_canonical_store _____________________________

    def test_migration_eleven_adds_empty_append_only_canonical_store():
        engine = create_engine("sqlite:///:memory:")
        # Migration 11 creates the canonical share store; upgrade() continues to
        # the current clean-install schema head, which includes migrations 12–21.
>       assert MigrationRunner(engine).upgrade() == 27
E       assert 28 == 27
E        +  where 28 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D094C980>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D094C980> = MigrationRunner(Engine(sqlite:///:memory:))

src\tests\test_canonical_share_history.py:256: AssertionError
_____________________________ test_supported_v8_database_receives_additive_migration_nine _____________________________

monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001C9D1BE7500>
tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-290/test_supported_v8_database_rec0')

    def test_supported_v8_database_receives_additive_migration_nine(monkeypatch, tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'supported-v8.sqlite'}")
        migrations = tuple(migration_runner._migration_list())
        monkeypatch.setattr(migration_runner, "_migration_list", lambda: migrations[:8])
        assert MigrationRunner(engine).upgrade() == 8
        with engine.begin() as connection:
            connection.execute(text("CREATE TABLE legacy_sentinel (id INTEGER PRIMARY KEY, payload TEXT NOT NULL)"))
            connection.execute(text("INSERT INTO legacy_sentinel VALUES (1, 'preserve')"))
        monkeypatch.setattr(migration_runner, "_migration_list", lambda: migrations)
>       assert MigrationRunner(engine).upgrade() == 27
E       assert 28 == 27
E        +  where 28 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D1BE6960>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D1BE6960> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-290\test_supported_v8_database_rec0\supported-v8.sqlite))

src\tests\test_canonical_writer.py:400: AssertionError
_____________________________ test_migration_nine_legacy_lineage_recovers_from_v9_marker ______________________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-290/test_migration_nine_legacy_lin0')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001C9D1C36660>

    def test_migration_nine_legacy_lineage_recovers_from_v9_marker(tmp_path, monkeypatch):
        engine = create_engine(f"sqlite:///{tmp_path / 'historic-v9.sqlite'}")
        migrations = tuple(migration_runner._migration_list())

        # Construct a valid clean v1-v8 prefix, then add the historical v9 marker.
        # This lineage intentionally continues with the recovery migrations at
        # versions 10-28; it must not be subjected to the clean-lineage v10 preflight.
        monkeypatch.setattr(migration_runner, "_migration_list", lambda: migrations[:8])
        assert MigrationRunner(engine).upgrade() == 8
        with engine.begin() as connection:
            connection.execute(text(
                "INSERT INTO schema_migrations(version,name,applied_at) "
                "VALUES (9, 'codal_excel_source_metadata', '2026-01-01')"
            ))

        monkeypatch.setattr(migration_runner, "_migration_list", lambda: migrations)
>       assert MigrationRunner(engine).upgrade() == 28
E       assert 29 == 28
E        +  where 29 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D1C2BAD0>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D1C2BAD0> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-290\test_migration_nine_legacy_lin0\historic-v9.sqlite))

src\tests\test_canonical_writer.py:449: AssertionError
____________________________ test_company_csv_requires_exact_current_registration_contract ____________________________

    def test_company_csv_requires_exact_current_registration_contract():
>       engine, factory = _setup()
                          ^^^^^^^^

src\tests\test_company_csv_import.py:36:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    def _setup():
        engine = create_engine("sqlite:///:memory:")
>       assert MigrationRunner(engine).upgrade() == 27
E       assert 28 == 27
E        +  where 28 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D094C590>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D094C590> = MigrationRunner(Engine(sqlite:///:memory:))

src\tests\test_company_csv_import.py:20: AssertionError
________________________ test_company_csv_preview_rejects_duplicate_and_unknown_industry_rows _________________________

    def test_company_csv_preview_rejects_duplicate_and_unknown_industry_rows():
>       engine, factory = _setup()
                          ^^^^^^^^

src\tests\test_company_csv_import.py:47:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    def _setup():
        engine = create_engine("sqlite:///:memory:")
>       assert MigrationRunner(engine).upgrade() == 27
E       assert 28 == 27
E        +  where 28 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D19A4260>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D19A4260> = MigrationRunner(Engine(sqlite:///:memory:))

src\tests\test_company_csv_import.py:20: AssertionError
__________________________ test_company_csv_batch_registers_all_canonical_onboarding_records __________________________

    def test_company_csv_batch_registers_all_canonical_onboarding_records():
>       engine, factory = _setup()
                          ^^^^^^^^

src\tests\test_company_csv_import.py:59:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    def _setup():
        engine = create_engine("sqlite:///:memory:")
>       assert MigrationRunner(engine).upgrade() == 27
E       assert 28 == 27
E        +  where 28 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D1B01580>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D1B01580> = MigrationRunner(Engine(sqlite:///:memory:))

src\tests\test_company_csv_import.py:20: AssertionError
____________________ test_company_csv_preview_rejects_existing_company_conflicts_without_overwrite ____________________

    def test_company_csv_preview_rejects_existing_company_conflicts_without_overwrite():
>       engine, factory = _setup()
                          ^^^^^^^^

src\tests\test_company_csv_import.py:80:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    def _setup():
        engine = create_engine("sqlite:///:memory:")
>       assert MigrationRunner(engine).upgrade() == 27
E       assert 28 == 27
E        +  where 28 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D097ABD0>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D097ABD0> = MigrationRunner(Engine(sqlite:///:memory:))

src\tests\test_company_csv_import.py:20: AssertionError
________________________ test_company_csv_batch_rolls_back_every_row_when_a_registration_fails ________________________

monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001C9D1A2E6F0>

    def test_company_csv_batch_rolls_back_every_row_when_a_registration_fails(monkeypatch):
        from src.companies import csv_import

>       engine, factory = _setup()
                          ^^^^^^^^

src\tests\test_company_csv_import.py:97:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    def _setup():
        engine = create_engine("sqlite:///:memory:")
>       assert MigrationRunner(engine).upgrade() == 27
E       assert 28 == 27
E        +  where 28 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D1A2C0B0>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D1A2C0B0> = MigrationRunner(Engine(sqlite:///:memory:))

src\tests\test_company_csv_import.py:20: AssertionError
_____________________________ test_company_csv_rejects_unverified_and_placeholder_values ______________________________

    def test_company_csv_rejects_unverified_and_placeholder_values():
>       engine, factory = _setup()
                          ^^^^^^^^

src\tests\test_company_csv_import.py:129:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    def _setup():
        engine = create_engine("sqlite:///:memory:")
>       assert MigrationRunner(engine).upgrade() == 27
E       assert 28 == 27
E        +  where 28 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D1A2E270>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D1A2E270> = MigrationRunner(Engine(sqlite:///:memory:))

src\tests\test_company_csv_import.py:20: AssertionError
___________________________ test_company_csv_accepts_persian_digits_and_grouped_share_count ___________________________

    def test_company_csv_accepts_persian_digits_and_grouped_share_count():
        import csv
        import io

>       engine, factory = _setup()
                          ^^^^^^^^

src\tests\test_company_csv_import.py:146:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    def _setup():
        engine = create_engine("sqlite:///:memory:")
>       assert MigrationRunner(engine).upgrade() == 27
E       assert 28 == 27
E        +  where 28 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D1BE45F0>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D1BE45F0> = MigrationRunner(Engine(sqlite:///:memory:))

src\tests\test_company_csv_import.py:20: AssertionError
_____________________________ test_company_csv_rejects_header_only_file_and_extra_columns _____________________________

    def test_company_csv_rejects_header_only_file_and_extra_columns():
>       engine, factory = _setup()
                          ^^^^^^^^

src\tests\test_company_csv_import.py:168:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    def _setup():
        engine = create_engine("sqlite:///:memory:")
>       assert MigrationRunner(engine).upgrade() == 27
E       assert 28 == 27
E        +  where 28 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D1B56DE0>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D1B56DE0> = MigrationRunner(Engine(sqlite:///:memory:))

src\tests\test_company_csv_import.py:20: AssertionError
_________________________ test_company_csv_detects_case_insensitive_existing_ticker_conflict __________________________

    def test_company_csv_detects_case_insensitive_existing_ticker_conflict():
>       engine, factory = _setup()
                          ^^^^^^^^

src\tests\test_company_csv_import.py:184:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    def _setup():
        engine = create_engine("sqlite:///:memory:")
>       assert MigrationRunner(engine).upgrade() == 27
E       assert 28 == 27
E        +  where 28 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D1A2E240>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D1A2E240> = MigrationRunner(Engine(sqlite:///:memory:))

src\tests\test_company_csv_import.py:20: AssertionError
__________________________ test_company_csv_rejects_placeholder_even_in_optional_national_id __________________________

    def test_company_csv_rejects_placeholder_even_in_optional_national_id():
>       engine, factory = _setup()
                          ^^^^^^^^

src\tests\test_company_csv_import.py:199:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    def _setup():
        engine = create_engine("sqlite:///:memory:")
>       assert MigrationRunner(engine).upgrade() == 27
E       assert 28 == 27
E        +  where 28 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D1B80FB0>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D1B80FB0> = MigrationRunner(Engine(sqlite:///:memory:))

src\tests\test_company_csv_import.py:20: AssertionError
________________________ test_company_csv_accepts_historical_share_date_before_analyzer_start _________________________

    def test_company_csv_accepts_historical_share_date_before_analyzer_start():
>       engine, factory = _setup()
                          ^^^^^^^^

src\tests\test_company_csv_import.py:212:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    def _setup():
        engine = create_engine("sqlite:///:memory:")
>       assert MigrationRunner(engine).upgrade() == 27
E       assert 28 == 27
E        +  where 28 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D1C355B0>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D1C355B0> = MigrationRunner(Engine(sqlite:///:memory:))

src\tests\test_company_csv_import.py:20: AssertionError
______________________ test_company_fiscal_calendar_ui_loads_and_explicitly_updates_saved_month _______________________

monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001C9D31091F0>

    def test_company_fiscal_calendar_ui_loads_and_explicitly_updates_saved_month(monkeypatch):
        from sqlalchemy import create_engine
        from sqlalchemy.orm import Session, sessionmaker

        from src.companies.service import register_company
        from src.migrations.runner import MigrationRunner
        from src.models.canonical import CanonicalCompanyFiscalCalendar
        from src.models.entity import Industry

        engine = create_engine("sqlite:///:memory:")
>       assert MigrationRunner(engine).upgrade() == 27
E       AssertionError: assert 28 == 27
E        +  where 28 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D310A090>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D310A090> = <class 'src.migrations.runner.MigrationRunner'>(Engine(sqlite:///:memory:))

src\tests\test_company_fiscal_calendar_ui.py:37: AssertionError
__________________ test_company_registration_ui_commit_persists_company_binding_and_fiscal_calendar ___________________

monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001C9D31A0E60>

    def test_company_registration_ui_commit_persists_company_binding_and_fiscal_calendar(monkeypatch):
        from sqlalchemy import create_engine, select
        from sqlalchemy.orm import Session, sessionmaker

        from src.migrations.runner import MigrationRunner
        from src.models.canonical import CanonicalCompanyFiscalCalendar, CanonicalIdentityBinding
        from src.models.entity import Company, Industry

        engine = create_engine("sqlite:///:memory:")
>       assert MigrationRunner(engine).upgrade() == 27
E       AssertionError: assert 28 == 27
E        +  where 28 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D31A0C80>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D31A0C80> = <class 'src.migrations.runner.MigrationRunner'>(Engine(sqlite:///:memory:))

src\tests\test_company_registration_ui.py:39: AssertionError
_____________________ test_clean_migration_installs_feed_profile_catalog_and_nullable_run_binding _____________________

    def test_clean_migration_installs_feed_profile_catalog_and_nullable_run_binding():
        engine = create_engine("sqlite:///:memory:")
        try:
>           assert MigrationRunner(engine).upgrade() == 27
E           assert 28 == 27
E            +  where 28 = upgrade()
E            +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9CE5ABCE0>.upgrade
E            +      where <src.migrations.runner.MigrationRunner object at 0x000001C9CE5ABCE0> = MigrationRunner(Engine(sqlite:///:memory:))

src\tests\test_feed_profile_migration.py:18: AssertionError
___________________________ test_migration_guards_profile_approval_and_revoked_run_binding ____________________________

    def test_migration_guards_profile_approval_and_revoked_run_binding():
        engine = create_engine("sqlite:///:memory:")
        try:
>           assert MigrationRunner(engine).upgrade() == 27
E           assert 28 == 27
E            +  where 28 = upgrade()
E            +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D379CAA0>.upgrade
E            +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D379CAA0> = MigrationRunner(Engine(sqlite:///:memory:))

src\tests\test_feed_profile_migration.py:44: AssertionError
___________________________________ test_database_rejects_non_draft_version_insert ____________________________________

    def test_database_rejects_non_draft_version_insert():
        engine = create_engine("sqlite:///:memory:")
        try:
>           assert MigrationRunner(engine).upgrade() == 27
E           assert 28 == 27
E            +  where 28 = upgrade()
E            +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D384E150>.upgrade
E            +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D384E150> = MigrationRunner(Engine(sqlite:///:memory:))

src\tests\test_feed_profile_migration.py:131: AssertionError
____________________ test_historical_v9_metadata_lineage_continues_forward_without_losing_columns _____________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-290/test_historical_v9_metadata_li0')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001C9D326A0C0>

    def test_historical_v9_metadata_lineage_continues_forward_without_losing_columns(
        tmp_path, monkeypatch,
    ):
        engine = create_engine(f"sqlite:///{tmp_path / 'legacy_v9.sqlite'}")
        current = tuple(migration_runner._migration_list())
        monkeypatch.setattr(migration_runner, "_migration_list", lambda: current[:8])

        assert MigrationRunner(engine).upgrade() == 8
        with engine.begin() as connection:
            connection.exec_driver_sql(
                "ALTER TABLE raw_financial_facts ADD COLUMN source_sheet VARCHAR(200)"
            )
            connection.exec_driver_sql(
                "ALTER TABLE raw_financial_facts ADD COLUMN source_column_header VARCHAR(200)"
            )
            connection.execute(text(
                "INSERT INTO schema_migrations(version,name,applied_at) "
                "VALUES (9,'codal_excel_source_metadata','2026-11-07 11:15:36')"
            ))

        monkeypatch.setattr(migration_runner, "_migration_list", lambda: current)
        legacy_migrations = tuple(migration_runner._legacy_v9_recovery_migration_list())
        # Stop at historical-v9 version 18 so the following version-19 removal
        # is exercised against actual Forecast output tables and rows.
        monkeypatch.setattr(
            migration_runner, "_legacy_v9_recovery_migration_list",
            lambda: legacy_migrations[:9],
        )
        assert MigrationRunner(engine).upgrade() == 18

        LegacyForecastBase.metadata.create_all(bind=engine, tables=[
            LegacyForecastBase.metadata.tables["forecast_versions"],
            LegacyForecastBase.metadata.tables["forecast_input_refs"],
        ])
        with engine.begin() as connection:
            connection.exec_driver_sql(
                "CREATE TABLE lineage_rehearsal_sentinel (sentinel_key TEXT PRIMARY KEY, sentinel_value TEXT NOT NULL)"
            )
            connection.execute(text(
                "INSERT INTO lineage_rehearsal_sentinel(sentinel_key,sentinel_value) "
                "VALUES ('historical-v9','preserve-through-v20')"
            ))
            connection.execute(text(
                "INSERT INTO forecast_versions "
                "(company_id, forecast_period_id, forecast_horizon, scenario, "
                "version_number, forecast_timestamp, data_cutoff_datetime, "
                "model_version, forecast_method, data_quality, baseline_method, industry_code) "
                "VALUES (1, 1, '12M', 'BASE', 1, '2026-01-01', '2025-12-31', "
                "'V1', 'lineage-test', 'VALID', 'lineage-test', 'TEST')"
            ))
            forecast_id = connection.execute(text(
                "SELECT forecast_version_id FROM forecast_versions"
            )).scalar_one()
            connection.execute(text(
                "INSERT INTO forecast_input_refs(forecast_version_id,fact_key) "
                "VALUES (:forecast_id,'REVENUE')"
            ), {"forecast_id": forecast_id})

        monkeypatch.setattr(
            migration_runner, "_legacy_v9_recovery_migration_list",
            lambda: legacy_migrations,
        )
>       assert MigrationRunner(engine).upgrade() == 28
E       assert 29 == 28
E        +  where 29 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D326A330>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D326A330> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-290\test_historical_v9_metadata_li0\legacy_v9.sqlite))

src\tests\test_historical_v9_recovery_lineage.py:76: AssertionError
____________________________ test_clean_install_lineage_includes_company_template_catalog _____________________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-290/test_clean_install_lineage_inc0')

    def test_clean_install_lineage_includes_company_template_catalog(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'clean.sqlite'}")
>       assert MigrationRunner(engine).upgrade() == 27
E       assert 28 == 27
E        +  where 28 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D1B00380>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D1B00380> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-290\test_clean_install_lineage_inc0\clean.sqlite))

src\tests\test_historical_v9_recovery_lineage.py:180: AssertionError
______________________ test_clean_lineage_rejects_missing_intermediate_migration_before_applying ______________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-290/test_clean_lineage_rejects_mis0')

    def test_clean_lineage_rejects_missing_intermediate_migration_before_applying(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'clean_gap.sqlite'}")
        runner = MigrationRunner(engine)
>       assert runner.upgrade() == 27
E       assert 28 == 27
E        +  where 28 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D1E1F170>.upgrade

src\tests\test_historical_v9_recovery_lineage.py:246: AssertionError
_________________________ test_migration12_is_idempotent_and_preserves_prior_rows_and_schema __________________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-290/test_migration12_is_idempotent0')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001C9D36110D0>

    def test_migration12_is_idempotent_and_preserves_prior_rows_and_schema(tmp_path, monkeypatch):
        engine = create_engine(f"sqlite:///{tmp_path / 'preservation.sqlite'}")
        migrations = _migration_prefix(monkeypatch, 11)
        assert MigrationRunner(engine).upgrade() == 11
        with engine.begin() as connection:
            connection.execute(text(
                "INSERT INTO market_daily(company_id,jalali_year,jalali_month,jalali_day) VALUES (601,1404,1,1)"
            ))
            before_objects = dict(connection.execute(text(
                "SELECT type || ':' || name, sql FROM sqlite_master "
                "WHERE sql IS NOT NULL AND name NOT LIKE 'sqlite_%'"
            )).all())
        monkeypatch.setattr(migration_runner, "_migration_list", lambda: migrations)
>       assert MigrationRunner(engine).upgrade() == 27
E       assert 28 == 27
E        +  where 28 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D379E450>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D379E450> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-290\test_migration12_is_idempotent0\preservation.sqlite))

src\tests\test_migration_12_constraints.py:265: AssertionError
______________________ test_clean_and_historical_v9_lineages_include_distinct_retrofit_versions _______________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-290/test_clean_and_historical_v9_l0')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001C9D3E76D20>

    def test_clean_and_historical_v9_lineages_include_distinct_retrofit_versions(tmp_path, monkeypatch):
        clean_migrations = tuple(migration_runner._migration_list())
        legacy_migrations = tuple(migration_runner._legacy_v9_recovery_migration_list())
        clean_engine = create_engine(f"sqlite:///{tmp_path / 'clean.sqlite'}")
        monkeypatch.setattr(migration_runner, "_migration_list", lambda: clean_migrations[:20])
        assert MigrationRunner(clean_engine).upgrade() == 20
        with clean_engine.connect() as connection:
            # The seed-history table is introduced after the FK retrofit.
            assert "industry_catalog_seed_history" not in inspect(connection).get_table_names()
            preexisting_guards = set(connection.exec_driver_sql(
                "SELECT name FROM sqlite_master WHERE type='trigger' "
                "AND name LIKE 'trg_industry_catalog_seed_history_%'"
            ).scalars())
            assert preexisting_guards == set()
        monkeypatch.setattr(migration_runner, "_migration_list", lambda: clean_migrations)
>       assert MigrationRunner(clean_engine).upgrade() == 27
E       assert 28 == 27
E        +  where 28 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D1B10590>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D1B10590> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-290\test_clean_and_historical_v9_l0\clean.sqlite))

src\tests\test_migration_2_foreign_key_retrofit.py:237: AssertionError
_________________________ test_clean_lineage_candidate_rehearsal_migrates_only_new_candidate __________________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-290/test_clean_lineage_candidate_r0')

    def test_clean_lineage_candidate_rehearsal_migrates_only_new_candidate(tmp_path):
        source = tmp_path / "source-clean.db"
        candidate = tmp_path / "candidate-clean.db"
        engine = create_engine(f"sqlite:///{source.as_posix()}")
        try:
>           assert MigrationRunner(engine).upgrade() == 27
E           assert 28 == 27
E            +  where 28 = upgrade()
E            +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D563ADB0>.upgrade
E            +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D563ADB0> = MigrationRunner(Engine(sqlite:///C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-290/test_clean_lineage_candidate_r0/source-clean.db))

src\tests\test_rehearse_sqlite_migration_candidate.py:23: AssertionError
_________________________ test_historical_v9_v13_source_rehearses_forward_to_v28_on_candidate _________________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-290/test_historical_v9_v13_source_0')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001C9D5582900>

    def test_historical_v9_v13_source_rehearses_forward_to_v28_on_candidate(tmp_path, monkeypatch):
        source = tmp_path / "source-historical-v9-v13.db"
        candidate = tmp_path / "candidate-historical-v9-v28.db"
        clean_migrations = tuple(migration_runner._migration_list())
        legacy_migrations = tuple(migration_runner._legacy_v9_recovery_migration_list())

        engine = create_engine(f"sqlite:///{source.as_posix()}")
        monkeypatch.setattr(migration_runner, "_migration_list", lambda: clean_migrations[:8])
        assert MigrationRunner(engine).upgrade() == 8

        with engine.begin() as connection:
            connection.exec_driver_sql(
                "ALTER TABLE raw_financial_facts ADD COLUMN source_sheet VARCHAR(200)"
            )
            connection.exec_driver_sql(
                "ALTER TABLE raw_financial_facts ADD COLUMN source_column_header VARCHAR(200)"
            )
            connection.execute(text(
                "INSERT INTO schema_migrations(version,name,applied_at) "
                "VALUES (9,'codal_excel_source_metadata','2026-11-07 11:15:36')"
            ))
            connection.exec_driver_sql(
                "CREATE TABLE rehearsal_sentinel (sentinel_key TEXT PRIMARY KEY, sentinel_value TEXT NOT NULL)"
            )
            connection.execute(text(
                "INSERT INTO rehearsal_sentinel(sentinel_key,sentinel_value) "
                "VALUES ('historical-v9','preserve')"
            ))

        monkeypatch.setattr(
            migration_runner,
            "_legacy_v9_recovery_migration_list",
            lambda: legacy_migrations[:4],
        )
        assert MigrationRunner(engine).upgrade() == 13
        engine.dispose()

        monkeypatch.setattr(
            migration_runner,
            "_legacy_v9_recovery_migration_list",
            lambda: legacy_migrations,
        )
        source_before = source.read_bytes()
        result = rehearse_candidate(source, candidate, lineage="historical-v9")

>       assert result["final_version"] == 28
E       assert 29 == 28

src\tests\test_rehearse_sqlite_migration_candidate.py:81: AssertionError
______________________ test_candidate_rehearsal_refuses_wrong_lineage_without_creating_candidate ______________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-290/test_candidate_rehearsal_refus0')

    def test_candidate_rehearsal_refuses_wrong_lineage_without_creating_candidate(tmp_path):
        source = tmp_path / "source-clean.db"
        candidate = tmp_path / "candidate.db"
        engine = create_engine(f"sqlite:///{source.as_posix()}")
        try:
>           assert MigrationRunner(engine).upgrade() == 27
E           assert 28 == 27
E            +  where 28 = upgrade()
E            +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D3E89CA0>.upgrade
E            +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D3E89CA0> = MigrationRunner(Engine(sqlite:///C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-290/test_candidate_rehearsal_refus0/source-clean.db))

src\tests\test_rehearse_sqlite_migration_candidate.py:113: AssertionError
________________________________ test_candidate_rehearsal_refuses_existing_destination ________________________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-290/test_candidate_rehearsal_refus1')

    def test_candidate_rehearsal_refuses_existing_destination(tmp_path):
        source = tmp_path / "source-clean.db"
        candidate = tmp_path / "candidate.db"
        engine = create_engine(f"sqlite:///{source.as_posix()}")
        try:
>           assert MigrationRunner(engine).upgrade() == 27
E           assert 28 == 27
E            +  where 28 = upgrade()
E            +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D3E8A690>.upgrade
E            +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D3E8A690> = MigrationRunner(Engine(sqlite:///C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-290/test_candidate_rehearsal_refus1/source-clean.db))

src\tests\test_rehearse_sqlite_migration_candidate.py:128: AssertionError
____________________ test_canonical_approval_database_defaults_match_metadata_and_both_migrations _____________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-290/test_canonical_approval_databa0')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001C9D3E777D0>

    def test_canonical_approval_database_defaults_match_metadata_and_both_migrations(
        tmp_path, monkeypatch
    ):
        metadata_engine = create_engine(f"sqlite:///{tmp_path / 'metadata.sqlite'}")
        CanonicalApproval.__table__.create(metadata_engine)
        clean_engine = create_engine(f"sqlite:///{tmp_path / 'clean.sqlite'}")
>       assert MigrationRunner(clean_engine).upgrade() == 27
E       assert 28 == 27
E        +  where 28 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D3E75B20>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D3E75B20> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-290\test_canonical_approval_databa0\clean.sqlite))

src\tests\test_schema_integrity_parity.py:143: AssertionError
_________________ test_jalali_guards_reject_invalid_direct_sql_insert_and_update[market_daily-clean] __________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-290/test_jalali_guards_reject_inva0')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001C9D563A360>, lineage = 'clean', table = 'market_daily'

    @pytest.mark.parametrize("lineage", ["clean", "historical_v9"])
    @pytest.mark.parametrize("table", ["market_daily", "fx_rates"])
    def test_jalali_guards_reject_invalid_direct_sql_insert_and_update(
        tmp_path, monkeypatch, lineage, table
    ):
        engine = create_engine(f"sqlite:///{tmp_path / f'{lineage}_{table}.sqlite'}")
        if lineage == "clean":
>           assert MigrationRunner(engine).upgrade() == 27
E           assert 28 == 27
E            +  where 28 = upgrade()
E            +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D56397C0>.upgrade
E            +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D56397C0> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-290\test_jalali_guards_reject_inva0\clean_market_daily.sqlite))

src\tests\test_schema_integrity_parity.py:208: AssertionError
_____________ test_jalali_guards_reject_invalid_direct_sql_insert_and_update[market_daily-historical_v9] ______________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-290/test_jalali_guards_reject_inva1')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001C9D3D5E5A0>, lineage = 'historical_v9'
table = 'market_daily'

    @pytest.mark.parametrize("lineage", ["clean", "historical_v9"])
    @pytest.mark.parametrize("table", ["market_daily", "fx_rates"])
    def test_jalali_guards_reject_invalid_direct_sql_insert_and_update(
        tmp_path, monkeypatch, lineage, table
    ):
        engine = create_engine(f"sqlite:///{tmp_path / f'{lineage}_{table}.sqlite'}")
        if lineage == "clean":
            assert MigrationRunner(engine).upgrade() == 27
        else:
>           _upgrade_historical_v9(engine, monkeypatch)

src\tests\test_schema_integrity_parity.py:210:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

engine = Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-290\test_jalali_guards_reject_inva1\historical_v9_market_daily.sqlite)
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001C9D3D5E5A0>

    def _upgrade_historical_v9(engine, monkeypatch):
        migrations = tuple(migration_runner._migration_list())
        monkeypatch.setattr(migration_runner, "_migration_list", lambda: migrations[:8])
        assert MigrationRunner(engine).upgrade() == 8
        with engine.begin() as connection:
            connection.exec_driver_sql(
                "ALTER TABLE raw_financial_facts ADD COLUMN source_sheet VARCHAR(200)"
            )
            connection.exec_driver_sql(
                "ALTER TABLE raw_financial_facts ADD COLUMN source_column_header VARCHAR(200)"
            )
            connection.execute(text(
                "INSERT INTO schema_migrations(version,name,applied_at) "
                "VALUES (9,'codal_excel_source_metadata','2026-11-07 11:15:36')"
            ))
        monkeypatch.setattr(migration_runner, "_migration_list", lambda: migrations)
>       assert MigrationRunner(engine).upgrade() == 28
E       assert 29 == 28
E        +  where 29 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D3E6B6E0>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D3E6B6E0> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-290\test_jalali_guards_reject_inva1\historical_v9_market_daily.sqlite))

src\tests\test_schema_integrity_parity.py:198: AssertionError
___________________ test_jalali_guards_reject_invalid_direct_sql_insert_and_update[fx_rates-clean] ____________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-290/test_jalali_guards_reject_inva2')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001C9D3D5E240>, lineage = 'clean', table = 'fx_rates'

    @pytest.mark.parametrize("lineage", ["clean", "historical_v9"])
    @pytest.mark.parametrize("table", ["market_daily", "fx_rates"])
    def test_jalali_guards_reject_invalid_direct_sql_insert_and_update(
        tmp_path, monkeypatch, lineage, table
    ):
        engine = create_engine(f"sqlite:///{tmp_path / f'{lineage}_{table}.sqlite'}")
        if lineage == "clean":
>           assert MigrationRunner(engine).upgrade() == 27
E           assert 28 == 27
E            +  where 28 = upgrade()
E            +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D3D5FF50>.upgrade
E            +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D3D5FF50> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-290\test_jalali_guards_reject_inva2\clean_fx_rates.sqlite))

src\tests\test_schema_integrity_parity.py:208: AssertionError
_______________ test_jalali_guards_reject_invalid_direct_sql_insert_and_update[fx_rates-historical_v9] ________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-290/test_jalali_guards_reject_inva3')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001C9D3E8A150>, lineage = 'historical_v9'
table = 'fx_rates'

    @pytest.mark.parametrize("lineage", ["clean", "historical_v9"])
    @pytest.mark.parametrize("table", ["market_daily", "fx_rates"])
    def test_jalali_guards_reject_invalid_direct_sql_insert_and_update(
        tmp_path, monkeypatch, lineage, table
    ):
        engine = create_engine(f"sqlite:///{tmp_path / f'{lineage}_{table}.sqlite'}")
        if lineage == "clean":
            assert MigrationRunner(engine).upgrade() == 27
        else:
>           _upgrade_historical_v9(engine, monkeypatch)

src\tests\test_schema_integrity_parity.py:210:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

engine = Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-290\test_jalali_guards_reject_inva3\historical_v9_fx_rates.sqlite)
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001C9D3E8A150>

    def _upgrade_historical_v9(engine, monkeypatch):
        migrations = tuple(migration_runner._migration_list())
        monkeypatch.setattr(migration_runner, "_migration_list", lambda: migrations[:8])
        assert MigrationRunner(engine).upgrade() == 8
        with engine.begin() as connection:
            connection.exec_driver_sql(
                "ALTER TABLE raw_financial_facts ADD COLUMN source_sheet VARCHAR(200)"
            )
            connection.exec_driver_sql(
                "ALTER TABLE raw_financial_facts ADD COLUMN source_column_header VARCHAR(200)"
            )
            connection.execute(text(
                "INSERT INTO schema_migrations(version,name,applied_at) "
                "VALUES (9,'codal_excel_source_metadata','2026-11-07 11:15:36')"
            ))
        monkeypatch.setattr(migration_runner, "_migration_list", lambda: migrations)
>       assert MigrationRunner(engine).upgrade() == 28
E       assert 29 == 28
E        +  where 29 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D5582150>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D5582150> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-290\test_jalali_guards_reject_inva3\historical_v9_fx_rates.sqlite))

src\tests\test_schema_integrity_parity.py:198: AssertionError
___________________ test_share_history_ui_commits_start_date_and_observation_for_reopened_sessions ____________________

monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001C9D77D0830>

    def test_share_history_ui_commits_start_date_and_observation_for_reopened_sessions(monkeypatch):
        from sqlalchemy import create_engine, select
        from sqlalchemy.orm import Session, sessionmaker

        from src.migrations.runner import MigrationRunner
        from src.models.canonical_share import CanonicalShareObservation, CompanySoftwareLifecycle
        from src.models.entity import Company, Industry

        engine = create_engine("sqlite:///:memory:")
>       assert MigrationRunner(engine).upgrade() == 27
E       AssertionError: assert 28 == 27
E        +  where 28 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D77D2A20>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D77D2A20> = <class 'src.migrations.runner.MigrationRunner'>(Engine(sqlite:///:memory:))

src\tests\test_share_history_ui.py:34: AssertionError
______________________ test_clean_install_migrations_reach_current_head_without_forecast_tables _______________________

    def test_clean_install_migrations_reach_current_head_without_forecast_tables():
        engine = create_engine("sqlite:///:memory:")
        runner = MigrationRunner(engine)

>       assert runner.upgrade() == 27
E       assert 28 == 27
E        +  where 28 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D78171A0>.upgrade

src\tests\test_stage1_database_integrity.py:35: AssertionError
______________________________ test_clean_v17_final_migration_preserves_source_sentinels ______________________________

monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001C9D5638AD0>

    def test_clean_v17_final_migration_preserves_source_sentinels(monkeypatch):
        engine = create_engine("sqlite:///:memory:")
        migrations = tuple(migration_runner._migration_list())
        monkeypatch.setattr(migration_runner, "_migration_list", lambda: migrations[:17])
        runner = MigrationRunner(engine)
        assert runner.upgrade() == 17

        LegacyForecastBase.metadata.create_all(bind=engine, tables=[
            LegacyForecastBase.metadata.tables["forecast_versions"],
            LegacyForecastBase.metadata.tables["forecast_input_refs"],
        ])
        with engine.begin() as connection:
            connection.execute(text(
                "INSERT INTO raw_financial_facts "
                "(company_id, report_version_id, period_id, raw_item_name) "
                "VALUES (1, 1, 1, 'task056-raw-sentinel')"
            ))
            connection.execute(text(
                "INSERT INTO normalized_financial_facts "
                "(company_id, period_id, metric_id, raw_fact_id, value_irr, "
                "source_report_version_id, quality_status) "
                "VALUES (1, 1, 1, 1, 456, 1, 'VALID')"
            ))
            connection.execute(text(
                "INSERT INTO forecast_versions "
                "(company_id, forecast_period_id, forecast_horizon, scenario, "
                "version_number, forecast_timestamp, data_cutoff_datetime, "
                "model_version, forecast_method, data_quality, baseline_method, industry_code) "
                "VALUES (1, 1, '12M', 'BASE', 1, '2026-01-01', '2025-12-31', "
                "'V1', 'test', 'VALID', 'test', 'TEST')"
            ))
            forecast_id = connection.execute(text(
                "SELECT forecast_version_id FROM forecast_versions"
            )).scalar_one()
            connection.execute(text(
                "INSERT INTO forecast_input_refs (forecast_version_id, fact_key) "
                "VALUES (:forecast_id, 'REVENUE')"
            ), {"forecast_id": forecast_id})

        monkeypatch.setattr(migration_runner, "_migration_list", lambda: migrations)
>       assert runner.upgrade() == 27
E       assert 28 == 27
E        +  where 28 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D5639CD0>.upgrade

src\tests\test_stage1_database_integrity.py:97: AssertionError
_______________________ test_version_seven_upgrade_removes_only_legacy_forecast_tables_and_rows _______________________

    def test_version_seven_upgrade_removes_only_legacy_forecast_tables_and_rows():
        engine = create_engine("sqlite:///:memory:")
        Base.metadata.create_all(bind=engine)
        LegacyForecastBase.metadata.create_all(bind=engine)
        with engine.begin() as connection:
            connection.execute(text("CREATE TABLE schema_migrations (version INTEGER PRIMARY KEY, name VARCHAR(200) NOT NULL, applied_at DATETIME NOT NULL)"))
            for migration in migration_runner._migration_list():
                if migration.version > 7:
                    break
                connection.execute(
                    text("INSERT INTO schema_migrations (version, name, applied_at) VALUES (:v, :n, '2024-01-01')"),
                    {"v": migration.version, "n": migration.name},
                )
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
>       assert runner.upgrade() == 27
E       assert 28 == 27
E        +  where 28 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D38938F0>.upgrade

src\tests\test_stage1_database_integrity.py:142: AssertionError
_________________________ test_legacy_v9_lineage_removes_forecast_tables_at_version_nineteen __________________________

    def test_legacy_v9_lineage_removes_forecast_tables_at_version_nineteen():
        engine = create_engine("sqlite:///:memory:")
        runner = MigrationRunner(engine)
>       assert runner.upgrade() == 27
E       assert 28 == 27
E        +  where 28 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D3D45AF0>.upgrade

src\tests\test_stage1_database_integrity.py:161: AssertionError
___________________________ test_migration_runner_upgrades_empty_database_and_is_idempotent ___________________________

    def test_migration_runner_upgrades_empty_database_and_is_idempotent():
        migration_engine = create_engine("sqlite:///:memory:")
        runner = MigrationRunner(migration_engine)
        assert runner.current_version() == 0
>       assert runner.upgrade() == 27
E       assert 28 == 27
E        +  where 28 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D3DD12B0>.upgrade

src\tests\test_stage1_rules.py:360: AssertionError
______________ test_canonical_financial_period_jalali_guards_run_through_both_migration_lineages[clean] _______________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-290/test_canonical_financial_perio0')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001C9D3DF0F80>, lineage = 'clean'

    @pytest.mark.parametrize("lineage", ["clean", "historical_v9"])
    def test_canonical_financial_period_jalali_guards_run_through_both_migration_lineages(
        tmp_path, monkeypatch, lineage
    ):
        engine = create_engine(f"sqlite:///{tmp_path / f'{lineage}_canonical_periods.sqlite'}")
        migrations = tuple(migration_runner._migration_list())

        if lineage == "clean":
>           assert MigrationRunner(engine).upgrade() == 27
E           assert 28 == 27
E            +  where 28 = upgrade()
E            +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D6ED7EF0>.upgrade
E            +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D6ED7EF0> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-290\test_canonical_financial_perio0\clean_canonical_periods.sqlite))

src\tests\test_task017_model_constraints.py:218: AssertionError
__________ test_canonical_financial_period_jalali_guards_run_through_both_migration_lineages[historical_v9] ___________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-290/test_canonical_financial_perio1')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001C9D5044A70>, lineage = 'historical_v9'

    @pytest.mark.parametrize("lineage", ["clean", "historical_v9"])
    def test_canonical_financial_period_jalali_guards_run_through_both_migration_lineages(
        tmp_path, monkeypatch, lineage
    ):
        engine = create_engine(f"sqlite:///{tmp_path / f'{lineage}_canonical_periods.sqlite'}")
        migrations = tuple(migration_runner._migration_list())

        if lineage == "clean":
            assert MigrationRunner(engine).upgrade() == 27
            expected_version = 27
        else:
            # Reconstruct the supported historical-v9 prefix: clean v1-v8,
            # the historical CODAL v9 marker, then the v10-v22 continuation.
            monkeypatch.setattr(migration_runner, "_migration_list", lambda: migrations[:8])
            assert MigrationRunner(engine).upgrade() == 8
            with engine.begin() as connection:
                connection.exec_driver_sql(
                    "ALTER TABLE raw_financial_facts ADD COLUMN source_sheet VARCHAR(200)"
                )
                connection.exec_driver_sql(
                    "ALTER TABLE raw_financial_facts ADD COLUMN source_column_header VARCHAR(200)"
                )
                connection.execute(text(
                    "INSERT INTO schema_migrations(version,name,applied_at) "
                    "VALUES (9,'codal_excel_source_metadata','2026-11-07 11:15:36')"
                ))
            monkeypatch.setattr(migration_runner, "_migration_list", lambda: migrations)
>           assert MigrationRunner(engine).upgrade() == 28
E           assert 29 == 28
E            +  where 29 = upgrade()
E            +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D303CFE0>.upgrade
E            +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D303CFE0> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-290\test_canonical_financial_perio1\historical_v9_canonical_periods.sqlite))

src\tests\test_task017_model_constraints.py:237: AssertionError
________________________ test_runner_empty_upgrade_repeated_upgrade_and_single_history_entries ________________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-290/test_runner_empty_upgrade_repe0')

    def test_runner_empty_upgrade_repeated_upgrade_and_single_history_entries(tmp_path):
        empty_engine = create_engine(f"sqlite:///{tmp_path / 'empty.sqlite'}")
        runner = MigrationRunner(empty_engine)
>       assert runner.upgrade() == runner.upgrade() == 27
E       assert 28 == 27
E        +  where 28 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D5061EB0>.upgrade

src\tests\test_task017_model_constraints.py:313: AssertionError
_________________________ test_runner_recognizes_legacy_baseline_without_losing_business_row __________________________

db = Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-290\test_runner_recognizes_legacy_0\constraints.sqlite)

    def test_runner_recognizes_legacy_baseline_without_losing_business_row(db):
        with db.begin() as c:
            c.execute(text("CREATE TABLE legacy_business (id INTEGER PRIMARY KEY, payload TEXT NOT NULL)"))
            c.execute(text("INSERT INTO legacy_business VALUES (1, 'keep')"))
>       assert MigrationRunner(db).upgrade() == 27
E       assert 28 == 27
E        +  where 28 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D50630B0>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D50630B0> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-290\test_runner_recognizes_legacy_0\constraints.sqlite))

src\tests\test_task017_model_constraints.py:324: AssertionError
___________________ test_shared_bank_scope_migration_rebuilds_legacy_root_and_preserves_version_fk ____________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-290/test_shared_bank_scope_migrati0')

    def test_shared_bank_scope_migration_rebuilds_legacy_root_and_preserves_version_fk(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'legacy_template_scope.sqlite'}")
>       assert MigrationRunner(engine).upgrade() == 27
E       assert 28 == 27
E        +  where 28 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D3163830>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D3163830> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-290\test_shared_bank_scope_migrati0\legacy_template_scope.sqlite))

src\tests\test_template_catalog_repository.py:139: AssertionError
____________________ test_shared_bank_scope_migration_rolls_back_when_custom_trigger_restore_fails ____________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-290/test_shared_bank_scope_migrati1')

    def test_shared_bank_scope_migration_rolls_back_when_custom_trigger_restore_fails(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'legacy_template_scope_rollback.sqlite'}")
>       assert MigrationRunner(engine).upgrade() == 27
E       assert 28 == 27
E        +  where 28 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D3240B60>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001C9D3240B60> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-290\test_shared_bank_scope_migrati1\legacy_template_scope_rollback.sqlite))

src\tests\test_template_catalog_repository.py:228: AssertionError
______________________ test_clean_lineage_runs_scope_rebuild_with_data_and_custom_schema_objects ______________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-290/test_clean_lineage_runs_scope_0')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001C9D5C46840>

    def test_clean_lineage_runs_scope_rebuild_with_data_and_custom_schema_objects(tmp_path, monkeypatch):
        """Exercise clean v16->v19 as one forward path across the v17 root rebuild."""
        engine = create_engine(f"sqlite:///{tmp_path / 'clean_scope_lineage.sqlite'}")
        migrations = tuple(migration_runner._migration_list())
        monkeypatch.setattr(migration_runner, "_migration_list", lambda: migrations[:16])
        assert MigrationRunner(engine).upgrade() == 16

        with Session(engine) as session:
            with session.begin():
                industry = Industry(industry_code="BANK", industry_name="Bank")
                session.add(industry)
                session.flush()
                company = Company(
                    ticker="CLEAN-LINEAGE", company_name="Clean Lineage Bank",
                    codal_symbol="clean-lineage-bank", industry_id=industry.industry_id,
                )
                session.add(company)
                session.flush()
                company_id = company.company_id
                second_company = Company(
                    ticker="CLEAN-LINEAGE-2", company_name="Second Clean Lineage Bank",
                    codal_symbol="clean-lineage-bank-2", industry_id=industry.industry_id,
                )
                session.add(second_company)
                session.flush()
                second_company_id = second_company.company_id

        with engine.begin() as connection:
            connection.execute(text(
                "INSERT INTO company_table_template "
                "(template_id,company_id,report_type_id,created_at,created_by) "
                "VALUES ('clean-lineage-template',:company_id,'PERIODIC_FINANCIAL',"
                "'2026-01-01 00:00:00','before-v17')"
            ), {"company_id": company_id})
            connection.execute(text(
                "INSERT INTO company_table_template_version "
                "(template_id,version_number,version_label,status,source_workbook_sha256,"
                "template_sha256,template_schema_version,created_at,created_by) "
                "VALUES ('clean-lineage-template',1,'1','DRAFT',:source,:template,1,"
                "'2026-01-01 00:00:00','lineage-test')"
            ), {"source": "a" * 64, "template": "b" * 64})
            connection.exec_driver_sql(
                "CREATE INDEX ix_clean_lineage_template_created_by "
                "ON company_table_template(created_by)"
            )
            connection.exec_driver_sql(
                "CREATE TABLE clean_lineage_template_audit (template_id TEXT NOT NULL)"
            )
            connection.exec_driver_sql(
                "CREATE TRIGGER trg_clean_lineage_template_audit "
                "AFTER INSERT ON company_table_template "
                "BEGIN INSERT INTO clean_lineage_template_audit(template_id) "
                "VALUES (NEW.template_id); END"
            )

        monkeypatch.setattr(migration_runner, "_migration_list", lambda: migrations)
        runner = MigrationRunner(engine)
>       assert runner.upgrade() == 27
E       assert 28 == 27
E        +  where 28 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001C9D5A0BA40>.upgrade

src\tests\test_template_catalog_repository.py:1320: AssertionError
=============================================== short test summary info ===============================================
FAILED src/tests/test_canonical_share_history.py::test_migration_eleven_adds_empty_append_only_canonical_store - assert 28 == 27
FAILED src/tests/test_canonical_writer.py::test_supported_v8_database_receives_additive_migration_nine - assert 28 == 27
FAILED src/tests/test_canonical_writer.py::test_migration_nine_legacy_lineage_recovers_from_v9_marker - assert 29 == 28
FAILED src/tests/test_company_csv_import.py::test_company_csv_requires_exact_current_registration_contract - assert 28 == 27
FAILED src/tests/test_company_csv_import.py::test_company_csv_preview_rejects_duplicate_and_unknown_industry_rows - assert 28 == 27
FAILED src/tests/test_company_csv_import.py::test_company_csv_batch_registers_all_canonical_onboarding_records - assert 28 == 27
FAILED src/tests/test_company_csv_import.py::test_company_csv_preview_rejects_existing_company_conflicts_without_overwrite - assert 28 == 27
FAILED src/tests/test_company_csv_import.py::test_company_csv_batch_rolls_back_every_row_when_a_registration_fails - assert 28 == 27
FAILED src/tests/test_company_csv_import.py::test_company_csv_rejects_unverified_and_placeholder_values - assert 28 == 27
FAILED src/tests/test_company_csv_import.py::test_company_csv_accepts_persian_digits_and_grouped_share_count - assert 28 == 27
FAILED src/tests/test_company_csv_import.py::test_company_csv_rejects_header_only_file_and_extra_columns - assert 28 == 27
FAILED src/tests/test_company_csv_import.py::test_company_csv_detects_case_insensitive_existing_ticker_conflict - assert 28 == 27
FAILED src/tests/test_company_csv_import.py::test_company_csv_rejects_placeholder_even_in_optional_national_id - assert 28 == 27
FAILED src/tests/test_company_csv_import.py::test_company_csv_accepts_historical_share_date_before_analyzer_start - assert 28 == 27
FAILED src/tests/test_company_fiscal_calendar_ui.py::test_company_fiscal_calendar_ui_loads_and_explicitly_updates_saved_month - AssertionError: assert 28 == 27
FAILED src/tests/test_company_registration_ui.py::test_company_registration_ui_commit_persists_company_binding_and_fiscal_calendar - AssertionError: assert 28 == 27
FAILED src/tests/test_feed_profile_migration.py::test_clean_migration_installs_feed_profile_catalog_and_nullable_run_binding - assert 28 == 27
FAILED src/tests/test_feed_profile_migration.py::test_migration_guards_profile_approval_and_revoked_run_binding - assert 28 == 27
FAILED src/tests/test_feed_profile_migration.py::test_database_rejects_non_draft_version_insert - assert 28 == 27
FAILED src/tests/test_historical_v9_recovery_lineage.py::test_historical_v9_metadata_lineage_continues_forward_without_losing_columns - assert 29 == 28
FAILED src/tests/test_historical_v9_recovery_lineage.py::test_clean_install_lineage_includes_company_template_catalog - assert 28 == 27
FAILED src/tests/test_historical_v9_recovery_lineage.py::test_clean_lineage_rejects_missing_intermediate_migration_before_applying - assert 28 == 27
FAILED src/tests/test_migration_12_constraints.py::test_migration12_is_idempotent_and_preserves_prior_rows_and_schema - assert 28 == 27
FAILED src/tests/test_migration_2_foreign_key_retrofit.py::test_clean_and_historical_v9_lineages_include_distinct_retrofit_versions - assert 28 == 27
FAILED src/tests/test_rehearse_sqlite_migration_candidate.py::test_clean_lineage_candidate_rehearsal_migrates_only_new_candidate - assert 28 == 27
FAILED src/tests/test_rehearse_sqlite_migration_candidate.py::test_historical_v9_v13_source_rehearses_forward_to_v28_on_candidate - assert 29 == 28
FAILED src/tests/test_rehearse_sqlite_migration_candidate.py::test_candidate_rehearsal_refuses_wrong_lineage_without_creating_candidate - assert 28 == 27
FAILED src/tests/test_rehearse_sqlite_migration_candidate.py::test_candidate_rehearsal_refuses_existing_destination - assert 28 == 27
FAILED src/tests/test_schema_integrity_parity.py::test_canonical_approval_database_defaults_match_metadata_and_both_migrations - assert 28 == 27
FAILED src/tests/test_schema_integrity_parity.py::test_jalali_guards_reject_invalid_direct_sql_insert_and_update[market_daily-clean] - assert 28 == 27
FAILED src/tests/test_schema_integrity_parity.py::test_jalali_guards_reject_invalid_direct_sql_insert_and_update[market_daily-historical_v9] - assert 29 == 28
FAILED src/tests/test_schema_integrity_parity.py::test_jalali_guards_reject_invalid_direct_sql_insert_and_update[fx_rates-clean] - assert 28 == 27
FAILED src/tests/test_schema_integrity_parity.py::test_jalali_guards_reject_invalid_direct_sql_insert_and_update[fx_rates-historical_v9] - assert 29 == 28
FAILED src/tests/test_share_history_ui.py::test_share_history_ui_commits_start_date_and_observation_for_reopened_sessions - AssertionError: assert 28 == 27
FAILED src/tests/test_stage1_database_integrity.py::test_clean_install_migrations_reach_current_head_without_forecast_tables - assert 28 == 27
FAILED src/tests/test_stage1_database_integrity.py::test_clean_v17_final_migration_preserves_source_sentinels - assert 28 == 27
FAILED src/tests/test_stage1_database_integrity.py::test_version_seven_upgrade_removes_only_legacy_forecast_tables_and_rows - assert 28 == 27
FAILED src/tests/test_stage1_database_integrity.py::test_legacy_v9_lineage_removes_forecast_tables_at_version_nineteen - assert 28 == 27
FAILED src/tests/test_stage1_rules.py::test_migration_runner_upgrades_empty_database_and_is_idempotent - assert 28 == 27
FAILED src/tests/test_task017_model_constraints.py::test_canonical_financial_period_jalali_guards_run_through_both_migration_lineages[clean] - assert 28 == 27
FAILED src/tests/test_task017_model_constraints.py::test_canonical_financial_period_jalali_guards_run_through_both_migration_lineages[historical_v9] - assert 29 == 28
FAILED src/tests/test_task017_model_constraints.py::test_runner_empty_upgrade_repeated_upgrade_and_single_history_entries - assert 28 == 27
FAILED src/tests/test_task017_model_constraints.py::test_runner_recognizes_legacy_baseline_without_losing_business_row - assert 28 == 27
FAILED src/tests/test_template_catalog_repository.py::test_shared_bank_scope_migration_rebuilds_legacy_root_and_preserves_version_fk - assert 28 == 27
FAILED src/tests/test_template_catalog_repository.py::test_shared_bank_scope_migration_rolls_back_when_custom_trigger_restore_fails - assert 28 == 27
FAILED src/tests/test_template_catalog_repository.py::test_clean_lineage_runs_scope_rebuild_with_data_and_custom_schema_objects - assert 28 == 27
ERROR src/tests/test_authentication.py::test_initial_admin_login_creates_pbkdf2_account_and_revocable_session - assert 28 == 27
ERROR src/tests/test_authentication.py::test_wrong_password_locks_account_after_five_attempts - assert 28 == 27
ERROR src/tests/test_authentication.py::test_viewer_cannot_correct_and_admin_can_create_market_approver - assert 28 == 27
ERROR src/tests/test_authentication.py::test_initial_admin_can_only_be_bootstrapped_once - assert 28 == 27
ERROR src/tests/test_canonical_writer.py::test_readiness_rejects_company_without_initial_share_baseline - assert 28 == 27
ERROR src/tests/test_canonical_writer.py::test_synthetic_xlsx_runs_reader_match_admission_writer_and_readback - assert 28 == 27
ERROR src/tests/test_canonical_writer.py::test_migration_ten_is_repeatable_and_preserves_supported_legacy_rows - assert 28 == 27
ERROR src/tests/test_canonical_writer.py::test_migration_ten_adds_jalali_keys_scope_and_source_token_and_is_idempotent - assert 28 == 27
ERROR src/tests/test_canonical_writer.py::test_migration_nine_enforces_unique_company_symbols_but_allows_missing_codal_symbol - assert 28 == 27
ERROR src/tests/test_canonical_writer.py::test_shared_bank_template_root_is_industry_scoped_and_unique_per_report_type - assert 28 == 27
ERROR src/tests/test_canonical_writer.py::test_shared_bank_template_approval_trigger_uses_industry_scope - assert 28 == 27
ERROR src/tests/test_canonical_writer.py::test_same_shared_bank_template_version_resolves_for_two_banks - assert 28 == 27
ERROR src/tests/test_canonical_writer.py::test_writer_keeps_company_identity_while_reusing_one_bank_template_version - assert 28 == 27
ERROR src/tests/test_canonical_writer.py::test_writer_persists_jalali_ytd_integer_fact_and_exact_provenance - assert 28 == 27
ERROR src/tests/test_canonical_writer.py::test_writer_rejects_impossible_jalali_date_without_partial_rows - assert 28 == 27
ERROR src/tests/test_canonical_writer.py::test_monthly_activity_ytd_is_not_subject_to_periodic_quarter_alignment - assert 28 == 27
ERROR src/tests/test_canonical_writer.py::test_monthly_activity_ytd_rejects_start_outside_company_fiscal_month - assert 28 == 27
ERROR src/tests/test_canonical_writer.py::test_monthly_activity_ytd_rejects_period_crossing_company_fiscal_year - assert 28 == 27
ERROR src/tests/test_canonical_writer.py::test_monthly_activity_ytd_fails_closed_without_company_fiscal_calendar - assert 28 == 27
ERROR src/tests/test_canonical_writer.py::test_periodic_financial_ytd_still_requires_three_six_nine_or_twelve_months - assert 28 == 27
ERROR src/tests/test_canonical_writer.py::test_writer_rejects_standalone_duration_for_bank_periodic_report - assert 28 == 27
ERROR src/tests/test_canonical_writer.py::test_writer_accepts_explicit_non_calendar_fiscal_start_and_ytd_period - assert 28 == 27
ERROR src/tests/test_canonical_writer.py::test_writer_persists_only_approved_blank_zero_fallback_as_fallback - assert 28 == 27
ERROR src/tests/test_canonical_writer.py::test_identical_version_replay_is_duplicate_and_changed_payload_conflicts - assert 28 == 27
ERROR src/tests/test_canonical_writer.py::test_correction_appends_a_report_version_and_pit_uses_publication_time - assert 28 == 27
ERROR src/tests/test_canonical_writer.py::test_pit_quality_order_prefers_audited_initial_over_later_unaudited_restatement - assert 28 == 27
ERROR src/tests/test_canonical_writer.py::test_canonical_query_fails_closed_on_unresolved_version_tie - assert 28 == 27
ERROR src/tests/test_canonical_writer.py::test_generate_forecast_runs_real_canonical_query_adapter_and_service - assert 28 == 27
ERROR src/tests/test_canonical_writer.py::test_canonical_read_query_supports_explicit_report_type_filter - assert 28 == 27
ERROR src/tests/test_canonical_writer.py::test_stage5_loader_requires_approved_company_calendar_and_metric_bindings - assert 28 == 27
ERROR src/tests/test_canonical_writer.py::test_invalid_fact_rolls_back_entire_report_version_batch - assert 28 == 27
ERROR src/tests/test_canonical_writer.py::test_database_fact_identity_and_value_state_constraints_reject_null_dimension_bypass - assert 28 == 27
ERROR src/tests/test_canonical_writer.py::test_writer_scales_only_monetary_metrics_and_records_policy - assert 28 == 27
ERROR src/tests/test_canonical_writer.py::test_writer_rejects_unknown_metric_value_type_and_scaled_int64_overflow - assert 28 == 27
ERROR src/tests/test_canonical_writer.py::test_database_rejects_conversion_policy_inconsistent_with_metric_type - assert 28 == 27
ERROR src/tests/test_canonical_writer.py::test_writer_rounds_after_million_rial_scaling_with_half_up - assert 28 == 27
ERROR src/tests/test_market_daily_correction.py::test_correction_requires_formal_audit_and_preserves_identity - assert 28 == 27
ERROR src/tests/test_market_daily_correction.py::test_correction_rejects_missing_reason_actor_and_noop - assert 28 == 27
ERROR src/tests/test_market_daily_correction.py::test_correction_audit_is_append_only - assert 28 == 27
ERROR src/tests/test_market_daily_correction.py::test_correction_denied_by_host_authorizer_is_not_recorded - assert 28 == 27
ERROR src/tests/test_market_daily_correction.py::test_correction_does_not_accept_caller_supplied_actor_string - assert 28 == 27
ERROR src/tests/test_migration_12_constraints.py::test_historical_share_effective_date_may_precede_software_onboarding - assert 28 == 27
ERROR src/tests/test_migration_12_constraints.py::test_historical_share_guard_still_requires_lifecycle_row - assert 28 == 27
ERROR src/tests/test_migration_12_constraints.py::test_migration12_partial_indexes_enforce_both_source_branches[normalized_fact_id-derived_input_fact_id] - assert 28 == 27
ERROR src/tests/test_migration_12_constraints.py::test_migration12_partial_indexes_enforce_both_source_branches[derived_input_fact_id-normalized_fact_id] - assert 28 == 27
ERROR src/tests/test_migration_12_constraints.py::test_migration12_accepts_real_jalali_dates[1404-1-31] - assert 28 == 27
ERROR src/tests/test_migration_12_constraints.py::test_migration12_accepts_real_jalali_dates[1404-6-31] - assert 28 == 27
ERROR src/tests/test_migration_12_constraints.py::test_migration12_accepts_real_jalali_dates[1404-7-30] - assert 28 == 27
ERROR src/tests/test_migration_12_constraints.py::test_migration12_accepts_real_jalali_dates[1404-11-30] - assert 28 == 27
ERROR src/tests/test_migration_12_constraints.py::test_migration12_accepts_real_jalali_dates[1403-12-30] - assert 28 == 27
ERROR src/tests/test_migration_12_constraints.py::test_migration12_accepts_real_jalali_dates[1404-12-29] - assert 28 == 27
ERROR src/tests/test_migration_12_constraints.py::test_migration12_accepts_real_jalali_dates[1405-12-29] - assert 28 == 27
ERROR src/tests/test_migration_12_constraints.py::test_migration12_accepts_real_jalali_dates[1406-12-29] - assert 28 == 27
ERROR src/tests/test_migration_12_constraints.py::test_migration12_accepts_real_jalali_dates[1407-12-29] - assert 28 == 27
ERROR src/tests/test_migration_12_constraints.py::test_migration12_accepts_real_jalali_dates[9377-12-30] - assert 28 == 27
ERROR src/tests/test_migration_12_constraints.py::test_direct_sql_rejects_invalid_market_date[1404-7-31] - assert 28 == 27
ERROR src/tests/test_migration_12_constraints.py::test_direct_sql_rejects_invalid_market_date[1404-11-31] - assert 28 == 27
ERROR src/tests/test_migration_12_constraints.py::test_direct_sql_rejects_invalid_market_date[1405-12-30] - assert 28 == 27
ERROR src/tests/test_migration_12_constraints.py::test_direct_sql_rejects_invalid_market_date[0-1-1] - assert 28 == 27
ERROR src/tests/test_migration_12_constraints.py::test_direct_sql_rejects_invalid_market_date[9378-1-1] - assert 28 == 27
ERROR src/tests/test_migration_12_constraints.py::test_direct_sql_rejects_invalid_market_date[1404-0-1] - assert 28 == 27
ERROR src/tests/test_migration_12_constraints.py::test_direct_sql_rejects_invalid_market_date[1404-13-1] - assert 28 == 27
ERROR src/tests/test_migration_12_constraints.py::test_direct_sql_rejects_invalid_market_date[1404-1-0] - assert 28 == 27
ERROR src/tests/test_migration_12_constraints.py::test_direct_sql_rejects_invalid_market_date[1404-1-32] - assert 28 == 27
ERROR src/tests/test_migration_12_constraints.py::test_jdatetime_leap_year_rule_matches_sqlite_for_entire_supported_range - assert 28 == 27
ERROR src/tests/test_migration_12_constraints.py::test_direct_sql_insert_and_update_guards_cover_each_jalali_table[market_daily-INSERT INTO market_daily(company_id,jalali_year,jalali_month,jalali_day) VALUES (501,1404,1,1)-UPDATE market_daily SET jalali_month=7,jalali_day=31 WHERE company_id=501] - assert 28 == 27
ERROR src/tests/test_migration_12_constraints.py::test_direct_sql_insert_and_update_guards_cover_each_jalali_table[fx_rates-INSERT INTO fx_rates(jalali_year,jalali_month,jalali_day,currency_from,currency_to,rate,rate_type) VALUES (1404,1,1,'USD','IRR',1,'FREE_MARKET')-UPDATE fx_rates SET jalali_month=7,jalali_day=31 WHERE fx_rate_id=1] - assert 28 == 27
ERROR src/tests/test_migration_12_constraints.py::test_direct_sql_insert_and_update_guards_cover_each_jalali_table[canonical_financial_periods-INSERT INTO canonical_financial_periods(company_id,temporal_type,start_year,start_month,start_day,end_year,end_month,end_day,months_length) VALUES (502,'INSTANT',1404,1,1,1404,1,1,0)-UPDATE canonical_financial_periods SET start_month=7,start_day=31,end_month=7,end_day=31 WHERE period_id=1] - assert 28 == 27
ERROR src/tests/test_migration_12_constraints.py::test_direct_sql_insert_and_update_guards_cover_each_jalali_table[canonical_share_observations-INSERT INTO canonical_share_observations(company_id,shares_outstanding,effective_jalali_year,effective_jalali_month,effective_jalali_day,recorded_by,change_reason) VALUES (503,10,1404,1,1,'test-operator','Jalali guard fixture')-UPDATE canonical_share_observations SET effective_jalali_month=7,effective_jalali_day=31 WHERE share_observation_id=1] - assert 28 == 27
ERROR src/tests/test_migration_12_constraints.py::test_direct_sql_insert_and_update_guards_cover_each_jalali_table[company_software_lifecycle-INSERT INTO company_software_lifecycle(company_id,software_use_start_jalali_year,software_use_start_jalali_month,software_use_start_jalali_day) VALUES (504,1404,1,1)-UPDATE company_software_lifecycle SET software_use_start_jalali_month=7,software_use_start_jalali_day=31 WHERE company_id=504] - assert 28 == 27
ERROR src/tests/test_migration_12_constraints.py::test_migration12_period_order_trigger_rejects_reversed_dates - assert 28 == 27
ERROR src/tests/test_schema_integrity_parity.py::test_f02_null_variants_are_rejected_on_full_supported_schemas[clean-instant-months] - assert 28 == 27
ERROR src/tests/test_schema_integrity_parity.py::test_f02_null_variants_are_rejected_on_full_supported_schemas[clean-duration-basis] - assert 28 == 27
ERROR src/tests/test_schema_integrity_parity.py::test_f02_null_variants_are_rejected_on_full_supported_schemas[clean-zero-fallback-value] - assert 28 == 27
ERROR src/tests/test_schema_integrity_parity.py::test_f02_null_variants_are_rejected_on_full_supported_schemas[clean-industry-code] - assert 28 == 27
ERROR src/tests/test_schema_integrity_parity.py::test_f02_null_variants_are_rejected_on_full_supported_schemas[clean-approved-actor] - assert 28 == 27
ERROR src/tests/test_schema_integrity_parity.py::test_f02_null_variants_are_rejected_on_full_supported_schemas[clean-retired-actor] - assert 28 == 27
ERROR src/tests/test_schema_integrity_parity.py::test_f02_null_variants_are_rejected_on_full_supported_schemas[historical_v9-instant-months] - assert 29 == 28
ERROR src/tests/test_schema_integrity_parity.py::test_f02_null_variants_are_rejected_on_full_supported_schemas[historical_v9-duration-basis] - assert 29 == 28
ERROR src/tests/test_schema_integrity_parity.py::test_f02_null_variants_are_rejected_on_full_supported_schemas[historical_v9-zero-fallback-value] - assert 29 == 28
ERROR src/tests/test_schema_integrity_parity.py::test_f02_null_variants_are_rejected_on_full_supported_schemas[historical_v9-industry-code] - assert 29 == 28
ERROR src/tests/test_schema_integrity_parity.py::test_f02_null_variants_are_rejected_on_full_supported_schemas[historical_v9-approved-actor] - assert 29 == 28
ERROR src/tests/test_schema_integrity_parity.py::test_f02_null_variants_are_rejected_on_full_supported_schemas[historical_v9-retired-actor] - assert 29 == 28
ERROR src/tests/test_schema_integrity_parity.py::test_f02_valid_controls_are_accepted_on_full_supported_schemas[clean-instant-control] - assert 28 == 27
ERROR src/tests/test_schema_integrity_parity.py::test_f02_valid_controls_are_accepted_on_full_supported_schemas[clean-duration-control] - assert 28 == 27
ERROR src/tests/test_schema_integrity_parity.py::test_f02_valid_controls_are_accepted_on_full_supported_schemas[clean-zero-fallback-control] - assert 28 == 27
ERROR src/tests/test_schema_integrity_parity.py::test_f02_valid_controls_are_accepted_on_full_supported_schemas[clean-industry-control] - assert 28 == 27
ERROR src/tests/test_schema_integrity_parity.py::test_f02_valid_controls_are_accepted_on_full_supported_schemas[clean-approved-control] - assert 28 == 27
ERROR src/tests/test_schema_integrity_parity.py::test_f02_valid_controls_are_accepted_on_full_supported_schemas[clean-retired-control] - assert 28 == 27
ERROR src/tests/test_schema_integrity_parity.py::test_f02_valid_controls_are_accepted_on_full_supported_schemas[historical_v9-instant-control] - assert 29 == 28
ERROR src/tests/test_schema_integrity_parity.py::test_f02_valid_controls_are_accepted_on_full_supported_schemas[historical_v9-duration-control] - assert 29 == 28
ERROR src/tests/test_schema_integrity_parity.py::test_f02_valid_controls_are_accepted_on_full_supported_schemas[historical_v9-zero-fallback-control] - assert 29 == 28
ERROR src/tests/test_schema_integrity_parity.py::test_f02_valid_controls_are_accepted_on_full_supported_schemas[historical_v9-industry-control] - assert 29 == 28
ERROR src/tests/test_schema_integrity_parity.py::test_f02_valid_controls_are_accepted_on_full_supported_schemas[historical_v9-approved-control] - assert 29 == 28
ERROR src/tests/test_schema_integrity_parity.py::test_f02_valid_controls_are_accepted_on_full_supported_schemas[historical_v9-retired-control] - assert 29 == 28
ERROR src/tests/test_template_catalog_repository.py::test_historical_v9_lineage_enforces_span_mutation_guards - assert 29 == 28
ERROR src/tests/test_template_catalog_repository.py::test_historical_v9_direct_sql_cross_node_span_guards_are_behavioral - assert 29 == 28
ERROR src/tests/test_template_catalog_repository.py::test_historical_v9_approved_definition_round_trip_preserves_partition_binding - assert 29 == 28
ERROR src/tests/test_template_catalog_repository.py::test_historical_v9_combined_slot_identity_mutation_is_rejected_with_inherited_span - assert 29 == 28
46 failed, 2725 passed, 99 errors in 109.07s (0:01:49)