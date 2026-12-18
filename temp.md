    def migrated_db(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'migration12.sqlite'}")
>       assert MigrationRunner(engine).upgrade() == 21
E       assert 26 == 21
E        +  where 26 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x00000173CEB81D00>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x00000173CEB81D00> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-260\test_direct_sql_insert_and_upd2\migration12.sqlite))

src\tests\test_migration_12_constraints.py:14: AssertionError
_ ERROR at setup of test_direct_sql_insert_and_update_guards_cover_each_jalali_table[canonical_share_observations-INSERT INTO canonical_share_observations(company_id,shares_outstanding,effective_jalali_year,effective_jalali_month,effective_jalali_day) VALUES (503,10,1404,1,1)-UPDATE canonical_share_observations SET effective_jalali_month=7,effective_jalali_day=31 WHERE share_observation_id=1] _

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-260/test_direct_sql_insert_and_upd3')

    @pytest.fixture
    def migrated_db(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'migration12.sqlite'}")
>       assert MigrationRunner(engine).upgrade() == 21
E       assert 26 == 21
E        +  where 26 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x00000173CEC2BB60>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x00000173CEC2BB60> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-260\test_direct_sql_insert_and_upd3\migration12.sqlite))

src\tests\test_migration_12_constraints.py:14: AssertionError
_ ERROR at setup of test_direct_sql_insert_and_update_guards_cover_each_jalali_table[company_software_lifecycle-INSERT INTO company_software_lifecycle(company_id,software_use_start_jalali_year,software_use_start_jalali_month,software_use_start_jalali_day) VALUES (504,1404,1,1)-UPDATE company_software_lifecycle SET software_use_start_jalali_month=7,software_use_start_jalali_day=31 WHERE company_id=504] _

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-260/test_direct_sql_insert_and_upd4')

    @pytest.fixture
    def migrated_db(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'migration12.sqlite'}")
>       assert MigrationRunner(engine).upgrade() == 21
E       assert 26 == 21
E        +  where 26 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x00000173CBBE08C0>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x00000173CBBE08C0> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-260\test_direct_sql_insert_and_upd4\migration12.sqlite))

src\tests\test_migration_12_constraints.py:14: AssertionError
___________________ ERROR at setup of test_migration12_period_order_trigger_rejects_reversed_dates ____________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-260/test_migration12_period_order_0')

    @pytest.fixture
    def migrated_db(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'migration12.sqlite'}")
>       assert MigrationRunner(engine).upgrade() == 21
E       assert 26 == 21
E        +  where 26 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x00000173CD1E2DE0>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x00000173CD1E2DE0> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-260\test_migration12_period_order_0\migration12.sqlite))

src\tests\test_migration_12_constraints.py:14: AssertionError
________ ERROR at setup of test_f02_null_variants_are_rejected_on_full_supported_schemas[clean-instant-months] ________

request = <SubRequest 'f02_lineage_engine' for <Function test_f02_null_variants_are_rejected_on_full_supported_schemas[clean-instant-months]>>
tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-260/test_f02_null_variants_are_rej6')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x00000173CEC93B30>

    @pytest.fixture(params=("metadata", "clean", "historical_v9"))
    def f02_lineage_engine(request, tmp_path, monkeypatch):
        from src.core.database import Base

        engine = create_engine(f"sqlite:///{tmp_path / f'f02_{request.param}.sqlite'}")
        if request.param == "metadata":
            Base.metadata.create_all(engine)
            migration_runner._apply_nullable_integrity_guards(engine)
        elif request.param == "clean":
>           assert MigrationRunner(engine).upgrade() == 21
E           assert 26 == 21
E            +  where 26 = upgrade()
E            +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x00000173CEC91F70>.upgrade
E            +      where <src.migrations.runner.MigrationRunner object at 0x00000173CEC91F70> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-260\test_f02_null_variants_are_rej6\f02_clean.sqlite))

src\tests\test_schema_integrity_parity.py:309: AssertionError
________ ERROR at setup of test_f02_null_variants_are_rejected_on_full_supported_schemas[clean-duration-basis] ________

request = <SubRequest 'f02_lineage_engine' for <Function test_f02_null_variants_are_rejected_on_full_supported_schemas[clean-duration-basis]>>
tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-260/test_f02_null_variants_are_rej7')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x00000173CEBF6CF0>

    @pytest.fixture(params=("metadata", "clean", "historical_v9"))
    def f02_lineage_engine(request, tmp_path, monkeypatch):
        from src.core.database import Base

        engine = create_engine(f"sqlite:///{tmp_path / f'f02_{request.param}.sqlite'}")
        if request.param == "metadata":
            Base.metadata.create_all(engine)
            migration_runner._apply_nullable_integrity_guards(engine)
        elif request.param == "clean":
>           assert MigrationRunner(engine).upgrade() == 21
E           assert 26 == 21
E            +  where 26 = upgrade()
E            +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x00000173CEBF51C0>.upgrade
E            +      where <src.migrations.runner.MigrationRunner object at 0x00000173CEBF51C0> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-260\test_f02_null_variants_are_rej7\f02_clean.sqlite))

src\tests\test_schema_integrity_parity.py:309: AssertionError
_____ ERROR at setup of test_f02_null_variants_are_rejected_on_full_supported_schemas[clean-zero-fallback-value] ______

request = <SubRequest 'f02_lineage_engine' for <Function test_f02_null_variants_are_rejected_on_full_supported_schemas[clean-zero-fallback-value]>>
tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-260/test_f02_null_variants_are_rej8')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x00000173CE697830>

    @pytest.fixture(params=("metadata", "clean", "historical_v9"))
    def f02_lineage_engine(request, tmp_path, monkeypatch):
        from src.core.database import Base

        engine = create_engine(f"sqlite:///{tmp_path / f'f02_{request.param}.sqlite'}")
        if request.param == "metadata":
            Base.metadata.create_all(engine)
            migration_runner._apply_nullable_integrity_guards(engine)
        elif request.param == "clean":
>           assert MigrationRunner(engine).upgrade() == 21
E           assert 26 == 21
E            +  where 26 = upgrade()
E            +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x00000173CB125640>.upgrade
E            +      where <src.migrations.runner.MigrationRunner object at 0x00000173CB125640> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-260\test_f02_null_variants_are_rej8\f02_clean.sqlite))

src\tests\test_schema_integrity_parity.py:309: AssertionError
________ ERROR at setup of test_f02_null_variants_are_rejected_on_full_supported_schemas[clean-industry-code] _________

request = <SubRequest 'f02_lineage_engine' for <Function test_f02_null_variants_are_rejected_on_full_supported_schemas[clean-industry-code]>>
tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-260/test_f02_null_variants_are_rej9')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x00000173CCE1AA20>

    @pytest.fixture(params=("metadata", "clean", "historical_v9"))
    def f02_lineage_engine(request, tmp_path, monkeypatch):
        from src.core.database import Base

        engine = create_engine(f"sqlite:///{tmp_path / f'f02_{request.param}.sqlite'}")
        if request.param == "metadata":
            Base.metadata.create_all(engine)
            migration_runner._apply_nullable_integrity_guards(engine)
        elif request.param == "clean":
>           assert MigrationRunner(engine).upgrade() == 21
E           assert 26 == 21
E            +  where 26 = upgrade()
E            +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x00000173CCE18680>.upgrade
E            +      where <src.migrations.runner.MigrationRunner object at 0x00000173CCE18680> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-260\test_f02_null_variants_are_rej9\f02_clean.sqlite))

src\tests\test_schema_integrity_parity.py:309: AssertionError
________ ERROR at setup of test_f02_null_variants_are_rejected_on_full_supported_schemas[clean-approved-actor] ________

request = <SubRequest 'f02_lineage_engine' for <Function test_f02_null_variants_are_rejected_on_full_supported_schemas[clean-approved-actor]>>
tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-260/test_f02_null_variants_are_rej10')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x00000173CEBF6570>

    @pytest.fixture(params=("metadata", "clean", "historical_v9"))
    def f02_lineage_engine(request, tmp_path, monkeypatch):
        from src.core.database import Base

        engine = create_engine(f"sqlite:///{tmp_path / f'f02_{request.param}.sqlite'}")
        if request.param == "metadata":
            Base.metadata.create_all(engine)
            migration_runner._apply_nullable_integrity_guards(engine)
        elif request.param == "clean":
>           assert MigrationRunner(engine).upgrade() == 21
E           assert 26 == 21
E            +  where 26 = upgrade()
E            +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x00000173CE67FEC0>.upgrade
E            +      where <src.migrations.runner.MigrationRunner object at 0x00000173CE67FEC0> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-260\test_f02_null_variants_are_rej10\f02_clean.sqlite))

src\tests\test_schema_integrity_parity.py:309: AssertionError
________ ERROR at setup of test_f02_null_variants_are_rejected_on_full_supported_schemas[clean-retired-actor] _________

request = <SubRequest 'f02_lineage_engine' for <Function test_f02_null_variants_are_rejected_on_full_supported_schemas[clean-retired-actor]>>
tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-260/test_f02_null_variants_are_rej11')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x00000173CEE57230>

    @pytest.fixture(params=("metadata", "clean", "historical_v9"))
    def f02_lineage_engine(request, tmp_path, monkeypatch):
        from src.core.database import Base

        engine = create_engine(f"sqlite:///{tmp_path / f'f02_{request.param}.sqlite'}")
        if request.param == "metadata":
            Base.metadata.create_all(engine)
            migration_runner._apply_nullable_integrity_guards(engine)
        elif request.param == "clean":
>           assert MigrationRunner(engine).upgrade() == 21
E           assert 26 == 21
E            +  where 26 = upgrade()
E            +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x00000173CEE571A0>.upgrade
E            +      where <src.migrations.runner.MigrationRunner object at 0x00000173CEE571A0> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-260\test_f02_null_variants_are_rej11\f02_clean.sqlite))

src\tests\test_schema_integrity_parity.py:309: AssertionError
____ ERROR at setup of test_f02_null_variants_are_rejected_on_full_supported_schemas[historical_v9-instant-months] ____

request = <SubRequest 'f02_lineage_engine' for <Function test_f02_null_variants_are_rejected_on_full_supported_schemas[historical_v9-instant-months]>>
tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-260/test_f02_null_variants_are_rej12')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x00000173CECA8740>

    @pytest.fixture(params=("metadata", "clean", "historical_v9"))
    def f02_lineage_engine(request, tmp_path, monkeypatch):
        from src.core.database import Base

        engine = create_engine(f"sqlite:///{tmp_path / f'f02_{request.param}.sqlite'}")
        if request.param == "metadata":
            Base.metadata.create_all(engine)
            migration_runner._apply_nullable_integrity_guards(engine)
        elif request.param == "clean":
            assert MigrationRunner(engine).upgrade() == 21
        else:
>           _upgrade_historical_v9_for_f02(engine, monkeypatch)

src\tests\test_schema_integrity_parity.py:311:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

engine = Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-260\test_f02_null_variants_are_rej12\f02_historical_v9.sqlite)
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x00000173CECA8740>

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
>       assert MigrationRunner(engine).upgrade() == 22
E       assert 27 == 22
E        +  where 27 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x00000173CAA42690>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x00000173CAA42690> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-260\test_f02_null_variants_are_rej12\f02_historical_v9.sqlite))

src\tests\test_schema_integrity_parity.py:297: AssertionError
____ ERROR at setup of test_f02_null_variants_are_rejected_on_full_supported_schemas[historical_v9-duration-basis] ____

request = <SubRequest 'f02_lineage_engine' for <Function test_f02_null_variants_are_rejected_on_full_supported_schemas[historical_v9-duration-basis]>>
tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-260/test_f02_null_variants_are_rej13')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x00000173CECA85F0>

    @pytest.fixture(params=("metadata", "clean", "historical_v9"))
    def f02_lineage_engine(request, tmp_path, monkeypatch):
        from src.core.database import Base

        engine = create_engine(f"sqlite:///{tmp_path / f'f02_{request.param}.sqlite'}")
        if request.param == "metadata":
            Base.metadata.create_all(engine)
            migration_runner._apply_nullable_integrity_guards(engine)
        elif request.param == "clean":
            assert MigrationRunner(engine).upgrade() == 21
        else:
>           _upgrade_historical_v9_for_f02(engine, monkeypatch)

src\tests\test_schema_integrity_parity.py:311:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

engine = Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-260\test_f02_null_variants_are_rej13\f02_historical_v9.sqlite)
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x00000173CECA85F0>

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
>       assert MigrationRunner(engine).upgrade() == 22
E       assert 27 == 22
E        +  where 27 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x00000173CECA8BC0>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x00000173CECA8BC0> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-260\test_f02_null_variants_are_rej13\f02_historical_v9.sqlite))

src\tests\test_schema_integrity_parity.py:297: AssertionError
_ ERROR at setup of test_f02_null_variants_are_rejected_on_full_supported_schemas[historical_v9-zero-fallback-value] __

request = <SubRequest 'f02_lineage_engine' for <Function test_f02_null_variants_are_rejected_on_full_supported_schemas[historical_v9-zero-fallback-value]>>
tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-260/test_f02_null_variants_are_rej14')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x00000173CEC767B0>

    @pytest.fixture(params=("metadata", "clean", "historical_v9"))
    def f02_lineage_engine(request, tmp_path, monkeypatch):
        from src.core.database import Base

        engine = create_engine(f"sqlite:///{tmp_path / f'f02_{request.param}.sqlite'}")
        if request.param == "metadata":
            Base.metadata.create_all(engine)
            migration_runner._apply_nullable_integrity_guards(engine)
        elif request.param == "clean":
            assert MigrationRunner(engine).upgrade() == 21
        else:
>           _upgrade_historical_v9_for_f02(engine, monkeypatch)

src\tests\test_schema_integrity_parity.py:311:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

engine = Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-260\test_f02_null_variants_are_rej14\f02_historical_v9.sqlite)
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x00000173CEC767B0>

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
>       assert MigrationRunner(engine).upgrade() == 22
E       assert 27 == 22
E        +  where 27 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x00000173CE3B0E00>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x00000173CE3B0E00> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-260\test_f02_null_variants_are_rej14\f02_historical_v9.sqlite))

src\tests\test_schema_integrity_parity.py:297: AssertionError
____ ERROR at setup of test_f02_null_variants_are_rejected_on_full_supported_schemas[historical_v9-industry-code] _____

request = <SubRequest 'f02_lineage_engine' for <Function test_f02_null_variants_are_rejected_on_full_supported_schemas[historical_v9-industry-code]>>
tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-260/test_f02_null_variants_are_rej15')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x00000173CEF7C140>

    @pytest.fixture(params=("metadata", "clean", "historical_v9"))
    def f02_lineage_engine(request, tmp_path, monkeypatch):
        from src.core.database import Base

        engine = create_engine(f"sqlite:///{tmp_path / f'f02_{request.param}.sqlite'}")
        if request.param == "metadata":
            Base.metadata.create_all(engine)
            migration_runner._apply_nullable_integrity_guards(engine)
        elif request.param == "clean":
            assert MigrationRunner(engine).upgrade() == 21
        else:
