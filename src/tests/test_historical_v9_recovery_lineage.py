"""Migration lineage tests for historical v9 recovery.

All tests use disposable SQLite databases. No configured application database is used.
"""

import pytest
from sqlalchemy import create_engine, inspect, text

from src.migrations import runner as migration_runner
from src.migrations.runner import MigrationRunner
from src.models.forecast import LegacyForecastBase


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
    legacy_migrations = tuple(migration_runner._legacy_v9_recovery_migration_list())
    # Stop at historical-v9 version 18 so the following version-19 removal
    # is exercised against actual Forecast output tables and rows.
    monkeypatch.setattr(
        migration_runner, "_legacy_v9_recovery_migration_list",
        lambda: legacy_migrations[:9],
    )
    assert MigrationRunner(engine).upgrade() == 18

    LegacyForecastBase.metadata.create_all(bind=engine, tables=[
        LegacyForecastBase.metadata.tables["forecast_versions"],
        LegacyForecastBase.metadata.tables["forecast_input_refs"],
    ])
    with engine.begin() as connection:
        connection.exec_driver_sql(
            "CREATE TABLE lineage_rehearsal_sentinel (sentinel_key TEXT PRIMARY KEY, sentinel_value TEXT NOT NULL)"
        )
        connection.execute(text(
            "INSERT INTO lineage_rehearsal_sentinel(sentinel_key,sentinel_value) "
            "VALUES ('historical-v9','preserve-through-v20')"
        ))
        connection.execute(text(
            "INSERT INTO forecast_versions "
            "(company_id, forecast_period_id, forecast_horizon, scenario, "
            "version_number, forecast_timestamp, data_cutoff_datetime, "
            "model_version, forecast_method, data_quality, baseline_method, industry_code) "
            "VALUES (1, 1, '12M', 'BASE', 1, '2026-01-01', '2025-12-31', "
            "'V1', 'lineage-test', 'VALID', 'lineage-test', 'TEST')"
        ))
        forecast_id = connection.execute(text(
            "SELECT forecast_version_id FROM forecast_versions"
        )).scalar_one()
        connection.execute(text(
            "INSERT INTO forecast_input_refs(forecast_version_id,fact_key) "
            "VALUES (:forecast_id,'REVENUE')"
        ), {"forecast_id": forecast_id})

    monkeypatch.setattr(
        migration_runner, "_legacy_v9_recovery_migration_list",
        lambda: legacy_migrations,
    )
    assert MigrationRunner(engine).upgrade() == 31
    assert MigrationRunner(engine).upgrade() == 31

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
        assert connection.execute(text(
            "SELECT sentinel_value FROM lineage_rehearsal_sentinel "
            "WHERE sentinel_key='historical-v9'"
        )).scalar_one() == "preserve-through-v20"
        assert not ({"forecast_versions", "forecast_input_refs"} & set(inspect(connection).get_table_names()))

    assert ledger[8] == (9, "codal_excel_source_metadata")
    assert ledger[9:] == [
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
        (20, "nullable_check_integrity_guards_after_legacy_v9"),
        (21, "migration_2_foreign_key_retrofit_after_legacy_v9"),
        (22, "industry_catalog_seed_history_after_legacy_v9"),
        (23, "manual_share_observation_audit_after_legacy_v9"),
        (24, "versioned_feed_profile_catalog_after_legacy_v9"),
        (25, "market_csv_source_columns_after_legacy_v9"),
        (26, "market_daily_correction_workflow_after_legacy_v9"),
        (27, "application_user_authentication_after_legacy_v9"),
        (28, "historical_share_effective_dates_before_onboarding_after_legacy_v9"),
        (29, "ingestion_actor_attribution_after_legacy_v9"),
        (30, "application_user_admin_editable_identity_after_legacy_v9"),
        (31, "market_industry_extraction_state_after_legacy_v9"),
    ]
    assert {"source_sheet", "source_column_header"}.issubset(raw_columns)
    assert {
        "canonical_approvals",
        "canonical_fact_provenance",
        "canonical_share_observations",
        "company_software_lifecycle",
    }.issubset(set(inspect(engine).get_table_names()))
    assert {"canonical_report_types", "company_table_template_version", "template_layout_node"}.issubset(
        set(inspect(engine).get_table_names()))
    canonical_version_columns = {c["name"] for c in inspect(engine).get_columns("canonical_report_versions")}
    assert "template_version_id" in canonical_version_columns
    with engine.connect() as connection:
        catalog_triggers = set(connection.execute(text(
            "SELECT name FROM sqlite_master WHERE type='trigger'"
        )).scalars())
    assert {
        "trg_template_node_parent_insert",
        "trg_template_node_parent_update",
        "trg_template_header_binding_insert",
        "trg_template_header_binding_update",
        "trg_template_version_immutable",
        "trg_template_parent_bounds_update",
        "trg_template_span_no_overlap_insert",
        "trg_template_span_body_insert",
        "trg_template_span_slot_insert",
        "trg_template_span_cross_node_insert",
        "trg_template_span_cross_node_update",
        "trg_template_body_range_update_guard",
        "trg_template_body_range_delete_guard",
        "trg_template_slot_span_update_guard",
        "trg_template_slot_span_delete_guard",
        "trg_template_header_binding_update_guard",
        "trg_template_header_binding_delete_guard",
        "trg_canonical_fact_conversion_policy_insert",
        "trg_canonical_fact_conversion_policy_update",
    }.issubset(catalog_triggers)
    engine.dispose()


