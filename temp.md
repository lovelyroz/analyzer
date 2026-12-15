(analyzer) PS D:\winprojects\analyzer> .\.venv\Scripts\python.exe src/scripts/inspect_database_migration_state.py
working_directory: D:\winprojects\analyzer
configured_sqlite_url: sqlite:///./tehran_stock.db
resolved_database_path: D:\winprojects\analyzer\tehran_stock.db
file_metadata: {'size_bytes': 688128, 'modified_utc': '2026-12-01T15:38:02.139023+00:00', 'is_file': True}
query_only: 1
sqlite_version: 3.45.3
PRAGMA database_list: [{'seq': 0, 'name': 'main', 'file': 'D:\\winprojects\\analyzer\\tehran_stock.db'}]
journal_mode: delete

=== SCHEMA MIGRATION LEDGER ===
entries: [(1, 'baseline_schema', '2026-11-07 11:15:33.002433'), (2, 'mapping_and_derived_schema', '2026-11-07 11:15:33.284333'), (3, 'normalized_fact_multi_source_provenance', '2026-11-07 11:15:33.552182'), (4, 'one_current_report_version', '2026-11-07 11:15:33.861452'), (5, 'market_daily_jalali_components', '2026-11-07 11:15:34.147308'), (6, 'fx_rates_jalali_components', '2026-11-07 11:15:34.434280'), (7, 'forecast_version_repository', '2026-11-07 11:15:35.767386'), (8, 'remove_forecast_output_persistence', '2026-11-07 11:15:36.573913'), (9, 'codal_excel_source_metadata', '2026-11-07 11:15:36.865524'), (10, 'canonical_jalali_excel_writer_after_legacy_v9', '2026-12-01 15:37:50.862518'), (11, 'market_fx_approval_scope_schema_after_legacy_v9', '2026-12-01 15:37:51.926967'), (12, 'canonical_share_history_after_legacy_v9', '2026-12-01 15:37:55.579199'), (13, 'valid_jalali_and_derived_input_guards_after_legacy_v9', '2026-12-01 15:38:01.890965')]
anomalies: {'non_positive_versions': [], 'invalid_version_rows': [], 'missing_version_names': [], 'duplicate_versions': [], 'gaps_from_1_to_max': [], 'duplicate_names': [], 'unexpected_version_names': [{'version': 9, 'expected_current_source': 'canonical_jalali_excel_writer', 'observed': ['codal_excel_source_metadata']}, {'version': 10, 'expected_current_source': 'market_fx_approval_scope_schema', 'observed': ['canonical_jalali_excel_writer_after_legacy_v9']}, {'version': 11, 'expected_current_source': 'canonical_share_history', 'observed': ['market_fx_approval_scope_schema_after_legacy_v9']}]}