>           _upgrade_historical_v9_for_f02(engine, monkeypatch)

src\tests\test_schema_integrity_parity.py:311:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

engine = Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-260\test_f02_null_variants_are_rej15\f02_historical_v9.sqlite)
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x00000173CEF7C140>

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
>       assert MigrationRunner(engine).upgrade() == 22
E       assert 27 == 22
E        +  where 27 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x00000173CE5EDFD0>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x00000173CE5EDFD0> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-260\test_f02_null_variants_are_rej15\f02_historical_v9.sqlite))

src\tests\test_schema_integrity_parity.py:297: AssertionError
____ ERROR at setup of test_f02_null_variants_are_rejected_on_full_supported_schemas[historical_v9-approved-actor] ____

request = <SubRequest 'f02_lineage_engine' for <Function test_f02_null_variants_are_rejected_on_full_supported_schemas[historical_v9-approved-actor]>>
tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-260/test_f02_null_variants_are_rej16')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x00000173D2964800>

    @pytest.fixture(params=("metadata", "clean", "historical_v9"))
    def f02_lineage_engine(request, tmp_path, monkeypatch):
        from src.core.database import Base

        engine = create_engine(f"sqlite:///{tmp_path / f'f02_{request.param}.sqlite'}")
        if request.param == "metadata":
            Base.metadata.create_all(engine)
            migration_runner._apply_nullable_integrity_guards(engine)
        elif request.param == "clean":
            assert MigrationRunner(engine).upgrade() == 21
        else:
>           _upgrade_historical_v9_for_f02(engine, monkeypatch)

src\tests\test_schema_integrity_parity.py:311:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

engine = Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-260\test_f02_null_variants_are_rej16\f02_historical_v9.sqlite)
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x00000173D2964800>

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
>       assert MigrationRunner(engine).upgrade() == 22
E       assert 27 == 22
E        +  where 27 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x00000173D2964650>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x00000173D2964650> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-260\test_f02_null_variants_are_rej16\f02_historical_v9.sqlite))

src\tests\test_schema_integrity_parity.py:297: AssertionError
____ ERROR at setup of test_f02_null_variants_are_rejected_on_full_supported_schemas[historical_v9-retired-actor] _____

request = <SubRequest 'f02_lineage_engine' for <Function test_f02_null_variants_are_rejected_on_full_supported_schemas[historical_v9-retired-actor]>>
tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-260/test_f02_null_variants_are_rej17')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x00000173CCE1BE00>

    @pytest.fixture(params=("metadata", "clean", "historical_v9"))
    def f02_lineage_engine(request, tmp_path, monkeypatch):
        from src.core.database import Base

        engine = create_engine(f"sqlite:///{tmp_path / f'f02_{request.param}.sqlite'}")
        if request.param == "metadata":
            Base.metadata.create_all(engine)
            migration_runner._apply_nullable_integrity_guards(engine)
        elif request.param == "clean":
            assert MigrationRunner(engine).upgrade() == 21
        else:
>           _upgrade_historical_v9_for_f02(engine, monkeypatch)

src\tests\test_schema_integrity_parity.py:311:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

engine = Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-260\test_f02_null_variants_are_rej17\f02_historical_v9.sqlite)
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x00000173CCE1BE00>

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
>       assert MigrationRunner(engine).upgrade() == 22
E       assert 27 == 22
E        +  where 27 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x00000173CEDC1C10>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x00000173CEDC1C10> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-260\test_f02_null_variants_are_rej17\f02_historical_v9.sqlite))

src\tests\test_schema_integrity_parity.py:297: AssertionError
_______ ERROR at setup of test_f02_valid_controls_are_accepted_on_full_supported_schemas[clean-instant-control] _______

request = <SubRequest 'f02_lineage_engine' for <Function test_f02_valid_controls_are_accepted_on_full_supported_schemas[clean-instant-control]>>
tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-260/test_f02_valid_controls_are_ac6')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x00000173CEE413A0>

    @pytest.fixture(params=("metadata", "clean", "historical_v9"))
    def f02_lineage_engine(request, tmp_path, monkeypatch):
        from src.core.database import Base

        engine = create_engine(f"sqlite:///{tmp_path / f'f02_{request.param}.sqlite'}")
        if request.param == "metadata":
            Base.metadata.create_all(engine)
            migration_runner._apply_nullable_integrity_guards(engine)
        elif request.param == "clean":
>           assert MigrationRunner(engine).upgrade() == 21
E           assert 26 == 21
E            +  where 26 = upgrade()
E            +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x00000173CEE40E60>.upgrade
E            +      where <src.migrations.runner.MigrationRunner object at 0x00000173CEE40E60> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-260\test_f02_valid_controls_are_ac6\f02_clean.sqlite))

src\tests\test_schema_integrity_parity.py:309: AssertionError
______ ERROR at setup of test_f02_valid_controls_are_accepted_on_full_supported_schemas[clean-duration-control] _______

request = <SubRequest 'f02_lineage_engine' for <Function test_f02_valid_controls_are_accepted_on_full_supported_schemas[clean-duration-control]>>
tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-260/test_f02_valid_controls_are_ac7')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x00000173CEC92C60>

    @pytest.fixture(params=("metadata", "clean", "historical_v9"))
    def f02_lineage_engine(request, tmp_path, monkeypatch):
        from src.core.database import Base

        engine = create_engine(f"sqlite:///{tmp_path / f'f02_{request.param}.sqlite'}")
        if request.param == "metadata":
            Base.metadata.create_all(engine)
            migration_runner._apply_nullable_integrity_guards(engine)
        elif request.param == "clean":
>           assert MigrationRunner(engine).upgrade() == 21
E           assert 26 == 21
E            +  where 26 = upgrade()
E            +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x00000173CEC93080>.upgrade
E            +      where <src.migrations.runner.MigrationRunner object at 0x00000173CEC93080> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-260\test_f02_valid_controls_are_ac7\f02_clean.sqlite))

src\tests\test_schema_integrity_parity.py:309: AssertionError
____ ERROR at setup of test_f02_valid_controls_are_accepted_on_full_supported_schemas[clean-zero-fallback-control] ____

request = <SubRequest 'f02_lineage_engine' for <Function test_f02_valid_controls_are_accepted_on_full_supported_schemas[clean-zero-fallback-control]>>
tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-260/test_f02_valid_controls_are_ac8')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x00000173CEBF4C20>

    @pytest.fixture(params=("metadata", "clean", "historical_v9"))
    def f02_lineage_engine(request, tmp_path, monkeypatch):
        from src.core.database import Base

        engine = create_engine(f"sqlite:///{tmp_path / f'f02_{request.param}.sqlite'}")
        if request.param == "metadata":
            Base.metadata.create_all(engine)
            migration_runner._apply_nullable_integrity_guards(engine)
        elif request.param == "clean":
>           assert MigrationRunner(engine).upgrade() == 21
E           assert 26 == 21
E            +  where 26 = upgrade()
E            +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x00000173CEBF7AA0>.upgrade
E            +      where <src.migrations.runner.MigrationRunner object at 0x00000173CEBF7AA0> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-260\test_f02_valid_controls_are_ac8\f02_clean.sqlite))

src\tests\test_schema_integrity_parity.py:309: AssertionError
______ ERROR at setup of test_f02_valid_controls_are_accepted_on_full_supported_schemas[clean-industry-control] _______

request = <SubRequest 'f02_lineage_engine' for <Function test_f02_valid_controls_are_accepted_on_full_supported_schemas[clean-industry-control]>>
tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-260/test_f02_valid_controls_are_ac9')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x00000173D29654F0>

    @pytest.fixture(params=("metadata", "clean", "historical_v9"))
    def f02_lineage_engine(request, tmp_path, monkeypatch):
        from src.core.database import Base

        engine = create_engine(f"sqlite:///{tmp_path / f'f02_{request.param}.sqlite'}")
        if request.param == "metadata":
            Base.metadata.create_all(engine)
            migration_runner._apply_nullable_integrity_guards(engine)
        elif request.param == "clean":
>           assert MigrationRunner(engine).upgrade() == 21
E           assert 26 == 21
E            +  where 26 = upgrade()
E            +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x00000173D29659D0>.upgrade
E            +      where <src.migrations.runner.MigrationRunner object at 0x00000173D29659D0> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-260\test_f02_valid_controls_are_ac9\f02_clean.sqlite))

src\tests\test_schema_integrity_parity.py:309: AssertionError
______ ERROR at setup of test_f02_valid_controls_are_accepted_on_full_supported_schemas[clean-approved-control] _______

request = <SubRequest 'f02_lineage_engine' for <Function test_f02_valid_controls_are_accepted_on_full_supported_schemas[clean-approved-control]>>
tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-260/test_f02_valid_controls_are_ac10')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x00000173CFA63770>

    @pytest.fixture(params=("metadata", "clean", "historical_v9"))
    def f02_lineage_engine(request, tmp_path, monkeypatch):
        from src.core.database import Base

        engine = create_engine(f"sqlite:///{tmp_path / f'f02_{request.param}.sqlite'}")
        if request.param == "metadata":
            Base.metadata.create_all(engine)
            migration_runner._apply_nullable_integrity_guards(engine)
        elif request.param == "clean":
>           assert MigrationRunner(engine).upgrade() == 21
E           assert 26 == 21
E            +  where 26 = upgrade()
E            +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x00000173CFA635C0>.upgrade
E            +      where <src.migrations.runner.MigrationRunner object at 0x00000173CFA635C0> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-260\test_f02_valid_controls_are_ac10\f02_clean.sqlite))

src\tests\test_schema_integrity_parity.py:309: AssertionError
_______ ERROR at setup of test_f02_valid_controls_are_accepted_on_full_supported_schemas[clean-retired-control] _______

request = <SubRequest 'f02_lineage_engine' for <Function test_f02_valid_controls_are_accepted_on_full_supported_schemas[clean-retired-control]>>
tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-260/test_f02_valid_controls_are_ac11')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x00000173CFA63BF0>

    @pytest.fixture(params=("metadata", "clean", "historical_v9"))
    def f02_lineage_engine(request, tmp_path, monkeypatch):
        from src.core.database import Base

        engine = create_engine(f"sqlite:///{tmp_path / f'f02_{request.param}.sqlite'}")
        if request.param == "metadata":
            Base.metadata.create_all(engine)
            migration_runner._apply_nullable_integrity_guards(engine)
        elif request.param == "clean":
>           assert MigrationRunner(engine).upgrade() == 21
E           assert 26 == 21
E            +  where 26 = upgrade()
E            +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x00000173CFA63AA0>.upgrade
E            +      where <src.migrations.runner.MigrationRunner object at 0x00000173CFA63AA0> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-260\test_f02_valid_controls_are_ac11\f02_clean.sqlite))

src\tests\test_schema_integrity_parity.py:309: AssertionError
___ ERROR at setup of test_f02_valid_controls_are_accepted_on_full_supported_schemas[historical_v9-instant-control] ___

request = <SubRequest 'f02_lineage_engine' for <Function test_f02_valid_controls_are_accepted_on_full_supported_schemas[historical_v9-instant-control]>>
tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-260/test_f02_valid_controls_are_ac12')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x00000173D2965100>

    @pytest.fixture(params=("metadata", "clean", "historical_v9"))
    def f02_lineage_engine(request, tmp_path, monkeypatch):
        from src.core.database import Base

        engine = create_engine(f"sqlite:///{tmp_path / f'f02_{request.param}.sqlite'}")
        if request.param == "metadata":
            Base.metadata.create_all(engine)
            migration_runner._apply_nullable_integrity_guards(engine)
        elif request.param == "clean":
            assert MigrationRunner(engine).upgrade() == 21
        else:
>           _upgrade_historical_v9_for_f02(engine, monkeypatch)

src\tests\test_schema_integrity_parity.py:311:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

engine = Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-260\test_f02_valid_controls_are_ac12\f02_historical_v9.sqlite)
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x00000173D2965100>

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
>       assert MigrationRunner(engine).upgrade() == 22
E       assert 27 == 22
E        +  where 27 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x00000173CD1E1880>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x00000173CD1E1880> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-260\test_f02_valid_controls_are_ac12\f02_historical_v9.sqlite))

src\tests\test_schema_integrity_parity.py:297: AssertionError
__ ERROR at setup of test_f02_valid_controls_are_accepted_on_full_supported_schemas[historical_v9-duration-control] ___

request = <SubRequest 'f02_lineage_engine' for <Function test_f02_valid_controls_are_accepted_on_full_supported_schemas[historical_v9-duration-control]>>
tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-260/test_f02_valid_controls_are_ac13')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x00000173CEE41BB0>

    @pytest.fixture(params=("metadata", "clean", "historical_v9"))
    def f02_lineage_engine(request, tmp_path, monkeypatch):
        from src.core.database import Base

        engine = create_engine(f"sqlite:///{tmp_path / f'f02_{request.param}.sqlite'}")
        if request.param == "metadata":
            Base.metadata.create_all(engine)
            migration_runner._apply_nullable_integrity_guards(engine)
        elif request.param == "clean":
            assert MigrationRunner(engine).upgrade() == 21
        else:
>           _upgrade_historical_v9_for_f02(engine, monkeypatch)

src\tests\test_schema_integrity_parity.py:311:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

engine = Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-260\test_f02_valid_controls_are_ac13\f02_historical_v9.sqlite)
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x00000173CEE41BB0>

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
>       assert MigrationRunner(engine).upgrade() == 22
E       assert 27 == 22
E        +  where 27 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x00000173D1BD92E0>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x00000173D1BD92E0> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-260\test_f02_valid_controls_are_ac13\f02_historical_v9.sqlite))

src\tests\test_schema_integrity_parity.py:297: AssertionError
_ ERROR at setup of test_f02_valid_controls_are_accepted_on_full_supported_schemas[historical_v9-zero-fallback-control] _

request = <SubRequest 'f02_lineage_engine' for <Function test_f02_valid_controls_are_accepted_on_full_supported_schemas[historical_v9-zero-fallback-control]>>
tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-260/test_f02_valid_controls_are_ac14')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x00000173D1BD91C0>

    @pytest.fixture(params=("metadata", "clean", "historical_v9"))
    def f02_lineage_engine(request, tmp_path, monkeypatch):
        from src.core.database import Base

        engine = create_engine(f"sqlite:///{tmp_path / f'f02_{request.param}.sqlite'}")
        if request.param == "metadata":
            Base.metadata.create_all(engine)
            migration_runner._apply_nullable_integrity_guards(engine)
        elif request.param == "clean":
            assert MigrationRunner(engine).upgrade() == 21
        else:
>           _upgrade_historical_v9_for_f02(engine, monkeypatch)

src\tests\test_schema_integrity_parity.py:311:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

engine = Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-260\test_f02_valid_controls_are_ac14\f02_historical_v9.sqlite)
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x00000173D1BD91C0>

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
>       assert MigrationRunner(engine).upgrade() == 22
E       assert 27 == 22
E        +  where 27 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x00000173CEBF4E90>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x00000173CEBF4E90> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-260\test_f02_valid_controls_are_ac14\f02_historical_v9.sqlite))

src\tests\test_schema_integrity_parity.py:297: AssertionError
__ ERROR at setup of test_f02_valid_controls_are_accepted_on_full_supported_schemas[historical_v9-industry-control] ___

request = <SubRequest 'f02_lineage_engine' for <Function test_f02_valid_controls_are_accepted_on_full_supported_schemas[historical_v9-industry-control]>>
tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-260/test_f02_valid_controls_are_ac15')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x00000173CEC936B0>

    @pytest.fixture(params=("metadata", "clean", "historical_v9"))
    def f02_lineage_engine(request, tmp_path, monkeypatch):
        from src.core.database import Base

        engine = create_engine(f"sqlite:///{tmp_path / f'f02_{request.param}.sqlite'}")
        if request.param == "metadata":
            Base.metadata.create_all(engine)
            migration_runner._apply_nullable_integrity_guards(engine)
        elif request.param == "clean":
            assert MigrationRunner(engine).upgrade() == 21
        else:
>           _upgrade_historical_v9_for_f02(engine, monkeypatch)

src\tests\test_schema_integrity_parity.py:311:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

engine = Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-260\test_f02_valid_controls_are_ac15\f02_historical_v9.sqlite)
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x00000173CEC936B0>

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
>       assert MigrationRunner(engine).upgrade() == 22
E       assert 27 == 22
E        +  where 27 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x00000173CED4D5B0>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x00000173CED4D5B0> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-260\test_f02_valid_controls_are_ac15\f02_historical_v9.sqlite))

src\tests\test_schema_integrity_parity.py:297: AssertionError
__ ERROR at setup of test_f02_valid_controls_are_accepted_on_full_supported_schemas[historical_v9-approved-control] ___

request = <SubRequest 'f02_lineage_engine' for <Function test_f02_valid_controls_are_accepted_on_full_supported_schemas[historical_v9-approved-control]>>
tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-260/test_f02_valid_controls_are_ac16')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x00000173CEE56660>

    @pytest.fixture(params=("metadata", "clean", "historical_v9"))
    def f02_lineage_engine(request, tmp_path, monkeypatch):
        from src.core.database import Base

        engine = create_engine(f"sqlite:///{tmp_path / f'f02_{request.param}.sqlite'}")
        if request.param == "metadata":
            Base.metadata.create_all(engine)
            migration_runner._apply_nullable_integrity_guards(engine)
        elif request.param == "clean":
            assert MigrationRunner(engine).upgrade() == 21
        else:
>           _upgrade_historical_v9_for_f02(engine, monkeypatch)

src\tests\test_schema_integrity_parity.py:311:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

engine = Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-260\test_f02_valid_controls_are_ac16\f02_historical_v9.sqlite)
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x00000173CEE56660>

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
>       assert MigrationRunner(engine).upgrade() == 22
E       assert 27 == 22
E        +  where 27 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x00000173CEC75E50>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x00000173CEC75E50> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-260\test_f02_valid_controls_are_ac16\f02_historical_v9.sqlite))

src\tests\test_schema_integrity_parity.py:297: AssertionError
___ ERROR at setup of test_f02_valid_controls_are_accepted_on_full_supported_schemas[historical_v9-retired-control] ___

request = <SubRequest 'f02_lineage_engine' for <Function test_f02_valid_controls_are_accepted_on_full_supported_schemas[historical_v9-retired-control]>>
tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-260/test_f02_valid_controls_are_ac17')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x00000173D2966570>

    @pytest.fixture(params=("metadata", "clean", "historical_v9"))
    def f02_lineage_engine(request, tmp_path, monkeypatch):
        from src.core.database import Base

        engine = create_engine(f"sqlite:///{tmp_path / f'f02_{request.param}.sqlite'}")
        if request.param == "metadata":
            Base.metadata.create_all(engine)
            migration_runner._apply_nullable_integrity_guards(engine)
        elif request.param == "clean":
            assert MigrationRunner(engine).upgrade() == 21
        else:
>           _upgrade_historical_v9_for_f02(engine, monkeypatch)

src\tests\test_schema_integrity_parity.py:311:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

engine = Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-260\test_f02_valid_controls_are_ac17\f02_historical_v9.sqlite)
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x00000173D2966570>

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
>       assert MigrationRunner(engine).upgrade() == 22
E       assert 27 == 22
E        +  where 27 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x00000173CEE36DB0>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x00000173CEE36DB0> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-260\test_f02_valid_controls_are_ac17\f02_historical_v9.sqlite))

src\tests\test_schema_integrity_parity.py:297: AssertionError
_____________________ ERROR at setup of test_historical_v9_lineage_enforces_span_mutation_guards ______________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-260/test_historical_v9_lineage_enf0')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x00000173D0B8A7B0>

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
>       assert MigrationRunner(engine).upgrade() == 22
E       assert 27 == 22
E        +  where 27 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x00000173D0C51F70>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x00000173D0C51F70> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-260\test_historical_v9_lineage_enf0\historical_template_catalog.sqlite))

src\tests\test_template_catalog_repository.py:112: AssertionError
________________ ERROR at setup of test_historical_v9_direct_sql_cross_node_span_guards_are_behavioral ________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-260/test_historical_v9_direct_sql_0')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x00000173CF53A000>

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
>       assert MigrationRunner(engine).upgrade() == 22
E       assert 27 == 22
E        +  where 27 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x00000173CEF2C710>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x00000173CEF2C710> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-260\test_historical_v9_direct_sql_0\historical_template_catalog.sqlite))

src\tests\test_template_catalog_repository.py:112: AssertionError
___________ ERROR at setup of test_historical_v9_approved_definition_round_trip_preserves_partition_binding ___________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-260/test_historical_v9_approved_de0')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x00000173CF50B080>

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
>       assert MigrationRunner(engine).upgrade() == 22
E       assert 27 == 22
E        +  where 27 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x00000173CF4AC920>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x00000173CF4AC920> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-260\test_historical_v9_approved_de0\historical_template_catalog.sqlite))

src\tests\test_template_catalog_repository.py:112: AssertionError
________ ERROR at setup of test_historical_v9_combined_slot_identity_mutation_is_rejected_with_inherited_span _________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-260/test_historical_v9_combined_sl0')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x00000173CF429E50>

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
>       assert MigrationRunner(engine).upgrade() == 22
E       assert 27 == 22
E        +  where 27 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x00000173CECA8710>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x00000173CECA8710> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-260\test_historical_v9_combined_sl0\historical_template_catalog.sqlite))

src\tests\test_template_catalog_repository.py:112: AssertionError
====================================================== FAILURES =======================================================
____________________________ test_migration_eleven_adds_empty_append_only_canonical_store _____________________________

    def test_migration_eleven_adds_empty_append_only_canonical_store():
        engine = create_engine("sqlite:///:memory:")
        # Migration 11 creates the canonical share store; upgrade() continues to
        # the current clean-install schema head, which includes migrations 12–21.
>       assert MigrationRunner(engine).upgrade() == 22
E       assert 26 == 22
E        +  where 26 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x00000173CBA39A90>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x00000173CBA39A90> = MigrationRunner(Engine(sqlite:///:memory:))

src\tests\test_canonical_share_history.py:256: AssertionError
_____________________________ test_supported_v8_database_receives_additive_migration_nine _____________________________

monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x00000173CCCBB8C0>
tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-260/test_supported_v8_database_rec0')

    def test_supported_v8_database_receives_additive_migration_nine(monkeypatch, tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'supported-v8.sqlite'}")
        migrations = tuple(migration_runner._migration_list())
        monkeypatch.setattr(migration_runner, "_migration_list", lambda: migrations[:8])
        assert MigrationRunner(engine).upgrade() == 8
        with engine.begin() as connection:
            connection.execute(text("CREATE TABLE legacy_sentinel (id INTEGER PRIMARY KEY, payload TEXT NOT NULL)"))
            connection.execute(text("INSERT INTO legacy_sentinel VALUES (1, 'preserve')"))
        monkeypatch.setattr(migration_runner, "_migration_list", lambda: migrations)
>       assert MigrationRunner(engine).upgrade() == 21
E       assert 26 == 21
E        +  where 26 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x00000173CCDA11F0>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x00000173CCDA11F0> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-260\test_supported_v8_database_rec0\supported-v8.sqlite))

src\tests\test_canonical_writer.py:343: AssertionError
_____________________________ test_migration_nine_legacy_lineage_recovers_from_v9_marker ______________________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-260/test_migration_nine_legacy_lin0')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x00000173CCDD4A70>

    def test_migration_nine_legacy_lineage_recovers_from_v9_marker(tmp_path, monkeypatch):
        engine = create_engine(f"sqlite:///{tmp_path / 'historic-v9.sqlite'}")
        migrations = tuple(migration_runner._migration_list())

        # Construct a valid clean v1-v8 prefix, then add the historical v9 marker.
        # This lineage intentionally continues with the recovery migrations at
        # versions 10-21; it must not be subjected to the clean-lineage v10 preflight.
        monkeypatch.setattr(migration_runner, "_migration_list", lambda: migrations[:8])
        assert MigrationRunner(engine).upgrade() == 8
        with engine.begin() as connection:
            connection.execute(text(
                "INSERT INTO schema_migrations(version,name,applied_at) "
                "VALUES (9, 'codal_excel_source_metadata', '2026-01-01')"
            ))

        monkeypatch.setattr(migration_runner, "_migration_list", lambda: migrations)
>       assert MigrationRunner(engine).upgrade() == 22
E       assert 27 == 22
E        +  where 27 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x00000173CCDD7830>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x00000173CCDD7830> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-260\test_migration_nine_legacy_lin0\historic-v9.sqlite))

src\tests\test_canonical_writer.py:392: AssertionError
______________________ test_company_fiscal_calendar_ui_loads_and_explicitly_updates_saved_month _______________________

monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x00000173CCCBBDA0>

    def test_company_fiscal_calendar_ui_loads_and_explicitly_updates_saved_month(monkeypatch):
        from sqlalchemy import create_engine
        from sqlalchemy.orm import Session, sessionmaker

        from src.companies.service import register_company
        from src.migrations.runner import MigrationRunner
        from src.models.canonical import CanonicalCompanyFiscalCalendar
        from src.models.entity import Industry

        engine = create_engine("sqlite:///:memory:")
