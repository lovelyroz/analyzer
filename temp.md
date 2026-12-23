(analyzer) PS D:\winprojects\analyzer> .\.venv\Scripts\python.exe src\scripts\inspect_database_migration_state.py
working_directory: D:\winprojects\analyzer
configured_sqlite_url: sqlite:///./tehran_stock.db
resolved_database_path: D:\winprojects\analyzer\tehran_stock.db
file_metadata: {'size_bytes': 749568, 'modified_utc': '2026-12-22T10:14:04.673492+00:00', 'is_file': True}
query_only: 1
sqlite_version: 3.45.3
PRAGMA database_list: [{'seq': 0, 'name': 'main', 'file': 'D:\\winprojects\\analyzer\\tehran_stock.db'}]
journal_mode: delete

=== SCHEMA MIGRATION LEDGER ===
entries: [(1, 'baseline_schema', '2026-11-07 11:15:33.002433'), (2, 'mapping_and_derived_schema', '2026-11-07 11:15:33.284333'), (3, 'normalized_fact_multi_source_provenance', '2026-11-07 11:15:33.552182'), (4, 'one_current_report_version', '2026-11-07 11:15:33.861452'), (5, 'market_daily_jalali_components', '2026-11-07 11:15:34.147308'), (6, 'fx_rates_jalali_components', '2026-11-07 11:15:34.434280'), (7, 'forecast_version_repository', '2026-11-07 11:15:35.767386'), (8, 'remove_forecast_output_persistence', '2026-11-07 11:15:36.573913'), (9, 'codal_excel_source_metadata', '2026-11-07 11:15:36.865524'), (10, 'canonical_jalali_excel_writer_after_legacy_v9', '2026-12-01 15:37:50.862518'), (11, 'market_fx_approval_scope_schema_after_legacy_v9', '2026-12-01 15:37:51.926967'), (12, 'canonical_share_history_after_legacy_v9', '2026-12-01 15:37:55.579199'), (13, 'valid_jalali_and_derived_input_guards_after_legacy_v9', '2026-12-01 15:38:01.890965'), (14, 'company_report_template_catalog_after_legacy_v9', '2026-12-18 14:00:40.985410'), (15, 'template_catalog_guard_hardening_after_legacy_v9', '2026-12-18 14:00:41.121419'), (16, 'template_catalog_mutation_hardening_after_legacy_v9', '2026-12-18 14:00:41.205755'), (17, 'canonical_value_conversion_policy_after_legacy_v9', '2026-12-18 14:00:41.308508'), (18, 'shared_bank_template_scope_after_legacy_v9', '2026-12-18 14:00:41.406372'), (19, 'forecast_output_persistence_removed_final_after_legacy_v9', '2026-12-18 14:00:41.498698'), (20, 'nullable_check_integrity_guards_after_legacy_v9', '2026-12-18 14:00:41.589901'), (21, 'migration_2_foreign_key_retrofit_after_legacy_v9', '2026-12-18 14:00:41.676980'), (22, 'industry_catalog_seed_history_after_legacy_v9', '2026-12-18 14:00:41.767008'), (23, 'manual_share_observation_audit_after_legacy_v9', '2026-12-18 14:00:41.871852'), (24, 'versioned_feed_profile_catalog_after_legacy_v9', '2026-12-18 14:00:41.987024'), (25, 'market_csv_source_columns_after_legacy_v9', '2026-12-18 14:00:42.108716'), (26, 'market_daily_correction_workflow_after_legacy_v9', '2026-12-18 14:00:42.194402'), (27, 'application_user_authentication_after_legacy_v9', '2026-12-18 14:00:42.285523'), (28, 'historical_share_effective_dates_before_onboarding_after_legacy_v9', '2026-12-20 16:35:09.910813')]
anomalies: {'non_positive_versions': [], 'invalid_version_rows': [], 'missing_version_names': [], 'duplicate_versions': [], 'gaps_from_1_to_max': [], 'duplicate_names': [], 'lineage_classification': 'HISTORICAL_V9', 'unexpected_version_names': [{'version': 21, 'expected_for_classified_lineage': None, 'observed': 'migration_2_foreign_key_retrofit_after_legacy_v9'}, {'version': 22, 'expected_for_classified_lineage': None, 'observed': 'industry_catalog_seed_history_after_legacy_v9'}, {'version': 23, 'expected_for_classified_lineage': None, 'observed': 'manual_share_observation_audit_after_legacy_v9'}, {'version': 24, 'expected_for_classified_lineage': None, 'observed': 'versioned_feed_profile_catalog_after_legacy_v9'}, {'version': 25, 'expected_for_classified_lineage': None, 'observed': 'market_csv_source_columns_after_legacy_v9'}, {'version': 26, 'expected_for_classified_lineage': None, 'observed': 'market_daily_correction_workflow_after_legacy_v9'}, {'version': 27, 'expected_for_classified_lineage': None, 'observed': 'application_user_authentication_after_legacy_v9'}, {'version': 28, 'expected_for_classified_lineage': None, 'observed': 'historical_share_effective_dates_before_onboarding_after_legacy_v9'}]}

