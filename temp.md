PS D:\winprojects\analyzer-pr32-test> git grep -n -E "create_all|upgrade|DATABASE_URL|ANALYZER_ENV" -- src
src/api/routes/auth.py:73:    allow_short_password = os.environ.get("ANALYZER_ENV", "development").strip().lower() in {"development", "test"}
src/api/routes/users.py:107:            allow_short_password=os.environ.get("ANALYZER_ENV", "development").strip().lower() in {"development", "test"},
src/core/database.py:12:DATABASE_URL = "sqlite:///./tehran_stock.db"
src/core/database.py:15:    DATABASE_URL,
src/migrations/runner.py:107:    Base.metadata.create_all(
src/migrations/runner.py:131:    Base.metadata.create_all(bind=engine, tables=[
src/migrations/runner.py:140:    Base.metadata.create_all(bind=engine, tables=[
src/migrations/runner.py:190:    LegacyForecastBase.metadata.create_all(bind=engine, tables=[
src/migrations/runner.py:444:    Base.metadata.create_all(bind=engine, tables=[Base.metadata.tables[name] for name in tables])
src/migrations/runner.py:562:    Base.metadata.create_all(bind=engine, tables=[
src/migrations/runner.py:643:        Base.metadata.create_all(bind=connection, tables=tables)
src/migrations/runner.py:1556:    Base.metadata.create_all(
src/migrations/runner.py:1577:    Base.metadata.create_all(bind=connection, tables=[
src/migrations/runner.py:1586:    Base.metadata.create_all(bind=connection, tables=[
src/migrations/runner.py:1625:    LegacyForecastBase.metadata.create_all(bind=connection, tables=[
src/migrations/runner.py:1638:    Base.metadata.create_all(bind=connection, tables=[
src/migrations/runner.py:1897:    Base.metadata.create_all(bind=connection, tables=[Base.metadata.tables[name] for name in tables])
src/migrations/runner.py:2125:        Base.metadata.create_all(bind=connection, tables=tables)
src/migrations/runner.py:2798:    Base.metadata.create_all(bind=connection, tables=[
src/migrations/runner.py:2864:    Base.metadata.create_all(bind=connection, tables=[
src/migrations/runner.py:3177:    Base.metadata.create_all(bind=connection, tables=[
src/migrations/runner.py:3280:    Base.metadata.create_all(bind=connection, tables=tables)
src/migrations/runner.py:3423:    def upgrade(self) -> int:
src/migrations/runner.py:3437:                "Migration 9 history is unknown; refusing to reinterpret or upgrade this database."
src/models/forecast.py:28:# to create_all and remain owned by the active application Base.
src/scripts/compare_database_schema_v1_v8.py:27:        (isinstance(n, ast.Assign) and any(isinstance(t, ast.Name) and t.id == "DATABASE_URL" for t in n.targets)) or
src/scripts/compare_database_schema_v1_v8.py:28:        (isinstance(n, ast.AnnAssign) and isinstance(n.target, ast.Name) and n.target.id == "DATABASE_URL")]
src/scripts/compare_database_schema_v1_v8.py:29:    if len(nodes) != 1: raise RuntimeError("Expected one static DATABASE_URL assignment.")
src/scripts/compare_database_schema_v1_v8.py:31:    except (TypeError, ValueError) as exc: raise RuntimeError("DATABASE_URL must be a literal.") from exc
src/scripts/compare_database_schema_v1_v8.py:32:    if not isinstance(value, str): raise RuntimeError("DATABASE_URL is not a string.")
src/scripts/compare_database_schema_v1_v8.py:38:        raise RuntimeError("DATABASE_URL must name a SQLite file.")
src/scripts/init_db.py:6:# Import all models so SQLAlchemy registers every table before create_all().
src/scripts/init_db.py:37:    Base.metadata.create_all(bind=engine, tables=tables)
src/scripts/inspect_company_industry_state.py:42:            isinstance(target, ast.Name) and target.id == "DATABASE_URL"
src/scripts/inspect_company_industry_state.py:49:            and node.target.id == "DATABASE_URL"
src/scripts/inspect_company_industry_state.py:53:        raise RuntimeError("Expected exactly one static DATABASE_URL assignment.")
src/scripts/inspect_company_industry_state.py:57:        raise RuntimeError("DATABASE_URL must be a literal string.") from exc
src/scripts/inspect_company_industry_state.py:59:        raise RuntimeError("DATABASE_URL is not a string.")
src/scripts/inspect_company_industry_state.py:67:        raise RuntimeError("DATABASE_URL_MALFORMED") from exc
src/scripts/inspect_company_industry_state.py:69:        raise RuntimeError("Configured DATABASE_URL is not a SQLite URL.")
src/scripts/inspect_database_migration_state.py:6:This script reads DATABASE_URL as a static string assignment from
src/scripts/inspect_database_migration_state.py:135:            isinstance(target, ast.Name) and target.id == "DATABASE_URL"
src/scripts/inspect_database_migration_state.py:141:              and node.target.id == "DATABASE_URL"):
src/scripts/inspect_database_migration_state.py:144:        raise RuntimeError("Expected exactly one static DATABASE_URL assignment.")
src/scripts/inspect_database_migration_state.py:148:        raise RuntimeError("DATABASE_URL must be a literal string for safe inspection.") from exc
src/scripts/inspect_database_migration_state.py:150:        raise RuntimeError("DATABASE_URL is not a string.")
src/scripts/inspect_database_migration_state.py:158:        raise RuntimeError("DATABASE_URL_MALFORMED") from exc
src/scripts/inspect_database_migration_state.py:160:        raise RuntimeError("Configured DATABASE_URL is not a SQLite URL.")
src/scripts/manage_users.py:24:    MigrationRunner(engine).upgrade()
src/scripts/migrate_db.py:7:@service_operation("cli.migrate_db.upgrade_schema")
src/scripts/migrate_db.py:8:def upgrade_database() -> int:
src/scripts/migrate_db.py:9:    return MigrationRunner(engine).upgrade()
src/scripts/migrate_db.py:16:        version = upgrade_database()
src/scripts/migrate_db.py:20:    print(f"Database schema upgraded to version {version}.")
src/scripts/recover_historical_v9_database.py:174:        final_version = MigrationRunner(engine).upgrade()
src/scripts/rehearse_sqlite_migration_candidate.py:107:        final_version = MigrationRunner(engine).upgrade()
src/scripts/run_staging_migrations_9_11.py:4:This utility never calls MigrationRunner.upgrade() and never opens the source or
src/scripts/run_staging_migrations_9_11.py:234:    # Absolute URL only; no dependency on process CWD or DATABASE_URL.
src/scripts/run_staging_migrations_9_11.py:340:    # Import after establishing repo root; no app DATABASE_URL is read.
src/scripts/run_staging_migrations_9_12.py:4:This utility never calls MigrationRunner.upgrade() and never opens the source or
src/scripts/run_staging_migrations_9_12.py:237:    # Absolute URL only; no dependency on process CWD or DATABASE_URL.
src/scripts/run_staging_migrations_9_12.py:357:    # Import after establishing repo root; no app DATABASE_URL is read.
src/tests/test_api_auth.py:22:    assert MigrationRunner(engine).upgrade() == 30
src/tests/test_api_companies.py:23:    assert MigrationRunner(engine).upgrade() == 30
src/tests/test_api_market_extraction.py:26:    assert MigrationRunner(engine).upgrade() == 30
src/tests/test_api_users_shares.py:23:    assert MigrationRunner(engine).upgrade() == 30
src/tests/test_authentication.py:17:    assert MigrationRunner(engine).upgrade() == 30
src/tests/test_canonical_share_history.py:23:    MigrationRunner(engine).upgrade()
src/tests/test_canonical_share_history.py:310:    # Migration 11 creates the canonical share store; upgrade() continues to
src/tests/test_canonical_share_history.py:312:    assert MigrationRunner(engine).upgrade() == 30
src/tests/test_canonical_share_history.py:462:    MigrationRunner(empty_engine).upgrade()
src/tests/test_canonical_writer.py:64:    assert MigrationRunner(engine).upgrade() == 30
src/tests/test_canonical_writer.py:385:    assert MigrationRunner(engine).upgrade() == 30
src/tests/test_canonical_writer.py:395:    assert MigrationRunner(engine).upgrade() == 8
src/tests/test_canonical_writer.py:400:    assert MigrationRunner(engine).upgrade() == 30
src/tests/test_canonical_writer.py:414:    assert MigrationRunner(engine).upgrade() == 8
src/tests/test_canonical_writer.py:425:        MigrationRunner(engine).upgrade()
src/tests/test_canonical_writer.py:441:    assert MigrationRunner(engine).upgrade() == 8
src/tests/test_canonical_writer.py:449:    assert MigrationRunner(engine).upgrade() == 31
src/tests/test_canonical_writer.py:476:    assert MigrationRunner(engine).upgrade() == 30
src/tests/test_canonical_writer.py:492:    assert MigrationRunner(engine).upgrade() == 9
src/tests/test_canonical_writer.py:502:        MigrationRunner(engine).upgrade()
src/tests/test_codal_extraction.py:47:    Base.metadata.create_all(engine)
src/tests/test_codal_extraction.py:48:    MigrationRunner(engine).upgrade()
src/tests/test_codal_extraction.py:539:    Base.metadata.create_all(engine)
src/tests/test_codal_extraction.py:540:    MigrationRunner(engine).upgrade()
src/tests/test_company_csv_import.py:20:    assert MigrationRunner(engine).upgrade() == 30
src/tests/test_company_fiscal_calendar.py:43:    Base.metadata.create_all(engine, tables=tables)
src/tests/test_company_fiscal_calendar_service.py:37:    Base.metadata.create_all(engine, tables=tables)
src/tests/test_excel_adapter.py:69:    Base.metadata.create_all(engine, tables=[t for t in Base.metadata.sorted_tables if t.name in needed])
src/tests/test_feed_profile_fx_ingestion.py:23:    Base.metadata.create_all(engine)
src/tests/test_feed_profile_market_ingestion.py:26:    Base.metadata.create_all(engine)
src/tests/test_feed_profile_migration.py:18:        assert MigrationRunner(engine).upgrade() == 30
src/tests/test_feed_profile_migration.py:44:        assert MigrationRunner(engine).upgrade() == 30
src/tests/test_feed_profile_migration.py:131:        assert MigrationRunner(engine).upgrade() == 30
src/tests/test_historical_v9_recovery_lineage.py:21:    assert MigrationRunner(engine).upgrade() == 8
src/tests/test_historical_v9_recovery_lineage.py:42:    assert MigrationRunner(engine).upgrade() == 18
src/tests/test_historical_v9_recovery_lineage.py:44:    LegacyForecastBase.metadata.create_all(bind=engine, tables=[
src/tests/test_historical_v9_recovery_lineage.py:76:    assert MigrationRunner(engine).upgrade() == 31
src/tests/test_historical_v9_recovery_lineage.py:77:    assert MigrationRunner(engine).upgrade() == 31
src/tests/test_historical_v9_recovery_lineage.py:163:    assert MigrationRunner(engine).upgrade() == 8
src/tests/test_historical_v9_recovery_lineage.py:172:        MigrationRunner(engine).upgrade()
src/tests/test_historical_v9_recovery_lineage.py:183:    assert MigrationRunner(engine).upgrade() == 30
src/tests/test_historical_v9_recovery_lineage.py:189:    assert MigrationRunner(engine).upgrade() == 30
src/tests/test_historical_v9_recovery_lineage.py:234:    assert MigrationRunner(engine).upgrade() == 12
src/tests/test_historical_v9_recovery_lineage.py:242:        MigrationRunner(engine).upgrade()
src/tests/test_historical_v9_recovery_lineage.py:251:    assert runner.upgrade() == 30
src/tests/test_historical_v9_recovery_lineage.py:256:        runner.upgrade()
src/tests/test_historical_v9_recovery_lineage.py:273:    assert MigrationRunner(engine).upgrade() == 8
src/tests/test_historical_v9_recovery_lineage.py:287:    assert MigrationRunner(engine).upgrade() == 14
src/tests/test_historical_v9_recovery_lineage.py:296:        MigrationRunner(engine).upgrade()
src/tests/test_historical_v9_recovery_lineage.py:321:        MigrationRunner(engine).upgrade()
src/tests/test_industry_seed.py:20:    Base.metadata.create_all(bind=engine, tables=tables)
src/tests/test_industry_seed.py:204:    Base.metadata.create_all(
src/tests/test_ingestion_fx.py:24:    Base.metadata.create_all(engine)
src/tests/test_ingestion_fx.py:26:    runner.upgrade()
src/tests/test_ingestion_fx.py:283:    version = runner.upgrade()
src/tests/test_ingestion_fx.py:287:    assert runner.upgrade() == version
src/tests/test_ingestion_ohlc.py:24:    Base.metadata.create_all(engine)
src/tests/test_ingestion_ohlc.py:317:    Base.metadata.create_all(engine)
src/tests/test_ingestion_ohlc.py:319:    version = runner.upgrade()
src/tests/test_ingestion_ohlc.py:327:    # Idempotent: second upgrade stays at same version
src/tests/test_ingestion_ohlc.py:328:    assert runner.upgrade() == version
src/tests/test_market_acquisition.py:23:    Base.metadata.create_all(
src/tests/test_market_acquisition.py:97:    Base.metadata.create_all(
src/tests/test_market_acquisition.py:142:    Base.metadata.create_all(
src/tests/test_market_acquisition.py:193:    Base.metadata.create_all(
src/tests/test_market_daily_correction.py:32:    assert MigrationRunner(engine).upgrade() == 30
src/tests/test_market_extraction_persistence.py:46:    Base.metadata.create_all(engine, tables=TABLES)
src/tests/test_market_fx_atomic_ingestion.py:21:    Base.metadata.create_all(engine)
src/tests/test_market_history_query.py:28:    Base.metadata.create_all(engine)
src/tests/test_migration_12_constraints.py:14:    assert MigrationRunner(engine).upgrade() == 30
src/tests/test_migration_12_constraints.py:96:    assert MigrationRunner(engine).upgrade() == 11
src/tests/test_migration_12_constraints.py:110:        MigrationRunner(engine).upgrade()
src/tests/test_migration_12_constraints.py:122:    assert MigrationRunner(engine).upgrade() == 11
src/tests/test_migration_12_constraints.py:130:        MigrationRunner(engine).upgrade()
src/tests/test_migration_12_constraints.py:255:    assert MigrationRunner(engine).upgrade() == 11
src/tests/test_migration_12_constraints.py:265:    assert MigrationRunner(engine).upgrade() == 30
src/tests/test_migration_12_constraints.py:266:    assert MigrationRunner(engine).upgrade() == 30
src/tests/test_migration_2_foreign_key_retrofit.py:227: assert MigrationRunner(clean_engine).upgrade() == 20
src/tests/test_migration_2_foreign_key_retrofit.py:237:    assert MigrationRunner(clean_engine).upgrade() == 30
src/tests/test_migration_2_foreign_key_retrofit.py:242:    assert MigrationRunner(clean_engine).upgrade() == 30
src/tests/test_migration_2_foreign_key_retrofit.py:250:    assert MigrationRunner(legacy_engine).upgrade() == 8
src/tests/test_migration_2_foreign_key_retrofit.py:261:    assert MigrationRunner(legacy_engine).upgrade() == 31
src/tests/test_migration_2_foreign_key_retrofit.py:276:    assert MigrationRunner(legacy_engine).upgrade() == 31
src/tests/test_rehearse_sqlite_migration_candidate.py:23:        assert MigrationRunner(engine).upgrade() == 30
src/tests/test_rehearse_sqlite_migration_candidate.py:44:    assert MigrationRunner(engine).upgrade() == 8
src/tests/test_rehearse_sqlite_migration_candidate.py:70:    assert MigrationRunner(engine).upgrade() == 13
src/tests/test_rehearse_sqlite_migration_candidate.py:113:        assert MigrationRunner(engine).upgrade() == 30
src/tests/test_rehearse_sqlite_migration_candidate.py:128:        assert MigrationRunner(engine).upgrade() == 30
src/tests/test_schema_integrity_parity.py:143:    assert MigrationRunner(clean_engine).upgrade() == 30
src/tests/test_schema_integrity_parity.py:145:    _upgrade_historical_v9_for_f02(historical_engine, monkeypatch)
src/tests/test_schema_integrity_parity.py:182:def _upgrade_historical_v9(engine, monkeypatch):
src/tests/test_schema_integrity_parity.py:185:    assert MigrationRunner(engine).upgrade() == 8
src/tests/test_schema_integrity_parity.py:198:    assert MigrationRunner(engine).upgrade() == 31
src/tests/test_schema_integrity_parity.py:208:        assert MigrationRunner(engine).upgrade() == 30
src/tests/test_schema_integrity_parity.py:210:        _upgrade_historical_v9(engine, monkeypatch)
src/tests/test_schema_integrity_parity.py:281:def _upgrade_historical_v9_for_f02(engine, monkeypatch):
src/tests/test_schema_integrity_parity.py:284:    assert MigrationRunner(engine).upgrade() == 8
src/tests/test_schema_integrity_parity.py:297:    assert MigrationRunner(engine).upgrade() == 31
src/tests/test_schema_integrity_parity.py:306:        Base.metadata.create_all(engine)
src/tests/test_schema_integrity_parity.py:309:        assert MigrationRunner(engine).upgrade() == 30
src/tests/test_schema_integrity_parity.py:311:        _upgrade_historical_v9_for_f02(engine, monkeypatch)
src/tests/test_stage1_database_architecture.py:23:    Base.metadata.create_all(bind=engine)
src/tests/test_stage1_database_integrity.py:35:    assert runner.upgrade() == 30
src/tests/test_stage1_database_integrity.py:36:    assert runner.upgrade() == 30
src/tests/test_stage1_database_integrity.py:62:    assert runner.upgrade() == 17
src/tests/test_stage1_database_integrity.py:64:    LegacyForecastBase.metadata.create_all(bind=engine, tables=[
src/tests/test_stage1_database_integrity.py:97:    assert runner.upgrade() == 30
src/tests/test_stage1_database_integrity.py:98:    assert runner.upgrade() == 30
src/tests/test_stage1_database_integrity.py:112:    Base.metadata.create_all(bind=engine)
src/tests/test_stage1_database_integrity.py:118:def test_version_seven_upgrade_removes_only_legacy_forecast_tables_and_rows():
src/tests/test_stage1_database_integrity.py:120:    Base.metadata.create_all(bind=engine)
src/tests/test_stage1_database_integrity.py:121:    LegacyForecastBase.metadata.create_all(bind=engine)
src/tests/test_stage1_database_integrity.py:142:    assert runner.upgrade() == 30
src/tests/test_stage1_database_integrity.py:143:    assert runner.upgrade() == 30
src/tests/test_stage1_database_integrity.py:161:    assert runner.upgrade() == 30
src/tests/test_stage1_database_integrity.py:187:    LegacyForecastBase.metadata.create_all(bind=engine)
src/tests/test_stage1_database_integrity.py:200:    assert runner.upgrade() == 31
src/tests/test_stage1_database_integrity.py:201:    assert runner.upgrade() == 31
src/tests/test_stage1_database_integrity.py:228:    LegacyForecastBase.metadata.create_all(bind=engine, tables=[
src/tests/test_stage1_database_integrity.py:281:    LegacyForecastBase.metadata.create_all(bind=engine, tables=[
src/tests/test_stage1_database_integrity.py:300:    Base.metadata.create_all(bind=engine)
src/tests/test_stage1_database_integrity.py:307:    Base.metadata.create_all(bind=engine)
src/tests/test_stage1_rules.py:49:    Base.metadata.create_all(bind=test_engine)
src/tests/test_stage1_rules.py:358:def test_migration_runner_upgrades_empty_database_and_is_idempotent():
src/tests/test_stage1_rules.py:362:    assert runner.upgrade() == 30
src/tests/test_stage1_rules.py:366:    assert runner.upgrade() == 30
src/tests/test_stage1_rules.py:382:        runner.upgrade()
src/tests/test_stage5_forecast.py:880:    MigrationRunner(engine).upgrade()
src/tests/test_stage5_forecast.py:1377:        MigrationRunner(engine).upgrade()
src/tests/test_stage789_service_interface.py:50:    Base.metadata.create_all(engine)
src/tests/test_stage7_valuation.py:25:    Base.metadata.create_all(engine)
src/tests/test_stage8_market_service.py:37:    Base.metadata.create_all(engine)
src/tests/test_task001_compiled_metadata_parity.py:4:- metadata: Base.metadata.create_all()
src/tests/test_task001_compiled_metadata_parity.py:20:def _upgrade_historical_v9(engine, monkeypatch):
src/tests/test_task001_compiled_metadata_parity.py:25:    assert MigrationRunner(engine).upgrade() == 8
src/tests/test_task001_compiled_metadata_parity.py:46:    assert MigrationRunner(engine).upgrade() == 31
src/tests/test_task001_compiled_metadata_parity.py:239:        assert MigrationRunner(clean_engine).upgrade() == 30
src/tests/test_task001_compiled_metadata_parity.py:240:        _upgrade_historical_v9(historical_engine, monkeypatch)
src/tests/test_task001_compiled_metadata_parity.py:258:        assert MigrationRunner(engine).upgrade() == 30
src/tests/test_task001_compiled_metadata_parity.py:269:        _upgrade_historical_v9(engine, monkeypatch)
src/tests/test_task001_compiled_metadata_parity.py:280:        Base.metadata.create_all(engine)
src/tests/test_task001_compiled_metadata_parity.py:449:        assert MigrationRunner(engines["clean"]).upgrade() == 30
src/tests/test_task001_compiled_metadata_parity.py:450:        _upgrade_historical_v9(engines["historical_v9"], monkeypatch)
src/tests/test_task001_compiled_metadata_parity.py:619:        assert MigrationRunner(engines["clean"]).upgrade() == 30
src/tests/test_task001_compiled_metadata_parity.py:620:        _upgrade_historical_v9(engines["historical_v9"], monkeypatch)
src/tests/test_task017_model_constraints.py:34:    Base.metadata.create_all(engine)
src/tests/test_task017_model_constraints.py:218:        assert MigrationRunner(engine).upgrade() == 30
src/tests/test_task017_model_constraints.py:224:        assert MigrationRunner(engine).upgrade() == 8
src/tests/test_task017_model_constraints.py:237:        assert MigrationRunner(engine).upgrade() == 31
src/tests/test_task017_model_constraints.py:310:def test_runner_empty_upgrade_repeated_upgrade_and_single_history_entries(tmp_path):
src/tests/test_task017_model_constraints.py:313:    assert runner.upgrade() == runner.upgrade() == 30
src/tests/test_task017_model_constraints.py:324:    assert MigrationRunner(db).upgrade() == 30
src/tests/test_task017_model_constraints.py:331:    Base.metadata.create_all(db)
src/tests/test_task017_model_constraints.py:349:        MigrationRunner(db).upgrade()
src/tests/test_task017_model_constraints.py:361:        MigrationRunner(engine).upgrade()
src/tests/test_template_catalog_repository.py:42:    MigrationRunner(engine).upgrade()
src/tests/test_template_catalog_repository.py:106:    assert MigrationRunner(engine).upgrade() == 8
src/tests/test_template_catalog_repository.py:112:    assert MigrationRunner(engine).upgrade() == 31
src/tests/test_template_catalog_repository.py:139:    assert MigrationRunner(engine).upgrade() == 30
src/tests/test_template_catalog_repository.py:228:    assert MigrationRunner(engine).upgrade() == 30
src/tests/test_template_catalog_repository.py:1268:    assert MigrationRunner(engine).upgrade() == 16
src/tests/test_template_catalog_repository.py:1320:    assert runner.upgrade() == 30
src/tests/test_template_catalog_repository.py:1321:    assert runner.upgrade() == 30
src/ui/account_settings.py:27:        development = os.environ.get("ANALYZER_ENV", "development").strip().lower() in {"development", "test"}
src/ui/application.py:213:        database_environment = os.environ.get("ANALYZER_ENV", "development").strip().lower()
(END)