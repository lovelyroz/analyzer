(analyzer) PS D:\winprojects\analyzer> .venv\Scripts\python.exe -m pytest -q src\tests\test_company_csv_import.py src\tests\test_canonical_share_history.py src\tests\test_company_registration_ui.py src\tests\test_migration_12_constraints.py src\tests\test_stage1_database_integrity.py src\tests\test_migration_2_foreign_key_retrofit.py src\tests\test_schema_integrity_parity.py
FFFFFFFFFFF.............F.............F..................................................................F.F.F.. [ 76%]
..........EEEEEE............EEEEEE.                                                                              [100%]
======================================================= ERRORS ========================================================
____ ERROR at setup of test_f02_null_variants_are_rejected_on_full_supported_schemas[historical_v9-instant-months] ____

request = <SubRequest 'f02_lineage_engine' for <Function test_f02_null_variants_are_rejected_on_full_supported_schemas[historical_v9-instant-months]>>
tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-275/test_f02_null_variants_are_rej12')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001DC9DEB5880>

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

engine = Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-275\test_f02_null_variants_are_rej12\f02_historical_v9.sqlite)
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001DC9DEB5880>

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
>       assert MigrationRunner(engine).upgrade() == 27
E       assert 28 == 27
E        +  where 28 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001DC9DDD63C0>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001DC9DDD63C0> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-275\test_f02_null_variants_are_rej12\f02_historical_v9.sqlite))

src\tests\test_schema_integrity_parity.py:297: AssertionError
____ ERROR at setup of test_f02_null_variants_are_rejected_on_full_supported_schemas[historical_v9-duration-basis] ____

request = <SubRequest 'f02_lineage_engine' for <Function test_f02_null_variants_are_rejected_on_full_supported_schemas[historical_v9-duration-basis]>>
tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-275/test_f02_null_variants_are_rej13')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001DC9DFDE7B0>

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

engine = Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-275\test_f02_null_variants_are_rej13\f02_historical_v9.sqlite)
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001DC9DFDE7B0>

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
>       assert MigrationRunner(engine).upgrade() == 27
E       assert 28 == 27
E        +  where 28 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001DC9DF76990>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001DC9DF76990> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-275\test_f02_null_variants_are_rej13\f02_historical_v9.sqlite))

src\tests\test_schema_integrity_parity.py:297: AssertionError
_ ERROR at setup of test_f02_null_variants_are_rejected_on_full_supported_schemas[historical_v9-zero-fallback-value] __

request = <SubRequest 'f02_lineage_engine' for <Function test_f02_null_variants_are_rejected_on_full_supported_schemas[historical_v9-zero-fallback-value]>>
tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-275/test_f02_null_variants_are_rej14')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001DC9DF76510>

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

engine = Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-275\test_f02_null_variants_are_rej14\f02_historical_v9.sqlite)
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001DC9DF76510>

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
>       assert MigrationRunner(engine).upgrade() == 27
E       assert 28 == 27
E        +  where 28 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001DC9E0646B0>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001DC9E0646B0> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-275\test_f02_null_variants_are_rej14\f02_historical_v9.sqlite))

src\tests\test_schema_integrity_parity.py:297: AssertionError
____ ERROR at setup of test_f02_null_variants_are_rejected_on_full_supported_schemas[historical_v9-industry-code] _____

request = <SubRequest 'f02_lineage_engine' for <Function test_f02_null_variants_are_rejected_on_full_supported_schemas[historical_v9-industry-code]>>
tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-275/test_f02_null_variants_are_rej15')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001DC9DF74F20>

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

engine = Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-275\test_f02_null_variants_are_rej15\f02_historical_v9.sqlite)
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001DC9DF74F20>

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
>       assert MigrationRunner(engine).upgrade() == 27
E       assert 28 == 27
E        +  where 28 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001DC9DEF4920>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001DC9DEF4920> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-275\test_f02_null_variants_are_rej15\f02_historical_v9.sqlite))

src\tests\test_schema_integrity_parity.py:297: AssertionError
____ ERROR at setup of test_f02_null_variants_are_rejected_on_full_supported_schemas[historical_v9-approved-actor] ____

request = <SubRequest 'f02_lineage_engine' for <Function test_f02_null_variants_are_rejected_on_full_supported_schemas[historical_v9-approved-actor]>>
tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-275/test_f02_null_variants_are_rej16')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001DC9DFDC290>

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

