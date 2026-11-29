# DB-IMPL-003 — وضعیت اجرا

پیاده‌سازی DB-IMPL-003 اکنون PARTIAL است. مدل `CanonicalShareObservation`، تاریخ شروع استفادهٔ صریح شرکت، Migration 11، سرویس ورود دستی و فرم ثبت تاریخچه در پیاده‌سازی پایه قرار دارند. در این ادامه موارد زیر اضافه شدند:

- محاسبهٔ ordinal و فاصلهٔ روز جلالی با API `jdatetime` و تبدیل cutoff آگاه UTC به تاریخ تهران با `Asia/Tehran`.
- خواندن PIT فقط از مشاهده‌های canonical، با فیلتر هم‌زمان `recorded_at <= cutoff` و تاریخ مؤثر تا روز جلالی cutoff؛ زنجیرهٔ اصلاحات در همان cutoff resolve می‌شود.
- میانگین وزنی runtime برای بازهٔ `FinancialPeriod` با وزن روزهای جلالی و پوشش کامل بازه؛ سابقهٔ اولیه به عقب تعمیم داده نمی‌شود و صفر از نبود داده جدا می‌ماند.
- اتصال این مقدار فقط به مسیر canonical Stage 5، به همراه شناسهٔ مشاهده، تاریخ مؤثر، زمان ثبت و علت unavailable در audit. مسیر legacy share history استفاده نمی‌شود و شاخهٔ legacy تغییر نکرده است.

فایل‌های تغییرکرده در این ادامه: `requirements.txt`; `src/core/jalali.py`; `src/forecast/canonical_queries.py`; `src/forecast/canonical_adapter.py`; `src/forecast/service.py`; `src/ui/share_history.py`; `src/tests/test_jalali_contract.py`; `src/tests/test_canonical_share_history.py`; `src/tests/test_canonical_stage5_adapter.py`; `src/tests/test_share_history_ui.py` (جدید); `database/reports/DB_IMPL_003_CANONICAL_SHARE_HISTORY_DESIGN.md`; این فایل؛ و `database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md`. فایل‌های پایهٔ همین کار که پیش‌تر اضافه شده و پذیرفته شده‌اند: `src/models/canonical_share.py`, `src/ingestion/share_history.py`, `src/migrations/runner.py`, `src/ui/__init__.py` و تست‌های migration/service و migration-version expectations در `src/tests/test_canonical_writer.py`, `src/tests/test_stage1_database_integrity.py`, `src/tests/test_task017_model_constraints.py`.

مانع باقیماندهٔ UI: در checkout هیچ entry point، navigation builder یا برنامهٔ اصلی Tk وجود ندارد؛ تنها UI، فرم تاریخچهٔ سهام است. فرم اکنون تابع `register_share_history_menu_action(menu, parent)` دارد تا میزبان آن را به منوی خودش متصل کند، اما میزبان موجودی نیست که این تابع را فراخوانی کند. بنابراین اتصال به navigation واقعی هنوز انجام‌شدنی نیست و وضعیت PARTIAL می‌ماند.

مالک گزارش کرده تست‌های baseline با فرمان قبلی **55 passed در 12.33s** داشته‌اند. در این ادامه هیچ pytest یا تست دیگری اجرا نشد، طبق `PROMPT.md`. `py_compile` و `git diff --check` موفق شدند. محیط Windows فعلی `tzdata` ندارد؛ این وابستگی به `requirements.txt` اضافه شده است و باید پیش از اجرای تست‌های timezone نصب شود. هیچ migration روی دیتابیس واقعی اجرا نشد.

ابتدا وابستگی‌های به‌روز را نصب کنید:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

سپس تست‌های مالک:

```powershell
pytest src/tests/test_jalali_contract.py src/tests/test_canonical_share_history.py src/tests/test_canonical_stage5_adapter.py src/tests/test_share_history_ui.py src/tests/test_stage1_database_integrity.py src/tests/test_task017_model_constraints.py src/tests/test_canonical_writer.py src/tests/test_stage5_forecast.py
```