=== FULL SQLITE DDL (user tables/indexes/triggers/views) ===
[table] canonical_approvals (table=canonical_approvals)
CREATE TABLE canonical_approvals (approval_id INTEGER PRIMARY KEY, approval_ref VARCHAR(200) NOT NULL UNIQUE, approval_kind VARCHAR(40) NOT NULL, external_identity VARCHAR(200) NOT NULL, is_active BOOLEAN NOT NULL DEFAULT 1, scope_json TEXT NOT NULL DEFAULT '{}', CONSTRAINT uq_canonical_approval_identity UNIQUE(approval_kind, external_identity, approval_ref))
[table] canonical_company_fiscal_calendars (table=canonical_company_fiscal_calendars)
CREATE TABLE canonical_company_fiscal_calendars (
        company_id INTEGER NOT NULL,
        fiscal_year_start_month INTEGER NOT NULL,
        source_identity VARCHAR(200) NOT NULL,
        approval_ref VARCHAR(200) NOT NULL,
        PRIMARY KEY (company_id),
        CONSTRAINT chk_canonical_fiscal_start_month CHECK (fiscal_year_start_month BETWEEN 1 AND 12),
        FOREIGN KEY(company_id) REFERENCES companies (company_id) ON DELETE CASCADE,
        FOREIGN KEY(approval_ref) REFERENCES canonical_approvals (approval_ref)
)
[table] canonical_dimension_members (table=canonical_dimension_members)
CREATE TABLE canonical_dimension_members (
        member_id INTEGER NOT NULL,
        dimension_set_id INTEGER NOT NULL,
        dimension_id VARCHAR(200) NOT NULL,
        dimension_value_id VARCHAR(200) NOT NULL,
        dimension_approval_ref VARCHAR(200) NOT NULL,
        value_approval_ref VARCHAR(200) NOT NULL,
        PRIMARY KEY (member_id),
        CONSTRAINT uq_canonical_dimension_member UNIQUE (dimension_set_id, dimension_id),
        FOREIGN KEY(dimension_set_id) REFERENCES canonical_dimension_sets (dimension_set_id) ON DELETE CASCADE,
        FOREIGN KEY(dimension_approval_ref) REFERENCES canonical_approvals (approval_ref),
        FOREIGN KEY(value_approval_ref) REFERENCES canonical_approvals (approval_ref)
)
[table] canonical_dimension_sets (table=canonical_dimension_sets)
CREATE TABLE canonical_dimension_sets (
        dimension_set_id INTEGER NOT NULL,
        canonical_key VARCHAR(2000) NOT NULL,
        PRIMARY KEY (dimension_set_id),
        UNIQUE (canonical_key)
)
[table] canonical_fact_provenance (table=canonical_fact_provenance)
CREATE TABLE canonical_fact_provenance (
        provenance_id INTEGER NOT NULL,
        fact_id INTEGER NOT NULL,
        source_identity VARCHAR(200) NOT NULL,
        revision_identity VARCHAR(200) NOT NULL,
        source_artifact_sha256 VARCHAR(64) NOT NULL,
        worksheet_ordinal INTEGER NOT NULL,
        worksheet_name VARCHAR(200) NOT NULL,
        source_coordinate VARCHAR(30) NOT NULL,
        source_value_kind VARCHAR(20) NOT NULL,
        extraction_owner VARCHAR(200) NOT NULL,
        source_decimal_text TEXT NOT NULL,
        source_token TEXT,
        approval_references_json TEXT NOT NULL,
        PRIMARY KEY (provenance_id),
        UNIQUE (fact_id),
        FOREIGN KEY(fact_id) REFERENCES canonical_financial_facts (fact_id) ON DELETE CASCADE
)
[table] canonical_financial_facts (table=canonical_financial_facts)
CREATE TABLE canonical_financial_facts (
        fact_id INTEGER NOT NULL,
        report_version_id INTEGER NOT NULL,
        period_id INTEGER NOT NULL,
        metric_id INTEGER NOT NULL,
        dimension_set_id INTEGER NOT NULL,
        temporal_type VARCHAR(10) NOT NULL,
        duration_basis VARCHAR(12),
        value_integer BIGINT,
        value_state VARCHAR(24) NOT NULL,
        value_origin VARCHAR(24) NOT NULL,
        source_unit VARCHAR(100) NOT NULL,
        source_currency VARCHAR(30) NOT NULL,
        source_scale VARCHAR(50) NOT NULL,
        scenario VARCHAR(12) NOT NULL,
        PRIMARY KEY (fact_id),
        CONSTRAINT uq_canonical_fact_identity UNIQUE (report_version_id, period_id, metric_id, dimension_set_id),
        CONSTRAINT chk_canonical_fact_value_state CHECK ((value_state = 'REPORTED_VALUE' AND value_integer IS NOT NULL) OR (value_state = 'ZERO_FALLBACK' AND value_integer = 0) OR (value_state = 'REPORTED_NULL' AND value_integer IS NULL)),
        CONSTRAINT chk_canonical_fact_origin_state CHECK ((value_state = 'ZERO_FALLBACK' AND value_origin = 'ZERO_FALLBACK') OR (value_state IN ('REPORTED_VALUE','REPORTED_NULL') AND value_origin = 'SOURCE_REPORTED')),
        CONSTRAINT chk_canonical_fact_temporal CHECK (temporal_type IN ('INSTANT','DURATION')),
        CONSTRAINT chk_canonical_fact_basis CHECK ((temporal_type = 'INSTANT' AND duration_basis IS NULL) OR (temporal_type = 'DURATION' AND duration_basis IN ('YTD','STANDALONE'))),
        CONSTRAINT chk_canonical_fact_origin CHECK (value_origin IN ('SOURCE_REPORTED','ZERO_FALLBACK')),
        CONSTRAINT chk_canonical_fact_scenario CHECK (scenario IN ('ACTUAL','FORECAST','PLAN')),
        FOREIGN KEY(report_version_id) REFERENCES canonical_report_versions (canonical_report_version_id),
        FOREIGN KEY(period_id) REFERENCES canonical_financial_periods (period_id),
        FOREIGN KEY(metric_id) REFERENCES financial_metrics (metric_id),
        FOREIGN KEY(dimension_set_id) REFERENCES canonical_dimension_sets (dimension_set_id)
)
[table] canonical_financial_periods (table=canonical_financial_periods)
CREATE TABLE canonical_financial_periods (
        period_id INTEGER NOT NULL,
        company_id INTEGER NOT NULL,
        temporal_type VARCHAR(10) NOT NULL,
        start_year INTEGER NOT NULL,
        start_month INTEGER NOT NULL,
        start_day INTEGER NOT NULL,
        end_year INTEGER NOT NULL,
        end_month INTEGER NOT NULL,
        end_day INTEGER NOT NULL,
        months_length INTEGER,
        PRIMARY KEY (period_id),
        CONSTRAINT uq_canonical_period_identity UNIQUE (company_id, temporal_type, start_year, start_month, start_day, end_year, end_month, end_day),
        CONSTRAINT chk_canonical_period_temporal CHECK (temporal_type IN ('INSTANT','DURATION')),
        CONSTRAINT chk_canonical_period_components CHECK (start_year > 0 AND end_year > 0 AND start_month BETWEEN 1 AND 12 AND end_month BETWEEN 1 AND 12 AND start_day BETWEEN 1 AND 31 AND end_day BETWEEN 1 AND 31),
        CONSTRAINT chk_canonical_period_order CHECK (start_year < end_year OR (start_year = end_year AND (start_month < end_month OR (start_month = end_month AND start_day <= end_day)))),
        CONSTRAINT chk_canonical_period_range CHECK ((temporal_type = 'INSTANT' AND start_year = end_year AND start_month = end_month AND start_day = end_day) OR (temporal_type = 'DURATION' AND (start_year < end_year OR start_month < end_month OR start_day < end_day))),
        CONSTRAINT chk_canonical_period_months CHECK (months_length IS NULL OR months_length >= 0),
        CONSTRAINT chk_canonical_period_month_length_semantics CHECK ((temporal_type = 'INSTANT' AND months_length = 0) OR (temporal_type = 'DURATION' AND (months_length IS NULL OR months_length > 0))),
        FOREIGN KEY(company_id) REFERENCES companies (company_id)
)
[table] canonical_identity_bindings (table=canonical_identity_bindings)
CREATE TABLE canonical_identity_bindings (
        binding_id INTEGER NOT NULL,
        identity_kind VARCHAR(40) NOT NULL,
        external_identity VARCHAR(200) NOT NULL,
        internal_id INTEGER NOT NULL,
        approval_ref VARCHAR(200) NOT NULL,
        is_active BOOLEAN NOT NULL,
        PRIMARY KEY (binding_id),
        CONSTRAINT uq_canonical_binding_external UNIQUE (identity_kind, external_identity),
        FOREIGN KEY(approval_ref) REFERENCES canonical_approvals (approval_ref)
)
[table] canonical_ingestion_audits (table=canonical_ingestion_audits)
CREATE TABLE canonical_ingestion_audits (
        ingestion_id INTEGER NOT NULL,
        records_accepted INTEGER NOT NULL,
        records_duplicate INTEGER NOT NULL,
        records_rejected INTEGER NOT NULL,
        error_code VARCHAR(80),
        PRIMARY KEY (ingestion_id),
        CONSTRAINT chk_canonical_audit_counts CHECK (records_accepted >= 0 AND records_duplicate >= 0 AND records_rejected >= 0),
        FOREIGN KEY(ingestion_id) REFERENCES ingestion_runs (ingestion_id) ON DELETE CASCADE
)
[table] canonical_report_versions (table=canonical_report_versions)
CREATE TABLE canonical_report_versions (
        canonical_report_version_id INTEGER NOT NULL,
        canonical_report_id INTEGER NOT NULL,
        external_version_id VARCHAR(200) NOT NULL,
        version_number INTEGER NOT NULL,
        publication_datetime DATETIME NOT NULL,
        is_audited BOOLEAN NOT NULL,
        is_restated BOOLEAN NOT NULL,
        scenario_approval_ref VARCHAR(200) NOT NULL,
        source_identity VARCHAR(200) NOT NULL,
        revision_identity VARCHAR(200) NOT NULL,
        source_artifact_sha256 VARCHAR(64) NOT NULL,
        extraction_standard_id VARCHAR(200) NOT NULL,
        extraction_standard_approval_ref VARCHAR(200) NOT NULL,
        template_id VARCHAR(200) NOT NULL,
        template_version VARCHAR(100) NOT NULL,
        template_sha256 VARCHAR(64) NOT NULL,
        template_approval_ref VARCHAR(200) NOT NULL,
        extraction_owner VARCHAR(200) NOT NULL,
        supersedes_version_id INTEGER,
        created_at DATETIME NOT NULL,
        PRIMARY KEY (canonical_report_version_id),
        CONSTRAINT uq_canonical_report_version_number UNIQUE (canonical_report_id, version_number),
        CONSTRAINT uq_canonical_source_revision UNIQUE (canonical_report_id, source_identity, revision_identity),
        CONSTRAINT chk_canonical_version_positive CHECK (version_number > 0),
        FOREIGN KEY(canonical_report_id) REFERENCES canonical_reports (canonical_report_id),
        UNIQUE (external_version_id),
        FOREIGN KEY(scenario_approval_ref) REFERENCES canonical_approvals (approval_ref),
        FOREIGN KEY(extraction_standard_approval_ref) REFERENCES canonical_approvals (approval_ref),
        FOREIGN KEY(template_approval_ref) REFERENCES canonical_approvals (approval_ref),
        FOREIGN KEY(supersedes_version_id) REFERENCES canonical_report_versions (canonical_report_version_id)
)
[table] canonical_reports (table=canonical_reports)
CREATE TABLE canonical_reports (
        canonical_report_id INTEGER NOT NULL,
        external_report_id VARCHAR(200) NOT NULL,
        company_id INTEGER NOT NULL,
        report_type_id VARCHAR(200) NOT NULL,
        title VARCHAR(300) NOT NULL,
        created_at DATETIME NOT NULL,
        PRIMARY KEY (canonical_report_id),
        UNIQUE (external_report_id),
        FOREIGN KEY(company_id) REFERENCES companies (company_id)
)
[table] canonical_share_observations (table=canonical_share_observations)
CREATE TABLE canonical_share_observations (
        share_observation_id INTEGER NOT NULL,
        company_id INTEGER NOT NULL,
        shares_outstanding BIGINT NOT NULL,
        effective_jalali_year INTEGER NOT NULL,
        effective_jalali_month INTEGER NOT NULL,
        effective_jalali_day INTEGER NOT NULL,
        recorded_at DATETIME DEFAULT CURRENT_TIMESTAMP NOT NULL,
        supersedes_observation_id INTEGER,
        PRIMARY KEY (share_observation_id),
        CONSTRAINT chk_share_observation_nonnegative CHECK (shares_outstanding >= 0),
        CONSTRAINT chk_share_observation_year CHECK (effective_jalali_year > 0),
        CONSTRAINT chk_share_observation_month CHECK (effective_jalali_month BETWEEN 1 AND 12),
        CONSTRAINT chk_share_observation_day CHECK (effective_jalali_day BETWEEN 1 AND 31),
        CONSTRAINT uq_share_observation_successor UNIQUE (supersedes_observation_id),
        FOREIGN KEY(company_id) REFERENCES companies (company_id) ON DELETE CASCADE,
        FOREIGN KEY(supersedes_observation_id) REFERENCES canonical_share_observations (share_observation_id)
)
[table] companies (table=companies)
CREATE TABLE companies (
        company_id INTEGER NOT NULL,
        national_id VARCHAR(20),
        ticker VARCHAR(50) NOT NULL,
        company_name VARCHAR(200) NOT NULL,
        industry_id INTEGER NOT NULL,
        codal_symbol VARCHAR(50),
        fiscal_year_end VARCHAR(10),
        status VARCHAR(30) NOT NULL,
        is_active BOOLEAN NOT NULL,
        created_at DATETIME,
        PRIMARY KEY (company_id),
        UNIQUE (national_id),
        FOREIGN KEY(industry_id) REFERENCES industries (industry_id)
)
[table] company_software_lifecycle (table=company_software_lifecycle)
CREATE TABLE company_software_lifecycle (
        company_id INTEGER NOT NULL,
        software_use_start_jalali_year INTEGER NOT NULL,
        software_use_start_jalali_month INTEGER NOT NULL,
        software_use_start_jalali_day INTEGER NOT NULL,
        PRIMARY KEY (company_id),
        CONSTRAINT chk_software_start_year CHECK (software_use_start_jalali_year > 0),
        CONSTRAINT chk_software_start_month CHECK (software_use_start_jalali_month BETWEEN 1 AND 12),
        CONSTRAINT chk_software_start_day CHECK (software_use_start_jalali_day BETWEEN 1 AND 31),
        FOREIGN KEY(company_id) REFERENCES companies (company_id) ON DELETE CASCADE
)
[table] corporate_actions (table=corporate_actions)
CREATE TABLE corporate_actions (
        action_id INTEGER NOT NULL,
        company_id INTEGER NOT NULL,
        announcement_date DATE,
        effective_date DATE NOT NULL,
        action_type VARCHAR(50) NOT NULL,
        old_share_count INTEGER,
        new_share_count INTEGER,
        ratio NUMERIC(18, 8),
        source VARCHAR(100),
        PRIMARY KEY (action_id),
        CONSTRAINT uq_company_action_date_type UNIQUE (company_id, effective_date, action_type),
        FOREIGN KEY(company_id) REFERENCES companies (company_id)
)
[table] derived_financial_fact_inputs (table=derived_financial_fact_inputs)
CREATE TABLE derived_financial_fact_inputs (
        input_id INTEGER NOT NULL,
        derived_fact_id INTEGER NOT NULL,
        normalized_fact_id INTEGER,
        derived_input_fact_id INTEGER,
        input_role VARCHAR(100) NOT NULL,
        PRIMARY KEY (input_id),
        CONSTRAINT chk_derived_input_source CHECK ((normalized_fact_id IS NOT NULL AND derived_input_fact_id IS NULL) OR (normalized_fact_id IS NULL AND derived_input_fact_id IS NOT NULL)),
        CONSTRAINT uq_derived_fact_input UNIQUE (derived_fact_id, normalized_fact_id, derived_input_fact_id, input_role),
        FOREIGN KEY(derived_fact_id) REFERENCES derived_financial_facts (derived_fact_id),
        FOREIGN KEY(normalized_fact_id) REFERENCES normalized_financial_facts (fact_id),
        FOREIGN KEY(derived_input_fact_id) REFERENCES derived_financial_facts (derived_fact_id)
)
[table] derived_financial_facts (table=derived_financial_facts)
CREATE TABLE derived_financial_facts (
        derived_fact_id INTEGER NOT NULL,
        company_id INTEGER NOT NULL,
        period_id INTEGER NOT NULL,
        metric_id INTEGER NOT NULL,
        value_irr NUMERIC(30, 4),
        formula_code VARCHAR(100) NOT NULL,
        formula_version VARCHAR(30) NOT NULL,
        source_report_version_id INTEGER NOT NULL,
        quality_status VARCHAR(20) NOT NULL,
        data_cutoff_datetime DATETIME NOT NULL,
        calculated_at DATETIME NOT NULL,
        PRIMARY KEY (derived_fact_id),
        CONSTRAINT uq_derived_financial_fact UNIQUE (company_id, period_id, metric_id, formula_code, formula_version, source_report_version_id),
        CONSTRAINT chk_derived_quality_status CHECK (quality_status IN ('VALID','MISSING','ESTIMATED','SUSPICIOUS')),
        FOREIGN KEY(company_id) REFERENCES companies (company_id),
        FOREIGN KEY(period_id) REFERENCES financial_periods (period_id),
        FOREIGN KEY(metric_id) REFERENCES financial_metrics (metric_id),
        FOREIGN KEY(source_report_version_id) REFERENCES report_versions (report_version_id)
)
[table] financial_metrics (table=financial_metrics)
CREATE TABLE financial_metrics (
        metric_id INTEGER NOT NULL,
        metric_code VARCHAR(100) NOT NULL,
        metric_name VARCHAR(200) NOT NULL,
        category VARCHAR(50) NOT NULL,
        industry_id INTEGER,
        statement_type VARCHAR(30),
        parent_metric_id INTEGER,
        value_type VARCHAR(30) NOT NULL,
        flow_or_stock VARCHAR(10) NOT NULL,
        sign_convention VARCHAR(20) NOT NULL,
        is_derived BOOLEAN NOT NULL,
        PRIMARY KEY (metric_id),
        CONSTRAINT chk_metric_flow_stock CHECK (flow_or_stock IN ('FLOW','STOCK')),
        CONSTRAINT chk_metric_statement_type CHECK (statement_type IS NULL OR statement_type IN ('INCOME','BALANCE_SHEET','CASH_FLOW','EQUITY','GENERAL')),
        CONSTRAINT chk_metric_sign_convention CHECK (sign_convention IN ('NATURAL','EXPENSE_POSITIVE','EXPENSE_NEGATIVE')),
        UNIQUE (metric_code),
        FOREIGN KEY(industry_id) REFERENCES industries (industry_id) ON DELETE SET NULL,
        FOREIGN KEY(parent_metric_id) REFERENCES financial_metrics (metric_id) ON DELETE SET NULL
)
[table] financial_periods (table=financial_periods)
CREATE TABLE financial_periods (
        period_id INTEGER NOT NULL,
        company_id INTEGER NOT NULL,
        period_type VARCHAR(20) NOT NULL,
        start_date DATE NOT NULL,
        end_date DATE NOT NULL,
        fiscal_year INTEGER NOT NULL,
        fiscal_quarter INTEGER,
        months_length INTEGER NOT NULL,
        is_ytd BOOLEAN NOT NULL,
        PRIMARY KEY (period_id),
        CONSTRAINT chk_period_dates CHECK (end_date >= start_date),
        CONSTRAINT chk_period_type CHECK (period_type IN ('MONTH','QUARTER','SEMI_ANNUAL','NINE_MONTH','ANNUAL','TTM')),
        CONSTRAINT uq_company_period UNIQUE (company_id, fiscal_year, period_type, end_date),
        FOREIGN KEY(company_id) REFERENCES companies (company_id)
)
[table] fx_conversion_rules (table=fx_conversion_rules)
CREATE TABLE "fx_conversion_rules" (
        rule_id INTEGER NOT NULL,
        metric_type VARCHAR(30) NOT NULL,
        conversion_method VARCHAR(50) NOT NULL,
        rate_type VARCHAR(30) NOT NULL,
        description VARCHAR(300),
        PRIMARY KEY (rule_id),
        CONSTRAINT chk_fx_metric_type CHECK (metric_type IN ('FLOW','STOCK','MARKET_VALUE')),
        CONSTRAINT chk_fx_rule_rate_type CHECK (rate_type IN ('FREE_MARKET','OPERATIONAL','OFFICIAL','ESTIMATED','MANUAL_OPERATOR','EXCHANGE_CENTER'))
)
[table] fx_rates (table=fx_rates)
CREATE TABLE "fx_rates" (
        fx_rate_id INTEGER NOT NULL,
        rate_date DATE,
        jalali_year INTEGER,
        jalali_month INTEGER,
        jalali_day INTEGER,
        currency_from VARCHAR(10) NOT NULL,
        currency_to VARCHAR(10) NOT NULL,
        rate NUMERIC(18, 4) NOT NULL,
        rate_type VARCHAR(30) NOT NULL,
        source VARCHAR(100),
        PRIMARY KEY (fx_rate_id),
        CONSTRAINT uq_fx_rate UNIQUE (rate_date, currency_from, currency_to, rate_type),
        CONSTRAINT chk_fx_rate_type CHECK (rate_type IN ('FREE_MARKET','OPERATIONAL','OFFICIAL','ESTIMATED','MANUAL_OPERATOR','EXCHANGE_CENTER')),
        CONSTRAINT chk_fx_jalali_month CHECK (jalali_month IS NULL OR (jalali_month >= 1 AND jalali_month <= 12)),
        CONSTRAINT chk_fx_jalali_day CHECK (jalali_day IS NULL OR (jalali_day >= 1 AND jalali_day <= 31))
)
[table] industries (table=industries)
CREATE TABLE industries (
        industry_id INTEGER NOT NULL,
        industry_code VARCHAR(50) NOT NULL,
        industry_name VARCHAR(150) NOT NULL,
        parent_industry_id INTEGER,
        PRIMARY KEY (industry_id),
        UNIQUE (industry_code),
        FOREIGN KEY(parent_industry_id) REFERENCES industries (industry_id) ON DELETE SET NULL
)
[table] ingestion_runs (table=ingestion_runs)
CREATE TABLE ingestion_runs (
        ingestion_id INTEGER NOT NULL,
        source VARCHAR(50) NOT NULL,
        started_at DATETIME NOT NULL,
        finished_at DATETIME,
        status VARCHAR(20) NOT NULL,
        records_found INTEGER,
        records_inserted INTEGER,
        records_updated INTEGER,
        records_failed INTEGER,
        error_log VARCHAR,
        PRIMARY KEY (ingestion_id)
)
[table] mapping_decisions (table=mapping_decisions)
CREATE TABLE mapping_decisions (
        mapping_decision_id INTEGER NOT NULL,
        raw_fact_id INTEGER NOT NULL,
        metric_id INTEGER,
        mapping_rule_id INTEGER,
        mapping_method VARCHAR(30) NOT NULL,
        confidence NUMERIC(5, 2),
        review_status VARCHAR(20) NOT NULL,
        composition_role VARCHAR(20),
        transformation_spec TEXT,
        reviewer VARCHAR(150),
        reviewed_at DATETIME,
        note TEXT,
        PRIMARY KEY (mapping_decision_id),
        CONSTRAINT chk_mapping_method CHECK (mapping_method IN ('TITLE_EXACT','ALIAS','PATTERN','POSITION','MANUAL','DERIVED')),
        CONSTRAINT chk_mapping_review_status CHECK (review_status IN ('AUTO_MAPPED','REVIEW_REQUIRED','APPROVED','REJECTED','UNMAPPED')),
        CONSTRAINT chk_mapping_composition_role CHECK (composition_role IS NULL OR composition_role IN ('COMPONENT','SUBTOTAL','TOTAL','DISCLOSURE')),
        CONSTRAINT chk_mapping_confidence CHECK (confidence IS NULL OR (confidence >= 0 AND confidence <= 100)),
        FOREIGN KEY(raw_fact_id) REFERENCES raw_financial_facts (raw_fact_id),
        FOREIGN KEY(metric_id) REFERENCES financial_metrics (metric_id),
        FOREIGN KEY(mapping_rule_id) REFERENCES mapping_rules (mapping_rule_id)
)
[table] mapping_rules (table=mapping_rules)
CREATE TABLE mapping_rules (
        mapping_rule_id INTEGER NOT NULL,
        rule_code VARCHAR(100) NOT NULL,
        rule_version VARCHAR(30) NOT NULL,
        description TEXT,
        is_active BOOLEAN NOT NULL,
        PRIMARY KEY (mapping_rule_id),
        CONSTRAINT uq_mapping_rule_version UNIQUE (rule_code, rule_version)
)
[table] market_daily (table=market_daily)
CREATE TABLE market_daily (
        market_data_id INTEGER NOT NULL,
        company_id INTEGER NOT NULL,
        trade_date DATE,
        jalali_year INTEGER,
        jalali_month INTEGER,
        jalali_day INTEGER,
        open_price NUMERIC(18, 2),
        high_price NUMERIC(18, 2),
        low_price NUMERIC(18, 2),
        close_price NUMERIC(18, 2),
        adjusted_close NUMERIC(18, 2),
        volume INTEGER,
        value NUMERIC(24, 2),
        trade_count INTEGER,
        source VARCHAR(100),
        PRIMARY KEY (market_data_id),
        CONSTRAINT uq_company_trade_date UNIQUE (company_id, trade_date),
        CONSTRAINT chk_jalali_month CHECK (jalali_month IS NULL OR (jalali_month >= 1 AND jalali_month <= 12)),
        CONSTRAINT chk_jalali_day CHECK (jalali_day IS NULL OR (jalali_day >= 1 AND jalali_day <= 31)),
        FOREIGN KEY(company_id) REFERENCES companies (company_id)
)
[table] normalized_financial_fact_inputs (table=normalized_financial_fact_inputs)
CREATE TABLE normalized_financial_fact_inputs (
        input_id INTEGER NOT NULL,
        normalized_fact_id INTEGER NOT NULL,
        raw_fact_id INTEGER NOT NULL,
        mapping_decision_id INTEGER NOT NULL,
        input_role VARCHAR(20) NOT NULL,
        PRIMARY KEY (input_id),
        CONSTRAINT chk_normalized_input_role CHECK (input_role IN ('DIRECT','COMPONENT','TOTAL','SUBTOTAL','DISCLOSURE')),
        CONSTRAINT uq_normalized_fact_input UNIQUE (normalized_fact_id, raw_fact_id, mapping_decision_id),
        FOREIGN KEY(normalized_fact_id) REFERENCES normalized_financial_facts (fact_id),
        FOREIGN KEY(raw_fact_id) REFERENCES raw_financial_facts (raw_fact_id),
        FOREIGN KEY(mapping_decision_id) REFERENCES mapping_decisions (mapping_decision_id)
)
[table] normalized_financial_facts (table=normalized_financial_facts)
CREATE TABLE normalized_financial_facts (
        fact_id INTEGER NOT NULL,
        company_id INTEGER NOT NULL,
        period_id INTEGER NOT NULL,
        metric_id INTEGER NOT NULL,
        raw_fact_id INTEGER,
        mapping_decision_id INTEGER,
        value_irr NUMERIC(30, 4),
        source_report_version_id INTEGER NOT NULL,
        normalization_rule_id INTEGER,
        quality_status VARCHAR(20) NOT NULL,
        PRIMARY KEY (fact_id),
        CONSTRAINT uq_normalized_fact UNIQUE (company_id, period_id, metric_id, source_report_version_id),
        CONSTRAINT chk_normalized_quality_status CHECK (quality_status IN ('VALID','MISSING','ESTIMATED','RESTATED','SUSPICIOUS','UNMAPPED')),
        FOREIGN KEY(company_id) REFERENCES companies (company_id),
        FOREIGN KEY(period_id) REFERENCES financial_periods (period_id),
        FOREIGN KEY(metric_id) REFERENCES financial_metrics (metric_id),
        FOREIGN KEY(raw_fact_id) REFERENCES raw_financial_facts (raw_fact_id),
        FOREIGN KEY(mapping_decision_id) REFERENCES mapping_decisions (mapping_decision_id),
        FOREIGN KEY(source_report_version_id) REFERENCES report_versions (report_version_id)
)
[table] raw_financial_facts (table=raw_financial_facts)
CREATE TABLE raw_financial_facts (
        raw_fact_id INTEGER NOT NULL,
        company_id INTEGER NOT NULL,
        report_version_id INTEGER NOT NULL,
        period_id INTEGER NOT NULL,
        raw_item_name VARCHAR(300) NOT NULL,
        raw_item_code VARCHAR(100),
        value NUMERIC(30, 4),
        unit VARCHAR(50),
        currency VARCHAR(20),
        source_section VARCHAR(150),
        source_row INTEGER,
        source_column VARCHAR(100),
        source_sheet VARCHAR(150),
        source_column_header VARCHAR(300),
        PRIMARY KEY (raw_fact_id),
        FOREIGN KEY(company_id) REFERENCES companies (company_id),
        FOREIGN KEY(report_version_id) REFERENCES report_versions (report_version_id),
        FOREIGN KEY(period_id) REFERENCES financial_periods (period_id)
)
[table] report_versions (table=report_versions)
CREATE TABLE report_versions (
        report_version_id INTEGER NOT NULL,
        report_id INTEGER NOT NULL,
        version_number INTEGER NOT NULL,
        publication_datetime DATETIME NOT NULL,
        is_current_version BOOLEAN NOT NULL,
        is_restated BOOLEAN NOT NULL,
        supersedes_version_id INTEGER,
        created_at DATETIME,
        PRIMARY KEY (report_version_id),
        CONSTRAINT uq_report_version UNIQUE (report_id, version_number),
        FOREIGN KEY(report_id) REFERENCES reports (report_id),
        FOREIGN KEY(supersedes_version_id) REFERENCES report_versions (report_version_id)
)
[table] reports (table=reports)
CREATE TABLE reports (
        report_id INTEGER NOT NULL,
        company_id INTEGER NOT NULL,
        report_type VARCHAR(100) NOT NULL,
        codal_tracking_id VARCHAR(100),
        title VARCHAR(300) NOT NULL,
        financial_period_id INTEGER NOT NULL,
        source_url VARCHAR(500),
        original_report_id INTEGER,
        is_correction BOOLEAN NOT NULL,
        created_at DATETIME,
        PRIMARY KEY (report_id),
        FOREIGN KEY(company_id) REFERENCES companies (company_id),
        UNIQUE (codal_tracking_id),
        FOREIGN KEY(financial_period_id) REFERENCES financial_periods (period_id),
        FOREIGN KEY(original_report_id) REFERENCES reports (report_id)
)
[table] schema_migrations (table=schema_migrations)
CREATE TABLE schema_migrations (version INTEGER PRIMARY KEY, name VARCHAR(200) NOT NULL, applied_at DATETIME NOT NULL)
[table] share_count_history (table=share_count_history)
CREATE TABLE share_count_history (
        share_history_id INTEGER NOT NULL,
        company_id INTEGER NOT NULL,
        effective_date DATE NOT NULL,
        shares_outstanding INTEGER NOT NULL,
        capital NUMERIC(24, 2) NOT NULL,
        source VARCHAR(100),
        PRIMARY KEY (share_history_id),
        CONSTRAINT uq_company_share_date UNIQUE (company_id, effective_date),
        FOREIGN KEY(company_id) REFERENCES companies (company_id)
)
[index] uq_company_codal_symbol (table=companies)
CREATE UNIQUE INDEX uq_company_codal_symbol ON companies(codal_symbol) WHERE codal_symbol IS NOT NULL
[index] uq_company_ticker (table=companies)
CREATE UNIQUE INDEX uq_company_ticker ON companies(ticker)
[index] uq_derived_input_derived_source_role (table=derived_financial_fact_inputs)
CREATE UNIQUE INDEX uq_derived_input_derived_source_role ON derived_financial_fact_inputs(derived_fact_id, derived_input_fact_id, input_role) WHERE derived_input_fact_id IS NOT NULL
[index] uq_derived_input_normalized_source_role (table=derived_financial_fact_inputs)
CREATE UNIQUE INDEX uq_derived_input_normalized_source_role ON derived_financial_fact_inputs(derived_fact_id, normalized_fact_id, input_role) WHERE normalized_fact_id IS NOT NULL
[index] uq_fx_jalali_identity (table=fx_rates)
CREATE UNIQUE INDEX uq_fx_jalali_identity ON fx_rates(jalali_year, jalali_month, jalali_day, currency_from, currency_to, rate_type) WHERE jalali_year IS NOT NULL AND jalali_month IS NOT NULL AND jalali_day IS NOT NULL
[index] uq_market_daily_jalali_identity (table=market_daily)
CREATE UNIQUE INDEX uq_market_daily_jalali_identity ON market_daily(company_id, jalali_year, jalali_month, jalali_day) WHERE jalali_year IS NOT NULL AND jalali_month IS NOT NULL AND jalali_day IS NOT NULL
[index] uq_report_current_version (table=report_versions)
CREATE UNIQUE INDEX uq_report_current_version ON report_versions (report_id) WHERE is_current_version IS 1
[index] uq_share_observation_root_identity (table=canonical_share_observations)
CREATE UNIQUE INDEX uq_share_observation_root_identity ON canonical_share_observations (company_id, effective_jalali_year, effective_jalali_month, effective_jalali_day) WHERE supersedes_observation_id IS NULL
[trigger] trg_canonical_period_date_order_insert (table=canonical_financial_periods)
CREATE TRIGGER trg_canonical_period_date_order_insert BEFORE INSERT ON canonical_financial_periods WHEN (NEW.start_year, NEW.start_month, NEW.start_day) > (NEW.end_year, NEW.end_month, NEW.end_day) BEGIN SELECT RAISE(ABORT, 'INVALID_JALALI_PERIOD_ORDER'); END
[trigger] trg_canonical_period_date_order_update (table=canonical_financial_periods)
CREATE TRIGGER trg_canonical_period_date_order_update BEFORE UPDATE ON canonical_financial_periods WHEN (NEW.start_year, NEW.start_month, NEW.start_day) > (NEW.end_year, NEW.end_month, NEW.end_day) BEGIN SELECT RAISE(ABORT, 'INVALID_JALALI_PERIOD_ORDER'); END
[trigger] trg_canonical_period_end_jalali_valid_insert (table=canonical_financial_periods)
CREATE TRIGGER "trg_canonical_period_end_jalali_valid_insert" BEFORE INSERT ON "canonical_financial_periods" WHEN NOT ((CASE WHEN typeof(NEW."end_year") = 'integer' AND NEW."end_year" BETWEEN 1 AND 9377 AND typeof(NEW."end_month") = 'integer' AND NEW."end_month" BETWEEN 1 AND 12 AND typeof(NEW."end_day") = 'integer' AND NEW."end_day" BETWEEN 1 AND 31 THEN CASE WHEN NEW."end_month" BETWEEN 1 AND 6 THEN 1 WHEN NEW."end_month" BETWEEN 7 AND 11 THEN CASE WHEN NEW."end_day" <= 30 THEN 1 ELSE 0 END WHEN NEW."end_month" = 12 THEN CASE WHEN NEW."end_day" <= 29 OR (NEW."end_day" = 30 AND ((NEW."end_year" % 33) IN (1,5,9,13,17,22,26,30))) THEN 1 ELSE 0 END ELSE 0 END ELSE 0 END) = 1) BEGIN SELECT RAISE(ABORT, 'INVALID_JALALI_DATE'); END
[trigger] trg_canonical_period_end_jalali_valid_update (table=canonical_financial_periods)
CREATE TRIGGER "trg_canonical_period_end_jalali_valid_update" BEFORE UPDATE ON "canonical_financial_periods" WHEN NOT ((CASE WHEN typeof(NEW."end_year") = 'integer' AND NEW."end_year" BETWEEN 1 AND 9377 AND typeof(NEW."end_month") = 'integer' AND NEW."end_month" BETWEEN 1 AND 12 AND typeof(NEW."end_day") = 'integer' AND NEW."end_day" BETWEEN 1 AND 31 THEN CASE WHEN NEW."end_month" BETWEEN 1 AND 6 THEN 1 WHEN NEW."end_month" BETWEEN 7 AND 11 THEN CASE WHEN NEW."end_day" <= 30 THEN 1 ELSE 0 END WHEN NEW."end_month" = 12 THEN CASE WHEN NEW."end_day" <= 29 OR (NEW."end_day" = 30 AND ((NEW."end_year" % 33) IN (1,5,9,13,17,22,26,30))) THEN 1 ELSE 0 END ELSE 0 END ELSE 0 END) = 1) BEGIN SELECT RAISE(ABORT, 'INVALID_JALALI_DATE'); END
[trigger] trg_canonical_period_start_jalali_valid_insert (table=canonical_financial_periods)
CREATE TRIGGER "trg_canonical_period_start_jalali_valid_insert" BEFORE INSERT ON "canonical_financial_periods" WHEN NOT ((CASE WHEN typeof(NEW."start_year") = 'integer' AND NEW."start_year" BETWEEN 1 AND 9377 AND typeof(NEW."start_month") = 'integer' AND NEW."start_month" BETWEEN 1 AND 12 AND typeof(NEW."start_day") = 'integer' AND NEW."start_day" BETWEEN 1 AND 31 THEN CASE WHEN NEW."start_month" BETWEEN 1 AND 6 THEN 1 WHEN NEW."start_month" BETWEEN 7 AND 11 THEN CASE WHEN NEW."start_day" <= 30 THEN 1 ELSE 0 END WHEN NEW."start_month" = 12 THEN CASE WHEN NEW."start_day" <= 29 OR (NEW."start_day" = 30 AND ((NEW."start_year" % 33) IN (1,5,9,13,17,22,26,30))) THEN 1 ELSE 0 END ELSE 0 END ELSE 0 END) = 1) BEGIN SELECT RAISE(ABORT, 'INVALID_JALALI_DATE'); END
[trigger] trg_canonical_period_start_jalali_valid_update (table=canonical_financial_periods)
CREATE TRIGGER "trg_canonical_period_start_jalali_valid_update" BEFORE UPDATE ON "canonical_financial_periods" WHEN NOT ((CASE WHEN typeof(NEW."start_year") = 'integer' AND NEW."start_year" BETWEEN 1 AND 9377 AND typeof(NEW."start_month") = 'integer' AND NEW."start_month" BETWEEN 1 AND 12 AND typeof(NEW."start_day") = 'integer' AND NEW."start_day" BETWEEN 1 AND 31 THEN CASE WHEN NEW."start_month" BETWEEN 1 AND 6 THEN 1 WHEN NEW."start_month" BETWEEN 7 AND 11 THEN CASE WHEN NEW."start_day" <= 30 THEN 1 ELSE 0 END WHEN NEW."start_month" = 12 THEN CASE WHEN NEW."start_day" <= 29 OR (NEW."start_day" = 30 AND ((NEW."start_year" % 33) IN (1,5,9,13,17,22,26,30))) THEN 1 ELSE 0 END ELSE 0 END ELSE 0 END) = 1) BEGIN SELECT RAISE(ABORT, 'INVALID_JALALI_DATE'); END
[trigger] trg_company_use_start_immutable (table=company_software_lifecycle)
CREATE TRIGGER trg_company_use_start_immutable BEFORE UPDATE ON company_software_lifecycle WHEN EXISTS (SELECT 1 FROM canonical_share_observations WHERE company_id = OLD.company_id) BEGIN SELECT RAISE(ABORT, 'COMPANY_SOFTWARE_USE_START_LOCKED'); END
[trigger] trg_company_use_start_no_delete (table=company_software_lifecycle)
CREATE TRIGGER trg_company_use_start_no_delete BEFORE DELETE ON company_software_lifecycle WHEN EXISTS (SELECT 1 FROM canonical_share_observations WHERE company_id = OLD.company_id) BEGIN SELECT RAISE(ABORT, 'COMPANY_SOFTWARE_USE_START_LOCKED'); END
[trigger] trg_fx_jalali_identity_insert_complete (table=fx_rates)
CREATE TRIGGER "trg_fx_jalali_identity_insert_complete" BEFORE INSERT ON "fx_rates" WHEN (NEW.jalali_year IS NULL AND (NEW.jalali_month IS NOT NULL OR NEW.jalali_day IS NOT NULL)) OR (NEW.jalali_month IS NULL AND (NEW.jalali_year IS NOT NULL OR NEW.jalali_day IS NOT NULL)) OR (NEW.jalali_day IS NULL AND (NEW.jalali_year IS NOT NULL OR NEW.jalali_month IS NOT NULL)) BEGIN SELECT RAISE(ABORT, 'JALALI_IDENTITY_INCOMPLETE'); END
[trigger] trg_fx_jalali_identity_update_complete (table=fx_rates)
CREATE TRIGGER "trg_fx_jalali_identity_update_complete" BEFORE UPDATE ON "fx_rates" WHEN (NEW.jalali_year IS NULL AND (NEW.jalali_month IS NOT NULL OR NEW.jalali_day IS NOT NULL)) OR (NEW.jalali_month IS NULL AND (NEW.jalali_year IS NOT NULL OR NEW.jalali_day IS NOT NULL)) OR (NEW.jalali_day IS NULL AND (NEW.jalali_year IS NOT NULL OR NEW.jalali_month IS NOT NULL)) BEGIN SELECT RAISE(ABORT, 'JALALI_IDENTITY_INCOMPLETE'); END
[trigger] trg_fx_jalali_valid_insert (table=fx_rates)
CREATE TRIGGER "trg_fx_jalali_valid_insert" BEFORE INSERT ON "fx_rates" WHEN NOT (NEW."jalali_year" IS NULL AND NEW."jalali_month" IS NULL AND NEW."jalali_day" IS NULL) AND NOT ((CASE WHEN typeof(NEW."jalali_year") = 'integer' AND NEW."jalali_year" BETWEEN 1 AND 9377 AND typeof(NEW."jalali_month") = 'integer' AND NEW."jalali_month" BETWEEN 1 AND 12 AND typeof(NEW."jalali_day") = 'integer' AND NEW."jalali_day" BETWEEN 1 AND 31 THEN CASE WHEN NEW."jalali_month" BETWEEN 1 AND 6 THEN 1 WHEN NEW."jalali_month" BETWEEN 7 AND 11 THEN CASE WHEN NEW."jalali_day" <= 30 THEN 1 ELSE 0 END WHEN NEW."jalali_month" = 12 THEN CASE WHEN NEW."jalali_day" <= 29 OR (NEW."jalali_day" = 30 AND ((NEW."jalali_year" % 33) IN (1,5,9,13,17,22,26,30))) THEN 1 ELSE 0 END ELSE 0 END ELSE 0 END) = 1) BEGIN SELECT RAISE(ABORT, 'INVALID_JALALI_DATE'); END
[trigger] trg_fx_jalali_valid_update (table=fx_rates)
CREATE TRIGGER "trg_fx_jalali_valid_update" BEFORE UPDATE ON "fx_rates" WHEN NOT (NEW."jalali_year" IS NULL AND NEW."jalali_month" IS NULL AND NEW."jalali_day" IS NULL) AND NOT ((CASE WHEN typeof(NEW."jalali_year") = 'integer' AND NEW."jalali_year" BETWEEN 1 AND 9377 AND typeof(NEW."jalali_month") = 'integer' AND NEW."jalali_month" BETWEEN 1 AND 12 AND typeof(NEW."jalali_day") = 'integer' AND NEW."jalali_day" BETWEEN 1 AND 31 THEN CASE WHEN NEW."jalali_month" BETWEEN 1 AND 6 THEN 1 WHEN NEW."jalali_month" BETWEEN 7 AND 11 THEN CASE WHEN NEW."jalali_day" <= 30 THEN 1 ELSE 0 END WHEN NEW."jalali_month" = 12 THEN CASE WHEN NEW."jalali_day" <= 29 OR (NEW."jalali_day" = 30 AND ((NEW."jalali_year" % 33) IN (1,5,9,13,17,22,26,30))) THEN 1 ELSE 0 END ELSE 0 END ELSE 0 END) = 1) BEGIN SELECT RAISE(ABORT, 'INVALID_JALALI_DATE'); END
[trigger] trg_market_jalali_identity_insert_complete (table=market_daily)
CREATE TRIGGER "trg_market_jalali_identity_insert_complete" BEFORE INSERT ON "market_daily" WHEN (NEW.jalali_year IS NULL AND (NEW.jalali_month IS NOT NULL OR NEW.jalali_day IS NOT NULL)) OR (NEW.jalali_month IS NULL AND (NEW.jalali_year IS NOT NULL OR NEW.jalali_day IS NOT NULL)) OR (NEW.jalali_day IS NULL AND (NEW.jalali_year IS NOT NULL OR NEW.jalali_month IS NOT NULL)) BEGIN SELECT RAISE(ABORT, 'JALALI_IDENTITY_INCOMPLETE'); END
[trigger] trg_market_jalali_identity_update_complete (table=market_daily)
CREATE TRIGGER "trg_market_jalali_identity_update_complete" BEFORE UPDATE ON "market_daily" WHEN (NEW.jalali_year IS NULL AND (NEW.jalali_month IS NOT NULL OR NEW.jalali_day IS NOT NULL)) OR (NEW.jalali_month IS NULL AND (NEW.jalali_year IS NOT NULL OR NEW.jalali_day IS NOT NULL)) OR (NEW.jalali_day IS NULL AND (NEW.jalali_year IS NOT NULL OR NEW.jalali_month IS NOT NULL)) BEGIN SELECT RAISE(ABORT, 'JALALI_IDENTITY_INCOMPLETE'); END
[trigger] trg_market_jalali_valid_insert (table=market_daily)
CREATE TRIGGER "trg_market_jalali_valid_insert" BEFORE INSERT ON "market_daily" WHEN NOT (NEW."jalali_year" IS NULL AND NEW."jalali_month" IS NULL AND NEW."jalali_day" IS NULL) AND NOT ((CASE WHEN typeof(NEW."jalali_year") = 'integer' AND NEW."jalali_year" BETWEEN 1 AND 9377 AND typeof(NEW."jalali_month") = 'integer' AND NEW."jalali_month" BETWEEN 1 AND 12 AND typeof(NEW."jalali_day") = 'integer' AND NEW."jalali_day" BETWEEN 1 AND 31 THEN CASE WHEN NEW."jalali_month" BETWEEN 1 AND 6 THEN 1 WHEN NEW."jalali_month" BETWEEN 7 AND 11 THEN CASE WHEN NEW."jalali_day" <= 30 THEN 1 ELSE 0 END WHEN NEW."jalali_month" = 12 THEN CASE WHEN NEW."jalali_day" <= 29 OR (NEW."jalali_day" = 30 AND ((NEW."jalali_year" % 33) IN (1,5,9,13,17,22,26,30))) THEN 1 ELSE 0 END ELSE 0 END ELSE 0 END) = 1) BEGIN SELECT RAISE(ABORT, 'INVALID_JALALI_DATE'); END
[trigger] trg_market_jalali_valid_update (table=market_daily)
CREATE TRIGGER "trg_market_jalali_valid_update" BEFORE UPDATE ON "market_daily" WHEN NOT (NEW."jalali_year" IS NULL AND NEW."jalali_month" IS NULL AND NEW."jalali_day" IS NULL) AND NOT ((CASE WHEN typeof(NEW."jalali_year") = 'integer' AND NEW."jalali_year" BETWEEN 1 AND 9377 AND typeof(NEW."jalali_month") = 'integer' AND NEW."jalali_month" BETWEEN 1 AND 12 AND typeof(NEW."jalali_day") = 'integer' AND NEW."jalali_day" BETWEEN 1 AND 31 THEN CASE WHEN NEW."jalali_month" BETWEEN 1 AND 6 THEN 1 WHEN NEW."jalali_month" BETWEEN 7 AND 11 THEN CASE WHEN NEW."jalali_day" <= 30 THEN 1 ELSE 0 END WHEN NEW."jalali_month" = 12 THEN CASE WHEN NEW."jalali_day" <= 29 OR (NEW."jalali_day" = 30 AND ((NEW."jalali_year" % 33) IN (1,5,9,13,17,22,26,30))) THEN 1 ELSE 0 END ELSE 0 END ELSE 0 END) = 1) BEGIN SELECT RAISE(ABORT, 'INVALID_JALALI_DATE'); END
[trigger] trg_share_effective_jalali_valid_insert (table=canonical_share_observations)
CREATE TRIGGER "trg_share_effective_jalali_valid_insert" BEFORE INSERT ON "canonical_share_observations" WHEN NOT ((CASE WHEN typeof(NEW."effective_jalali_year") = 'integer' AND NEW."effective_jalali_year" BETWEEN 1 AND 9377 AND typeof(NEW."effective_jalali_month") = 'integer' AND NEW."effective_jalali_month" BETWEEN 1 AND 12 AND typeof(NEW."effective_jalali_day") = 'integer' AND NEW."effective_jalali_day" BETWEEN 1 AND 31 THEN CASE WHEN NEW."effective_jalali_month" BETWEEN 1 AND 6 THEN 1 WHEN NEW."effective_jalali_month" BETWEEN 7 AND 11 THEN CASE WHEN NEW."effective_jalali_day" <= 30 THEN 1 ELSE 0 END WHEN NEW."effective_jalali_month" = 12 THEN CASE WHEN NEW."effective_jalali_day" <= 29 OR (NEW."effective_jalali_day" = 30 AND ((NEW."effective_jalali_year" % 33) IN (1,5,9,13,17,22,26,30))) THEN 1 ELSE 0 END ELSE 0 END ELSE 0 END) = 1) BEGIN SELECT RAISE(ABORT, 'INVALID_JALALI_DATE'); END
[trigger] trg_share_effective_jalali_valid_update (table=canonical_share_observations)
CREATE TRIGGER "trg_share_effective_jalali_valid_update" BEFORE UPDATE ON "canonical_share_observations" WHEN NOT ((CASE WHEN typeof(NEW."effective_jalali_year") = 'integer' AND NEW."effective_jalali_year" BETWEEN 1 AND 9377 AND typeof(NEW."effective_jalali_month") = 'integer' AND NEW."effective_jalali_month" BETWEEN 1 AND 12 AND typeof(NEW."effective_jalali_day") = 'integer' AND NEW."effective_jalali_day" BETWEEN 1 AND 31 THEN CASE WHEN NEW."effective_jalali_month" BETWEEN 1 AND 6 THEN 1 WHEN NEW."effective_jalali_month" BETWEEN 7 AND 11 THEN CASE WHEN NEW."effective_jalali_day" <= 30 THEN 1 ELSE 0 END WHEN NEW."effective_jalali_month" = 12 THEN CASE WHEN NEW."effective_jalali_day" <= 29 OR (NEW."effective_jalali_day" = 30 AND ((NEW."effective_jalali_year" % 33) IN (1,5,9,13,17,22,26,30))) THEN 1 ELSE 0 END ELSE 0 END ELSE 0 END) = 1) BEGIN SELECT RAISE(ABORT, 'INVALID_JALALI_DATE'); END
[trigger] trg_share_observation_insert_guard (table=canonical_share_observations)
CREATE TRIGGER trg_share_observation_insert_guard BEFORE INSERT ON canonical_share_observations WHEN NOT EXISTS (SELECT 1 FROM company_software_lifecycle AS lifecycle WHERE lifecycle.company_id = NEW.company_id AND (NEW.effective_jalali_year > lifecycle.software_use_start_jalali_year OR (NEW.effective_jalali_year = lifecycle.software_use_start_jalali_year AND NEW.effective_jalali_month > lifecycle.software_use_start_jalali_month) OR (NEW.effective_jalali_year = lifecycle.software_use_start_jalali_year AND NEW.effective_jalali_month = lifecycle.software_use_start_jalali_month AND NEW.effective_jalali_day >= lifecycle.software_use_start_jalali_day))) BEGIN SELECT RAISE(ABORT, 'SHARE_EFFECTIVE_DATE_BEFORE_SOFTWARE_USE'); END
[trigger] trg_share_observation_supersedes_guard (table=canonical_share_observations)
CREATE TRIGGER trg_share_observation_supersedes_guard BEFORE INSERT ON canonical_share_observations WHEN NEW.supersedes_observation_id IS NOT NULL AND (NOT EXISTS (SELECT 1 FROM canonical_share_observations AS previous WHERE previous.share_observation_id = NEW.supersedes_observation_id AND previous.company_id = NEW.company_id AND previous.effective_jalali_year = NEW.effective_jalali_year AND previous.effective_jalali_month = NEW.effective_jalali_month AND previous.effective_jalali_day = NEW.effective_jalali_day) OR EXISTS (SELECT 1 FROM canonical_share_observations AS successor WHERE successor.supersedes_observation_id = NEW.supersedes_observation_id)) BEGIN SELECT RAISE(ABORT, 'SHARE_SUPERSESSION_IDENTITY_MISMATCH'); END
[trigger] trg_share_observations_no_delete (table=canonical_share_observations)
CREATE TRIGGER trg_share_observations_no_delete BEFORE DELETE ON canonical_share_observations BEGIN SELECT RAISE(ABORT, 'SHARE_OBSERVATIONS_APPEND_ONLY'); END
[trigger] trg_share_observations_no_update (table=canonical_share_observations)
CREATE TRIGGER trg_share_observations_no_update BEFORE UPDATE ON canonical_share_observations BEGIN SELECT RAISE(ABORT, 'SHARE_OBSERVATIONS_APPEND_ONLY'); END
[trigger] trg_software_use_start_jalali_valid_insert (table=company_software_lifecycle)
CREATE TRIGGER "trg_software_use_start_jalali_valid_insert" BEFORE INSERT ON "company_software_lifecycle" WHEN NOT ((CASE WHEN typeof(NEW."software_use_start_jalali_year") = 'integer' AND NEW."software_use_start_jalali_year" BETWEEN 1 AND 9377 AND typeof(NEW."software_use_start_jalali_month") = 'integer' AND NEW."software_use_start_jalali_month" BETWEEN 1 AND 12 AND typeof(NEW."software_use_start_jalali_day") = 'integer' AND NEW."software_use_start_jalali_day" BETWEEN 1 AND 31 THEN CASE WHEN NEW."software_use_start_jalali_month" BETWEEN 1 AND 6 THEN 1 WHEN NEW."software_use_start_jalali_month" BETWEEN 7 AND 11 THEN CASE WHEN NEW."software_use_start_jalali_day" <= 30 THEN 1 ELSE 0 END WHEN NEW."software_use_start_jalali_month" = 12 THEN CASE WHEN NEW."software_use_start_jalali_day" <= 29 OR (NEW."software_use_start_jalali_day" = 30 AND ((NEW."software_use_start_jalali_year" % 33) IN (1,5,9,13,17,22,26,30))) THEN 1 ELSE 0 END ELSE 0 END ELSE 0 END) = 1) BEGIN SELECT RAISE(ABORT, 'INVALID_JALALI_DATE'); END
[trigger] trg_software_use_start_jalali_valid_update (table=company_software_lifecycle)
CREATE TRIGGER "trg_software_use_start_jalali_valid_update" BEFORE UPDATE ON "company_software_lifecycle" WHEN NOT ((CASE WHEN typeof(NEW."software_use_start_jalali_year") = 'integer' AND NEW."software_use_start_jalali_year" BETWEEN 1 AND 9377 AND typeof(NEW."software_use_start_jalali_month") = 'integer' AND NEW."software_use_start_jalali_month" BETWEEN 1 AND 12 AND typeof(NEW."software_use_start_jalali_day") = 'integer' AND NEW."software_use_start_jalali_day" BETWEEN 1 AND 31 THEN CASE WHEN NEW."software_use_start_jalali_month" BETWEEN 1 AND 6 THEN 1 WHEN NEW."software_use_start_jalali_month" BETWEEN 7 AND 11 THEN CASE WHEN NEW."software_use_start_jalali_day" <= 30 THEN 1 ELSE 0 END WHEN NEW."software_use_start_jalali_month" = 12 THEN CASE WHEN NEW."software_use_start_jalali_day" <= 29 OR (NEW."software_use_start_jalali_day" = 30 AND ((NEW."software_use_start_jalali_year" % 33) IN (1,5,9,13,17,22,26,30))) THEN 1 ELSE 0 END ELSE 0 END ELSE 0 END) = 1) BEGIN SELECT RAISE(ABORT, 'INVALID_JALALI_DATE'); END

