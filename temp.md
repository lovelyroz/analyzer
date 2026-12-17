(analyzer) PS D:\winprojects\analyzer> pytest -q --basetemp .pytest_wave_w1 src/tests/test_schema_integrity_parity.py src/tests/test_migration_12_constraints.py src/tests/test_historical_v9_recovery_lineage.py src/tests/test_stage1_database_integrity.py src/tests/test_task017_model_constraints.py src/tests/test_canonical_writer.py src/tests/test_template_catalog_repository.py
................................................................................................................ [ 58%]
.................F.............................................................                                  [100%]
====================================================== FAILURES =======================================================
____________________________ test_migration_nine_legacy_lineage_refuses_incomplete_schema _____________________________

tmp_path = WindowsPath('D:/winprojects/analyzer/.pytest_wave_w1/test_migration_nine_legacy_lin0')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x0000022F9CF733E0>

    def test_migration_nine_legacy_lineage_refuses_incomplete_schema(tmp_path, monkeypatch):
        engine = create_engine(f"sqlite:///{tmp_path / 'historic-v9.sqlite'}")
        migrations = tuple(migration_runner._migration_list())

        # Construct a valid clean v1-v8 prefix, then add only the historical v9
        # marker. This ensures the test reaches the intended v9 schema preflight
        # rather than failing the runner's earlier exact-prefix validation.
        monkeypatch.setattr(migration_runner, "_migration_list", lambda: migrations[:8])
        assert MigrationRunner(engine).upgrade() == 8
        with engine.begin() as connection:
            connection.execute(text(
                "INSERT INTO schema_migrations(version,name,applied_at) "
                "VALUES (9, 'codal_excel_source_metadata', '2026-01-01')"
            ))

        monkeypatch.setattr(migration_runner, "_migration_list", lambda: migrations)
>       with pytest.raises(RuntimeError, match="completed v9 canonical/Market/FX schema"):
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E       Failed: DID NOT RAISE RuntimeError

src\tests\test_canonical_writer.py:387: Failed
=============================================== short test summary info ===============================================
FAILED src/tests/test_canonical_writer.py::test_migration_nine_legacy_lineage_refuses_incomplete_schema - Failed: DID NOT RAISE RuntimeError
1 failed, 190 passed in 1117.34s (0:18:37)