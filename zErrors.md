(analyzer) PS D:\winprojects\analyzer> python -m pytest src/tests/test_stage1_rules.py src/tests/test_stage2_kpis.py src/tests/test_stage4_trend.py
>>
=============================================== test session starts ================================================
platform win32 -- Python 3.12.9, pytest-9.1.1, pluggy-1.6.0
rootdir: D:\winprojects\analyzer
configfile: pytest.ini
collected 134 items

src\tests\test_stage1_rules.py ............F.                                                                 [ 10%]
src\tests\test_stage2_kpis.py ..................                                                              [ 23%]
src\tests\test_stage4_trend.py .............................................................................. [ 82%]
........................                                                                                      [100%]

===================================================== FAILURES =====================================================
_________________________ test_migration_runner_upgrades_empty_database_and_is_idempotent __________________________

    def test_migration_runner_upgrades_empty_database_and_is_idempotent():
        migration_engine = create_engine("sqlite:///:memory:")
        runner = MigrationRunner(migration_engine)
        assert runner.current_version() == 0
>       assert runner.upgrade() == 17
E       assert 18 == 17
E        +  where 18 = upgrade()
E        +    where upgrade = <src.migrations.runner.MigrationRunner object at 0x00000262722599D0>.upgrade

src\tests\test_stage1_rules.py:292: AssertionError
============================================= short test summary info ==============================================
FAILED src/tests/test_stage1_rules.py::test_migration_runner_upgrades_empty_database_and_is_idempotent - assert 18 == 17
========================================== 1 failed, 133 passed in 1.93s ==