=== FULL SQLITE DDL (user tables/indexes/triggers/views) ===
[table] application_sessions (table=application_sessions)
CREATE TABLE application_sessions (
        session_id INTEGER NOT NULL,
        user_id INTEGER NOT NULL,
        token_sha256 VARCHAR(64) NOT NULL,
        created_at DATETIME DEFAULT CURRENT_TIMESTAMP NOT NULL,
        expires_at DATETIME NOT NULL,
        revoked_at DATETIME,
        PRIMARY KEY (session_id),
        FOREIGN KEY(user_id) REFERENCES application_users (user_id) ON DELETE RESTRICT,
        UNIQUE (token_sha256)
)
[table] application_users (table=application_users)
CREATE TABLE application_users (
        user_id INTEGER NOT NULL,
        username VARCHAR(80) NOT NULL,
        display_name VARCHAR(120) NOT NULL,
        password_salt VARCHAR(64) NOT NULL,
        password_hash VARCHAR(64) NOT NULL,
        role VARCHAR(30) NOT NULL,
        is_active BOOLEAN NOT NULL,
        failed_login_attempts INTEGER DEFAULT '0' NOT NULL,
        locked_until DATETIME,
        created_at DATETIME DEFAULT CURRENT_TIMESTAMP NOT NULL,
        updated_at DATETIME DEFAULT CURRENT_TIMESTAMP NOT NULL,
        last_login_at DATETIME,
        PRIMARY KEY (user_id),
        CONSTRAINT ck_application_user_role CHECK (role IN ('ADMIN','MARKET_APPROVER','VIEWER')),
        CONSTRAINT ck_application_user_username CHECK (length(trim(username)) BETWEEN 3 AND 80),
        CONSTRAINT ck_application_user_password_material CHECK (length(password_salt) >= 16 AND length(password_hash) = 64)
)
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
        scenario VARCHAR(12) NOT NULL, value_conversion_policy VARCHAR(60),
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
[table] canonical_report_types (table=canonical_report_types)
CREATE TABLE canonical_report_types (
        report_type_id VARCHAR(40) NOT NULL,
        display_name VARCHAR(120) NOT NULL,
        PRIMARY KEY (report_type_id),
        CONSTRAINT chk_canonical_report_type_code CHECK (report_type_id IN ('MONTHLY_ACTIVITY','PERIODIC_FINANCIAL'))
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
        created_at DATETIME NOT NULL, template_version_id INTEGER REFERENCES company_table_template_version(template_version_id) ON DELETE RESTRICT,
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
        supersedes_observation_id INTEGER, recorded_by VARCHAR(120), change_reason VARCHAR(500),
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
[table] company_table_template (table=company_table_template)
CREATE TABLE company_table_template (
        template_id VARCHAR(200) NOT NULL,
        scope_type VARCHAR(12) DEFAULT 'COMPANY' NOT NULL,
        company_id INTEGER,
        industry_code VARCHAR(50),
        report_type_id VARCHAR(40) NOT NULL,
        created_at DATETIME NOT NULL,
        created_by VARCHAR(200) NOT NULL,
        PRIMARY KEY (template_id),
        CONSTRAINT chk_company_template_scope CHECK ((scope_type = 'COMPANY' AND company_id IS NOT NULL AND industry_code IS NULL) OR (scope_type = 'INDUSTRY' AND company_id IS NULL AND industry_code IS NOT NULL AND industry_code = 'BANK')),
        CONSTRAINT chk_template_id_nonempty CHECK (length(trim(template_id)) > 0),
        FOREIGN KEY(company_id) REFERENCES companies (company_id) ON DELETE RESTRICT,
        FOREIGN KEY(industry_code) REFERENCES industries (industry_code) ON DELETE RESTRICT,
        FOREIGN KEY(report_type_id) REFERENCES canonical_report_types (report_type_id) ON DELETE RESTRICT
)
[table] company_table_template_version (table=company_table_template_version)
CREATE TABLE company_table_template_version (
        template_version_id INTEGER NOT NULL,
        template_id VARCHAR(200) NOT NULL,
        version_number INTEGER NOT NULL,
        version_label VARCHAR(100) NOT NULL,
        status VARCHAR(10) NOT NULL,
        source_workbook_sha256 VARCHAR(64) NOT NULL,
        template_sha256 VARCHAR(64) NOT NULL,
        template_schema_version INTEGER NOT NULL,
        created_at DATETIME NOT NULL,
        created_by VARCHAR(200) NOT NULL,
        approved_at DATETIME,
        approved_by VARCHAR(200),
        approval_ref VARCHAR(200),
        retired_at DATETIME,
        retired_by VARCHAR(200),
        supersedes_version_id INTEGER,
        PRIMARY KEY (template_version_id),
        CONSTRAINT fk_template_version_supersedes_same_template FOREIGN KEY(supersedes_version_id, template_id) REFERENCES company_table_template_version (template_version_id, template_id) ON DELETE RESTRICT,
        CONSTRAINT uq_template_version_number UNIQUE (template_id, version_number),
        CONSTRAINT uq_template_version_label UNIQUE (template_id, version_label),
        CONSTRAINT uq_template_version_exact_identity UNIQUE (template_version_id, template_id, version_label, template_sha256),
        CONSTRAINT uq_template_version_scope_identity UNIQUE (template_version_id, template_id),
        CONSTRAINT uq_template_version_successor UNIQUE (template_id, supersedes_version_id),
        CONSTRAINT chk_template_version_positive CHECK (version_number > 0),
        CONSTRAINT chk_template_version_label_nonempty CHECK (length(trim(version_label)) > 0),
        CONSTRAINT chk_template_version_status CHECK (status IN ('DRAFT','APPROVED','RETIRED')),
        CONSTRAINT chk_template_schema_version_positive CHECK (template_schema_version > 0),
        CONSTRAINT chk_template_source_sha256 CHECK (length(source_workbook_sha256) = 64 AND source_workbook_sha256 NOT GLOB '*[^0-9a-fA-F]*'),
        CONSTRAINT chk_template_sha256 CHECK (length(template_sha256) = 64 AND template_sha256 NOT GLOB '*[^0-9a-fA-F]*'),
        CONSTRAINT chk_template_version_lifecycle_fields CHECK ((status = 'DRAFT' AND approved_at IS NULL AND approved_by IS NULL AND approval_ref IS NULL AND retired_at IS NULL AND retired_by IS NULL) OR (status = 'APPROVED' AND approved_at IS NOT NULL AND approved_by IS NOT NULL AND length(trim(approved_by)) > 0 AND approval_ref IS NOT NULL AND retired_at IS NULL AND retired_by IS NULL) OR (status = 'RETIRED' AND retired_at IS NOT NULL AND retired_by IS NOT NULL AND length(trim(retired_by)) > 0 AND ((approved_at IS NULL AND approved_by IS NULL AND approval_ref IS NULL) OR (approved_at IS NOT NULL AND approved_by IS NOT NULL AND length(trim(approved_by)) > 0 AND approval_ref IS NOT NULL)))),
        CONSTRAINT chk_template_version_not_self_superseding CHECK (supersedes_version_id IS NULL OR supersedes_version_id != template_version_id),
        FOREIGN KEY(template_id) REFERENCES company_table_template (template_id) ON DELETE RESTRICT,
        FOREIGN KEY(approval_ref) REFERENCES canonical_approvals (approval_ref) ON DELETE RESTRICT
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
[table] feed_profile_fx_config (table=feed_profile_fx_config)
CREATE TABLE feed_profile_fx_config (
        feed_profile_version_id INTEGER NOT NULL,
        source_identity VARCHAR(120) NOT NULL,
        rate_type VARCHAR(30) NOT NULL,
        currency_from VARCHAR(3) NOT NULL,
        currency_to VARCHAR(3) NOT NULL,
        quote_side VARCHAR(8) NOT NULL,
        input_unit VARCHAR(12) NOT NULL,
        canonical_unit VARCHAR(12) NOT NULL,
        multiplier INTEGER NOT NULL,
        calendar VARCHAR(12) DEFAULT 'JALALI' NOT NULL,
        config_json TEXT NOT NULL,
        PRIMARY KEY (feed_profile_version_id),
        CONSTRAINT chk_feed_fx_v1_rate_type CHECK (rate_type IN ('FREE_MARKET','EXCHANGE_CENTER')),
        CONSTRAINT chk_feed_fx_currency_pair CHECK (currency_from='USD' AND currency_to='IRR'),
        CONSTRAINT chk_feed_fx_quote_side CHECK (quote_side='SELL'),
        CONSTRAINT chk_feed_fx_conversion CHECK ((rate_type='FREE_MARKET' AND input_unit='TOMAN' AND canonical_unit='RIAL' AND multiplier=10) OR (rate_type='EXCHANGE_CENTER' AND input_unit='RIAL' AND canonical_unit='RIAL' AND multiplier=1)),
        CONSTRAINT chk_feed_fx_calendar CHECK (calendar='JALALI'),
        FOREIGN KEY(feed_profile_version_id) REFERENCES feed_profile_versions (feed_profile_version_id) ON DELETE RESTRICT
)
[table] feed_profile_market_config (table=feed_profile_market_config)
CREATE TABLE feed_profile_market_config (
        feed_profile_version_id INTEGER NOT NULL,
        company_id INTEGER NOT NULL,
        ticker VARCHAR(100) NOT NULL,
        market_identity VARCHAR(80) NOT NULL,
        source_identity VARCHAR(120) NOT NULL,
        calendar VARCHAR(12) DEFAULT 'JALALI' NOT NULL,
        config_json TEXT NOT NULL,
        PRIMARY KEY (feed_profile_version_id),
        CONSTRAINT chk_feed_market_ticker CHECK (length(trim(ticker)) BETWEEN 1 AND 100),
        CONSTRAINT chk_feed_market_identity CHECK (length(trim(market_identity)) BETWEEN 1 AND 80),
        CONSTRAINT chk_feed_market_calendar CHECK (calendar = 'JALALI'),
        FOREIGN KEY(feed_profile_version_id) REFERENCES feed_profile_versions (feed_profile_version_id) ON DELETE RESTRICT,
        FOREIGN KEY(company_id) REFERENCES companies (company_id) ON DELETE RESTRICT
)
[table] feed_profile_versions (table=feed_profile_versions)
CREATE TABLE feed_profile_versions (
        feed_profile_version_id INTEGER NOT NULL,
        feed_profile_id INTEGER NOT NULL,
        version_number INTEGER NOT NULL,
        config_schema_version INTEGER DEFAULT 1 NOT NULL,
        config_sha256 VARCHAR(64) NOT NULL,
        status VARCHAR(12) DEFAULT 'DRAFT' NOT NULL,
        approval_ref VARCHAR(200),
        approved_by VARCHAR(120),
        approved_at DATETIME,
        retired_by VARCHAR(120),
        retired_at DATETIME,
        supersedes_version_id INTEGER,
        created_at DATETIME NOT NULL,
        created_by VARCHAR(120) NOT NULL,
        PRIMARY KEY (feed_profile_version_id),
        CONSTRAINT uq_feed_profile_version_number UNIQUE (feed_profile_id, version_number),
        CONSTRAINT uq_feed_profile_single_successor UNIQUE (feed_profile_id, supersedes_version_id),
        CONSTRAINT chk_feed_profile_version_positive CHECK (version_number > 0),
        CONSTRAINT chk_feed_profile_schema_version_positive CHECK (config_schema_version > 0),
        CONSTRAINT chk_feed_profile_digest_length CHECK (length(config_sha256) = 64),
        CONSTRAINT chk_feed_profile_version_status CHECK (status IN ('DRAFT','APPROVED','RETIRED')),
        CONSTRAINT chk_feed_profile_version_lifecycle CHECK ((status='DRAFT' AND approval_ref IS NULL AND approved_by IS NULL AND approved_at IS NULL AND retired_by IS NULL AND retired_at IS NULL) OR (status='APPROVED' AND approval_ref IS NOT NULL AND approved_by IS NOT NULL AND approved_at IS NOT NULL AND retired_by IS NULL AND retired_at IS NULL) OR (status='RETIRED' AND approval_ref IS NOT NULL AND approved_by IS NOT NULL AND approved_at IS NOT NULL AND retired_by IS NOT NULL AND retired_at IS NOT NULL)),
        FOREIGN KEY(feed_profile_id) REFERENCES feed_profiles (feed_profile_id) ON DELETE RESTRICT,
        FOREIGN KEY(approval_ref) REFERENCES canonical_approvals (approval_ref) ON DELETE RESTRICT,
        FOREIGN KEY(supersedes_version_id) REFERENCES feed_profile_versions (feed_profile_version_id) ON DELETE RESTRICT
)
[table] feed_profiles (table=feed_profiles)
CREATE TABLE feed_profiles (
        feed_profile_id INTEGER NOT NULL,
        domain VARCHAR(16) NOT NULL,
        profile_key VARCHAR(120) NOT NULL,
        company_id INTEGER,
        created_at DATETIME NOT NULL,
        created_by VARCHAR(120) NOT NULL,
        PRIMARY KEY (feed_profile_id),
        CONSTRAINT uq_feed_profile_domain_key UNIQUE (domain, profile_key),
        CONSTRAINT chk_feed_profile_domain CHECK (domain IN ('MARKET','FX')),
        CONSTRAINT chk_feed_profile_company_scope CHECK ((domain='MARKET' AND company_id IS NOT NULL) OR (domain='FX' AND company_id IS NULL)),
        CONSTRAINT chk_feed_profile_key CHECK (length(trim(profile_key)) BETWEEN 1 AND 120),
        CONSTRAINT chk_feed_profile_created_by CHECK (length(trim(created_by)) BETWEEN 1 AND 120),
        FOREIGN KEY(company_id) REFERENCES companies (company_id) ON DELETE RESTRICT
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
[table] industry_catalog_seed_history (table=industry_catalog_seed_history)
CREATE TABLE industry_catalog_seed_history (seed_version INTEGER PRIMARY KEY CHECK (seed_version > 0), catalog_name VARCHAR(100) NOT NULL, definition_sha256 VARCHAR(64) NOT NULL CHECK (length(definition_sha256) = 64), applied_at DATETIME NOT NULL)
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
        error_log VARCHAR, feed_profile_version_id INTEGER REFERENCES feed_profile_versions(feed_profile_version_id) ON DELETE RESTRICT,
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
        source VARCHAR(100), source_jalali_date VARCHAR(20), source_ticker VARCHAR(100), source_name VARCHAR(200),
        PRIMARY KEY (market_data_id),
        CONSTRAINT uq_company_trade_date UNIQUE (company_id, trade_date),
        CONSTRAINT chk_jalali_month CHECK (jalali_month IS NULL OR (jalali_month >= 1 AND jalali_month <= 12)),
        CONSTRAINT chk_jalali_day CHECK (jalali_day IS NULL OR (jalali_day >= 1 AND jalali_day <= 31)),
        FOREIGN KEY(company_id) REFERENCES companies (company_id)
)
[table] market_daily_corrections (table=market_daily_corrections)
CREATE TABLE market_daily_corrections (
        correction_id INTEGER NOT NULL,
        market_data_id INTEGER NOT NULL,
        prior_payload_json VARCHAR NOT NULL,
        corrected_payload_json VARCHAR NOT NULL,
        reason VARCHAR(500) NOT NULL,
        authorized_actor VARCHAR(120) NOT NULL,
        recorded_at DATETIME DEFAULT CURRENT_TIMESTAMP NOT NULL,
        PRIMARY KEY (correction_id),
        CONSTRAINT chk_market_correction_reason CHECK (length(trim(reason)) > 0 AND length(reason) <= 500),
        CONSTRAINT chk_market_correction_actor CHECK (length(trim(authorized_actor)) > 0 AND length(authorized_actor) <= 120),
        CONSTRAINT chk_market_correction_changes_payload CHECK (prior_payload_json != corrected_payload_json),
        CONSTRAINT uq_market_correction_prior_payload UNIQUE (market_data_id, prior_payload_json),
        FOREIGN KEY(market_data_id) REFERENCES market_daily (market_data_id) ON DELETE RESTRICT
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
[table] template_column_slot (table=template_column_slot)
CREATE TABLE template_column_slot (
        column_slot_id INTEGER NOT NULL,
        node_id INTEGER NOT NULL,
        slot_code VARCHAR(100) NOT NULL,
        ordinal INTEGER NOT NULL,
        source_column_index INTEGER NOT NULL,
        column_role VARCHAR(20) NOT NULL,
        header_path_key VARCHAR(500),
        PRIMARY KEY (column_slot_id),
        CONSTRAINT uq_template_column_slot_code UNIQUE (node_id, slot_code),
        CONSTRAINT uq_template_column_slot_order UNIQUE (node_id, ordinal),
        CONSTRAINT uq_template_column_slot_source UNIQUE (node_id, source_column_index),
        CONSTRAINT chk_template_column_slot_positive CHECK (ordinal > 0 AND source_column_index > 0),
        CONSTRAINT chk_template_column_role CHECK (column_role IN ('DATA','LABEL','CONTEXT','UNCLASSIFIED')),
        FOREIGN KEY(node_id) REFERENCES template_layout_node (node_id) ON DELETE RESTRICT
)
[table] template_extraction_span (table=template_extraction_span)
CREATE TABLE template_extraction_span (
        span_id INTEGER NOT NULL,
        node_id INTEGER NOT NULL,
        source_column_index INTEGER NOT NULL,
        start_row INTEGER NOT NULL,
        end_row INTEGER NOT NULL,
        value_state_policy VARCHAR(30) NOT NULL,
        span_order INTEGER NOT NULL,
        PRIMARY KEY (span_id),
        CONSTRAINT uq_template_extraction_span UNIQUE (node_id, source_column_index, start_row, end_row),
        CONSTRAINT uq_template_extraction_span_order UNIQUE (node_id, span_order),
        CONSTRAINT chk_template_extraction_span_bounds CHECK (source_column_index > 0 AND start_row > 0 AND end_row >= start_row),
        CONSTRAINT chk_template_extraction_span_policy CHECK (value_state_policy = 'BLANK_GRAY_AS_ZERO'),
        CONSTRAINT chk_template_extraction_span_order_positive CHECK (span_order > 0),
        FOREIGN KEY(node_id) REFERENCES template_layout_node (node_id) ON DELETE RESTRICT
)
[table] template_header_binding (table=template_header_binding)
CREATE TABLE template_header_binding (
        node_id INTEGER NOT NULL,
        binding_mode VARCHAR(10) NOT NULL,
        source_node_id INTEGER,
        definition_version INTEGER,
        PRIMARY KEY (node_id),
        CONSTRAINT chk_template_header_binding_mode CHECK (binding_mode IN ('OWN','INHERIT')),
        CONSTRAINT chk_template_header_binding_source CHECK ((binding_mode = 'OWN' AND source_node_id IS NULL) OR (binding_mode = 'INHERIT' AND source_node_id IS NOT NULL)),
        CONSTRAINT chk_template_header_definition_version CHECK (definition_version IS NULL OR definition_version > 0), 
        FOREIGN KEY(node_id) REFERENCES template_layout_node (node_id) ON DELETE RESTRICT,
        FOREIGN KEY(source_node_id) REFERENCES template_layout_node (node_id) ON DELETE RESTRICT
)
[table] template_header_cell (table=template_header_cell)
CREATE TABLE template_header_cell (
        header_cell_id INTEGER NOT NULL,
        node_id INTEGER NOT NULL,
        ordinal INTEGER NOT NULL,
        cell_coordinate VARCHAR(30) NOT NULL,
        expected_text TEXT NOT NULL,
        PRIMARY KEY (header_cell_id),
        CONSTRAINT uq_template_header_cell_order UNIQUE (node_id, ordinal),
        CONSTRAINT uq_template_header_cell_coordinate UNIQUE (node_id, cell_coordinate),
        CONSTRAINT chk_template_header_cell_order_positive CHECK (ordinal > 0),
        FOREIGN KEY(node_id) REFERENCES template_layout_node (node_id) ON DELETE RESTRICT
)
[table] template_layout_node (table=template_layout_node)
CREATE TABLE template_layout_node (
        node_id INTEGER NOT NULL,
        worksheet_id INTEGER NOT NULL,
        template_version_id INTEGER NOT NULL,
        parent_node_id INTEGER,
        node_kind VARCHAR(10) NOT NULL,
        node_code VARCHAR(100) NOT NULL,
        display_name VARCHAR(200) NOT NULL,
        order_index INTEGER NOT NULL,
        min_row INTEGER NOT NULL,
        max_row INTEGER NOT NULL,
        min_column INTEGER NOT NULL,
        max_column INTEGER NOT NULL,
        title_cell_coordinate VARCHAR(30),
        title_text TEXT,
        title_search_range VARCHAR(50),
        marker_cell_coordinate VARCHAR(30),
        marker_text TEXT,
        structural_fingerprint VARCHAR(64),
        PRIMARY KEY (node_id),
        CONSTRAINT fk_template_node_worksheet_version FOREIGN KEY(worksheet_id, template_version_id) REFERENCES template_worksheet (worksheet_id, template_version_id) ON DELETE RESTRICT,
        CONSTRAINT fk_template_node_parent_same_worksheet FOREIGN KEY(parent_node_id, worksheet_id) REFERENCES template_layout_node (node_id, worksheet_id) ON DELETE RESTRICT,
        CONSTRAINT uq_template_node_code UNIQUE (worksheet_id, node_code),
        CONSTRAINT uq_template_node_order UNIQUE (worksheet_id, order_index),
        CONSTRAINT uq_template_node_worksheet_identity UNIQUE (node_id, worksheet_id),
        CONSTRAINT chk_template_node_kind CHECK (node_kind IN ('TABLE','SUBTABLE')),
        CONSTRAINT chk_template_node_order_positive CHECK (order_index > 0),
        CONSTRAINT chk_template_node_bounds CHECK (min_row > 0 AND max_row >= min_row AND min_column > 0 AND max_column >= min_column),
        CONSTRAINT chk_template_node_parent_title_marker CHECK ((node_kind = 'TABLE' AND parent_node_id IS NULL AND title_cell_coordinate IS NOT NULL AND title_text IS NOT NULL) OR (node_kind = 'SUBTABLE' AND parent_node_id IS NOT NULL AND marker_cell_coordinate IS NOT NULL AND marker_text IS NOT NULL))
)
[table] template_node_range (table=template_node_range)
CREATE TABLE template_node_range (
        range_id INTEGER NOT NULL,
        node_id INTEGER NOT NULL,
        range_role VARCHAR(20) NOT NULL,
        range_order INTEGER NOT NULL,
        header_level INTEGER,
        min_row INTEGER NOT NULL,
        max_row INTEGER NOT NULL,
        min_column INTEGER NOT NULL,
        max_column INTEGER NOT NULL,
        source_a1_range VARCHAR(50) NOT NULL,
        PRIMARY KEY (range_id),
        CONSTRAINT uq_template_node_range_order UNIQUE (node_id, range_role, range_order),
        CONSTRAINT chk_template_range_role CHECK (range_role IN ('HEADER','BODY','FOOTER','EXCLUSION','TITLE_SEARCH')), 
        CONSTRAINT chk_template_range_order_positive CHECK (range_order > 0),
        CONSTRAINT chk_template_range_bounds CHECK (min_row > 0 AND max_row >= min_row AND min_column > 0 AND max_column >= min_column),
        CONSTRAINT chk_template_header_level CHECK (header_level IS NULL OR header_level > 0),
        CONSTRAINT chk_template_header_range_level CHECK ((range_role = 'HEADER' AND header_level IS NOT NULL) OR (range_role != 'HEADER' AND header_level IS NULL)),
        FOREIGN KEY(node_id) REFERENCES template_layout_node (node_id) ON DELETE RESTRICT
)
[table] template_worksheet (table=template_worksheet)
CREATE TABLE template_worksheet (
        worksheet_id INTEGER NOT NULL,
        template_version_id INTEGER NOT NULL,
        sample_ordinal INTEGER NOT NULL,
        sample_name VARCHAR(200) NOT NULL,
        identity_strategy VARCHAR(40) NOT NULL,
        is_required BOOLEAN NOT NULL,
        PRIMARY KEY (worksheet_id),
        CONSTRAINT uq_template_worksheet_ordinal UNIQUE (template_version_id, sample_ordinal),
        CONSTRAINT uq_template_worksheet_name UNIQUE (template_version_id, sample_name),
        CONSTRAINT uq_template_worksheet_scope UNIQUE (worksheet_id, template_version_id),
        CONSTRAINT chk_template_worksheet_ordinal_positive CHECK (sample_ordinal > 0),
        CONSTRAINT chk_template_worksheet_identity_strategy CHECK (identity_strategy IN ('NAME_AND_ORDINAL')),
        FOREIGN KEY(template_version_id) REFERENCES company_table_template_version (template_version_id) ON DELETE RESTRICT
)
[index] ix_application_sessions_user_id (table=application_sessions)
CREATE INDEX ix_application_sessions_user_id ON application_sessions (user_id)
[index] ix_application_users_username (table=application_users)
CREATE UNIQUE INDEX ix_application_users_username ON application_users (username)
[index] ix_company_template_version_status (table=company_table_template_version)
CREATE INDEX ix_company_template_version_status ON company_table_template_version (template_id, status, version_number)
[index] ix_market_daily_corrections_market_data_id (table=market_daily_corrections)
CREATE INDEX ix_market_daily_corrections_market_data_id ON market_daily_corrections (market_data_id)
[index] ix_template_extraction_span_column_row (table=template_extraction_span)
CREATE INDEX ix_template_extraction_span_column_row ON template_extraction_span (node_id, source_column_index, start_row)
[index] uq_company_codal_symbol (table=companies)
CREATE UNIQUE INDEX uq_company_codal_symbol ON companies(codal_symbol) WHERE codal_symbol IS NOT NULL
[index] uq_company_template_one_approved (table=company_table_template_version)
CREATE UNIQUE INDEX uq_company_template_one_approved ON company_table_template_version (template_id) WHERE status = 'APPROVED'
[index] uq_company_template_report_type (table=company_table_template)
CREATE UNIQUE INDEX uq_company_template_report_type ON company_table_template (company_id, report_type_id) WHERE scope_type = 'COMPANY'
[index] uq_company_ticker (table=companies)
CREATE UNIQUE INDEX uq_company_ticker ON companies(ticker)
[index] uq_derived_input_derived_source_role (table=derived_financial_fact_inputs)
CREATE UNIQUE INDEX uq_derived_input_derived_source_role ON derived_financial_fact_inputs(derived_fact_id, derived_input_fact_id, input_role) WHERE derived_input_fact_id IS NOT NULL
[index] uq_derived_input_normalized_source_role (table=derived_financial_fact_inputs)
CREATE UNIQUE INDEX uq_derived_input_normalized_source_role ON derived_financial_fact_inputs(derived_fact_id, normalized_fact_id, input_role) WHERE normalized_fact_id IS NOT NULL
[index] uq_feed_profile_market_company (table=feed_profiles)
CREATE UNIQUE INDEX uq_feed_profile_market_company ON feed_profiles (company_id) WHERE domain = 'MARKET'
[index] uq_feed_profile_one_approved_version (table=feed_profile_versions)
CREATE UNIQUE INDEX uq_feed_profile_one_approved_version ON feed_profile_versions (feed_profile_id) WHERE status = 'APPROVED'
[index] uq_fx_jalali_identity (table=fx_rates)
CREATE UNIQUE INDEX uq_fx_jalali_identity ON fx_rates(jalali_year, jalali_month, jalali_day, currency_from, currency_to, rate_type) WHERE jalali_year IS NOT NULL AND jalali_month IS NOT NULL AND jalali_day IS NOT NULL
[index] uq_industry_template_report_type (table=company_table_template)
CREATE UNIQUE INDEX uq_industry_template_report_type ON company_table_template (industry_code, report_type_id) WHERE scope_type = 'INDUSTRY'
[index] uq_market_daily_jalali_identity (table=market_daily)
CREATE UNIQUE INDEX uq_market_daily_jalali_identity ON market_daily(company_id, jalali_year, jalali_month, jalali_day) WHERE jalali_year IS NOT NULL AND jalali_month IS NOT NULL AND jalali_day IS NOT NULL
[index] uq_report_current_version (table=report_versions)
CREATE UNIQUE INDEX uq_report_current_version ON report_versions (report_id) WHERE is_current_version IS 1
[index] uq_share_observation_root_identity (table=canonical_share_observations)
CREATE UNIQUE INDEX uq_share_observation_root_identity ON canonical_share_observations (company_id, effective_jalali_year, effective_jalali_month, effective_jalali_day) WHERE supersedes_observation_id IS NULL
[trigger] trg_application_session_no_delete (table=application_sessions)
CREATE TRIGGER trg_application_session_no_delete BEFORE DELETE ON application_sessions BEGIN SELECT RAISE(ABORT,'APPLICATION_SESSION_DELETE_FORBIDDEN'); END
[trigger] trg_application_session_update_guard (table=application_sessions)
CREATE TRIGGER trg_application_session_update_guard BEFORE UPDATE ON application_sessions WHEN NEW.session_id!=OLD.session_id OR NEW.user_id!=OLD.user_id OR NEW.token_sha256!=OLD.token_sha256 OR NEW.created_at!=OLD.created_at OR NEW.expires_at!=OLD.expires_at OR OLD.revoked_at IS NOT NULL OR NEW.revoked_at IS NULL BEGIN SELECT RAISE(ABORT,'APPLICATION_SESSION_IMMUTABLE'); END
[trigger] trg_application_user_identity_immutable (table=application_users)
CREATE TRIGGER trg_application_user_identity_immutable BEFORE UPDATE OF username, display_name, password_salt, created_at ON application_users BEGIN SELECT RAISE(ABORT,'APPLICATION_USER_IDENTITY_IMMUTABLE'); END
[trigger] trg_application_user_no_delete (table=application_users)
CREATE TRIGGER trg_application_user_no_delete BEFORE DELETE ON application_users BEGIN SELECT RAISE(ABORT,'APPLICATION_USER_DELETE_FORBIDDEN'); END
[trigger] trg_canonical_fact_conversion_policy_insert (table=canonical_financial_facts)
CREATE TRIGGER "trg_canonical_fact_conversion_policy_insert" BEFORE INSERT ON canonical_financial_facts WHEN NOT EXISTS (SELECT 1 FROM financial_metrics m WHERE m.metric_id=NEW.metric_id AND ((m.value_type='CURRENCY_IRR' AND NEW.value_conversion_policy='BANK_MONETARY_MILLION_RIAL_TO_RIAL_V1') OR (m.value_type IN ('PER_SHARE_IRR','PERCENTAGE','SHARES','SHARE_COUNT','COUNT','TRADE_COUNT') AND NEW.value_conversion_policy='BANK_NON_MONETARY_NO_SCALE_V1'))) BEGIN SELECT RAISE(ABORT, 'CANONICAL_VALUE_CONVERSION_POLICY_INVALID'); END
[trigger] trg_canonical_fact_conversion_policy_update (table=canonical_financial_facts)
CREATE TRIGGER "trg_canonical_fact_conversion_policy_update" BEFORE UPDATE ON canonical_financial_facts WHEN NOT EXISTS (SELECT 1 FROM financial_metrics m WHERE m.metric_id=NEW.metric_id AND ((m.value_type='CURRENCY_IRR' AND NEW.value_conversion_policy='BANK_MONETARY_MILLION_RIAL_TO_RIAL_V1') OR (m.value_type IN ('PER_SHARE_IRR','PERCENTAGE','SHARES','SHARE_COUNT','COUNT','TRADE_COUNT') AND NEW.value_conversion_policy='BANK_NON_MONETARY_NO_SCALE_V1'))) BEGIN SELECT RAISE(ABORT, 'CANONICAL_VALUE_CONVERSION_POLICY_INVALID'); END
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
[trigger] trg_canonical_report_type_delete_guard (table=canonical_report_types)
CREATE TRIGGER trg_canonical_report_type_delete_guard BEFORE DELETE ON canonical_report_types BEGIN SELECT RAISE(ABORT,'CANONICAL_REPORT_TYPE_IMMUTABLE'); END
[trigger] trg_canonical_report_type_insert (table=canonical_reports)
CREATE TRIGGER trg_canonical_report_type_insert BEFORE INSERT ON canonical_reports WHEN NOT EXISTS (SELECT 1 FROM canonical_report_types WHERE report_type_id=NEW.report_type_id) BEGIN SELECT RAISE(ABORT, 'CANONICAL_REPORT_TYPE_UNSUPPORTED'); END
[trigger] trg_canonical_report_type_update (table=canonical_reports)
CREATE TRIGGER trg_canonical_report_type_update BEFORE UPDATE ON canonical_reports WHEN NOT EXISTS (SELECT 1 FROM canonical_report_types WHERE report_type_id=NEW.report_type_id) BEGIN SELECT RAISE(ABORT, 'CANONICAL_REPORT_TYPE_UNSUPPORTED'); END
[trigger] trg_canonical_report_type_update_guard (table=canonical_report_types)
CREATE TRIGGER trg_canonical_report_type_update_guard BEFORE UPDATE ON canonical_report_types BEGIN SELECT RAISE(ABORT,'CANONICAL_REPORT_TYPE_IMMUTABLE'); END
[trigger] trg_company_use_start_immutable (table=company_software_lifecycle)
CREATE TRIGGER trg_company_use_start_immutable BEFORE UPDATE ON company_software_lifecycle WHEN EXISTS (SELECT 1 FROM canonical_share_observations WHERE company_id = OLD.company_id) BEGIN SELECT RAISE(ABORT, 'COMPANY_SOFTWARE_USE_START_LOCKED'); END
[trigger] trg_company_use_start_no_delete (table=company_software_lifecycle)
CREATE TRIGGER trg_company_use_start_no_delete BEFORE DELETE ON company_software_lifecycle WHEN EXISTS (SELECT 1 FROM canonical_share_observations WHERE company_id = OLD.company_id) BEGIN SELECT RAISE(ABORT, 'COMPANY_SOFTWARE_USE_START_LOCKED'); END
[trigger] trg_f02_approved_actor_insert (table=company_table_template_version)
CREATE TRIGGER "trg_f02_approved_actor_insert" BEFORE INSERT ON "company_table_template_version" WHEN NEW.status='APPROVED' AND NEW.approved_by IS NULL BEGIN SELECT RAISE(ABORT, 'F02_APPROVED_ACTOR_REQUIRED'); END
[trigger] trg_f02_approved_actor_update (table=company_table_template_version)
CREATE TRIGGER "trg_f02_approved_actor_update" BEFORE UPDATE ON "company_table_template_version" WHEN NEW.status='APPROVED' AND NEW.approved_by IS NULL BEGIN SELECT RAISE(ABORT, 'F02_APPROVED_ACTOR_REQUIRED'); END
[trigger] trg_f02_duration_basis_insert (table=canonical_financial_facts)
CREATE TRIGGER "trg_f02_duration_basis_insert" BEFORE INSERT ON "canonical_financial_facts" WHEN NEW.temporal_type='DURATION' AND NEW.duration_basis IS NULL BEGIN SELECT RAISE(ABORT, 'F02_DURATION_BASIS_REQUIRED'); END
[trigger] trg_f02_duration_basis_update (table=canonical_financial_facts)
CREATE TRIGGER "trg_f02_duration_basis_update" BEFORE UPDATE ON "canonical_financial_facts" WHEN NEW.temporal_type='DURATION' AND NEW.duration_basis IS NULL BEGIN SELECT RAISE(ABORT, 'F02_DURATION_BASIS_REQUIRED'); END
[trigger] trg_f02_industry_scope_code_insert (table=company_table_template)
CREATE TRIGGER "trg_f02_industry_scope_code_insert" BEFORE INSERT ON "company_table_template" WHEN NEW.scope_type='INDUSTRY' AND NEW.industry_code IS NULL BEGIN SELECT RAISE(ABORT, 'F02_INDUSTRY_SCOPE_CODE_REQUIRED'); END
[trigger] trg_f02_industry_scope_code_update (table=company_table_template)
CREATE TRIGGER "trg_f02_industry_scope_code_update" BEFORE UPDATE ON "company_table_template" WHEN NEW.scope_type='INDUSTRY' AND NEW.industry_code IS NULL BEGIN SELECT RAISE(ABORT, 'F02_INDUSTRY_SCOPE_CODE_REQUIRED'); END
[trigger] trg_f02_instant_months_length_insert (table=canonical_financial_periods)
CREATE TRIGGER "trg_f02_instant_months_length_insert" BEFORE INSERT ON "canonical_financial_periods" WHEN NEW.temporal_type='INSTANT' AND NEW.months_length IS NULL BEGIN SELECT RAISE(ABORT, 'F02_INSTANT_MONTHS_LENGTH_REQUIRED'); END
[trigger] trg_f02_instant_months_length_update (table=canonical_financial_periods)
CREATE TRIGGER "trg_f02_instant_months_length_update" BEFORE UPDATE ON "canonical_financial_periods" WHEN NEW.temporal_type='INSTANT' AND NEW.months_length IS NULL BEGIN SELECT RAISE(ABORT, 'F02_INSTANT_MONTHS_LENGTH_REQUIRED'); END
[trigger] trg_f02_retired_actor_insert (table=company_table_template_version)
CREATE TRIGGER "trg_f02_retired_actor_insert" BEFORE INSERT ON "company_table_template_version" WHEN NEW.status='RETIRED' AND NEW.retired_by IS NULL BEGIN SELECT RAISE(ABORT, 'F02_RETIRED_ACTOR_REQUIRED'); END
[trigger] trg_f02_retired_actor_update (table=company_table_template_version)
CREATE TRIGGER "trg_f02_retired_actor_update" BEFORE UPDATE ON "company_table_template_version" WHEN NEW.status='RETIRED' AND NEW.retired_by IS NULL BEGIN SELECT RAISE(ABORT, 'F02_RETIRED_ACTOR_REQUIRED'); END
[trigger] trg_f02_zero_fallback_value_insert (table=canonical_financial_facts)
CREATE TRIGGER "trg_f02_zero_fallback_value_insert" BEFORE INSERT ON "canonical_financial_facts" WHEN NEW.value_state='ZERO_FALLBACK' AND NEW.value_integer IS NULL BEGIN SELECT RAISE(ABORT, 'F02_ZERO_FALLBACK_VALUE_REQUIRED'); END
[trigger] trg_f02_zero_fallback_value_update (table=canonical_financial_facts)
CREATE TRIGGER "trg_f02_zero_fallback_value_update" BEFORE UPDATE ON "canonical_financial_facts" WHEN NEW.value_state='ZERO_FALLBACK' AND NEW.value_integer IS NULL BEGIN SELECT RAISE(ABORT, 'F02_ZERO_FALLBACK_VALUE_REQUIRED'); END
[trigger] trg_feed_fx_config_delete_guard (table=feed_profile_fx_config)
CREATE TRIGGER trg_feed_fx_config_delete_guard BEFORE DELETE ON feed_profile_fx_config WHEN NOT EXISTS (SELECT 1 FROM feed_profile_versions v WHERE v.feed_profile_version_id=OLD.feed_profile_version_id AND v.status='DRAFT') BEGIN SELECT RAISE(ABORT,'FEED_PROFILE_CONFIG_IMMUTABLE'); END
[trigger] trg_feed_fx_config_insert_guard (table=feed_profile_fx_config)
CREATE TRIGGER trg_feed_fx_config_insert_guard BEFORE INSERT ON feed_profile_fx_config WHEN NOT EXISTS (SELECT 1 FROM feed_profile_versions v JOIN feed_profiles p ON p.feed_profile_id=v.feed_profile_id WHERE v.feed_profile_version_id=NEW.feed_profile_version_id AND v.status='DRAFT' AND p.domain='FX') BEGIN SELECT RAISE(ABORT,'FEED_PROFILE_CONFIG_NOT_DRAFT_FX'); END
[trigger] trg_feed_fx_config_update_guard (table=feed_profile_fx_config)
CREATE TRIGGER trg_feed_fx_config_update_guard BEFORE UPDATE ON feed_profile_fx_config WHEN NOT EXISTS (SELECT 1 FROM feed_profile_versions v WHERE v.feed_profile_version_id=OLD.feed_profile_version_id AND v.status='DRAFT' AND NEW.feed_profile_version_id=OLD.feed_profile_version_id) BEGIN SELECT RAISE(ABORT,'FEED_PROFILE_CONFIG_IMMUTABLE'); END
[trigger] trg_feed_market_config_delete_guard (table=feed_profile_market_config)
CREATE TRIGGER trg_feed_market_config_delete_guard BEFORE DELETE ON feed_profile_market_config WHEN NOT EXISTS (SELECT 1 FROM feed_profile_versions v WHERE v.feed_profile_version_id=OLD.feed_profile_version_id AND v.status='DRAFT') BEGIN SELECT RAISE(ABORT,'FEED_PROFILE_CONFIG_IMMUTABLE'); END
[trigger] trg_feed_market_config_insert_guard (table=feed_profile_market_config)
CREATE TRIGGER trg_feed_market_config_insert_guard BEFORE INSERT ON feed_profile_market_config WHEN NOT EXISTS (SELECT 1 FROM feed_profile_versions v JOIN feed_profiles p ON p.feed_profile_id=v.feed_profile_id WHERE v.feed_profile_version_id=NEW.feed_profile_version_id AND v.status='DRAFT' AND p.domain='MARKET' AND p.company_id=NEW.company_id) BEGIN SELECT RAISE(ABORT,'FEED_PROFILE_CONFIG_NOT_DRAFT_MARKET'); END
[trigger] trg_feed_market_config_update_guard (table=feed_profile_market_config)
CREATE TRIGGER trg_feed_market_config_update_guard BEFORE UPDATE ON feed_profile_market_config WHEN NOT EXISTS (SELECT 1 FROM feed_profile_versions v WHERE v.feed_profile_version_id=OLD.feed_profile_version_id AND v.status='DRAFT' AND NEW.feed_profile_version_id=OLD.feed_profile_version_id AND EXISTS (SELECT 1 FROM feed_profiles p WHERE p.feed_profile_id=v.feed_profile_id AND p.domain='MARKET' AND p.company_id=NEW.company_id)) BEGIN SELECT RAISE(ABORT,'FEED_PROFILE_CONFIG_IMMUTABLE'); END
[trigger] trg_feed_profile_identity_immutable (table=feed_profiles)
CREATE TRIGGER trg_feed_profile_identity_immutable BEFORE UPDATE ON feed_profiles BEGIN SELECT RAISE(ABORT,'FEED_PROFILE_IDENTITY_IMMUTABLE'); END
[trigger] trg_feed_profile_identity_no_delete (table=feed_profiles)
CREATE TRIGGER trg_feed_profile_identity_no_delete BEFORE DELETE ON feed_profiles BEGIN SELECT RAISE(ABORT,'FEED_PROFILE_IDENTITY_IMMUTABLE'); END
[trigger] trg_feed_profile_version_approval_guard (table=feed_profile_versions)
CREATE TRIGGER trg_feed_profile_version_approval_guard BEFORE UPDATE OF status ON feed_profile_versions WHEN OLD.status='DRAFT' AND NEW.status='APPROVED' AND (NEW.approval_ref IS NULL OR NEW.approved_by IS NULL OR length(trim(NEW.approved_by)) NOT BETWEEN 1 AND 120 OR NEW.approved_at IS NULL OR NOT EXISTS (SELECT 1 FROM canonical_approvals a WHERE a.approval_ref=NEW.approval_ref AND a.approval_kind='feed_profile_version' AND a.external_identity=CAST(NEW.feed_profile_id AS TEXT)||':'||CAST(NEW.version_number AS TEXT) AND a.is_active=1 AND a.scope_json = '{' || char(34) || 'config_sha256' || char(34) || ':' || char(34) || NEW.config_sha256 || char(34) || ',' || char(34) || 'domain' || char(34) || ':' || char(34) || (SELECT domain FROM feed_profiles WHERE feed_profile_id=NEW.feed_profile_id) || char(34) || ',' || char(34) || 'feed_profile_id' || char(34) || ':' || char(34) || CAST(NEW.feed_profile_id AS TEXT) || char(34) || ',' || char(34) || 'version_number' || char(34) || ':' || char(34) || CAST(NEW.version_number AS TEXT) || char(34) || '}') OR NOT EXISTS (SELECT 1 FROM feed_profiles p WHERE p.feed_profile_id=NEW.feed_profile_id AND ((p.domain='MARKET' AND EXISTS (SELECT 1 FROM feed_profile_market_config m WHERE m.feed_profile_version_id=NEW.feed_profile_version_id AND m.company_id=p.company_id) AND NOT EXISTS (SELECT 1 FROM feed_profile_fx_config f WHERE f.feed_profile_version_id=NEW.feed_profile_version_id)) OR (p.domain='FX' AND EXISTS (SELECT 1 FROM feed_profile_fx_config f WHERE f.feed_profile_version_id=NEW.feed_profile_version_id) AND NOT EXISTS (SELECT 1 FROM feed_profile_market_config m WHERE m.feed_profile_version_id=NEW.feed_profile_version_id)))) OR (NEW.supersedes_version_id IS NOT NULL AND NOT EXISTS (SELECT 1 FROM feed_profile_versions old WHERE old.feed_profile_version_id=NEW.supersedes_version_id AND old.feed_profile_id=NEW.feed_profile_id AND old.version_number<NEW.version_number AND old.status IN ('APPROVED','RETIRED')))) BEGIN SELECT RAISE(ABORT,'FEED_PROFILE_APPROVAL_SCOPE_INVALID'); END
[trigger] trg_feed_profile_version_delete_guard (table=feed_profile_versions)
CREATE TRIGGER trg_feed_profile_version_delete_guard BEFORE DELETE ON feed_profile_versions WHEN OLD.status!='DRAFT' BEGIN SELECT RAISE(ABORT,'FEED_PROFILE_VERSION_IMMUTABLE'); END
[trigger] trg_feed_profile_version_insert_guard (table=feed_profile_versions)
CREATE TRIGGER trg_feed_profile_version_insert_guard BEFORE INSERT ON feed_profile_versions WHEN NEW.status!='DRAFT' OR NEW.approval_ref IS NOT NULL OR NEW.approved_by IS NOT NULL OR NEW.approved_at IS NOT NULL OR NEW.retired_by IS NOT NULL OR NEW.retired_at IS NOT NULL BEGIN SELECT RAISE(ABORT,'FEED_PROFILE_VERSION_MUST_START_DRAFT'); END
[trigger] trg_feed_profile_version_status_transition_guard (table=feed_profile_versions)
CREATE TRIGGER trg_feed_profile_version_status_transition_guard BEFORE UPDATE OF status ON feed_profile_versions WHEN OLD.status='DRAFT' AND NEW.status NOT IN ('DRAFT','APPROVED') BEGIN SELECT RAISE(ABORT,'FEED_PROFILE_INVALID_STATUS_TRANSITION'); END
[trigger] trg_feed_profile_version_update_guard (table=feed_profile_versions)
CREATE TRIGGER trg_feed_profile_version_update_guard BEFORE UPDATE ON feed_profile_versions WHEN OLD.status!='DRAFT' AND NOT (OLD.status='APPROVED' AND NEW.status='RETIRED' AND NEW.feed_profile_id=OLD.feed_profile_id AND NEW.version_number=OLD.version_number AND NEW.config_schema_version=OLD.config_schema_version AND NEW.config_sha256=OLD.config_sha256 AND NEW.approval_ref=OLD.approval_ref AND NEW.approved_by=OLD.approved_by AND NEW.approved_at=OLD.approved_at AND NEW.supersedes_version_id=OLD.supersedes_version_id AND NEW.created_at=OLD.created_at AND NEW.created_by=OLD.created_by AND NEW.retired_by IS NOT NULL AND length(trim(NEW.retired_by)) BETWEEN 1 AND 120 AND NEW.retired_at IS NOT NULL) BEGIN SELECT RAISE(ABORT,'FEED_PROFILE_VERSION_IMMUTABLE'); END
[trigger] trg_fx_jalali_identity_insert_complete (table=fx_rates)
CREATE TRIGGER "trg_fx_jalali_identity_insert_complete" BEFORE INSERT ON "fx_rates" WHEN (NEW.jalali_year IS NULL AND (NEW.jalali_month IS NOT NULL OR NEW.jalali_day IS NOT NULL)) OR (NEW.jalali_month IS NULL AND (NEW.jalali_year IS NOT NULL OR NEW.jalali_day IS NOT NULL)) OR (NEW.jalali_day IS NULL AND (NEW.jalali_year IS NOT NULL OR NEW.jalali_month IS NOT NULL)) BEGIN SELECT RAISE(ABORT, 'JALALI_IDENTITY_INCOMPLETE'); END
[trigger] trg_fx_jalali_identity_update_complete (table=fx_rates)
CREATE TRIGGER "trg_fx_jalali_identity_update_complete" BEFORE UPDATE ON "fx_rates" WHEN (NEW.jalali_year IS NULL AND (NEW.jalali_month IS NOT NULL OR NEW.jalali_day IS NOT NULL)) OR (NEW.jalali_month IS NULL AND (NEW.jalali_year IS NOT NULL OR NEW.jalali_day IS NOT NULL)) OR (NEW.jalali_day IS NULL AND (NEW.jalali_year IS NOT NULL OR NEW.jalali_month IS NOT NULL)) BEGIN SELECT RAISE(ABORT, 'JALALI_IDENTITY_INCOMPLETE'); END
[trigger] trg_fx_jalali_valid_insert (table=fx_rates)
CREATE TRIGGER "trg_fx_jalali_valid_insert" BEFORE INSERT ON "fx_rates" WHEN NOT (NEW."jalali_year" IS NULL AND NEW."jalali_month" IS NULL AND NEW."jalali_day" IS NULL) AND NOT ((CASE WHEN typeof(NEW."jalali_year") = 'integer' AND NEW."jalali_year" BETWEEN 1 AND 9377 AND typeof(NEW."jalali_month") = 'integer' AND NEW."jalali_month" BETWEEN 1 AND 12 AND typeof(NEW."jalali_day") = 'integer' AND NEW."jalali_day" BETWEEN 1 AND 31 THEN CASE WHEN NEW."jalali_month" BETWEEN 1 AND 6 THEN 1 WHEN NEW."jalali_month" BETWEEN 7 AND 11 THEN CASE WHEN NEW."jalali_day" <= 30 THEN 1 ELSE 0 END WHEN NEW."jalali_month" = 12 THEN CASE WHEN NEW."jalali_day" <= 29 OR (NEW."jalali_day" = 30 AND ((NEW."jalali_year" % 33) IN (1,5,9,13,17,22,26,30))) THEN 1 ELSE 0 END ELSE 0 END ELSE 0 END) = 1) BEGIN SELECT RAISE(ABORT, 'INVALID_JALALI_DATE'); END
[trigger] trg_fx_jalali_valid_update (table=fx_rates)
CREATE TRIGGER "trg_fx_jalali_valid_update" BEFORE UPDATE ON "fx_rates" WHEN NOT (NEW."jalali_year" IS NULL AND NEW."jalali_month" IS NULL AND NEW."jalali_day" IS NULL) AND NOT ((CASE WHEN typeof(NEW."jalali_year") = 'integer' AND NEW."jalali_year" BETWEEN 1 AND 9377 AND typeof(NEW."jalali_month") = 'integer' AND NEW."jalali_month" BETWEEN 1 AND 12 AND typeof(NEW."jalali_day") = 'integer' AND NEW."jalali_day" BETWEEN 1 AND 31 THEN CASE WHEN NEW."jalali_month" BETWEEN 1 AND 6 THEN 1 WHEN NEW."jalali_month" BETWEEN 7 AND 11 THEN CASE WHEN NEW."jalali_day" <= 30 THEN 1 ELSE 0 END WHEN NEW."jalali_month" = 12 THEN CASE WHEN NEW."jalali_day" <= 29 OR (NEW."jalali_day" = 30 AND ((NEW."jalali_year" % 33) IN (1,5,9,13,17,22,26,30))) THEN 1 ELSE 0 END ELSE 0 END ELSE 0 END) = 1) BEGIN SELECT RAISE(ABORT, 'INVALID_JALALI_DATE'); END
[trigger] trg_industry_catalog_seed_history_monotonic_insert (table=industry_catalog_seed_history)
CREATE TRIGGER trg_industry_catalog_seed_history_monotonic_insert BEFORE INSERT ON industry_catalog_seed_history WHEN NEW.seed_version <= COALESCE((SELECT MAX(seed_version) FROM industry_catalog_seed_history), 0) BEGIN SELECT RAISE(ABORT, 'INDUSTRY_SEED_HISTORY_NON_MONOTONIC'); END
[trigger] trg_industry_catalog_seed_history_no_delete (table=industry_catalog_seed_history)
CREATE TRIGGER trg_industry_catalog_seed_history_no_delete BEFORE DELETE ON industry_catalog_seed_history BEGIN SELECT RAISE(ABORT, 'INDUSTRY_SEED_HISTORY_IMMUTABLE'); END
[trigger] trg_industry_catalog_seed_history_no_update (table=industry_catalog_seed_history)
CREATE TRIGGER trg_industry_catalog_seed_history_no_update BEFORE UPDATE ON industry_catalog_seed_history BEGIN SELECT RAISE(ABORT, 'INDUSTRY_SEED_HISTORY_IMMUTABLE'); END
[trigger] trg_ingestion_run_profile_guard (table=ingestion_runs)
CREATE TRIGGER trg_ingestion_run_profile_guard BEFORE INSERT ON ingestion_runs WHEN NEW.feed_profile_version_id IS NOT NULL AND NOT EXISTS (SELECT 1 FROM feed_profile_versions v JOIN feed_profiles p ON p.feed_profile_id=v.feed_profile_id WHERE v.feed_profile_version_id=NEW.feed_profile_version_id AND v.status='APPROVED' AND EXISTS (SELECT 1 FROM canonical_approvals a WHERE a.approval_ref=v.approval_ref AND a.is_active=1 AND a.approval_kind='feed_profile_version' AND a.external_identity=CAST(v.feed_profile_id AS TEXT)||':'||CAST(v.version_number AS TEXT) AND a.scope_json = '{' || char(34) || 'config_sha256' || char(34) || ':' || char(34) || v.config_sha256 || char(34) || ',' || char(34) || 'domain' || char(34) || ':' || char(34) || p.domain || char(34) || ',' || char(34) || 'feed_profile_id' || char(34) || ':' || char(34) || CAST(v.feed_profile_id AS TEXT) || char(34) || ',' || char(34) || 'version_number' || char(34) || ':' || char(34) || CAST(v.version_number AS TEXT) || char(34) || '}') AND ((NEW.source='OHLC' AND p.domain='MARKET') OR (NEW.source='FX' AND p.domain='FX'))) BEGIN SELECT RAISE(ABORT,'INGESTION_FEED_PROFILE_NOT_APPROVED_OR_DOMAIN_MISMATCH'); END
[trigger] trg_ingestion_run_profile_update_guard (table=ingestion_runs)
CREATE TRIGGER trg_ingestion_run_profile_update_guard BEFORE UPDATE OF feed_profile_version_id, source ON ingestion_runs WHEN NEW.feed_profile_version_id IS NOT NULL AND NOT EXISTS (SELECT 1 FROM feed_profile_versions v JOIN feed_profiles p ON p.feed_profile_id=v.feed_profile_id WHERE v.feed_profile_version_id=NEW.feed_profile_version_id AND v.status='APPROVED' AND EXISTS (SELECT 1 FROM canonical_approvals a WHERE a.approval_ref=v.approval_ref AND a.is_active=1 AND a.approval_kind='feed_profile_version' AND a.external_identity=CAST(v.feed_profile_id AS TEXT)||':'||CAST(v.version_number AS TEXT) AND a.scope_json = '{' || char(34) || 'config_sha256' || char(34) || ':' || char(34) || v.config_sha256 || char(34) || ',' || char(34) || 'domain' || char(34) || ':' || char(34) || p.domain || char(34) || ',' || char(34) || 'feed_profile_id' || char(34) || ':' || char(34) || CAST(v.feed_profile_id AS TEXT) || char(34) || ',' || char(34) || 'version_number' || char(34) || ':' || char(34) || CAST(v.version_number AS TEXT) || char(34) || '}') AND ((NEW.source='OHLC' AND p.domain='MARKET') OR (NEW.source='FX' AND p.domain='FX'))) BEGIN SELECT RAISE(ABORT,'INGESTION_FEED_PROFILE_NOT_APPROVED_OR_DOMAIN_MISMATCH'); END
[trigger] trg_market_correction_audit_insert_guard (table=market_daily_corrections)
CREATE TRIGGER trg_market_correction_audit_insert_guard BEFORE INSERT ON market_daily_corrections WHEN NEW.reason IS NULL OR length(trim(NEW.reason))=0 OR length(NEW.reason)>500 OR NEW.authorized_actor IS NULL OR length(trim(NEW.authorized_actor))=0 OR length(NEW.authorized_actor)>120 OR NEW.prior_payload_json IS NULL OR NEW.corrected_payload_json IS NULL OR NEW.recorded_at IS NOT CURRENT_TIMESTAMP OR NEW.prior_payload_json=NEW.corrected_payload_json OR NOT EXISTS (SELECT 1 FROM market_daily m WHERE m.market_data_id=NEW.market_data_id AND NEW.prior_payload_json=json_object('adjusted_close',CAST(m.adjusted_close AS TEXT),'close_price',CAST(m.close_price AS TEXT),'high_price',CAST(m.high_price AS TEXT),'low_price',CAST(m.low_price AS TEXT),'open_price',CAST(m.open_price AS TEXT),'source',CAST(m.source AS TEXT),'source_jalali_date',CAST(m.source_jalali_date AS TEXT),'source_name',CAST(m.source_name AS TEXT),'source_ticker',CAST(m.source_ticker AS TEXT),'trade_count',CAST(m.trade_count AS TEXT),'value',CAST(m.value AS TEXT),'volume',CAST(m.volume AS TEXT))) BEGIN SELECT RAISE(ABORT,'MARKET_CORRECTION_AUDIT_INVALID'); END
[trigger] trg_market_daily_correction_required (table=market_daily)
CREATE TRIGGER trg_market_daily_correction_required BEFORE UPDATE ON market_daily WHEN json_object('adjusted_close',CAST(OLD.adjusted_close AS TEXT),'close_price',CAST(OLD.close_price AS TEXT),'high_price',CAST(OLD.high_price AS TEXT),'low_price',CAST(OLD.low_price AS TEXT),'open_price',CAST(OLD.open_price AS TEXT),'source',CAST(OLD.source AS TEXT),'source_jalali_date',CAST(OLD.source_jalali_date AS TEXT),'source_name',CAST(OLD.source_name AS TEXT),'source_ticker',CAST(OLD.source_ticker AS TEXT),'trade_count',CAST(OLD.trade_count AS TEXT),'value',CAST(OLD.value AS TEXT),'volume',CAST(OLD.volume AS TEXT))!=json_object('adjusted_close',CAST(NEW.adjusted_close AS TEXT),'close_price',CAST(NEW.close_price AS TEXT),'high_price',CAST(NEW.high_price AS TEXT),'low_price',CAST(NEW.low_price AS TEXT),'open_price',CAST(NEW.open_price AS TEXT),'source',CAST(NEW.source AS TEXT),'source_jalali_date',CAST(NEW.source_jalali_date AS TEXT),'source_name',CAST(NEW.source_name AS TEXT),'source_ticker',CAST(NEW.source_ticker AS TEXT),'trade_count',CAST(NEW.trade_count AS TEXT),'value',CAST(NEW.value AS TEXT),'volume',CAST(NEW.volume AS TEXT)) AND NOT EXISTS (SELECT 1 FROM market_daily_corrections c WHERE c.market_data_id=OLD.market_data_id AND c.prior_payload_json=json_object('adjusted_close',CAST(OLD.adjusted_close AS TEXT),'close_price',CAST(OLD.close_price AS TEXT),'high_price',CAST(OLD.high_price AS TEXT),'low_price',CAST(OLD.low_price AS TEXT),'open_price',CAST(OLD.open_price AS TEXT),'source',CAST(OLD.source AS TEXT),'source_jalali_date',CAST(OLD.source_jalali_date AS TEXT),'source_name',CAST(OLD.source_name AS TEXT),'source_ticker',CAST(OLD.source_ticker AS TEXT),'trade_count',CAST(OLD.trade_count AS TEXT),'value',CAST(OLD.value AS TEXT),'volume',CAST(OLD.volume AS TEXT)) AND c.corrected_payload_json=json_object('adjusted_close',CAST(NEW.adjusted_close AS TEXT),'close_price',CAST(NEW.close_price AS TEXT),'high_price',CAST(NEW.high_price AS TEXT),'low_price',CAST(NEW.low_price AS TEXT),'open_price',CAST(NEW.open_price AS TEXT),'source',CAST(NEW.source AS TEXT),'source_jalali_date',CAST(NEW.source_jalali_date AS TEXT),'source_name',CAST(NEW.source_name AS TEXT),'source_ticker',CAST(NEW.source_ticker AS TEXT),'trade_count',CAST(NEW.trade_count AS TEXT),'value',CAST(NEW.value AS TEXT),'volume',CAST(NEW.volume AS TEXT))) BEGIN SELECT RAISE(ABORT,'MARKET_CORRECTION_REQUIRED'); END
[trigger] trg_market_daily_corrections_no_delete (table=market_daily_corrections)
CREATE TRIGGER trg_market_daily_corrections_no_delete BEFORE DELETE ON market_daily_corrections BEGIN SELECT RAISE(ABORT,'MARKET_CORRECTION_AUDIT_APPEND_ONLY'); END
[trigger] trg_market_daily_corrections_no_update (table=market_daily_corrections)
CREATE TRIGGER trg_market_daily_corrections_no_update BEFORE UPDATE ON market_daily_corrections BEGIN SELECT RAISE(ABORT,'MARKET_CORRECTION_AUDIT_APPEND_ONLY'); END
[trigger] trg_market_daily_identity_immutable (table=market_daily)
CREATE TRIGGER trg_market_daily_identity_immutable BEFORE UPDATE ON market_daily WHEN OLD.market_data_id!=NEW.market_data_id OR OLD.company_id!=NEW.company_id OR OLD.trade_date IS NOT NEW.trade_date OR OLD.jalali_year IS NOT NEW.jalali_year OR OLD.jalali_month IS NOT NEW.jalali_month OR OLD.jalali_day IS NOT NEW.jalali_day BEGIN SELECT RAISE(ABORT,'MARKET_ECONOMIC_KEY_IMMUTABLE'); END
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
CREATE TRIGGER "trg_share_observation_insert_guard" BEFORE INSERT ON canonical_share_observations WHEN NOT EXISTS (SELECT 1 FROM company_software_lifecycle WHERE company_id = NEW.company_id) BEGIN SELECT RAISE(ABORT, 'COMPANY_SOFTWARE_USE_START_REQUIRED'); END
[trigger] trg_share_observation_manual_audit_required (table=canonical_share_observations)
CREATE TRIGGER trg_share_observation_manual_audit_required BEFORE INSERT ON canonical_share_observations WHEN NEW.recorded_by IS NULL OR length(trim(NEW.recorded_by)) = 0 OR length(NEW.recorded_by) > 120 OR NEW.change_reason IS NULL OR length(trim(NEW.change_reason)) = 0 OR length(NEW.change_reason) > 500 BEGIN SELECT RAISE(ABORT, 'SHARE_OBSERVATION_AUDIT_REQUIRED'); END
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
[trigger] trg_template_body_range_delete_guard (table=template_node_range)
CREATE TRIGGER trg_template_body_range_delete_guard BEFORE DELETE ON template_node_range WHEN OLD.range_role='BODY' AND EXISTS (SELECT 1 FROM template_extraction_span s WHERE s.node_id=OLD.node_id AND NOT EXISTS (SELECT 1 FROM template_node_range r WHERE r.range_id!=OLD.range_id AND r.node_id=s.node_id AND r.range_role='BODY' AND r.min_row<=s.start_row AND r.max_row>=s.end_row AND r.min_column<=s.source_column_index AND r.max_column>=s.source_column_index)) BEGIN SELECT RAISE(ABORT,'TEMPLATE_SPAN_BODY_INVALID'); END
[trigger] trg_template_body_range_update_guard (table=template_node_range)
CREATE TRIGGER trg_template_body_range_update_guard BEFORE UPDATE ON template_node_range WHEN OLD.range_role='BODY' AND EXISTS (SELECT 1 FROM template_extraction_span s WHERE s.node_id=OLD.node_id AND NOT ((NEW.range_role='BODY' AND NEW.node_id=s.node_id AND NEW.min_row<=s.start_row AND NEW.max_row>=s.end_row AND NEW.min_column<=s.source_column_index AND NEW.max_column>=s.source_column_index) OR EXISTS (SELECT 1 FROM template_node_range r WHERE r.range_id!=OLD.range_id AND r.node_id=s.node_id AND r.range_role='BODY' AND r.min_row<=s.start_row AND r.max_row>=s.end_row AND r.min_column<=s.source_column_index AND r.max_column>=s.source_column_index))) BEGIN SELECT RAISE(ABORT,'TEMPLATE_SPAN_BODY_INVALID'); END
[trigger] trg_template_column_slot_draft_only_delete (table=template_column_slot)
CREATE TRIGGER trg_template_column_slot_draft_only_delete BEFORE DELETE ON template_column_slot WHEN EXISTS (SELECT 1 FROM template_layout_node n JOIN company_table_template_version v ON v.template_version_id=n.template_version_id WHERE n.node_id=OLD.node_id AND v.status!='DRAFT') BEGIN SELECT RAISE(ABORT,'TEMPLATE_LAYOUT_IMMUTABLE'); END
[trigger] trg_template_column_slot_draft_only_insert (table=template_column_slot)
CREATE TRIGGER trg_template_column_slot_draft_only_insert BEFORE INSERT ON template_column_slot WHEN EXISTS (SELECT 1 FROM template_layout_node n JOIN company_table_template_version v ON v.template_version_id=n.template_version_id WHERE n.node_id=NEW.node_id AND v.status!='DRAFT') BEGIN SELECT RAISE(ABORT,'TEMPLATE_LAYOUT_IMMUTABLE'); END
[trigger] trg_template_column_slot_draft_only_update (table=template_column_slot)
CREATE TRIGGER trg_template_column_slot_draft_only_update BEFORE UPDATE ON template_column_slot WHEN EXISTS (SELECT 1 FROM template_layout_node n JOIN company_table_template_version v ON v.template_version_id=n.template_version_id WHERE n.node_id=NEW.node_id AND v.status!='DRAFT') OR EXISTS (SELECT 1 FROM template_layout_node n JOIN company_table_template_version v ON v.template_version_id=n.template_version_id WHERE n.node_id=OLD.node_id AND v.status!='DRAFT') BEGIN SELECT RAISE(ABORT,'TEMPLATE_LAYOUT_IMMUTABLE'); END
[trigger] trg_template_column_slot_no_local_inherited_insert (table=template_column_slot)
CREATE TRIGGER trg_template_column_slot_no_local_inherited_insert BEFORE INSERT ON template_column_slot WHEN 1=1 AND EXISTS (SELECT 1 FROM template_header_binding b WHERE b.node_id=NEW.node_id AND b.binding_mode='INHERIT') BEGIN SELECT RAISE(ABORT,'TEMPLATE_HEADER_INHERITANCE_INVALID'); END
[trigger] trg_template_column_slot_no_local_inherited_update (table=template_column_slot)
CREATE TRIGGER trg_template_column_slot_no_local_inherited_update BEFORE UPDATE ON template_column_slot WHEN 1=1 AND EXISTS (SELECT 1 FROM template_header_binding b WHERE b.node_id=NEW.node_id AND b.binding_mode='INHERIT') BEGIN SELECT RAISE(ABORT,'TEMPLATE_HEADER_INHERITANCE_INVALID'); END
[trigger] trg_template_extraction_span_draft_only_delete (table=template_extraction_span)
CREATE TRIGGER trg_template_extraction_span_draft_only_delete BEFORE DELETE ON template_extraction_span WHEN EXISTS (SELECT 1 FROM template_layout_node n JOIN company_table_template_version v ON v.template_version_id=n.template_version_id WHERE n.node_id=OLD.node_id AND v.status!='DRAFT') BEGIN SELECT RAISE(ABORT,'TEMPLATE_LAYOUT_IMMUTABLE'); END
[trigger] trg_template_extraction_span_draft_only_insert (table=template_extraction_span)
CREATE TRIGGER trg_template_extraction_span_draft_only_insert BEFORE INSERT ON template_extraction_span WHEN EXISTS (SELECT 1 FROM template_layout_node n JOIN company_table_template_version v ON v.template_version_id=n.template_version_id WHERE n.node_id=NEW.node_id AND v.status!='DRAFT') BEGIN SELECT RAISE(ABORT,'TEMPLATE_LAYOUT_IMMUTABLE'); END
[trigger] trg_template_extraction_span_draft_only_update (table=template_extraction_span)
CREATE TRIGGER trg_template_extraction_span_draft_only_update BEFORE UPDATE ON template_extraction_span WHEN EXISTS (SELECT 1 FROM template_layout_node n JOIN company_table_template_version v ON v.template_version_id=n.template_version_id WHERE n.node_id=NEW.node_id AND v.status!='DRAFT') OR EXISTS (SELECT 1 FROM template_layout_node n JOIN company_table_template_version v ON v.template_version_id=n.template_version_id WHERE n.node_id=OLD.node_id AND v.status!='DRAFT') BEGIN SELECT RAISE(ABORT,'TEMPLATE_LAYOUT_IMMUTABLE'); END
[trigger] trg_template_header_binding_delete_guard (table=template_header_binding)
CREATE TRIGGER trg_template_header_binding_delete_guard BEFORE DELETE ON template_header_binding WHEN EXISTS (SELECT 1 FROM template_extraction_span s WHERE s.node_id=OLD.node_id) BEGIN SELECT RAISE(ABORT,'TEMPLATE_SPAN_SLOT_INVALID'); END
[trigger] trg_template_header_binding_draft_only_delete (table=template_header_binding)
CREATE TRIGGER trg_template_header_binding_draft_only_delete BEFORE DELETE ON template_header_binding WHEN EXISTS (SELECT 1 FROM template_layout_node n JOIN company_table_template_version v ON v.template_version_id=n.template_version_id WHERE n.node_id=OLD.node_id AND v.status!='DRAFT') BEGIN SELECT RAISE(ABORT,'TEMPLATE_LAYOUT_IMMUTABLE'); END
[trigger] trg_template_header_binding_draft_only_insert (table=template_header_binding)
CREATE TRIGGER trg_template_header_binding_draft_only_insert BEFORE INSERT ON template_header_binding WHEN EXISTS (SELECT 1 FROM template_layout_node n JOIN company_table_template_version v ON v.template_version_id=n.template_version_id WHERE n.node_id=NEW.node_id AND v.status!='DRAFT') BEGIN SELECT RAISE(ABORT,'TEMPLATE_LAYOUT_IMMUTABLE'); END
[trigger] trg_template_header_binding_draft_only_update (table=template_header_binding)
CREATE TRIGGER trg_template_header_binding_draft_only_update BEFORE UPDATE ON template_header_binding WHEN EXISTS (SELECT 1 FROM template_layout_node n JOIN company_table_template_version v ON v.template_version_id=n.template_version_id WHERE n.node_id=NEW.node_id AND v.status!='DRAFT') OR EXISTS (SELECT 1 FROM template_layout_node n JOIN company_table_template_version v ON v.template_version_id=n.template_version_id WHERE n.node_id=OLD.node_id AND v.status!='DRAFT') BEGIN SELECT RAISE(ABORT,'TEMPLATE_LAYOUT_IMMUTABLE'); END
[trigger] trg_template_header_binding_insert (table=template_header_binding)
CREATE TRIGGER trg_template_header_binding_insert BEFORE INSERT ON template_header_binding WHEN NEW.binding_mode='INHERIT' AND (NOT EXISTS (SELECT 1 FROM template_layout_node n JOIN template_layout_node p ON p.node_id=n.parent_node_id WHERE n.node_id=NEW.node_id AND n.node_kind='SUBTABLE' AND p.node_kind='TABLE' AND NEW.source_node_id=p.node_id) OR EXISTS (SELECT 1 FROM template_node_range r WHERE r.node_id=NEW.node_id AND r.range_role='HEADER') OR EXISTS (SELECT 1 FROM template_column_slot c WHERE c.node_id=NEW.node_id)) BEGIN SELECT RAISE(ABORT,'TEMPLATE_HEADER_INHERITANCE_INVALID'); END
[trigger] trg_template_header_binding_update (table=template_header_binding)
CREATE TRIGGER trg_template_header_binding_update BEFORE UPDATE ON template_header_binding WHEN NEW.binding_mode='INHERIT' AND (NOT EXISTS (SELECT 1 FROM template_layout_node n JOIN template_layout_node p ON p.node_id=n.parent_node_id WHERE n.node_id=NEW.node_id AND n.node_kind='SUBTABLE' AND p.node_kind='TABLE' AND NEW.source_node_id=p.node_id) OR EXISTS (SELECT 1 FROM template_node_range r WHERE r.node_id=NEW.node_id AND r.range_role='HEADER') OR EXISTS (SELECT 1 FROM template_column_slot c WHERE c.node_id=NEW.node_id)) BEGIN SELECT RAISE(ABORT,'TEMPLATE_HEADER_INHERITANCE_INVALID'); END
[trigger] trg_template_header_binding_update_guard (table=template_header_binding)
CREATE TRIGGER trg_template_header_binding_update_guard BEFORE UPDATE ON template_header_binding WHEN EXISTS (SELECT 1 FROM template_extraction_span s JOIN template_layout_node n ON n.node_id=NEW.node_id WHERE s.node_id=NEW.node_id AND NOT ((NEW.binding_mode='OWN' AND NEW.source_node_id IS NULL AND EXISTS (SELECT 1 FROM template_column_slot c WHERE c.node_id=NEW.node_id AND c.source_column_index=s.source_column_index)) OR (NEW.binding_mode='INHERIT' AND n.node_kind='SUBTABLE' AND n.parent_node_id=NEW.source_node_id AND EXISTS (SELECT 1 FROM template_column_slot c WHERE c.node_id=NEW.source_node_id AND c.source_column_index=s.source_column_index)))) BEGIN SELECT RAISE(ABORT,'TEMPLATE_SPAN_SLOT_INVALID'); END
[trigger] trg_template_header_cell_draft_only_delete (table=template_header_cell)
CREATE TRIGGER trg_template_header_cell_draft_only_delete BEFORE DELETE ON template_header_cell WHEN EXISTS (SELECT 1 FROM template_layout_node n JOIN company_table_template_version v ON v.template_version_id=n.template_version_id WHERE n.node_id=OLD.node_id AND v.status!='DRAFT') BEGIN SELECT RAISE(ABORT,'TEMPLATE_LAYOUT_IMMUTABLE'); END
[trigger] trg_template_header_cell_draft_only_insert (table=template_header_cell)
CREATE TRIGGER trg_template_header_cell_draft_only_insert BEFORE INSERT ON template_header_cell WHEN EXISTS (SELECT 1 FROM template_layout_node n JOIN company_table_template_version v ON v.template_version_id=n.template_version_id WHERE n.node_id=NEW.node_id AND v.status!='DRAFT') BEGIN SELECT RAISE(ABORT,'TEMPLATE_LAYOUT_IMMUTABLE'); END
[trigger] trg_template_header_cell_draft_only_update (table=template_header_cell)
CREATE TRIGGER trg_template_header_cell_draft_only_update BEFORE UPDATE ON template_header_cell WHEN EXISTS (SELECT 1 FROM template_layout_node n JOIN company_table_template_version v ON v.template_version_id=n.template_version_id WHERE n.node_id=NEW.node_id AND v.status!='DRAFT') OR EXISTS (SELECT 1 FROM template_layout_node n JOIN company_table_template_version v ON v.template_version_id=n.template_version_id WHERE n.node_id=OLD.node_id AND v.status!='DRAFT') BEGIN SELECT RAISE(ABORT,'TEMPLATE_LAYOUT_IMMUTABLE'); END
[trigger] trg_template_identity_delete_guard (table=company_table_template)
CREATE TRIGGER trg_template_identity_delete_guard BEFORE DELETE ON company_table_template BEGIN SELECT RAISE(ABORT,'TEMPLATE_IDENTITY_IMMUTABLE'); END
[trigger] trg_template_identity_immutable (table=company_table_template)
CREATE TRIGGER trg_template_identity_immutable BEFORE UPDATE ON company_table_template BEGIN SELECT RAISE(ABORT,'TEMPLATE_IDENTITY_IMMUTABLE'); END
[trigger] trg_template_layout_node_draft_only_delete (table=template_layout_node)
CREATE TRIGGER trg_template_layout_node_draft_only_delete BEFORE DELETE ON template_layout_node WHEN EXISTS (SELECT 1 FROM company_table_template_version v WHERE v.template_version_id=OLD.template_version_id AND v.status!='DRAFT') BEGIN SELECT RAISE(ABORT,'TEMPLATE_LAYOUT_IMMUTABLE'); END
[trigger] trg_template_layout_node_draft_only_insert (table=template_layout_node)
CREATE TRIGGER trg_template_layout_node_draft_only_insert BEFORE INSERT ON template_layout_node WHEN EXISTS (SELECT 1 FROM company_table_template_version v WHERE v.template_version_id=NEW.template_version_id AND v.status!='DRAFT') BEGIN SELECT RAISE(ABORT,'TEMPLATE_LAYOUT_IMMUTABLE'); END
[trigger] trg_template_layout_node_draft_only_update (table=template_layout_node)
CREATE TRIGGER trg_template_layout_node_draft_only_update BEFORE UPDATE ON template_layout_node WHEN EXISTS (SELECT 1 FROM company_table_template_version v WHERE v.template_version_id=NEW.template_version_id AND v.status!='DRAFT') OR EXISTS (SELECT 1 FROM company_table_template_version v WHERE v.template_version_id=OLD.template_version_id AND v.status!='DRAFT') BEGIN SELECT RAISE(ABORT,'TEMPLATE_LAYOUT_IMMUTABLE'); END
[trigger] trg_template_node_parent_insert (table=template_layout_node)
CREATE TRIGGER trg_template_node_parent_insert BEFORE INSERT ON template_layout_node WHEN NEW.parent_node_id IS NOT NULL AND NOT EXISTS (SELECT 1 FROM template_layout_node p WHERE p.node_id=NEW.parent_node_id AND p.worksheet_id=NEW.worksheet_id AND p.template_version_id=NEW.template_version_id AND p.node_kind='TABLE' AND NEW.node_kind='SUBTABLE' AND NEW.min_row>=p.min_row AND NEW.max_row<=p.max_row AND NEW.min_column>=p.min_column AND NEW.max_column<=p.max_column) BEGIN SELECT RAISE(ABORT,'TEMPLATE_NODE_PARENT_INVALID'); END
[trigger] trg_template_node_parent_update (table=template_layout_node)
CREATE TRIGGER trg_template_node_parent_update BEFORE UPDATE ON template_layout_node WHEN NEW.parent_node_id IS NOT NULL AND NOT EXISTS (SELECT 1 FROM template_layout_node p WHERE p.node_id=NEW.parent_node_id AND p.worksheet_id=NEW.worksheet_id AND p.template_version_id=NEW.template_version_id AND p.node_kind='TABLE' AND NEW.node_kind='SUBTABLE' AND NEW.min_row>=p.min_row AND NEW.max_row<=p.max_row AND NEW.min_column>=p.min_column AND NEW.max_column<=p.max_column) BEGIN SELECT RAISE(ABORT,'TEMPLATE_NODE_PARENT_INVALID'); END
[trigger] trg_template_node_range_draft_only_delete (table=template_node_range)
CREATE TRIGGER trg_template_node_range_draft_only_delete BEFORE DELETE ON template_node_range WHEN EXISTS (SELECT 1 FROM template_layout_node n JOIN company_table_template_version v ON v.template_version_id=n.template_version_id WHERE n.node_id=OLD.node_id AND v.status!='DRAFT') BEGIN SELECT RAISE(ABORT,'TEMPLATE_LAYOUT_IMMUTABLE'); END
[trigger] trg_template_node_range_draft_only_insert (table=template_node_range)
CREATE TRIGGER trg_template_node_range_draft_only_insert BEFORE INSERT ON template_node_range WHEN EXISTS (SELECT 1 FROM template_layout_node n JOIN company_table_template_version v ON v.template_version_id=n.template_version_id WHERE n.node_id=NEW.node_id AND v.status!='DRAFT') BEGIN SELECT RAISE(ABORT,'TEMPLATE_LAYOUT_IMMUTABLE'); END
[trigger] trg_template_node_range_draft_only_update (table=template_node_range)
CREATE TRIGGER trg_template_node_range_draft_only_update BEFORE UPDATE ON template_node_range WHEN EXISTS (SELECT 1 FROM template_layout_node n JOIN company_table_template_version v ON v.template_version_id=n.template_version_id WHERE n.node_id=NEW.node_id AND v.status!='DRAFT') OR EXISTS (SELECT 1 FROM template_layout_node n JOIN company_table_template_version v ON v.template_version_id=n.template_version_id WHERE n.node_id=OLD.node_id AND v.status!='DRAFT') BEGIN SELECT RAISE(ABORT,'TEMPLATE_LAYOUT_IMMUTABLE'); END
[trigger] trg_template_node_range_no_local_inherited_insert (table=template_node_range)
CREATE TRIGGER trg_template_node_range_no_local_inherited_insert BEFORE INSERT ON template_node_range WHEN NEW.range_role='HEADER' AND EXISTS (SELECT 1 FROM template_header_binding b WHERE b.node_id=NEW.node_id AND b.binding_mode='INHERIT') BEGIN SELECT RAISE(ABORT,'TEMPLATE_HEADER_INHERITANCE_INVALID'); END
[trigger] trg_template_node_range_no_local_inherited_update (table=template_node_range)
CREATE TRIGGER trg_template_node_range_no_local_inherited_update BEFORE UPDATE ON template_node_range WHEN NEW.range_role='HEADER' AND EXISTS (SELECT 1 FROM template_header_binding b WHERE b.node_id=NEW.node_id AND b.binding_mode='INHERIT') BEGIN SELECT RAISE(ABORT,'TEMPLATE_HEADER_INHERITANCE_INVALID'); END
[trigger] trg_template_parent_bounds_update (table=template_layout_node)
CREATE TRIGGER trg_template_parent_bounds_update BEFORE UPDATE ON template_layout_node WHEN NEW.node_kind='TABLE' AND EXISTS (SELECT 1 FROM template_layout_node c WHERE c.parent_node_id=OLD.node_id AND c.node_kind='SUBTABLE' AND (c.min_row<NEW.min_row OR c.max_row>NEW.max_row OR c.min_column<NEW.min_column OR c.max_column>NEW.max_column)) BEGIN SELECT RAISE(ABORT,'TEMPLATE_NODE_PARENT_INVALID'); END
[trigger] trg_template_slot_span_delete_guard (table=template_column_slot)
CREATE TRIGGER trg_template_slot_span_delete_guard BEFORE DELETE ON template_column_slot WHEN EXISTS (SELECT 1 FROM template_extraction_span s WHERE s.source_column_index=OLD.source_column_index AND (s.node_id=OLD.node_id OR EXISTS (SELECT 1 FROM template_header_binding b JOIN template_layout_node child ON child.node_id=b.node_id WHERE b.binding_mode='INHERIT' AND b.source_node_id=OLD.node_id AND child.node_id=s.node_id)) AND NOT EXISTS (SELECT 1 FROM template_column_slot replacement WHERE replacement.node_id=OLD.node_id AND replacement.source_column_index=OLD.source_column_index AND replacement.column_slot_id!=OLD.column_slot_id)) BEGIN SELECT RAISE(ABORT,'TEMPLATE_SPAN_SLOT_INVALID'); END
[trigger] trg_template_slot_span_update_guard (table=template_column_slot)
CREATE TRIGGER trg_template_slot_span_update_guard BEFORE UPDATE ON template_column_slot WHEN EXISTS (SELECT 1 FROM template_extraction_span s WHERE s.source_column_index=OLD.source_column_index AND (s.node_id=OLD.node_id OR EXISTS (SELECT 1 FROM template_header_binding b JOIN template_layout_node child ON child.node_id=b.node_id WHERE b.binding_mode='INHERIT' AND b.source_node_id=OLD.node_id AND child.node_id=s.node_id)) AND NOT ((NEW.node_id=OLD.node_id AND NEW.source_column_index=OLD.source_column_index) OR EXISTS (SELECT 1 FROM template_column_slot replacement WHERE replacement.node_id=OLD.node_id AND replacement.source_column_index=OLD.source_column_index AND replacement.column_slot_id!=OLD.column_slot_id))) BEGIN SELECT RAISE(ABORT,'TEMPLATE_SPAN_SLOT_INVALID'); END
[trigger] trg_template_span_body_insert (table=template_extraction_span)
CREATE TRIGGER trg_template_span_body_insert BEFORE INSERT ON template_extraction_span WHEN NOT EXISTS (SELECT 1 FROM template_node_range r WHERE r.node_id=NEW.node_id AND r.range_role='BODY' AND r.min_row<=NEW.start_row AND r.max_row>=NEW.end_row AND r.min_column<=NEW.source_column_index AND r.max_column>=NEW.source_column_index) BEGIN SELECT RAISE(ABORT,'TEMPLATE_SPAN_BODY_INVALID'); END
[trigger] trg_template_span_body_update (table=template_extraction_span)
CREATE TRIGGER trg_template_span_body_update BEFORE UPDATE ON template_extraction_span WHEN NOT EXISTS (SELECT 1 FROM template_node_range r WHERE r.node_id=NEW.node_id AND r.range_role='BODY' AND r.min_row<=NEW.start_row AND r.max_row>=NEW.end_row AND r.min_column<=NEW.source_column_index AND r.max_column>=NEW.source_column_index) BEGIN SELECT RAISE(ABORT,'TEMPLATE_SPAN_BODY_INVALID'); END
[trigger] trg_template_span_cross_node_insert (table=template_extraction_span)
CREATE TRIGGER trg_template_span_cross_node_insert BEFORE INSERT ON template_extraction_span WHEN EXISTS (SELECT 1 FROM template_extraction_span s JOIN template_layout_node existing_node ON existing_node.node_id=s.node_id JOIN template_layout_node new_node ON new_node.node_id=NEW.node_id WHERE s.node_id!=NEW.node_id AND existing_node.worksheet_id=new_node.worksheet_id AND existing_node.template_version_id=new_node.template_version_id AND s.source_column_index=NEW.source_column_index AND NOT (s.end_row<NEW.start_row OR s.start_row>NEW.end_row)) BEGIN SELECT RAISE(ABORT,'TEMPLATE_SPAN_OWNERSHIP_OVERLAP'); END
[trigger] trg_template_span_cross_node_update (table=template_extraction_span)
CREATE TRIGGER trg_template_span_cross_node_update BEFORE UPDATE ON template_extraction_span WHEN EXISTS (SELECT 1 FROM template_extraction_span s JOIN template_layout_node existing_node ON existing_node.node_id=s.node_id JOIN template_layout_node new_node ON new_node.node_id=NEW.node_id WHERE s.node_id!=NEW.node_id AND existing_node.worksheet_id=new_node.worksheet_id AND existing_node.template_version_id=new_node.template_version_id AND s.source_column_index=NEW.source_column_index AND s.span_id!=OLD.span_id AND NOT (s.end_row<NEW.start_row OR s.start_row>NEW.end_row)) BEGIN SELECT RAISE(ABORT,'TEMPLATE_SPAN_OWNERSHIP_OVERLAP'); END
[trigger] trg_template_span_no_overlap_insert (table=template_extraction_span)
CREATE TRIGGER trg_template_span_no_overlap_insert BEFORE INSERT ON template_extraction_span WHEN EXISTS (SELECT 1 FROM template_extraction_span s WHERE s.node_id=NEW.node_id AND s.source_column_index=NEW.source_column_index AND NOT (s.end_row<NEW.start_row OR s.start_row>NEW.end_row)) BEGIN SELECT RAISE(ABORT,'TEMPLATE_SPAN_OVERLAP'); END
[trigger] trg_template_span_no_overlap_update (table=template_extraction_span)
CREATE TRIGGER trg_template_span_no_overlap_update BEFORE UPDATE ON template_extraction_span WHEN EXISTS (SELECT 1 FROM template_extraction_span s WHERE s.span_id!=OLD.span_id AND s.node_id=NEW.node_id AND s.source_column_index=NEW.source_column_index AND NOT (s.end_row<NEW.start_row OR s.start_row>NEW.end_row)) BEGIN SELECT RAISE(ABORT,'TEMPLATE_SPAN_OVERLAP'); END
[trigger] trg_template_span_slot_insert (table=template_extraction_span)
CREATE TRIGGER trg_template_span_slot_insert BEFORE INSERT ON template_extraction_span WHEN NOT EXISTS (SELECT 1 FROM template_header_binding b JOIN template_layout_node n ON n.node_id=b.node_id JOIN template_column_slot c ON c.node_id=CASE WHEN b.binding_mode='INHERIT' THEN b.source_node_id ELSE b.node_id END WHERE b.node_id=NEW.node_id AND c.source_column_index=NEW.source_column_index AND ((b.binding_mode='OWN' AND b.source_node_id IS NULL) OR (b.binding_mode='INHERIT' AND n.node_kind='SUBTABLE' AND n.parent_node_id=b.source_node_id))) BEGIN SELECT RAISE(ABORT,'TEMPLATE_SPAN_SLOT_INVALID'); END
[trigger] trg_template_span_slot_update (table=template_extraction_span)
CREATE TRIGGER trg_template_span_slot_update BEFORE UPDATE ON template_extraction_span WHEN NOT EXISTS (SELECT 1 FROM template_header_binding b JOIN template_layout_node n ON n.node_id=b.node_id JOIN template_column_slot c ON c.node_id=CASE WHEN b.binding_mode='INHERIT' THEN b.source_node_id ELSE b.node_id END WHERE b.node_id=NEW.node_id AND c.source_column_index=NEW.source_column_index AND ((b.binding_mode='OWN' AND b.source_node_id IS NULL) OR (b.binding_mode='INHERIT' AND n.node_kind='SUBTABLE' AND n.parent_node_id=b.source_node_id))) BEGIN SELECT RAISE(ABORT,'TEMPLATE_SPAN_SLOT_INVALID'); END
[trigger] trg_template_supersedes_insert_guard (table=company_table_template_version)
CREATE TRIGGER trg_template_supersedes_insert_guard BEFORE INSERT ON company_table_template_version WHEN (NOT EXISTS (SELECT 1 FROM company_table_template_version p WHERE p.template_id=NEW.template_id) AND (NEW.version_number!=1 OR NEW.supersedes_version_id IS NOT NULL)) OR (EXISTS (SELECT 1 FROM company_table_template_version p WHERE p.template_id=NEW.template_id) AND (NEW.supersedes_version_id IS NULL OR NEW.version_number != (SELECT max(p.version_number)+1 FROM company_table_template_version p WHERE p.template_id=NEW.template_id))) OR (NEW.supersedes_version_id IS NOT NULL AND NOT EXISTS (SELECT 1 FROM company_table_template_version p WHERE p.template_version_id=NEW.supersedes_version_id AND p.template_id=NEW.template_id AND p.status!='DRAFT' AND p.version_number<NEW.version_number)) BEGIN SELECT RAISE(ABORT,'TEMPLATE_SUPERSESSION_INVALID'); END
[trigger] trg_template_version_approval_guard (table=company_table_template_version)
CREATE TRIGGER trg_template_version_approval_guard BEFORE UPDATE ON company_table_template_version WHEN OLD.status='DRAFT' AND NEW.status='APPROVED' AND NOT EXISTS (SELECT 1 FROM canonical_approvals a JOIN company_table_template t ON t.template_id=NEW.template_id WHERE a.approval_ref=NEW.approval_ref AND a.approval_kind='template' AND a.is_active=1 AND a.external_identity=(NEW.template_id || ':' || NEW.version_label || ':' || NEW.template_sha256) AND json_extract(a.scope_json,'$.report_type_id')=t.report_type_id AND json_extract(a.scope_json,'$.template_id')=NEW.template_id AND json_extract(a.scope_json,'$.template_version')=NEW.version_label AND lower(json_extract(a.scope_json,'$.template_sha256'))=lower(NEW.template_sha256) AND ((t.scope_type='COMPANY' AND EXISTS (SELECT 1 FROM canonical_identity_bindings b WHERE b.internal_id=t.company_id AND b.identity_kind='company' AND b.is_active=1 AND json_extract(a.scope_json,'$.company_id')=b.external_identity)) OR (t.scope_type='INDUSTRY' AND json_extract(a.scope_json,'$.industry_code')=t.industry_code AND EXISTS (SELECT 1 FROM canonical_identity_bindings ib JOIN canonical_approvals ia ON ia.approval_ref=ib.approval_ref JOIN industries i ON i.industry_id=ib.internal_id WHERE ib.identity_kind='industry' AND ib.external_identity=t.industry_code AND i.industry_code=t.industry_code AND ib.is_active=1 AND ia.approval_kind='industry' AND ia.external_identity=t.industry_code AND ia.is_active=1 AND ia.scope_json='{}')))) BEGIN SELECT RAISE(ABORT,'TEMPLATE_APPROVAL_INVALID'); END
[trigger] trg_template_version_delete_guard (table=company_table_template_version)
CREATE TRIGGER trg_template_version_delete_guard BEFORE DELETE ON company_table_template_version BEGIN SELECT RAISE(ABORT,'TEMPLATE_VERSION_IMMUTABLE'); END
[trigger] trg_template_version_immutable (table=company_table_template_version)
CREATE TRIGGER trg_template_version_immutable BEFORE UPDATE ON company_table_template_version WHEN OLD.template_id!=NEW.template_id OR OLD.version_number!=NEW.version_number OR OLD.version_label!=NEW.version_label OR OLD.source_workbook_sha256!=NEW.source_workbook_sha256 OR OLD.template_sha256!=NEW.template_sha256 OR OLD.template_schema_version!=NEW.template_schema_version OR OLD.created_at!=NEW.created_at OR OLD.created_by!=NEW.created_by OR OLD.supersedes_version_id IS NOT NEW.supersedes_version_id OR (OLD.status IN ('APPROVED','RETIRED') AND (OLD.approved_at IS NOT NEW.approved_at OR OLD.approved_by IS NOT NEW.approved_by OR OLD.approval_ref IS NOT NEW.approval_ref)) OR (OLD.status='RETIRED' AND (OLD.retired_at IS NOT NEW.retired_at OR OLD.retired_by IS NOT NEW.retired_by)) BEGIN SELECT RAISE(ABORT,'TEMPLATE_VERSION_IMMUTABLE'); END
[trigger] trg_template_version_lifecycle_transition (table=company_table_template_version)
CREATE TRIGGER trg_template_version_lifecycle_transition BEFORE UPDATE ON company_table_template_version WHEN NOT ((OLD.status='DRAFT' AND NEW.status IN ('APPROVED','RETIRED')) OR (OLD.status='APPROVED' AND NEW.status='RETIRED')) BEGIN SELECT RAISE(ABORT,'TEMPLATE_LIFECYCLE_TRANSITION_INVALID'); END
[trigger] trg_template_worksheet_draft_only_delete (table=template_worksheet)
CREATE TRIGGER trg_template_worksheet_draft_only_delete BEFORE DELETE ON template_worksheet WHEN EXISTS (SELECT 1 FROM company_table_template_version v WHERE v.template_version_id=OLD.template_version_id AND v.status!='DRAFT') BEGIN SELECT RAISE(ABORT,'TEMPLATE_LAYOUT_IMMUTABLE'); END
[trigger] trg_template_worksheet_draft_only_insert (table=template_worksheet)
CREATE TRIGGER trg_template_worksheet_draft_only_insert BEFORE INSERT ON template_worksheet WHEN EXISTS (SELECT 1 FROM company_table_template_version v WHERE v.template_version_id=NEW.template_version_id AND v.status!='DRAFT') BEGIN SELECT RAISE(ABORT,'TEMPLATE_LAYOUT_IMMUTABLE'); END
[trigger] trg_template_worksheet_draft_only_update (table=template_worksheet)
CREATE TRIGGER trg_template_worksheet_draft_only_update BEFORE UPDATE ON template_worksheet WHEN EXISTS (SELECT 1 FROM company_table_template_version v WHERE v.template_version_id=NEW.template_version_id AND v.status!='DRAFT') OR EXISTS (SELECT 1 FROM company_table_template_version v WHERE v.template_version_id=OLD.template_version_id AND v.status!='DRAFT') BEGIN SELECT RAISE(ABORT,'TEMPLATE_LAYOUT_IMMUTABLE'); END

=== TABLE STRUCTURE AND ROW COUNTS ===

[TABLE application_sessions] row_count=8
PRAGMA table_info: [{'cid': 0, 'name': 'session_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 1}, {'cid': 1, 'name': 'user_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 2, 'name': 'token_sha256', 'type': 'VARCHAR(64)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 3, 'name': 'created_at', 'type': 'DATETIME', 'notnull': 1, 'dflt_value': 'CURRENT_TIMESTAMP', 'pk': 0}, {'cid': 4, 'name': 'expires_at', 'type': 'DATETIME', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 5, 'name': 'revoked_at', 'type': 'DATETIME', 'notnull': 0, 'dflt_value': None, 'pk': 0}]
PRAGMA foreign_key_list: [{'id': 0, 'seq': 0, 'table': 'application_users', 'from': 'user_id', 'to': 'user_id', 'on_update': 'NO ACTION', 'on_delete': 'RESTRICT', 'match': 'NONE'}]
PRAGMA index_list: [{'seq': 0, 'name': 'ix_application_sessions_user_id', 'unique': 0, 'origin': 'c', 'partial': 0}, {'seq': 1, 'name': 'sqlite_autoindex_application_sessions_1', 'unique': 1, 'origin': 'u', 'partial': 0}]

[TABLE application_users] row_count=2
PRAGMA table_info: [{'cid': 0, 'name': 'user_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 1}, {'cid': 1, 'name': 'username', 'type': 'VARCHAR(80)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 2, 'name': 'display_name', 'type': 'VARCHAR(120)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 3, 'name': 'password_salt', 'type': 'VARCHAR(64)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 4, 'name': 'password_hash', 'type': 'VARCHAR(64)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 5, 'name': 'role', 'type': 'VARCHAR(30)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 6, 'name': 'is_active', 'type': 'BOOLEAN', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 7, 'name': 'failed_login_attempts', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': "'0'", 'pk': 0}, {'cid': 8, 'name': 'locked_until', 'type': 'DATETIME', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 9, 'name': 'created_at', 'type': 'DATETIME', 'notnull': 1, 'dflt_value': 'CURRENT_TIMESTAMP', 'pk': 0}, {'cid': 10, 'name': 'updated_at', 'type': 'DATETIME', 'notnull': 1, 'dflt_value': 'CURRENT_TIMESTAMP', 'pk': 0}, {'cid': 11, 'name': 'last_login_at', 'type': 'DATETIME', 'notnull': 0, 'dflt_value': None, 'pk': 0}]
PRAGMA foreign_key_list: []
PRAGMA index_list: [{'seq': 0, 'name': 'ix_application_users_username', 'unique': 1, 'origin': 'c', 'partial': 0}]

[TABLE canonical_approvals] row_count=26
PRAGMA table_info: [{'cid': 0, 'name': 'approval_id', 'type': 'INTEGER', 'notnull': 0, 'dflt_value': None, 'pk': 1}, {'cid': 1, 'name': 'approval_ref', 'type': 'VARCHAR(200)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 2, 'name': 'approval_kind', 'type': 'VARCHAR(40)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 3, 'name': 'external_identity', 'type': 'VARCHAR(200)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 4, 'name': 'is_active', 'type': 'BOOLEAN', 'notnull': 1, 'dflt_value': '1', 'pk': 0}, {'cid': 5, 'name': 'scope_json', 'type': 'TEXT', 'notnull': 1, 'dflt_value': "'{}'", 'pk': 0}]
PRAGMA foreign_key_list: []
PRAGMA index_list: [{'seq': 0, 'name': 'sqlite_autoindex_canonical_approvals_2', 'unique': 1, 'origin': 'u', 'partial': 0}, {'seq': 1, 'name': 'sqlite_autoindex_canonical_approvals_1', 'unique': 1, 'origin': 'u', 'partial': 0}]

[TABLE canonical_company_fiscal_calendars] row_count=13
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
PRAGMA table_info: [{'cid': 0, 'name': 'fact_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 1}, {'cid': 1, 'name': 'report_version_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 2, 'name': 'period_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 3, 'name': 'metric_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 4, 'name': 'dimension_set_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 5, 'name': 'temporal_type', 'type': 'VARCHAR(10)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 6, 'name': 'duration_basis', 'type': 'VARCHAR(12)', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 7, 'name': 'value_integer', 'type': 'BIGINT', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 8, 'name': 'value_state', 'type': 'VARCHAR(24)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 9, 'name': 'value_origin', 'type': 'VARCHAR(24)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 10, 'name': 'source_unit', 'type': 'VARCHAR(100)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 11, 'name': 'source_currency', 'type': 'VARCHAR(30)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 12, 'name': 'source_scale', 'type': 'VARCHAR(50)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 13, 'name': 'scenario', 'type': 'VARCHAR(12)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 14, 'name': 'value_conversion_policy', 'type': 'VARCHAR(60)', 'notnull': 0, 'dflt_value': None, 'pk': 0}]
PRAGMA foreign_key_list: [{'id': 0, 'seq': 0, 'table': 'canonical_dimension_sets', 'from': 'dimension_set_id', 'to': 'dimension_set_id', 'on_update': 'NO ACTION', 'on_delete': 'NO ACTION', 'match': 'NONE'}, {'id': 1, 'seq': 0, 'table': 'financial_metrics', 'from': 'metric_id', 'to': 'metric_id', 'on_update': 'NO ACTION', 'on_delete': 'NO ACTION', 'match': 'NONE'}, {'id': 2, 'seq': 0, 'table': 'canonical_financial_periods', 'from': 'period_id', 'to': 'period_id', 'on_update': 'NO ACTION', 'on_delete': 'NO ACTION', 'match': 'NONE'}, {'id': 3, 'seq': 0, 'table': 'canonical_report_versions', 'from': 'report_version_id', 'to': 'canonical_report_version_id', 'on_update': 'NO ACTION', 'on_delete': 'NO ACTION', 'match': 'NONE'}]
PRAGMA index_list: [{'seq': 0, 'name': 'sqlite_autoindex_canonical_financial_facts_1', 'unique': 1, 'origin': 'u', 'partial': 0}]

[TABLE canonical_financial_periods] row_count=0
PRAGMA table_info: [{'cid': 0, 'name': 'period_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 1}, {'cid': 1, 'name': 'company_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 2, 'name': 'temporal_type', 'type': 'VARCHAR(10)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 3, 'name': 'start_year', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 4, 'name': 'start_month', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 5, 'name': 'start_day', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 6, 'name': 'end_year', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 7, 'name': 'end_month', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 8, 'name': 'end_day', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 9, 'name': 'months_length', 'type': 'INTEGER', 'notnull': 0, 'dflt_value': None, 'pk': 0}]
PRAGMA foreign_key_list: [{'id': 0, 'seq': 0, 'table': 'companies', 'from': 'company_id', 'to': 'company_id', 'on_update': 'NO ACTION', 'on_delete': 'NO ACTION', 'match': 'NONE'}]
PRAGMA index_list: [{'seq': 0, 'name': 'sqlite_autoindex_canonical_financial_periods_1', 'unique': 1, 'origin': 'u', 'partial': 0}]

[TABLE canonical_identity_bindings] row_count=13
PRAGMA table_info: [{'cid': 0, 'name': 'binding_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 1}, {'cid': 1, 'name': 'identity_kind', 'type': 'VARCHAR(40)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 2, 'name': 'external_identity', 'type': 'VARCHAR(200)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 3, 'name': 'internal_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 4, 'name': 'approval_ref', 'type': 'VARCHAR(200)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 5, 'name': 'is_active', 'type': 'BOOLEAN', 'notnull': 1, 'dflt_value': None, 'pk': 0}]
PRAGMA foreign_key_list: [{'id': 0, 'seq': 0, 'table': 'canonical_approvals', 'from': 'approval_ref', 'to': 'approval_ref', 'on_update': 'NO ACTION', 'on_delete': 'NO ACTION', 'match': 'NONE'}]
PRAGMA index_list: [{'seq': 0, 'name': 'sqlite_autoindex_canonical_identity_bindings_1', 'unique': 1, 'origin': 'u', 'partial': 0}]

[TABLE canonical_ingestion_audits] row_count=0
PRAGMA table_info: [{'cid': 0, 'name': 'ingestion_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 1}, {'cid': 1, 'name': 'records_accepted', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 2, 'name': 'records_duplicate', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 3, 'name': 'records_rejected', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 4, 'name': 'error_code', 'type': 'VARCHAR(80)', 'notnull': 0, 'dflt_value': None, 'pk': 0}]
PRAGMA foreign_key_list: [{'id': 0, 'seq': 0, 'table': 'ingestion_runs', 'from': 'ingestion_id', 'to': 'ingestion_id', 'on_update': 'NO ACTION', 'on_delete': 'CASCADE', 'match': 'NONE'}]
PRAGMA index_list: []

[TABLE canonical_report_types] row_count=2
PRAGMA table_info: [{'cid': 0, 'name': 'report_type_id', 'type': 'VARCHAR(40)', 'notnull': 1, 'dflt_value': None, 'pk': 1}, {'cid': 1, 'name': 'display_name', 'type': 'VARCHAR(120)', 'notnull': 1, 'dflt_value': None, 'pk': 0}]
PRAGMA foreign_key_list: []
PRAGMA index_list: [{'seq': 0, 'name': 'sqlite_autoindex_canonical_report_types_1', 'unique': 1, 'origin': 'pk', 'partial': 0}]

[TABLE canonical_report_versions] row_count=0
PRAGMA table_info: [{'cid': 0, 'name': 'canonical_report_version_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 1}, {'cid': 1, 'name': 'canonical_report_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 2, 'name': 'external_version_id', 'type': 'VARCHAR(200)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 3, 'name': 'version_number', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 4, 'name': 'publication_datetime', 'type': 'DATETIME', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 5, 'name': 'is_audited', 'type': 'BOOLEAN', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 6, 'name': 'is_restated', 'type': 'BOOLEAN', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 7, 'name': 'scenario_approval_ref', 'type': 'VARCHAR(200)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 8, 'name': 'source_identity', 'type': 'VARCHAR(200)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 9, 'name': 'revision_identity', 'type': 'VARCHAR(200)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 10, 'name': 'source_artifact_sha256', 'type': 'VARCHAR(64)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 11, 'name': 'extraction_standard_id', 'type': 'VARCHAR(200)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 12, 'name': 'extraction_standard_approval_ref', 'type': 'VARCHAR(200)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 13, 'name': 'template_id', 'type': 'VARCHAR(200)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 14, 'name': 'template_version', 'type': 'VARCHAR(100)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 15, 'name': 'template_sha256', 'type': 'VARCHAR(64)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 16, 'name': 'template_approval_ref', 'type': 'VARCHAR(200)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 17, 'name': 'extraction_owner', 'type': 'VARCHAR(200)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 18, 'name': 'supersedes_version_id', 'type': 'INTEGER', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 19, 'name': 'created_at', 'type': 'DATETIME', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 20, 'name': 'template_version_id', 'type': 'INTEGER', 'notnull': 0, 'dflt_value': None, 'pk': 0}]
PRAGMA foreign_key_list: [{'id': 0, 'seq': 0, 'table': 'canonical_report_versions', 'from': 'supersedes_version_id', 'to': 'canonical_report_version_id', 'on_update': 'NO ACTION', 'on_delete': 'NO ACTION', 'match': 'NONE'}, {'id': 1, 'seq': 0, 'table': 'canonical_approvals', 'from': 'template_approval_ref', 'to': 'approval_ref', 'on_update': 'NO ACTION', 'on_delete': 'NO ACTION', 'match': 'NONE'}, {'id': 2, 'seq': 0, 'table': 'canonical_approvals', 'from': 'extraction_standard_approval_ref', 'to': 'approval_ref', 'on_update': 'NO ACTION', 'on_delete': 'NO ACTION', 'match': 'NONE'}, {'id': 3, 'seq': 0, 'table': 'canonical_approvals', 'from': 'scenario_approval_ref', 'to': 'approval_ref', 'on_update': 'NO ACTION', 'on_delete': 'NO ACTION', 'match': 'NONE'}, {'id': 4, 'seq': 0, 'table': 'canonical_reports', 'from': 'canonical_report_id', 'to': 'canonical_report_id', 'on_update': 'NO ACTION', 'on_delete': 'NO ACTION', 'match': 'NONE'}, {'id': 5, 'seq': 0, 'table': 'company_table_template_version', 'from': 'template_version_id', 'to': 'template_version_id', 'on_update': 'NO ACTION', 'on_delete': 'RESTRICT', 'match': 'NONE'}]
PRAGMA index_list: [{'seq': 0, 'name': 'sqlite_autoindex_canonical_report_versions_3', 'unique': 1, 'origin': 'u', 'partial': 0}, {'seq': 1, 'name': 'sqlite_autoindex_canonical_report_versions_2', 'unique': 1, 'origin': 'u', 'partial': 0}, {'seq': 2, 'name': 'sqlite_autoindex_canonical_report_versions_1', 'unique': 1, 'origin': 'u', 'partial': 0}]

[TABLE canonical_reports] row_count=0
PRAGMA table_info: [{'cid': 0, 'name': 'canonical_report_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 1}, {'cid': 1, 'name': 'external_report_id', 'type': 'VARCHAR(200)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 2, 'name': 'company_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 3, 'name': 'report_type_id', 'type': 'VARCHAR(200)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 4, 'name': 'title', 'type': 'VARCHAR(300)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 5, 'name': 'created_at', 'type': 'DATETIME', 'notnull': 1, 'dflt_value': None, 'pk': 0}]
PRAGMA foreign_key_list: [{'id': 0, 'seq': 0, 'table': 'companies', 'from': 'company_id', 'to': 'company_id', 'on_update': 'NO ACTION', 'on_delete': 'NO ACTION', 'match': 'NONE'}]
PRAGMA index_list: [{'seq': 0, 'name': 'sqlite_autoindex_canonical_reports_1', 'unique': 1, 'origin': 'u', 'partial': 0}]

[TABLE canonical_share_observations] row_count=13
PRAGMA table_info: [{'cid': 0, 'name': 'share_observation_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 1}, {'cid': 1, 'name': 'company_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 2, 'name': 'shares_outstanding', 'type': 'BIGINT', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 3, 'name': 'effective_jalali_year', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 4, 'name': 'effective_jalali_month', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 5, 'name': 'effective_jalali_day', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 6, 'name': 'recorded_at', 'type': 'DATETIME', 'notnull': 1, 'dflt_value': 'CURRENT_TIMESTAMP', 'pk': 0}, {'cid': 7, 'name': 'supersedes_observation_id', 'type': 'INTEGER', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 8, 'name': 'recorded_by', 'type': 'VARCHAR(120)', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 9, 'name': 'change_reason', 'type': 'VARCHAR(500)', 'notnull': 0, 'dflt_value': None, 'pk': 0}]
PRAGMA foreign_key_list: [{'id': 0, 'seq': 0, 'table': 'canonical_share_observations', 'from': 'supersedes_observation_id', 'to': 'share_observation_id', 'on_update': 'NO ACTION', 'on_delete': 'NO ACTION', 'match': 'NONE'}, {'id': 1, 'seq': 0, 'table': 'companies', 'from': 'company_id', 'to': 'company_id', 'on_update': 'NO ACTION', 'on_delete': 'CASCADE', 'match': 'NONE'}]
PRAGMA index_list: [{'seq': 0, 'name': 'uq_share_observation_root_identity', 'unique': 1, 'origin': 'c', 'partial': 1}, {'seq': 1, 'name': 'sqlite_autoindex_canonical_share_observations_1', 'unique': 1, 'origin': 'u', 'partial': 0}]

[TABLE companies] row_count=14
PRAGMA table_info: [{'cid': 0, 'name': 'company_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 1}, {'cid': 1, 'name': 'national_id', 'type': 'VARCHAR(20)', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 2, 'name': 'ticker', 'type': 'VARCHAR(50)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 3, 'name': 'company_name', 'type': 'VARCHAR(200)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 4, 'name': 'industry_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 5, 'name': 'codal_symbol', 'type': 'VARCHAR(50)', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 6, 'name': 'fiscal_year_end', 'type': 'VARCHAR(10)', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 7, 'name': 'status', 'type': 'VARCHAR(30)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 8, 'name': 'is_active', 'type': 'BOOLEAN', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 9, 'name': 'created_at', 'type': 'DATETIME', 'notnull': 0, 'dflt_value': None, 'pk': 0}]
PRAGMA foreign_key_list: [{'id': 0, 'seq': 0, 'table': 'industries', 'from': 'industry_id', 'to': 'industry_id', 'on_update': 'NO ACTION', 'on_delete': 'NO ACTION', 'match': 'NONE'}]
PRAGMA index_list: [{'seq': 0, 'name': 'uq_company_codal_symbol', 'unique': 1, 'origin': 'c', 'partial': 1}, {'seq': 1, 'name': 'uq_company_ticker', 'unique': 1, 'origin': 'c', 'partial': 0}, {'seq': 2, 'name': 'sqlite_autoindex_companies_1', 'unique': 1, 'origin': 'u', 'partial': 0}]

[TABLE company_software_lifecycle] row_count=13
PRAGMA table_info: [{'cid': 0, 'name': 'company_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 1}, {'cid': 1, 'name': 'software_use_start_jalali_year', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 2, 'name': 'software_use_start_jalali_month', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 3, 'name': 'software_use_start_jalali_day', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}]
PRAGMA foreign_key_list: [{'id': 0, 'seq': 0, 'table': 'companies', 'from': 'company_id', 'to': 'company_id', 'on_update': 'NO ACTION', 'on_delete': 'CASCADE', 'match': 'NONE'}]
PRAGMA index_list: []

[TABLE company_table_template] row_count=0
PRAGMA table_info: [{'cid': 0, 'name': 'template_id', 'type': 'VARCHAR(200)', 'notnull': 1, 'dflt_value': None, 'pk': 1}, {'cid': 1, 'name': 'scope_type', 'type': 'VARCHAR(12)', 'notnull': 1, 'dflt_value': "'COMPANY'", 'pk': 0}, {'cid': 2, 'name': 'company_id', 'type': 'INTEGER', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 3, 'name': 'industry_code', 'type': 'VARCHAR(50)', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 4, 'name': 'report_type_id', 'type': 'VARCHAR(40)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 5, 'name': 'created_at', 'type': 'DATETIME', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 6, 'name': 'created_by', 'type': 'VARCHAR(200)', 'notnull': 1, 'dflt_value': None, 'pk': 0}]
PRAGMA foreign_key_list: [{'id': 0, 'seq': 0, 'table': 'canonical_report_types', 'from': 'report_type_id', 'to': 'report_type_id', 'on_update': 'NO ACTION', 'on_delete': 'RESTRICT', 'match': 'NONE'}, {'id': 1, 'seq': 0, 'table': 'industries', 'from': 'industry_code', 'to': 'industry_code', 'on_update': 'NO ACTION', 'on_delete': 'RESTRICT', 'match': 'NONE'}, {'id': 2, 'seq': 0, 'table': 'companies', 'from': 'company_id', 'to': 'company_id', 'on_update': 'NO ACTION', 'on_delete': 'RESTRICT', 'match': 'NONE'}]
PRAGMA index_list: [{'seq': 0, 'name': 'uq_industry_template_report_type', 'unique': 1, 'origin': 'c', 'partial': 1}, {'seq': 1, 'name': 'uq_company_template_report_type', 'unique': 1, 'origin': 'c', 'partial': 1}, {'seq': 2, 'name': 'sqlite_autoindex_company_table_template_1', 'unique': 1, 'origin': 'pk', 'partial': 0}]

[TABLE company_table_template_version] row_count=0
PRAGMA table_info: [{'cid': 0, 'name': 'template_version_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 1}, {'cid': 1, 'name': 'template_id', 'type': 'VARCHAR(200)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 2, 'name': 'version_number', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 3, 'name': 'version_label', 'type': 'VARCHAR(100)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 4, 'name': 'status', 'type': 'VARCHAR(10)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 5, 'name': 'source_workbook_sha256', 'type': 'VARCHAR(64)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 6, 'name': 'template_sha256', 'type': 'VARCHAR(64)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 7, 'name': 'template_schema_version', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 8, 'name': 'created_at', 'type': 'DATETIME', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 9, 'name': 'created_by', 'type': 'VARCHAR(200)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 10, 'name': 'approved_at', 'type': 'DATETIME', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 11, 'name': 'approved_by', 'type': 'VARCHAR(200)', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 12, 'name': 'approval_ref', 'type': 'VARCHAR(200)', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 13, 'name': 'retired_at', 'type': 'DATETIME', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 14, 'name': 'retired_by', 'type': 'VARCHAR(200)', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 15, 'name': 'supersedes_version_id', 'type': 'INTEGER', 'notnull': 0, 'dflt_value': None, 'pk': 0}]
PRAGMA foreign_key_list: [{'id': 0, 'seq': 0, 'table': 'canonical_approvals', 'from': 'approval_ref', 'to': 'approval_ref', 'on_update': 'NO ACTION', 'on_delete': 'RESTRICT', 'match': 'NONE'}, {'id': 1, 'seq': 0, 'table': 'company_table_template', 'from': 'template_id', 'to': 'template_id', 'on_update': 'NO ACTION', 'on_delete': 'RESTRICT', 'match': 'NONE'}, {'id': 2, 'seq': 0, 'table': 'company_table_template_version', 'from': 'supersedes_version_id', 'to': 'template_version_id', 'on_update': 'NO ACTION', 'on_delete': 'RESTRICT', 'match': 'NONE'}, {'id': 2, 'seq': 1, 'table': 'company_table_template_version', 'from': 'template_id', 'to': 'template_id', 'on_update': 'NO ACTION', 'on_delete': 'RESTRICT', 'match': 'NONE'}]
PRAGMA index_list: [{'seq': 0, 'name': 'uq_company_template_one_approved', 'unique': 1, 'origin': 'c', 'partial': 1}, {'seq': 1, 'name': 'ix_company_template_version_status', 'unique': 0, 'origin': 'c', 'partial': 0}, {'seq': 2, 'name': 'sqlite_autoindex_company_table_template_version_5', 'unique': 1, 'origin': 'u', 'partial': 0}, {'seq': 3, 'name': 'sqlite_autoindex_company_table_template_version_4', 'unique': 1, 'origin': 'u', 'partial': 0}, {'seq': 4, 'name': 'sqlite_autoindex_company_table_template_version_3', 'unique': 1, 'origin': 'u', 'partial': 0}, {'seq': 5, 'name': 'sqlite_autoindex_company_table_template_version_2', 'unique': 1, 'origin': 'u', 'partial': 0}, {'seq': 6, 'name': 'sqlite_autoindex_company_table_template_version_1', 'unique': 1, 'origin': 'u', 'partial': 0}]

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

[TABLE feed_profile_fx_config] row_count=0
PRAGMA table_info: [{'cid': 0, 'name': 'feed_profile_version_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 1}, {'cid': 1, 'name': 'source_identity', 'type': 'VARCHAR(120)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 2, 'name': 'rate_type', 'type': 'VARCHAR(30)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 3, 'name': 'currency_from', 'type': 'VARCHAR(3)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 4, 'name': 'currency_to', 'type': 'VARCHAR(3)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 5, 'name': 'quote_side', 'type': 'VARCHAR(8)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 6, 'name': 'input_unit', 'type': 'VARCHAR(12)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 7, 'name': 'canonical_unit', 'type': 'VARCHAR(12)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 8, 'name': 'multiplier', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 9, 'name': 'calendar', 'type': 'VARCHAR(12)', 'notnull': 1, 'dflt_value': "'JALALI'", 'pk': 0}, {'cid': 10, 'name': 'config_json', 'type': 'TEXT', 'notnull': 1, 'dflt_value': None, 'pk': 0}]
PRAGMA foreign_key_list: [{'id': 0, 'seq': 0, 'table': 'feed_profile_versions', 'from': 'feed_profile_version_id', 'to': 'feed_profile_version_id', 'on_update': 'NO ACTION', 'on_delete': 'RESTRICT', 'match': 'NONE'}]
PRAGMA index_list: []

[TABLE feed_profile_market_config] row_count=0
PRAGMA table_info: [{'cid': 0, 'name': 'feed_profile_version_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 1}, {'cid': 1, 'name': 'company_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 2, 'name': 'ticker', 'type': 'VARCHAR(100)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 3, 'name': 'market_identity', 'type': 'VARCHAR(80)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 4, 'name': 'source_identity', 'type': 'VARCHAR(120)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 5, 'name': 'calendar', 'type': 'VARCHAR(12)', 'notnull': 1, 'dflt_value': "'JALALI'", 'pk': 0}, {'cid': 6, 'name': 'config_json', 'type': 'TEXT', 'notnull': 1, 'dflt_value': None, 'pk': 0}]
PRAGMA foreign_key_list: [{'id': 0, 'seq': 0, 'table': 'companies', 'from': 'company_id', 'to': 'company_id', 'on_update': 'NO ACTION', 'on_delete': 'RESTRICT', 'match': 'NONE'}, {'id': 1, 'seq': 0, 'table': 'feed_profile_versions', 'from': 'feed_profile_version_id', 'to': 'feed_profile_version_id', 'on_update': 'NO ACTION', 'on_delete': 'RESTRICT', 'match': 'NONE'}]
PRAGMA index_list: []

[TABLE feed_profile_versions] row_count=0
PRAGMA table_info: [{'cid': 0, 'name': 'feed_profile_version_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 1}, {'cid': 1, 'name': 'feed_profile_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 2, 'name': 'version_number', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 3, 'name': 'config_schema_version', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': '1', 'pk': 0}, {'cid': 4, 'name': 'config_sha256', 'type': 'VARCHAR(64)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 5, 'name': 'status', 'type': 'VARCHAR(12)', 'notnull': 1, 'dflt_value': "'DRAFT'", 'pk': 0}, {'cid': 6, 'name': 'approval_ref', 'type': 'VARCHAR(200)', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 7, 'name': 'approved_by', 'type': 'VARCHAR(120)', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 8, 'name': 'approved_at', 'type': 'DATETIME', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 9, 'name': 'retired_by', 'type': 'VARCHAR(120)', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 10, 'name': 'retired_at', 'type': 'DATETIME', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 11, 'name': 'supersedes_version_id', 'type': 'INTEGER', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 12, 'name': 'created_at', 'type': 'DATETIME', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 13, 'name': 'created_by', 'type': 'VARCHAR(120)', 'notnull': 1, 'dflt_value': None, 'pk': 0}]
PRAGMA foreign_key_list: [{'id': 0, 'seq': 0, 'table': 'feed_profile_versions', 'from': 'supersedes_version_id', 'to': 'feed_profile_version_id', 'on_update': 'NO ACTION', 'on_delete': 'RESTRICT', 'match': 'NONE'}, {'id': 1, 'seq': 0, 'table': 'canonical_approvals', 'from': 'approval_ref', 'to': 'approval_ref', 'on_update': 'NO ACTION', 'on_delete': 'RESTRICT', 'match': 'NONE'}, {'id': 2, 'seq': 0, 'table': 'feed_profiles', 'from': 'feed_profile_id', 'to': 'feed_profile_id', 'on_update': 'NO ACTION', 'on_delete': 'RESTRICT', 'match': 'NONE'}]
PRAGMA index_list: [{'seq': 0, 'name': 'uq_feed_profile_one_approved_version', 'unique': 1, 'origin': 'c', 'partial': 1}, {'seq': 1, 'name': 'sqlite_autoindex_feed_profile_versions_2', 'unique': 1, 'origin': 'u', 'partial': 0}, {'seq': 2, 'name': 'sqlite_autoindex_feed_profile_versions_1', 'unique': 1, 'origin': 'u', 'partial': 0}]

[TABLE feed_profiles] row_count=0
PRAGMA table_info: [{'cid': 0, 'name': 'feed_profile_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 1}, {'cid': 1, 'name': 'domain', 'type': 'VARCHAR(16)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 2, 'name': 'profile_key', 'type': 'VARCHAR(120)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 3, 'name': 'company_id', 'type': 'INTEGER', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 4, 'name': 'created_at', 'type': 'DATETIME', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 5, 'name': 'created_by', 'type': 'VARCHAR(120)', 'notnull': 1, 'dflt_value': None, 'pk': 0}]
PRAGMA foreign_key_list: [{'id': 0, 'seq': 0, 'table': 'companies', 'from': 'company_id', 'to': 'company_id', 'on_update': 'NO ACTION', 'on_delete': 'RESTRICT', 'match': 'NONE'}]
PRAGMA index_list: [{'seq': 0, 'name': 'uq_feed_profile_market_company', 'unique': 1, 'origin': 'c', 'partial': 1}, {'seq': 1, 'name': 'sqlite_autoindex_feed_profiles_1', 'unique': 1, 'origin': 'u', 'partial': 0}]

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

[TABLE industry_catalog_seed_history] row_count=0
PRAGMA table_info: [{'cid': 0, 'name': 'seed_version', 'type': 'INTEGER', 'notnull': 0, 'dflt_value': None, 'pk': 1}, {'cid': 1, 'name': 'catalog_name', 'type': 'VARCHAR(100)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 2, 'name': 'definition_sha256', 'type': 'VARCHAR(64)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 3, 'name': 'applied_at', 'type': 'DATETIME', 'notnull': 1, 'dflt_value': None, 'pk': 0}]
PRAGMA foreign_key_list: []
PRAGMA index_list: []

[TABLE ingestion_runs] row_count=2
PRAGMA table_info: [{'cid': 0, 'name': 'ingestion_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 1}, {'cid': 1, 'name': 'source', 'type': 'VARCHAR(50)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 2, 'name': 'started_at', 'type': 'DATETIME', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 3, 'name': 'finished_at', 'type': 'DATETIME', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 4, 'name': 'status', 'type': 'VARCHAR(20)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 5, 'name': 'records_found', 'type': 'INTEGER', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 6, 'name': 'records_inserted', 'type': 'INTEGER', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 7, 'name': 'records_updated', 'type': 'INTEGER', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 8, 'name': 'records_failed', 'type': 'INTEGER', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 9, 'name': 'error_log', 'type': 'VARCHAR', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 10, 'name': 'feed_profile_version_id', 'type': 'INTEGER', 'notnull': 0, 'dflt_value': None, 'pk': 0}]
PRAGMA foreign_key_list: [{'id': 0, 'seq': 0, 'table': 'feed_profile_versions', 'from': 'feed_profile_version_id', 'to': 'feed_profile_version_id', 'on_update': 'NO ACTION', 'on_delete': 'RESTRICT', 'match': 'NONE'}]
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
PRAGMA table_info: [{'cid': 0, 'name': 'market_data_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 1}, {'cid': 1, 'name': 'company_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 2, 'name': 'trade_date', 'type': 'DATE', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 3, 'name': 'jalali_year', 'type': 'INTEGER', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 4, 'name': 'jalali_month', 'type': 'INTEGER', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 5, 'name': 'jalali_day', 'type': 'INTEGER', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 6, 'name': 'open_price', 'type': 'NUMERIC(18, 2)', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 7, 'name': 'high_price', 'type': 'NUMERIC(18, 2)', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 8, 'name': 'low_price', 'type': 'NUMERIC(18, 2)', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 9, 'name': 'close_price', 'type': 'NUMERIC(18, 2)', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 10, 'name': 'adjusted_close', 'type': 'NUMERIC(18, 2)', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 11, 'name': 'volume', 'type': 'INTEGER', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 12, 'name': 'value', 'type': 'NUMERIC(24, 2)', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 13, 'name': 'trade_count', 'type': 'INTEGER', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 14, 'name': 'source', 'type': 'VARCHAR(100)', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 15, 'name': 'source_jalali_date', 'type': 'VARCHAR(20)', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 16, 'name': 'source_ticker', 'type': 'VARCHAR(100)', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 17, 'name': 'source_name', 'type': 'VARCHAR(200)', 'notnull': 0, 'dflt_value': None, 'pk': 0}]
PRAGMA foreign_key_list: [{'id': 0, 'seq': 0, 'table': 'companies', 'from': 'company_id', 'to': 'company_id', 'on_update': 'NO ACTION', 'on_delete': 'NO ACTION', 'match': 'NONE'}]
PRAGMA index_list: [{'seq': 0, 'name': 'uq_market_daily_jalali_identity', 'unique': 1, 'origin': 'c', 'partial': 1}, {'seq': 1, 'name': 'sqlite_autoindex_market_daily_1', 'unique': 1, 'origin': 'u', 'partial': 0}]

[TABLE market_daily_corrections] row_count=0
PRAGMA table_info: [{'cid': 0, 'name': 'correction_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 1}, {'cid': 1, 'name': 'market_data_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 2, 'name': 'prior_payload_json', 'type': 'VARCHAR', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 3, 'name': 'corrected_payload_json', 'type': 'VARCHAR', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 4, 'name': 'reason', 'type': 'VARCHAR(500)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 5, 'name': 'authorized_actor', 'type': 'VARCHAR(120)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 6, 'name': 'recorded_at', 'type': 'DATETIME', 'notnull': 1, 'dflt_value': 'CURRENT_TIMESTAMP', 'pk': 0}]
PRAGMA foreign_key_list: [{'id': 0, 'seq': 0, 'table': 'market_daily', 'from': 'market_data_id', 'to': 'market_data_id', 'on_update': 'NO ACTION', 'on_delete': 'RESTRICT', 'match': 'NONE'}]
PRAGMA index_list: [{'seq': 0, 'name': 'ix_market_daily_corrections_market_data_id', 'unique': 0, 'origin': 'c', 'partial': 0}, {'seq': 1, 'name': 'sqlite_autoindex_market_daily_corrections_1', 'unique': 1, 'origin': 'u', 'partial': 0}]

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

[TABLE schema_migrations] row_count=28
PRAGMA table_info: [{'cid': 0, 'name': 'version', 'type': 'INTEGER', 'notnull': 0, 'dflt_value': None, 'pk': 1}, {'cid': 1, 'name': 'name', 'type': 'VARCHAR(200)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 2, 'name': 'applied_at', 'type': 'DATETIME', 'notnull': 1, 'dflt_value': None, 'pk': 0}]
PRAGMA foreign_key_list: []
PRAGMA index_list: []

[TABLE share_count_history] row_count=0
PRAGMA table_info: [{'cid': 0, 'name': 'share_history_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 1}, {'cid': 1, 'name': 'company_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 2, 'name': 'effective_date', 'type': 'DATE', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 3, 'name': 'shares_outstanding', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 4, 'name': 'capital', 'type': 'NUMERIC(24, 2)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 5, 'name': 'source', 'type': 'VARCHAR(100)', 'notnull': 0, 'dflt_value': None, 'pk': 0}]
PRAGMA foreign_key_list: [{'id': 0, 'seq': 0, 'table': 'companies', 'from': 'company_id', 'to': 'company_id', 'on_update': 'NO ACTION', 'on_delete': 'NO ACTION', 'match': 'NONE'}]
PRAGMA index_list: [{'seq': 0, 'name': 'sqlite_autoindex_share_count_history_1', 'unique': 1, 'origin': 'u', 'partial': 0}]

[TABLE template_column_slot] row_count=0
PRAGMA table_info: [{'cid': 0, 'name': 'column_slot_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 1}, {'cid': 1, 'name': 'node_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 2, 'name': 'slot_code', 'type': 'VARCHAR(100)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 3, 'name': 'ordinal', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 4, 'name': 'source_column_index', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 5, 'name': 'column_role', 'type': 'VARCHAR(20)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 6, 'name': 'header_path_key', 'type': 'VARCHAR(500)', 'notnull': 0, 'dflt_value': None, 'pk': 0}]
PRAGMA foreign_key_list: [{'id': 0, 'seq': 0, 'table': 'template_layout_node', 'from': 'node_id', 'to': 'node_id', 'on_update': 'NO ACTION', 'on_delete': 'RESTRICT', 'match': 'NONE'}]
PRAGMA index_list: [{'seq': 0, 'name': 'sqlite_autoindex_template_column_slot_3', 'unique': 1, 'origin': 'u', 'partial': 0}, {'seq': 1, 'name': 'sqlite_autoindex_template_column_slot_2', 'unique': 1, 'origin': 'u', 'partial': 0}, {'seq': 2, 'name': 'sqlite_autoindex_template_column_slot_1', 'unique': 1, 'origin': 'u', 'partial': 0}]

[TABLE template_extraction_span] row_count=0
PRAGMA table_info: [{'cid': 0, 'name': 'span_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 1}, {'cid': 1, 'name': 'node_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 2, 'name': 'source_column_index', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 3, 'name': 'start_row', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 4, 'name': 'end_row', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 5, 'name': 'value_state_policy', 'type': 'VARCHAR(30)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 6, 'name': 'span_order', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}]
PRAGMA foreign_key_list: [{'id': 0, 'seq': 0, 'table': 'template_layout_node', 'from': 'node_id', 'to': 'node_id', 'on_update': 'NO ACTION', 'on_delete': 'RESTRICT', 'match': 'NONE'}]
PRAGMA index_list: [{'seq': 0, 'name': 'ix_template_extraction_span_column_row', 'unique': 0, 'origin': 'c', 'partial': 0}, {'seq': 1, 'name': 'sqlite_autoindex_template_extraction_span_2', 'unique': 1, 'origin': 'u', 'partial': 0}, {'seq': 2, 'name': 'sqlite_autoindex_template_extraction_span_1', 'unique': 1, 'origin': 'u', 'partial': 0}]

[TABLE template_header_binding] row_count=0
PRAGMA table_info: [{'cid': 0, 'name': 'node_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 1}, {'cid': 1, 'name': 'binding_mode', 'type': 'VARCHAR(10)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 2, 'name': 'source_node_id', 'type': 'INTEGER', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 3, 'name': 'definition_version', 'type': 'INTEGER', 'notnull': 0, 'dflt_value': None, 'pk': 0}]
PRAGMA foreign_key_list: [{'id': 0, 'seq': 0, 'table': 'template_layout_node', 'from': 'source_node_id', 'to': 'node_id', 'on_update': 'NO ACTION', 'on_delete': 'RESTRICT', 'match': 'NONE'}, {'id': 1, 'seq': 0, 'table': 'template_layout_node', 'from': 'node_id', 'to': 'node_id', 'on_update': 'NO ACTION', 'on_delete': 'RESTRICT', 'match': 'NONE'}]
PRAGMA index_list: []

[TABLE template_header_cell] row_count=0
PRAGMA table_info: [{'cid': 0, 'name': 'header_cell_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 1}, {'cid': 1, 'name': 'node_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 2, 'name': 'ordinal', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 3, 'name': 'cell_coordinate', 'type': 'VARCHAR(30)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 4, 'name': 'expected_text', 'type': 'TEXT', 'notnull': 1, 'dflt_value': None, 'pk': 0}]
PRAGMA foreign_key_list: [{'id': 0, 'seq': 0, 'table': 'template_layout_node', 'from': 'node_id', 'to': 'node_id', 'on_update': 'NO ACTION', 'on_delete': 'RESTRICT', 'match': 'NONE'}]
PRAGMA index_list: [{'seq': 0, 'name': 'sqlite_autoindex_template_header_cell_2', 'unique': 1, 'origin': 'u', 'partial': 0}, {'seq': 1, 'name': 'sqlite_autoindex_template_header_cell_1', 'unique': 1, 'origin': 'u', 'partial': 0}]

[TABLE template_layout_node] row_count=0
PRAGMA table_info: [{'cid': 0, 'name': 'node_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 1}, {'cid': 1, 'name': 'worksheet_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 2, 'name': 'template_version_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 3, 'name': 'parent_node_id', 'type': 'INTEGER', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 4, 'name': 'node_kind', 'type': 'VARCHAR(10)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 5, 'name': 'node_code', 'type': 'VARCHAR(100)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 6, 'name': 'display_name', 'type': 'VARCHAR(200)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 7, 'name': 'order_index', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 8, 'name': 'min_row', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 9, 'name': 'max_row', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 10, 'name': 'min_column', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 11, 'name': 'max_column', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 12, 'name': 'title_cell_coordinate', 'type': 'VARCHAR(30)', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 13, 'name': 'title_text', 'type': 'TEXT', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 14, 'name': 'title_search_range', 'type': 'VARCHAR(50)', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 15, 'name': 'marker_cell_coordinate', 'type': 'VARCHAR(30)', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 16, 'name': 'marker_text', 'type': 'TEXT', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 17, 'name': 'structural_fingerprint', 'type': 'VARCHAR(64)', 'notnull': 0, 'dflt_value': None, 'pk': 0}]
PRAGMA foreign_key_list: [{'id': 0, 'seq': 0, 'table': 'template_layout_node', 'from': 'parent_node_id', 'to': 'node_id', 'on_update': 'NO ACTION', 'on_delete': 'RESTRICT', 'match': 'NONE'}, {'id': 0, 'seq': 1, 'table': 'template_layout_node', 'from': 'worksheet_id', 'to': 'worksheet_id', 'on_update': 'NO ACTION', 'on_delete': 'RESTRICT', 'match': 'NONE'}, {'id': 1, 'seq': 0, 'table': 'template_worksheet', 'from': 'worksheet_id', 'to': 'worksheet_id', 'on_update': 'NO ACTION', 'on_delete': 'RESTRICT', 'match': 'NONE'}, {'id': 1, 'seq': 1, 'table': 'template_worksheet', 'from': 'template_version_id', 'to': 'template_version_id', 'on_update': 'NO ACTION', 'on_delete': 'RESTRICT', 'match': 'NONE'}]
PRAGMA index_list: [{'seq': 0, 'name': 'sqlite_autoindex_template_layout_node_3', 'unique': 1, 'origin': 'u', 'partial': 0}, {'seq': 1, 'name': 'sqlite_autoindex_template_layout_node_2', 'unique': 1, 'origin': 'u', 'partial': 0}, {'seq': 2, 'name': 'sqlite_autoindex_template_layout_node_1', 'unique': 1, 'origin': 'u', 'partial': 0}]

[TABLE template_node_range] row_count=0
PRAGMA table_info: [{'cid': 0, 'name': 'range_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 1}, {'cid': 1, 'name': 'node_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 2, 'name': 'range_role', 'type': 'VARCHAR(20)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 3, 'name': 'range_order', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 4, 'name': 'header_level', 'type': 'INTEGER', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 5, 'name': 'min_row', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 6, 'name': 'max_row', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 7, 'name': 'min_column', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 8, 'name': 'max_column', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 9, 'name': 'source_a1_range', 'type': 'VARCHAR(50)', 'notnull': 1, 'dflt_value': None, 'pk': 0}]
PRAGMA foreign_key_list: [{'id': 0, 'seq': 0, 'table': 'template_layout_node', 'from': 'node_id', 'to': 'node_id', 'on_update': 'NO ACTION', 'on_delete': 'RESTRICT', 'match': 'NONE'}]
PRAGMA index_list: [{'seq': 0, 'name': 'sqlite_autoindex_template_node_range_1', 'unique': 1, 'origin': 'u', 'partial': 0}]

[TABLE template_worksheet] row_count=0
PRAGMA table_info: [{'cid': 0, 'name': 'worksheet_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 1}, {'cid': 1, 'name': 'template_version_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 2, 'name': 'sample_ordinal', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 3, 'name': 'sample_name', 'type': 'VARCHAR(200)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 4, 'name': 'identity_strategy', 'type': 'VARCHAR(40)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 5, 'name': 'is_required', 'type': 'BOOLEAN', 'notnull': 1, 'dflt_value': None, 'pk': 0}]
PRAGMA foreign_key_list: [{'id': 0, 'seq': 0, 'table': 'company_table_template_version', 'from': 'template_version_id', 'to': 'template_version_id', 'on_update': 'NO ACTION', 'on_delete': 'RESTRICT', 'match': 'NONE'}]
PRAGMA index_list: [{'seq': 0, 'name': 'sqlite_autoindex_template_worksheet_3', 'unique': 1, 'origin': 'u', 'partial': 0}, {'seq': 1, 'name': 'sqlite_autoindex_template_worksheet_2', 'unique': 1, 'origin': 'u', 'partial': 0}, {'seq': 2, 'name': 'sqlite_autoindex_template_worksheet_1', 'unique': 1, 'origin': 'u', 'partial': 0}]

=== FOCUSED MIGRATION 9 / COMPATIBILITY DIAGNOSTICS ===
migration_9_ledger_entry: [(9, 'codal_excel_source_metadata', '2026-11-07 11:15:36.865524')]
raw_financial_facts.source_sheet: present; rows=505; non_null=505
raw_financial_facts.source_column_header: present; rows=505; non_null=505
reports.report_type_counts: [{'report_type': 'CODAL_XLSX_TEMP_TEST', 'row_count': 2}]
forecast_versions: row_count=ABSENT
forecast_input_refs: row_count=ABSENT
canonical_and_share_history_tables:
  canonical_approvals: present; row_count=26
  canonical_identity_bindings: present; row_count=13
  canonical_company_fiscal_calendars: present; row_count=13
  canonical_ingestion_audits: present; row_count=0
  canonical_reports: present; row_count=0
  canonical_report_versions: present; row_count=0
  canonical_financial_periods: present; row_count=0
  canonical_dimension_sets: present; row_count=0
  canonical_dimension_members: present; row_count=0
  canonical_financial_facts: present; row_count=0
  canonical_fact_provenance: present; row_count=0
  financial_facts: absent
  canonical_share_observations: present; row_count=13
  company_software_lifecycle: present; row_count=13
  share_count_history: present; row_count=0
  corporate_actions: present; row_count=0
migration_10_11_named_indexes_and_triggers: [{'type': 'index', 'name': 'uq_fx_jalali_identity', 'tbl_name': 'fx_rates', 'sql': 'CREATE UNIQUE INDEX uq_fx_jalali_identity ON fx_rates(jalali_year, jalali_month, jalali_day, currency_from, currency_to, rate_type) WHERE jalali_year IS NOT NULL AND jalali_month IS NOT NULL AND jalali_day IS NOT NULL'}, {'type': 'index', 'name': 'uq_market_daily_jalali_identity', 'tbl_name': 'market_daily', 'sql': 'CREATE UNIQUE INDEX uq_market_daily_jalali_identity ON market_daily(company_id, jalali_year, jalali_month, jalali_day) WHERE jalali_year IS NOT NULL AND jalali_month IS NOT NULL AND jalali_day IS NOT NULL'}, {'type': 'index', 'name': 'uq_share_observation_root_identity', 'tbl_name': 'canonical_share_observations', 'sql': 'CREATE UNIQUE INDEX uq_share_observation_root_identity ON canonical_share_observations (company_id, effective_jalali_year, effective_jalali_month, effective_jalali_day) WHERE supersedes_observation_id IS NULL'}, {'type': 'trigger', 'name': 'trg_company_use_start_immutable', 'tbl_name': 'company_software_lifecycle', 'sql': "CREATE TRIGGER trg_company_use_start_immutable BEFORE UPDATE ON company_software_lifecycle WHEN EXISTS (SELECT 1 FROM canonical_share_observations WHERE company_id = OLD.company_id) BEGIN SELECT RAISE(ABORT, 'COMPANY_SOFTWARE_USE_START_LOCKED'); END"}, {'type': 'trigger', 'name': 'trg_company_use_start_no_delete', 'tbl_name': 'company_software_lifecycle', 'sql': "CREATE TRIGGER trg_company_use_start_no_delete BEFORE DELETE ON company_software_lifecycle WHEN EXISTS (SELECT 1 FROM canonical_share_observations WHERE company_id = OLD.company_id) BEGIN SELECT RAISE(ABORT, 'COMPANY_SOFTWARE_USE_START_LOCKED'); END"}, {'type': 'trigger', 'name': 'trg_fx_jalali_identity_insert_complete', 'tbl_name': 'fx_rates', 'sql': 'CREATE TRIGGER "trg_fx_jalali_identity_insert_complete" BEFORE INSERT ON "fx_rates" WHEN (NEW.jalali_year IS NULL AND (NEW.jalali_month IS NOT NULL OR NEW.jalali_day IS NOT NULL)) OR (NEW.jalali_month IS NULL AND (NEW.jalali_year IS NOT NULL OR NEW.jalali_day IS NOT NULL)) OR (NEW.jalali_day IS NULL AND (NEW.jalali_year IS NOT NULL OR NEW.jalali_month IS NOT NULL)) BEGIN SELECT RAISE(ABORT, \'JALALI_IDENTITY_INCOMPLETE\'); END'}, {'type': 'trigger', 'name': 'trg_fx_jalali_identity_update_complete', 'tbl_name': 'fx_rates', 'sql': 'CREATE TRIGGER "trg_fx_jalali_identity_update_complete" BEFORE UPDATE ON "fx_rates" WHEN (NEW.jalali_year IS NULL AND (NEW.jalali_month IS NOT NULL OR NEW.jalali_day IS NOT NULL)) OR (NEW.jalali_month IS NULL AND (NEW.jalali_year IS NOT NULL OR NEW.jalali_day IS NOT NULL)) OR (NEW.jalali_day IS NULL AND (NEW.jalali_year IS NOT NULL OR NEW.jalali_month IS NOT NULL)) BEGIN SELECT RAISE(ABORT, \'JALALI_IDENTITY_INCOMPLETE\'); END'}, {'type': 'trigger', 'name': 'trg_fx_jalali_valid_insert', 'tbl_name': 'fx_rates', 'sql': 'CREATE TRIGGER "trg_fx_jalali_valid_insert" BEFORE INSERT ON "fx_rates" WHEN NOT (NEW."jalali_year" IS NULL AND NEW."jalali_month" IS NULL AND NEW."jalali_day" IS NULL) AND NOT ((CASE WHEN typeof(NEW."jalali_year") = \'integer\' AND NEW."jalali_year" BETWEEN 1 AND 9377 AND typeof(NEW."jalali_month") = \'integer\' AND NEW."jalali_month" BETWEEN 1 AND 12 AND typeof(NEW."jalali_day") = \'integer\' AND NEW."jalali_day" BETWEEN 1 AND 31 THEN CASE WHEN NEW."jalali_month" BETWEEN 1 AND 6 THEN 1 WHEN NEW."jalali_month" BETWEEN 7 AND 11 THEN CASE WHEN NEW."jalali_day" <= 30 THEN 1 ELSE 0 END WHEN NEW."jalali_month" = 12 THEN CASE WHEN NEW."jalali_day" <= 29 OR (NEW."jalali_day" = 30 AND ((NEW."jalali_year" % 33) IN (1,5,9,13,17,22,26,30))) THEN 1 ELSE 0 END ELSE 0 END ELSE 0 END) = 1) BEGIN SELECT RAISE(ABORT, \'INVALID_JALALI_DATE\'); END'}, {'type': 'trigger', 'name': 'trg_fx_jalali_valid_update', 'tbl_name': 'fx_rates', 'sql': 'CREATE TRIGGER "trg_fx_jalali_valid_update" BEFORE UPDATE ON "fx_rates" WHEN NOT (NEW."jalali_year" IS NULL AND NEW."jalali_month" IS NULL AND NEW."jalali_day" IS NULL) AND NOT ((CASE WHEN typeof(NEW."jalali_year") = \'integer\' AND NEW."jalali_year" BETWEEN 1 AND 9377 AND typeof(NEW."jalali_month") = \'integer\' AND NEW."jalali_month" BETWEEN 1 AND 12 AND typeof(NEW."jalali_day") = \'integer\' AND NEW."jalali_day" BETWEEN 1 AND 31 THEN CASE WHEN NEW."jalali_month" BETWEEN 1 AND 6 THEN 1 WHEN NEW."jalali_month" BETWEEN 7 AND 11 THEN CASE WHEN NEW."jalali_day" <= 30 THEN 1 ELSE 0 END WHEN NEW."jalali_month" = 12 THEN CASE WHEN NEW."jalali_day" <= 29 OR (NEW."jalali_day" = 30 AND ((NEW."jalali_year" % 33) IN (1,5,9,13,17,22,26,30))) THEN 1 ELSE 0 END ELSE 0 END ELSE 0 END) = 1) BEGIN SELECT RAISE(ABORT, \'INVALID_JALALI_DATE\'); END'}, {'type': 'trigger', 'name': 'trg_market_jalali_identity_insert_complete', 'tbl_name': 'market_daily', 'sql': 'CREATE TRIGGER "trg_market_jalali_identity_insert_complete" BEFORE INSERT ON "market_daily" WHEN (NEW.jalali_year IS NULL AND (NEW.jalali_month IS NOT NULL OR NEW.jalali_day IS NOT NULL)) OR (NEW.jalali_month IS NULL AND (NEW.jalali_year IS NOT NULL OR NEW.jalali_day IS NOT NULL)) OR (NEW.jalali_day IS NULL AND (NEW.jalali_year IS NOT NULL OR NEW.jalali_month IS NOT NULL)) BEGIN SELECT RAISE(ABORT, \'JALALI_IDENTITY_INCOMPLETE\'); END'}, {'type': 'trigger', 'name': 'trg_market_jalali_identity_update_complete', 'tbl_name': 'market_daily', 'sql': 'CREATE TRIGGER "trg_market_jalali_identity_update_complete" BEFORE UPDATE ON "market_daily" WHEN (NEW.jalali_year IS NULL AND (NEW.jalali_month IS NOT NULL OR NEW.jalali_day IS NOT NULL)) OR (NEW.jalali_month IS NULL AND (NEW.jalali_year IS NOT NULL OR NEW.jalali_day IS NOT NULL)) OR (NEW.jalali_day IS NULL AND (NEW.jalali_year IS NOT NULL OR NEW.jalali_month IS NOT NULL)) BEGIN SELECT RAISE(ABORT, \'JALALI_IDENTITY_INCOMPLETE\'); END'}, {'type': 'trigger', 'name': 'trg_market_jalali_valid_insert', 'tbl_name': 'market_daily', 'sql': 'CREATE TRIGGER "trg_market_jalali_valid_insert" BEFORE INSERT ON "market_daily" WHEN NOT (NEW."jalali_year" IS NULL AND NEW."jalali_month" IS NULL AND NEW."jalali_day" IS NULL) AND NOT ((CASE WHEN typeof(NEW."jalali_year") = \'integer\' AND NEW."jalali_year" BETWEEN 1 AND 9377 AND typeof(NEW."jalali_month") = \'integer\' AND NEW."jalali_month" BETWEEN 1 AND 12 AND typeof(NEW."jalali_day") = \'integer\' AND NEW."jalali_day" BETWEEN 1 AND 31 THEN CASE WHEN NEW."jalali_month" BETWEEN 1 AND 6 THEN 1 WHEN NEW."jalali_month" BETWEEN 7 AND 11 THEN CASE WHEN NEW."jalali_day" <= 30 THEN 1 ELSE 0 END WHEN NEW."jalali_month" = 12 THEN CASE WHEN NEW."jalali_day" <= 29 OR (NEW."jalali_day" = 30 AND ((NEW."jalali_year" % 33) IN (1,5,9,13,17,22,26,30))) THEN 1 ELSE 0 END ELSE 0 END ELSE 0 END) = 1) BEGIN SELECT RAISE(ABORT, \'INVALID_JALALI_DATE\'); END'}, {'type': 'trigger', 'name': 'trg_market_jalali_valid_update', 'tbl_name': 'market_daily', 'sql': 'CREATE TRIGGER "trg_market_jalali_valid_update" BEFORE UPDATE ON "market_daily" WHEN NOT (NEW."jalali_year" IS NULL AND NEW."jalali_month" IS NULL AND NEW."jalali_day" IS NULL) AND NOT ((CASE WHEN typeof(NEW."jalali_year") = \'integer\' AND NEW."jalali_year" BETWEEN 1 AND 9377 AND typeof(NEW."jalali_month") = \'integer\' AND NEW."jalali_month" BETWEEN 1 AND 12 AND typeof(NEW."jalali_day") = \'integer\' AND NEW."jalali_day" BETWEEN 1 AND 31 THEN CASE WHEN NEW."jalali_month" BETWEEN 1 AND 6 THEN 1 WHEN NEW."jalali_month" BETWEEN 7 AND 11 THEN CASE WHEN NEW."jalali_day" <= 30 THEN 1 ELSE 0 END WHEN NEW."jalali_month" = 12 THEN CASE WHEN NEW."jalali_day" <= 29 OR (NEW."jalali_day" = 30 AND ((NEW."jalali_year" % 33) IN (1,5,9,13,17,22,26,30))) THEN 1 ELSE 0 END ELSE 0 END ELSE 0 END) = 1) BEGIN SELECT RAISE(ABORT, \'INVALID_JALALI_DATE\'); END'}, {'type': 'trigger', 'name': 'trg_share_observation_insert_guard', 'tbl_name': 'canonical_share_observations', 'sql': 'CREATE TRIGGER "trg_share_observation_insert_guard" BEFORE INSERT ON canonical_share_observations WHEN NOT EXISTS (SELECT 1 FROM company_software_lifecycle WHERE company_id = NEW.company_id) BEGIN SELECT RAISE(ABORT, \'COMPANY_SOFTWARE_USE_START_REQUIRED\'); END'}, {'type': 'trigger', 'name': 'trg_share_observation_manual_audit_required', 'tbl_name': 'canonical_share_observations', 'sql': "CREATE TRIGGER trg_share_observation_manual_audit_required BEFORE INSERT ON canonical_share_observations WHEN NEW.recorded_by IS NULL OR length(trim(NEW.recorded_by)) = 0 OR length(NEW.recorded_by) > 120 OR NEW.change_reason IS NULL OR length(trim(NEW.change_reason)) = 0 OR length(NEW.change_reason) > 500 BEGIN SELECT RAISE(ABORT, 'SHARE_OBSERVATION_AUDIT_REQUIRED'); END"}, {'type': 'trigger', 'name': 'trg_share_observation_supersedes_guard', 'tbl_name': 'canonical_share_observations', 'sql': "CREATE TRIGGER trg_share_observation_supersedes_guard BEFORE INSERT ON canonical_share_observations WHEN NEW.supersedes_observation_id IS NOT NULL AND (NOT EXISTS (SELECT 1 FROM canonical_share_observations AS previous WHERE previous.share_observation_id = NEW.supersedes_observation_id AND previous.company_id = NEW.company_id AND previous.effective_jalali_year = NEW.effective_jalali_year AND previous.effective_jalali_month = NEW.effective_jalali_month AND previous.effective_jalali_day = NEW.effective_jalali_day) OR EXISTS (SELECT 1 FROM canonical_share_observations AS successor WHERE successor.supersedes_observation_id = NEW.supersedes_observation_id)) BEGIN SELECT RAISE(ABORT, 'SHARE_SUPERSESSION_IDENTITY_MISMATCH'); END"}, {'type': 'trigger', 'name': 'trg_share_observations_no_delete', 'tbl_name': 'canonical_share_observations', 'sql': "CREATE TRIGGER trg_share_observations_no_delete BEFORE DELETE ON canonical_share_observations BEGIN SELECT RAISE(ABORT, 'SHARE_OBSERVATIONS_APPEND_ONLY'); END"}, {'type': 'trigger', 'name': 'trg_share_observations_no_update', 'tbl_name': 'canonical_share_observations', 'sql': "CREATE TRIGGER trg_share_observations_no_update BEFORE UPDATE ON canonical_share_observations BEGIN SELECT RAISE(ABORT, 'SHARE_OBSERVATIONS_APPEND_ONLY'); END"}]

=== FOREIGN KEY CHECK ===
violations: []

=== INTEGRITY CHECK ===
result: ['ok']