اعمال Migration 11 روی دیتابیس واقعی/هدف یا ثبت دادهٔ عملیاتی نیازمند مجوز جداگانهٔ مالک است.

## تکمیل DB-IMPL-003 — دقت recorded_at

سرویس `record_share_observation()` اکنون زمان UTC را در سمت برنامه با دقت میکروثانیه تولید می‌کند و به‌صورت UTC-naive در SQLite/SQLAlchemy ذخیره می‌کند. `recorded_at` از caller دریافت نمی‌شود و default دیتابیس فقط برای درج مستقیم به‌عنوان fallback باقی مانده است. receipt همچنان زمان را با offset صریح `+00:00` برمی‌گرداند.

تست تازه دو ثبت سرویس در یک ثانیه را بررسی می‌کند، cutoff میان دو زمان ثبت می‌سازد و تأیید می‌کند که PIT فقط مشاهدهٔ اصلی را پیش از correction و correction را در cutoff بعدی می‌بیند. هیچ تستی اجرا نشد؛ طبق `PROMPT.md` اجرای تست بر عهدهٔ مالک است. فرمان مالک در بالا ثبت شده است. DB-IMPL-003 همچنان PARTIAL چون UI host/navigation در مخزن موجود نیست.

## DB-IMPL-003 follow-up — owner failures and provenance ordering

