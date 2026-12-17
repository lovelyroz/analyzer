(analyzer) PS D:\winprojects\analyzer> pytest -q --basetemp .pytest_wave_w1 src/tests/test_schema_integrity_parity.py src/tests/test_migration_12_constraints.py src/tests/test_historical_v9_recovery_lineage.py src/tests/test_stage1_database_integrity.py src/tests/test_task017_model_constraints.py src/tests/test_canonical_writer.py src/tests/test_template_catalog_repository.py
................................................................................................................ [ 58%]
.................F.............................................................                                  [100%]
====================================================== FAILURES =======================================================
____________________________ test_migration_nine_legacy_lineage_refuses_incomplete_schema _____________________________

tmp_path = WindowsPath('D:/winprojects/analyzer/.pytest_wave_w1/test_migration_nine_legacy_lin0')

    def test_migration_nine_legacy_lineage_refuses_incomplete_schema(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'historic-v9.sqlite'}")
        with engine.begin() as connection:
            connection.execute(text("CREATE TABLE schema_migrations (version INTEGER PRIMARY KEY, name VARCHAR(200) NOT NULL, applied_at DATETIME NOT NULL)"))
            connection.execute(text("INSERT INTO schema_migrations VALUES (9, 'codal_excel_source_metadata', '2026-01-01')"))
>       with pytest.raises(RuntimeError, match="completed v9 canonical/Market/FX schema"):
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E       AssertionError: Regex pattern did not match.
E         Expected regex: 'completed v9 canonical/Market/FX schema'
E         Actual message: 'MIGRATION_HISTORY_NOT_EXACT_PREFIX: recorded versions are not a contiguous prefix from version 1; refusing to apply any migration.'

src\tests\test_canonical_writer.py:376: AssertionError
=============================================== short test summary info ===============================================
FAILED src/tests/test_canonical_writer.py::test_migration_nine_legacy_lineage_refuses_incomplete_schema - AssertionError: Regex pattern did not match.
1 failed, 190 passed in 1094.65s (0:18:14)