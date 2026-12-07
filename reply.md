(analyzer) PS D:\winprojects\analyzer> .\.venv\Scripts\python.exe -m pytest -q
............................................................................................................. [  4%]
......................................F...................................................................... [  9%]
............................................................................................................. [ 14%]
.........................................................F.F................................................. [ 19%]
............................................................................................................. [ 23%]
...........................F.F.............F................................................................. [ 28%]
............................................................................................................. [ 33%]
............................................................................................................. [ 38%]
............................................................................................................. [ 42%]
............................................................................................................. [ 47%]
............................................................................................................. [ 52%]
............................................................................................................. [ 57%]
............................................................................................................. [ 62%]
............................................................................................................. [ 66%]
............................................................................................................. [ 71%]
............................................................................................................. [ 76%]
............................................................................................................. [ 81%]
............................................................................................................. [ 85%]
............................................................................................................. [ 90%]
............................................................................................................. [ 95%]
.................................................................................F.......................     [100%]
===================================================== FAILURES =====================================================
_____________________ test_identical_version_replay_is_duplicate_and_changed_payload_conflicts _____________________

plan = CanonicalPersistencePlan(report_id='report-1', report_version_id='version-1', source_identity='source-1', revision_ide... transaction_owner='WRITER', execution_allowed=True, physical_persistence_compatible=True, persistence_block_code=None)
metadata = ReportWriteMetadata(title='Periodic report', version_number=1, publication_datetime=datetime.datetime(2025, 4, 1, 0, 0...imezone.utc), is_audited=False, is_restated=False, scenario_approval_ref='approval-scenario-actual', scenario='ACTUAL')
session_factory = sessionmaker(class_='Session', bind=Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-188\test_identical_version_replay_0\canonical.sqlite), autoflush=True, expire_on_commit=False)
ingestion_id = None, template_version_id = None

    def write_canonical_plan(
        plan: CanonicalPersistencePlan,
        metadata: ReportWriteMetadata,
        session_factory: sessionmaker[Session],
        *,
        ingestion_id: int | None = None,
        template_version_id: int | None = None,
    ) -> CanonicalWriteResult:
        """Persist one whole report version or leave no canonical facts behind."""
        effective_ingestion_id = ingestion_id
        if effective_ingestion_id is None:
            found = len(plan.facts) if isinstance(plan, CanonicalPersistencePlan) and isinstance(plan.facts, tuple) else 0
            effective_ingestion_id = _start_run(session_factory, found)
        try:
            with session_factory() as session:
                with session.begin():
>                   result = _write_in_transaction(session, plan, metadata, effective_ingestion_id, template_version_id)
                             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

src\ingestion\canonical_writer.py:124:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\ingestion\canonical_writer.py:175: in _write_in_transaction
    if report is None or not _same_version(session, existing, report, plan, metadata, company_id, template_version_id):
                             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

session = <sqlalchemy.orm.session.Session object at 0x00000178CEDFEE40>
version = <src.models.canonical.CanonicalReportVersion object at 0x00000178CF0C9EB0>
report = <src.models.canonical.CanonicalReport object at 0x00000178CF0C9550>
plan = CanonicalPersistencePlan(report_id='report-1', report_version_id='version-1', source_identity='source-1', revision_ide... transaction_owner='WRITER', execution_allowed=True, physical_persistence_compatible=True, persistence_block_code=None)
metadata = ReportWriteMetadata(title='Periodic report', version_number=1, publication_datetime=datetime.datetime(2025, 4, 1, 0, 0...imezone.utc), is_audited=False, is_restated=False, scenario_approval_ref='approval-scenario-actual', scenario='ACTUAL')
company_id = 1, template_version_id = 1

    def _same_version(session: Session, version: CanonicalReportVersion, report: CanonicalReport,
                      plan: CanonicalPersistencePlan, metadata: ReportWriteMetadata, company_id: int,
                      template_version_id: int) -> bool:
        first = plan.facts[0]
        supersedes_id = None
        if plan.supersedes_version_id is not None:
            supersedes_id = session.scalar(select(CanonicalReportVersion.canonical_report_version_id).where(
                CanonicalReportVersion.external_version_id == plan.supersedes_version_id,
                CanonicalReportVersion.canonical_report_id == report.canonical_report_id,
            ))
        return all((
            report.company_id == company_id,
            report.report_type_id == first.report_type_id,
            report.title == metadata.title,
            version.version_number == metadata.version_number,
            version.publication_datetime == _normalize_datetime(metadata.publication_datetime),
            version.is_audited == metadata.is_audited,
            version.is_restated == metadata.is_restated,
            version.scenario_approval_ref == metadata.scenario_approval_ref,
            version.source_identity == plan.source_identity,
            version.revision_identity == plan.revision_identity,
            version.source_artifact_sha256 == normalize_sha256(plan.source_artifact_sha256),
            version.extraction_standard_id == plan.extraction_standard_id,
            version.extraction_standard_approval_ref == plan.extraction_standard_approval_ref,
            version.template_id == first.template_id,
            version.template_version == first.template_version,
            version.template_sha256 == normalize_sha256(first.template_sha256),
>           version.template_approval_ref == _template_approval_ref(session, first),
                                             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
            version.template_version_id == template_version_id,
            version.supersedes_version_id == supersedes_id,
        ))