>       assert MigrationRunner(engine).upgrade() == 21
E       AssertionError: assert 26 == 21
E        +  where 26 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x00000173CCCBBD10>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x00000173CCCBBD10> = <class 'src.migrations.runner.MigrationRunner'>(Engine(sqlite:///:memory:))

src\tests\test_company_fiscal_calendar_ui.py:37: AssertionError
__________________ test_company_registration_ui_commit_persists_company_binding_and_fiscal_calendar ___________________

monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x00000173CBC37170>

    def test_company_registration_ui_commit_persists_company_binding_and_fiscal_calendar(monkeypatch):
        from sqlalchemy import create_engine, select
        from sqlalchemy.orm import Session, sessionmaker

        from src.migrations.runner import MigrationRunner
        from src.models.canonical import CanonicalCompanyFiscalCalendar, CanonicalIdentityBinding
        from src.models.entity import Company, Industry

        engine = create_engine("sqlite:///:memory:")
>       assert MigrationRunner(engine).upgrade() == 21
E       AssertionError: assert 26 == 21
E        +  where 26 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x00000173CBC35F70>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x00000173CBC35F70> = <class 'src.migrations.runner.MigrationRunner'>(Engine(sqlite:///:memory:))

src\tests\test_company_registration_ui.py:39: AssertionError
________________ test_fx_v1_ingestion_uses_profile_conversion_and_audit_binding[FREE_MARKET-rate0-10] _________________

session = <sqlalchemy.orm.session.Session object at 0x00000173CBCB4530>
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x00000173CE3324B0>
tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-260/test_fx_v1_ingestion_uses_prof0')
rate_type = 'FREE_MARKET', rate = Decimal('950000'), factor = '10'

    @pytest.mark.parametrize(
        ("rate_type", "rate", "factor"),
        [("FREE_MARKET", Decimal("950000"), "10"),
         ("EXCHANGE_CENTER", Decimal("900000"), "1")],
    )
    def test_fx_v1_ingestion_uses_profile_conversion_and_audit_binding(
        session, monkeypatch, tmp_path, rate_type, rate, factor,
    ):
>       _profile, version = _fx_profile(session, rate_type)
                            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

src\tests\test_feed_profile_fx_ingestion.py:77:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

session = <sqlalchemy.orm.session.Session object at 0x00000173CBCB4530>, rate_type = 'FREE_MARKET'

    def _fx_profile(session, rate_type):
>       profile = create_profile(
            session, domain="FX", profile_key=f"fx.usd.{rate_type.lower()}",
            created_by="operator",
        )
E       TypeError: create_profile() got an unexpected keyword argument 'created_by'

src\tests\test_feed_profile_fx_ingestion.py:28: TypeError
_______________ test_fx_v1_ingestion_uses_profile_conversion_and_audit_binding[EXCHANGE_CENTER-rate1-1] _______________

session = <sqlalchemy.orm.session.Session object at 0x00000173CE4A0D10>
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x00000173CCF4AC90>
tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-260/test_fx_v1_ingestion_uses_prof1')
rate_type = 'EXCHANGE_CENTER', rate = Decimal('900000'), factor = '1'

    @pytest.mark.parametrize(
        ("rate_type", "rate", "factor"),
        [("FREE_MARKET", Decimal("950000"), "10"),
         ("EXCHANGE_CENTER", Decimal("900000"), "1")],
    )
    def test_fx_v1_ingestion_uses_profile_conversion_and_audit_binding(
        session, monkeypatch, tmp_path, rate_type, rate, factor,
    ):
>       _profile, version = _fx_profile(session, rate_type)
                            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

src\tests\test_feed_profile_fx_ingestion.py:77:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

session = <sqlalchemy.orm.session.Session object at 0x00000173CE4A0D10>, rate_type = 'EXCHANGE_CENTER'

    def _fx_profile(session, rate_type):
>       profile = create_profile(
            session, domain="FX", profile_key=f"fx.usd.{rate_type.lower()}",
            created_by="operator",
        )
E       TypeError: create_profile() got an unexpected keyword argument 'created_by'

src\tests\test_feed_profile_fx_ingestion.py:28: TypeError
___________________ test_fx_profile_rejects_adapter_conversion_that_disagrees_with_approved_config ____________________

session = <sqlalchemy.orm.session.Session object at 0x00000173CE2A0D10>
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x00000173CE3160C0>
tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-260/test_fx_profile_rejects_adapte0')

    def test_fx_profile_rejects_adapter_conversion_that_disagrees_with_approved_config(
        session, monkeypatch, tmp_path,
    ):
>       _fx_profile(session, "FREE_MARKET")

src\tests\test_feed_profile_fx_ingestion.py:114:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

session = <sqlalchemy.orm.session.Session object at 0x00000173CE2A0D10>, rate_type = 'FREE_MARKET'

    def _fx_profile(session, rate_type):
>       profile = create_profile(
            session, domain="FX", profile_key=f"fx.usd.{rate_type.lower()}",
            created_by="operator",
        )
E       TypeError: create_profile() got an unexpected keyword argument 'created_by'

src\tests\test_feed_profile_fx_ingestion.py:28: TypeError
_____________________________ test_profile_ingestion_persists_all_approved_source_fields ______________________________

session = (<sqlalchemy.orm.session.Session object at 0x00000173CACC3B90>, <src.models.entity.Company object at 0x00000173CE330BF0>)
tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-260/test_profile_ingestion_persist0')

    def test_profile_ingestion_persists_all_approved_source_fields(session, tmp_path):
        db, company = session
>       _profile, version = _market_profile(db, company)
                            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^

src\tests\test_feed_profile_market_ingestion.py:90:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

session = <sqlalchemy.orm.session.Session object at 0x00000173CACC3B90>
company = <src.models.entity.Company object at 0x00000173CE330BF0>

    def _market_profile(session, company):
>       profile = create_profile(
            session, domain="MARKET", profile_key="market.saman", created_by="operator",
            company_id=company.company_id,
        )
E       TypeError: create_profile() got an unexpected keyword argument 'created_by'

src\tests\test_feed_profile_market_ingestion.py:40: TypeError
________________________________ test_profile_ticker_mismatch_never_redirects_company _________________________________

session = (<sqlalchemy.orm.session.Session object at 0x00000173CBC37020>, <src.models.entity.Company object at 0x00000173CACC07D0>)
tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-260/test_profile_ticker_mismatch_n0')

    def test_profile_ticker_mismatch_never_redirects_company(session, tmp_path):
        db, company = session
>       _market_profile(db, company)

src\tests\test_feed_profile_market_ingestion.py:121:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

session = <sqlalchemy.orm.session.Session object at 0x00000173CBC37020>
company = <src.models.entity.Company object at 0x00000173CACC07D0>

    def _market_profile(session, company):
>       profile = create_profile(
            session, domain="MARKET", profile_key="market.saman", created_by="operator",
            company_id=company.company_id,
        )
E       TypeError: create_profile() got an unexpected keyword argument 'created_by'

src\tests\test_feed_profile_market_ingestion.py:40: TypeError
__________________________ test_historical_gap_backfill_is_accepted_after_newer_date_exists ___________________________

session = (<sqlalchemy.orm.session.Session object at 0x00000173CAC9AA50>, <src.models.entity.Company object at 0x00000173CE2A2D80>)
tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-260/test_historical_gap_backfill_i0')

    def test_historical_gap_backfill_is_accepted_after_newer_date_exists(session, tmp_path):
        db, company = session
>       _market_profile(db, company)

src\tests\test_feed_profile_market_ingestion.py:139:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

session = <sqlalchemy.orm.session.Session object at 0x00000173CAC9AA50>
company = <src.models.entity.Company object at 0x00000173CE2A2D80>

    def _market_profile(session, company):
>       profile = create_profile(
            session, domain="MARKET", profile_key="market.saman", created_by="operator",
            company_id=company.company_id,
        )
E       TypeError: create_profile() got an unexpected keyword argument 'created_by'

src\tests\test_feed_profile_market_ingestion.py:40: TypeError
____________________________ test_existing_key_rejects_batch_without_persisting_other_rows ____________________________

session = (<sqlalchemy.orm.session.Session object at 0x00000173CCE1A900>, <src.models.entity.Company object at 0x00000173CE679B80>)
tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-260/test_existing_key_rejects_batc0')

    def test_existing_key_rejects_batch_without_persisting_other_rows(session, tmp_path):
        db, company = session
>       _market_profile(db, company)

src\tests\test_feed_profile_market_ingestion.py:161:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

session = <sqlalchemy.orm.session.Session object at 0x00000173CCE1A900>
company = <src.models.entity.Company object at 0x00000173CE679B80>

    def _market_profile(session, company):
>       profile = create_profile(
            session, domain="MARKET", profile_key="market.saman", created_by="operator",
            company_id=company.company_id,
        )
E       TypeError: create_profile() got an unexpected keyword argument 'created_by'

src\tests\test_feed_profile_market_ingestion.py:40: TypeError
____________________ test_historical_v9_metadata_lineage_continues_forward_without_losing_columns _____________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-260/test_historical_v9_metadata_li0')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x00000173CE822D20>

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
>       assert MigrationRunner(engine).upgrade() == 22
E       assert 27 == 22
E        +  where 27 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x00000173CE9860C0>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x00000173CE9860C0> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-260\test_historical_v9_metadata_li0\legacy_v9.sqlite))

src\tests\test_historical_v9_recovery_lineage.py:76: AssertionError
____________________________ test_clean_install_lineage_includes_company_template_catalog _____________________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-260/test_clean_install_lineage_inc0')

    def test_clean_install_lineage_includes_company_template_catalog(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'clean.sqlite'}")
>       assert MigrationRunner(engine).upgrade() == 21
E       assert 26 == 21
E        +  where 26 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x00000173CE9F9A90>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x00000173CE9F9A90> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-260\test_clean_install_lineage_inc0\clean.sqlite))

src\tests\test_historical_v9_recovery_lineage.py:174: AssertionError
______________________ test_clean_lineage_rejects_missing_intermediate_migration_before_applying ______________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-260/test_clean_lineage_rejects_mis0')

    def test_clean_lineage_rejects_missing_intermediate_migration_before_applying(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'clean_gap.sqlite'}")
        runner = MigrationRunner(engine)
>       assert runner.upgrade() == 21
E       assert 26 == 21
E        +  where 26 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x00000173CE9DB950>.upgrade

src\tests\test_historical_v9_recovery_lineage.py:240: AssertionError
____________________________________ test_market_allowlist_ignores_ohlc_and_final _____________________________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-260/test_market_allowlist_ignores_0')

    def test_market_allowlist_ignores_ohlc_and_final(tmp_path):
        path = tmp_path / "market.csv"
        with path.open("w", encoding="utf-8", newline="") as f:
            w = csv.writer(f)
            w.writerow(["J-Date", "Ticker", "Open", "High", "Low", "Close", "Final", "Volume", "No", "Value"])
            w.writerow(["1405-08-10", "SAMAN", "bad", "bad", "bad", "20", "999", "3", "1", "60"])
        result = load_ohlc_csv_rows(path)
>       assert not result.errors
E       AssertionError: assert not ['line 2: invalid Close, Volume, No, or Value']
E        +  where ['line 2: invalid Close, Volume, No, or Value'] = OhlcCsvParseResult(rows=[], records_found=1, errors=['line 2: invalid Close, Volume, No, or Value'], source_columns=('J-Date', 'Ticker', 'Open', 'High', 'Low', 'Close', 'Final', 'Volume', 'No', 'Value')).errors

src\tests\test_market_fx_adapters.py:18: AssertionError
_______________________________ test_market_valid_multirow_batch_and_independent_value ________________________________

db = (Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-260\test_market_valid_multirow_bat0\atomic-te...emp\pytest-of-Papa\pytest-260\test_market_valid_multirow_bat0\atomic-test.db), autoflush=True, expire_on_commit=False))
tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-260/test_market_valid_multirow_bat0')

    def test_market_valid_multirow_batch_and_independent_value(db, tmp_path):
        _, factory = db
        with factory() as session:
            result = ingest_ohlc_csv(session, market_csv(tmp_path, [market_row(1), market_row(2, value="1234")]))
>           assert (result.status, result.records_inserted, result.records_duplicated) == ("COMPLETED", 2, 0)
E           AssertionError: assert ('FAILED', 0, 0) == ('COMPLETED', 2, 0)
E
E             At index 0 diff: 'FAILED' != 'COMPLETED'
E             Use -v to get more diff

src\tests\test_market_fx_atomic_ingestion.py:54: AssertionError
_____________________________________ test_market_invalid_row_rejects_whole_batch _____________________________________

db = (Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-260\test_market_invalid_row_reject0\atomic-te...emp\pytest-of-Papa\pytest-260\test_market_invalid_row_reject0\atomic-test.db), autoflush=True, expire_on_commit=False))
tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-260/test_market_invalid_row_reject0')

    def test_market_invalid_row_rejects_whole_batch(db, tmp_path):
        _, factory = db
        with factory() as session:
            result = ingest_ohlc_csv(session, market_csv(tmp_path, [market_row(1), market_row(2, volume="bad")]))
            assert result.status == "FAILED" and result.records_inserted == 0
>           assert result.records_failed == 2 and result.records_invalid == 1
E           AssertionError: assert (2 == 2 and 2 == 1)
E            +  where 2 = OhlcIngestionResult(ingestion_id=1, records_found=2, records_inserted=0, records_updated=0, records_failed=2, status='FAILED', records_duplicated=0, records_invalid=2).records_failed
E            +  and   2 = OhlcIngestionResult(ingestion_id=1, records_found=2, records_inserted=0, records_updated=0, records_failed=2, status='FAILED', records_duplicated=0, records_invalid=2).records_invalid

src\tests\test_market_fx_atomic_ingestion.py:65: AssertionError
_______________________________ test_market_ticker_codal_symbol_conflict_rejects_batch ________________________________

db = (Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-260\test_market_ticker_codal_symbo0\atomic-te...emp\pytest-of-Papa\pytest-260\test_market_ticker_codal_symbo0\atomic-test.db), autoflush=True, expire_on_commit=False))
tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-260/test_market_ticker_codal_symbo0')

    def test_market_ticker_codal_symbol_conflict_rejects_batch(db, tmp_path):
        _, factory = db
        with factory() as session:
            original = session.query(Company).filter_by(ticker="SAMAN").one()
            # The CSV ticker resolves to this company, but its approved CODAL
            # symbol differs; the ingestion must reject rather than guess identity.
            original.codal_symbol = "SAMAN-ALT"
            session.commit()
            result = ingest_ohlc_csv(session, market_csv(tmp_path, [market_row(1)]))
            assert result.status == "FAILED"
            audit = session.get(IngestionRun, result.ingestion_id)
>           assert "ROW_1_TICKER_IDENTITY_CONFLICT" in audit.error_log
E           AssertionError: assert 'ROW_1_TICKER_IDENTITY_CONFLICT' in 'duplicate_count=0; invalid_count=1; codes=ROW_1_INVALID_MARKET_VALUE'
E            +  where 'duplicate_count=0; invalid_count=1; codes=ROW_1_INVALID_MARKET_VALUE' = <src.models.audit.IngestionRun object at 0x00000173CEBF5490>.error_log

src\tests\test_market_fx_atomic_ingestion.py:83: AssertionError
______________________ test_market_inbatch_identical_duplicate_and_existing_replay_are_unchanged ______________________

db = (Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-260\test_market_inbatch_identical_0\atomic-te...emp\pytest-of-Papa\pytest-260\test_market_inbatch_identical_0\atomic-test.db), autoflush=True, expire_on_commit=False))
tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-260/test_market_inbatch_identical_0')

    def test_market_inbatch_identical_duplicate_and_existing_replay_are_unchanged(db, tmp_path):
        _, factory = db
        path = market_csv(tmp_path, [market_row(1), market_row(1)])
        with factory() as session:
            first = ingest_ohlc_csv(session, path)
>           assert first.status == "COMPLETED" and first.records_inserted == 1
E           AssertionError: assert ('FAILED' == 'COMPLETED'
E
E             - COMPLETED
E             + FAILED)

src\tests\test_market_fx_atomic_ingestion.py:91: AssertionError
_________________________________ test_market_existing_payload_conflict_rejects_batch _________________________________

db = (Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-260\test_market_existing_payload_c0\atomic-te...emp\pytest-of-Papa\pytest-260\test_market_existing_payload_c0\atomic-test.db), autoflush=True, expire_on_commit=False))
tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-260/test_market_existing_payload_c0')

    def test_market_existing_payload_conflict_rejects_batch(db, tmp_path):
        _, factory = db
        with factory() as session:
>           assert ingest_ohlc_csv(session, market_csv(tmp_path, [market_row(1)])).status == "COMPLETED"
E           AssertionError: assert 'FAILED' == 'COMPLETED'
E
E             - COMPLETED
E             + FAILED

src\tests\test_market_fx_atomic_ingestion.py:111: AssertionError
_______________________ test_market_commit_failure_rolls_back_pending_writes_and_audits_failed ________________________

db = (Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-260\test_market_commit_failure_rol0\atomic-te...emp\pytest-of-Papa\pytest-260\test_market_commit_failure_rol0\atomic-test.db), autoflush=True, expire_on_commit=False))
tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-260/test_market_commit_failure_rol0')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x00000173CEB58230>

    def test_market_commit_failure_rolls_back_pending_writes_and_audits_failed(db, tmp_path, monkeypatch):
        _, factory = db
        with factory() as session:
            real_commit = session.commit
            calls = 0
            def fail_second_commit():
                nonlocal calls
                calls += 1
                if calls == 2:
                    raise RuntimeError("sensitive injected failure payload")
                return real_commit()
            monkeypatch.setattr(session, "commit", fail_second_commit)
>           result = ingest_ohlc_csv(session, market_csv(tmp_path, [market_row(1), market_row(2)]))
                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

src\tests\test_market_fx_atomic_ingestion.py:131:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\ingestion\service.py:289: in ingest_ohlc_csv
    result = _market_ingest(session, path, source_label=source_label)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
