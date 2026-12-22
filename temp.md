(analyzer) PS D:\winprojects\analyzer> python -m pytest -q
................................................................................................................ [  3%]
................................................................................................................ [  7%]
................................................................................................................ [ 11%]
................................................................................................................ [ 15%]
..................................................................F.F........................................... [ 19%]
................................................................................................................ [ 23%]
................................................................................................................ [ 27%]
................................................................................................................ [ 31%]
.........................................................F...................................................... [ 35%]
................................................................................................................ [ 39%]
................................................................................................................ [ 42%]
................................................................................................................ [ 46%]
................................................................................................................ [ 50%]
................................................................................................................ [ 54%]
................................................................................................................ [ 58%]
................................................................................................................ [ 62%]
................................................................................................................ [ 66%]
................................................................................................................ [ 70%]
................................................................................................................ [ 74%]
................................................................................................................ [ 78%]
................................................................................................................ [ 81%]
................................................................................................................ [ 85%]
................................................................................................................ [ 89%]
................................................................................................................ [ 93%]
................................................................................................................ [ 97%]
......................................................................                                           [100%]
====================================================== FAILURES =======================================================
____________________________ test_clean_install_lineage_includes_company_template_catalog _____________________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-292/test_clean_install_lineage_inc0')

    def test_clean_install_lineage_includes_company_template_catalog(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'clean.sqlite'}")
        assert MigrationRunner(engine).upgrade() == 28
        first_ledger = None
        with engine.connect() as connection:
            first_ledger = connection.execute(text(
                "SELECT version,name FROM schema_migrations ORDER BY version"
            )).all()
        assert MigrationRunner(engine).upgrade() == 28
        with engine.connect() as connection:
            ledger = connection.execute(text(
                "SELECT version,name FROM schema_migrations ORDER BY version"
            )).all()
        assert ledger[19] == (20, "migration_2_foreign_key_retrofit")
>       assert len(ledger) == 29
E       AssertionError: assert 28 == 29
E        +  where 28 = len([(1, 'baseline_schema'), (2, 'mapping_and_derived_schema'), (3, 'normalized_fact_multi_source_provenance'), (4, 'one_current_report_version'), (5, 'market_daily_jalali_components'), (6, 'fx_rates_jalali_components'), ...])

src\tests\test_historical_v9_recovery_lineage.py:193: AssertionError
______________________ test_clean_lineage_rejects_missing_intermediate_migration_before_applying ______________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-292/test_clean_lineage_rejects_mis0')

    def test_clean_lineage_rejects_missing_intermediate_migration_before_applying(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'clean_gap.sqlite'}")
        runner = MigrationRunner(engine)
        assert runner.upgrade() == 28
        with engine.begin() as connection:
            connection.execute(text("DELETE FROM schema_migrations WHERE version=7"))

        with pytest.raises(RuntimeError, match="MIGRATION_HISTORY_NOT_EXACT_PREFIX"):
            runner.upgrade()

        with engine.connect() as connection:
            versions = connection.execute(text(
                "SELECT version FROM schema_migrations ORDER BY version"
            )).scalars().all()
>       assert versions == [1, 2, 3, 4, 5, 6, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27]
E       assert [1, 2, 3, 4, 5, 6, ...] == [1, 2, 3, 4, 5, 6, ...]
E
E         Left contains one more item: 28
E         Use -v to get more diff

src\tests\test_historical_v9_recovery_lineage.py:258: AssertionError
_________________________ test_clean_lineage_candidate_rehearsal_migrates_only_new_candidate __________________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-292/test_clean_lineage_candidate_r0')

    def test_clean_lineage_candidate_rehearsal_migrates_only_new_candidate(tmp_path):
        source = tmp_path / "source-clean.db"
        candidate = tmp_path / "candidate-clean.db"
        engine = create_engine(f"sqlite:///{source.as_posix()}")
        try:
            assert MigrationRunner(engine).upgrade() == 28
        finally:
            engine.dispose()

        source_before = source.read_bytes()
        result = rehearse_candidate(source, candidate, lineage="clean")

        assert result["final_version"] == 28
>       assert result["candidate_ledger"][-1] == (28, "historical_share_effective_dates_before_onboarding")
E       AssertionError: assert (28, 'ingesti..._attribution') == (28, 'histori...e_onboarding')
E
E         At index 1 diff: 'ingestion_actor_attribution' != 'historical_share_effective_dates_before_onboarding'
E         Use -v to get more diff

src\tests\test_rehearse_sqlite_migration_candidate.py:31: AssertionError
=============================================== short test summary info ===============================================
FAILED src/tests/test_historical_v9_recovery_lineage.py::test_clean_install_lineage_includes_company_template_catalog - AssertionError: assert 28 == 29
FAILED src/tests/test_historical_v9_recovery_lineage.py::test_clean_lineage_rejects_missing_intermediate_migration_before_applying - assert [1, 2, 3, 4, 5, 6, ...] == [1, 2, 3, 4, 5, 6, ...]
FAILED src/tests/test_rehearse_sqlite_migration_candidate.py::test_clean_lineage_candidate_rehearsal_migrates_only_new_candidate - AssertionError: assert (28, 'ingesti..._attribution') == (28, 'histori...e_onboarding')
3 failed, 2867 passed in 119.00s (0:01:58)