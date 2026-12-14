(analyzer) PS D:\winprojects\analyzer> .\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_wave_w1 src\tests\test_schema_integrity_parity.py src\tests\test_migration_12_constraints.py src\tests\test_historical_v9_recovery_lineage.py src\tests\test_stage1_database_integrity.py src\tests\test_task017_model_constraints.py src\tests\test_canonical_writer.py src\tests\test_template_catalog_repository.py
.........................................................................................F................... [ 60%]
......................................................................                                        [100%]
===================================================== FAILURES =====================================================
________________________ test_legacy_v9_lineage_removes_forecast_tables_at_version_nineteen ________________________

    def test_legacy_v9_lineage_removes_forecast_tables_at_version_nineteen():
        engine = create_engine("sqlite:///:memory:")
        runner = MigrationRunner(engine)
        assert runner.upgrade() == 19
        with engine.begin() as connection:
            # Use the runner's exact legacy-v9 history names for the shared suffix.
            connection.execute(text(
                "UPDATE schema_migrations SET name='codal_excel_source_metadata' WHERE version=9"
            ))
            for version, name in (
                (10, "canonical_jalali_excel_writer_after_legacy_v9"),
                (11, "market_fx_approval_scope_schema_after_legacy_v9"),
                (12, "canonical_share_history_after_legacy_v9"),
                (13, "valid_jalali_and_derived_input_guards_after_legacy_v9"),
                (14, "company_report_template_catalog_after_legacy_v9"),
                (15, "template_catalog_guard_hardening_after_legacy_v9"),
                (16, "template_catalog_mutation_hardening_after_legacy_v9"),
                (17, "canonical_value_conversion_policy_after_legacy_v9"),
                (18, "shared_bank_template_scope_after_legacy_v9"),
                (19, "forecast_output_persistence_removed_final_after_legacy_v9"),
            ):
                connection.execute(text(
                    "UPDATE schema_migrations SET name=:name WHERE version=:version"
                ), {"name": name, "version": version})
        LegacyForecastBase.metadata.create_all(bind=engine)
        with engine.begin() as connection:
            connection.execute(text(
                "INSERT INTO raw_financial_facts "
                "(company_id, report_version_id, period_id, raw_item_name) "
                "VALUES (1, 1, 1, 'task056-legacy-raw-sentinel')"
            ))
            connection.execute(text(
                "INSERT INTO normalized_financial_facts "
                "(company_id, period_id, metric_id, raw_fact_id, value_irr, "
                "source_report_version_id, quality_status) "
                "VALUES (1, 1, 1, 1, 789, 1, 'VALID')"
            ))
        assert runner.upgrade() == 20
        assert runner.upgrade() == 20
>       assert not ({"forecast_versions", "forecast_input_refs"} & set(inspect(engine).get_table_names()))
E       AssertionError: assert not ({'forecast_input_refs', 'forecast_versions'} & {'canonical_approvals', 'canonical_company_fiscal_calendars', 'canonical_dimension_members', 'canonical_dimension_sets', 'canonical_fact_provenance', 'canonical_financial_facts', ...})
E        +  where {'canonical_approvals', 'canonical_company_fiscal_calendars', 'canonical_dimension_members', 'canonical_dimension_sets', 'canonical_fact_provenance', 'canonical_financial_facts', ...} = set(['canonical_approvals', 'canonical_company_fiscal_calendars', 'canonical_dimension_members', 'canonical_dimension_sets', 'canonical_fact_provenance', 'canonical_financial_facts', ...])
E        +    where ['canonical_approvals', 'canonical_company_fiscal_calendars', 'canonical_dimension_members', 'canonical_dimension_sets', 'canonical_fact_provenance', 'canonical_financial_facts', ...] = get_table_names()
E        +      where get_table_names = <sqlalchemy.engine.reflection.Inspector object at 0x0000024CA9F34200>.get_table_names
E        +        where <sqlalchemy.engine.reflection.Inspector object at 0x0000024CA9F34200> = inspect(Engine(sqlite:///:memory:))

src\tests\test_stage1_database_integrity.py:192: AssertionError
============================================= short test summary info ==============================================
FAILED src/tests/test_stage1_database_integrity.py::test_legacy_v9_lineage_removes_forecast_tables_at_version_nineteen - AssertionError: assert not ({'forecast_input_refs', 'forecast_versions'} & {'canonical_approvals', 'canonical_co...
1 failed, 178 passed in 3169.27s (0:52:49)