src\ingestion\market\ingestion.py:215: in ingest_ohlc_csv
    finish_failed_run(session, run_id, records_found=records_found,
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

session = <sqlalchemy.orm.session.Session object at 0x00000173CEB5B950>, run_id = 1, records_found = 2
duplicate_count = 0, invalid_count = 2, codes = ['ROW_1_INVALID_MARKET_VALUE', 'ROW_2_INVALID_MARKET_VALUE']

    def finish_failed_run(session: Session, run_id: int, *, records_found: int,
                          duplicate_count: int, invalid_count: int, codes: list[str]) -> None:
        """Persist FAILED after canonical rollback in its own transaction."""
        session.rollback()
        try:
            run = session.get(IngestionRun, run_id)
            if run is None:
                raise IngestionAuditError("started ingestion audit row is missing")
            run.status = "FAILED"
            run.records_found = records_found
            run.records_inserted = 0
            run.records_updated = 0
            run.records_failed = records_found
            run.error_log = _summary(duplicate_count=duplicate_count,
                                     invalid_count=invalid_count, codes=codes)
            run.finished_at = utc_now_naive()
            session.commit()
        except Exception:
            session.rollback()
>           raise IngestionAuditError("unable to persist FAILED ingestion audit") from None
E           src.ingestion.common.atomic.IngestionAuditError: unable to persist FAILED ingestion audit

src\ingestion\common\atomic.py:84: IngestionAuditError
______________________________ test_two_independent_sessions_observe_replay_and_conflict ______________________________

db = (Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-260\test_two_independent_sessions_0\atomic-te...emp\pytest-of-Papa\pytest-260\test_two_independent_sessions_0\atomic-test.db), autoflush=True, expire_on_commit=False))
tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-260/test_two_independent_sessions_0')

    def test_two_independent_sessions_observe_replay_and_conflict(db, tmp_path):
        _, factory = db
        with factory() as first_session:
            first = ingest_fx_rates(first_session, [fx("123")])
            assert first.records_inserted == 1
        with factory() as second_session:
            replay = ingest_fx_rates(second_session, [fx("123")])
            assert replay.records_duplicated == 1 and replay.records_inserted == 0
        with factory() as third_session:
            conflict = ingest_fx_rates(third_session, [fx("124")])
            assert conflict.status == "FAILED" and third_session.query(FXRate).count() == 1
        market_path = market_csv(tmp_path, [market_row(3)])
        with factory() as market_session_one:
>           assert ingest_ohlc_csv(market_session_one, market_path).records_inserted == 1
E           AssertionError: assert 0 == 1
E            +  where 0 = OhlcIngestionResult(ingestion_id=4, records_found=1, records_inserted=0, records_updated=0, records_failed=1, status='FAILED', records_duplicated=0, records_invalid=1).records_inserted
E            +    where OhlcIngestionResult(ingestion_id=4, records_found=1, records_inserted=0, records_updated=0, records_failed=1, status='FAILED', records_duplicated=0, records_invalid=1) = ingest_ohlc_csv(<sqlalchemy.orm.session.Session object at 0x00000173CEE26090>, WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-260/test_two_independent_sessions_0/market.csv'))

src\tests\test_market_fx_atomic_ingestion.py:231: AssertionError
__________________ test_migration12_fails_closed_on_preexisting_duplicate_inputs[normalized_fact_id] __________________

self = <sqlalchemy.engine.base.Connection object at 0x00000173CEE42FF0>
dialect = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x00000173CEC90500>
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x00000173CEC906E0>
statement = <sqlalchemy.dialects.sqlite.base.SQLiteCompiler object at 0x00000173CEC90EC0>, parameters = [()]

    def _exec_single_context(
        self,
        dialect: Dialect,
        context: ExecutionContext,
        statement: Union[str, Compiled],
        parameters: Optional[_AnyMultiExecuteParams],
    ) -> CursorResult[Any]:
        """continue the _execute_context() method for a single DBAPI
        cursor.execute() or cursor.executemany() call.

        """
        if dialect.bind_typing is BindTyping.SETINPUTSIZES:
            generic_setinputsizes = context._prepare_set_input_sizes()

            if generic_setinputsizes:
                try:
                    dialect.do_set_input_sizes(
                        context.cursor, generic_setinputsizes, context
                    )
                except BaseException as e:
                    self._handle_dbapi_exception(
                        e, str(statement), parameters, None, context
                    )

        cursor, str_statement, parameters = (
            context.cursor,
            context.statement,
            context.parameters,
        )

        effective_parameters: Optional[_AnyExecuteParams]

        if not context.executemany:
            effective_parameters = parameters[0]
        else:
            effective_parameters = parameters

        if self._has_events or self.engine._has_events:
            for fn in self.dispatch.before_cursor_execute:
                str_statement, effective_parameters = fn(
                    self,
                    cursor,
                    str_statement,
                    effective_parameters,
                    context,
                    context.executemany,
                )

        if self._echo:
            self._log_info(str_statement)

            stats = context._get_cache_stats()

            if not self.engine.hide_parameters:
                self._log_info(
                    "[%s] %r",
                    stats,
                    sql_util._repr_params(
                        effective_parameters,
                        batches=10,
                        ismulti=context.executemany,
                    ),
                )
            else:
                self._log_info(
                    "[%s] [SQL parameters hidden due to hide_parameters=True]",
                    stats,
                )

        evt_handled: bool = False
        try:
            if context.execute_style is ExecuteStyle.EXECUTEMANY:
                effective_parameters = cast(
                    "_CoreMultiExecuteParams", effective_parameters
                )
                if self.dialect._has_events:
                    for fn in self.dialect.dispatch.do_executemany:
                        if fn(
                            cursor,
                            str_statement,
                            effective_parameters,
                            context,
                        ):
                            evt_handled = True
                            break
                if not evt_handled:
                    self.dialect.do_executemany(
                        cursor,
                        str_statement,
                        effective_parameters,
                        context,
                    )
            elif not effective_parameters and context.no_parameters:
                if self.dialect._has_events:
                    for fn in self.dialect.dispatch.do_execute_no_params:
                        if fn(cursor, str_statement, context):
                            evt_handled = True
                            break
                if not evt_handled:
                    self.dialect.do_execute_no_params(
                        cursor, str_statement, context
                    )
            else:
                effective_parameters = cast(
                    "_CoreSingleExecuteParams", effective_parameters
                )
                if self.dialect._has_events:
                    for fn in self.dialect.dispatch.do_execute:
                        if fn(
                            cursor,
                            str_statement,
                            effective_parameters,
                            context,
                        ):
                            evt_handled = True
                            break
                if not evt_handled:
>                   self.dialect.do_execute(
                        cursor, str_statement, effective_parameters, context
                    )

Lib\site-packages\sqlalchemy\engine\base.py:1969:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x00000173CEC90500>
cursor = <sqlite3.Cursor object at 0x00000173CEB5F5C0>
statement = "INSERT INTO derived_financial_fact_inputs (derived_fact_id,normalized_fact_id,derived_input_fact_id,input_role) VALUES (10,20,NULL,'INPUT'),(10,20,NULL,'INPUT')"
parameters = (), context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x00000173CEC906E0>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlite3.IntegrityError: UNIQUE constraint failed: derived_financial_fact_inputs.derived_fact_id, derived_financial_fact_inputs.normalized_fact_id, derived_financial_fact_inputs.input_role

Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError

The above exception was the direct cause of the following exception:

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-260/test_migration12_fails_closed_0')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x00000173CEC91640>, source_column = 'normalized_fact_id'

    @pytest.mark.parametrize("source_column", ["normalized_fact_id", "derived_input_fact_id"])
    def test_migration12_fails_closed_on_preexisting_duplicate_inputs(
        tmp_path, monkeypatch, source_column,
    ):
        engine = create_engine(f"sqlite:///{tmp_path / (source_column + '.sqlite')}")
        migrations = _migration_prefix(monkeypatch, 11)
        assert MigrationRunner(engine).upgrade() == 11
        other = "derived_input_fact_id" if source_column == "normalized_fact_id" else "normalized_fact_id"
        with engine.begin() as connection:
>           connection.execute(text(
                f"INSERT INTO derived_financial_fact_inputs "
                f"(derived_fact_id,{source_column},{other},input_role) VALUES "
                "(10,20,NULL,'INPUT'),(10,20,NULL,'INPUT')"
            ))

src\tests\test_migration_12_constraints.py:67:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
Lib\site-packages\sqlalchemy\engine\base.py:1421: in execute
    return meth(
Lib\site-packages\sqlalchemy\sql\elements.py:526: in _execute_on_connection
    return connection._execute_clauseelement(
Lib\site-packages\sqlalchemy\engine\base.py:1643: in _execute_clauseelement
    ret = self._execute_context(
Lib\site-packages\sqlalchemy\engine\base.py:1848: in _execute_context
    return self._exec_single_context(
Lib\site-packages\sqlalchemy\engine\base.py:1988: in _exec_single_context
    self._handle_dbapi_exception(
Lib\site-packages\sqlalchemy\engine\base.py:2365: in _handle_dbapi_exception
    raise sqlalchemy_exception.with_traceback(exc_info[2]) from e
Lib\site-packages\sqlalchemy\engine\base.py:1969: in _exec_single_context
    self.dialect.do_execute(
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x00000173CEC90500>
cursor = <sqlite3.Cursor object at 0x00000173CEB5F5C0>
statement = "INSERT INTO derived_financial_fact_inputs (derived_fact_id,normalized_fact_id,derived_input_fact_id,input_role) VALUES (10,20,NULL,'INPUT'),(10,20,NULL,'INPUT')"
parameters = (), context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x00000173CEC906E0>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) UNIQUE constraint failed: derived_financial_fact_inputs.derived_fact_id, derived_financial_fact_inputs.normalized_fact_id, derived_financial_fact_inputs.input_role
E       [SQL: INSERT INTO derived_financial_fact_inputs (derived_fact_id,normalized_fact_id,derived_input_fact_id,input_role) VALUES (10,20,NULL,'INPUT'),(10,20,NULL,'INPUT')]
E       (Background on this error at: https://sqlalche.me/e/20/gkpj)

Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError
________________ test_migration12_fails_closed_on_preexisting_duplicate_inputs[derived_input_fact_id] _________________

self = <sqlalchemy.engine.base.Connection object at 0x00000173CEB329C0>
dialect = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x00000173CEC75E80>
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x00000173CEDA2AE0>
statement = <sqlalchemy.dialects.sqlite.base.SQLiteCompiler object at 0x00000173CCD67D70>, parameters = [()]

    def _exec_single_context(
        self,
        dialect: Dialect,
        context: ExecutionContext,
        statement: Union[str, Compiled],
        parameters: Optional[_AnyMultiExecuteParams],
    ) -> CursorResult[Any]:
        """continue the _execute_context() method for a single DBAPI
        cursor.execute() or cursor.executemany() call.

        """
        if dialect.bind_typing is BindTyping.SETINPUTSIZES:
            generic_setinputsizes = context._prepare_set_input_sizes()

            if generic_setinputsizes:
                try:
                    dialect.do_set_input_sizes(
                        context.cursor, generic_setinputsizes, context
                    )
                except BaseException as e:
                    self._handle_dbapi_exception(
                        e, str(statement), parameters, None, context
                    )

        cursor, str_statement, parameters = (
            context.cursor,
            context.statement,
            context.parameters,
        )

        effective_parameters: Optional[_AnyExecuteParams]

        if not context.executemany:
            effective_parameters = parameters[0]
        else:
            effective_parameters = parameters

        if self._has_events or self.engine._has_events:
            for fn in self.dispatch.before_cursor_execute:
                str_statement, effective_parameters = fn(
                    self,
                    cursor,
                    str_statement,
                    effective_parameters,
                    context,
                    context.executemany,
                )

        if self._echo:
            self._log_info(str_statement)

            stats = context._get_cache_stats()

            if not self.engine.hide_parameters:
                self._log_info(
                    "[%s] %r",
                    stats,
                    sql_util._repr_params(
                        effective_parameters,
                        batches=10,
                        ismulti=context.executemany,
                    ),
                )
            else:
                self._log_info(
                    "[%s] [SQL parameters hidden due to hide_parameters=True]",
                    stats,
                )

        evt_handled: bool = False
        try:
            if context.execute_style is ExecuteStyle.EXECUTEMANY:
                effective_parameters = cast(
                    "_CoreMultiExecuteParams", effective_parameters
                )
                if self.dialect._has_events:
                    for fn in self.dialect.dispatch.do_executemany:
                        if fn(
                            cursor,
                            str_statement,
                            effective_parameters,
                            context,
                        ):
                            evt_handled = True
                            break
                if not evt_handled:
                    self.dialect.do_executemany(
                        cursor,
                        str_statement,
                        effective_parameters,
                        context,
                    )
            elif not effective_parameters and context.no_parameters:
                if self.dialect._has_events:
                    for fn in self.dialect.dispatch.do_execute_no_params:
                        if fn(cursor, str_statement, context):
                            evt_handled = True
                            break
                if not evt_handled:
                    self.dialect.do_execute_no_params(
                        cursor, str_statement, context
                    )
            else:
                effective_parameters = cast(
                    "_CoreSingleExecuteParams", effective_parameters
                )
                if self.dialect._has_events:
                    for fn in self.dialect.dispatch.do_execute:
                        if fn(
                            cursor,
                            str_statement,
                            effective_parameters,
                            context,
                        ):
                            evt_handled = True
                            break
                if not evt_handled:
>                   self.dialect.do_execute(
                        cursor, str_statement, effective_parameters, context
                    )

Lib\site-packages\sqlalchemy\engine\base.py:1969:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x00000173CEC75E80>
cursor = <sqlite3.Cursor object at 0x00000173CF778B40>
statement = "INSERT INTO derived_financial_fact_inputs (derived_fact_id,derived_input_fact_id,normalized_fact_id,input_role) VALUES (10,20,NULL,'INPUT'),(10,20,NULL,'INPUT')"
parameters = (), context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x00000173CEDA2AE0>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlite3.IntegrityError: UNIQUE constraint failed: derived_financial_fact_inputs.derived_fact_id, derived_financial_fact_inputs.derived_input_fact_id, derived_financial_fact_inputs.input_role

Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError

The above exception was the direct cause of the following exception:

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-260/test_migration12_fails_closed_1')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x00000173CEC76E40>, source_column = 'derived_input_fact_id'

    @pytest.mark.parametrize("source_column", ["normalized_fact_id", "derived_input_fact_id"])
    def test_migration12_fails_closed_on_preexisting_duplicate_inputs(
        tmp_path, monkeypatch, source_column,
    ):
        engine = create_engine(f"sqlite:///{tmp_path / (source_column + '.sqlite')}")
        migrations = _migration_prefix(monkeypatch, 11)
        assert MigrationRunner(engine).upgrade() == 11
        other = "derived_input_fact_id" if source_column == "normalized_fact_id" else "normalized_fact_id"
        with engine.begin() as connection:
>           connection.execute(text(
                f"INSERT INTO derived_financial_fact_inputs "
                f"(derived_fact_id,{source_column},{other},input_role) VALUES "
                "(10,20,NULL,'INPUT'),(10,20,NULL,'INPUT')"
            ))

src\tests\test_migration_12_constraints.py:67:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
Lib\site-packages\sqlalchemy\engine\base.py:1421: in execute
    return meth(
Lib\site-packages\sqlalchemy\sql\elements.py:526: in _execute_on_connection
    return connection._execute_clauseelement(
Lib\site-packages\sqlalchemy\engine\base.py:1643: in _execute_clauseelement
    ret = self._execute_context(
Lib\site-packages\sqlalchemy\engine\base.py:1848: in _execute_context
    return self._exec_single_context(
Lib\site-packages\sqlalchemy\engine\base.py:1988: in _exec_single_context
    self._handle_dbapi_exception(
Lib\site-packages\sqlalchemy\engine\base.py:2365: in _handle_dbapi_exception
    raise sqlalchemy_exception.with_traceback(exc_info[2]) from e
Lib\site-packages\sqlalchemy\engine\base.py:1969: in _exec_single_context
    self.dialect.do_execute(
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x00000173CEC75E80>
cursor = <sqlite3.Cursor object at 0x00000173CF778B40>
statement = "INSERT INTO derived_financial_fact_inputs (derived_fact_id,derived_input_fact_id,normalized_fact_id,input_role) VALUES (10,20,NULL,'INPUT'),(10,20,NULL,'INPUT')"
parameters = (), context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x00000173CEDA2AE0>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) UNIQUE constraint failed: derived_financial_fact_inputs.derived_fact_id, derived_financial_fact_inputs.derived_input_fact_id, derived_financial_fact_inputs.input_role
E       [SQL: INSERT INTO derived_financial_fact_inputs (derived_fact_id,derived_input_fact_id,normalized_fact_id,input_role) VALUES (10,20,NULL,'INPUT'),(10,20,NULL,'INPUT')]
E       (Background on this error at: https://sqlalche.me/e/20/gkpj)

Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError
_________________________ test_migration12_is_idempotent_and_preserves_prior_rows_and_schema __________________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-260/test_migration12_is_idempotent0')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x00000173CD15DD60>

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
>       assert MigrationRunner(engine).upgrade() == 21
E       assert 26 == 21
E        +  where 26 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x00000173CE6B4E00>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x00000173CE6B4E00> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-260\test_migration12_is_idempotent0\preservation.sqlite))

src\tests\test_migration_12_constraints.py:230: AssertionError
______________________ test_clean_and_historical_v9_lineages_include_distinct_retrofit_versions _______________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-260/test_clean_and_historical_v9_l0')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x00000173CEAE92E0>

    def test_clean_and_historical_v9_lineages_include_distinct_retrofit_versions(tmp_path, monkeypatch):
        clean_migrations = tuple(migration_runner._migration_list())
        legacy_migrations = tuple(migration_runner._legacy_v9_recovery_migration_list())
        clean_engine = create_engine(f"sqlite:///{tmp_path / 'clean.sqlite'}")
        monkeypatch.setattr(migration_runner, "_migration_list", lambda: clean_migrations[:20])
        assert MigrationRunner(clean_engine).upgrade() == 20
        with clean_engine.connect() as connection:
            # The baseline metadata already creates the history table. Migration 21
            # installs its append-only and monotonicity guards; verify that boundary.
>           assert "industry_catalog_seed_history" in inspect(connection).get_table_names()
E           AssertionError: assert 'industry_catalog_seed_history' in ['canonical_approvals', 'canonical_company_fiscal_calendars', 'canonical_dimension_members', 'canonical_dimension_sets', 'canonical_fact_provenance', 'canonical_financial_facts', ...]
E            +  where ['canonical_approvals', 'canonical_company_fiscal_calendars', 'canonical_dimension_members', 'canonical_dimension_sets', 'canonical_fact_provenance', 'canonical_financial_facts', ...] = get_table_names()
E            +    where get_table_names = <sqlalchemy.engine.reflection.Inspector object at 0x00000173CEDC2630>.get_table_names
E            +      where <sqlalchemy.engine.reflection.Inspector object at 0x00000173CEDC2630> = inspect(<sqlalchemy.engine.base.Connection object at 0x00000173CE8B12E0>)

src\tests\test_migration_2_foreign_key_retrofit.py:231: AssertionError
_________________________ test_clean_lineage_candidate_rehearsal_migrates_only_new_candidate __________________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-260/test_clean_lineage_candidate_r0')

    def test_clean_lineage_candidate_rehearsal_migrates_only_new_candidate(tmp_path):
        source = tmp_path / "source-clean.db"
        candidate = tmp_path / "candidate-clean.db"
        engine = create_engine(f"sqlite:///{source.as_posix()}")
        try:
>           assert MigrationRunner(engine).upgrade() == 19
E           assert 26 == 19
E            +  where 26 = upgrade()
E            +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x00000173CE5BD610>.upgrade
E            +      where <src.migrations.runner.MigrationRunner object at 0x00000173CE5BD610> = MigrationRunner(Engine(sqlite:///C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-260/test_clean_lineage_candidate_r0/source-clean.db))

src\tests\test_rehearse_sqlite_migration_candidate.py:23: AssertionError
_________________________ test_historical_v9_v13_source_rehearses_forward_to_v20_on_candidate _________________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-260/test_historical_v9_v13_source_0')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x00000173CB0ECF20>

    def test_historical_v9_v13_source_rehearses_forward_to_v20_on_candidate(tmp_path, monkeypatch):
        source = tmp_path / "source-historical-v9-v13.db"
        candidate = tmp_path / "candidate-historical-v9-v20.db"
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

>       assert result["final_version"] == 20
E       assert 27 == 20

src\tests\test_rehearse_sqlite_migration_candidate.py:81: AssertionError
______________________ test_candidate_rehearsal_refuses_wrong_lineage_without_creating_candidate ______________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-260/test_candidate_rehearsal_refus0')

    def test_candidate_rehearsal_refuses_wrong_lineage_without_creating_candidate(tmp_path):
        source = tmp_path / "source-clean.db"
        candidate = tmp_path / "candidate.db"
        engine = create_engine(f"sqlite:///{source.as_posix()}")
        try:
>           assert MigrationRunner(engine).upgrade() == 19
E           assert 26 == 19
E            +  where 26 = upgrade()
E            +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x00000173CE9DB8C0>.upgrade
E            +      where <src.migrations.runner.MigrationRunner object at 0x00000173CE9DB8C0> = MigrationRunner(Engine(sqlite:///C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-260/test_candidate_rehearsal_refus0/source-clean.db))

src\tests\test_rehearse_sqlite_migration_candidate.py:113: AssertionError
________________________________ test_candidate_rehearsal_refuses_existing_destination ________________________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-260/test_candidate_rehearsal_refus1')

    def test_candidate_rehearsal_refuses_existing_destination(tmp_path):
        source = tmp_path / "source-clean.db"
        candidate = tmp_path / "candidate.db"
        engine = create_engine(f"sqlite:///{source.as_posix()}")
        try:
>           assert MigrationRunner(engine).upgrade() == 19
E           assert 26 == 19
E            +  where 26 = upgrade()
E            +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x00000173CE5EE780>.upgrade
E            +      where <src.migrations.runner.MigrationRunner object at 0x00000173CE5EE780> = MigrationRunner(Engine(sqlite:///C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-260/test_candidate_rehearsal_refus1/source-clean.db))

src\tests\test_rehearse_sqlite_migration_candidate.py:128: AssertionError
____________________ test_canonical_approval_database_defaults_match_metadata_and_both_migrations _____________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-260/test_canonical_approval_databa0')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x00000173CCDD54F0>

    def test_canonical_approval_database_defaults_match_metadata_and_both_migrations(
        tmp_path, monkeypatch
    ):
        metadata_engine = create_engine(f"sqlite:///{tmp_path / 'metadata.sqlite'}")
        CanonicalApproval.__table__.create(metadata_engine)
        clean_engine = create_engine(f"sqlite:///{tmp_path / 'clean.sqlite'}")
>       assert MigrationRunner(clean_engine).upgrade() == 21
E       assert 26 == 21
E        +  where 26 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x00000173CCE7BB60>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x00000173CCE7BB60> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-260\test_canonical_approval_databa0\clean.sqlite))

src\tests\test_schema_integrity_parity.py:143: AssertionError
_________________ test_jalali_guards_reject_invalid_direct_sql_insert_and_update[market_daily-clean] __________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-260/test_jalali_guards_reject_inva0')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x00000173CB0596A0>, lineage = 'clean', table = 'market_daily'

    @pytest.mark.parametrize("lineage", ["clean", "historical_v9"])
    @pytest.mark.parametrize("table", ["market_daily", "fx_rates"])
    def test_jalali_guards_reject_invalid_direct_sql_insert_and_update(
        tmp_path, monkeypatch, lineage, table
    ):
        engine = create_engine(f"sqlite:///{tmp_path / f'{lineage}_{table}.sqlite'}")
        if lineage == "clean":
>           assert MigrationRunner(engine).upgrade() == 21
E           assert 26 == 21
E            +  where 26 = upgrade()
E            +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x00000173CB058D10>.upgrade
E            +      where <src.migrations.runner.MigrationRunner object at 0x00000173CB058D10> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-260\test_jalali_guards_reject_inva0\clean_market_daily.sqlite))

src\tests\test_schema_integrity_parity.py:208: AssertionError
_____________ test_jalali_guards_reject_invalid_direct_sql_insert_and_update[market_daily-historical_v9] ______________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-260/test_jalali_guards_reject_inva1')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x00000173CCE78350>, lineage = 'historical_v9'
table = 'market_daily'

    @pytest.mark.parametrize("lineage", ["clean", "historical_v9"])
    @pytest.mark.parametrize("table", ["market_daily", "fx_rates"])
    def test_jalali_guards_reject_invalid_direct_sql_insert_and_update(
        tmp_path, monkeypatch, lineage, table
    ):
        engine = create_engine(f"sqlite:///{tmp_path / f'{lineage}_{table}.sqlite'}")
        if lineage == "clean":
            assert MigrationRunner(engine).upgrade() == 21
        else:
>           _upgrade_historical_v9(engine, monkeypatch)

src\tests\test_schema_integrity_parity.py:210:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

engine = Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-260\test_jalali_guards_reject_inva1\historical_v9_market_daily.sqlite)
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x00000173CCE78350>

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
>       assert MigrationRunner(engine).upgrade() == 22
E       assert 27 == 22
E        +  where 27 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x00000173CE889E50>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x00000173CE889E50> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-260\test_jalali_guards_reject_inva1\historical_v9_market_daily.sqlite))

src\tests\test_schema_integrity_parity.py:198: AssertionError
___________________ test_jalali_guards_reject_invalid_direct_sql_insert_and_update[fx_rates-clean] ____________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-260/test_jalali_guards_reject_inva2')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x00000173CEA6FB00>, lineage = 'clean', table = 'fx_rates'

    @pytest.mark.parametrize("lineage", ["clean", "historical_v9"])
    @pytest.mark.parametrize("table", ["market_daily", "fx_rates"])
    def test_jalali_guards_reject_invalid_direct_sql_insert_and_update(
        tmp_path, monkeypatch, lineage, table
    ):
        engine = create_engine(f"sqlite:///{tmp_path / f'{lineage}_{table}.sqlite'}")
        if lineage == "clean":
>           assert MigrationRunner(engine).upgrade() == 21
E           assert 26 == 21
E            +  where 26 = upgrade()
E            +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x00000173CB0EDF70>.upgrade
E            +      where <src.migrations.runner.MigrationRunner object at 0x00000173CB0EDF70> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-260\test_jalali_guards_reject_inva2\clean_fx_rates.sqlite))

src\tests\test_schema_integrity_parity.py:208: AssertionError
_______________ test_jalali_guards_reject_invalid_direct_sql_insert_and_update[fx_rates-historical_v9] ________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-260/test_jalali_guards_reject_inva3')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x00000173CEBF7F20>, lineage = 'historical_v9'
table = 'fx_rates'

    @pytest.mark.parametrize("lineage", ["clean", "historical_v9"])
    @pytest.mark.parametrize("table", ["market_daily", "fx_rates"])
    def test_jalali_guards_reject_invalid_direct_sql_insert_and_update(
        tmp_path, monkeypatch, lineage, table
    ):
        engine = create_engine(f"sqlite:///{tmp_path / f'{lineage}_{table}.sqlite'}")
        if lineage == "clean":
            assert MigrationRunner(engine).upgrade() == 21
        else:
>           _upgrade_historical_v9(engine, monkeypatch)

src\tests\test_schema_integrity_parity.py:210:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

engine = Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-260\test_jalali_guards_reject_inva3\historical_v9_fx_rates.sqlite)
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x00000173CEBF7F20>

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
>       assert MigrationRunner(engine).upgrade() == 22
E       assert 27 == 22
E        +  where 27 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x00000173CE67F8C0>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x00000173CE67F8C0> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-260\test_jalali_guards_reject_inva3\historical_v9_fx_rates.sqlite))

src\tests\test_schema_integrity_parity.py:198: AssertionError
___________________ test_share_history_ui_commits_start_date_and_observation_for_reopened_sessions ____________________

monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x00000173CEF2E9C0>

    def test_share_history_ui_commits_start_date_and_observation_for_reopened_sessions(monkeypatch):
        from sqlalchemy import create_engine, select
        from sqlalchemy.orm import Session, sessionmaker

        from src.migrations.runner import MigrationRunner
        from src.models.canonical_share import CanonicalShareObservation, CompanySoftwareLifecycle
        from src.models.entity import Company, Industry

        engine = create_engine("sqlite:///:memory:")
>       assert MigrationRunner(engine).upgrade() == 22
E       AssertionError: assert 26 == 22
E        +  where 26 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x00000173CEF2EE70>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x00000173CEF2EE70> = <class 'src.migrations.runner.MigrationRunner'>(Engine(sqlite:///:memory:))

src\tests\test_share_history_ui.py:34: AssertionError
___________________ test_clean_install_migrations_reach_version_twenty_one_without_forecast_tables ____________________

    def test_clean_install_migrations_reach_version_twenty_one_without_forecast_tables():
        engine = create_engine("sqlite:///:memory:")
        runner = MigrationRunner(engine)

>       assert runner.upgrade() == 21
E       assert 26 == 21
E        +  where 26 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x00000173CFA61670>.upgrade

src\tests\test_stage1_database_integrity.py:35: AssertionError
______________________________ test_clean_v17_final_migration_preserves_source_sentinels ______________________________

monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x00000173D1BDB920>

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
>       assert runner.upgrade() == 21
E       assert 26 == 21
E        +  where 26 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x00000173D1BDB260>.upgrade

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
>       assert runner.upgrade() == 21
E       assert 26 == 21
E        +  where 26 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x00000173CB175490>.upgrade

src\tests\test_stage1_database_integrity.py:142: AssertionError
_________________________ test_legacy_v9_lineage_removes_forecast_tables_at_version_nineteen __________________________

    def test_legacy_v9_lineage_removes_forecast_tables_at_version_nineteen():
        engine = create_engine("sqlite:///:memory:")
        runner = MigrationRunner(engine)
>       assert runner.upgrade() == 21
E       assert 26 == 21
E        +  where 26 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x00000173CF217B30>.upgrade

src\tests\test_stage1_database_integrity.py:161: AssertionError
___________________________ test_migration_runner_upgrades_empty_database_and_is_idempotent ___________________________

    def test_migration_runner_upgrades_empty_database_and_is_idempotent():
        migration_engine = create_engine("sqlite:///:memory:")
        runner = MigrationRunner(migration_engine)
        assert runner.current_version() == 0
>       assert runner.upgrade() == 21
E       assert 26 == 21
E        +  where 26 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x00000173CEF2C800>.upgrade

src\tests\test_stage1_rules.py:292: AssertionError
______________ test_canonical_financial_period_jalali_guards_run_through_both_migration_lineages[clean] _______________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-260/test_canonical_financial_perio0')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x00000173CD1EC4D0>, lineage = 'clean'

    @pytest.mark.parametrize("lineage", ["clean", "historical_v9"])
    def test_canonical_financial_period_jalali_guards_run_through_both_migration_lineages(
        tmp_path, monkeypatch, lineage
    ):
        engine = create_engine(f"sqlite:///{tmp_path / f'{lineage}_canonical_periods.sqlite'}")
        migrations = tuple(migration_runner._migration_list())

        if lineage == "clean":
>           assert MigrationRunner(engine).upgrade() == 21
E           assert 26 == 21
E            +  where 26 = upgrade()
E            +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x00000173CCEA0FE0>.upgrade
E            +      where <src.migrations.runner.MigrationRunner object at 0x00000173CCEA0FE0> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-260\test_canonical_financial_perio0\clean_canonical_periods.sqlite))

src\tests\test_task017_model_constraints.py:218: AssertionError
__________ test_canonical_financial_period_jalali_guards_run_through_both_migration_lineages[historical_v9] ___________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-260/test_canonical_financial_perio1')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x00000173CF3BDF40>, lineage = 'historical_v9'

    @pytest.mark.parametrize("lineage", ["clean", "historical_v9"])
    def test_canonical_financial_period_jalali_guards_run_through_both_migration_lineages(
        tmp_path, monkeypatch, lineage
    ):
        engine = create_engine(f"sqlite:///{tmp_path / f'{lineage}_canonical_periods.sqlite'}")
        migrations = tuple(migration_runner._migration_list())

        if lineage == "clean":
            assert MigrationRunner(engine).upgrade() == 21
            expected_version = 21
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
>           assert MigrationRunner(engine).upgrade() == 22
E           assert 27 == 22
E            +  where 27 = upgrade()
E            +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x00000173CF3C60F0>.upgrade
E            +      where <src.migrations.runner.MigrationRunner object at 0x00000173CF3C60F0> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-260\test_canonical_financial_perio1\historical_v9_canonical_periods.sqlite))

src\tests\test_task017_model_constraints.py:237: AssertionError
________________________ test_runner_empty_upgrade_repeated_upgrade_and_single_history_entries ________________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-260/test_runner_empty_upgrade_repe0')

    def test_runner_empty_upgrade_repeated_upgrade_and_single_history_entries(tmp_path):
        empty_engine = create_engine(f"sqlite:///{tmp_path / 'empty.sqlite'}")
        runner = MigrationRunner(empty_engine)
>       assert runner.upgrade() == runner.upgrade() == 21
E       assert 26 == 21
E        +  where 26 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x00000173CF45F7D0>.upgrade

src\tests\test_task017_model_constraints.py:313: AssertionError
_________________________ test_runner_recognizes_legacy_baseline_without_losing_business_row __________________________

db = Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-260\test_runner_recognizes_legacy_0\constraints.sqlite)

    def test_runner_recognizes_legacy_baseline_without_losing_business_row(db):
        with db.begin() as c:
            c.execute(text("CREATE TABLE legacy_business (id INTEGER PRIMARY KEY, payload TEXT NOT NULL)"))
            c.execute(text("INSERT INTO legacy_business VALUES (1, 'keep')"))
>       assert MigrationRunner(db).upgrade() == 21
E       assert 26 == 21
E        +  where 26 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x00000173CF92B9B0>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x00000173CF92B9B0> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-260\test_runner_recognizes_legacy_0\constraints.sqlite))

