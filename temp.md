(analyzer) PS D:\winprojects\analyzer> python -m pytest -q src/tests/test_market_fx_atomic_ingestion.py src/tests/test_task001_compiled_metadata_parity.py src/tests/test_feed_profile_market_ingestion.py src/tests/test_feed_profile_fx_ingestion.py
...................FF..........                                                                                  [100%]
====================================================== FAILURES =======================================================
______________________ test_clean_and_historical_v9_lineages_have_matching_constraint_inventory _______________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-288/test_clean_and_historical_v9_l0')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x00000227D7DEEF00>

    def test_clean_and_historical_v9_lineages_have_matching_constraint_inventory(
        tmp_path, monkeypatch
    ):
        """Compare final SQLite constraints/indexes/defaults/triggers across lineages."""
        clean_engine = create_engine(
            f"sqlite:///{tmp_path / 'task001_constraints_clean.sqlite'}"
        )
        historical_engine = create_engine(
            f"sqlite:///{tmp_path / 'task001_constraints_historical_v9.sqlite'}"
        )
        try:
>           assert MigrationRunner(clean_engine).upgrade() == 27
E           assert 28 == 27
E            +  where 28 = upgrade()
E            +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x00000227D7B9DCD0>.upgrade
E            +      where <src.migrations.runner.MigrationRunner object at 0x00000227D7B9DCD0> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-288\test_clean_and_historical_v9_l0\task001_constraints_clean.sqlite))

src\tests\test_task001_compiled_metadata_parity.py:239: AssertionError
_____________________________ test_compiled_base_metadata_matches_clean_migration_lineage _____________________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-288/test_compiled_base_metadata_ma0')

    def test_compiled_base_metadata_matches_clean_migration_lineage(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'task001_clean.sqlite'}")
        try:
>           assert MigrationRunner(engine).upgrade() == 27
E           assert 28 == 27
E            +  where 28 = upgrade()
E            +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x00000227D7D9FAA0>.upgrade
E            +      where <src.migrations.runner.MigrationRunner object at 0x00000227D7D9FAA0> = MigrationRunner(Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-288\test_compiled_base_metadata_ma0\task001_clean.sqlite))

src\tests\test_task001_compiled_metadata_parity.py:258: AssertionError
=============================================== short test summary info ===============================================
FAILED src/tests/test_task001_compiled_metadata_parity.py::test_clean_and_historical_v9_lineages_have_matching_constraint_inventory - assert 28 == 27
FAILED src/tests/test_task001_compiled_metadata_parity.py::test_compiled_base_metadata_matches_clean_migration_lineage - assert 28 == 27
2 failed, 29 passed in 16.60s