engine = Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-275\test_f02_null_variants_are_rej16\f02_historical_v9.sqlite)
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001DC9DFDC290>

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
>       assert MigrationRunner(engine).upgrade() == 27
E       assert 28 == 27
E        +  where 28 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001DC9DDD4770>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001DC9DDD4770> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-275\test_f02_null_variants_are_rej16\f02_historical_v9.sqlite))

src\tests\test_schema_integrity_parity.py:297: AssertionError
____ ERROR at setup of test_f02_null_variants_are_rejected_on_full_supported_schemas[historical_v9-retired-actor] _____

request = <SubRequest 'f02_lineage_engine' for <Function test_f02_null_variants_are_rejected_on_full_supported_schemas[historical_v9-retired-actor]>>
tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-275/test_f02_null_variants_are_rej17')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001DC9DD848C0>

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

engine = Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-275\test_f02_null_variants_are_rej17\f02_historical_v9.sqlite)
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001DC9DD848C0>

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
>       assert MigrationRunner(engine).upgrade() == 27
E       assert 28 == 27
E        +  where 28 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001DC9DD84680>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001DC9DD84680> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-275\test_f02_null_variants_are_rej17\f02_historical_v9.sqlite))

src\tests\test_schema_integrity_parity.py:297: AssertionError
___ ERROR at setup of test_f02_valid_controls_are_accepted_on_full_supported_schemas[historical_v9-instant-control] ___

request = <SubRequest 'f02_lineage_engine' for <Function test_f02_valid_controls_are_accepted_on_full_supported_schemas[historical_v9-instant-control]>>
tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-275/test_f02_valid_controls_are_ac12')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001DC9DDE3110>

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

engine = Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-275\test_f02_valid_controls_are_ac12\f02_historical_v9.sqlite)
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001DC9DDE3110>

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
>       assert MigrationRunner(engine).upgrade() == 27
E       assert 28 == 27
E        +  where 28 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001DC9DFDE600>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001DC9DFDE600> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-275\test_f02_valid_controls_are_ac12\f02_historical_v9.sqlite))

src\tests\test_schema_integrity_parity.py:297: AssertionError
__ ERROR at setup of test_f02_valid_controls_are_accepted_on_full_supported_schemas[historical_v9-duration-control] ___

request = <SubRequest 'f02_lineage_engine' for <Function test_f02_valid_controls_are_accepted_on_full_supported_schemas[historical_v9-duration-control]>>
tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-275/test_f02_valid_controls_are_ac13')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001DC9DD84AA0>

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

engine = Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-275\test_f02_valid_controls_are_ac13\f02_historical_v9.sqlite)
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001DC9DD84AA0>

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
>       assert MigrationRunner(engine).upgrade() == 27
E       assert 28 == 27
E        +  where 28 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001DC9DD85640>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001DC9DD85640> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-275\test_f02_valid_controls_are_ac13\f02_historical_v9.sqlite))

src\tests\test_schema_integrity_parity.py:297: AssertionError
_ ERROR at setup of test_f02_valid_controls_are_accepted_on_full_supported_schemas[historical_v9-zero-fallback-control] _

request = <SubRequest 'f02_lineage_engine' for <Function test_f02_valid_controls_are_accepted_on_full_supported_schemas[historical_v9-zero-fallback-control]>>
tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-275/test_f02_valid_controls_are_ac14')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001DC9E05A3C0>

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

engine = Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-275\test_f02_valid_controls_are_ac14\f02_historical_v9.sqlite)
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001DC9E05A3C0>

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
>       assert MigrationRunner(engine).upgrade() == 27
E       assert 28 == 27
E        +  where 28 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001DC9E05A510>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001DC9E05A510> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-275\test_f02_valid_controls_are_ac14\f02_historical_v9.sqlite))

src\tests\test_schema_integrity_parity.py:297: AssertionError
__ ERROR at setup of test_f02_valid_controls_are_accepted_on_full_supported_schemas[historical_v9-industry-control] ___

request = <SubRequest 'f02_lineage_engine' for <Function test_f02_valid_controls_are_accepted_on_full_supported_schemas[historical_v9-industry-control]>>
tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-275/test_f02_valid_controls_are_ac15')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001DC9E07DF10>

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

engine = Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-275\test_f02_valid_controls_are_ac15\f02_historical_v9.sqlite)
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001DC9E07DF10>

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
>       assert MigrationRunner(engine).upgrade() == 27
E       assert 28 == 27
E        +  where 28 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001DC9B7AB020>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001DC9B7AB020> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-275\test_f02_valid_controls_are_ac15\f02_historical_v9.sqlite))

