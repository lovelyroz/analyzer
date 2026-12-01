(analyzer) PS D:\winprojects\analyzer> & .\.venv\Scripts\python.exe .\src\scripts\audit_legacy_numeric_storage.py
DATABASE=D:\winprojects\analyzer\tehran_stock.db
SQLITE_INTEGRITY=ok
FOREIGN_KEY_VIOLATIONS=0
NUMERIC_COLUMN table=canonical_approvals column=approval_id declared=INTEGER rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=canonical_company_fiscal_calendars column=company_id declared=INTEGER rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=canonical_company_fiscal_calendars column=fiscal_year_start_month declared=INTEGER rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=canonical_dimension_members column=member_id declared=INTEGER rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=canonical_dimension_members column=dimension_set_id declared=INTEGER rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=canonical_dimension_sets column=dimension_set_id declared=INTEGER rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=canonical_fact_provenance column=provenance_id declared=INTEGER rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=canonical_fact_provenance column=fact_id declared=INTEGER rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=canonical_fact_provenance column=worksheet_ordinal declared=INTEGER rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=canonical_financial_facts column=fact_id declared=INTEGER rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=canonical_financial_facts column=report_version_id declared=INTEGER rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=canonical_financial_facts column=period_id declared=INTEGER rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=canonical_financial_facts column=metric_id declared=INTEGER rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=canonical_financial_facts column=dimension_set_id declared=INTEGER rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=canonical_financial_facts column=value_integer declared=BIGINT rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=canonical_financial_periods column=period_id declared=INTEGER rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=canonical_financial_periods column=company_id declared=INTEGER rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=canonical_financial_periods column=start_year declared=INTEGER rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=canonical_financial_periods column=start_month declared=INTEGER rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=canonical_financial_periods column=start_day declared=INTEGER rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=canonical_financial_periods column=end_year declared=INTEGER rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=canonical_financial_periods column=end_month declared=INTEGER rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=canonical_financial_periods column=end_day declared=INTEGER rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=canonical_financial_periods column=months_length declared=INTEGER rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=canonical_identity_bindings column=binding_id declared=INTEGER rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=canonical_identity_bindings column=internal_id declared=INTEGER rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=canonical_ingestion_audits column=ingestion_id declared=INTEGER rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=canonical_ingestion_audits column=records_accepted declared=INTEGER rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=canonical_ingestion_audits column=records_duplicate declared=INTEGER rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=canonical_ingestion_audits column=records_rejected declared=INTEGER rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=canonical_report_versions column=canonical_report_version_id declared=INTEGER rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=canonical_report_versions column=canonical_report_id declared=INTEGER rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=canonical_report_versions column=version_number declared=INTEGER rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=canonical_report_versions column=supersedes_version_id declared=INTEGER rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=canonical_reports column=canonical_report_id declared=INTEGER rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=canonical_reports column=company_id declared=INTEGER rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=canonical_share_observations column=share_observation_id declared=INTEGER rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=canonical_share_observations column=company_id declared=INTEGER rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=canonical_share_observations column=shares_outstanding declared=BIGINT rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=canonical_share_observations column=effective_jalali_year declared=INTEGER rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=canonical_share_observations column=effective_jalali_month declared=INTEGER rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=canonical_share_observations column=effective_jalali_day declared=INTEGER rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=canonical_share_observations column=supersedes_observation_id declared=INTEGER rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=companies column=company_id declared=INTEGER rows=1 storage=[integer:1] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=companies column=industry_id declared=INTEGER rows=1 storage=[integer:1] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=company_software_lifecycle column=company_id declared=INTEGER rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=company_software_lifecycle column=software_use_start_jalali_year declared=INTEGER rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=company_software_lifecycle column=software_use_start_jalali_month declared=INTEGER rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=company_software_lifecycle column=software_use_start_jalali_day declared=INTEGER rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=corporate_actions column=action_id declared=INTEGER rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=corporate_actions column=company_id declared=INTEGER rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=corporate_actions column=old_share_count declared=INTEGER rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=corporate_actions column=new_share_count declared=INTEGER rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=corporate_actions column=ratio declared=NUMERIC(18, 8) rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=derived_financial_fact_inputs column=input_id declared=INTEGER rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=derived_financial_fact_inputs column=derived_fact_id declared=INTEGER rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=derived_financial_fact_inputs column=normalized_fact_id declared=INTEGER rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=derived_financial_fact_inputs column=derived_input_fact_id declared=INTEGER rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=derived_financial_facts column=derived_fact_id declared=INTEGER rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=derived_financial_facts column=company_id declared=INTEGER rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=derived_financial_facts column=period_id declared=INTEGER rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=derived_financial_facts column=metric_id declared=INTEGER rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=derived_financial_facts column=value_irr declared=NUMERIC(30, 4) rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=derived_financial_facts column=source_report_version_id declared=INTEGER rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=financial_metrics column=metric_id declared=INTEGER rows=8 storage=[integer:8] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=financial_metrics column=industry_id declared=INTEGER rows=8 storage=[null:8] nulls=8 fractional_numeric_rows=0
NUMERIC_COLUMN table=financial_metrics column=parent_metric_id declared=INTEGER rows=8 storage=[null:8] nulls=8 fractional_numeric_rows=0
NUMERIC_COLUMN table=financial_periods column=period_id declared=INTEGER rows=2 storage=[integer:2] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=financial_periods column=company_id declared=INTEGER rows=2 storage=[integer:2] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=financial_periods column=fiscal_year declared=INTEGER rows=2 storage=[integer:2] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=financial_periods column=fiscal_quarter declared=INTEGER rows=2 storage=[null:2] nulls=2 fractional_numeric_rows=0
NUMERIC_COLUMN table=financial_periods column=months_length declared=INTEGER rows=2 storage=[integer:2] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=fx_conversion_rules column=rule_id declared=INTEGER rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=fx_rates column=fx_rate_id declared=INTEGER rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=fx_rates column=jalali_year declared=INTEGER rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=fx_rates column=jalali_month declared=INTEGER rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=fx_rates column=jalali_day declared=INTEGER rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=fx_rates column=rate declared=NUMERIC(18, 4) rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=industries column=industry_id declared=INTEGER rows=7 storage=[integer:7] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=industries column=parent_industry_id declared=INTEGER rows=7 storage=[null:7] nulls=7 fractional_numeric_rows=0
NUMERIC_COLUMN table=ingestion_runs column=ingestion_id declared=INTEGER rows=2 storage=[integer:2] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=ingestion_runs column=records_found declared=INTEGER rows=2 storage=[integer:2] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=ingestion_runs column=records_inserted declared=INTEGER rows=2 storage=[integer:2] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=ingestion_runs column=records_updated declared=INTEGER rows=2 storage=[integer:2] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=ingestion_runs column=records_failed declared=INTEGER rows=2 storage=[integer:2] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=mapping_decisions column=mapping_decision_id declared=INTEGER rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=mapping_decisions column=raw_fact_id declared=INTEGER rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=mapping_decisions column=metric_id declared=INTEGER rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=mapping_decisions column=mapping_rule_id declared=INTEGER rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=mapping_decisions column=confidence declared=NUMERIC(5, 2) rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=mapping_rules column=mapping_rule_id declared=INTEGER rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=market_daily column=market_data_id declared=INTEGER rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=market_daily column=company_id declared=INTEGER rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=market_daily column=jalali_year declared=INTEGER rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=market_daily column=jalali_month declared=INTEGER rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=market_daily column=jalali_day declared=INTEGER rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=market_daily column=open_price declared=NUMERIC(18, 2) rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=market_daily column=high_price declared=NUMERIC(18, 2) rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=market_daily column=low_price declared=NUMERIC(18, 2) rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=market_daily column=close_price declared=NUMERIC(18, 2) rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=market_daily column=adjusted_close declared=NUMERIC(18, 2) rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=market_daily column=volume declared=INTEGER rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=market_daily column=value declared=NUMERIC(24, 2) rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=market_daily column=trade_count declared=INTEGER rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=normalized_financial_fact_inputs column=input_id declared=INTEGER rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=normalized_financial_fact_inputs column=normalized_fact_id declared=INTEGER rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=normalized_financial_fact_inputs column=raw_fact_id declared=INTEGER rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=normalized_financial_fact_inputs column=mapping_decision_id declared=INTEGER rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=normalized_financial_facts column=fact_id declared=INTEGER rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=normalized_financial_facts column=company_id declared=INTEGER rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=normalized_financial_facts column=period_id declared=INTEGER rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=normalized_financial_facts column=metric_id declared=INTEGER rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=normalized_financial_facts column=raw_fact_id declared=INTEGER rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=normalized_financial_facts column=mapping_decision_id declared=INTEGER rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=normalized_financial_facts column=value_irr declared=NUMERIC(30, 4) rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=normalized_financial_facts column=source_report_version_id declared=INTEGER rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=normalized_financial_facts column=normalization_rule_id declared=INTEGER rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=raw_financial_facts column=raw_fact_id declared=INTEGER rows=505 storage=[integer:505] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=raw_financial_facts column=company_id declared=INTEGER rows=505 storage=[integer:505] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=raw_financial_facts column=report_version_id declared=INTEGER rows=505 storage=[integer:505] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=raw_financial_facts column=period_id declared=INTEGER rows=505 storage=[integer:505] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=raw_financial_facts column=value declared=NUMERIC(30, 4) rows=505 storage=[integer:497,real:8] nulls=0 fractional_numeric_rows=8
NUMERIC_COLUMN table=raw_financial_facts column=source_row declared=INTEGER rows=505 storage=[integer:505] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=report_versions column=report_version_id declared=INTEGER rows=2 storage=[integer:2] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=report_versions column=report_id declared=INTEGER rows=2 storage=[integer:2] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=report_versions column=version_number declared=INTEGER rows=2 storage=[integer:2] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=report_versions column=supersedes_version_id declared=INTEGER rows=2 storage=[null:2] nulls=2 fractional_numeric_rows=0
NUMERIC_COLUMN table=reports column=report_id declared=INTEGER rows=2 storage=[integer:2] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=reports column=company_id declared=INTEGER rows=2 storage=[integer:2] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=reports column=financial_period_id declared=INTEGER rows=2 storage=[integer:2] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=reports column=original_report_id declared=INTEGER rows=2 storage=[null:2] nulls=2 fractional_numeric_rows=0
NUMERIC_COLUMN table=schema_migrations column=version declared=INTEGER rows=13 storage=[integer:13] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=share_count_history column=share_history_id declared=INTEGER rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=share_count_history column=company_id declared=INTEGER rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=share_count_history column=shares_outstanding declared=INTEGER rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
NUMERIC_COLUMN table=share_count_history column=capital declared=NUMERIC(24, 2) rows=0 storage=[empty] nulls=0 fractional_numeric_rows=0
TABLES_INSPECTED=33
NUMERIC_COLUMNS_INSPECTED=136
TOTAL_TABLE_ROWS_SUM=542
NOTE=No financial values were printed; fractional counts are diagnostic only.
AUDIT_RESULT=PASS