def test_unknown_historical_v9_lineage_fails_closed(tmp_path, monkeypatch):
    engine = create_engine(f"sqlite:///{tmp_path / 'unknown_v9.sqlite'}")
    current = tuple(migration_runner._migration_list())
    monkeypatch.setattr(migration_runner, "_migration_list", lambda: current[:8])
    assert MigrationRunner(engine).upgrade() == 8
    with engine.begin() as connection:
        connection.execute(text(
            "INSERT INTO schema_migrations(version,name,applied_at) "
            "VALUES (9,'unrecognized_migration','2026-11-07 11:15:36')"
        ))

    monkeypatch.setattr(migration_runner, "_migration_list", lambda: current)
    with pytest.raises(RuntimeError, match="Migration 9 history is unknown"):
        MigrationRunner(engine).upgrade()

    with engine.connect() as connection:
        assert connection.execute(text(
            "SELECT MAX(version) FROM schema_migrations"
        )).scalar_one() == 9
    engine.dispose()


def test_clean_install_lineage_includes_company_template_catalog(tmp_path):
    engine = create_engine(f"sqlite:///{tmp_path / 'clean.sqlite'}")
    assert MigrationRunner(engine).upgrade() == 30
    first_ledger = None
    with engine.connect() as connection:
        first_ledger = connection.execute(text(
            "SELECT version,name FROM schema_migrations ORDER BY version"
        )).all()
    assert MigrationRunner(engine).upgrade() == 30
    with engine.connect() as connection:
        ledger = connection.execute(text(
            "SELECT version,name FROM schema_migrations ORDER BY version"
        )).all()
    assert ledger[19] == (20, "migration_2_foreign_key_retrofit")
    assert ledger[28] == (29, "application_user_admin_editable_identity")
    assert ledger[29] == (30, "market_industry_extraction_state")
    assert len(ledger) == 30
    assert [version for version, _name in ledger] == list(range(1, 31))
    assert ledger[:13] == first_ledger[:13]
    assert {"canonical_report_types", "company_table_template_version", "template_layout_node"}.issubset(
        set(inspect(engine).get_table_names()))
    with engine.connect() as connection:
        catalog_triggers = set(connection.execute(text(
            "SELECT name FROM sqlite_master WHERE type='trigger'"
        )).scalars())
    assert {
        "trg_template_node_parent_insert",
        "trg_template_node_parent_update",
        "trg_template_header_binding_insert",
        "trg_template_header_binding_update",
        "trg_template_version_immutable",
        "trg_template_parent_bounds_update",
        "trg_template_span_no_overlap_insert",
        "trg_template_span_body_insert",
        "trg_template_span_slot_insert",
        "trg_template_span_cross_node_insert",
        "trg_template_span_cross_node_update",
        "trg_template_body_range_update_guard",
        "trg_template_body_range_delete_guard",
        "trg_template_slot_span_update_guard",
        "trg_template_slot_span_delete_guard",
        "trg_template_header_binding_update_guard",
        "trg_template_header_binding_delete_guard",
        "trg_canonical_fact_conversion_policy_insert",
        "trg_canonical_fact_conversion_policy_update",
    }.issubset(catalog_triggers)
    engine.dispose()