E       TypeError: _template_approval_ref() missing 1 required positional argument: 'industry_code'

src\ingestion\canonical_writer.py:754: TypeError

The above exception was the direct cause of the following exception:

db = (Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-188\test_identical_version_replay_0\canonical...p\pytest-of-Papa\pytest-188\test_identical_version_replay_0\canonical.sqlite), autoflush=True, expire_on_commit=False))

    def test_identical_version_replay_is_duplicate_and_changed_payload_conflicts(db):
        _engine, factory = db
        first = write_canonical_plan(_plan(), _metadata(), factory)
>       replay = write_canonical_plan(_plan(), _metadata(), factory)
                 ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

src\tests\test_canonical_writer.py:798:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

plan = CanonicalPersistencePlan(report_id='report-1', report_version_id='version-1', source_identity='source-1', revision_ide... transaction_owner='WRITER', execution_allowed=True, physical_persistence_compatible=True, persistence_block_code=None)
metadata = ReportWriteMetadata(title='Periodic report', version_number=1, publication_datetime=datetime.datetime(2025, 4, 1, 0, 0...imezone.utc), is_audited=False, is_restated=False, scenario_approval_ref='approval-scenario-actual', scenario='ACTUAL')
session_factory = sessionmaker(class_='Session', bind=Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-188\test_identical_version_replay_0\canonical.sqlite), autoflush=True, expire_on_commit=False)
ingestion_id = None, template_version_id = None

    def write_canonical_plan(
        plan: CanonicalPersistencePlan,
        metadata: ReportWriteMetadata,
        session_factory: sessionmaker[Session],
        *,
        ingestion_id: int | None = None,
        template_version_id: int | None = None,
    ) -> CanonicalWriteResult:
        """Persist one whole report version or leave no canonical facts behind."""
        effective_ingestion_id = ingestion_id
        if effective_ingestion_id is None:
            found = len(plan.facts) if isinstance(plan, CanonicalPersistencePlan) and isinstance(plan.facts, tuple) else 0
            effective_ingestion_id = _start_run(session_factory, found)
        try:
            with session_factory() as session:
                with session.begin():
                    result = _write_in_transaction(session, plan, metadata, effective_ingestion_id, template_version_id)
                return result
        except CanonicalWriteError as exc:
            _mark_failed(session_factory, effective_ingestion_id, exc.code, _plan_record_count(plan))
            raise
        except Exception as exc:
            _mark_failed(session_factory, effective_ingestion_id, "PERSISTENCE_FAILED", _plan_record_count(plan))
>           raise CanonicalWriteError("PERSISTENCE_FAILED") from exc
E           src.ingestion.canonical_writer.CanonicalWriteError: PERSISTENCE_FAILED

src\ingestion\canonical_writer.py:131: CanonicalWriteError
___________________ test_historical_v9_metadata_lineage_continues_forward_without_losing_columns ___________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-188/test_historical_v9_metadata_li0')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x00000178D09A2C30>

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
        assert MigrationRunner(engine).upgrade() == 18
        assert MigrationRunner(engine).upgrade() == 18

        with engine.connect() as connection:
            ledger = connection.execute(text(
                "SELECT version,name FROM schema_migrations ORDER BY version"
            )).all()
            raw_columns = {column["name"] for column in inspect(connection).get_columns(
                "raw_financial_facts"
            )}
            assert connection.execute(text(
                "SELECT COUNT(*) FROM raw_financial_facts"
            )).scalar_one() == 0

        assert ledger[8] == (9, "codal_excel_source_metadata")