src\tests\test_schema_integrity_parity.py:297: AssertionError
__ ERROR at setup of test_f02_valid_controls_are_accepted_on_full_supported_schemas[historical_v9-approved-control] ___

request = <SubRequest 'f02_lineage_engine' for <Function test_f02_valid_controls_are_accepted_on_full_supported_schemas[historical_v9-approved-control]>>
tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-275/test_f02_valid_controls_are_ac16')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001DC9DD871A0>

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

engine = Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-275\test_f02_valid_controls_are_ac16\f02_historical_v9.sqlite)
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001DC9DD871A0>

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
>       assert MigrationRunner(engine).upgrade() == 27
E       assert 28 == 27
E        +  where 28 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001DC9CBACAD0>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001DC9CBACAD0> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-275\test_f02_valid_controls_are_ac16\f02_historical_v9.sqlite))

src\tests\test_schema_integrity_parity.py:297: AssertionError
___ ERROR at setup of test_f02_valid_controls_are_accepted_on_full_supported_schemas[historical_v9-retired-control] ___

request = <SubRequest 'f02_lineage_engine' for <Function test_f02_valid_controls_are_accepted_on_full_supported_schemas[historical_v9-retired-control]>>
tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-275/test_f02_valid_controls_are_ac17')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001DC9DDE19D0>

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

engine = Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-275\test_f02_valid_controls_are_ac17\f02_historical_v9.sqlite)
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001DC9DDE19D0>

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
>       assert MigrationRunner(engine).upgrade() == 27
E       assert 28 == 27
E        +  where 28 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001DC9DEAD610>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001DC9DEAD610> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-275\test_f02_valid_controls_are_ac17\f02_historical_v9.sqlite))

src\tests\test_schema_integrity_parity.py:297: AssertionError
====================================================== FAILURES =======================================================
____________________________ test_company_csv_requires_exact_current_registration_contract ____________________________

    def test_company_csv_requires_exact_current_registration_contract():
>       engine, factory = _setup()
                          ^^^^^^^^

src\tests\test_company_csv_import.py:36:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    def _setup():
        engine = create_engine("sqlite:///:memory:")