def test_template_catalog_preflight_rolls_back_unsupported_report_type(tmp_path, monkeypatch):
    engine = create_engine(f"sqlite:///{tmp_path / 'unsupported_report_type.sqlite'}")
    migrations = tuple(migration_runner._migration_list())
    monkeypatch.setattr(migration_runner, "_migration_list", lambda: migrations[:12])
    assert MigrationRunner(engine).upgrade() == 12
    with engine.begin() as connection:
        connection.execute(text(
            "INSERT INTO canonical_reports(external_report_id,company_id,report_type_id,title,created_at) "
            "VALUES ('legacy-report',1,'LEGACY_UNKNOWN','Legacy','2026-01-01 00:00:00')"
        ))
    monkeypatch.setattr(migration_runner, "_migration_list", lambda: migrations)
    with pytest.raises(RuntimeError, match="TEMPLATE_CATALOG_PREFLIGHT_UNSUPPORTED_REPORT_TYPE"):
        MigrationRunner(engine).upgrade()
    assert MigrationRunner(engine).current_version() == 12
    assert "canonical_report_types" not in inspect(engine).get_table_names()
    engine.dispose()


def test_clean_lineage_rejects_missing_intermediate_migration_before_applying(tmp_path):
    engine = create_engine(f"sqlite:///{tmp_path / 'clean_gap.sqlite'}")
    runner = MigrationRunner(engine)
    assert runner.upgrade() == 30
    with engine.begin() as connection:
        connection.execute(text("DELETE FROM schema_migrations WHERE version=7"))

    with pytest.raises(RuntimeError, match="MIGRATION_HISTORY_NOT_EXACT_PREFIX"):
        runner.upgrade()

    with engine.connect() as connection:
        versions = connection.execute(text(
            "SELECT version FROM schema_migrations ORDER BY version"
        )).scalars().all()
    assert versions == [1, 2, 3, 4, 5, 6, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30]
    engine.dispose()


def test_historical_v9_lineage_rejects_pre_v9_gap_before_applying(tmp_path, monkeypatch):
    engine = create_engine(f"sqlite:///{tmp_path / 'historical_v9_gap.sqlite'}")
    clean_migrations = tuple(migration_runner._migration_list())
    legacy_migrations = tuple(migration_runner._legacy_v9_recovery_migration_list())
    monkeypatch.setattr(
        migration_runner, "_migration_list", lambda: clean_migrations[:8]
    )
    assert MigrationRunner(engine).upgrade() == 8
    with engine.begin() as connection:
        connection.execute(text(
            "INSERT INTO schema_migrations(version,name,applied_at) "
            "VALUES (9,'codal_excel_source_metadata','2026-12-16 00:00:00')"
        ))

    monkeypatch.setattr(
        migration_runner, "_migration_list", lambda: clean_migrations
    )
    monkeypatch.setattr(
        migration_runner, "_legacy_v9_recovery_migration_list",
        lambda: legacy_migrations[:5],
    )
    assert MigrationRunner(engine).upgrade() == 14

    with engine.begin() as connection:
        connection.execute(text("DELETE FROM schema_migrations WHERE version=4"))
    monkeypatch.setattr(
        migration_runner, "_legacy_v9_recovery_migration_list",
        lambda: legacy_migrations,
    )
    with pytest.raises(RuntimeError, match="MIGRATION_HISTORY_NOT_EXACT_PREFIX"):
        MigrationRunner(engine).upgrade()

    with engine.connect() as connection:
        assert connection.execute(text(
            "SELECT MAX(version) FROM schema_migrations"
        )).scalar_one() == 14
        assert connection.execute(text(
            "SELECT COUNT(*) FROM schema_migrations WHERE version=4"
        )).scalar_one() == 0
    engine.dispose()


def test_forged_legacy_baseline_marker_without_schema_is_rejected(tmp_path):
    engine = create_engine(f"sqlite:///{tmp_path / 'forged_legacy_baseline.sqlite'}")
    with engine.begin() as connection:
        connection.exec_driver_sql(
            "CREATE TABLE schema_migrations ("
            "version INTEGER PRIMARY KEY, name VARCHAR(200) NOT NULL, applied_at DATETIME NOT NULL)"
        )
        connection.execute(text(
            "INSERT INTO schema_migrations(version,name,applied_at) "
            "VALUES (1,'legacy_baseline','2026-12-16 00:00:00')"
        ))

    with pytest.raises(RuntimeError, match="legacy_baseline has no matching pre-existing schema"):
        MigrationRunner(engine).upgrade()

    with engine.connect() as connection:
        assert connection.execute(text(
            "SELECT version,name FROM schema_migrations"
        )).all() == [(1, "legacy_baseline")]
    engine.dispose()