src\tests\test_task017_model_constraints.py:324: AssertionError
___________________ test_shared_bank_scope_migration_rebuilds_legacy_root_and_preserves_version_fk ____________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-260/test_shared_bank_scope_migrati0')

    def test_shared_bank_scope_migration_rebuilds_legacy_root_and_preserves_version_fk(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'legacy_template_scope.sqlite'}")
>       assert MigrationRunner(engine).upgrade() == 21
E       assert 26 == 21
E        +  where 26 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x00000173CF4194C0>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x00000173CF4194C0> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-260\test_shared_bank_scope_migrati0\legacy_template_scope.sqlite))

src\tests\test_template_catalog_repository.py:139: AssertionError
____________________ test_shared_bank_scope_migration_rolls_back_when_custom_trigger_restore_fails ____________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-260/test_shared_bank_scope_migrati1')

    def test_shared_bank_scope_migration_rolls_back_when_custom_trigger_restore_fails(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'legacy_template_scope_rollback.sqlite'}")
>       assert MigrationRunner(engine).upgrade() == 21
E       assert 26 == 21
E        +  where 26 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x00000173CF45D7C0>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x00000173CF45D7C0> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-260\test_shared_bank_scope_migrati1\legacy_template_scope_rollback.sqlite))

src\tests\test_template_catalog_repository.py:228: AssertionError
______________________ test_clean_lineage_runs_scope_rebuild_with_data_and_custom_schema_objects ______________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-260/test_clean_lineage_runs_scope_0')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x00000173CEF38F50>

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
>       assert runner.upgrade() == 21
E       assert 26 == 21
E        +  where 26 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x00000173D1B34890>.upgrade