>       assert ledger[9:] == [
            (10, "canonical_jalali_excel_writer_after_legacy_v9"),
            (11, "market_fx_approval_scope_schema_after_legacy_v9"),
            (12, "canonical_share_history_after_legacy_v9"),
            (13, "valid_jalali_and_derived_input_guards_after_legacy_v9"),
            (14, "company_report_template_catalog_after_legacy_v9"),
            (15, "template_catalog_guard_hardening_after_legacy_v9"),
            (16, "template_catalog_mutation_hardening_after_legacy_v9"),
            (17, "canonical_value_conversion_policy_after_legacy_v9"),
        ]
E       AssertionError: assert [(10, 'canoni...acy_v9'), ...] == [(10, 'canoni...acy_v9'), ...]
E
E         Left contains one more item: (18, 'shared_bank_template_scope_after_legacy_v9')
E         Use -v to get more diff

src\tests\test_historical_v9_recovery_lineage.py:49: AssertionError
___________________________ test_clean_install_lineage_includes_company_template_catalog ___________________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-188/test_clean_install_lineage_inc0')

    def test_clean_install_lineage_includes_company_template_catalog(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'clean.sqlite'}")
        assert MigrationRunner(engine).upgrade() == 17
        first_ledger = None
        with engine.connect() as connection:
            first_ledger = connection.execute(text(
                "SELECT version,name FROM schema_migrations ORDER BY version"
            )).all()
        assert MigrationRunner(engine).upgrade() == 17
        with engine.connect() as connection:
            ledger = connection.execute(text(
                "SELECT version,name FROM schema_migrations ORDER BY version"
            )).all()
>       assert ledger[-1] == (17, "canonical_value_conversion_policy_after_legacy_v9")
E       AssertionError: assert (17, 'shared_...mplate_scope') == (17, 'canonic...er_legacy_v9')
E
E         At index 1 diff: 'shared_bank_template_scope' != 'canonical_value_conversion_policy_after_legacy_v9'
E         Use -v to get more diff

src\tests\test_historical_v9_recovery_lineage.py:133: AssertionError
___________________ test_migration_reaches_version_ten_without_forecast_tables_and_is_idempotent ___________________

    def test_migration_reaches_version_ten_without_forecast_tables_and_is_idempotent():
        engine = create_engine("sqlite:///:memory:")
        runner = MigrationRunner(engine)

        assert runner.upgrade() == 17
        assert runner.upgrade() == 17
        tables = set(inspect(engine).get_table_names())
        assert "normalized_financial_fact_inputs" in tables
        assert not ({"forecast_versions", "forecast_input_refs"} & tables)
        assert "canonical_financial_facts" in tables
        assert "canonical_financial_periods" in tables
        market_cols = {c["name"] for c in inspect(engine).get_columns("market_daily")}
        assert {"jalali_year", "jalali_month", "jalali_day"}.issubset(market_cols)
        fx_cols = {c["name"] for c in inspect(engine).get_columns("fx_rates")}
        assert {"jalali_year", "jalali_month", "jalali_day"}.issubset(fx_cols)

        with engine.connect() as connection:
            versions = connection.execute(text("SELECT version FROM schema_migrations ORDER BY version")).scalars().all()
>       assert versions == list(range(1, 14))
E       assert [1, 2, 3, 4, 5, 6, ...] == [1, 2, 3, 4, 5, 6, ...]
E
E         Left contains 4 more items, first extra item: 14
E         Use -v to get more diff

src\tests\test_stage1_database_integrity.py:48: AssertionError
_____________________ test_version_seven_upgrade_removes_only_legacy_forecast_tables_and_rows ______________________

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
        assert runner.upgrade() == 17
        assert runner.upgrade() == 17
        tables = set(inspect(engine).get_table_names())
        assert not ({"forecast_versions", "forecast_input_refs"} & tables)
        assert "normalized_financial_fact_inputs" in tables
        with engine.connect() as connection:
            assert connection.execute(text("SELECT raw_item_name FROM raw_financial_facts")).scalar_one() == "preserve-me"
            assert connection.execute(text("SELECT value_irr FROM normalized_financial_facts")).scalar_one() == 123
            assert connection.execute(text("SELECT title FROM reports")).scalar_one() == "preserve-report"
            assert connection.execute(text("SELECT version_number FROM report_versions")).scalar_one() == 1
            assert connection.execute(text("SELECT shares_outstanding FROM share_count_history")).scalar_one() == 1000
            assert connection.execute(text("SELECT source FROM corporate_actions")).scalar_one() == "preserve-action"
            versions = connection.execute(text("SELECT version FROM schema_migrations ORDER BY version")).scalars().all()
