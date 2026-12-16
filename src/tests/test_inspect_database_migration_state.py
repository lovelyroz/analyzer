from src.scripts.inspect_database_migration_state import _classify_migration_lineage


def test_inspector_classifies_clean_migration_lineage_without_false_positives():
    ledger = [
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
    ]

    lineage, expected = _classify_migration_lineage(ledger)

    assert lineage == "CLEAN"
    assert expected[19] == "nullable_check_integrity_guards"


def test_inspector_classifies_historical_v9_lineage_without_clean_name_warnings():
    ledger = [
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
    ]

    lineage, expected = _classify_migration_lineage(ledger)

    assert lineage == "HISTORICAL_V9"
    assert expected[20] == "nullable_check_integrity_guards_after_legacy_v9"


def test_inspector_does_not_guess_when_v9_lineage_is_unknown_or_ambiguous():
    assert _classify_migration_lineage([
        (9, "unrecognized_migration", "2026-01-01"),
        (10, "some_followup", "2026-01-02"),
    ]) == ("UNKNOWN", {})
    assert _classify_migration_lineage([
        (9, "canonical_jalali_excel_writer", "2026-01-01"),
        (9, "codal_excel_source_metadata", "2026-01-02"),
    ]) == ("UNKNOWN", {})
