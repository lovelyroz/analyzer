(analyzer) PS D:\winprojects\analyzer> pytest src/tests/test_migration_connection_transactions.py src/tests/test_stage1_database_integrity.py src/tests/test_historical_v9_recovery_lineage.py -q
.....F...................                                                                                        [100%]
====================================================== FAILURES =======================================================
_______________________ test_version_seven_upgrade_removes_only_legacy_forecast_tables_and_rows _______________________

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
>       assert runner.upgrade() == 19
               ^^^^^^^^^^^^^^^^

src\tests\test_stage1_database_integrity.py:137:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\migrations\runner.py:1760: in upgrade
    _validate_migration_history_prefix(
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

engine = Engine(sqlite:///:memory:), current_version = 7, legacy_v9 = False

    def _validate_migration_history_prefix(engine: Engine, *, current_version: int, legacy_v9: bool) -> None:
        """Require the recorded ledger to be the exact contiguous prefix of one lineage."""
        with engine.connect() as connection:
            rows = connection.execute(text(
                "SELECT version, name FROM schema_migrations ORDER BY version"
            )).all()

        actual_versions = [int(version) for version, _name in rows]
        if actual_versions != list(range(1, current_version + 1)):
            raise RuntimeError(
                "MIGRATION_HISTORY_NOT_EXACT_PREFIX: recorded versions are not a contiguous "
                "prefix from version 1; refusing to apply any migration."
            )

        clean = tuple(_migration_list())
        expected_names = {migration.version: migration.name for migration in clean}
        if legacy_v9:
            expected_names = {
                version: name for version, name in expected_names.items() if version < 9
            }
            expected_names[9] = "codal_excel_source_metadata"
            expected_names.update({
                migration.version: migration.name
                for migration in _legacy_v9_recovery_migration_list()
            })

        for version, name in rows:
            version = int(version)
            if version == 1 and name == "legacy_baseline":
                if not _baseline_exists(engine):
                    raise RuntimeError(
                        "MIGRATION_HISTORY_NOT_EXACT_PREFIX: legacy_baseline has no matching "
                        "pre-existing schema; refusing to apply any migration."
                    )
                continue
            if expected_names.get(version) != name:
>               raise RuntimeError(
                    f"MIGRATION_HISTORY_NOT_EXACT_PREFIX: unexpected migration identity "
                    f"at version {version}; refusing to apply any migration."
                )
E               RuntimeError: MIGRATION_HISTORY_NOT_EXACT_PREFIX: unexpected migration identity at version 1; refusing to apply any migration.

src\migrations\runner.py:1717: RuntimeError
=============================================== short test summary info ===============================================
FAILED src/tests/test_stage1_database_integrity.py::test_version_seven_upgrade_removes_only_legacy_forecast_tables_and_rows - RuntimeError: MIGRATION_HISTORY_NOT_EXACT_PREFIX: unexpected migration identity at version 1; refusing to apply any...
1 failed, 24 passed in 3.11s