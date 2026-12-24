import sqlite3

from src.scripts.inspect_database_migration_state import (
    _classify_migration_lineage,
    _print_ledger,
)


def test_inspector_classifies_clean_migration_lineage_without_false_positives():
    ledger = [
        (1, "baseline_schema", "2026-01-01"),
        (2, "mapping_and_derived_schema", "2026-01-01"),
        (3, "normalized_fact_multi_source_provenance", "2026-01-01"),
        (4, "one_current_report_version", "2026-01-01"),
        (5, "market_daily_jalali_components", "2026-01-01"),
        (6, "fx_rates_jalali_components", "2026-01-01"),
        (7, "forecast_version_repository", "2026-01-01"),
        (8, "remove_forecast_output_persistence", "2026-01-01"),
        (9, "canonical_jalali_excel_writer", "2026-01-01"),
        (10, "market_fx_approval_scope_schema", "2026-01-01"),
        (11, "canonical_share_history", "2026-01-01"),
        (12, "valid_jalali_and_derived_input_guards", "2026-01-01"),
        (13, "company_report_template_catalog", "2026-01-01"),
        (14, "template_catalog_guard_hardening", "2026-01-01"),
        (15, "template_catalog_mutation_hardening", "2026-01-01"),
        (16, "canonical_value_conversion_policy", "2026-01-01"),
        (17, "shared_bank_template_scope", "2026-01-01"),
        (18, "forecast_output_persistence_removed_final", "2026-01-01"),
        (19, "nullable_check_integrity_guards", "2026-01-01"),
        (20, "migration_2_foreign_key_retrofit", "2026-01-01"),
        (21, "industry_catalog_seed_history", "2026-01-01"),
        (22, "manual_share_observation_audit", "2026-01-01"),
        (23, "versioned_feed_profile_catalog", "2026-01-01"),
        (24, "market_csv_source_columns", "2026-01-01"),
        (25, "market_daily_correction_workflow", "2026-01-01"),
        (26, "application_user_authentication", "2026-01-01"),
        (27, "historical_share_effective_dates_before_onboarding", "2026-01-01"),
        (28, "ingestion_actor_attribution", "2026-01-01"),
    ]

    lineage, expected = _classify_migration_lineage(ledger)

    assert lineage == "CLEAN"
    assert expected == {version: name for version, name, _applied_at in ledger}
    assert expected[28] == "ingestion_actor_attribution"


def test_inspector_classifies_historical_v9_lineage_without_clean_name_warnings():
    ledger = [
        (1, "baseline_schema", "2026-01-01"),
        (2, "mapping_and_derived_schema", "2026-01-01"),
        (3, "normalized_fact_multi_source_provenance", "2026-01-01"),
        (4, "one_current_report_version", "2026-01-01"),
        (5, "market_daily_jalali_components", "2026-01-01"),
        (6, "fx_rates_jalali_components", "2026-01-01"),
        (7, "forecast_version_repository", "2026-01-01"),
        (8, "remove_forecast_output_persistence", "2026-01-01"),
        (9, "codal_excel_source_metadata", "2026-01-01"),
        (10, "canonical_jalali_excel_writer_after_legacy_v9", "2026-01-01"),
        (11, "market_fx_approval_scope_schema_after_legacy_v9", "2026-01-01"),
        (12, "canonical_share_history_after_legacy_v9", "2026-01-01"),
        (13, "valid_jalali_and_derived_input_guards_after_legacy_v9", "2026-01-01"),
        (14, "company_report_template_catalog_after_legacy_v9", "2026-01-01"),
        (15, "template_catalog_guard_hardening_after_legacy_v9", "2026-01-01"),
        (16, "template_catalog_mutation_hardening_after_legacy_v9", "2026-01-01"),
        (17, "canonical_value_conversion_policy_after_legacy_v9", "2026-01-01"),
        (18, "shared_bank_template_scope_after_legacy_v9", "2026-01-01"),
        (19, "forecast_output_persistence_removed_final_after_legacy_v9", "2026-01-01"),
        (20, "nullable_check_integrity_guards_after_legacy_v9", "2026-01-01"),
        (21, "migration_2_foreign_key_retrofit_after_legacy_v9", "2026-01-01"),
        (22, "industry_catalog_seed_history_after_legacy_v9", "2026-01-01"),
        (23, "manual_share_observation_audit_after_legacy_v9", "2026-01-01"),
        (24, "versioned_feed_profile_catalog_after_legacy_v9", "2026-01-01"),
        (25, "market_csv_source_columns_after_legacy_v9", "2026-01-01"),
        (26, "market_daily_correction_workflow_after_legacy_v9", "2026-01-01"),
        (27, "application_user_authentication_after_legacy_v9", "2026-01-01"),
        (28, "historical_share_effective_dates_before_onboarding_after_legacy_v9", "2026-01-01"),
        (29, "ingestion_actor_attribution_after_legacy_v9", "2026-01-01"),
    ]

    lineage, expected = _classify_migration_lineage(ledger)

    assert lineage == "HISTORICAL_V9"
    assert expected == {version: name for version, name, _applied_at in ledger}
    assert expected[29] == "ingestion_actor_attribution_after_legacy_v9"


def test_inspector_does_not_guess_when_v9_lineage_is_unknown_or_ambiguous():
    assert _classify_migration_lineage([
        (9, "unrecognized_migration", "2026-01-01"),
        (10, "some_followup", "2026-01-02"),
    ]) == ("UNKNOWN", {})
    assert _classify_migration_lineage([
        (9, "canonical_jalali_excel_writer", "2026-01-01"),
        (9, "codal_excel_source_metadata", "2026-01-02"),
    ]) == ("UNKNOWN", {})


def test_inspector_checks_verified_pre_v9_prefix_names(capsys):
    connection = sqlite3.connect(":memory:")
    connection.row_factory = sqlite3.Row
    try:
        connection.execute(
            "CREATE TABLE schema_migrations "
            "(version INTEGER NOT NULL, name TEXT NOT NULL, applied_at TEXT)"
        )
        connection.executemany(
            "INSERT INTO schema_migrations(version, name, applied_at) VALUES (?, ?, ?)",
            [
                (1, "baseline_schema", "2026-01-01"),
                (2, "unverified_prefix_name", "2026-01-01"),
                (9, "canonical_jalali_excel_writer", "2026-01-01"),
            ],
        )

        _print_ledger(connection, ["schema_migrations"])
        output = capsys.readouterr().out
        assert "'version': 2" in output
        assert "'expected_for_classified_lineage': 'mapping_and_derived_schema'" in output
        assert "'observed': 'unverified_prefix_name'" in output
    finally:
        connection.close()