src\tests\test_template_catalog_repository.py:1320: AssertionError
=============================================== short test summary info ===============================================
FAILED src/tests/test_canonical_share_history.py::test_migration_eleven_adds_empty_append_only_canonical_store - assert 26 == 22
FAILED src/tests/test_canonical_writer.py::test_supported_v8_database_receives_additive_migration_nine - assert 26 == 21
FAILED src/tests/test_canonical_writer.py::test_migration_nine_legacy_lineage_recovers_from_v9_marker - assert 27 == 22
FAILED src/tests/test_company_fiscal_calendar_ui.py::test_company_fiscal_calendar_ui_loads_and_explicitly_updates_saved_month - AssertionError: assert 26 == 21
FAILED src/tests/test_company_registration_ui.py::test_company_registration_ui_commit_persists_company_binding_and_fiscal_calendar - AssertionError: assert 26 == 21
FAILED src/tests/test_feed_profile_fx_ingestion.py::test_fx_v1_ingestion_uses_profile_conversion_and_audit_binding[FREE_MARKET-rate0-10] - TypeError: create_profile() got an unexpected keyword argument 'created_by'
FAILED src/tests/test_feed_profile_fx_ingestion.py::test_fx_v1_ingestion_uses_profile_conversion_and_audit_binding[EXCHANGE_CENTER-rate1-1] - TypeError: create_profile() got an unexpected keyword argument 'created_by'
FAILED src/tests/test_feed_profile_fx_ingestion.py::test_fx_profile_rejects_adapter_conversion_that_disagrees_with_approved_config - TypeError: create_profile() got an unexpected keyword argument 'created_by'
FAILED src/tests/test_feed_profile_market_ingestion.py::test_profile_ingestion_persists_all_approved_source_fields - TypeError: create_profile() got an unexpected keyword argument 'created_by'
FAILED src/tests/test_feed_profile_market_ingestion.py::test_profile_ticker_mismatch_never_redirects_company - TypeError: create_profile() got an unexpected keyword argument 'created_by'
FAILED src/tests/test_feed_profile_market_ingestion.py::test_historical_gap_backfill_is_accepted_after_newer_date_exists - TypeError: create_profile() got an unexpected keyword argument 'created_by'
FAILED src/tests/test_feed_profile_market_ingestion.py::test_existing_key_rejects_batch_without_persisting_other_rows - TypeError: create_profile() got an unexpected keyword argument 'created_by'
FAILED src/tests/test_historical_v9_recovery_lineage.py::test_historical_v9_metadata_lineage_continues_forward_without_losing_columns - assert 27 == 22
FAILED src/tests/test_historical_v9_recovery_lineage.py::test_clean_install_lineage_includes_company_template_catalog - assert 26 == 21
FAILED src/tests/test_historical_v9_recovery_lineage.py::test_clean_lineage_rejects_missing_intermediate_migration_before_applying - assert 26 == 21
FAILED src/tests/test_market_fx_adapters.py::test_market_allowlist_ignores_ohlc_and_final - AssertionError: assert not ['line 2: invalid Close, Volume, No, or Value']
FAILED src/tests/test_market_fx_atomic_ingestion.py::test_market_valid_multirow_batch_and_independent_value - AssertionError: assert ('FAILED', 0, 0) == ('COMPLETED', 2, 0)
FAILED src/tests/test_market_fx_atomic_ingestion.py::test_market_invalid_row_rejects_whole_batch - AssertionError: assert (2 == 2 and 2 == 1)
FAILED src/tests/test_market_fx_atomic_ingestion.py::test_market_ticker_codal_symbol_conflict_rejects_batch - AssertionError: assert 'ROW_1_TICKER_IDENTITY_CONFLICT' in 'duplicate_count=0; invalid_count=1; codes=ROW_1_INVALID...
FAILED src/tests/test_market_fx_atomic_ingestion.py::test_market_inbatch_identical_duplicate_and_existing_replay_are_unchanged - AssertionError: assert ('FAILED' == 'COMPLETED'
FAILED src/tests/test_market_fx_atomic_ingestion.py::test_market_existing_payload_conflict_rejects_batch - AssertionError: assert 'FAILED' == 'COMPLETED'
FAILED src/tests/test_market_fx_atomic_ingestion.py::test_market_commit_failure_rolls_back_pending_writes_and_audits_failed - src.ingestion.common.atomic.IngestionAuditError: unable to persist FAILED ingestion audit
FAILED src/tests/test_market_fx_atomic_ingestion.py::test_two_independent_sessions_observe_replay_and_conflict - AssertionError: assert 0 == 1
FAILED src/tests/test_migration_12_constraints.py::test_migration12_fails_closed_on_preexisting_duplicate_inputs[normalized_fact_id] - sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) UNIQUE constraint failed: derived_financial_fact_inputs.der...
FAILED src/tests/test_migration_12_constraints.py::test_migration12_fails_closed_on_preexisting_duplicate_inputs[derived_input_fact_id] - sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) UNIQUE constraint failed: derived_financial_fact_inputs.der...
FAILED src/tests/test_migration_12_constraints.py::test_migration12_is_idempotent_and_preserves_prior_rows_and_schema - assert 26 == 21
FAILED src/tests/test_migration_2_foreign_key_retrofit.py::test_clean_and_historical_v9_lineages_include_distinct_retrofit_versions - AssertionError: assert 'industry_catalog_seed_history' in ['canonical_approvals', 'canonical_company_fiscal_calenda...
FAILED src/tests/test_rehearse_sqlite_migration_candidate.py::test_clean_lineage_candidate_rehearsal_migrates_only_new_candidate - assert 26 == 19
FAILED src/tests/test_rehearse_sqlite_migration_candidate.py::test_historical_v9_v13_source_rehearses_forward_to_v20_on_candidate - assert 27 == 20
FAILED src/tests/test_rehearse_sqlite_migration_candidate.py::test_candidate_rehearsal_refuses_wrong_lineage_without_creating_candidate - assert 26 == 19
FAILED src/tests/test_rehearse_sqlite_migration_candidate.py::test_candidate_rehearsal_refuses_existing_destination - assert 26 == 19
FAILED src/tests/test_schema_integrity_parity.py::test_canonical_approval_database_defaults_match_metadata_and_both_migrations - assert 26 == 21
FAILED src/tests/test_schema_integrity_parity.py::test_jalali_guards_reject_invalid_direct_sql_insert_and_update[market_daily-clean] - assert 26 == 21
FAILED src/tests/test_schema_integrity_parity.py::test_jalali_guards_reject_invalid_direct_sql_insert_and_update[market_daily-historical_v9] - assert 27 == 22
FAILED src/tests/test_schema_integrity_parity.py::test_jalali_guards_reject_invalid_direct_sql_insert_and_update[fx_rates-clean] - assert 26 == 21
FAILED src/tests/test_schema_integrity_parity.py::test_jalali_guards_reject_invalid_direct_sql_insert_and_update[fx_rates-historical_v9] - assert 27 == 22
FAILED src/tests/test_share_history_ui.py::test_share_history_ui_commits_start_date_and_observation_for_reopened_sessions - AssertionError: assert 26 == 22
FAILED src/tests/test_stage1_database_integrity.py::test_clean_install_migrations_reach_version_twenty_one_without_forecast_tables - assert 26 == 21
FAILED src/tests/test_stage1_database_integrity.py::test_clean_v17_final_migration_preserves_source_sentinels - assert 26 == 21
FAILED src/tests/test_stage1_database_integrity.py::test_version_seven_upgrade_removes_only_legacy_forecast_tables_and_rows - assert 26 == 21
FAILED src/tests/test_stage1_database_integrity.py::test_legacy_v9_lineage_removes_forecast_tables_at_version_nineteen - assert 26 == 21
FAILED src/tests/test_stage1_rules.py::test_migration_runner_upgrades_empty_database_and_is_idempotent - assert 26 == 21
FAILED src/tests/test_task017_model_constraints.py::test_canonical_financial_period_jalali_guards_run_through_both_migration_lineages[clean] - assert 26 == 21
FAILED src/tests/test_task017_model_constraints.py::test_canonical_financial_period_jalali_guards_run_through_both_migration_lineages[historical_v9] - assert 27 == 22
FAILED src/tests/test_task017_model_constraints.py::test_runner_empty_upgrade_repeated_upgrade_and_single_history_entries - assert 26 == 21
FAILED src/tests/test_task017_model_constraints.py::test_runner_recognizes_legacy_baseline_without_losing_business_row - assert 26 == 21
FAILED src/tests/test_template_catalog_repository.py::test_shared_bank_scope_migration_rebuilds_legacy_root_and_preserves_version_fk - assert 26 == 21
FAILED src/tests/test_template_catalog_repository.py::test_shared_bank_scope_migration_rolls_back_when_custom_trigger_restore_fails - assert 26 == 21
FAILED src/tests/test_template_catalog_repository.py::test_clean_lineage_runs_scope_rebuild_with_data_and_custom_schema_objects - assert 26 == 21
ERROR src/tests/test_canonical_writer.py::test_synthetic_xlsx_runs_reader_match_admission_writer_and_readback - assert 26 == 21
ERROR src/tests/test_canonical_writer.py::test_migration_ten_is_repeatable_and_preserves_supported_legacy_rows - assert 26 == 21
ERROR src/tests/test_canonical_writer.py::test_migration_ten_adds_jalali_keys_scope_and_source_token_and_is_idempotent - assert 26 == 21
ERROR src/tests/test_canonical_writer.py::test_migration_nine_enforces_unique_company_symbols_but_allows_missing_codal_symbol - assert 26 == 21
ERROR src/tests/test_canonical_writer.py::test_shared_bank_template_root_is_industry_scoped_and_unique_per_report_type - assert 26 == 21
ERROR src/tests/test_canonical_writer.py::test_shared_bank_template_approval_trigger_uses_industry_scope - assert 26 == 21
ERROR src/tests/test_canonical_writer.py::test_same_shared_bank_template_version_resolves_for_two_banks - assert 26 == 21
ERROR src/tests/test_canonical_writer.py::test_writer_keeps_company_identity_while_reusing_one_bank_template_version - assert 26 == 21
ERROR src/tests/test_canonical_writer.py::test_writer_persists_jalali_ytd_integer_fact_and_exact_provenance - assert 26 == 21
ERROR src/tests/test_canonical_writer.py::test_writer_rejects_impossible_jalali_date_without_partial_rows - assert 26 == 21
ERROR src/tests/test_canonical_writer.py::test_monthly_activity_ytd_is_not_subject_to_periodic_quarter_alignment - assert 26 == 21
ERROR src/tests/test_canonical_writer.py::test_monthly_activity_ytd_rejects_start_outside_company_fiscal_month - assert 26 == 21
ERROR src/tests/test_canonical_writer.py::test_monthly_activity_ytd_rejects_period_crossing_company_fiscal_year - assert 26 == 21
ERROR src/tests/test_canonical_writer.py::test_monthly_activity_ytd_fails_closed_without_company_fiscal_calendar - assert 26 == 21
ERROR src/tests/test_canonical_writer.py::test_periodic_financial_ytd_still_requires_three_six_nine_or_twelve_months - assert 26 == 21
ERROR src/tests/test_canonical_writer.py::test_writer_rejects_standalone_duration_for_bank_periodic_report - assert 26 == 21
ERROR src/tests/test_canonical_writer.py::test_writer_accepts_explicit_non_calendar_fiscal_start_and_ytd_period - assert 26 == 21
ERROR src/tests/test_canonical_writer.py::test_writer_persists_only_approved_blank_zero_fallback_as_fallback - assert 26 == 21
ERROR src/tests/test_canonical_writer.py::test_identical_version_replay_is_duplicate_and_changed_payload_conflicts - assert 26 == 21
ERROR src/tests/test_canonical_writer.py::test_correction_appends_a_report_version_and_pit_uses_publication_time - assert 26 == 21
ERROR src/tests/test_canonical_writer.py::test_pit_quality_order_prefers_audited_initial_over_later_unaudited_restatement - assert 26 == 21
ERROR src/tests/test_canonical_writer.py::test_canonical_query_fails_closed_on_unresolved_version_tie - assert 26 == 21
ERROR src/tests/test_canonical_writer.py::test_generate_forecast_runs_real_canonical_query_adapter_and_service - assert 26 == 21
ERROR src/tests/test_canonical_writer.py::test_canonical_read_query_supports_explicit_report_type_filter - assert 26 == 21
ERROR src/tests/test_canonical_writer.py::test_stage5_loader_requires_approved_company_calendar_and_metric_bindings - assert 26 == 21
ERROR src/tests/test_canonical_writer.py::test_invalid_fact_rolls_back_entire_report_version_batch - assert 26 == 21
ERROR src/tests/test_canonical_writer.py::test_database_fact_identity_and_value_state_constraints_reject_null_dimension_bypass - assert 26 == 21
ERROR src/tests/test_canonical_writer.py::test_writer_scales_only_monetary_metrics_and_records_policy - assert 26 == 21
ERROR src/tests/test_canonical_writer.py::test_writer_rejects_unknown_metric_value_type_and_scaled_int64_overflow - assert 26 == 21
ERROR src/tests/test_canonical_writer.py::test_database_rejects_conversion_policy_inconsistent_with_metric_type - assert 26 == 21
ERROR src/tests/test_canonical_writer.py::test_writer_rounds_after_million_rial_scaling_with_half_up - assert 26 == 21
ERROR src/tests/test_migration_12_constraints.py::test_migration12_partial_indexes_enforce_both_source_branches[normalized_fact_id-derived_input_fact_id] - assert 26 == 21
ERROR src/tests/test_migration_12_constraints.py::test_migration12_partial_indexes_enforce_both_source_branches[derived_input_fact_id-normalized_fact_id] - assert 26 == 21
ERROR src/tests/test_migration_12_constraints.py::test_migration12_accepts_real_jalali_dates[1404-1-31] - assert 26 == 21
ERROR src/tests/test_migration_12_constraints.py::test_migration12_accepts_real_jalali_dates[1404-6-31] - assert 26 == 21
ERROR src/tests/test_migration_12_constraints.py::test_migration12_accepts_real_jalali_dates[1404-7-30] - assert 26 == 21
ERROR src/tests/test_migration_12_constraints.py::test_migration12_accepts_real_jalali_dates[1404-11-30] - assert 26 == 21
ERROR src/tests/test_migration_12_constraints.py::test_migration12_accepts_real_jalali_dates[1403-12-30] - assert 26 == 21
ERROR src/tests/test_migration_12_constraints.py::test_migration12_accepts_real_jalali_dates[1404-12-29] - assert 26 == 21
ERROR src/tests/test_migration_12_constraints.py::test_migration12_accepts_real_jalali_dates[1405-12-29] - assert 26 == 21
ERROR src/tests/test_migration_12_constraints.py::test_migration12_accepts_real_jalali_dates[1406-12-29] - assert 26 == 21
ERROR src/tests/test_migration_12_constraints.py::test_migration12_accepts_real_jalali_dates[1407-12-29] - assert 26 == 21
ERROR src/tests/test_migration_12_constraints.py::test_migration12_accepts_real_jalali_dates[9377-12-30] - assert 26 == 21
ERROR src/tests/test_migration_12_constraints.py::test_direct_sql_rejects_invalid_market_date[1404-7-31] - assert 26 == 21
ERROR src/tests/test_migration_12_constraints.py::test_direct_sql_rejects_invalid_market_date[1404-11-31] - assert 26 == 21
ERROR src/tests/test_migration_12_constraints.py::test_direct_sql_rejects_invalid_market_date[1405-12-30] - assert 26 == 21
ERROR src/tests/test_migration_12_constraints.py::test_direct_sql_rejects_invalid_market_date[0-1-1] - assert 26 == 21
ERROR src/tests/test_migration_12_constraints.py::test_direct_sql_rejects_invalid_market_date[9378-1-1] - assert 26 == 21
ERROR src/tests/test_migration_12_constraints.py::test_direct_sql_rejects_invalid_market_date[1404-0-1] - assert 26 == 21
ERROR src/tests/test_migration_12_constraints.py::test_direct_sql_rejects_invalid_market_date[1404-13-1] - assert 26 == 21
ERROR src/tests/test_migration_12_constraints.py::test_direct_sql_rejects_invalid_market_date[1404-1-0] - assert 26 == 21
ERROR src/tests/test_migration_12_constraints.py::test_direct_sql_rejects_invalid_market_date[1404-1-32] - assert 26 == 21
ERROR src/tests/test_migration_12_constraints.py::test_jdatetime_leap_year_rule_matches_sqlite_for_entire_supported_range - assert 26 == 21
ERROR src/tests/test_migration_12_constraints.py::test_direct_sql_insert_and_update_guards_cover_each_jalali_table[market_daily-INSERT INTO market_daily(company_id,jalali_year,jalali_month,jalali_day) VALUES (501,1404,1,1)-UPDATE market_daily SET jalali_month=7,jalali_day=31 WHERE company_id=501] - assert 26 == 21
ERROR src/tests/test_migration_12_constraints.py::test_direct_sql_insert_and_update_guards_cover_each_jalali_table[fx_rates-INSERT INTO fx_rates(jalali_year,jalali_month,jalali_day,currency_from,currency_to,rate,rate_type) VALUES (1404,1,1,'USD','IRR',1,'FREE_MARKET')-UPDATE fx_rates SET jalali_month=7,jalali_day=31 WHERE fx_rate_id=1] - assert 26 == 21
ERROR src/tests/test_migration_12_constraints.py::test_direct_sql_insert_and_update_guards_cover_each_jalali_table[canonical_financial_periods-INSERT INTO canonical_financial_periods(company_id,temporal_type,start_year,start_month,start_day,end_year,end_month,end_day,months_length) VALUES (502,'INSTANT',1404,1,1,1404,1,1,0)-UPDATE canonical_financial_periods SET start_month=7,start_day=31,end_month=7,end_day=31 WHERE period_id=1] - assert 26 == 21
ERROR src/tests/test_migration_12_constraints.py::test_direct_sql_insert_and_update_guards_cover_each_jalali_table[canonical_share_observations-INSERT INTO canonical_share_observations(company_id,shares_outstanding,effective_jalali_year,effective_jalali_month,effective_jalali_day) VALUES (503,10,1404,1,1)-UPDATE canonical_share_observations SET effective_jalali_month=7,effective_jalali_day=31 WHERE share_observation_id=1] - assert 26 == 21
ERROR src/tests/test_migration_12_constraints.py::test_direct_sql_insert_and_update_guards_cover_each_jalali_table[company_software_lifecycle-INSERT INTO company_software_lifecycle(company_id,software_use_start_jalali_year,software_use_start_jalali_month,software_use_start_jalali_day) VALUES (504,1404,1,1)-UPDATE company_software_lifecycle SET software_use_start_jalali_month=7,software_use_start_jalali_day=31 WHERE company_id=504] - assert 26 == 21
ERROR src/tests/test_migration_12_constraints.py::test_migration12_period_order_trigger_rejects_reversed_dates - assert 26 == 21
ERROR src/tests/test_schema_integrity_parity.py::test_f02_null_variants_are_rejected_on_full_supported_schemas[clean-instant-months] - assert 26 == 21
ERROR src/tests/test_schema_integrity_parity.py::test_f02_null_variants_are_rejected_on_full_supported_schemas[clean-duration-basis] - assert 26 == 21
ERROR src/tests/test_schema_integrity_parity.py::test_f02_null_variants_are_rejected_on_full_supported_schemas[clean-zero-fallback-value] - assert 26 == 21
ERROR src/tests/test_schema_integrity_parity.py::test_f02_null_variants_are_rejected_on_full_supported_schemas[clean-industry-code] - assert 26 == 21
ERROR src/tests/test_schema_integrity_parity.py::test_f02_null_variants_are_rejected_on_full_supported_schemas[clean-approved-actor] - assert 26 == 21
ERROR src/tests/test_schema_integrity_parity.py::test_f02_null_variants_are_rejected_on_full_supported_schemas[clean-retired-actor] - assert 26 == 21
ERROR src/tests/test_schema_integrity_parity.py::test_f02_null_variants_are_rejected_on_full_supported_schemas[historical_v9-instant-months] - assert 27 == 22
ERROR src/tests/test_schema_integrity_parity.py::test_f02_null_variants_are_rejected_on_full_supported_schemas[historical_v9-duration-basis] - assert 27 == 22
ERROR src/tests/test_schema_integrity_parity.py::test_f02_null_variants_are_rejected_on_full_supported_schemas[historical_v9-zero-fallback-value] - assert 27 == 22
ERROR src/tests/test_schema_integrity_parity.py::test_f02_null_variants_are_rejected_on_full_supported_schemas[historical_v9-industry-code] - assert 27 == 22
ERROR src/tests/test_schema_integrity_parity.py::test_f02_null_variants_are_rejected_on_full_supported_schemas[historical_v9-approved-actor] - assert 27 == 22
ERROR src/tests/test_schema_integrity_parity.py::test_f02_null_variants_are_rejected_on_full_supported_schemas[historical_v9-retired-actor] - assert 27 == 22
ERROR src/tests/test_schema_integrity_parity.py::test_f02_valid_controls_are_accepted_on_full_supported_schemas[clean-instant-control] - assert 26 == 21
ERROR src/tests/test_schema_integrity_parity.py::test_f02_valid_controls_are_accepted_on_full_supported_schemas[clean-duration-control] - assert 26 == 21
ERROR src/tests/test_schema_integrity_parity.py::test_f02_valid_controls_are_accepted_on_full_supported_schemas[clean-zero-fallback-control] - assert 26 == 21
ERROR src/tests/test_schema_integrity_parity.py::test_f02_valid_controls_are_accepted_on_full_supported_schemas[clean-industry-control] - assert 26 == 21
ERROR src/tests/test_schema_integrity_parity.py::test_f02_valid_controls_are_accepted_on_full_supported_schemas[clean-approved-control] - assert 26 == 21
ERROR src/tests/test_schema_integrity_parity.py::test_f02_valid_controls_are_accepted_on_full_supported_schemas[clean-retired-control] - assert 26 == 21
ERROR src/tests/test_schema_integrity_parity.py::test_f02_valid_controls_are_accepted_on_full_supported_schemas[historical_v9-instant-control] - assert 27 == 22
ERROR src/tests/test_schema_integrity_parity.py::test_f02_valid_controls_are_accepted_on_full_supported_schemas[historical_v9-duration-control] - assert 27 == 22
ERROR src/tests/test_schema_integrity_parity.py::test_f02_valid_controls_are_accepted_on_full_supported_schemas[historical_v9-zero-fallback-control] - assert 27 == 22
ERROR src/tests/test_schema_integrity_parity.py::test_f02_valid_controls_are_accepted_on_full_supported_schemas[historical_v9-industry-control] - assert 27 == 22
ERROR src/tests/test_schema_integrity_parity.py::test_f02_valid_controls_are_accepted_on_full_supported_schemas[historical_v9-approved-control] - assert 27 == 22
ERROR src/tests/test_schema_integrity_parity.py::test_f02_valid_controls_are_accepted_on_full_supported_schemas[historical_v9-retired-control] - assert 27 == 22
ERROR src/tests/test_template_catalog_repository.py::test_historical_v9_lineage_enforces_span_mutation_guards - assert 27 == 22
ERROR src/tests/test_template_catalog_repository.py::test_historical_v9_direct_sql_cross_node_span_guards_are_behavioral - assert 27 == 22
ERROR src/tests/test_template_catalog_repository.py::test_historical_v9_approved_definition_round_trip_preserves_partition_binding - assert 27 == 22
ERROR src/tests/test_template_catalog_repository.py::test_historical_v9_combined_slot_identity_mutation_is_rejected_with_inherited_span - assert 27 == 22
49 failed, 2632 passed, 87 errors in 99.00s (0:01:39)