>       assert MigrationRunner(engine).upgrade() == 26
E       assert 27 == 26
E        +  where 27 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001DC98F66930>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001DC98F66930> = MigrationRunner(Engine(sqlite:///:memory:))

src\tests\test_company_csv_import.py:20: AssertionError
________________________ test_company_csv_preview_rejects_duplicate_and_unknown_industry_rows _________________________

    def test_company_csv_preview_rejects_duplicate_and_unknown_industry_rows():
>       engine, factory = _setup()
                          ^^^^^^^^

src\tests\test_company_csv_import.py:47:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    def _setup():
        engine = create_engine("sqlite:///:memory:")
>       assert MigrationRunner(engine).upgrade() == 26
E       assert 27 == 26
E        +  where 27 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001DC9BBD0E90>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001DC9BBD0E90> = MigrationRunner(Engine(sqlite:///:memory:))

src\tests\test_company_csv_import.py:20: AssertionError
__________________________ test_company_csv_batch_registers_all_canonical_onboarding_records __________________________

    def test_company_csv_batch_registers_all_canonical_onboarding_records():
>       engine, factory = _setup()
                          ^^^^^^^^

src\tests\test_company_csv_import.py:59:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    def _setup():
        engine = create_engine("sqlite:///:memory:")
>       assert MigrationRunner(engine).upgrade() == 26
E       assert 27 == 26
E        +  where 27 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001DC9CBD9910>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001DC9CBD9910> = MigrationRunner(Engine(sqlite:///:memory:))

src\tests\test_company_csv_import.py:20: AssertionError
____________________ test_company_csv_preview_rejects_existing_company_conflicts_without_overwrite ____________________

    def test_company_csv_preview_rejects_existing_company_conflicts_without_overwrite():
>       engine, factory = _setup()
                          ^^^^^^^^

src\tests\test_company_csv_import.py:80:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    def _setup():
        engine = create_engine("sqlite:///:memory:")
>       assert MigrationRunner(engine).upgrade() == 26
E       assert 27 == 26
E        +  where 27 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001DC9CBAEEA0>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001DC9CBAEEA0> = MigrationRunner(Engine(sqlite:///:memory:))

src\tests\test_company_csv_import.py:20: AssertionError
________________________ test_company_csv_batch_rolls_back_every_row_when_a_registration_fails ________________________

monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001DC9BA573B0>

    def test_company_csv_batch_rolls_back_every_row_when_a_registration_fails(monkeypatch):
        from src.companies import csv_import

>       engine, factory = _setup()
                          ^^^^^^^^

src\tests\test_company_csv_import.py:97:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    def _setup():
        engine = create_engine("sqlite:///:memory:")
>       assert MigrationRunner(engine).upgrade() == 26
E       assert 27 == 26
E        +  where 27 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001DC9CC17110>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001DC9CC17110> = MigrationRunner(Engine(sqlite:///:memory:))

src\tests\test_company_csv_import.py:20: AssertionError
_____________________________ test_company_csv_rejects_unverified_and_placeholder_values ______________________________

    def test_company_csv_rejects_unverified_and_placeholder_values():
>       engine, factory = _setup()
                          ^^^^^^^^

src\tests\test_company_csv_import.py:129:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    def _setup():
        engine = create_engine("sqlite:///:memory:")
>       assert MigrationRunner(engine).upgrade() == 26
E       assert 27 == 26
E        +  where 27 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001DC9CBAE2D0>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001DC9CBAE2D0> = MigrationRunner(Engine(sqlite:///:memory:))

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
>       assert MigrationRunner(engine).upgrade() == 26
E       assert 27 == 26
E        +  where 27 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001DC9CBD54C0>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001DC9CBD54C0> = MigrationRunner(Engine(sqlite:///:memory:))

src\tests\test_company_csv_import.py:20: AssertionError
_____________________________ test_company_csv_rejects_header_only_file_and_extra_columns _____________________________

    def test_company_csv_rejects_header_only_file_and_extra_columns():
>       engine, factory = _setup()
                          ^^^^^^^^

src\tests\test_company_csv_import.py:168:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    def _setup():
        engine = create_engine("sqlite:///:memory:")
>       assert MigrationRunner(engine).upgrade() == 26
E       assert 27 == 26
E        +  where 27 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001DC9CC172F0>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001DC9CC172F0> = MigrationRunner(Engine(sqlite:///:memory:))

src\tests\test_company_csv_import.py:20: AssertionError
_________________________ test_company_csv_detects_case_insensitive_existing_ticker_conflict __________________________

    def test_company_csv_detects_case_insensitive_existing_ticker_conflict():
>       engine, factory = _setup()
                          ^^^^^^^^

src\tests\test_company_csv_import.py:184:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    def _setup():
        engine = create_engine("sqlite:///:memory:")
>       assert MigrationRunner(engine).upgrade() == 26
E       assert 27 == 26
E        +  where 27 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001DC9CC50DD0>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001DC9CC50DD0> = MigrationRunner(Engine(sqlite:///:memory:))

src\tests\test_company_csv_import.py:20: AssertionError
__________________________ test_company_csv_rejects_placeholder_even_in_optional_national_id __________________________

    def test_company_csv_rejects_placeholder_even_in_optional_national_id():
>       engine, factory = _setup()
                          ^^^^^^^^

src\tests\test_company_csv_import.py:199:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    def _setup():
        engine = create_engine("sqlite:///:memory:")
>       assert MigrationRunner(engine).upgrade() == 26
E       assert 27 == 26
E        +  where 27 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001DC9CC51190>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001DC9CC51190> = MigrationRunner(Engine(sqlite:///:memory:))

src\tests\test_company_csv_import.py:20: AssertionError
________________________ test_company_csv_accepts_historical_share_date_before_analyzer_start _________________________

    def test_company_csv_accepts_historical_share_date_before_analyzer_start():
>       engine, factory = _setup()
                          ^^^^^^^^

src\tests\test_company_csv_import.py:212:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    def _setup():
        engine = create_engine("sqlite:///:memory:")
>       assert MigrationRunner(engine).upgrade() == 26
E       assert 27 == 26
E        +  where 27 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001DC9CBDA1B0>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001DC9CBDA1B0> = MigrationRunner(Engine(sqlite:///:memory:))

src\tests\test_company_csv_import.py:20: AssertionError
____________________________ test_migration_eleven_adds_empty_append_only_canonical_store _____________________________

    def test_migration_eleven_adds_empty_append_only_canonical_store():
        engine = create_engine("sqlite:///:memory:")
        # Migration 11 creates the canonical share store; upgrade() continues to
        # the current clean-install schema head, which includes migrations 12–21.
>       assert MigrationRunner(engine).upgrade() == 26
E       assert 27 == 26
E        +  where 27 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001DC9DE06C30>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001DC9DE06C30> = MigrationRunner(Engine(sqlite:///:memory:))

src\tests\test_canonical_share_history.py:256: AssertionError
__________________ test_company_registration_ui_commit_persists_company_binding_and_fiscal_calendar ___________________

monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001DC9CBD88C0>

    def test_company_registration_ui_commit_persists_company_binding_and_fiscal_calendar(monkeypatch):
        from sqlalchemy import create_engine, select
        from sqlalchemy.orm import Session, sessionmaker

        from src.migrations.runner import MigrationRunner
        from src.models.canonical import CanonicalCompanyFiscalCalendar, CanonicalIdentityBinding
        from src.models.entity import Company, Industry

        engine = create_engine("sqlite:///:memory:")
>       assert MigrationRunner(engine).upgrade() == 26
E       AssertionError: assert 27 == 26
E        +  where 27 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001DC9CBD8DA0>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001DC9CBD8DA0> = <class 'src.migrations.runner.MigrationRunner'>(Engine(sqlite:///:memory:))

src\tests\test_company_registration_ui.py:39: AssertionError
____________________ test_canonical_approval_database_defaults_match_metadata_and_both_migrations _____________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-275/test_canonical_approval_databa0')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001DC9DE7CF50>

    def test_canonical_approval_database_defaults_match_metadata_and_both_migrations(
        tmp_path, monkeypatch
    ):
        metadata_engine = create_engine(f"sqlite:///{tmp_path / 'metadata.sqlite'}")
        CanonicalApproval.__table__.create(metadata_engine)
        clean_engine = create_engine(f"sqlite:///{tmp_path / 'clean.sqlite'}")
        assert MigrationRunner(clean_engine).upgrade() == 27
        historical_engine = create_engine(f"sqlite:///{tmp_path / 'historical.sqlite'}")
>       _upgrade_historical_v9_for_f02(historical_engine, monkeypatch)

src\tests\test_schema_integrity_parity.py:145:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

engine = Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-275\test_canonical_approval_databa0\historical.sqlite)
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001DC9DE7CF50>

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
>       assert MigrationRunner(engine).upgrade() == 27
E       assert 28 == 27
E        +  where 28 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001DC9DE7E360>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001DC9DE7E360> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-275\test_canonical_approval_databa0\historical.sqlite))

src\tests\test_schema_integrity_parity.py:297: AssertionError
_____________ test_jalali_guards_reject_invalid_direct_sql_insert_and_update[market_daily-historical_v9] ______________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-275/test_jalali_guards_reject_inva1')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001DC9DF29820>, lineage = 'historical_v9'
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

engine = Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-275\test_jalali_guards_reject_inva1\historical_v9_market_daily.sqlite)
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001DC9DF29820>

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
>       assert MigrationRunner(engine).upgrade() == 27
E       assert 28 == 27
E        +  where 28 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001DC9DF2A210>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001DC9DF2A210> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-275\test_jalali_guards_reject_inva1\historical_v9_market_daily.sqlite))

src\tests\test_schema_integrity_parity.py:198: AssertionError
_______________ test_jalali_guards_reject_invalid_direct_sql_insert_and_update[fx_rates-historical_v9] ________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-275/test_jalali_guards_reject_inva3')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001DC9DD62240>, lineage = 'historical_v9'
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

engine = Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-275\test_jalali_guards_reject_inva3\historical_v9_fx_rates.sqlite)
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001DC9DD62240>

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
>       assert MigrationRunner(engine).upgrade() == 27
E       assert 28 == 27
E        +  where 28 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x000001DC9CBD98B0>.upgrade
E        +      where <src.migrations.runner.MigrationRunner object at 0x000001DC9CBD98B0> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-275\test_jalali_guards_reject_inva3\historical_v9_fx_rates.sqlite))

src\tests\test_schema_integrity_parity.py:198: AssertionError
=============================================== short test summary info ===============================================
FAILED src/tests/test_company_csv_import.py::test_company_csv_requires_exact_current_registration_contract - assert 27 == 26
FAILED src/tests/test_company_csv_import.py::test_company_csv_preview_rejects_duplicate_and_unknown_industry_rows - assert 27 == 26
FAILED src/tests/test_company_csv_import.py::test_company_csv_batch_registers_all_canonical_onboarding_records - assert 27 == 26
FAILED src/tests/test_company_csv_import.py::test_company_csv_preview_rejects_existing_company_conflicts_without_overwrite - assert 27 == 26
FAILED src/tests/test_company_csv_import.py::test_company_csv_batch_rolls_back_every_row_when_a_registration_fails - assert 27 == 26
FAILED src/tests/test_company_csv_import.py::test_company_csv_rejects_unverified_and_placeholder_values - assert 27 == 26
FAILED src/tests/test_company_csv_import.py::test_company_csv_accepts_persian_digits_and_grouped_share_count - assert 27 == 26
FAILED src/tests/test_company_csv_import.py::test_company_csv_rejects_header_only_file_and_extra_columns - assert 27 == 26
FAILED src/tests/test_company_csv_import.py::test_company_csv_detects_case_insensitive_existing_ticker_conflict - assert 27 == 26
FAILED src/tests/test_company_csv_import.py::test_company_csv_rejects_placeholder_even_in_optional_national_id - assert 27 == 26
FAILED src/tests/test_company_csv_import.py::test_company_csv_accepts_historical_share_date_before_analyzer_start - assert 27 == 26
FAILED src/tests/test_canonical_share_history.py::test_migration_eleven_adds_empty_append_only_canonical_store - assert 27 == 26
FAILED src/tests/test_company_registration_ui.py::test_company_registration_ui_commit_persists_company_binding_and_fiscal_calendar - AssertionError: assert 27 == 26
FAILED src/tests/test_schema_integrity_parity.py::test_canonical_approval_database_defaults_match_metadata_and_both_migrations - assert 28 == 27
FAILED src/tests/test_schema_integrity_parity.py::test_jalali_guards_reject_invalid_direct_sql_insert_and_update[market_daily-historical_v9] - assert 28 == 27
FAILED src/tests/test_schema_integrity_parity.py::test_jalali_guards_reject_invalid_direct_sql_insert_and_update[fx_rates-historical_v9] - assert 28 == 27
ERROR src/tests/test_schema_integrity_parity.py::test_f02_null_variants_are_rejected_on_full_supported_schemas[historical_v9-instant-months] - assert 28 == 27
ERROR src/tests/test_schema_integrity_parity.py::test_f02_null_variants_are_rejected_on_full_supported_schemas[historical_v9-duration-basis] - assert 28 == 27
ERROR src/tests/test_schema_integrity_parity.py::test_f02_null_variants_are_rejected_on_full_supported_schemas[historical_v9-zero-fallback-value] - assert 28 == 27
ERROR src/tests/test_schema_integrity_parity.py::test_f02_null_variants_are_rejected_on_full_supported_schemas[historical_v9-industry-code] - assert 28 == 27
ERROR src/tests/test_schema_integrity_parity.py::test_f02_null_variants_are_rejected_on_full_supported_schemas[historical_v9-approved-actor] - assert 28 == 27
ERROR src/tests/test_schema_integrity_parity.py::test_f02_null_variants_are_rejected_on_full_supported_schemas[historical_v9-retired-actor] - assert 28 == 27
ERROR src/tests/test_schema_integrity_parity.py::test_f02_valid_controls_are_accepted_on_full_supported_schemas[historical_v9-instant-control] - assert 28 == 27
ERROR src/tests/test_schema_integrity_parity.py::test_f02_valid_controls_are_accepted_on_full_supported_schemas[historical_v9-duration-control] - assert 28 == 27
ERROR src/tests/test_schema_integrity_parity.py::test_f02_valid_controls_are_accepted_on_full_supported_schemas[historical_v9-zero-fallback-control] - assert 28 == 27
ERROR src/tests/test_schema_integrity_parity.py::test_f02_valid_controls_are_accepted_on_full_supported_schemas[historical_v9-industry-control] - assert 28 == 27
ERROR src/tests/test_schema_integrity_parity.py::test_f02_valid_controls_are_accepted_on_full_supported_schemas[historical_v9-approved-control] - assert 28 == 27
ERROR src/tests/test_schema_integrity_parity.py::test_f02_valid_controls_are_accepted_on_full_supported_schemas[historical_v9-retired-control] - assert 28 == 27
16 failed, 119 passed, 12 errors in 21.40s