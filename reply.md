(analyzer) PS D:\winprojects\analyzer> & .\.venv\Scripts\python.exe .\inspect_databases_readonly.py

======================================================================
DATABASE: tehran_stock.db
======================================================================
INTEGRITY: ok
PAGE_COUNT: 168
FREELIST_COUNT: 166

MIGRATION LEDGER:
(1, 'baseline_schema')
(2, 'mapping_and_derived_schema')
(3, 'normalized_fact_multi_source_provenance')
(4, 'one_current_report_version')
(5, 'market_daily_jalali_components')
(6, 'fx_rates_jalali_components')
(7, 'forecast_version_repository')
(8, 'remove_forecast_output_persistence')

ROW COUNTS:
schema_migrations: 8
companies: NOT FOUND
financial_periods: NOT FOUND
reports: NOT FOUND
report_versions: NOT FOUND
raw_financial_facts: NOT FOUND

ALL TABLES:
schema_migrations

======================================================================
DATABASE: tehran_stock_before_migration9_cleanup_20261118_152253.db
======================================================================
INTEGRITY: ok
PAGE_COUNT: 168
FREELIST_COUNT: 102

MIGRATION LEDGER:
(1, 'baseline_schema')
(2, 'mapping_and_derived_schema')
(3, 'normalized_fact_multi_source_provenance')
(4, 'one_current_report_version')
(5, 'market_daily_jalali_components')
(6, 'fx_rates_jalali_components')
(7, 'forecast_version_repository')
(8, 'remove_forecast_output_persistence')
(9, 'codal_excel_source_metadata')

ROW COUNTS:
schema_migrations: 9
companies: 1
financial_periods: 2
reports: 2
report_versions: 2
raw_financial_facts: 505

ALL TABLES:
companies, corporate_actions, derived_financial_fact_inputs, derived_financial_facts, financial_metrics, financial_periods, fx_conversion_rules, fx_rates, industries, ingestion_runs, mapping_decisions, mapping_rules, market_daily, normalized_financial_fact_inputs, normalized_financial_facts, raw_financial_facts, report_versions, reports, schema_migrations, share_count_history