`zErrors.md` reports 397 passed / 8 failed. Seven timezone failures came from running bare `pytest` under the global Python 3.12 interpreter, which lacks `tzdata`; `tzdata` is already in `requirements.txt`. Keep `Asia/Tehran` and the actionable error. The owner should install dependencies and run tests with this same interpreter:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_db_impl_003_20261129 src/tests/test_jalali_contract.py src/tests/test_canonical_share_history.py src/tests/test_canonical_stage5_adapter.py src/tests/test_share_history_ui.py src/tests/test_stage1_database_integrity.py src/tests/test_task017_model_constraints.py src/tests/test_canonical_writer.py src/tests/test_stage5_forecast.py
```

The independent failure was provenance order. Stage 5 now appends canonical share-history refs after canonical/source financial refs and derived Stage 1 refs. This deterministic ordering preserves all valid financial provenance while leaving canonical share provenance last. The focused test asserts all sources and ordering, and existing fail-fast monkeypatches ensure canonical mode never reads legacy financial facts or share history. Tests were not run by the agent; DB-IMPL-003 remains PARTIAL pending the owner's test run and UI host/navigation integration.

Files changed in this pass: `src/forecast/service.py`, `src/tests/test_canonical_stage5_adapter.py`, `database/reports/DB_IMPL_003_CANONICAL_SHARE_HISTORY_DESIGN.md`, `database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md`, and `reply.md`. `PROMPT.md` and `zErrors.md` were read only.

## DB-MIG-001 handoff — 2026-11-29

طرح forward-only و سازگاری داده تهیه شد: [DB_MIG_001_FORWARD_MIGRATION_AND_DATA_COMPATIBILITY_PLAN.md](database/reports/DB_MIG_001_FORWARD_MIGRATION_AND_DATA_COMPATIBILITY_PLAN.md). وضعیت Task 011 برابر PARTIAL است؛ طرح مخزنی تکمیل شده اما شواهد دیتابیس هدف و تصمیم‌های مالک برای اجرای امن باقی است.

یافتهٔ اصلی: runner فعلی migrationهای 1 تا 11 را ثبت می‌کند و نسخهٔ 9 را با نام `canonical_jalali_excel_writer` می‌شناسد؛ گزارش تاریخی DB-AUD-010 از ledger مالک با نام متفاوت `codal_excel_source_metadata` خبر می‌دهد. همچنین مسیر نسبی SQLite، فایل هدف را به working directory زمان اجرای برنامه وابسته می‌کند. پس Migration 10/11 یا هر migration بعدی روی دیتابیس مالک تا inventory فقط‌خواندنی مسیر واقعی، بازیابی source دقیق v9، و backup/restore تأییدشده مسدود است. ریسک حذف نسخهٔ 8 (`forecast_versions` و `forecast_input_refs`) و حفظ کامل provenance و جداول legacy در طرح مشخص شده است.

فایل‌های تغییرکرده: `database/reports/DB_MIG_001_FORWARD_MIGRATION_AND_DATA_COMPATIBILITY_PLAN.md` (جدید)، `database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md`، `reply.md`. هیچ کدی، ORM، migration، دیتابیس یا workflow تغییر نکرد؛ تستی اجرا نشد.

**گام بعدی پیشنهادی:** DB-MIG-002A — گردآوری read-only از connection واقعی برنامه، ledger/DDL/FK/index/triggerها و recovery دقیق Migration 9؛ سپس مالک طرح و دامنهٔ اجرا را تأیید کند. DB-MIG-001 تا آن زمان PARTIAL می‌ماند.

## DB-MIG-002A handoff — 2026-11-29

**Part A:** Migration 9 با نام `codal_excel_source_metadata` در history/refهای محلی بازیابی نشد. جست‌وجوی read-only در source و Git فقط ابزارهای audit/cleanup، گزارش‌ها و guard/test را نشان داد؛ commit، تاریخ، DDL دقیق و model importهای خود migration مشخص نیست. گزارش قبلی وجود دو ستون `source_sheet` و `source_column_header` را در 505 ردیف ثبت کرده، اما این اطلاعات جای source اصلی را نمی‌گیرد. `canonical_jalali_excel_writer` در runner فعلی migration جداگانه‌ای با نام و جداول canonical است که ledger متعارض را رد می‌کند؛ نسبت تاریخی آن به migration گمشده قابل اثبات نیست و نباید حدس زده شود.

**Part B:** ابزار فقط‌خواندنی `src/scripts/inspect_database_migration_state.py` ساخته شد. URL را به‌صورت static از `src/core/database.py` می‌خواند، مسیر را نسبت به CWD resolve می‌کند، اگر فایل موجود نباشد پیش از اتصال متوقف می‌شود و با SQLite `mode=ro` و `PRAGMA query_only=ON` inventory را فقط روی stdout چاپ می‌کند. DDL، ledger/anomalies، ساختار/FK/index، row count، integrity/FK check و diagnostics خواسته‌شده را جمع می‌کند؛ migration اجرا نمی‌کند و فایل/backup ایجاد نمی‌کند.

مالک باید از همان working directory اجرای برنامه این فرمان را اجرا کند و خروجی کامل را ارائه دهد:

```powershell
.\.venv\Scripts\python.exe src/scripts/inspect_database_migration_state.py
```

فایل‌های تغییرکرده: `src/scripts/inspect_database_migration_state.py` (جدید)، `database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md` (بخش 9.52)، و `reply.md`. دیتابیس هنوز توسط این ابزار/عامل بررسی نشده؛ ابهام‌های اصلی، مسیر و ledger واقعی، lineage و DDL نسخهٔ 9، وضعیت فعلی ستون‌های metadata و سازگاری schema با migrationهای 10/11 است. DB-MIG-001 و DB-MIG-002 بسته نشده‌اند. هیچ تستی اجرا نشد.


(analyzer) PS D:\Winprojects\analyzer> .\.venv\Scripts\python.exe src/scripts/inspect_database_migration_state.py
working_directory: D:\winprojects\analyzer
configured_sqlite_url: sqlite:///./tehran_stock.db
resolved_database_path: D:\winprojects\analyzer\tehran_stock.db
file_metadata: {'size_bytes': 688128, 'modified_utc': '2026-11-18T11:52:53.995774+00:00', 'is_file': True}
query_only: 1
sqlite_version: 3.45.3
PRAGMA database_list: [{'seq': 0, 'name': 'main', 'file': 'D:\\winprojects\\analyzer\\tehran_stock.db'}]
journal_mode: delete

=== SCHEMA MIGRATION LEDGER ===
entries: [(1, 'baseline_schema', '2026-11-07 11:15:33.002433'), (2, 'mapping_and_derived_schema', '2026-11-07 11:15:33.284333'), (3, 'normalized_fact_multi_source_provenance', '2026-11-07 11:15:33.552182'), (4, 'one_current_report_version', '2026-11-07 11:15:33.861452'), (5, 'market_daily_jalali_components', '2026-11-07 11:15:34.147308'), (6, 'fx_rates_jalali_components', '2026-11-07 11:15:34.434280'), (7, 'forecast_version_repository', '2026-11-07 11:15:35.767386'), (8, 'remove_forecast_output_persistence', '2026-11-07 11:15:36.573913')]
anomalies: {'non_positive_versions': [], 'invalid_version_rows': [], 'missing_version_names': [], 'duplicate_versions': [], 'gaps_from_1_to_max': [], 'duplicate_names': [], 'unexpected_version_names': []}

=== FULL SQLITE DDL (user tables/indexes/triggers/views) ===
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
CREATE TABLE fx_conversion_rules (
        rule_id INTEGER NOT NULL,
        metric_type VARCHAR(30) NOT NULL,
        conversion_method VARCHAR(50) NOT NULL,
        rate_type VARCHAR(30) NOT NULL,
        description VARCHAR(300),
        PRIMARY KEY (rule_id),
        CONSTRAINT chk_fx_metric_type CHECK (metric_type IN ('FLOW','STOCK','MARKET_VALUE')),
        CONSTRAINT chk_fx_rule_rate_type CHECK (rate_type IN ('FREE_MARKET','OPERATIONAL','OFFICIAL','ESTIMATED','MANUAL_OPERATOR'))
)
[table] fx_rates (table=fx_rates)
CREATE TABLE fx_rates (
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
        CONSTRAINT chk_fx_rate_type CHECK (rate_type IN ('FREE_MARKET','OPERATIONAL','OFFICIAL','ESTIMATED','MANUAL_OPERATOR')),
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
[index] uq_report_current_version (table=report_versions)
CREATE UNIQUE INDEX uq_report_current_version ON report_versions (report_id) WHERE is_current_version IS 1

=== TABLE STRUCTURE AND ROW COUNTS ===

[TABLE companies] row_count=1
PRAGMA table_info: [{'cid': 0, 'name': 'company_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 1}, {'cid': 1, 'name': 'national_id', 'type': 'VARCHAR(20)', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 2, 'name': 'ticker', 'type': 'VARCHAR(50)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 3, 'name': 'company_name', 'type': 'VARCHAR(200)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 4, 'name': 'industry_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 5, 'name': 'codal_symbol', 'type': 'VARCHAR(50)', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 6, 'name': 'fiscal_year_end', 'type': 'VARCHAR(10)', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 7, 'name': 'status', 'type': 'VARCHAR(30)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 8, 'name': 'is_active', 'type': 'BOOLEAN', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 9, 'name': 'created_at', 'type': 'DATETIME', 'notnull': 0, 'dflt_value': None, 'pk': 0}]
PRAGMA foreign_key_list: [{'id': 0, 'seq': 0, 'table': 'industries', 'from': 'industry_id', 'to': 'industry_id', 'on_update': 'NO ACTION', 'on_delete': 'NO ACTION', 'match': 'NONE'}]
PRAGMA index_list: [{'seq': 0, 'name': 'sqlite_autoindex_companies_1', 'unique': 1, 'origin': 'u', 'partial': 0}]

[TABLE corporate_actions] row_count=0
PRAGMA table_info: [{'cid': 0, 'name': 'action_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 1}, {'cid': 1, 'name': 'company_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 2, 'name': 'announcement_date', 'type': 'DATE', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 3, 'name': 'effective_date', 'type': 'DATE', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 4, 'name': 'action_type', 'type': 'VARCHAR(50)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 5, 'name': 'old_share_count', 'type': 'INTEGER', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 6, 'name': 'new_share_count', 'type': 'INTEGER', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 7, 'name': 'ratio', 'type': 'NUMERIC(18, 8)', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 8, 'name': 'source', 'type': 'VARCHAR(100)', 'notnull': 0, 'dflt_value': None, 'pk': 0}]
PRAGMA foreign_key_list: [{'id': 0, 'seq': 0, 'table': 'companies', 'from': 'company_id', 'to': 'company_id', 'on_update': 'NO ACTION', 'on_delete': 'NO ACTION', 'match': 'NONE'}]
PRAGMA index_list: [{'seq': 0, 'name': 'sqlite_autoindex_corporate_actions_1', 'unique': 1, 'origin': 'u', 'partial': 0}]

[TABLE derived_financial_fact_inputs] row_count=0
PRAGMA table_info: [{'cid': 0, 'name': 'input_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 1}, {'cid': 1, 'name': 'derived_fact_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 2, 'name': 'normalized_fact_id', 'type': 'INTEGER', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 3, 'name': 'derived_input_fact_id', 'type': 'INTEGER', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 4, 'name': 'input_role', 'type': 'VARCHAR(100)', 'notnull': 1, 'dflt_value': None, 'pk': 0}]
PRAGMA foreign_key_list: [{'id': 0, 'seq': 0, 'table': 'derived_financial_facts', 'from': 'derived_input_fact_id', 'to': 'derived_fact_id', 'on_update': 'NO ACTION', 'on_delete': 'NO ACTION', 'match': 'NONE'}, {'id': 1, 'seq': 0, 'table': 'normalized_financial_facts', 'from': 'normalized_fact_id', 'to': 'fact_id', 'on_update': 'NO ACTION', 'on_delete': 'NO ACTION', 'match': 'NONE'}, {'id': 2, 'seq': 0, 'table': 'derived_financial_facts', 'from': 'derived_fact_id', 'to': 'derived_fact_id', 'on_update': 'NO ACTION', 'on_delete': 'NO ACTION', 'match': 'NONE'}]
PRAGMA index_list: [{'seq': 0, 'name': 'sqlite_autoindex_derived_financial_fact_inputs_1', 'unique': 1, 'origin': 'u', 'partial': 0}]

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
PRAGMA index_list: [{'seq': 0, 'name': 'sqlite_autoindex_fx_rates_1', 'unique': 1, 'origin': 'u', 'partial': 0}]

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
PRAGMA index_list: [{'seq': 0, 'name': 'sqlite_autoindex_market_daily_1', 'unique': 1, 'origin': 'u', 'partial': 0}]

[TABLE normalized_financial_fact_inputs] row_count=0
PRAGMA table_info: [{'cid': 0, 'name': 'input_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 1}, {'cid': 1, 'name': 'normalized_fact_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 2, 'name': 'raw_fact_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 3, 'name': 'mapping_decision_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 4, 'name': 'input_role', 'type': 'VARCHAR(20)', 'notnull': 1, 'dflt_value': None, 'pk': 0}]
PRAGMA foreign_key_list: [{'id': 0, 'seq': 0, 'table': 'mapping_decisions', 'from': 'mapping_decision_id', 'to': 'mapping_decision_id', 'on_update': 'NO ACTION', 'on_delete': 'NO ACTION', 'match': 'NONE'}, {'id': 1, 'seq': 0, 'table': 'raw_financial_facts', 'from': 'raw_fact_id', 'to': 'raw_fact_id', 'on_update': 'NO ACTION', 'on_delete': 'NO ACTION', 'match': 'NONE'}, {'id': 2, 'seq': 0, 'table': 'normalized_financial_facts', 'from': 'normalized_fact_id', 'to': 'fact_id', 'on_update': 'NO ACTION', 'on_delete': 'NO ACTION', 'match': 'NONE'}]
PRAGMA index_list: [{'seq': 0, 'name': 'sqlite_autoindex_normalized_financial_fact_inputs_1', 'unique': 1, 'origin': 'u', 'partial': 0}]

[TABLE normalized_financial_facts] row_count=0
PRAGMA table_info: [{'cid': 0, 'name': 'fact_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 1}, {'cid': 1, 'name': 'company_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 2, 'name': 'period_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 3, 'name': 'metric_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 4, 'name': 'raw_fact_id', 'type': 'INTEGER', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 5, 'name': 'mapping_decision_id', 'type': 'INTEGER', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 6, 'name': 'value_irr', 'type': 'NUMERIC(30, 4)', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 7, 'name': 'source_report_version_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 8, 'name': 'normalization_rule_id', 'type': 'INTEGER', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 9, 'name': 'quality_status', 'type': 'VARCHAR(20)', 'notnull': 1, 'dflt_value': None, 'pk': 0}]
PRAGMA foreign_key_list: [{'id': 0, 'seq': 0, 'table': 'report_versions', 'from': 'source_report_version_id', 'to': 'report_version_id', 'on_update': 'NO ACTION', 'on_delete': 'NO ACTION', 'match': 'NONE'}, {'id': 1, 'seq': 0, 'table': 'mapping_decisions', 'from': 'mapping_decision_id', 'to': 'mapping_decision_id', 'on_update': 'NO ACTION', 'on_delete': 'NO ACTION', 'match': 'NONE'}, {'id': 2, 'seq': 0, 'table': 'raw_financial_facts', 'from': 'raw_fact_id', 'to': 'raw_fact_id', 'on_update': 'NO ACTION', 'on_delete': 'NO ACTION', 'match': 'NONE'}, {'id': 3, 'seq': 0, 'table': 'financial_metrics', 'from': 'metric_id', 'to': 'metric_id', 'on_update': 'NO ACTION', 'on_delete': 'NO ACTION', 'match': 'NONE'}, {'id': 4, 'seq': 0, 'table': 'financial_periods', 'from': 'period_id', 'to': 'period_id', 'on_update': 'NO ACTION', 'on_delete': 'NO ACTION', 'match': 'NONE'}, {'id': 5, 'seq': 0, 'table': 'companies', 'from': 'company_id', 'to': 'company_id', 'on_update': 'NO ACTION', 'on_delete': 'NO ACTION', 'match': 'NONE'}]
PRAGMA index_list: [{'seq': 0, 'name': 'sqlite_autoindex_normalized_financial_facts_1', 'unique': 1, 'origin': 'u', 'partial': 0}]

[TABLE raw_financial_facts] row_count=505
PRAGMA table_info: [{'cid': 0, 'name': 'raw_fact_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 1}, {'cid': 1, 'name': 'company_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 2, 'name': 'report_version_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 3, 'name': 'period_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 4, 'name': 'raw_item_name', 'type': 'VARCHAR(300)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 5, 'name': 'raw_item_code', 'type': 'VARCHAR(100)', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 6, 'name': 'value', 'type': 'NUMERIC(30, 4)', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 7, 'name': 'unit', 'type': 'VARCHAR(50)', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 8, 'name': 'currency', 'type': 'VARCHAR(20)', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 9, 'name': 'source_section', 'type': 'VARCHAR(150)', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 10, 'name': 'source_row', 'type': 'INTEGER', 'notnull': 0, 'dflt_value': None, 'pk': 0}, {'cid': 11, 'name': 'source_column', 'type': 'VARCHAR(100)', 'notnull': 0, 'dflt_value': None, 'pk': 0}]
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

[TABLE schema_migrations] row_count=8
PRAGMA table_info: [{'cid': 0, 'name': 'version', 'type': 'INTEGER', 'notnull': 0, 'dflt_value': None, 'pk': 1}, {'cid': 1, 'name': 'name', 'type': 'VARCHAR(200)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 2, 'name': 'applied_at', 'type': 'DATETIME', 'notnull': 1, 'dflt_value': None, 'pk': 0}]
PRAGMA foreign_key_list: []
PRAGMA index_list: []

[TABLE share_count_history] row_count=0
PRAGMA table_info: [{'cid': 0, 'name': 'share_history_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 1}, {'cid': 1, 'name': 'company_id', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 2, 'name': 'effective_date', 'type': 'DATE', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 3, 'name': 'shares_outstanding', 'type': 'INTEGER', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 4, 'name': 'capital', 'type': 'NUMERIC(24, 2)', 'notnull': 1, 'dflt_value': None, 'pk': 0}, {'cid': 5, 'name': 'source', 'type': 'VARCHAR(100)', 'notnull': 0, 'dflt_value': None, 'pk': 0}]
PRAGMA foreign_key_list: [{'id': 0, 'seq': 0, 'table': 'companies', 'from': 'company_id', 'to': 'company_id', 'on_update': 'NO ACTION', 'on_delete': 'NO ACTION', 'match': 'NONE'}]
PRAGMA index_list: [{'seq': 0, 'name': 'sqlite_autoindex_share_count_history_1', 'unique': 1, 'origin': 'u', 'partial': 0}]

=== FOCUSED MIGRATION 9 / COMPATIBILITY DIAGNOSTICS ===
migration_9_ledger_entry: []
raw_financial_facts.source_sheet: ABSENT
raw_financial_facts.source_column_header: ABSENT
reports.report_type_counts: [{'report_type': 'CODAL_XLSX_TEMP_TEST', 'row_count': 2}]
forecast_versions: row_count=ABSENT
forecast_input_refs: row_count=ABSENT
canonical_and_share_history_tables:
  canonical_approvals: absent
  canonical_identity_bindings: absent
  canonical_company_fiscal_calendars: absent
  canonical_ingestion_audits: absent
  canonical_reports: absent
  canonical_report_versions: absent
  canonical_financial_periods: absent
  canonical_dimension_sets: absent
  canonical_dimension_members: absent
  canonical_financial_facts: absent
  canonical_fact_provenance: absent
  financial_facts: absent
  canonical_share_observations: absent
  company_software_lifecycle: absent
  share_count_history: present; row_count=0
  corporate_actions: present; row_count=0
migration_10_11_named_indexes_and_triggers: []

=== FOREIGN KEY CHECK ===
violations: []

=== INTEGRITY CHECK ===
result: ['ok']
## DB-MIG-002A follow-up — schema comparison utility

طبق تأیید مالک، نسخهٔ پشتیبان پیش از پاک‌سازی بررسی و با هدف فعلی مقایسه شده است. تصمیم ثبت‌شده این است که `source_sheet` و `source_column_header` به پایگاه فعلی بازنگردند و پشتیبان بدون تغییر حفظ شود.

ابزار `src/scripts/compare_database_schema_v1_v8.py` به workspace افزوده شد. مسیر دیتابیس را از مقدار literal در `src/core/database.py` می‌خواند و نسبت به CWD resolve می‌کند؛ هدف را با SQLite `mode=ro` باز می‌کند و `PRAGMA query_only=ON` را تأیید می‌کند. در حافظه، runner bootstrap خالی را بازسازی می‌کند، سپس فقط migrationهای 1 تا 8 را به ترتیب اعمال و ledger حافظه‌ای را جلو می‌برد. برای هدف هیچ MigrationRunner، upgrade، write، backup یا فایل موقتی اجرا نمی‌شود. مقایسه شامل جدول‌ها، ستون‌ها و ویژگی‌هایشان، FKها، indexها با یکتایی/partial، triggerها و viewها است. نام‌های داخلی `sqlite_autoindex_*` فقط پس از مقایسهٔ معنای index نادیده گرفته می‌شوند. هر اختلاف DDL خام به‌صورت مورد بازبینی گزارش می‌شود تا تطابق قطعی اعلام نشود. خروجی شامل اطلاعات مالی یا رکورد شرکت‌ها نیست.

مالک باید فرمان زیر را از همان CWD اجرای برنامه اجرا و خروجی کامل را برگرداند:

```powershell
.\.venv\Scripts\python.exe src/scripts/compare_database_schema_v1_v8.py
```

مقایسه هنوز اجرا نشده و نتیجه‌ای تأیید نشده است. فایل inventory قبلی در workspace موجود است. طبق ترجیح مالک، هیچ عملیات Git انجام نشد؛ ثبت فایل‌ها در Git بر عهدهٔ مالک است. DB-MIG-001 و DB-MIG-002 همچنان DONE نیستند.


(analyzer) PS D:\Winprojects\analyzer> .\.venv\Scripts\python.exe src/scripts/compare_database_schema_v1_v8.py
working_directory: D:\winprojects\analyzer
historical_schema_commit: 5c0608e5e06dd6934c4fdb2196160ccfc39faa87
configured_sqlite_url: sqlite:///./tehran_stock.db
target_absolute_path: D:\winprojects\analyzer\tehran_stock.db
target_query_only: 1
target_sqlite_version: 3.45.3
expected_sqlite_version: 3.45.3

=== SCHEMA COMPARISON (schema only; no row values read) ===
status: MATCH
Compared tables, columns, nullability, PKs, FKs, indexes, triggers, and views.

گزارش اجرای PROMPT:

- baseline مستقل schema نسخه‌های ۱ تا ۸ از commit `5c0608e5e06dd6934c4fdb2196160ccfc39faa87` ساخته شد. منبع آن migration runner، تنظیمات پایگاه داده و ۱۰ فایل مدل تاریخی همان commit بود. migrationهای ۹ تا ۱۱ در baseline نیستند.
- comparator از baseline منجمد استفاده می‌کند و برای ساخت schema مورد انتظار، مدل‌ها یا migration runner فعلی را وارد نمی‌کند. دیتابیس هدف فقط با `mode=ro` و `PRAGMA query_only=ON` خوانده می‌شود و فقط ساختار آن بررسی می‌شود.
- خطای اجرای مستقیم که فرستادی (`No module named 'src'`) رفع شد: ریشهٔ پروژه پیش از import مرجع به مسیر Python اضافه می‌شود.
- ساختار منجمدشده در حافظه بازسازی شد: ۲۱ دستور DDL و ۲۱ شیء schema. نحو فایل‌های Python هم بررسی شد.
- مقایسه با دیتابیس واقعی اجرا نشده؛ بنابراین نتیجهٔ تطبیق schema هنوز مشخص نیست. دستور اجرا:

```powershell
.\.venv\Scripts\python.exe src/scripts/compare_database_schema_v1_v8.py
```

فایل‌های تغییر‌یافته:

- [مقایسه‌گر](D:/winprojects/analyzer/src/scripts/compare_database_schema_v1_v8.py)
- [مرجع schema تاریخی](D:/winprojects/analyzer/src/migrations/historical_v1_v8_schema.py)
- [گزارش ثبت‌شده](D:/winprojects/analyzer/database/reports/DB_AUD_019_HISTORICAL_V1_V8_SCHEMA_BASELINE.md)

در `.gitignore` مانعی برای این فایل‌ها دیده نشد. هیچ عملیات تغییردهنده‌ای روی Git انجام نشد.