=== TABLE STRUCTURE AND ROW COUNTS ===

[TABLE canonical_approvals] row_count=0
PRAGMA table_info: [{'cid': 0, 'name': 'approval_id', 'type': 'INTEGER', 'notnull': 0, 'dflt_value': None, 'pk': 1}, {'cid': 1, 'name': 'approval_ref', 'type': 'VARCHAR(200)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 2, 'name': 'approval_kind', 'type': 'VARCHAR(40)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 3, 'name': 'external_identity', 'type': 'VARCHAR(200)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 4, 'name': 'is_active', 'type': 'BOOLEAN', 'notnull': 1, 'dflt_value': '1', 'pk': 0}, {'cid': 5, 'name': 'scope_json', 'type': 'TEXT', 'notnull': 1, 'dflt_value': "'{}'", 'pk': 0}]
PRAGMA foreign_key_list: []
PRAGMA index_list: [{'seq': 0, 'name': 'sqlite_autoindex_canonical_approvals_2', 'unique': 1, 'origin': 'u', 'partial': 0}, {'seq': 1, 'name': 'sqlite_autoindex_canonical_approvals_1', 'unique': 1, 'origin': 'u', 'partial': 0}]

[TABLE canonical_company_fiscal_calendars] row_count=0
PRAGMA table_info: [{'cid': 0, 'name': 'company_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 1}, {'cid': 1, 'name': 'fiscal_year_start_month', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 2, 'name': 'source_identity', 'type': 'VARCHAR(200)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 3, 'name': 'approval_ref', 'type': 'VARCHAR(200)', 'notnull': 1, 'dflt_value': None, 'pk': 0}]
PRAGMA foreign_key_list: [{'id': 0, 'seq': 0, 'table': 'canonical_approvals', 'from': 'approval_ref', 'to': 'approval_ref', 'on_update': 'NO ACTION', 'on_delete': 'NO ACTION', 'match': 'NONE'}, {'id': 1, 'seq': 0, 'table': 'companies', 'from': 'company_id', 'to': 'company_id', 'on_update': 'NO ACTION', 'on_delete': 'CASCADE', 'match': 'NONE'}]
PRAGMA index_list: []

[TABLE canonical_dimension_members] row_count=0
PRAGMA table_info: [{'cid': 0, 'name': 'member_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 1}, {'cid': 1, 'name': 'dimension_set_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 2, 'name': 'dimension_id', 'type': 'VARCHAR(200)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 3, 'name': 'dimension_value_id', 'type': 'VARCHAR(200)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 4, 'name': 'dimension_approval_ref', 'type': 'VARCHAR(200)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 5, 'name': 'value_approval_ref', 'type': 'VARCHAR(200)', 'notnull': 1, 'dflt_value': None, 'pk': 0}]
PRAGMA foreign_key_list: [{'id': 0, 'seq': 0, 'table': 'canonical_approvals', 'from': 'value_approval_ref', 'to': 'approval_ref', 'on_update': 'NO ACTION', 'on_delete': 'NO ACTION', 'match': 'NONE'}, {'id': 1, 'seq': 0, 'table': 'canonical_approvals', 'from': 'dimension_approval_ref', 'to': 'approval_ref', 'on_update': 'NO ACTION', 'on_delete': 'NO ACTION', 'match': 'NONE'}, {'id': 2, 'seq': 0, 'table': 'canonical_dimension_sets', 'from': 'dimension_set_id', 'to': 'dimension_set_id', 'on_update': 'NO ACTION', 'on_delete': 'CASCADE', 'match': 'NONE'}]
PRAGMA index_list: [{'seq': 0, 'name': 'sqlite_autoindex_canonical_dimension_members_1', 'unique': 1, 'origin': 'u', 'partial': 0}]

[TABLE canonical_dimension_sets] row_count=0
PRAGMA table_info: [{'cid': 0, 'name': 'dimension_set_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 1}, {'cid': 1, 'name': 'canonical_key', 'type': 'VARCHAR(2000)', 'notnull': 1, 'dflt_value': None, 'pk': 0}]
PRAGMA foreign_key_list: []
PRAGMA index_list: [{'seq': 0, 'name': 'sqlite_autoindex_canonical_dimension_sets_1', 'unique': 1, 'origin': 'u', 'partial': 0}]

[TABLE canonical_fact_provenance] row_count=0
PRAGMA table_info: [{'cid': 0, 'name': 'provenance_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 1}, {'cid': 1, 'name': 'fact_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 2, 'name': 'source_identity', 'type': 'VARCHAR(200)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 3, 'name': 'revision_identity', 'type': 'VARCHAR(200)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 4, 'name': 'source_artifact_sha256', 'type': 'VARCHAR(64)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 5, 'name': 'worksheet_ordinal', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 6, 'name': 'worksheet_name', 'type': 'VARCHAR(200)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 7, 'name': 'source_coordinate', 'type': 'VARCHAR(30)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 8, 'name': 'source_value_kind', 'type': 'VARCHAR(20)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 9, 'name': 'extraction_owner', 'type': 'VARCHAR(200)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 10, 'name': 'source_decimal_text', 'type': 'TEXT', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 11, 'name': 'source_token', 'type': 'TEXT', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 12, 'name': 'approval_references_json', 'type': 'TEXT', 'notnull': 1, 'dflt_value': None, 'pk': 0}]
PRAGMA foreign_key_list: [{'id': 0, 'seq': 0, 'table': 'canonical_financial_facts', 'from': 'fact_id', 'to': 'fact_id', 'on_update': 'NO ACTION', 'on_delete': 'CASCADE', 'match': 'NONE'}]
PRAGMA index_list: [{'seq': 0, 'name': 'sqlite_autoindex_canonical_fact_provenance_1', 'unique': 1, 'origin': 'u', 'partial': 0}]

[TABLE canonical_financial_facts] row_count=0
PRAGMA table_info: [{'cid': 0, 'name': 'fact_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 1}, {'cid': 1, 'name': 'report_version_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 2, 'name': 'period_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 3, 'name': 'metric_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 4, 'name': 'dimension_set_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 5, 'name': 'temporal_type', 'type': 'VARCHAR(10)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 6, 'name': 'duration_basis', 'type': 'VARCHAR(12)', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 7, 'name': 'value_integer', 'type': 'BIGINT', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 8, 'name': 'value_state', 'type': 'VARCHAR(24)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 9, 'name': 'value_origin', 'type': 'VARCHAR(24)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 10, 'name': 'source_unit', 'type': 'VARCHAR(100)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 11, 'name': 'source_currency', 'type': 'VARCHAR(30)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 12, 'name': 'source_scale', 'type': 'VARCHAR(50)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 13, 'name': 'scenario', 'type': 'VARCHAR(12)', 'notnull': 1, 'dflt_value': None, 'pk': 0}]
PRAGMA foreign_key_list: [{'id': 0, 'seq': 0, 'table': 'canonical_dimension_sets', 'from': 'dimension_set_id', 'to': 'dimension_set_id', 'on_update': 'NO ACTION', 'on_delete': 'NO ACTION', 'match': 'NONE'}, {'id': 1, 'seq': 0, 'table': 'financial_metrics', 'from': 'metric_id', 'to': 'metric_id', 'on_update': 'NO ACTION', 'on_delete': 'NO ACTION', 'match': 'NONE'}, {'id': 2, 'seq': 0, 'table': 'canonical_financial_periods', 'from': 'period_id', 'to': 'period_id', 'on_update': 'NO ACTION', 'on_delete': 'NO ACTION', 'match': 'NONE'}, {'id': 3, 'seq': 0, 'table': 'canonical_report_versions', 'from': 'report_version_id', 'to': 'canonical_report_version_id', 'on_update': 'NO ACTION', 'on_delete': 'NO ACTION', 'match': 'NONE'}]
PRAGMA index_list: [{'seq': 0, 'name': 'sqlite_autoindex_canonical_financial_facts_1', 'unique': 1, 'origin': 'u', 'partial': 0}]

[TABLE canonical_financial_periods] row_count=0
PRAGMA table_info: [{'cid': 0, 'name': 'period_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 1}, {'cid': 1, 'name': 'company_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 2, 'name': 'temporal_type', 'type': 'VARCHAR(10)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 3, 'name': 'start_year', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 4, 'name': 'start_month', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 5, 'name': 'start_day', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 6, 'name': 'end_year', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 7, 'name': 'end_month', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 8, 'name': 'end_day', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 9, 'name': 'months_length', 'type': 'INTEGER', 'notnull': 0, 'dflt_value': None, 'pk': 0}]
PRAGMA foreign_key_list: [{'id': 0, 'seq': 0, 'table': 'companies', 'from': 'company_id', 'to': 'company_id', 'on_update': 'NO ACTION', 'on_delete': 'NO ACTION', 'match': 'NONE'}]
PRAGMA index_list: [{'seq': 0, 'name': 'sqlite_autoindex_canonical_financial_periods_1', 'unique': 1, 'origin': 'u', 'partial': 0}]

[TABLE canonical_identity_bindings] row_count=0
PRAGMA table_info: [{'cid': 0, 'name': 'binding_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 1}, {'cid': 1, 'name': 'identity_kind', 'type': 'VARCHAR(40)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 2, 'name': 'external_identity', 'type': 'VARCHAR(200)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 3, 'name': 'internal_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 4, 'name': 'approval_ref', 'type': 'VARCHAR(200)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 5, 'name': 'is_active', 'type': 'BOOLEAN', 'notnull': 1, 'dflt_value': None, 'pk': 0}]
PRAGMA foreign_key_list: [{'id': 0, 'seq': 0, 'table': 'canonical_approvals', 'from': 'approval_ref', 'to': 'approval_ref', 'on_update': 'NO ACTION', 'on_delete': 'NO ACTION', 'match': 'NONE'}]
PRAGMA index_list: [{'seq': 0, 'name': 'sqlite_autoindex_canonical_identity_bindings_1', 'unique': 1, 'origin': 'u', 'partial': 0}]

[TABLE canonical_ingestion_audits] row_count=0
PRAGMA table_info: [{'cid': 0, 'name': 'ingestion_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 1}, {'cid': 1, 'name': 'records_accepted', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 2, 'name': 'records_duplicate', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 3, 'name': 'records_rejected', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 4, 'name': 'error_code', 'type': 'VARCHAR(80)', 'notnull': 0, 'dflt_value': None, 'pk': 0}]
PRAGMA foreign_key_list: [{'id': 0, 'seq': 0, 'table': 'ingestion_runs', 'from': 'ingestion_id', 'to': 'ingestion_id', 'on_update': 'NO ACTION', 'on_delete': 'CASCADE', 'match': 'NONE'}]
PRAGMA index_list: []

[TABLE canonical_report_versions] row_count=0
PRAGMA table_info: [{'cid': 0, 'name': 'canonical_report_version_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 1}, {'cid': 1, 'name': 'canonical_report_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 2, 'name': 'external_version_id', 'type': 'VARCHAR(200)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 3, 'name': 'version_number', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 4, 'name': 'publication_datetime', 'type': 'DATETIME', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 5, 'name': 'is_audited', 'type': 'BOOLEAN', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 6, 'name': 'is_restated', 'type': 'BOOLEAN', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 7, 'name': 'scenario_approval_ref', 'type': 'VARCHAR(200)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 8, 'name': 'source_identity', 'type': 'VARCHAR(200)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 9, 'name': 'revision_identity', 'type': 'VARCHAR(200)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 10, 'name': 'source_artifact_sha256', 'type': 'VARCHAR(64)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 11, 'name': 'extraction_standard_id', 'type': 'VARCHAR(200)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 12, 'name': 'extraction_standard_approval_ref', 'type': 'VARCHAR(200)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 13, 'name': 'template_id', 'type': 'VARCHAR(200)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 14, 'name': 'template_version', 'type': 'VARCHAR(100)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 15, 'name': 'template_sha256', 'type': 'VARCHAR(64)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 16, 'name': 'template_approval_ref', 'type': 'VARCHAR(200)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 17, 'name': 'extraction_owner', 'type': 'VARCHAR(200)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 18, 'name': 'supersedes_version_id', 'type': 'INTEGER', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 19, 'name': 'created_at', 'type': 'DATETIME', 'notnull': 1, 'dflt_value': None, 'pk': 0}]
PRAGMA foreign_key_list: [{'id': 0, 'seq': 0, 'table': 'canonical_report_versions', 'from': 'supersedes_version_id', 'to': 'canonical_report_version_id', 'on_update': 'NO ACTION', 'on_delete': 'NO ACTION', 'match': 'NONE'}, {'id': 1, 'seq': 0, 'table': 'canonical_approvals', 'from': 'template_approval_ref', 'to': 'approval_ref', 'on_update': 'NO ACTION', 'on_delete': 'NO ACTION', 'match': 'NONE'}, {'id': 2, 'seq': 0, 'table': 'canonical_approvals', 'from': 'extraction_standard_approval_ref', 'to': 'approval_ref', 'on_update': 'NO ACTION', 'on_delete': 'NO ACTION', 'match': 'NONE'}, {'id': 3, 'seq': 0, 'table': 'canonical_approvals', 'from': 'scenario_approval_ref', 'to': 'approval_ref', 'on_update': 'NO ACTION', 'on_delete': 'NO ACTION', 'match': 'NONE'}, {'id': 4, 'seq': 0, 'table': 'canonical_reports', 'from': 'canonical_report_id', 'to': 'canonical_report_id', 'on_update': 'NO ACTION', 'on_delete': 'NO ACTION', 'match': 'NONE'}]
PRAGMA index_list: [{'seq': 0, 'name': 'sqlite_autoindex_canonical_report_versions_3', 'unique': 1, 'origin': 'u', 'partial': 0}, {'seq': 1, 'name': 'sqlite_autoindex_canonical_report_versions_2', 'unique': 1, 'origin': 'u', 'partial': 0}, {'seq': 2, 'name': 'sqlite_autoindex_canonical_report_versions_1', 'unique': 1, 'origin': 'u', 'partial': 0}]

[TABLE canonical_reports] row_count=0
PRAGMA table_info: [{'cid': 0, 'name': 'canonical_report_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 1}, {'cid': 1, 'name': 'external_report_id', 'type': 'VARCHAR(200)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 2, 'name': 'company_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 3, 'name': 'report_type_id', 'type': 'VARCHAR(200)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 4, 'name': 'title', 'type': 'VARCHAR(300)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 5, 'name': 'created_at', 'type': 'DATETIME', 'notnull': 1, 'dflt_value': None, 'pk': 0}]
PRAGMA foreign_key_list: [{'id': 0, 'seq': 0, 'table': 'companies', 'from': 'company_id', 'to': 'company_id', 'on_update': 'NO ACTION', 'on_delete': 'NO ACTION', 'match': 'NONE'}]
PRAGMA index_list: [{'seq': 0, 'name': 'sqlite_autoindex_canonical_reports_1', 'unique': 1, 'origin': 'u', 'partial': 0}]

[TABLE canonical_share_observations] row_count=0
PRAGMA table_info: [{'cid': 0, 'name': 'share_observation_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 1}, {'cid': 1, 'name': 'company_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 2, 'name': 'shares_outstanding', 'type': 'BIGINT', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 3, 'name': 'effective_jalali_year', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 4, 'name': 'effective_jalali_month', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 5, 'name': 'effective_jalali_day', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 6, 'name': 'recorded_at', 'type': 'DATETIME', 'notnull': 1, 'dflt_value': 'CURRENT_TIMESTAMP', 'pk': 0}, {'cid': 7, 'name': 'supersedes_observation_id', 'type': 'INTEGER', 'notnull': 0, 'dflt_value': None, 'pk': 0}]
PRAGMA foreign_key_list: [{'id': 0, 'seq': 0, 'table': 'canonical_share_observations', 'from': 'supersedes_observation_id', 'to': 'share_observation_id', 'on_update': 'NO ACTION', 'on_delete': 'NO ACTION', 'match': 'NONE'}, {'id': 1, 'seq': 0, 'table': 'companies', 'from': 'company_id', 'to': 'company_id', 'on_update': 'NO ACTION', 'on_delete': 'CASCADE', 'match': 'NONE'}]
PRAGMA index_list: [{'seq': 0, 'name': 'uq_share_observation_root_identity', 'unique': 1, 'origin': 'c', 'partial': 1}, {'seq': 1, 'name': 'sqlite_autoindex_canonical_share_observations_1', 'unique': 1, 'origin': 'u', 'partial': 0}]

[TABLE companies] row_count=1
PRAGMA table_info: [{'cid': 0, 'name': 'company_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 1}, {'cid': 1, 'name': 'national_id', 'type': 'VARCHAR(20)', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 2, 'name': 'ticker', 'type': 'VARCHAR(50)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 3, 'name': 'company_name', 'type': 'VARCHAR(200)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 4, 'name': 'industry_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 5, 'name': 'codal_symbol', 'type': 'VARCHAR(50)', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 6, 'name': 'fiscal_year_end', 'type': 'VARCHAR(10)', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 7, 'name': 'status', 'type': 'VARCHAR(30)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 8, 'name': 'is_active', 'type': 'BOOLEAN', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 9, 'name': 'created_at', 'type': 'DATETIME', 'notnull': 0, 'dflt_value': None, 'pk': 0}]
PRAGMA foreign_key_list: [{'id': 0, 'seq': 0, 'table': 'industries', 'from': 'industry_id', 'to': 'industry_id', 'on_update': 'NO ACTION', 'on_delete': 'NO ACTION', 'match': 'NONE'}]
PRAGMA index_list: [{'seq': 0, 'name': 'uq_company_codal_symbol', 'unique': 1, 'origin': 'c', 'partial': 1}, {'seq': 1, 'name': 'uq_company_ticker', 'unique': 1, 'origin': 'c', 'partial': 0}, {'seq': 2, 'name': 'sqlite_autoindex_companies_1', 'unique': 1, 'origin': 'u', 'partial': 0}]

[TABLE company_software_lifecycle] row_count=0
PRAGMA table_info: [{'cid': 0, 'name': 'company_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 1}, {'cid': 1, 'name': 'software_use_start_jalali_year', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 2, 'name': 'software_use_start_jalali_month', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 3, 'name': 'software_use_start_jalali_day', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}]
PRAGMA foreign_key_list: [{'id': 0, 'seq': 0, 'table': 'companies', 'from': 'company_id', 'to': 'company_id', 'on_update': 'NO ACTION', 'on_delete': 'CASCADE', 'match': 'NONE'}]
PRAGMA index_list: []

[TABLE corporate_actions] row_count=0
PRAGMA table_info: [{'cid': 0, 'name': 'action_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 1}, {'cid': 1, 'name': 'company_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 2, 'name': 'announcement_date', 'type': 'DATE', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 3, 'name': 'effective_date', 'type': 'DATE', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 4, 'name': 'action_type', 'type': 'VARCHAR(50)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 5, 'name': 'old_share_count', 'type': 'INTEGER', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 6, 'name': 'new_share_count', 'type': 'INTEGER', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 7, 'name': 'ratio', 'type': 'NUMERIC(18, 8)', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 8, 'name': 'source', 'type': 'VARCHAR(100)', 'notnull': 0, 'dflt_value': None, 'pk': 0}]
PRAGMA foreign_key_list: [{'id': 0, 'seq': 0, 'table': 'companies', 'from': 'company_id', 'to': 'company_id', 'on_update': 'NO ACTION', 'on_delete': 'NO ACTION', 'match': 'NONE'}]
PRAGMA index_list: [{'seq': 0, 'name': 'sqlite_autoindex_corporate_actions_1', 'unique': 1, 'origin': 'u', 'partial': 0}]

[TABLE derived_financial_fact_inputs] row_count=0
PRAGMA table_info: [{'cid': 0, 'name': 'input_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 1}, {'cid': 1, 'name': 'derived_fact_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 2, 'name': 'normalized_fact_id', 'type': 'INTEGER', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 3, 'name': 'derived_input_fact_id', 'type': 'INTEGER', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 4, 'name': 'input_role', 'type': 'VARCHAR(100)', 'notnull': 1, 'dflt_value': None, 'pk': 0}]
PRAGMA foreign_key_list: [{'id': 0, 'seq': 0, 'table': 'derived_financial_facts', 'from': 'derived_input_fact_id', 'to': 'derived_fact_id', 'on_update': 'NO ACTION', 'on_delete': 'NO ACTION', 'match': 'NONE'}, {'id': 1, 'seq': 0, 'table': 'normalized_financial_facts', 'from': 'normalized_fact_id', 'to': 'fact_id', 'on_update': 'NO ACTION', 'on_delete': 'NO ACTION', 'match': 'NONE'}, {'id': 2, 'seq': 0, 'table': 'derived_financial_facts', 'from': 'derived_fact_id', 'to': 'derived_fact_id', 'on_update': 'NO ACTION', 'on_delete': 'NO ACTION', 'match': 'NONE'}]
PRAGMA index_list: [{'seq': 0, 'name': 'uq_derived_input_derived_source_role', 'unique': 1, 'origin': 'c', 'partial': 1}, {'seq': 1, 'name': 'uq_derived_input_normalized_source_role', 'unique': 1, 'origin': 'c', 'partial': 1}, {'seq': 2, 'name': 'sqlite_autoindex_derived_financial_fact_inputs_1', 'unique': 1, 'origin': 'u', 'partial': 0}]

[TABLE derived_financial_facts] row_count=0
PRAGMA table_info: [{'cid': 0, 'name': 'derived_fact_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 1}, {'cid': 1, 'name': 'company_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 2, 'name': 'period_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 3, 'name': 'metric_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 4, 'name': 'value_irr', 'type': 'NUMERIC(30, 4)', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 5, 'name': 'formula_code', 'type': 'VARCHAR(100)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 6, 'name': 'formula_version', 'type': 'VARCHAR(30)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 7, 'name': 'source_report_version_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 8, 'name': 'quality_status', 'type': 'VARCHAR(20)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 9, 'name': 'data_cutoff_datetime', 'type': 'DATETIME', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 10, 'name': 'calculated_at', 'type': 'DATETIME', 'notnull': 1, 'dflt_value': None, 'pk': 0}]
PRAGMA foreign_key_list: [{'id': 0, 'seq': 0, 'table': 'report_versions', 'from': 'source_report_version_id', 'to': 'report_version_id', 'on_update': 'NO ACTION', 'on_delete': 'NO ACTION', 'match': 'NONE'}, {'id': 1, 'seq': 0, 'table': 'financial_metrics', 'from': 'metric_id', 'to': 'metric_id', 'on_update': 'NO ACTION', 'on_delete': 'NO ACTION', 'match': 'NONE'}, {'id': 2, 'seq': 0, 'table': 'financial_periods', 'from': 'period_id', 'to': 'period_id', 'on_update': 'NO ACTION', 'on_delete': 'NO ACTION', 'match': 'NONE'}, {'id': 3, 'seq': 0, 'table': 'companies', 'from': 'company_id', 'to': 'company_id', 'on_update': 'NO ACTION', 'on_delete': 'NO ACTION', 'match': 'NONE'}]
PRAGMA index_list: [{'seq': 0, 'name': 'sqlite_autoindex_derived_financial_facts_1', 'unique': 1, 'origin': 'u', 'partial': 0}]

[TABLE financial_metrics] row_count=8
PRAGMA table_info: [{'cid': 0, 'name': 'metric_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 1}, {'cid': 1, 'name': 'metric_code', 'type': 'VARCHAR(100)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 2, 'name': 'metric_name', 'type': 'VARCHAR(200)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 3, 'name': 'category', 'type': 'VARCHAR(50)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 4, 'name': 'industry_id', 'type': 'INTEGER', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 5, 'name': 'statement_type', 'type': 'VARCHAR(30)', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 6, 'name': 'parent_metric_id', 'type': 'INTEGER', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 7, 'name': 'value_type', 'type': 'VARCHAR(30)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 8, 'name': 'flow_or_stock', 'type': 'VARCHAR(10)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 9, 'name': 'sign_convention', 'type': 'VARCHAR(20)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 10, 'name': 'is_derived', 'type': 'BOOLEAN', 'notnull': 1, 'dflt_value': None, 'pk': 0}]
PRAGMA foreign_key_list: [{'id': 0, 'seq': 0, 'table': 'financial_metrics', 'from': 'parent_metric_id', 'to': 'metric_id', 'on_update': 'NO ACTION', 'on_delete': 'SET NULL', 'match': 'NONE'}, {'id': 1, 'seq': 0, 'table': 'industries', 'from': 'industry_id', 'to': 'industry_id', 'on_update': 'NO ACTION', 'on_delete': 'SET NULL', 'match': 'NONE'}]
PRAGMA index_list: [{'seq': 0, 'name': 'sqlite_autoindex_financial_metrics_1', 'unique': 1, 'origin': 'u', 'partial': 0}]

[TABLE financial_periods] row_count=2
PRAGMA table_info: [{'cid': 0, 'name': 'period_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 1}, {'cid': 1, 'name': 'company_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 2, 'name': 'period_type', 'type': 'VARCHAR(20)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 3, 'name': 'start_date', 'type': 'DATE', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 4, 'name': 'end_date', 'type': 'DATE', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 5, 'name': 'fiscal_year', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 6, 'name': 'fiscal_quarter', 'type': 'INTEGER', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 7, 'name': 'months_length', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 8, 'name': 'is_ytd', 'type': 'BOOLEAN', 'notnull': 1, 'dflt_value': None, 'pk': 0}]
PRAGMA foreign_key_list: [{'id': 0, 'seq': 0, 'table': 'companies', 'from': 'company_id', 'to': 'company_id', 'on_update': 'NO ACTION', 'on_delete': 'NO ACTION', 'match': 'NONE'}]
PRAGMA index_list: [{'seq': 0, 'name': 'sqlite_autoindex_financial_periods_1', 'unique': 1, 'origin': 'u', 'partial': 0}]

[TABLE fx_conversion_rules] row_count=0
PRAGMA table_info: [{'cid': 0, 'name': 'rule_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 1}, {'cid': 1, 'name': 'metric_type', 'type': 'VARCHAR(30)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 2, 'name': 'conversion_method', 'type': 'VARCHAR(50)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 3, 'name': 'rate_type', 'type': 'VARCHAR(30)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 4, 'name': 'description', 'type': 'VARCHAR(300)', 'notnull': 0, 'dflt_value': None, 'pk': 0}]
PRAGMA foreign_key_list: []
PRAGMA index_list: []

[TABLE fx_rates] row_count=0
PRAGMA table_info: [{'cid': 0, 'name': 'fx_rate_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 1}, {'cid': 1, 'name': 'rate_date', 'type': 'DATE', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 2, 'name': 'jalali_year', 'type': 'INTEGER', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 3, 'name': 'jalali_month', 'type': 'INTEGER', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 4, 'name': 'jalali_day', 'type': 'INTEGER', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 5, 'name': 'currency_from', 'type': 'VARCHAR(10)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 6, 'name': 'currency_to', 'type': 'VARCHAR(10)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 7, 'name': 'rate', 'type': 'NUMERIC(18, 4)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 8, 'name': 'rate_type', 'type': 'VARCHAR(30)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 9, 'name': 'source', 'type': 'VARCHAR(100)', 'notnull': 0, 'dflt_value': None, 'pk': 0}]
PRAGMA foreign_key_list: []
PRAGMA index_list: [{'seq': 0, 'name': 'uq_fx_jalali_identity', 'unique': 1, 'origin': 'c', 'partial': 1}, {'seq': 1, 'name': 'sqlite_autoindex_fx_rates_1', 'unique': 1, 'origin': 'u', 'partial': 0}]

[TABLE industries] row_count=7
PRAGMA table_info: [{'cid': 0, 'name': 'industry_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 1}, {'cid': 1, 'name': 'industry_code', 'type': 'VARCHAR(50)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 2, 'name': 'industry_name', 'type': 'VARCHAR(150)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 3, 'name': 'parent_industry_id', 'type': 'INTEGER', 'notnull': 0, 'dflt_value': None, 'pk': 0}]
PRAGMA foreign_key_list: [{'id': 0, 'seq': 0, 'table': 'industries', 'from': 'parent_industry_id', 'to': 'industry_id', 'on_update': 'NO ACTION', 'on_delete': 'SET NULL', 'match': 'NONE'}]
PRAGMA index_list: [{'seq': 0, 'name': 'sqlite_autoindex_industries_1', 'unique': 1, 'origin': 'u', 'partial': 0}]

[TABLE ingestion_runs] row_count=2
PRAGMA table_info: [{'cid': 0, 'name': 'ingestion_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 1}, {'cid': 1, 'name': 'source', 'type': 'VARCHAR(50)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 2, 'name': 'started_at', 'type': 'DATETIME', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 3, 'name': 'finished_at', 'type': 'DATETIME', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 4, 'name': 'status', 'type': 'VARCHAR(20)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 5, 'name': 'records_found', 'type': 'INTEGER', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 6, 'name': 'records_inserted', 'type': 'INTEGER', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 7, 'name': 'records_updated', 'type': 'INTEGER', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 8, 'name': 'records_failed', 'type': 'INTEGER', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 9, 'name': 'error_log', 'type': 'VARCHAR', 'notnull': 0, 'dflt_value': None, 'pk': 0}]
PRAGMA foreign_key_list: []
PRAGMA index_list: []

[TABLE mapping_decisions] row_count=0
PRAGMA table_info: [{'cid': 0, 'name': 'mapping_decision_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 1}, {'cid': 1, 'name': 'raw_fact_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 2, 'name': 'metric_id', 'type': 'INTEGER', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 3, 'name': 'mapping_rule_id', 'type': 'INTEGER', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 4, 'name': 'mapping_method', 'type': 'VARCHAR(30)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 5, 'name': 'confidence', 'type': 'NUMERIC(5, 2)', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 6, 'name': 'review_status', 'type': 'VARCHAR(20)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 7, 'name': 'composition_role', 'type': 'VARCHAR(20)', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 8, 'name': 'transformation_spec', 'type': 'TEXT', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 9, 'name': 'reviewer', 'type': 'VARCHAR(150)', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 10, 'name': 'reviewed_at', 'type': 'DATETIME', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 11, 'name': 'note', 'type': 'TEXT', 'notnull': 0, 'dflt_value': None, 'pk': 0}]
PRAGMA foreign_key_list: [{'id': 0, 'seq': 0, 'table': 'mapping_rules', 'from': 'mapping_rule_id', 'to': 'mapping_rule_id', 'on_update': 'NO ACTION', 'on_delete': 'NO ACTION', 'match': 'NONE'}, {'id': 1, 'seq': 0, 'table': 'financial_metrics', 'from': 'metric_id', 'to': 'metric_id', 'on_update': 'NO ACTION', 'on_delete': 'NO ACTION', 'match': 'NONE'}, {'id': 2, 'seq': 0, 'table': 'raw_financial_facts', 'from': 'raw_fact_id', 'to': 'raw_fact_id', 'on_update': 'NO ACTION', 'on_delete': 'NO ACTION', 'match': 'NONE'}]
PRAGMA index_list: []

[TABLE mapping_rules] row_count=0
PRAGMA table_info: [{'cid': 0, 'name': 'mapping_rule_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 1}, {'cid': 1, 'name': 'rule_code', 'type': 'VARCHAR(100)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 2, 'name': 'rule_version', 'type': 'VARCHAR(30)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 3, 'name': 'description', 'type': 'TEXT', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 4, 'name': 'is_active', 'type': 'BOOLEAN', 'notnull': 1, 'dflt_value': None, 'pk': 0}]
PRAGMA foreign_key_list: []
PRAGMA index_list: [{'seq': 0, 'name': 'sqlite_autoindex_mapping_rules_1', 'unique': 1, 'origin': 'u', 'partial': 0}]

[TABLE market_daily] row_count=0
PRAGMA table_info: [{'cid': 0, 'name': 'market_data_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 1}, {'cid': 1, 'name': 'company_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 2, 'name': 'trade_date', 'type': 'DATE', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 3, 'name': 'jalali_year', 'type': 'INTEGER', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 4, 'name': 'jalali_month', 'type': 'INTEGER', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 5, 'name': 'jalali_day', 'type': 'INTEGER', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 6, 'name': 'open_price', 'type': 'NUMERIC(18, 2)', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 7, 'name': 'high_price', 'type': 'NUMERIC(18, 2)', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 8, 'name': 'low_price', 'type': 'NUMERIC(18, 2)', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 9, 'name': 'close_price', 'type': 'NUMERIC(18, 2)', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 10, 'name': 'adjusted_close', 'type': 'NUMERIC(18, 2)', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 11, 'name': 'volume', 'type': 'INTEGER', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 12, 'name': 'value', 'type': 'NUMERIC(24, 2)', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 13, 'name': 'trade_count', 'type': 'INTEGER', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 14, 'name': 'source', 'type': 'VARCHAR(100)', 'notnull': 0, 'dflt_value': None, 'pk': 0}]
PRAGMA foreign_key_list: [{'id': 0, 'seq': 0, 'table': 'companies', 'from': 'company_id', 'to': 'company_id', 'on_update': 'NO ACTION', 'on_delete': 'NO ACTION', 'match': 'NONE'}]
PRAGMA index_list: [{'seq': 0, 'name': 'uq_market_daily_jalali_identity', 'unique': 1, 'origin': 'c', 'partial': 1}, {'seq': 1, 'name': 'sqlite_autoindex_market_daily_1', 'unique': 1, 'origin': 'u', 'partial': 0}]

[TABLE normalized_financial_fact_inputs] row_count=0
PRAGMA table_info: [{'cid': 0, 'name': 'input_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 1}, {'cid': 1, 'name': 'normalized_fact_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 2, 'name': 'raw_fact_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 3, 'name': 'mapping_decision_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 4, 'name': 'input_role', 'type': 'VARCHAR(20)', 'notnull': 1, 'dflt_value': None, 'pk': 0}]
PRAGMA foreign_key_list: [{'id': 0, 'seq': 0, 'table': 'mapping_decisions', 'from': 'mapping_decision_id', 'to': 'mapping_decision_id', 'on_update': 'NO ACTION', 'on_delete': 'NO ACTION', 'match': 'NONE'}, {'id': 1, 'seq': 0, 'table': 'raw_financial_facts', 'from': 'raw_fact_id', 'to': 'raw_fact_id', 'on_update': 'NO ACTION', 'on_delete': 'NO ACTION', 'match': 'NONE'}, {'id': 2, 'seq': 0, 'table': 'normalized_financial_facts', 'from': 'normalized_fact_id', 'to': 'fact_id', 'on_update': 'NO ACTION', 'on_delete': 'NO ACTION', 'match': 'NONE'}]
PRAGMA index_list: [{'seq': 0, 'name': 'sqlite_autoindex_normalized_financial_fact_inputs_1', 'unique': 1, 'origin': 'u', 'partial': 0}]

[TABLE normalized_financial_facts] row_count=0
PRAGMA table_info: [{'cid': 0, 'name': 'fact_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 1}, {'cid': 1, 'name': 'company_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 2, 'name': 'period_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 3, 'name': 'metric_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 4, 'name': 'raw_fact_id', 'type': 'INTEGER', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 5, 'name': 'mapping_decision_id', 'type': 'INTEGER', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 6, 'name': 'value_irr', 'type': 'NUMERIC(30, 4)', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 7, 'name': 'source_report_version_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 8, 'name': 'normalization_rule_id', 'type': 'INTEGER', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 9, 'name': 'quality_status', 'type': 'VARCHAR(20)', 'notnull': 1, 'dflt_value': None, 'pk': 0}]
PRAGMA foreign_key_list: [{'id': 0, 'seq': 0, 'table': 'report_versions', 'from': 'source_report_version_id', 'to': 'report_version_id', 'on_update': 'NO ACTION', 'on_delete': 'NO ACTION', 'match': 'NONE'}, {'id': 1, 'seq': 0, 'table': 'mapping_decisions', 'from': 'mapping_decision_id', 'to': 'mapping_decision_id', 'on_update': 'NO ACTION', 'on_delete': 'NO ACTION', 'match': 'NONE'}, {'id': 2, 'seq': 0, 'table': 'raw_financial_facts', 'from': 'raw_fact_id', 'to': 'raw_fact_id', 'on_update': 'NO ACTION', 'on_delete': 'NO ACTION', 'match': 'NONE'}, {'id': 3, 'seq': 0, 'table': 'financial_metrics', 'from': 'metric_id', 'to': 'metric_id', 'on_update': 'NO ACTION', 'on_delete': 'NO ACTION', 'match': 'NONE'}, {'id': 4, 'seq': 0, 'table': 'financial_periods', 'from': 'period_id', 'to': 'period_id', 'on_update': 'NO ACTION', 'on_delete': 'NO ACTION', 'match': 'NONE'}, {'id': 5, 'seq': 0, 'table': 'companies', 'from': 'company_id', 'to': 'company_id', 'on_update': 'NO ACTION', 'on_delete': 'NO ACTION', 'match': 'NONE'}]
PRAGMA index_list: [{'seq': 0, 'name': 'sqlite_autoindex_normalized_financial_facts_1', 'unique': 1, 'origin': 'u', 'partial': 0}]

[TABLE raw_financial_facts] row_count=505
PRAGMA table_info: [{'cid': 0, 'name': 'raw_fact_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 1}, {'cid': 1, 'name': 'company_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 2, 'name': 'report_version_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 3, 'name': 'period_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 4, 'name': 'raw_item_name', 'type': 'VARCHAR(300)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 5, 'name': 'raw_item_code', 'type': 'VARCHAR(100)', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 6, 'name': 'value', 'type': 'NUMERIC(30, 4)', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 7, 'name': 'unit', 'type': 'VARCHAR(50)', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 8, 'name': 'currency', 'type': 'VARCHAR(20)', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 9, 'name': 'source_section', 'type': 'VARCHAR(150)', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 10, 'name': 'source_row', 'type': 'INTEGER', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 11, 'name': 'source_column', 'type': 'VARCHAR(100)', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 12, 'name': 'source_sheet', 'type': 'VARCHAR(150)', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 13, 'name': 'source_column_header', 'type': 'VARCHAR(300)', 'notnull': 0, 'dflt_value': None, 'pk': 0}]
PRAGMA foreign_key_list: [{'id': 0, 'seq': 0, 'table': 'financial_periods', 'from': 'period_id', 'to': 'period_id', 'on_update': 'NO ACTION', 'on_delete': 'NO ACTION', 'match': 'NONE'}, {'id': 1, 'seq': 0, 'table': 'report_versions', 'from': 'report_version_id', 'to': 'report_version_id', 'on_update': 'NO ACTION', 'on_delete': 'NO ACTION', 'match': 'NONE'}, {'id': 2, 'seq': 0, 'table': 'companies', 'from': 'company_id', 'to': 'company_id', 'on_update': 'NO ACTION', 'on_delete': 'NO ACTION', 'match': 'NONE'}]
PRAGMA index_list: []

[TABLE report_versions] row_count=2
PRAGMA table_info: [{'cid': 0, 'name': 'report_version_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 1}, {'cid': 1, 'name': 'report_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 2, 'name': 'version_number', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 3, 'name': 'publication_datetime', 'type': 'DATETIME', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 4, 'name': 'is_current_version', 'type': 'BOOLEAN', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 5, 'name': 'is_restated', 'type': 'BOOLEAN', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 6, 'name': 'supersedes_version_id', 'type': 'INTEGER', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 7, 'name': 'created_at', 'type': 'DATETIME', 'notnull': 0, 'dflt_value': None, 'pk': 0}]
PRAGMA foreign_key_list: [{'id': 0, 'seq': 0, 'table': 'report_versions', 'from': 'supersedes_version_id', 'to': 'report_version_id', 'on_update': 'NO ACTION', 'on_delete': 'NO ACTION', 'match': 'NONE'}, {'id': 1, 'seq': 0, 'table': 'reports', 'from': 'report_id', 'to': 'report_id', 'on_update': 'NO ACTION', 'on_delete': 'NO ACTION', 'match': 'NONE'}]
PRAGMA index_list: [{'seq': 0, 'name': 'uq_report_current_version', 'unique': 1, 'origin': 'c', 'partial': 1}, {'seq': 1, 'name': 'sqlite_autoindex_report_versions_1', 'unique': 1, 'origin': 'u', 'partial': 0}]

[TABLE reports] row_count=2
PRAGMA table_info: [{'cid': 0, 'name': 'report_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 1}, {'cid': 1, 'name': 'company_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 2, 'name': 'report_type', 'type': 'VARCHAR(100)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 3, 'name': 'codal_tracking_id', 'type': 'VARCHAR(100)', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 4, 'name': 'title', 'type': 'VARCHAR(300)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 5, 'name': 'financial_period_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 6, 'name': 'source_url', 'type': 'VARCHAR(500)', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 7, 'name': 'original_report_id', 'type': 'INTEGER', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 8, 'name': 'is_correction', 'type': 'BOOLEAN', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 9, 'name': 'created_at', 'type': 'DATETIME', 'notnull': 0, 'dflt_value': None, 'pk': 0}]
PRAGMA foreign_key_list: [{'id': 0, 'seq': 0, 'table': 'reports', 'from': 'original_report_id', 'to': 'report_id', 'on_update': 'NO ACTION', 'on_delete': 'NO ACTION', 'match': 'NONE'}, {'id': 1, 'seq': 0, 'table': 'financial_periods', 'from': 'financial_period_id', 'to': 'period_id', 'on_update': 'NO ACTION', 'on_delete': 'NO ACTION', 'match': 'NONE'}, {'id': 2, 'seq': 0, 'table': 'companies', 'from': 'company_id', 'to': 'company_id', 'on_update': 'NO ACTION', 'on_delete': 'NO ACTION', 'match': 'NONE'}]
PRAGMA index_list: [{'seq': 0, 'name': 'sqlite_autoindex_reports_1', 'unique': 1, 'origin': 'u', 'partial': 0}]

[TABLE schema_migrations] row_count=13
PRAGMA table_info: [{'cid': 0, 'name': 'version', 'type': 'INTEGER', 'notnull': 0, 'dflt_value': None, 'pk': 1}, {'cid': 1, 'name': 'name', 'type': 'VARCHAR(200)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 2, 'name': 'applied_at', 'type': 'DATETIME', 'notnull': 1, 'dflt_value': None, 'pk': 0}]
PRAGMA foreign_key_list: []
PRAGMA index_list: []

[TABLE share_count_history] row_count=0
PRAGMA table_info: [{'cid': 0, 'name': 'share_history_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 1}, {'cid': 1, 'name': 'company_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 2, 'name': 'effective_date', 'type': 'DATE', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 3, 'name': 'shares_outstanding', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 4, 'name': 'capital', 'type': 'NUMERIC(24, 2)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 5, 'name': 'source', 'type': 'VARCHAR(100)', 'notnull': 0, 'dflt_value': None, 'pk': 0}]
PRAGMA foreign_key_list: [{'id': 0, 'seq': 0, 'table': 'companies', 'from': 'company_id', 'to': 'company_id', 'on_update': 'NO ACTION', 'on_delete': 'NO ACTION', 'match': 'NONE'}]
PRAGMA index_list: [{'seq': 0, 'name': 'sqlite_autoindex_share_count_history_1', 'unique': 1, 'origin': 'u', 'partial': 0}]

=== FOCUSED MIGRATION 9 / COMPATIBILITY DIAGNOSTICS ===
migration_9_ledger_entry: [(9, 'codal_excel_source_metadata', '2026-11-07 11:15:36.865524')]
raw_financial_facts.source_sheet: present; rows=505; non_null=505
raw_financial_facts.source_column_header: present; rows=505; non_null=505
reports.report_type_counts: [{'report_type': 'CODAL_XLSX_TEMP_TEST', 'row_count': 2}]
forecast_versions: row_count=ABSENT
forecast_input_refs: row_count=ABSENT
canonical_and_share_history_tables:
  canonical_approvals: present; row_count=0
  canonical_identity_bindings: present; row_count=0
  canonical_company_fiscal_calendars: present; row_count=0
  canonical_ingestion_audits: present; row_count=0
  canonical_reports: present; row_count=0
  canonical_report_versions: present; row_count=0
  canonical_financial_periods: present; row_count=0
  canonical_dimension_sets: present; row_count=0
  canonical_dimension_members: present; row_count=0
  canonical_financial_facts: present; row_count=0
  canonical_fact_provenance: present; row_count=0
  financial_facts: absent
  canonical_share_observations: present; row_count=0
  company_software_lifecycle: present; row_count=0
  share_count_history: present; row_count=0
  corporate_actions: present; row_count=0
migration_10_11_named_indexes_and_triggers: [{'type': 'index', 'name': 'uq_fx_jalali_identity', 'tbl_name': 'fx_rates', 'sql': 'CREATE UNIQUE INDEX uq_fx_jalali_identity ON fx_rates(jalali_year, jalali_month, jalali_day, currency_from, currency_to, rate_type) WHERE jalali_year IS NOT NULL AND jalali_month IS NOT NULL AND jalali_day IS NOT NULL'}, {'type': 'index', 'name': 'uq_market_daily_jalali_identity', 'tbl_name': 'market_daily', 'sql': 'CREATE UNIQUE INDEX uq_market_daily_jalali_identity ON market_daily(company_id, jalali_year, jalali_month, jalali_day) WHERE jalali_year IS NOT NULL AND jalali_month IS NOT NULL AND jalali_day IS NOT NULL'}, {'type': 'index', 'name': 'uq_share_observation_root_identity', 'tbl_name': 'canonical_share_observations', 'sql': 'CREATE UNIQUE INDEX uq_share_observation_root_identity ON canonical_share_observations (company_id, effective_jalali_year, effective_jalali_month, effective_jalali_day) WHERE supersedes_observation_id IS NULL'}, {'type': 'trigger', 'name': 'trg_company_use_start_immutable', 'tbl_name': 'company_software_lifecycle', 'sql': "CREATE TRIGGER trg_company_use_start_immutable BEFORE UPDATE ON company_software_lifecycle WHEN EXISTS (SELECT 1 FROM canonical_share_observations WHERE company_id = OLD.company_id) BEGIN SELECT RAISE(ABORT, 'COMPANY_SOFTWARE_USE_START_LOCKED'); END"}, {'type': 'trigger', 'name': 'trg_company_use_start_no_delete', 'tbl_name': 'company_software_lifecycle', 'sql': "CREATE TRIGGER trg_company_use_start_no_delete BEFORE DELETE ON company_software_lifecycle WHEN EXISTS (SELECT 1 FROM canonical_share_observations WHERE company_id = OLD.company_id) BEGIN SELECT RAISE(ABORT, 'COMPANY_SOFTWARE_USE_START_LOCKED'); END"}, {'type': 'trigger', 'name': 'trg_fx_jalali_identity_insert_complete', 'tbl_name': 'fx_rates', 'sql': 'CREATE TRIGGER "trg_fx_jalali_identity_insert_complete" BEFORE INSERT ON "fx_rates" WHEN (NEW.jalali_year IS NULL AND (NEW.jalali_month IS NOT NULL OR NEW.jalali_day IS NOT NULL)) OR (NEW.jalali_month IS NULL AND (NEW.jalali_year IS NOT NULL OR NEW.jalali_day IS NOT NULL)) OR (NEW.jalali_day IS NULL AND (NEW.jalali_year IS NOT NULL OR NEW.jalali_month IS NOT NULL)) BEGIN SELECT RAISE(ABORT, \'JALALI_IDENTITY_INCOMPLETE\'); END'}, {'type': 'trigger', 'name': 'trg_fx_jalali_identity_update_complete', 'tbl_name': 'fx_rates', 'sql': 'CREATE TRIGGER "trg_fx_jalali_identity_update_complete" BEFORE UPDATE ON "fx_rates" WHEN (NEW.jalali_year IS NULL AND (NEW.jalali_month IS NOT NULL OR NEW.jalali_day IS NOT NULL)) OR (NEW.jalali_month IS NULL AND (NEW.jalali_year IS NOT NULL OR NEW.jalali_day IS NOT NULL)) OR (NEW.jalali_day IS NULL AND (NEW.jalali_year IS NOT NULL OR NEW.jalali_month IS NOT NULL)) BEGIN SELECT RAISE(ABORT, \'JALALI_IDENTITY_INCOMPLETE\'); END'}, {'type': 'trigger', 'name': 'trg_fx_jalali_valid_insert', 'tbl_name': 'fx_rates', 'sql': 'CREATE TRIGGER "trg_fx_jalali_valid_insert" BEFORE INSERT ON "fx_rates" WHEN NOT (NEW."jalali_year" IS NULL AND NEW."jalali_month" IS NULL AND NEW."jalali_day" IS NULL) AND NOT ((CASE WHEN typeof(NEW."jalali_year") = \'integer\' AND NEW."jalali_year" BETWEEN 1 AND 9377 AND typeof(NEW."jalali_month") = \'integer\' AND NEW."jalali_month" BETWEEN 1 AND 12 AND typeof(NEW."jalali_day") = \'integer\' AND NEW."jalali_day" BETWEEN 1 AND 31 THEN CASE WHEN NEW."jalali_month" BETWEEN 1 AND 6 THEN 1 WHEN NEW."jalali_month" BETWEEN 7 AND 11 THEN CASE WHEN NEW."jalali_day" <= 30 THEN 1 ELSE 0 END WHEN NEW."jalali_month" = 12 THEN CASE WHEN NEW."jalali_day" <= 29 OR (NEW."jalali_day" = 30 AND ((NEW."jalali_year" % 33) IN (1,5,9,13,17,22,26,30))) THEN 1 ELSE 0 END ELSE 0 END ELSE 0 END) = 1) BEGIN SELECT RAISE(ABORT, \'INVALID_JALALI_DATE\'); END'}, {'type': 'trigger', 'name': 'trg_fx_jalali_valid_update', 'tbl_name': 'fx_rates', 'sql': 'CREATE TRIGGER "trg_fx_jalali_valid_update" BEFORE UPDATE ON "fx_rates" WHEN NOT (NEW."jalali_year" IS NULL AND NEW."jalali_month" IS NULL AND NEW."jalali_day" IS NULL) AND NOT ((CASE WHEN typeof(NEW."jalali_year") = \'integer\' AND NEW."jalali_year" BETWEEN 1 AND 9377 AND typeof(NEW."jalali_month") = \'integer\' AND NEW."jalali_month" BETWEEN 1 AND 12 AND typeof(NEW."jalali_day") = \'integer\' AND NEW."jalali_day" BETWEEN 1 AND 31 THEN CASE WHEN NEW."jalali_month" BETWEEN 1 AND 6 THEN 1 WHEN NEW."jalali_month" BETWEEN 7 AND 11 THEN CASE WHEN NEW."jalali_day" <= 30 THEN 1 ELSE 0 END WHEN NEW."jalali_month" = 12 THEN CASE WHEN NEW."jalali_day" <= 29 OR (NEW."jalali_day" = 30 AND ((NEW."jalali_year" % 33) IN (1,5,9,13,17,22,26,30))) THEN 1 ELSE 0 END ELSE 0 END ELSE 0 END) = 1) BEGIN SELECT RAISE(ABORT, \'INVALID_JALALI_DATE\'); END'}, {'type': 'trigger', 'name': 'trg_market_jalali_identity_insert_complete', 'tbl_name': 'market_daily', 'sql': 'CREATE TRIGGER "trg_market_jalali_identity_insert_complete" BEFORE INSERT ON "market_daily" WHEN (NEW.jalali_year IS NULL AND (NEW.jalali_month IS NOT NULL OR NEW.jalali_day IS NOT NULL)) OR (NEW.jalali_month IS NULL AND (NEW.jalali_year IS NOT NULL OR NEW.jalali_day IS NOT NULL)) OR (NEW.jalali_day IS NULL AND (NEW.jalali_year IS NOT NULL OR NEW.jalali_month IS NOT NULL)) BEGIN SELECT RAISE(ABORT, \'JALALI_IDENTITY_INCOMPLETE\'); END'}, {'type': 'trigger', 'name': 'trg_market_jalali_identity_update_complete', 'tbl_name': 'market_daily', 'sql': 'CREATE TRIGGER "trg_market_jalali_identity_update_complete" BEFORE UPDATE ON "market_daily" WHEN (NEW.jalali_year IS NULL AND (NEW.jalali_month IS NOT NULL OR NEW.jalali_day IS NOT NULL)) OR (NEW.jalali_month IS NULL AND (NEW.jalali_year IS NOT NULL OR NEW.jalali_day IS NOT NULL)) OR (NEW.jalali_day IS NULL AND (NEW.jalali_year IS NOT NULL OR NEW.jalali_month IS NOT NULL)) BEGIN SELECT RAISE(ABORT, \'JALALI_IDENTITY_INCOMPLETE\'); END'}, {'type': 'trigger', 'name': 'trg_market_jalali_valid_insert', 'tbl_name': 'market_daily', 'sql': 'CREATE TRIGGER "trg_market_jalali_valid_insert" BEFORE INSERT ON "market_daily" WHEN NOT (NEW."jalali_year" IS NULL AND NEW."jalali_month" IS NULL AND NEW."jalali_day" IS NULL) AND NOT ((CASE WHEN typeof(NEW."jalali_year") = \'integer\' AND NEW."jalali_year" BETWEEN 1 AND 9377 AND typeof(NEW."jalali_month") = \'integer\' AND NEW."jalali_month" BETWEEN 1 AND 12 AND typeof(NEW."jalali_day") = \'integer\' AND NEW."jalali_day" BETWEEN 1 AND 31 THEN CASE WHEN NEW."jalali_month" BETWEEN 1 AND 6 THEN 1 WHEN NEW."jalali_month" BETWEEN 7 AND 11 THEN CASE WHEN NEW."jalali_day" <= 30 THEN 1 ELSE 0 END WHEN NEW."jalali_month" = 12 THEN CASE WHEN NEW."jalali_day" <= 29 OR (NEW."jalali_day" = 30 AND ((NEW."jalali_year" % 33) IN (1,5,9,13,17,22,26,30))) THEN 1 ELSE 0 END ELSE 0 END ELSE 0 END) = 1) BEGIN SELECT RAISE(ABORT, \'INVALID_JALALI_DATE\'); END'}, {'type': 'trigger', 'name': 'trg_market_jalali_valid_update', 'tbl_name': 'market_daily', 'sql': 'CREATE TRIGGER "trg_market_jalali_valid_update" BEFORE UPDATE ON "market_daily" WHEN NOT (NEW."jalali_year" IS NULL AND NEW."jalali_month" IS NULL AND NEW."jalali_day" IS NULL) AND NOT ((CASE WHEN typeof(NEW."jalali_year") = \'integer\' AND NEW."jalali_year" BETWEEN 1 AND 9377 AND typeof(NEW."jalali_month") = \'integer\' AND NEW."jalali_month" BETWEEN 1 AND 12 AND typeof(NEW."jalali_day") = \'integer\' AND NEW."jalali_day" BETWEEN 1 AND 31 THEN CASE WHEN NEW."jalali_month" BETWEEN 1 AND 6 THEN 1 WHEN NEW."jalali_month" BETWEEN 7 AND 11 THEN CASE WHEN NEW."jalali_day" <= 30 THEN 1 ELSE 0 END WHEN NEW."jalali_month" = 12 THEN CASE WHEN NEW."jalali_day" <= 29 OR (NEW."jalali_day" = 30 AND ((NEW."jalali_year" % 33) IN (1,5,9,13,17,22,26,30))) THEN 1 ELSE 0 END ELSE 0 END ELSE 0 END) = 1) BEGIN SELECT RAISE(ABORT, \'INVALID_JALALI_DATE\'); END'}, {'type': 'trigger', 'name': 'trg_share_observation_insert_guard', 'tbl_name': 'canonical_share_observations', 'sql': "CREATE TRIGGER trg_share_observation_insert_guard BEFORE INSERT ON canonical_share_observations WHEN NOT EXISTS (SELECT 1 FROM company_software_lifecycle AS lifecycle WHERE lifecycle.company_id = NEW.company_id AND (NEW.effective_jalali_year > lifecycle.software_use_start_jalali_year OR (NEW.effective_jalali_year = lifecycle.software_use_start_jalali_year AND NEW.effective_jalali_month > lifecycle.software_use_start_jalali_month) OR (NEW.effective_jalali_year = lifecycle.software_use_start_jalali_year AND NEW.effective_jalali_month = lifecycle.software_use_start_jalali_month AND NEW.effective_jalali_day >= lifecycle.software_use_start_jalali_day))) BEGIN SELECT RAISE(ABORT, 'SHARE_EFFECTIVE_DATE_BEFORE_SOFTWARE_USE'); END"}, {'type': 'trigger', 'name': 'trg_share_observation_supersedes_guard', 'tbl_name': 'canonical_share_observations', 'sql': "CREATE TRIGGER trg_share_observation_supersedes_guard BEFORE INSERT ON canonical_share_observations WHEN NEW.supersedes_observation_id IS NOT NULL AND (NOT EXISTS (SELECT 1 FROM canonical_share_observations AS previous WHERE previous.share_observation_id = NEW.supersedes_observation_id AND previous.company_id = NEW.company_id AND previous.effective_jalali_year = NEW.effective_jalali_year AND previous.effective_jalali_month = NEW.effective_jalali_month AND previous.effective_jalali_day = NEW.effective_jalali_day) OR EXISTS (SELECT 1 FROM canonical_share_observations AS successor WHERE successor.supersedes_observation_id = NEW.supersedes_observation_id)) BEGIN SELECT RAISE(ABORT, 'SHARE_SUPERSESSION_IDENTITY_MISMATCH'); END"}, {'type': 'trigger', 'name': 'trg_share_observations_no_delete', 'tbl_name': 'canonical_share_observations', 'sql': "CREATE TRIGGER trg_share_observations_no_delete BEFORE DELETE ON canonical_share_observations BEGIN SELECT RAISE(ABORT, 'SHARE_OBSERVATIONS_APPEND_ONLY'); END"}, {'type': 'trigger', 'name': 'trg_share_observations_no_update', 'tbl_name': 'canonical_share_observations', 'sql': "CREATE TRIGGER trg_share_observations_no_update BEFORE UPDATE ON canonical_share_observations BEGIN SELECT RAISE(ABORT, 'SHARE_OBSERVATIONS_APPEND_ONLY'); END"}]

=== FOREIGN KEY CHECK ===
violations: []

=== INTEGRITY CHECK ===
result: ['ok']