>       assert versions == list(range(1, 14))
E       assert [1, 2, 3, 4, 5, 6, ...] == [1, 2, 3, 4, 5, 6, ...]
E
E         Left contains 4 more items, first extra item: 14
E         Use -v to get more diff

src\tests\test_stage1_database_integrity.py:91: AssertionError
_________________________ test_migration_runner_upgrades_empty_database_and_is_idempotent __________________________

    def test_migration_runner_upgrades_empty_database_and_is_idempotent():
        migration_engine = create_engine("sqlite:///:memory:")
        runner = MigrationRunner(migration_engine)
        assert runner.current_version() == 0
        assert runner.upgrade() == 17
        assert runner.current_version() == 17
        tables = set(inspect(migration_engine).get_table_names())
        assert {"schema_migrations", "mapping_rules", "derived_financial_facts", "normalized_financial_fact_inputs"}.issubset(tables)
        assert runner.upgrade() == 17
        with migration_engine.connect() as connection:
            migration_rows = connection.execute(text("SELECT COUNT(*) FROM schema_migrations")).scalar_one()
            versions = connection.execute(text("SELECT version FROM schema_migrations ORDER BY version")).scalars().all()
        assert migration_rows == 17
>       assert versions == list(range(1, 14))
E       assert [1, 2, 3, 4, 5, 6, ...] == [1, 2, 3, 4, 5, 6, ...]
E
E         Left contains 4 more items, first extra item: 14
E         Use -v to get more diff

src\tests\test_stage1_rules.py:271: AssertionError
______________________ test_runner_empty_upgrade_repeated_upgrade_and_single_history_entries _______________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-188/test_runner_empty_upgrade_repe0')

    def test_runner_empty_upgrade_repeated_upgrade_and_single_history_entries(tmp_path):
        empty_engine = create_engine(f"sqlite:///{tmp_path / 'empty.sqlite'}")
        runner = MigrationRunner(empty_engine)
        assert runner.upgrade() == runner.upgrade() == 17
        with empty_engine.connect() as c:
            versions = c.execute(text("SELECT version FROM schema_migrations ORDER BY version")).scalars().all()
>       assert versions == list(range(1, 14))
E       assert [1, 2, 3, 4, 5, 6, ...] == [1, 2, 3, 4, 5, 6, ...]
E
E         Left contains 4 more items, first extra item: 14
E         Use -v to get more diff

src\tests\test_task017_model_constraints.py:216: AssertionError
============================================= short test summary info ==============================================
FAILED src/tests/test_canonical_writer.py::test_identical_version_replay_is_duplicate_and_changed_payload_conflicts - src.ingestion.canonical_writer.CanonicalWriteError: PERSISTENCE_FAILED
FAILED src/tests/test_historical_v9_recovery_lineage.py::test_historical_v9_metadata_lineage_continues_forward_without_losing_columns - AssertionError: assert [(10, 'canoni...acy_v9'), ...] == [(10, 'canoni...acy_v9'), ...]
FAILED src/tests/test_historical_v9_recovery_lineage.py::test_clean_install_lineage_includes_company_template_catalog - AssertionError: assert (17, 'shared_...mplate_scope') == (17, 'canonic...er_legacy_v9')
FAILED src/tests/test_stage1_database_integrity.py::test_migration_reaches_version_ten_without_forecast_tables_and_is_idempotent - assert [1, 2, 3, 4, 5, 6, ...] == [1, 2, 3, 4, 5, 6, ...]
FAILED src/tests/test_stage1_database_integrity.py::test_version_seven_upgrade_removes_only_legacy_forecast_tables_and_rows - assert [1, 2, 3, 4, 5, 6, ...] == [1, 2, 3, 4, 5, 6, ...]
FAILED src/tests/test_stage1_rules.py::test_migration_runner_upgrades_empty_database_and_is_idempotent - assert [1, 2, 3, 4, 5, 6, ...] == [1, 2, 3, 4, 5, 6, ...]
FAILED src/tests/test_task017_model_constraints.py::test_runner_empty_upgrade_repeated_upgrade_and_single_history_entries - assert [1, 2, 3, 4, 5, 6, ...] == [1, 2, 3, 4, 5, 6, ...]
7 failed, 2278 passed in 49.71s