**********************
Windows PowerShell transcript start
Start time: 20261221175600
Username: DESKTOP-QGC44BJ\Papa
RunAs User: DESKTOP-QGC44BJ\Papa
Configuration Name: 
Machine: DESKTOP-QGC44BJ (Microsoft Windows NT 10.0.19045.0)
Host Application: C:\Windows\System32\WindowsPowerShell\v1.0\powershell.exe
Process ID: 20612
PSVersion: 5.1.19041.6456
PSEdition: Desktop
PSCompatibleVersions: 1.0, 2.0, 3.0, 4.0, 5.0, 5.1.19041.6456
BuildVersion: 10.0.19041.6456
CLRVersion: 4.0.30319.42000
WSManStackVersion: 3.0
PSRemotingProtocolVersion: 2.3
SerializationVersion: 1.1.0.1
**********************
Transcript started, output file is D:\Winprojects\analyzer\temp.md
PS D:\winprojects\analyzer>
(analyzer) Get-Content .\src\models\market.py -Raw
from sqlalchemy import Column, Integer, Date, Numeric, ForeignKey, UniqueConstraint, String, CheckConstraint, Index, text, DateTime
from src.core.database import Base


class MarketDaily(Base):
    __tablename__ = "market_daily"

    market_data_id = Column(Integer, primary_key=True, autoincrement=True)
    company_id = Column(Integer, ForeignKey("companies.company_id"), nullable=False)
    trade_date = Column(Date, nullable=True)  # retained for backward compatibility; may be null for Jalali-sourced rows
    # Jalali components (source calendar). Month is independent of year for cross-year same-month analysis.
    jalali_year = Column(Integer, nullable=True)
    jalali_month = Column(Integer, nullable=True)  # 1..12
    jalali_day = Column(Integer, nullable=True)
    open_price = Column(Numeric(precision=18, scale=2), nullable=True)
    high_price = Column(Numeric(precision=18, scale=2), nullable=True)
    low_price = Column(Numeric(precision=18, scale=2), nullable=True)
    close_price = Column(Numeric(precision=18, scale=2), nullable=True)
    adjusted_close = Column(Numeric(precision=18, scale=2), nullable=True)
    volume = Column(Integer, nullable=True)
    value = Column(Numeric(precision=24, scale=2), nullable=True)
    trade_count = Column(Integer, nullable=True)
    source_jalali_date = Column(String(20), nullable=True)
    source_ticker = Column(String(100), nullable=True)
    source_name = Column(String(200), nullable=True)
    source = Column(String(100), nullable=True)

    __table_args__ = (
        UniqueConstraint("company_id", "trade_date", name="uq_company_trade_date"),
        CheckConstraint(
            "jalali_month IS NULL OR (jalali_month >= 1 AND jalali_month <= 12)",
            name="chk_jalali_month",
        ),
        CheckConstraint(
            "jalali_day IS NULL OR (jalali_day >= 1 AND jalali_day <= 31)",
            name="chk_jalali_day",
        ),
        CheckConstraint(
            "(jalali_year IS NULL AND jalali_month IS NULL AND jalali_day IS NULL) OR "
            "(jalali_year IS NOT NULL AND jalali_month IS NOT NULL AND jalali_day IS NOT NULL)",
            name="chk_market_jalali_identity_complete",
        ),
        Index("uq_market_daily_jalali_identity", "company_id", "jalali_year", "jalali_month", "jalali_day",
              unique=True,
              sqlite_where=text("jalali_year IS NOT NULL AND jalali_month IS NOT NULL AND jalali_day IS NOT NULL")),
    )


class MarketDailyCorrection(Base):
    """Append-only audit record authorizing one exact MarketDaily payload correction."""

    __tablename__ = "market_daily_corrections"

    correction_id = Column(Integer, primary_key=True, autoincrement=True)
    market_data_id = Column(
        Integer, ForeignKey("market_daily.market_data_id", ondelete="RESTRICT"),
        nullable=False, index=True,
    )
    prior_payload_json = Column(String, nullable=False)
    corrected_payload_json = Column(String, nullable=False)
    reason = Column(String(500), nullable=False)
    authorized_actor = Column(String(120), nullable=False)
    recorded_at = Column(DateTime, nullable=False, server_default=text("CURRENT_TIMESTAMP"))

    __table_args__ = (
        CheckConstraint("length(trim(reason)) > 0 AND length(reason) <= 500",
                        name="chk_market_correction_reason"),
        CheckConstraint("length(trim(authorized_actor)) > 0 AND length(authorized_actor) <= 120",
                        name="chk_market_correction_actor"),
        CheckConstraint("prior_payload_json != corrected_payload_json",
                        name="chk_market_correction_changes_payload"),
        UniqueConstraint("market_data_id", "prior_payload_json",
                         name="uq_market_correction_prior_payload"),
    )
PS D:\winprojects\analyzer>
(analyzer) Get-Content .\src\models\fx.py -Raw
from sqlalchemy import Column, Integer, String, Date, Numeric, UniqueConstraint, CheckConstraint, Index, text
from src.core.database import Base


class FXRate(Base):
    __tablename__ = "fx_rates"

    fx_rate_id = Column(Integer, primary_key=True, autoincrement=True)
    # Gregorian Date retained for backward compatibility; NULL for Jalali-sourced rows (same policy as market_daily.trade_date).
    rate_date = Column(Date, nullable=True)
    # Jalali components from source string only â€” no Jalaliâ†’Gregorian conversion (same as CHANGE-005 / market_daily).
    jalali_year = Column(Integer, nullable=True)
    jalali_month = Column(Integer, nullable=True)  # 1..12
    jalali_day = Column(Integer, nullable=True)
    currency_from = Column(String(10), nullable=False, default="USD")
    currency_to = Column(String(10), nullable=False, default="IRR")
    rate = Column(Numeric(precision=18, scale=4), nullable=False)
    rate_type = Column(String(30), nullable=False)
    source = Column(String(100), nullable=True)

    __table_args__ = (
        UniqueConstraint("rate_date", "currency_from", "currency_to", "rate_type", name="uq_fx_rate"),
        CheckConstraint(
            "rate_type IN ('FREE_MARKET','EXCHANGE_CENTER','OPERATIONAL','OFFICIAL','ESTIMATED','MANUAL_OPERATOR')",
            name="chk_fx_rate_type",
        ),
        CheckConstraint(
            "jalali_month IS NULL OR (jalali_month >= 1 AND jalali_month <= 12)",
            name="chk_fx_jalali_month",
        ),
        CheckConstraint(
            "jalali_day IS NULL OR (jalali_day >= 1 AND jalali_day <= 31)",
            name="chk_fx_jalali_day",
        ),
        CheckConstraint(
            "(jalali_year IS NULL AND jalali_month IS NULL AND jalali_day IS NULL) OR "
            "(jalali_year IS NOT NULL AND jalali_month IS NOT NULL AND jalali_day IS NOT NULL)",
            name="chk_fx_jalali_identity_complete",
        ),
        Index("uq_fx_jalali_identity", "jalali_year", "jalali_month", "jalali_day",
              "currency_from", "currency_to", "rate_type", unique=True,
              sqlite_where=text("jalali_year IS NOT NULL AND jalali_month IS NOT NULL AND jalali_day IS NOT NULL")),
    )


class FXConversionRule(Base):
    __tablename__ = "fx_conversion_rules"

    rule_id = Column(Integer, primary_key=True, autoincrement=True)
    metric_type = Column(String(30), nullable=False)
    conversion_method = Column(String(50), nullable=False)
    rate_type = Column(String(30), nullable=False)
    description = Column(String(300), nullable=True)

    __table_args__ = (
        CheckConstraint(
            "metric_type IN ('FLOW','STOCK','MARKET_VALUE')",
            name="chk_fx_metric_type",
        ),
        CheckConstraint(
            "rate_type IN ('FREE_MARKET','EXCHANGE_CENTER','OPERATIONAL','OFFICIAL','ESTIMATED','MANUAL_OPERATOR')",
            name="chk_fx_rule_rate_type",
        ),
    )
PS D:\winprojects\analyzer>
(analyzer) Select-String -Path .\src\**\*.py -Pattern "market_daily|fx_rates|CREATE TABLE|CheckConstraint|ForeignKey|INSERT INTO|UPDATE" -Context 2,3

  src\evaluation\pipeline.py:286:    quarantined: Counter = Counter()
  src\evaluation\pipeline.py:287:    for series in aggregates.values():
> src\evaluation\pipeline.py:288:        quarantined.update(series.quarantined)
  src\evaluation\pipeline.py:289:
  src\evaluation\pipeline.py:290:    # Stage 6 Prompt 36 + Prompt 38 + Prompt 39: evaluation_cutoff is the
  src\evaluation\pipeline.py:291:    # single validated cutoff from the fail-closed guard above (records +
  src\forecast\adapter.py:92:    flags = set()
  src\forecast\adapter.py:93:    if result.historical is not None:
> src\forecast\adapter.py:94:        flags.update(
  src\forecast\adapter.py:95:            comparison.flag
  src\forecast\adapter.py:96:            for comparison in result.historical.same_period_detail
  src\forecast\adapter.py:97:            if comparison.flag
  src\forecast\engine.py:89:    def _merge_parameters(context: Dict[str, Any]) -> Dict[str, Any]:
  src\forecast\engine.py:90:        params = dict(DEFAULT_MODEL_PARAMETERS)
> src\forecast\engine.py:91:        params.update(context.get("model_parameters") or {})
  src\forecast\engine.py:92:        return params
  src\forecast\engine.py:93:
  src\forecast\engine.py:94:    @staticmethod
  src\forecast\engine.py:1292:
  src\forecast\engine.py:1293:                scenario_context = dict(context)
> src\forecast\engine.py:1294:                scenario_context.update({
  src\forecast\engine.py:1295:                    "__trend_adjustment_reason": trend_reason,
  src\forecast\engine.py:1296:                    "__low_base_evidence": low_base_evidence,
  src\forecast\engine.py:1297:                    "__growth_rate_basis": growth_basis,
  src\forecast\service.py:487:    # inputs are not yet a complete specialized Stage 5 contract.
  src\forecast\service.py:488:    financial_context["__canonical_mode"] = canonical_mode
> src\forecast\service.py:489:    financial_context.update(_to_context(facts, canonical_mode=canonical_mode))
  src\forecast\service.py:490:    if canonical_mode and facts.get("REVENUE") is None:
  src\forecast\service.py:491:        # Stage 4 may offer a recent run-rate derived outside this canonical
  src\forecast\service.py:492:        # read. Preserve the canonical missing value instead of filling it.
  src\forecast\service.py:495:    # them, so a caller's explicit declaration still wins and the derivation
  src\forecast\service.py:496:    # only ever fills a gap Stage 1 can itself close.
> src\forecast\service.py:497:    financial_context.update(derived)
  src\forecast\service.py:498:    # Methodology v1 dispersion reads the Stage 1 series by default; a caller
  src\forecast\service.py:499:    # series declared through ``extra_facts`` still wins, like every override.
> src\forecast\service.py:500:    financial_context.update(dispersion)
  src\forecast\service.py:501:    if extra_facts:
> src\forecast\service.py:502:        financial_context.update(extra_facts)
  src\forecast\service.py:503:    if model_parameters:
  src\forecast\service.py:504:        financial_context["model_parameters"] = model_parameters
  src\forecast\service.py:505:    if share_count is not None:
  src\ingestion\canonical_writer.py:377:    with session_factory() as session:
  src\ingestion\canonical_writer.py:378:        run = IngestionRun(source="EXCEL", status="STARTED", records_found=0,
> src\ingestion\canonical_writer.py:379:                           records_inserted=0, records_updated=0,
records_failed=0)
  src\ingestion\canonical_writer.py:380:        session.add(run)
  src\ingestion\canonical_writer.py:381:        session.commit()
  src\ingestion\canonical_writer.py:382:        ingestion_id = run.ingestion_id
  src\ingestion\canonical_writer.py:831:        with session.begin():
  src\ingestion\canonical_writer.py:832:            run = IngestionRun(source="EXCEL", status="STARTED",
records_found=records_found,
> src\ingestion\canonical_writer.py:833:                               records_inserted=0, records_updated=0,
records_failed=0)
  src\ingestion\canonical_writer.py:834:            session.add(run)
  src\ingestion\canonical_writer.py:835:            session.flush()
  src\ingestion\canonical_writer.py:836:            return run.ingestion_id
  src\ingestion\canonical_writer.py:853:    run.finished_at = _utc_now_naive()
  src\ingestion\canonical_writer.py:854:    run.records_inserted = inserted
> src\ingestion\canonical_writer.py:855:    run.records_updated = 0
  src\ingestion\canonical_writer.py:856:    run.records_failed = 0
  src\ingestion\canonical_writer.py:857:    run.records_found = max(run.records_found or 0, inserted + duplicates)
  src\ingestion\canonical_writer.py:858:    detail = session.get(CanonicalIngestionAudit, ingestion_id)
  src\ingestion\service.py:12:  - DTOs (RawLineInput, FxRateInput, result types)
  src\ingestion\service.py:13:  - CODAL raw persistence (ingest_codal_report)
> src\ingestion\service.py:14:  - FX rate persistence from DTOs (ingest_fx_rates)
  src\ingestion\service.py:15:  - Thin facades that delegate format parsing to domain adapters
  src\ingestion\service.py:16:"""
  src\ingestion\service.py:17:
  src\ingestion\service.py:79:    records_found: int
  src\ingestion\service.py:80:    records_inserted: int
> src\ingestion\service.py:81:    records_updated: int
  src\ingestion\service.py:82:    records_failed: int
  src\ingestion\service.py:83:    status: str
  src\ingestion\service.py:84:    records_duplicated: int = 0
  src\ingestion\service.py:91:
  src\ingestion\service.py:92:    CHANGE-001: free-market and operational FX are never silently substituted.
> src\ingestion\service.py:93:    Date policy (same as market_daily / CHANGE-005 / CHANGE-006):
  src\ingestion\service.py:94:    - Prefer jalali_year/month/day from source Jalali string (no calendar conversion).
  src\ingestion\service.py:95:    - rate_date (Gregorian) is optional and left NULL for Jalali-sourced rows.
  src\ingestion\service.py:96:    - Identity for Jalali rows: (jalali_year, jalali_month, jalali_day, currency_from,
currency_to, rate_type).
  src\ingestion\service.py:114:    records_found: int
  src\ingestion\service.py:115:    records_inserted: int
> src\ingestion\service.py:116:    records_updated: int
  src\ingestion\service.py:117:    records_failed: int
  src\ingestion\service.py:118:    status: str
  src\ingestion\service.py:119:    records_duplicated: int = 0
  src\ingestion\service.py:207:                run.status = "COMPLETED"
  src\ingestion\service.py:208:                run.records_inserted = 0
> src\ingestion\service.py:209:                run.records_updated = existing_count
  src\ingestion\service.py:210:                run.finished_at = datetime.now(timezone.utc).replace(tzinfo=None)
  src\ingestion\service.py:211:                session.commit()
  src\ingestion\service.py:212:                return ReportIngestionResult(
  src\ingestion\service.py:300:        records_found=result.records_found,
  src\ingestion\service.py:301:        records_inserted=result.records_inserted,
> src\ingestion\service.py:302:        records_updated=result.records_updated,
  src\ingestion\service.py:303:        records_failed=result.records_failed,
  src\ingestion\service.py:304:        status=result.status,
  src\ingestion\service.py:305:        records_duplicated=result.records_duplicated,
  src\ingestion\service.py:308:
  src\ingestion\service.py:309:
> src\ingestion\service.py:310:def ingest_fx_rates(
  src\ingestion\service.py:311:    session: Session,
  src\ingestion\service.py:312:    rates: Sequence[FxRateInput],
  src\ingestion\service.py:313:    *,
  src\ingestion\service.py:447:    source_label: Optional[str] = None,
  src\ingestion\service.py:448:) -> FxIngestionResult:
> src\ingestion\service.py:449:    """Facade: XLSX parsing in fx.adapter; persistence via ingest_fx_rates."""
  src\ingestion\service.py:450:    from src.ingestion.fx.adapter import parse_fx_xlsx
  src\ingestion\service.py:451:
  src\ingestion\service.py:452:    label = source_label or f"XLSX_{rate_type}"
  src\ingestion\service.py:458:        parsed = parse_fx_xlsx(path, rate_type=rate_type, source_label=label)
  src\ingestion\service.py:459:    except Exception:
> src\ingestion\service.py:460:        return ingest_fx_rates(session, [], source_label=label,
  src\ingestion\service.py:461:                               _prevalidation_errors=("FX_WORKBOOK_READ_FAILED",),
_records_found=0)
  src\ingestion\service.py:462:    identical_duplicates = sum("identical duplicate" in e for e in parsed["errors"])
  src\ingestion\service.py:463:    hard_errors = tuple(e for e in parsed["errors"] if "identical duplicate" not in e)
> src\ingestion\service.py:464:    return ingest_fx_rates(session, parsed["inputs"], source_label=label,
  src\ingestion\service.py:465:                           _prevalidation_errors=hard_errors,
  src\ingestion\service.py:466:                           _records_found=parsed["records_found"],
  src\ingestion\service.py:467:                           _parser_duplicate_count=identical_duplicates)
  src\ingestion\__init__.py:22:    ingest_codal_report,
  src\ingestion\__init__.py:23:    ingest_ohlc_csv,
> src\ingestion\__init__.py:24:    ingest_fx_rates,
  src\ingestion\__init__.py:25:    ingest_fx_xlsx,
  src\ingestion\__init__.py:26:)
  src\ingestion\__init__.py:27:
  src\ingestion\__init__.py:38:    "ingest_ohlc_csv",
  src\ingestion\__init__.py:39:    "ingest_ohlc_csv_for_profile",
> src\ingestion\__init__.py:40:    "ingest_fx_rates",
  src\ingestion\__init__.py:41:    "ingest_fx_xlsx_for_profile",
  src\ingestion\__init__.py:42:    "ingest_fx_xlsx",
  src\ingestion\__init__.py:43:]
  src\migrations\historical_v1_v8_schema.py:3:HISTORICAL_FILES = ('src/migrations/runner.py', 'src/core/database.py',
'src/models/audit.py', 'src/models/entity.py', 'src/models/forecast.py', 'src/models/fx.py', 'src/models/market.py',
'src/models/normalized.py', 'src/models/normalized_provenance.py', 'src/models/period.py', 'src/models/report.py',
'src/models/share_action.py')
  src\migrations\historical_v1_v8_schema.py:4:SCHEMA_DDL = (
> src\migrations\historical_v1_v8_schema.py:5:    'CREATE TABLE companies (\n\tcompany_id INTEGER NOT NULL,
\n\tnational_id VARCHAR(20), \n\tticker VARCHAR(50) NOT NULL, \n\tcompany_name VARCHAR(200) NOT NULL, \n\tindustry_id
INTEGER NOT NULL, \n\tcodal_symbol VARCHAR(50), \n\tfiscal_year_end VARCHAR(10), \n\tstatus VARCHAR(30) NOT NULL,
\n\tis_active BOOLEAN NOT NULL, \n\tcreated_at DATETIME, \n\tPRIMARY KEY (company_id), \n\tUNIQUE (national_id),
\n\tFOREIGN KEY(industry_id) REFERENCES industries (industry_id)\n)',
> src\migrations\historical_v1_v8_schema.py:6:    'CREATE TABLE corporate_actions (\n\taction_id INTEGER NOT NULL,
\n\tcompany_id INTEGER NOT NULL, \n\tannouncement_date DATE, \n\teffective_date DATE NOT NULL, \n\taction_type
VARCHAR(50) NOT NULL, \n\told_share_count INTEGER, \n\tnew_share_count INTEGER, \n\tratio NUMERIC(18, 8), \n\tsource
VARCHAR(100), \n\tPRIMARY KEY (action_id), \n\tCONSTRAINT uq_company_action_date_type UNIQUE (company_id,
effective_date, action_type), \n\tFOREIGN KEY(company_id) REFERENCES companies (company_id)\n)',
> src\migrations\historical_v1_v8_schema.py:7:    'CREATE TABLE derived_financial_fact_inputs (\n\tinput_id INTEGER
NOT NULL, \n\tderived_fact_id INTEGER NOT NULL, \n\tnormalized_fact_id INTEGER, \n\tderived_input_fact_id INTEGER,
\n\tinput_role VARCHAR(100) NOT NULL, \n\tPRIMARY KEY (input_id), \n\tCONSTRAINT chk_derived_input_source CHECK
((normalized_fact_id IS NOT NULL AND derived_input_fact_id IS NULL) OR (normalized_fact_id IS NULL AND
derived_input_fact_id IS NOT NULL)), \n\tCONSTRAINT uq_derived_fact_input UNIQUE (derived_fact_id, normalized_fact_id,
derived_input_fact_id, input_role), \n\tFOREIGN KEY(derived_fact_id) REFERENCES derived_financial_facts
(derived_fact_id), \n\tFOREIGN KEY(normalized_fact_id) REFERENCES normalized_financial_facts (fact_id), \n\tFOREIGN
KEY(derived_input_fact_id) REFERENCES derived_financial_facts (derived_fact_id)\n)',
> src\migrations\historical_v1_v8_schema.py:8:    "CREATE TABLE derived_financial_facts (\n\tderived_fact_id INTEGER
NOT NULL, \n\tcompany_id INTEGER NOT NULL, \n\tperiod_id INTEGER NOT NULL, \n\tmetric_id INTEGER NOT NULL,
\n\tvalue_irr NUMERIC(30, 4), \n\tformula_code VARCHAR(100) NOT NULL, \n\tformula_version VARCHAR(30) NOT NULL,
\n\tsource_report_version_id INTEGER NOT NULL, \n\tquality_status VARCHAR(20) NOT NULL, \n\tdata_cutoff_datetime
DATETIME NOT NULL, \n\tcalculated_at DATETIME NOT NULL, \n\tPRIMARY KEY (derived_fact_id), \n\tCONSTRAINT
uq_derived_financial_fact UNIQUE (company_id, period_id, metric_id, formula_code, formula_version,
source_report_version_id), \n\tCONSTRAINT chk_derived_quality_status CHECK (quality_status IN
('VALID','MISSING','ESTIMATED','SUSPICIOUS')), \n\tFOREIGN KEY(company_id) REFERENCES companies (company_id),
\n\tFOREIGN KEY(period_id) REFERENCES financial_periods (period_id), \n\tFOREIGN KEY(metric_id) REFERENCES
financial_metrics (metric_id), \n\tFOREIGN KEY(source_report_version_id) REFERENCES report_versions
(report_version_id)\n)",
> src\migrations\historical_v1_v8_schema.py:9:    "CREATE TABLE financial_metrics (\n\tmetric_id INTEGER NOT NULL,
\n\tmetric_code VARCHAR(100) NOT NULL, \n\tmetric_name VARCHAR(200) NOT NULL, \n\tcategory VARCHAR(50) NOT NULL,
\n\tindustry_id INTEGER, \n\tstatement_type VARCHAR(30), \n\tparent_metric_id INTEGER, \n\tvalue_type VARCHAR(30) NOT
NULL, \n\tflow_or_stock VARCHAR(10) NOT NULL, \n\tsign_convention VARCHAR(20) NOT NULL, \n\tis_derived BOOLEAN NOT
NULL, \n\tPRIMARY KEY (metric_id), \n\tCONSTRAINT chk_metric_flow_stock CHECK (flow_or_stock IN ('FLOW','STOCK')),
\n\tCONSTRAINT chk_metric_statement_type CHECK (statement_type IS NULL OR statement_type IN
('INCOME','BALANCE_SHEET','CASH_FLOW','EQUITY','GENERAL')), \n\tCONSTRAINT chk_metric_sign_convention CHECK
(sign_convention IN ('NATURAL','EXPENSE_POSITIVE','EXPENSE_NEGATIVE')), \n\tUNIQUE (metric_code), \n\tFOREIGN
KEY(industry_id) REFERENCES industries (industry_id) ON DELETE SET NULL, \n\tFOREIGN KEY(parent_metric_id) REFERENCES
financial_metrics (metric_id) ON DELETE SET NULL\n)",
> src\migrations\historical_v1_v8_schema.py:10:    "CREATE TABLE financial_periods (\n\tperiod_id INTEGER NOT NULL,
\n\tcompany_id INTEGER NOT NULL, \n\tperiod_type VARCHAR(20) NOT NULL, \n\tstart_date DATE NOT NULL, \n\tend_date DATE
NOT NULL, \n\tfiscal_year INTEGER NOT NULL, \n\tfiscal_quarter INTEGER, \n\tmonths_length INTEGER NOT NULL, \n\tis_ytd
BOOLEAN NOT NULL, \n\tPRIMARY KEY (period_id), \n\tCONSTRAINT chk_period_dates CHECK (end_date >= start_date),
\n\tCONSTRAINT chk_period_type CHECK (period_type IN ('MONTH','QUARTER','SEMI_ANNUAL','NINE_MONTH','ANNUAL','TTM')),
\n\tCONSTRAINT uq_company_period UNIQUE (company_id, fiscal_year, period_type, end_date), \n\tFOREIGN KEY(company_id)
REFERENCES companies (company_id)\n)",
> src\migrations\historical_v1_v8_schema.py:11:    "CREATE TABLE fx_conversion_rules (\n\trule_id INTEGER NOT NULL,
\n\tmetric_type VARCHAR(30) NOT NULL, \n\tconversion_method VARCHAR(50) NOT NULL, \n\trate_type VARCHAR(30) NOT NULL,
\n\tdescription VARCHAR(300), \n\tPRIMARY KEY (rule_id), \n\tCONSTRAINT chk_fx_metric_type CHECK (metric_type IN
('FLOW','STOCK','MARKET_VALUE')), \n\tCONSTRAINT chk_fx_rule_rate_type CHECK (rate_type IN
('FREE_MARKET','OPERATIONAL','OFFICIAL','ESTIMATED','MANUAL_OPERATOR'))\n)",
> src\migrations\historical_v1_v8_schema.py:12:    "CREATE TABLE fx_rates (\n\tfx_rate_id INTEGER NOT NULL,
\n\trate_date DATE, \n\tjalali_year INTEGER, \n\tjalali_month INTEGER, \n\tjalali_day INTEGER, \n\tcurrency_from
VARCHAR(10) NOT NULL, \n\tcurrency_to VARCHAR(10) NOT NULL, \n\trate NUMERIC(18, 4) NOT NULL, \n\trate_type
VARCHAR(30) NOT NULL, \n\tsource VARCHAR(100), \n\tPRIMARY KEY (fx_rate_id), \n\tCONSTRAINT uq_fx_rate UNIQUE
(rate_date, currency_from, currency_to, rate_type), \n\tCONSTRAINT chk_fx_rate_type CHECK (rate_type IN
('FREE_MARKET','OPERATIONAL','OFFICIAL','ESTIMATED','MANUAL_OPERATOR')), \n\tCONSTRAINT chk_fx_jalali_month CHECK
(jalali_month IS NULL OR (jalali_month >= 1 AND jalali_month <= 12)), \n\tCONSTRAINT chk_fx_jalali_day CHECK
(jalali_day IS NULL OR (jalali_day >= 1 AND jalali_day <= 31))\n)",
> src\migrations\historical_v1_v8_schema.py:13:    'CREATE TABLE industries (\n\tindustry_id INTEGER NOT NULL,
\n\tindustry_code VARCHAR(50) NOT NULL, \n\tindustry_name VARCHAR(150) NOT NULL, \n\tparent_industry_id INTEGER,
\n\tPRIMARY KEY (industry_id), \n\tUNIQUE (industry_code), \n\tFOREIGN KEY(parent_industry_id) REFERENCES industries
(industry_id) ON DELETE SET NULL\n)',
> src\migrations\historical_v1_v8_schema.py:14:    'CREATE TABLE ingestion_runs (\n\tingestion_id INTEGER NOT NULL,
\n\tsource VARCHAR(50) NOT NULL, \n\tstarted_at DATETIME NOT NULL, \n\tfinished_at DATETIME, \n\tstatus VARCHAR(20)
NOT NULL, \n\trecords_found INTEGER, \n\trecords_inserted INTEGER, \n\trecords_updated INTEGER, \n\trecords_failed
INTEGER, \n\terror_log VARCHAR, \n\tPRIMARY KEY (ingestion_id)\n)',
> src\migrations\historical_v1_v8_schema.py:15:    "CREATE TABLE mapping_decisions (\n\tmapping_decision_id INTEGER
NOT NULL, \n\traw_fact_id INTEGER NOT NULL, \n\tmetric_id INTEGER, \n\tmapping_rule_id INTEGER, \n\tmapping_method
VARCHAR(30) NOT NULL, \n\tconfidence NUMERIC(5, 2), \n\treview_status VARCHAR(20) NOT NULL, \n\tcomposition_role
VARCHAR(20), \n\ttransformation_spec TEXT, \n\treviewer VARCHAR(150), \n\treviewed_at DATETIME, \n\tnote TEXT,
\n\tPRIMARY KEY (mapping_decision_id), \n\tCONSTRAINT chk_mapping_method CHECK (mapping_method IN
('TITLE_EXACT','ALIAS','PATTERN','POSITION','MANUAL','DERIVED')), \n\tCONSTRAINT chk_mapping_review_status CHECK
(review_status IN ('AUTO_MAPPED','REVIEW_REQUIRED','APPROVED','REJECTED','UNMAPPED')), \n\tCONSTRAINT
chk_mapping_composition_role CHECK (composition_role IS NULL OR composition_role IN
('COMPONENT','SUBTOTAL','TOTAL','DISCLOSURE')), \n\tCONSTRAINT chk_mapping_confidence CHECK (confidence IS NULL OR
(confidence >= 0 AND confidence <= 100)), \n\tFOREIGN KEY(raw_fact_id) REFERENCES raw_financial_facts (raw_fact_id),
\n\tFOREIGN KEY(metric_id) REFERENCES financial_metrics (metric_id), \n\tFOREIGN KEY(mapping_rule_id) REFERENCES
mapping_rules (mapping_rule_id)\n)",
> src\migrations\historical_v1_v8_schema.py:16:    'CREATE TABLE mapping_rules (\n\tmapping_rule_id INTEGER NOT NULL,
\n\trule_code VARCHAR(100) NOT NULL, \n\trule_version VARCHAR(30) NOT NULL, \n\tdescription TEXT, \n\tis_active
BOOLEAN NOT NULL, \n\tPRIMARY KEY (mapping_rule_id), \n\tCONSTRAINT uq_mapping_rule_version UNIQUE (rule_code,
rule_version)\n)',
> src\migrations\historical_v1_v8_schema.py:17:    'CREATE TABLE market_daily (\n\tmarket_data_id INTEGER NOT NULL,
\n\tcompany_id INTEGER NOT NULL, \n\ttrade_date DATE, \n\tjalali_year INTEGER, \n\tjalali_month INTEGER,
\n\tjalali_day INTEGER, \n\topen_price NUMERIC(18, 2), \n\thigh_price NUMERIC(18, 2), \n\tlow_price NUMERIC(18, 2),
\n\tclose_price NUMERIC(18, 2), \n\tadjusted_close NUMERIC(18, 2), \n\tvolume INTEGER, \n\tvalue NUMERIC(24, 2),
\n\ttrade_count INTEGER, \n\tsource VARCHAR(100), \n\tPRIMARY KEY (market_data_id), \n\tCONSTRAINT
uq_company_trade_date UNIQUE (company_id, trade_date), \n\tCONSTRAINT chk_jalali_month CHECK (jalali_month IS NULL OR
(jalali_month >= 1 AND jalali_month <= 12)), \n\tCONSTRAINT chk_jalali_day CHECK (jalali_day IS NULL OR (jalali_day >=
1 AND jalali_day <= 31)), \n\tFOREIGN KEY(company_id) REFERENCES companies (company_id)\n)',
> src\migrations\historical_v1_v8_schema.py:18:    "CREATE TABLE normalized_financial_fact_inputs (\n\tinput_id
INTEGER NOT NULL, \n\tnormalized_fact_id INTEGER NOT NULL, \n\traw_fact_id INTEGER NOT NULL, \n\tmapping_decision_id
INTEGER NOT NULL, \n\tinput_role VARCHAR(20) NOT NULL, \n\tPRIMARY KEY (input_id), \n\tCONSTRAINT
chk_normalized_input_role CHECK (input_role IN ('DIRECT','COMPONENT','TOTAL','SUBTOTAL','DISCLOSURE')), \n\tCONSTRAINT
uq_normalized_fact_input UNIQUE (normalized_fact_id, raw_fact_id, mapping_decision_id), \n\tFOREIGN
KEY(normalized_fact_id) REFERENCES normalized_financial_facts (fact_id), \n\tFOREIGN KEY(raw_fact_id) REFERENCES
raw_financial_facts (raw_fact_id), \n\tFOREIGN KEY(mapping_decision_id) REFERENCES mapping_decisions
(mapping_decision_id)\n)",
> src\migrations\historical_v1_v8_schema.py:19:    "CREATE TABLE normalized_financial_facts (\n\tfact_id INTEGER NOT
NULL, \n\tcompany_id INTEGER NOT NULL, \n\tperiod_id INTEGER NOT NULL, \n\tmetric_id INTEGER NOT NULL, \n\traw_fact_id
INTEGER, \n\tmapping_decision_id INTEGER, \n\tvalue_irr NUMERIC(30, 4), \n\tsource_report_version_id INTEGER NOT NULL,
\n\tnormalization_rule_id INTEGER, \n\tquality_status VARCHAR(20) NOT NULL, \n\tPRIMARY KEY (fact_id), \n\tCONSTRAINT
uq_normalized_fact UNIQUE (company_id, period_id, metric_id, source_report_version_id), \n\tCONSTRAINT
chk_normalized_quality_status CHECK (quality_status IN
('VALID','MISSING','ESTIMATED','RESTATED','SUSPICIOUS','UNMAPPED')), \n\tFOREIGN KEY(company_id) REFERENCES companies
(company_id), \n\tFOREIGN KEY(period_id) REFERENCES financial_periods (period_id), \n\tFOREIGN KEY(metric_id)
REFERENCES financial_metrics (metric_id), \n\tFOREIGN KEY(raw_fact_id) REFERENCES raw_financial_facts (raw_fact_id),
\n\tFOREIGN KEY(mapping_decision_id) REFERENCES mapping_decisions (mapping_decision_id), \n\tFOREIGN
KEY(source_report_version_id) REFERENCES report_versions (report_version_id)\n)",
> src\migrations\historical_v1_v8_schema.py:20:    'CREATE TABLE raw_financial_facts (\n\traw_fact_id INTEGER NOT
NULL, \n\tcompany_id INTEGER NOT NULL, \n\treport_version_id INTEGER NOT NULL, \n\tperiod_id INTEGER NOT NULL,
\n\traw_item_name VARCHAR(300) NOT NULL, \n\traw_item_code VARCHAR(100), \n\tvalue NUMERIC(30, 4), \n\tunit
VARCHAR(50), \n\tcurrency VARCHAR(20), \n\tsource_section VARCHAR(150), \n\tsource_row INTEGER, \n\tsource_column
VARCHAR(100), \n\tPRIMARY KEY (raw_fact_id), \n\tFOREIGN KEY(company_id) REFERENCES companies (company_id),
\n\tFOREIGN KEY(report_version_id) REFERENCES report_versions (report_version_id), \n\tFOREIGN KEY(period_id)
REFERENCES financial_periods (period_id)\n)',
> src\migrations\historical_v1_v8_schema.py:21:    'CREATE TABLE report_versions (\n\treport_version_id INTEGER NOT
NULL, \n\treport_id INTEGER NOT NULL, \n\tversion_number INTEGER NOT NULL, \n\tpublication_datetime DATETIME NOT NULL,
\n\tis_current_version BOOLEAN NOT NULL, \n\tis_restated BOOLEAN NOT NULL, \n\tsupersedes_version_id INTEGER,
\n\tcreated_at DATETIME, \n\tPRIMARY KEY (report_version_id), \n\tCONSTRAINT uq_report_version UNIQUE (report_id,
version_number), \n\tFOREIGN KEY(report_id) REFERENCES reports (report_id), \n\tFOREIGN KEY(supersedes_version_id)
REFERENCES report_versions (report_version_id)\n)',
> src\migrations\historical_v1_v8_schema.py:22:    'CREATE TABLE reports (\n\treport_id INTEGER NOT NULL,
\n\tcompany_id INTEGER NOT NULL, \n\treport_type VARCHAR(100) NOT NULL, \n\tcodal_tracking_id VARCHAR(100), \n\ttitle
VARCHAR(300) NOT NULL, \n\tfinancial_period_id INTEGER NOT NULL, \n\tsource_url VARCHAR(500), \n\toriginal_report_id
INTEGER, \n\tis_correction BOOLEAN NOT NULL, \n\tcreated_at DATETIME, \n\tPRIMARY KEY (report_id), \n\tFOREIGN
KEY(company_id) REFERENCES companies (company_id), \n\tUNIQUE (codal_tracking_id), \n\tFOREIGN
KEY(financial_period_id) REFERENCES financial_periods (period_id), \n\tFOREIGN KEY(original_report_id) REFERENCES
reports (report_id)\n)',
> src\migrations\historical_v1_v8_schema.py:23:    'CREATE TABLE schema_migrations (version INTEGER PRIMARY KEY, name
VARCHAR(200) NOT NULL, applied_at DATETIME NOT NULL)',
> src\migrations\historical_v1_v8_schema.py:24:    'CREATE TABLE share_count_history (\n\tshare_history_id INTEGER NOT
NULL, \n\tcompany_id INTEGER NOT NULL, \n\teffective_date DATE NOT NULL, \n\tshares_outstanding INTEGER NOT NULL,
\n\tcapital NUMERIC(24, 2) NOT NULL, \n\tsource VARCHAR(100), \n\tPRIMARY KEY (share_history_id), \n\tCONSTRAINT
uq_company_share_date UNIQUE (company_id, effective_date), \n\tFOREIGN KEY(company_id) REFERENCES companies
(company_id)\n)',
  src\migrations\historical_v1_v8_schema.py:25:    'CREATE UNIQUE INDEX uq_report_current_version ON report_versions
(report_id) WHERE is_current_version IS 1',
  src\migrations\historical_v1_v8_schema.py:26:)
  src\migrations\runner.py:61:
  src\migrations\runner.py:62:_INSERT_MIGRATION = text(
> src\migrations\runner.py:63:    "INSERT INTO schema_migrations(version, name, applied_at) "
  src\migrations\runner.py:64:    "VALUES (:version, :name, :applied_at)"
  src\migrations\runner.py:65:).bindparams(bindparam("applied_at", type_=DateTime()))
  src\migrations\runner.py:66:
  src\migrations\runner.py:69:    with engine.begin() as connection:
  src\migrations\runner.py:70:        connection.execute(text(
> src\migrations\runner.py:71:            "CREATE TABLE IF NOT EXISTS schema_migrations ("
  src\migrations\runner.py:72:            "version INTEGER PRIMARY KEY, "
  src\migrations\runner.py:73:            "name VARCHAR(200) NOT NULL, "
  src\migrations\runner.py:74:            "applied_at DATETIME NOT NULL)"
  src\migrations\runner.py:99:        "feed_profiles", "feed_profile_versions",
  src\migrations\runner.py:100:        "feed_profile_market_config", "feed_profile_fx_config",
> src\migrations\runner.py:101:        "market_daily_corrections", "application_users", "application_sessions",
  src\migrations\runner.py:102:    }
  src\migrations\runner.py:103:    Base.metadata.create_all(
  src\migrations\runner.py:104:        bind=engine,
  src\migrations\runner.py:161:
  src\migrations\runner.py:162:
> src\migrations\runner.py:163:def _apply_market_daily_jalali_components(engine: Engine) -> None:
  src\migrations\runner.py:164:    """CHANGE-005: additive Jalali components for cross-year same-month analysis.
  src\migrations\runner.py:165:
> src\migrations\runner.py:166:    Safe on legacy DBs that do not yet have market_daily (no-op).
  src\migrations\runner.py:167:    """
> src\migrations\runner.py:168:    _add_column_if_missing(engine, "market_daily", "jalali_year", "INTEGER")
> src\migrations\runner.py:169:    _add_column_if_missing(engine, "market_daily", "jalali_month", "INTEGER")
> src\migrations\runner.py:170:    _add_column_if_missing(engine, "market_daily", "jalali_day", "INTEGER")
  src\migrations\runner.py:171:
  src\migrations\runner.py:172:
> src\migrations\runner.py:173:def _apply_fx_rates_jalali_components(engine: Engine) -> None:
> src\migrations\runner.py:174:    """CHANGE-006: same Jalali date policy as market_daily for fx_rates.
  src\migrations\runner.py:175:
  src\migrations\runner.py:176:    Additive jalali_year/month/day. rate_date remains for Gregorian-oriented rows;
  src\migrations\runner.py:177:    Jalali-sourced FX leaves rate_date NULL (no calendar conversion).
  src\migrations\runner.py:178:    """
> src\migrations\runner.py:179:    _add_column_if_missing(engine, "fx_rates", "jalali_year", "INTEGER")
> src\migrations\runner.py:180:    _add_column_if_missing(engine, "fx_rates", "jalali_month", "INTEGER")
> src\migrations\runner.py:181:    _add_column_if_missing(engine, "fx_rates", "jalali_day", "INTEGER")
  src\migrations\runner.py:182:
  src\migrations\runner.py:183:
  src\migrations\runner.py:184:def _apply_forecast_version_repository(engine: Engine) -> None:
  src\migrations\runner.py:220:        elif action in {
  src\migrations\runner.py:221:            sqlite3.SQLITE_INSERT,
> src\migrations\runner.py:222:            sqlite3.SQLITE_UPDATE,
  src\migrations\runner.py:223:            sqlite3.SQLITE_DELETE,
  src\migrations\runner.py:224:        }:
  src\migrations\runner.py:225:            tables_written.add(arg1)
  src\migrations\runner.py:299:            )
  src\migrations\runner.py:300:            statements = (
> src\migrations\runner.py:301:                f"UPDATE {quoted_table} SET {assignments} WHERE 0",
> src\migrations\runner.py:302:                f"INSERT INTO {quoted_table} DEFAULT VALUES",
  src\migrations\runner.py:303:                f"DELETE FROM {quoted_table} WHERE 0",
  src\migrations\runner.py:304:            )
  src\migrations\runner.py:305:        else:
  src\migrations\runner.py:306:            statements = (
> src\migrations\runner.py:307:                f"UPDATE {quoted_table} SET rowid = rowid WHERE 0",
> src\migrations\runner.py:308:                f"INSERT INTO {quoted_table} DEFAULT VALUES",
  src\migrations\runner.py:309:                f"DELETE FROM {quoted_table} WHERE 0",
  src\migrations\runner.py:310:            )
  src\migrations\runner.py:311:        try:
  src\migrations\runner.py:424:    with engine.begin() as connection:
  src\migrations\runner.py:425:        connection.execute(text(
> src\migrations\runner.py:426:            "CREATE TABLE IF NOT EXISTS canonical_approvals ("
  src\migrations\runner.py:427:            "approval_id INTEGER PRIMARY KEY, approval_ref VARCHAR(200) NOT NULL
UNIQUE, "
  src\migrations\runner.py:428:            "approval_kind VARCHAR(40) NOT NULL, external_identity VARCHAR(200) NOT
NULL, "
  src\migrations\runner.py:429:            "is_active BOOLEAN NOT NULL DEFAULT 1, "
  src\migrations\runner.py:448:    if row is None or not row[0] or "EXCHANGE_CENTER" in row[0]:
  src\migrations\runner.py:449:        return
> src\migrations\runner.py:450:    if table_name not in {"fx_rates", "fx_conversion_rules"}:
  src\migrations\runner.py:451:        raise RuntimeError("Migration 10 encountered an unsupported FX table.")
  src\migrations\runner.py:452:    references = connection.execute(text(
  src\migrations\runner.py:453:        "SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%'
AND name != :name"
  src\migrations\runner.py:470:    ), {"name": table_name}).scalars().all()
  src\migrations\runner.py:471:    ddl = re.sub(
> src\migrations\runner.py:472:        rf"^CREATE TABLE\s+{re.escape(table_name)}\b",
> src\migrations\runner.py:473:        f'CREATE TABLE "{temp_name}"', row[0], count=1, flags=re.IGNORECASE,
  src\migrations\runner.py:474:    )
  src\migrations\runner.py:475:    if ddl == row[0]:
> src\migrations\runner.py:476:        raise RuntimeError(f"Migration 10 cannot identify the CREATE TABLE statement
for {table_name}.")
  src\migrations\runner.py:477:    ddl = re.sub(
  src\migrations\runner.py:478:        r"(rate_type\s+IN\s*\()([^)]*)(\))",
  src\migrations\runner.py:479:        lambda match: match.group(1) + match.group(2) + ",'EXCHANGE_CENTER'" +
match.group(3),
  src\migrations\runner.py:485:    columns = [item[1] for item in connection.exec_driver_sql(f'PRAGMA
table_info("{table_name}")').all()]
  src\migrations\runner.py:486:    names = ", ".join(f'"{name}"' for name in columns)
> src\migrations\runner.py:487:    connection.exec_driver_sql(f'INSERT INTO "{temp_name}" ({names}) SELECT {names}
FROM "{table_name}"')
  src\migrations\runner.py:488:    connection.exec_driver_sql(f'DROP TABLE "{table_name}"')
  src\migrations\runner.py:489:    connection.exec_driver_sql(f'ALTER TABLE "{temp_name}" RENAME TO "{table_name}"')
  src\migrations\runner.py:490:    for sql in schema_objects:
  src\migrations\runner.py:497:        raise RuntimeError("Migration 10 currently supports the repository's SQLite
schema only.")
  src\migrations\runner.py:498:    tables = set(inspect(engine).get_table_names())
> src\migrations\runner.py:499:    required = {"market_daily", "fx_rates", "fx_conversion_rules",
"canonical_approvals", "canonical_fact_provenance"}
  src\migrations\runner.py:500:    if not required.issubset(tables):
  src\migrations\runner.py:501:        raise RuntimeError("Migration 10 requires the completed v9 canonical/Market/FX
schema.")
  src\migrations\runner.py:502:
  src\migrations\runner.py:504:        duplicate_market = connection.execute(text(
  src\migrations\runner.py:505:            "SELECT COUNT(*) FROM (SELECT company_id, jalali_year, jalali_month,
jalali_day "
> src\migrations\runner.py:506:            "FROM market_daily WHERE jalali_year IS NOT NULL AND jalali_month IS NOT
NULL AND jalali_day IS NOT NULL "
  src\migrations\runner.py:507:            "GROUP BY company_id, jalali_year, jalali_month, jalali_day HAVING COUNT(*)
> 1)"
  src\migrations\runner.py:508:        )).scalar_one()
  src\migrations\runner.py:509:        duplicate_fx = connection.execute(text(
  src\migrations\runner.py:510:            "SELECT COUNT(*) FROM (SELECT jalali_year, jalali_month, jalali_day,
currency_from, currency_to, rate_type "
> src\migrations\runner.py:511:            "FROM fx_rates WHERE jalali_year IS NOT NULL AND jalali_month IS NOT NULL
AND jalali_day IS NOT NULL "
  src\migrations\runner.py:512:            "GROUP BY jalali_year, jalali_month, jalali_day, currency_from,
currency_to, rate_type HAVING COUNT(*) > 1)"
  src\migrations\runner.py:513:        )).scalar_one()
  src\migrations\runner.py:514:        if duplicate_market or duplicate_fx:
  src\migrations\runner.py:515:            raise RuntimeError("Cannot enforce Jalali uniqueness: duplicate MarketDaily
or FX natural keys exist.")
> src\migrations\runner.py:516:        for table_name in ("market_daily", "fx_rates"):
  src\migrations\runner.py:517:            partial = connection.execute(text(
  src\migrations\runner.py:518:                f'SELECT COUNT(*) FROM "{table_name}" WHERE '
  src\migrations\runner.py:519:                "(jalali_year IS NOT NULL OR jalali_month IS NOT NULL OR jalali_day IS
NOT NULL) AND "
  src\migrations\runner.py:523:                raise RuntimeError(f"Cannot enforce Jalali identity completeness:
partial date exists in {table_name}.")
  src\migrations\runner.py:524:
> src\migrations\runner.py:525:        _sqlite_rebuild_rate_type_check(connection, "fx_rates")
  src\migrations\runner.py:526:        _sqlite_rebuild_rate_type_check(connection, "fx_conversion_rules")
  src\migrations\runner.py:527:        approval_columns = {item["name"] for item in
inspect(connection).get_columns("canonical_approvals")}
  src\migrations\runner.py:528:        if "scope_json" not in approval_columns:
  src\migrations\runner.py:533:
  src\migrations\runner.py:534:        connection.exec_driver_sql(
> src\migrations\runner.py:535:            "CREATE UNIQUE INDEX IF NOT EXISTS uq_market_daily_jalali_identity "
> src\migrations\runner.py:536:            "ON market_daily(company_id, jalali_year, jalali_month, jalali_day) "
  src\migrations\runner.py:537:            "WHERE jalali_year IS NOT NULL AND jalali_month IS NOT NULL AND jalali_day
IS NOT NULL"
  src\migrations\runner.py:538:        )
  src\migrations\runner.py:539:        connection.exec_driver_sql(
  src\migrations\runner.py:540:            "CREATE UNIQUE INDEX IF NOT EXISTS uq_fx_jalali_identity "
> src\migrations\runner.py:541:            "ON fx_rates(jalali_year, jalali_month, jalali_day, currency_from,
currency_to, rate_type) "
  src\migrations\runner.py:542:            "WHERE jalali_year IS NOT NULL AND jalali_month IS NOT NULL AND jalali_day
IS NOT NULL"
  src\migrations\runner.py:543:        )
> src\migrations\runner.py:544:        for table_name, prefix in (("market_daily", "market"), ("fx_rates", "fx")):
> src\migrations\runner.py:545:            for operation in ("INSERT", "UPDATE"):
  src\migrations\runner.py:546:                trigger = f"trg_{prefix}_jalali_identity_{operation.lower()}_complete"
  src\migrations\runner.py:547:                connection.exec_driver_sql(
  src\migrations\runner.py:548:                    f'CREATE TRIGGER IF NOT EXISTS "{trigger}" BEFORE {operation} ON
"{table_name}" '
  src\migrations\runner.py:563:        connection.exec_driver_sql(
  src\migrations\runner.py:564:            "CREATE TRIGGER IF NOT EXISTS trg_company_use_start_immutable "
> src\migrations\runner.py:565:            "BEFORE UPDATE ON company_software_lifecycle "
  src\migrations\runner.py:566:            "WHEN EXISTS (SELECT 1 FROM canonical_share_observations "
  src\migrations\runner.py:567:            "WHERE company_id = OLD.company_id) "
  src\migrations\runner.py:568:            "BEGIN SELECT RAISE(ABORT, 'COMPANY_SOFTWARE_USE_START_LOCKED'); END"
  src\migrations\runner.py:575:            "BEGIN SELECT RAISE(ABORT, 'COMPANY_SOFTWARE_USE_START_LOCKED'); END"
  src\migrations\runner.py:576:        )
> src\migrations\runner.py:577:        for operation in ("UPDATE", "DELETE"):
  src\migrations\runner.py:578:            connection.exec_driver_sql(
  src\migrations\runner.py:579:                f"CREATE TRIGGER IF NOT EXISTS
trg_share_observations_no_{operation.lower()} "
  src\migrations\runner.py:580:                f"BEFORE {operation} ON canonical_share_observations "
  src\migrations\runner.py:649:                "REFERENCES company_table_template_version(template_version_id) ON
DELETE RESTRICT"
  src\migrations\runner.py:650:            )
> src\migrations\runner.py:651:        for operation in ("INSERT", "UPDATE"):
  src\migrations\runner.py:652:            connection.exec_driver_sql(
  src\migrations\runner.py:653:                f"CREATE TRIGGER IF NOT EXISTS
trg_canonical_report_type_{operation.lower()} "
  src\migrations\runner.py:654:                f"BEFORE {operation} ON canonical_reports WHEN NOT EXISTS "
  src\migrations\runner.py:658:        connection.exec_driver_sql(
  src\migrations\runner.py:659:            "CREATE TRIGGER IF NOT EXISTS trg_template_identity_immutable "
> src\migrations\runner.py:660:            "BEFORE UPDATE ON company_table_template BEGIN SELECT
RAISE(ABORT,'TEMPLATE_IDENTITY_IMMUTABLE'); END"
  src\migrations\runner.py:661:        )
  src\migrations\runner.py:662:        connection.exec_driver_sql(
  src\migrations\runner.py:663:            "CREATE TRIGGER IF NOT EXISTS trg_template_identity_delete_guard "
  src\migrations\runner.py:669:        )
  src\migrations\runner.py:670:        connection.exec_driver_sql(
> src\migrations\runner.py:671:            "CREATE TRIGGER IF NOT EXISTS trg_canonical_report_type_update_guard "
> src\migrations\runner.py:672:            "BEFORE UPDATE ON canonical_report_types BEGIN SELECT
RAISE(ABORT,'CANONICAL_REPORT_TYPE_IMMUTABLE'); END"
  src\migrations\runner.py:673:        )
  src\migrations\runner.py:674:        connection.exec_driver_sql(
  src\migrations\runner.py:675:            "CREATE TRIGGER IF NOT EXISTS trg_template_version_delete_guard "
  src\migrations\runner.py:678:        connection.exec_driver_sql(
  src\migrations\runner.py:679:            "CREATE TRIGGER IF NOT EXISTS trg_template_version_immutable "
> src\migrations\runner.py:680:            "BEFORE UPDATE ON company_table_template_version WHEN "
  src\migrations\runner.py:681:            "OLD.template_id!=NEW.template_id OR OLD.version_number!=NEW.version_number
OR "
  src\migrations\runner.py:682:            "OLD.version_label!=NEW.version_label OR
OLD.source_workbook_sha256!=NEW.source_workbook_sha256 OR "
  src\migrations\runner.py:683:            "OLD.template_sha256!=NEW.template_sha256 OR
OLD.template_schema_version!=NEW.template_schema_version OR "
  src\migrations\runner.py:690:        connection.exec_driver_sql(
  src\migrations\runner.py:691:            "CREATE TRIGGER IF NOT EXISTS trg_template_version_lifecycle_transition "
> src\migrations\runner.py:692:            "BEFORE UPDATE ON company_table_template_version WHEN NOT "
  src\migrations\runner.py:693:            "((OLD.status='DRAFT' AND NEW.status IN ('APPROVED','RETIRED')) OR "
  src\migrations\runner.py:694:            "(OLD.status='APPROVED' AND NEW.status='RETIRED')) "
  src\migrations\runner.py:695:            "BEGIN SELECT RAISE(ABORT,'TEMPLATE_LIFECYCLE_TRANSITION_INVALID'); END"
  src\migrations\runner.py:697:        connection.exec_driver_sql(
  src\migrations\runner.py:698:            "CREATE TRIGGER IF NOT EXISTS trg_template_version_approval_guard "
> src\migrations\runner.py:699:            "BEFORE UPDATE ON company_table_template_version WHEN OLD.status='DRAFT'
AND NEW.status='APPROVED' AND NOT EXISTS ("
  src\migrations\runner.py:700:            "SELECT 1 FROM canonical_approvals a JOIN company_table_template t ON
t.template_id=NEW.template_id "
  src\migrations\runner.py:701:            "JOIN companies c ON c.company_id=t.company_id "
  src\migrations\runner.py:702:            "JOIN canonical_identity_bindings b ON b.internal_id=c.company_id AND
b.identity_kind='company' AND b.is_active=1 "
  src\migrations\runner.py:723:            "BEGIN SELECT RAISE(ABORT,'TEMPLATE_SUPERSESSION_INVALID'); END"
  src\migrations\runner.py:724:        )
> src\migrations\runner.py:725:        for operation in ("INSERT", "UPDATE"):
  src\migrations\runner.py:726:            connection.exec_driver_sql(
  src\migrations\runner.py:727:                f"CREATE TRIGGER IF NOT EXISTS
trg_template_node_parent_{operation.lower()} "
  src\migrations\runner.py:728:                f"BEFORE {operation} ON template_layout_node WHEN NEW.parent_node_id IS
NOT NULL AND NOT EXISTS ("
  src\migrations\runner.py:734:                "BEGIN SELECT RAISE(ABORT,'TEMPLATE_NODE_PARENT_INVALID'); END"
  src\migrations\runner.py:735:            )
> src\migrations\runner.py:736:        for operation in ("INSERT", "UPDATE"):
  src\migrations\runner.py:737:            connection.exec_driver_sql(
  src\migrations\runner.py:738:                f"CREATE TRIGGER IF NOT EXISTS
trg_template_header_binding_{operation.lower()} "
  src\migrations\runner.py:739:                f"BEFORE {operation} ON template_header_binding WHEN
NEW.binding_mode='INHERIT' AND (NOT EXISTS ("
  src\migrations\runner.py:750:            ("template_column_slot", "1=1"),
  src\migrations\runner.py:751:        ):
> src\migrations\runner.py:752:            for operation in ("INSERT", "UPDATE"):
  src\migrations\runner.py:753:                connection.exec_driver_sql(
  src\migrations\runner.py:754:                    f"CREATE TRIGGER IF NOT EXISTS
trg_{table}_no_local_inherited_{operation.lower()} "
  src\migrations\runner.py:755:                    f"BEFORE {operation} ON {table} WHEN {condition} AND EXISTS ("
  src\migrations\runner.py:767:            ("template_extraction_span", "SELECT 1 FROM template_layout_node n JOIN
company_table_template_version v ON v.template_version_id=n.template_version_id WHERE n.node_id=NEW.node_id AND
v.status!='DRAFT'"),
  src\migrations\runner.py:768:        ):
> src\migrations\runner.py:769:            for operation in ("INSERT", "UPDATE", "DELETE"):
  src\migrations\runner.py:770:                ref = "OLD" if operation == "DELETE" else "NEW"
  src\migrations\runner.py:771:                predicate = lookup.replace("NEW.", f"{ref}.")
  src\migrations\runner.py:772:                when = f"EXISTS ({predicate})"
> src\migrations\runner.py:773:                if operation == "UPDATE":
  src\migrations\runner.py:774:                    when += f" OR EXISTS ({lookup.replace('NEW.', 'OLD.')})"
  src\migrations\runner.py:775:                connection.exec_driver_sql(
  src\migrations\runner.py:776:                    f"CREATE TRIGGER IF NOT EXISTS
trg_{table}_draft_only_{operation.lower()} "
  src\migrations\runner.py:796:        connection.exec_driver_sql("DROP TRIGGER IF EXISTS
trg_template_version_immutable")
  src\migrations\runner.py:797:        connection.exec_driver_sql(
> src\migrations\runner.py:798:            "CREATE TRIGGER trg_template_version_immutable BEFORE UPDATE ON
company_table_template_version WHEN "
  src\migrations\runner.py:799:            "OLD.template_id!=NEW.template_id OR OLD.version_number!=NEW.version_number
OR "
  src\migrations\runner.py:800:            "OLD.version_label!=NEW.version_label OR
OLD.source_workbook_sha256!=NEW.source_workbook_sha256 OR "
  src\migrations\runner.py:801:            "OLD.template_sha256!=NEW.template_sha256 OR
OLD.template_schema_version!=NEW.template_schema_version OR "
  src\migrations\runner.py:806:            "BEGIN SELECT RAISE(ABORT,'TEMPLATE_VERSION_IMMUTABLE'); END"
  src\migrations\runner.py:807:        )
> src\migrations\runner.py:808:        for operation in ("INSERT", "UPDATE"):
  src\migrations\runner.py:809:            connection.exec_driver_sql(
  src\migrations\runner.py:810:                f"CREATE TRIGGER IF NOT EXISTS
trg_template_node_parent_{operation.lower()} "
  src\migrations\runner.py:811:                f"BEFORE {operation} ON template_layout_node WHEN NEW.parent_node_id IS
NOT NULL AND NOT EXISTS ("
  src\migrations\runner.py:829:        for table, condition in (("template_node_range", "NEW.range_role='HEADER'"),
  src\migrations\runner.py:830:                                 ("template_column_slot", "1=1")):
> src\migrations\runner.py:831:            for operation in ("INSERT", "UPDATE"):
  src\migrations\runner.py:832:                connection.exec_driver_sql(
  src\migrations\runner.py:833:                    f"CREATE TRIGGER IF NOT EXISTS
trg_{table}_no_local_inherited_{operation.lower()} "
  src\migrations\runner.py:834:                    f"BEFORE {operation} ON {table} WHEN {condition} AND EXISTS ("
  src\migrations\runner.py:837:                )
  src\migrations\runner.py:838:        ddl = (
> src\migrations\runner.py:839:            "CREATE TRIGGER IF NOT EXISTS trg_template_parent_bounds_update "
> src\migrations\runner.py:840:            "BEFORE UPDATE ON template_layout_node WHEN NEW.node_kind='TABLE' AND
EXISTS ("
  src\migrations\runner.py:841:            "SELECT 1 FROM template_layout_node c WHERE c.parent_node_id=OLD.node_id "
  src\migrations\runner.py:842:            "AND c.node_kind='SUBTABLE' AND (c.min_row<NEW.min_row OR
c.max_row>NEW.max_row "
  src\migrations\runner.py:843:            "OR c.min_column<NEW.min_column OR c.max_column>NEW.max_column)) "
  src\migrations\runner.py:848:            "AND NOT (s.end_row<NEW.start_row OR s.start_row>NEW.end_row)) "
  src\migrations\runner.py:849:            "BEGIN SELECT RAISE(ABORT,'TEMPLATE_SPAN_OVERLAP'); END",
> src\migrations\runner.py:850:            "CREATE TRIGGER IF NOT EXISTS trg_template_span_no_overlap_update "
> src\migrations\runner.py:851:            "BEFORE UPDATE ON template_extraction_span WHEN EXISTS (SELECT 1 FROM
template_extraction_span s "
  src\migrations\runner.py:852:            "WHERE s.span_id!=OLD.span_id AND s.node_id=NEW.node_id AND
s.source_column_index=NEW.source_column_index "
  src\migrations\runner.py:853:            "AND NOT (s.end_row<NEW.start_row OR s.start_row>NEW.end_row)) "
  src\migrations\runner.py:854:            "BEGIN SELECT RAISE(ABORT,'TEMPLATE_SPAN_OVERLAP'); END",
  src\migrations\runner.py:856:        for statement in ddl:
  src\migrations\runner.py:857:            connection.exec_driver_sql(statement)
> src\migrations\runner.py:858:        for operation in ("INSERT", "UPDATE"):
  src\migrations\runner.py:859:            connection.exec_driver_sql(
  src\migrations\runner.py:860:                f"CREATE TRIGGER IF NOT EXISTS
trg_template_span_body_{operation.lower()} "
  src\migrations\runner.py:861:                f"BEFORE {operation} ON template_extraction_span WHEN NOT EXISTS ("
  src\migrations\runner.py:891:            raise RuntimeError("TEMPLATE_CATALOG_SCHEMA_INCOMPLETE")
  src\migrations\runner.py:892:
> src\migrations\runner.py:893:        for operation in ("INSERT", "UPDATE"):
  src\migrations\runner.py:894:            exclude = "" if operation == "INSERT" else "AND s.span_id!=OLD.span_id "
  src\migrations\runner.py:895:            connection.exec_driver_sql(
  src\migrations\runner.py:896:                f"CREATE TRIGGER IF NOT EXISTS
trg_template_span_cross_node_{operation.lower()} "
  src\migrations\runner.py:907:
  src\migrations\runner.py:908:        connection.exec_driver_sql(
> src\migrations\runner.py:909:            "CREATE TRIGGER IF NOT EXISTS trg_template_body_range_update_guard "
> src\migrations\runner.py:910:            "BEFORE UPDATE ON template_node_range WHEN OLD.range_role='BODY' AND EXISTS
("
  src\migrations\runner.py:911:            "SELECT 1 FROM template_extraction_span s WHERE s.node_id=OLD.node_id AND
NOT ("
  src\migrations\runner.py:912:            "(NEW.range_role='BODY' AND NEW.node_id=s.node_id AND
NEW.min_row<=s.start_row AND NEW.max_row>=s.end_row "
  src\migrations\runner.py:913:            "AND NEW.min_column<=s.source_column_index AND
NEW.max_column>=s.source_column_index) OR EXISTS ("
  src\migrations\runner.py:927:        )
  src\migrations\runner.py:928:
> src\migrations\runner.py:929:        for operation in ("UPDATE", "DELETE"):
  src\migrations\runner.py:930:            mutation = ("((NEW.node_id=OLD.node_id AND
NEW.source_column_index=OLD.source_column_index) OR EXISTS ("
  src\migrations\runner.py:931:                        "SELECT 1 FROM template_column_slot replacement WHERE
replacement.node_id=OLD.node_id "
  src\migrations\runner.py:932:                        "AND replacement.source_column_index=OLD.source_column_index "
> src\migrations\runner.py:933:                        "AND replacement.column_slot_id!=OLD.column_slot_id))" if
operation == "UPDATE"
  src\migrations\runner.py:934:                        else "EXISTS (SELECT 1 FROM template_column_slot replacement
WHERE replacement.node_id=OLD.node_id "
  src\migrations\runner.py:935:                             "AND
replacement.source_column_index=OLD.source_column_index "
  src\migrations\runner.py:936:                             "AND replacement.column_slot_id!=OLD.column_slot_id)")
  src\migrations\runner.py:947:
  src\migrations\runner.py:948:        connection.exec_driver_sql(
> src\migrations\runner.py:949:            "CREATE TRIGGER IF NOT EXISTS trg_template_header_binding_update_guard "
> src\migrations\runner.py:950:            "BEFORE UPDATE ON template_header_binding WHEN EXISTS ("
  src\migrations\runner.py:951:            "SELECT 1 FROM template_extraction_span s JOIN template_layout_node n ON
n.node_id=NEW.node_id "
  src\migrations\runner.py:952:            "WHERE s.node_id=NEW.node_id AND NOT ("
  src\migrations\runner.py:953:            "(NEW.binding_mode='OWN' AND NEW.source_node_id IS NULL AND EXISTS ("
  src\migrations\runner.py:1108:                raise RuntimeError("TEMPLATE_SCOPE_LEGACY_ROW_INVALID")
  src\migrations\runner.py:1109:            cursor.execute(
> src\migrations\runner.py:1110:                "CREATE TABLE company_table_template__scope_new ("
  src\migrations\runner.py:1111:                "template_id VARCHAR(200) NOT NULL PRIMARY KEY, "
  src\migrations\runner.py:1112:                "scope_type VARCHAR(12) NOT NULL DEFAULT 'COMPANY', "
  src\migrations\runner.py:1113:                "company_id INTEGER NULL, industry_code VARCHAR(50) NULL, "
  src\migrations\runner.py:1123:            )
  src\migrations\runner.py:1124:            cursor.execute(
> src\migrations\runner.py:1125:                "INSERT INTO company_table_template__scope_new "
  src\migrations\runner.py:1126:
"(template_id,scope_type,company_id,industry_code,report_type_id,created_at,created_by) "
  src\migrations\runner.py:1127:                "SELECT
template_id,'COMPANY',company_id,NULL,report_type_id,created_at,created_by "
  src\migrations\runner.py:1128:                "FROM company_table_template"
  src\migrations\runner.py:1192:        cursor.execute("DROP TRIGGER IF EXISTS trg_template_version_approval_guard")
  src\migrations\runner.py:1193:        cursor.execute(
> src\migrations\runner.py:1194:            "CREATE TRIGGER trg_template_identity_immutable BEFORE UPDATE ON
company_table_template "
  src\migrations\runner.py:1195:            "BEGIN SELECT RAISE(ABORT,'TEMPLATE_IDENTITY_IMMUTABLE'); END"
  src\migrations\runner.py:1196:        )
  src\migrations\runner.py:1197:        cursor.execute(
  src\migrations\runner.py:1201:        cursor.execute(
  src\migrations\runner.py:1202:            "CREATE TRIGGER trg_template_version_approval_guard "
> src\migrations\runner.py:1203:            "BEFORE UPDATE ON company_table_template_version "
  src\migrations\runner.py:1204:            "WHEN OLD.status='DRAFT' AND NEW.status='APPROVED' AND NOT EXISTS ("
  src\migrations\runner.py:1205:            "SELECT 1 FROM canonical_approvals a "
  src\migrations\runner.py:1206:            "JOIN company_table_template t ON t.template_id=NEW.template_id "
  src\migrations\runner.py:1267:            "derived_fact_id", "normalized_fact_id", "derived_input_fact_id",
"input_role",
  src\migrations\runner.py:1268:        },
> src\migrations\runner.py:1269:        "market_daily": {"jalali_year", "jalali_month", "jalali_day"},
> src\migrations\runner.py:1270:        "fx_rates": {"jalali_year", "jalali_month", "jalali_day"},
  src\migrations\runner.py:1271:        "canonical_financial_periods": {
  src\migrations\runner.py:1272:            "start_year", "start_month", "start_day", "end_year", "end_month",
"end_day",
  src\migrations\runner.py:1273:        },
  src\migrations\runner.py:1296:
  src\migrations\runner.py:1297:    date_specs = (
> src\migrations\runner.py:1298:        ("market_daily", ("jalali_year", "jalali_month", "jalali_day"), True),
> src\migrations\runner.py:1299:        ("fx_rates", ("jalali_year", "jalali_month", "jalali_day"), True),
  src\migrations\runner.py:1300:        ("canonical_financial_periods", ("start_year", "start_month", "start_day"),
False),
  src\migrations\runner.py:1301:        ("canonical_financial_periods", ("end_year", "end_month", "end_day"), False),
  src\migrations\runner.py:1302:        ("canonical_share_observations", ("effective_jalali_year",
"effective_jalali_month", "effective_jalali_day"), False),
  src\migrations\runner.py:1359:        # Optional Market/FX tuples may be wholly absent; partial tuples are invalid.
  src\migrations\runner.py:1360:        for table, prefix, cols in (
> src\migrations\runner.py:1361:            ("market_daily", "market", ("jalali_year", "jalali_month", "jalali_day")),
> src\migrations\runner.py:1362:            ("fx_rates", "fx", ("jalali_year", "jalali_month", "jalali_day")),
  src\migrations\runner.py:1363:            ("canonical_financial_periods", "canonical_period_start", ("start_year",
"start_month", "start_day")),
  src\migrations\runner.py:1364:            ("canonical_financial_periods", "canonical_period_end", ("end_year",
"end_month", "end_day")),
  src\migrations\runner.py:1365:            ("canonical_share_observations", "share_effective",
("effective_jalali_year", "effective_jalali_month", "effective_jalali_day")),
  src\migrations\runner.py:1369:            valid = _sqlite_jalali_date_valid(y, m, d)
  src\migrations\runner.py:1370:            trigger_when = f"NOT ({valid})"
> src\migrations\runner.py:1371:            if table in {"market_daily", "fx_rates"}:
  src\migrations\runner.py:1372:                trigger_when = (
  src\migrations\runner.py:1373:                    f"NOT ({y} IS NULL AND {m} IS NULL AND {d} IS NULL) AND NOT
({valid})"
  src\migrations\runner.py:1374:                )
> src\migrations\runner.py:1375:            for operation in ("INSERT", "UPDATE"):
  src\migrations\runner.py:1376:                trigger = f"trg_{prefix}_jalali_valid_{operation.lower()}"
  src\migrations\runner.py:1377:                connection.exec_driver_sql(
  src\migrations\runner.py:1378:                    f'CREATE TRIGGER IF NOT EXISTS "{trigger}" BEFORE {operation} ON
"{table}" '
  src\migrations\runner.py:1387:        )
  src\migrations\runner.py:1388:        connection.exec_driver_sql(
> src\migrations\runner.py:1389:            "CREATE TRIGGER IF NOT EXISTS trg_canonical_period_date_order_update "
> src\migrations\runner.py:1390:            "BEFORE UPDATE ON canonical_financial_periods WHEN "
  src\migrations\runner.py:1391:            "(NEW.start_year, NEW.start_month, NEW.start_day) > (NEW.end_year,
NEW.end_month, NEW.end_day) "
  src\migrations\runner.py:1392:            "BEGIN SELECT RAISE(ABORT, 'INVALID_JALALI_PERIOD_ORDER'); END"
  src\migrations\runner.py:1393:        )
  src\migrations\runner.py:1411:        "VARCHAR(60)",
  src\migrations\runner.py:1412:    )
> src\migrations\runner.py:1413:    # Preserve historical NULL markers, but prevent any new or updated fact
  src\migrations\runner.py:1414:    # from entering storage without a policy consistent with its Metric type.
  src\migrations\runner.py:1415:    monetary = "BANK_MONETARY_MILLION_RIAL_TO_RIAL_V1"
  src\migrations\runner.py:1416:    non_monetary = "BANK_NON_MONETARY_NO_SCALE_V1"
  src\migrations\runner.py:1417:    non_monetary_types =
"'PER_SHARE_IRR','PERCENTAGE','SHARES','SHARE_COUNT','COUNT','TRADE_COUNT'"
  src\migrations\runner.py:1418:    with engine.begin() as connection:
> src\migrations\runner.py:1419:        for operation in ("INSERT", "UPDATE"):
  src\migrations\runner.py:1420:            trigger = f"trg_canonical_fact_conversion_policy_{operation.lower()}"
  src\migrations\runner.py:1421:            connection.exec_driver_sql(
  src\migrations\runner.py:1422:                f'CREATE TRIGGER IF NOT EXISTS "{trigger}" BEFORE {operation} '
  src\migrations\runner.py:1483:        name: ddl
  src\migrations\runner.py:1484:        for table, predicate_parts, code in guard_specs
> src\migrations\runner.py:1485:        for operation in ("INSERT", "UPDATE")
  src\migrations\runner.py:1486:        for name, ddl in (trigger_ddl(table, operation, predicate_parts, code),)
  src\migrations\runner.py:1487:    }
  src\migrations\runner.py:1488:
  src\migrations\runner.py:1546:        "template_extraction_span",
  src\migrations\runner.py:1547:        "industry_catalog_seed_history",
> src\migrations\runner.py:1548:        "market_daily_corrections", "application_users", "application_sessions",
  src\migrations\runner.py:1549:        "feed_profiles", "feed_profile_versions",
  src\migrations\runner.py:1550:        "feed_profile_market_config", "feed_profile_fx_config",
  src\migrations\runner.py:1551:    }
  src\migrations\runner.py:1604:
  src\migrations\runner.py:1605:
> src\migrations\runner.py:1606:def _apply_market_daily_jalali_components_connection(connection: Connection) -> None:
  src\migrations\runner.py:1607:    for column_name in ("jalali_year", "jalali_month", "jalali_day"):
  src\migrations\runner.py:1608:        _add_column_if_missing_on_connection(
> src\migrations\runner.py:1609:            connection, "market_daily", column_name, "INTEGER"
  src\migrations\runner.py:1610:        )
  src\migrations\runner.py:1611:
  src\migrations\runner.py:1612:
> src\migrations\runner.py:1613:def _apply_fx_rates_jalali_components_connection(connection: Connection) -> None:
  src\migrations\runner.py:1614:    for column_name in ("jalali_year", "jalali_month", "jalali_day"):
  src\migrations\runner.py:1615:        _add_column_if_missing_on_connection(
> src\migrations\runner.py:1616:            connection, "fx_rates", column_name, "INTEGER"
  src\migrations\runner.py:1617:        )
  src\migrations\runner.py:1618:
  src\migrations\runner.py:1619:
  src\migrations\runner.py:1639:        connection.exec_driver_sql(
  src\migrations\runner.py:1640:            "CREATE TRIGGER IF NOT EXISTS trg_company_use_start_immutable "
> src\migrations\runner.py:1641:            "BEFORE UPDATE ON company_software_lifecycle "
  src\migrations\runner.py:1642:            "WHEN EXISTS (SELECT 1 FROM canonical_share_observations "
  src\migrations\runner.py:1643:            "WHERE company_id = OLD.company_id) "
  src\migrations\runner.py:1644:            "BEGIN SELECT RAISE(ABORT, 'COMPANY_SOFTWARE_USE_START_LOCKED'); END"
  src\migrations\runner.py:1651:            "BEGIN SELECT RAISE(ABORT, 'COMPANY_SOFTWARE_USE_START_LOCKED'); END"
  src\migrations\runner.py:1652:        )
> src\migrations\runner.py:1653:        for operation in ("UPDATE", "DELETE"):
  src\migrations\runner.py:1654:            connection.exec_driver_sql(
  src\migrations\runner.py:1655:                f"CREATE TRIGGER IF NOT EXISTS
trg_share_observations_no_{operation.lower()} "
  src\migrations\runner.py:1656:                f"BEFORE {operation} ON canonical_share_observations "
  src\migrations\runner.py:1700:        connection.exec_driver_sql("DROP TRIGGER IF EXISTS
trg_template_version_immutable")
  src\migrations\runner.py:1701:        connection.exec_driver_sql(
> src\migrations\runner.py:1702:            "CREATE TRIGGER trg_template_version_immutable BEFORE UPDATE ON
company_table_template_version WHEN "
  src\migrations\runner.py:1703:            "OLD.template_id!=NEW.template_id OR
OLD.version_number!=NEW.version_number OR "
  src\migrations\runner.py:1704:            "OLD.version_label!=NEW.version_label OR
OLD.source_workbook_sha256!=NEW.source_workbook_sha256 OR "
  src\migrations\runner.py:1705:            "OLD.template_sha256!=NEW.template_sha256 OR
OLD.template_schema_version!=NEW.template_schema_version OR "
  src\migrations\runner.py:1710:            "BEGIN SELECT RAISE(ABORT,'TEMPLATE_VERSION_IMMUTABLE'); END"
  src\migrations\runner.py:1711:        )
> src\migrations\runner.py:1712:        for operation in ("INSERT", "UPDATE"):
  src\migrations\runner.py:1713:            connection.exec_driver_sql(
  src\migrations\runner.py:1714:                f"CREATE TRIGGER IF NOT EXISTS
trg_template_node_parent_{operation.lower()} "
  src\migrations\runner.py:1715:                f"BEFORE {operation} ON template_layout_node WHEN NEW.parent_node_id
IS NOT NULL AND NOT EXISTS ("
  src\migrations\runner.py:1733:        for table, condition in (("template_node_range", "NEW.range_role='HEADER'"),
  src\migrations\runner.py:1734:                                 ("template_column_slot", "1=1")):
> src\migrations\runner.py:1735:            for operation in ("INSERT", "UPDATE"):
  src\migrations\runner.py:1736:                connection.exec_driver_sql(
  src\migrations\runner.py:1737:                    f"CREATE TRIGGER IF NOT EXISTS
trg_{table}_no_local_inherited_{operation.lower()} "
  src\migrations\runner.py:1738:                    f"BEFORE {operation} ON {table} WHEN {condition} AND EXISTS ("
  src\migrations\runner.py:1741:                )
  src\migrations\runner.py:1742:        ddl = (
> src\migrations\runner.py:1743:            "CREATE TRIGGER IF NOT EXISTS trg_template_parent_bounds_update "
> src\migrations\runner.py:1744:            "BEFORE UPDATE ON template_layout_node WHEN NEW.node_kind='TABLE' AND
EXISTS ("
  src\migrations\runner.py:1745:            "SELECT 1 FROM template_layout_node c WHERE c.parent_node_id=OLD.node_id "
  src\migrations\runner.py:1746:            "AND c.node_kind='SUBTABLE' AND (c.min_row<NEW.min_row OR
c.max_row>NEW.max_row "
  src\migrations\runner.py:1747:            "OR c.min_column<NEW.min_column OR c.max_column>NEW.max_column)) "
  src\migrations\runner.py:1752:            "AND NOT (s.end_row<NEW.start_row OR s.start_row>NEW.end_row)) "
  src\migrations\runner.py:1753:            "BEGIN SELECT RAISE(ABORT,'TEMPLATE_SPAN_OVERLAP'); END",
> src\migrations\runner.py:1754:            "CREATE TRIGGER IF NOT EXISTS trg_template_span_no_overlap_update "
> src\migrations\runner.py:1755:            "BEFORE UPDATE ON template_extraction_span WHEN EXISTS (SELECT 1 FROM
template_extraction_span s "
  src\migrations\runner.py:1756:            "WHERE s.span_id!=OLD.span_id AND s.node_id=NEW.node_id AND
s.source_column_index=NEW.source_column_index "
  src\migrations\runner.py:1757:            "AND NOT (s.end_row<NEW.start_row OR s.start_row>NEW.end_row)) "
  src\migrations\runner.py:1758:            "BEGIN SELECT RAISE(ABORT,'TEMPLATE_SPAN_OVERLAP'); END",
  src\migrations\runner.py:1760:        for statement in ddl:
  src\migrations\runner.py:1761:            connection.exec_driver_sql(statement)
> src\migrations\runner.py:1762:        for operation in ("INSERT", "UPDATE"):
  src\migrations\runner.py:1763:            connection.exec_driver_sql(
  src\migrations\runner.py:1764:                f"CREATE TRIGGER IF NOT EXISTS
trg_template_span_body_{operation.lower()} "
  src\migrations\runner.py:1765:                f"BEFORE {operation} ON template_extraction_span WHEN NOT EXISTS ("
  src\migrations\runner.py:1793:            raise RuntimeError("TEMPLATE_CATALOG_SCHEMA_INCOMPLETE")
  src\migrations\runner.py:1794:
> src\migrations\runner.py:1795:        for operation in ("INSERT", "UPDATE"):
  src\migrations\runner.py:1796:            exclude = "" if operation == "INSERT" else "AND s.span_id!=OLD.span_id "
  src\migrations\runner.py:1797:            connection.exec_driver_sql(
  src\migrations\runner.py:1798:                f"CREATE TRIGGER IF NOT EXISTS
trg_template_span_cross_node_{operation.lower()} "
  src\migrations\runner.py:1809:
  src\migrations\runner.py:1810:        connection.exec_driver_sql(
> src\migrations\runner.py:1811:            "CREATE TRIGGER IF NOT EXISTS trg_template_body_range_update_guard "
> src\migrations\runner.py:1812:            "BEFORE UPDATE ON template_node_range WHEN OLD.range_role='BODY' AND
EXISTS ("
  src\migrations\runner.py:1813:            "SELECT 1 FROM template_extraction_span s WHERE s.node_id=OLD.node_id AND
NOT ("
  src\migrations\runner.py:1814:            "(NEW.range_role='BODY' AND NEW.node_id=s.node_id AND
NEW.min_row<=s.start_row AND NEW.max_row>=s.end_row "
  src\migrations\runner.py:1815:            "AND NEW.min_column<=s.source_column_index AND
NEW.max_column>=s.source_column_index) OR EXISTS ("
  src\migrations\runner.py:1829:        )
  src\migrations\runner.py:1830:
> src\migrations\runner.py:1831:        for operation in ("UPDATE", "DELETE"):
  src\migrations\runner.py:1832:            mutation = ("((NEW.node_id=OLD.node_id AND
NEW.source_column_index=OLD.source_column_index) OR EXISTS ("
  src\migrations\runner.py:1833:                        "SELECT 1 FROM template_column_slot replacement WHERE
replacement.node_id=OLD.node_id "
  src\migrations\runner.py:1834:                        "AND replacement.source_column_index=OLD.source_column_index "
> src\migrations\runner.py:1835:                        "AND replacement.column_slot_id!=OLD.column_slot_id))" if
operation == "UPDATE"
  src\migrations\runner.py:1836:                        else "EXISTS (SELECT 1 FROM template_column_slot replacement
WHERE replacement.node_id=OLD.node_id "
  src\migrations\runner.py:1837:                             "AND
replacement.source_column_index=OLD.source_column_index "
  src\migrations\runner.py:1838:                             "AND replacement.column_slot_id!=OLD.column_slot_id)")
  src\migrations\runner.py:1849:
  src\migrations\runner.py:1850:        connection.exec_driver_sql(
> src\migrations\runner.py:1851:            "CREATE TRIGGER IF NOT EXISTS trg_template_header_binding_update_guard "
> src\migrations\runner.py:1852:            "BEFORE UPDATE ON template_header_binding WHEN EXISTS ("
  src\migrations\runner.py:1853:            "SELECT 1 FROM template_extraction_span s JOIN template_layout_node n ON
n.node_id=NEW.node_id "
  src\migrations\runner.py:1854:            "WHERE s.node_id=NEW.node_id AND NOT ("
  src\migrations\runner.py:1855:            "(NEW.binding_mode='OWN' AND NEW.source_node_id IS NULL AND EXISTS ("
  src\migrations\runner.py:1879:        connection.execute(text("CREATE UNIQUE INDEX IF NOT EXISTS
uq_company_codal_symbol ON companies(codal_symbol) WHERE codal_symbol IS NOT NULL"))
  src\migrations\runner.py:1880:    connection.execute(text(
> src\migrations\runner.py:1881:        "CREATE TABLE IF NOT EXISTS canonical_approvals ("
  src\migrations\runner.py:1882:        "approval_id INTEGER PRIMARY KEY, approval_ref VARCHAR(200) NOT NULL UNIQUE, "
  src\migrations\runner.py:1883:        "approval_kind VARCHAR(40) NOT NULL, external_identity VARCHAR(200) NOT NULL, "
  src\migrations\runner.py:1884:        "is_active BOOLEAN NOT NULL DEFAULT 1, "
  src\migrations\runner.py:1899:        raise RuntimeError("Migration 10 currently supports the repository's SQLite
schema only.")
  src\migrations\runner.py:1900:    tables = set(inspect(connection).get_table_names())
> src\migrations\runner.py:1901:    required = {"market_daily", "fx_rates", "fx_conversion_rules",
"canonical_approvals", "canonical_fact_provenance"}
  src\migrations\runner.py:1902:    if not required.issubset(tables):
  src\migrations\runner.py:1903:        raise RuntimeError("Migration 10 requires the completed v9 canonical/Market/FX
schema.")
  src\migrations\runner.py:1904:
  src\migrations\runner.py:1906:        duplicate_market = connection.execute(text(
  src\migrations\runner.py:1907:            "SELECT COUNT(*) FROM (SELECT company_id, jalali_year, jalali_month,
jalali_day "
> src\migrations\runner.py:1908:            "FROM market_daily WHERE jalali_year IS NOT NULL AND jalali_month IS NOT
NULL AND jalali_day IS NOT NULL "
  src\migrations\runner.py:1909:            "GROUP BY company_id, jalali_year, jalali_month, jalali_day HAVING
COUNT(*) > 1)"
  src\migrations\runner.py:1910:        )).scalar_one()
  src\migrations\runner.py:1911:        duplicate_fx = connection.execute(text(
  src\migrations\runner.py:1912:            "SELECT COUNT(*) FROM (SELECT jalali_year, jalali_month, jalali_day,
currency_from, currency_to, rate_type "
> src\migrations\runner.py:1913:            "FROM fx_rates WHERE jalali_year IS NOT NULL AND jalali_month IS NOT NULL
AND jalali_day IS NOT NULL "
  src\migrations\runner.py:1914:            "GROUP BY jalali_year, jalali_month, jalali_day, currency_from,
currency_to, rate_type HAVING COUNT(*) > 1)"
  src\migrations\runner.py:1915:        )).scalar_one()
  src\migrations\runner.py:1916:        if duplicate_market or duplicate_fx:
  src\migrations\runner.py:1917:            raise RuntimeError("Cannot enforce Jalali uniqueness: duplicate
MarketDaily or FX natural keys exist.")
> src\migrations\runner.py:1918:        for table_name in ("market_daily", "fx_rates"):
  src\migrations\runner.py:1919:            partial = connection.execute(text(
  src\migrations\runner.py:1920:                f'SELECT COUNT(*) FROM "{table_name}" WHERE '
  src\migrations\runner.py:1921:                "(jalali_year IS NOT NULL OR jalali_month IS NOT NULL OR jalali_day IS
NOT NULL) AND "
  src\migrations\runner.py:1925:                raise RuntimeError(f"Cannot enforce Jalali identity completeness:
partial date exists in {table_name}.")
  src\migrations\runner.py:1926:
> src\migrations\runner.py:1927:        _sqlite_rebuild_rate_type_check(connection, "fx_rates")
  src\migrations\runner.py:1928:        _sqlite_rebuild_rate_type_check(connection, "fx_conversion_rules")
  src\migrations\runner.py:1929:        approval_columns = {item["name"] for item in
inspect(connection).get_columns("canonical_approvals")}
  src\migrations\runner.py:1930:        if "scope_json" not in approval_columns:
  src\migrations\runner.py:1935:
  src\migrations\runner.py:1936:        connection.exec_driver_sql(
> src\migrations\runner.py:1937:            "CREATE UNIQUE INDEX IF NOT EXISTS uq_market_daily_jalali_identity "
> src\migrations\runner.py:1938:            "ON market_daily(company_id, jalali_year, jalali_month, jalali_day) "
  src\migrations\runner.py:1939:            "WHERE jalali_year IS NOT NULL AND jalali_month IS NOT NULL AND jalali_day
IS NOT NULL"
  src\migrations\runner.py:1940:        )
  src\migrations\runner.py:1941:        connection.exec_driver_sql(
  src\migrations\runner.py:1942:            "CREATE UNIQUE INDEX IF NOT EXISTS uq_fx_jalali_identity "
> src\migrations\runner.py:1943:            "ON fx_rates(jalali_year, jalali_month, jalali_day, currency_from,
currency_to, rate_type) "
  src\migrations\runner.py:1944:            "WHERE jalali_year IS NOT NULL AND jalali_month IS NOT NULL AND jalali_day
IS NOT NULL"
  src\migrations\runner.py:1945:        )
> src\migrations\runner.py:1946:        for table_name, prefix in (("market_daily", "market"), ("fx_rates", "fx")):
> src\migrations\runner.py:1947:            for operation in ("INSERT", "UPDATE"):
  src\migrations\runner.py:1948:                trigger = f"trg_{prefix}_jalali_identity_{operation.lower()}_complete"
  src\migrations\runner.py:1949:                connection.exec_driver_sql(
  src\migrations\runner.py:1950:                    f'CREATE TRIGGER IF NOT EXISTS "{trigger}" BEFORE {operation} ON
"{table_name}" '
  src\migrations\runner.py:1965:            "derived_fact_id", "normalized_fact_id", "derived_input_fact_id",
"input_role",
  src\migrations\runner.py:1966:        },
> src\migrations\runner.py:1967:        "market_daily": {"jalali_year", "jalali_month", "jalali_day"},
> src\migrations\runner.py:1968:        "fx_rates": {"jalali_year", "jalali_month", "jalali_day"},
  src\migrations\runner.py:1969:        "canonical_financial_periods": {
  src\migrations\runner.py:1970:            "start_year", "start_month", "start_day", "end_year", "end_month",
"end_day",
  src\migrations\runner.py:1971:        },
  src\migrations\runner.py:1994:
  src\migrations\runner.py:1995:    date_specs = (
> src\migrations\runner.py:1996:        ("market_daily", ("jalali_year", "jalali_month", "jalali_day"), True),
> src\migrations\runner.py:1997:        ("fx_rates", ("jalali_year", "jalali_month", "jalali_day"), True),
  src\migrations\runner.py:1998:        ("canonical_financial_periods", ("start_year", "start_month", "start_day"),
False),
  src\migrations\runner.py:1999:        ("canonical_financial_periods", ("end_year", "end_month", "end_day"), False),
  src\migrations\runner.py:2000:        ("canonical_share_observations", ("effective_jalali_year",
"effective_jalali_month", "effective_jalali_day"), False),
  src\migrations\runner.py:2057:        # Optional Market/FX tuples may be wholly absent; partial tuples are invalid.
  src\migrations\runner.py:2058:        for table, prefix, cols in (
> src\migrations\runner.py:2059:            ("market_daily", "market", ("jalali_year", "jalali_month", "jalali_day")),
> src\migrations\runner.py:2060:            ("fx_rates", "fx", ("jalali_year", "jalali_month", "jalali_day")),
  src\migrations\runner.py:2061:            ("canonical_financial_periods", "canonical_period_start", ("start_year",
"start_month", "start_day")),
  src\migrations\runner.py:2062:            ("canonical_financial_periods", "canonical_period_end", ("end_year",
"end_month", "end_day")),
  src\migrations\runner.py:2063:            ("canonical_share_observations", "share_effective",
("effective_jalali_year", "effective_jalali_month", "effective_jalali_day")),
  src\migrations\runner.py:2067:            valid = _sqlite_jalali_date_valid(y, m, d)
  src\migrations\runner.py:2068:            trigger_when = f"NOT ({valid})"
> src\migrations\runner.py:2069:            if table in {"market_daily", "fx_rates"}:
  src\migrations\runner.py:2070:                trigger_when = (
  src\migrations\runner.py:2071:                    f"NOT ({y} IS NULL AND {m} IS NULL AND {d} IS NULL) AND NOT
({valid})"
  src\migrations\runner.py:2072:                )
> src\migrations\runner.py:2073:            for operation in ("INSERT", "UPDATE"):
  src\migrations\runner.py:2074:                trigger = f"trg_{prefix}_jalali_valid_{operation.lower()}"
  src\migrations\runner.py:2075:                connection.exec_driver_sql(
  src\migrations\runner.py:2076:                    f'CREATE TRIGGER IF NOT EXISTS "{trigger}" BEFORE {operation} ON
"{table}" '
  src\migrations\runner.py:2085:        )
  src\migrations\runner.py:2086:        connection.exec_driver_sql(
> src\migrations\runner.py:2087:            "CREATE TRIGGER IF NOT EXISTS trg_canonical_period_date_order_update "
> src\migrations\runner.py:2088:            "BEFORE UPDATE ON canonical_financial_periods WHEN "
  src\migrations\runner.py:2089:            "(NEW.start_year, NEW.start_month, NEW.start_day) > (NEW.end_year,
NEW.end_month, NEW.end_day) "
  src\migrations\runner.py:2090:            "BEGIN SELECT RAISE(ABORT, 'INVALID_JALALI_PERIOD_ORDER'); END"
  src\migrations\runner.py:2091:        )
  src\migrations\runner.py:2131:                "REFERENCES company_table_template_version(template_version_id) ON
DELETE RESTRICT"
  src\migrations\runner.py:2132:            )
> src\migrations\runner.py:2133:        for operation in ("INSERT", "UPDATE"):
  src\migrations\runner.py:2134:            connection.exec_driver_sql(
  src\migrations\runner.py:2135:                f"CREATE TRIGGER IF NOT EXISTS
trg_canonical_report_type_{operation.lower()} "
  src\migrations\runner.py:2136:                f"BEFORE {operation} ON canonical_reports WHEN NOT EXISTS "
  src\migrations\runner.py:2140:        connection.exec_driver_sql(
  src\migrations\runner.py:2141:            "CREATE TRIGGER IF NOT EXISTS trg_template_identity_immutable "
> src\migrations\runner.py:2142:            "BEFORE UPDATE ON company_table_template BEGIN SELECT
RAISE(ABORT,'TEMPLATE_IDENTITY_IMMUTABLE'); END"
  src\migrations\runner.py:2143:        )
  src\migrations\runner.py:2144:        connection.exec_driver_sql(
  src\migrations\runner.py:2145:            "CREATE TRIGGER IF NOT EXISTS trg_template_identity_delete_guard "
  src\migrations\runner.py:2151:        )
  src\migrations\runner.py:2152:        connection.exec_driver_sql(
> src\migrations\runner.py:2153:            "CREATE TRIGGER IF NOT EXISTS trg_canonical_report_type_update_guard "
> src\migrations\runner.py:2154:            "BEFORE UPDATE ON canonical_report_types BEGIN SELECT
RAISE(ABORT,'CANONICAL_REPORT_TYPE_IMMUTABLE'); END"
  src\migrations\runner.py:2155:        )
  src\migrations\runner.py:2156:        connection.exec_driver_sql(
  src\migrations\runner.py:2157:            "CREATE TRIGGER IF NOT EXISTS trg_template_version_delete_guard "
  src\migrations\runner.py:2160:        connection.exec_driver_sql(
  src\migrations\runner.py:2161:            "CREATE TRIGGER IF NOT EXISTS trg_template_version_immutable "
> src\migrations\runner.py:2162:            "BEFORE UPDATE ON company_table_template_version WHEN "
  src\migrations\runner.py:2163:            "OLD.template_id!=NEW.template_id OR
OLD.version_number!=NEW.version_number OR "
  src\migrations\runner.py:2164:            "OLD.version_label!=NEW.version_label OR
OLD.source_workbook_sha256!=NEW.source_workbook_sha256 OR "
  src\migrations\runner.py:2165:            "OLD.template_sha256!=NEW.template_sha256 OR
OLD.template_schema_version!=NEW.template_schema_version OR "
  src\migrations\runner.py:2172:        connection.exec_driver_sql(
  src\migrations\runner.py:2173:            "CREATE TRIGGER IF NOT EXISTS trg_template_version_lifecycle_transition "
> src\migrations\runner.py:2174:            "BEFORE UPDATE ON company_table_template_version WHEN NOT "
  src\migrations\runner.py:2175:            "((OLD.status='DRAFT' AND NEW.status IN ('APPROVED','RETIRED')) OR "
  src\migrations\runner.py:2176:            "(OLD.status='APPROVED' AND NEW.status='RETIRED')) "
  src\migrations\runner.py:2177:            "BEGIN SELECT RAISE(ABORT,'TEMPLATE_LIFECYCLE_TRANSITION_INVALID'); END"
  src\migrations\runner.py:2179:        connection.exec_driver_sql(
  src\migrations\runner.py:2180:            "CREATE TRIGGER IF NOT EXISTS trg_template_version_approval_guard "
> src\migrations\runner.py:2181:            "BEFORE UPDATE ON company_table_template_version WHEN OLD.status='DRAFT'
AND NEW.status='APPROVED' AND NOT EXISTS ("
  src\migrations\runner.py:2182:            "SELECT 1 FROM canonical_approvals a JOIN company_table_template t ON
t.template_id=NEW.template_id "
  src\migrations\runner.py:2183:            "JOIN companies c ON c.company_id=t.company_id "
  src\migrations\runner.py:2184:            "JOIN canonical_identity_bindings b ON b.internal_id=c.company_id AND
b.identity_kind='company' AND b.is_active=1 "
  src\migrations\runner.py:2205:            "BEGIN SELECT RAISE(ABORT,'TEMPLATE_SUPERSESSION_INVALID'); END"
  src\migrations\runner.py:2206:        )
> src\migrations\runner.py:2207:        for operation in ("INSERT", "UPDATE"):
  src\migrations\runner.py:2208:            connection.exec_driver_sql(
  src\migrations\runner.py:2209:                f"CREATE TRIGGER IF NOT EXISTS
trg_template_node_parent_{operation.lower()} "
  src\migrations\runner.py:2210:                f"BEFORE {operation} ON template_layout_node WHEN NEW.parent_node_id
IS NOT NULL AND NOT EXISTS ("
  src\migrations\runner.py:2216:                "BEGIN SELECT RAISE(ABORT,'TEMPLATE_NODE_PARENT_INVALID'); END"
  src\migrations\runner.py:2217:            )
> src\migrations\runner.py:2218:        for operation in ("INSERT", "UPDATE"):
  src\migrations\runner.py:2219:            connection.exec_driver_sql(
  src\migrations\runner.py:2220:                f"CREATE TRIGGER IF NOT EXISTS
trg_template_header_binding_{operation.lower()} "
  src\migrations\runner.py:2221:                f"BEFORE {operation} ON template_header_binding WHEN
NEW.binding_mode='INHERIT' AND (NOT EXISTS ("
  src\migrations\runner.py:2232:            ("template_column_slot", "1=1"),
  src\migrations\runner.py:2233:        ):
> src\migrations\runner.py:2234:            for operation in ("INSERT", "UPDATE"):
  src\migrations\runner.py:2235:                connection.exec_driver_sql(
  src\migrations\runner.py:2236:                    f"CREATE TRIGGER IF NOT EXISTS
trg_{table}_no_local_inherited_{operation.lower()} "
  src\migrations\runner.py:2237:                    f"BEFORE {operation} ON {table} WHEN {condition} AND EXISTS ("
  src\migrations\runner.py:2249:            ("template_extraction_span", "SELECT 1 FROM template_layout_node n JOIN
company_table_template_version v ON v.template_version_id=n.template_version_id WHERE n.node_id=NEW.node_id AND
v.status!='DRAFT'"),
  src\migrations\runner.py:2250:        ):
> src\migrations\runner.py:2251:            for operation in ("INSERT", "UPDATE", "DELETE"):
  src\migrations\runner.py:2252:                ref = "OLD" if operation == "DELETE" else "NEW"
  src\migrations\runner.py:2253:                predicate = lookup.replace("NEW.", f"{ref}.")
  src\migrations\runner.py:2254:                when = f"EXISTS ({predicate})"
> src\migrations\runner.py:2255:                if operation == "UPDATE":
  src\migrations\runner.py:2256:                    when += f" OR EXISTS ({lookup.replace('NEW.', 'OLD.')})"
  src\migrations\runner.py:2257:                connection.exec_driver_sql(
  src\migrations\runner.py:2258:                    f"CREATE TRIGGER IF NOT EXISTS
trg_{table}_draft_only_{operation.lower()} "
  src\migrations\runner.py:2279:        "VARCHAR(60)",
  src\migrations\runner.py:2280:    )
> src\migrations\runner.py:2281:    # Preserve historical NULL markers, but prevent any new or updated fact
  src\migrations\runner.py:2282:    # from entering storage without a policy consistent with its Metric type.
  src\migrations\runner.py:2283:    monetary = "BANK_MONETARY_MILLION_RIAL_TO_RIAL_V1"
  src\migrations\runner.py:2284:    non_monetary = "BANK_NON_MONETARY_NO_SCALE_V1"
  src\migrations\runner.py:2285:    non_monetary_types =
"'PER_SHARE_IRR','PERCENTAGE','SHARES','SHARE_COUNT','COUNT','TRADE_COUNT'"
  src\migrations\runner.py:2286:    if True:
> src\migrations\runner.py:2287:        for operation in ("INSERT", "UPDATE"):
  src\migrations\runner.py:2288:            trigger = f"trg_canonical_fact_conversion_policy_{operation.lower()}"
  src\migrations\runner.py:2289:            connection.exec_driver_sql(
  src\migrations\runner.py:2290:                f'CREATE TRIGGER IF NOT EXISTS "{trigger}" BEFORE {operation} '
  src\migrations\runner.py:2351:        name: ddl
  src\migrations\runner.py:2352:        for table, predicate_parts, code in guard_specs
> src\migrations\runner.py:2353:        for operation in ("INSERT", "UPDATE")
  src\migrations\runner.py:2354:        for name, ddl in (trigger_ddl(table, operation, predicate_parts, code),)
  src\migrations\runner.py:2355:    }
  src\migrations\runner.py:2356:
  src\migrations\runner.py:2560:        quoted = ", ".join(_quote_sqlite_identifier(c) for c in cols)
  src\migrations\runner.py:2561:        connection.exec_driver_sql(
> src\migrations\runner.py:2562:            f'INSERT INTO "{temp}" ({quoted}) SELECT {quoted} FROM "{table}"'
  src\migrations\runner.py:2563:        )
  src\migrations\runner.py:2564:        connection.exec_driver_sql(f'DROP TABLE "{table}"')
  src\migrations\runner.py:2565:        connection.exec_driver_sql(f'ALTER TABLE "{temp}" RENAME TO "{table}"')
  src\migrations\runner.py:2590:            ).scalar_one_or_none()
  src\migrations\runner.py:2591:            preserved_sequence = max(int(sequence_value), int(current_sequence or 0))
> src\migrations\runner.py:2592:            updated_sequence = connection.exec_driver_sql(
> src\migrations\runner.py:2593:                "UPDATE sqlite_sequence SET seq=? WHERE name=?",
  src\migrations\runner.py:2594:                (preserved_sequence, table),
  src\migrations\runner.py:2595:            )
> src\migrations\runner.py:2596:            if updated_sequence.rowcount == 0:
  src\migrations\runner.py:2597:                connection.exec_driver_sql(
> src\migrations\runner.py:2598:                    "INSERT INTO sqlite_sequence(name,seq) VALUES (?,?)",
  src\migrations\runner.py:2599:                    (table, preserved_sequence),
  src\migrations\runner.py:2600:                )
  src\migrations\runner.py:2601:
  src\migrations\runner.py:2768:    if connection.dialect.name != "sqlite":
  src\migrations\runner.py:2769:        raise RuntimeError("MARKET_CSV_SOURCE_COLUMNS_UNSUPPORTED_DIALECT")
> src\migrations\runner.py:2770:    if "market_daily" not in set(inspect(connection).get_table_names()):
  src\migrations\runner.py:2771:        raise RuntimeError("MARKET_CSV_SOURCE_COLUMNS_SCHEMA_INCOMPLETE")
> src\migrations\runner.py:2772:    columns = {column["name"] for column in
inspect(connection).get_columns("market_daily")}
  src\migrations\runner.py:2773:    if "source_jalali_date" not in columns:
> src\migrations\runner.py:2774:        connection.exec_driver_sql("ALTER TABLE market_daily ADD COLUMN
source_jalali_date VARCHAR(20)")
  src\migrations\runner.py:2775:    if "source_ticker" not in columns:
> src\migrations\runner.py:2776:        connection.exec_driver_sql("ALTER TABLE market_daily ADD COLUMN source_ticker
VARCHAR(100)")
  src\migrations\runner.py:2777:    if "source_name" not in columns:
> src\migrations\runner.py:2778:        connection.exec_driver_sql("ALTER TABLE market_daily ADD COLUMN source_name
VARCHAR(200)")
> src\migrations\runner.py:2779:    actual = {column["name"] for column in
inspect(connection).get_columns("market_daily")}
  src\migrations\runner.py:2780:    if not {"open_price", "high_price", "low_price", "close_price", "volume", "value",
  src\migrations\runner.py:2781:            "trade_count", "source_jalali_date", "source_ticker", "source_name",
  src\migrations\runner.py:2782:            "jalali_year", "jalali_month",
  src\migrations\runner.py:2787:
  src\migrations\runner.py:2788:def _apply_market_correction_workflow_connection(connection: Connection) -> None:
> src\migrations\runner.py:2789:    """Install append-only Market correction audit and exact-payload update guards."""
  src\migrations\runner.py:2790:    if connection.dialect.name != "sqlite":
  src\migrations\runner.py:2791:        raise RuntimeError("MARKET_CORRECTION_WORKFLOW_UNSUPPORTED_DIALECT")
> src\migrations\runner.py:2792:    if not {"market_daily",
"companies"}.issubset(set(inspect(connection).get_table_names())):
  src\migrations\runner.py:2793:        raise RuntimeError("MARKET_CORRECTION_PREREQUISITE_SCHEMA_INCOMPLETE")
  src\migrations\runner.py:2794:    Base.metadata.create_all(bind=connection, tables=[
> src\migrations\runner.py:2795:        Base.metadata.tables["market_daily_corrections"],
  src\migrations\runner.py:2796:    ])
  src\migrations\runner.py:2797:    payload_columns = tuple(sorted((
  src\migrations\runner.py:2798:        "open_price", "high_price", "low_price", "close_price", "adjusted_close",
  src\migrations\runner.py:2808:    connection.exec_driver_sql(
  src\migrations\runner.py:2809:        "CREATE TRIGGER IF NOT EXISTS trg_market_correction_audit_insert_guard "
> src\migrations\runner.py:2810:        "BEFORE INSERT ON market_daily_corrections WHEN "
  src\migrations\runner.py:2811:        "NEW.reason IS NULL OR length(trim(NEW.reason))=0 OR length(NEW.reason)>500 OR
"
  src\migrations\runner.py:2812:        "NEW.authorized_actor IS NULL OR length(trim(NEW.authorized_actor))=0 OR
length(NEW.authorized_actor)>120 OR "
  src\migrations\runner.py:2813:        "NEW.prior_payload_json IS NULL OR NEW.corrected_payload_json IS NULL OR "
  src\migrations\runner.py:2814:        "NEW.recorded_at IS NOT CURRENT_TIMESTAMP OR "
  src\migrations\runner.py:2815:        "NEW.prior_payload_json=NEW.corrected_payload_json OR NOT EXISTS ("
> src\migrations\runner.py:2816:        "SELECT 1 FROM market_daily m WHERE m.market_data_id=NEW.market_data_id "
  src\migrations\runner.py:2817:        f"AND NEW.prior_payload_json={payload('m')}) "
  src\migrations\runner.py:2818:        "BEGIN SELECT RAISE(ABORT,'MARKET_CORRECTION_AUDIT_INVALID'); END"
  src\migrations\runner.py:2819:    )
  src\migrations\runner.py:2820:    connection.exec_driver_sql(
> src\migrations\runner.py:2821:        "CREATE TRIGGER IF NOT EXISTS trg_market_daily_identity_immutable "
> src\migrations\runner.py:2822:        "BEFORE UPDATE ON market_daily WHEN "
  src\migrations\runner.py:2823:        "OLD.market_data_id!=NEW.market_data_id OR OLD.company_id!=NEW.company_id OR "
  src\migrations\runner.py:2824:        "OLD.trade_date IS NOT NEW.trade_date OR OLD.jalali_year IS NOT
NEW.jalali_year OR "
  src\migrations\runner.py:2825:        "OLD.jalali_month IS NOT NEW.jalali_month OR OLD.jalali_day IS NOT
NEW.jalali_day "
  src\migrations\runner.py:2827:    )
  src\migrations\runner.py:2828:    connection.exec_driver_sql(
> src\migrations\runner.py:2829:        "CREATE TRIGGER IF NOT EXISTS trg_market_daily_correction_required "
> src\migrations\runner.py:2830:        "BEFORE UPDATE ON market_daily WHEN "
  src\migrations\runner.py:2831:        f"{payload('OLD')}!={payload('NEW')} AND NOT EXISTS ("
> src\migrations\runner.py:2832:        "SELECT 1 FROM market_daily_corrections c WHERE
c.market_data_id=OLD.market_data_id "
  src\migrations\runner.py:2833:        f"AND c.prior_payload_json={payload('OLD')} "
  src\migrations\runner.py:2834:        f"AND c.corrected_payload_json={payload('NEW')}) "
  src\migrations\runner.py:2835:        "BEGIN SELECT RAISE(ABORT,'MARKET_CORRECTION_REQUIRED'); END"
  src\migrations\runner.py:2836:    )
> src\migrations\runner.py:2837:    for operation in ("UPDATE", "DELETE"):
  src\migrations\runner.py:2838:        connection.exec_driver_sql(
> src\migrations\runner.py:2839:            f"CREATE TRIGGER IF NOT EXISTS
trg_market_daily_corrections_no_{operation.lower()} "
> src\migrations\runner.py:2840:            f"BEFORE {operation} ON market_daily_corrections "
  src\migrations\runner.py:2841:            "BEGIN SELECT RAISE(ABORT,'MARKET_CORRECTION_AUDIT_APPEND_ONLY'); END"
  src\migrations\runner.py:2842:        )
  src\migrations\runner.py:2843:    required = {"correction_id", "market_data_id", "prior_payload_json",
  src\migrations\runner.py:2844:                "corrected_payload_json", "reason", "authorized_actor", "recorded_at"}
  src\migrations\runner.py:2845:    actual = {column["name"] for column in inspect(connection).get_columns(
> src\migrations\runner.py:2846:        "market_daily_corrections"
  src\migrations\runner.py:2847:    )}
  src\migrations\runner.py:2848:    if not required.issubset(actual):
  src\migrations\runner.py:2849:        raise RuntimeError("MARKET_CORRECTION_SCHEMA_MISMATCH")
  src\migrations\runner.py:2874:    trigger_ddl = (
  src\migrations\runner.py:2875:        ("trg_feed_profile_identity_immutable",
> src\migrations\runner.py:2876:         "CREATE TRIGGER trg_feed_profile_identity_immutable BEFORE UPDATE ON
feed_profiles "
  src\migrations\runner.py:2877:         "BEGIN SELECT RAISE(ABORT,'FEED_PROFILE_IDENTITY_IMMUTABLE'); END"),
  src\migrations\runner.py:2878:        ("trg_feed_profile_identity_no_delete",
  src\migrations\runner.py:2879:         "CREATE TRIGGER trg_feed_profile_identity_no_delete BEFORE DELETE ON
feed_profiles "
  src\migrations\runner.py:2885:         "BEGIN SELECT RAISE(ABORT,'FEED_PROFILE_VERSION_MUST_START_DRAFT'); END"),
  src\migrations\runner.py:2886:        ("trg_feed_profile_version_status_transition_guard",
> src\migrations\runner.py:2887:         "CREATE TRIGGER trg_feed_profile_version_status_transition_guard BEFORE
UPDATE OF status ON feed_profile_versions "
  src\migrations\runner.py:2888:         "WHEN OLD.status='DRAFT' AND NEW.status NOT IN ('DRAFT','APPROVED') "
  src\migrations\runner.py:2889:         "BEGIN SELECT RAISE(ABORT,'FEED_PROFILE_INVALID_STATUS_TRANSITION'); END"),
  src\migrations\runner.py:2890:        ("trg_feed_profile_version_delete_guard",
  src\migrations\runner.py:2891:         "CREATE TRIGGER trg_feed_profile_version_delete_guard BEFORE DELETE ON
feed_profile_versions "
  src\migrations\runner.py:2892:         "WHEN OLD.status!='DRAFT' BEGIN SELECT
RAISE(ABORT,'FEED_PROFILE_VERSION_IMMUTABLE'); END"),
> src\migrations\runner.py:2893:        ("trg_feed_profile_version_update_guard",
> src\migrations\runner.py:2894:         "CREATE TRIGGER trg_feed_profile_version_update_guard BEFORE UPDATE ON
feed_profile_versions "
  src\migrations\runner.py:2895:         "WHEN OLD.status!='DRAFT' AND NOT (OLD.status='APPROVED' AND
NEW.status='RETIRED' "
  src\migrations\runner.py:2896:         "AND NEW.feed_profile_id=OLD.feed_profile_id AND
NEW.version_number=OLD.version_number "
  src\migrations\runner.py:2897:         "AND NEW.config_schema_version=OLD.config_schema_version AND
NEW.config_sha256=OLD.config_sha256 "
  src\migrations\runner.py:2903:         "BEGIN SELECT RAISE(ABORT,'FEED_PROFILE_VERSION_IMMUTABLE'); END"),
  src\migrations\runner.py:2904:        ("trg_feed_profile_version_approval_guard",
> src\migrations\runner.py:2905:         "CREATE TRIGGER trg_feed_profile_version_approval_guard BEFORE UPDATE OF
status ON feed_profile_versions "
  src\migrations\runner.py:2906:         "WHEN OLD.status='DRAFT' AND NEW.status='APPROVED' AND ("
  src\migrations\runner.py:2907:         "NEW.approval_ref IS NULL OR NEW.approved_by IS NULL OR
length(trim(NEW.approved_by)) NOT BETWEEN 1 AND 120 "
  src\migrations\runner.py:2908:         "OR NEW.approved_at IS NULL OR NOT EXISTS (SELECT 1 FROM canonical_approvals
a "
  src\migrations\runner.py:2927:         "AND v.status='DRAFT' AND p.domain='MARKET' AND p.company_id=NEW.company_id) "
  src\migrations\runner.py:2928:         "BEGIN SELECT RAISE(ABORT,'FEED_PROFILE_CONFIG_NOT_DRAFT_MARKET'); END"),
> src\migrations\runner.py:2929:        ("trg_feed_market_config_update_guard",
> src\migrations\runner.py:2930:         "CREATE TRIGGER trg_feed_market_config_update_guard BEFORE UPDATE ON
feed_profile_market_config "
  src\migrations\runner.py:2931:         "WHEN NOT EXISTS (SELECT 1 FROM feed_profile_versions v WHERE "
  src\migrations\runner.py:2932:         "v.feed_profile_version_id=OLD.feed_profile_version_id AND v.status='DRAFT' "
  src\migrations\runner.py:2933:         "AND NEW.feed_profile_version_id=OLD.feed_profile_version_id AND EXISTS ("
  src\migrations\runner.py:2946:         "AND v.status='DRAFT' AND p.domain='FX') "
  src\migrations\runner.py:2947:         "BEGIN SELECT RAISE(ABORT,'FEED_PROFILE_CONFIG_NOT_DRAFT_FX'); END"),
> src\migrations\runner.py:2948:        ("trg_feed_fx_config_update_guard",
> src\migrations\runner.py:2949:         "CREATE TRIGGER trg_feed_fx_config_update_guard BEFORE UPDATE ON
feed_profile_fx_config "
  src\migrations\runner.py:2950:         "WHEN NOT EXISTS (SELECT 1 FROM feed_profile_versions v WHERE "
  src\migrations\runner.py:2951:         "v.feed_profile_version_id=OLD.feed_profile_version_id AND v.status='DRAFT' "
  src\migrations\runner.py:2952:         "AND NEW.feed_profile_version_id=OLD.feed_profile_version_id) "
  src\migrations\runner.py:2968:         "AND ((NEW.source='OHLC' AND p.domain='MARKET') OR (NEW.source='FX' AND
p.domain='FX'))) "
  src\migrations\runner.py:2969:         "BEGIN SELECT
RAISE(ABORT,'INGESTION_FEED_PROFILE_NOT_APPROVED_OR_DOMAIN_MISMATCH'); END"),
> src\migrations\runner.py:2970:        ("trg_ingestion_run_profile_update_guard",
> src\migrations\runner.py:2971:         "CREATE TRIGGER trg_ingestion_run_profile_update_guard BEFORE UPDATE OF
feed_profile_version_id, source ON ingestion_runs "
  src\migrations\runner.py:2972:         "WHEN NEW.feed_profile_version_id IS NOT NULL AND NOT EXISTS ("
  src\migrations\runner.py:2973:         "SELECT 1 FROM feed_profile_versions v JOIN feed_profiles p ON
p.feed_profile_id=v.feed_profile_id "
  src\migrations\runner.py:2974:         "WHERE v.feed_profile_version_id=NEW.feed_profile_version_id AND
v.status='APPROVED' "
  src\migrations\runner.py:3090:    """Create append-only history for approved Industry catalog seed definitions."""
  src\migrations\runner.py:3091:    connection.execute(text(
> src\migrations\runner.py:3092:        "CREATE TABLE IF NOT EXISTS industry_catalog_seed_history ("
  src\migrations\runner.py:3093:        "seed_version INTEGER PRIMARY KEY CHECK (seed_version > 0), "
  src\migrations\runner.py:3094:        "catalog_name VARCHAR(100) NOT NULL, "
  src\migrations\runner.py:3095:        "definition_sha256 VARCHAR(64) NOT NULL "
  src\migrations\runner.py:3098:    ))
  src\migrations\runner.py:3099:    connection.execute(text(
> src\migrations\runner.py:3100:        "CREATE TRIGGER IF NOT EXISTS trg_industry_catalog_seed_history_no_update "
> src\migrations\runner.py:3101:        "BEFORE UPDATE ON industry_catalog_seed_history "
  src\migrations\runner.py:3102:        "BEGIN SELECT RAISE(ABORT, 'INDUSTRY_SEED_HISTORY_IMMUTABLE'); END"
  src\migrations\runner.py:3103:    ))
  src\migrations\runner.py:3104:    connection.execute(text(
  src\migrations\runner.py:3136:        "SELECT name, sql FROM sqlite_master WHERE type='trigger' "
  src\migrations\runner.py:3137:        "AND name IN ("
> src\migrations\runner.py:3138:        "'trg_industry_catalog_seed_history_no_update', "
  src\migrations\runner.py:3139:        "'trg_industry_catalog_seed_history_no_delete', "
  src\migrations\runner.py:3140:        "'trg_industry_catalog_seed_history_monotonic_insert'"
  src\migrations\runner.py:3141:        ")"
  src\migrations\runner.py:3143:    trigger_sql = {row["name"]: " ".join((row["sql"] or "").upper().split()) for row
in trigger_rows}
  src\migrations\runner.py:3144:    expected_trigger_fragments = {
> src\migrations\runner.py:3145:        "trg_industry_catalog_seed_history_no_update": (
> src\migrations\runner.py:3146:            "BEFORE UPDATE ON INDUSTRY_CATALOG_SEED_HISTORY",
  src\migrations\runner.py:3147:            "INDUSTRY_SEED_HISTORY_IMMUTABLE",
  src\migrations\runner.py:3148:        ),
  src\migrations\runner.py:3149:        "trg_industry_catalog_seed_history_no_delete": (
  src\migrations\runner.py:3179:        "user_id", "username", "display_name", "password_salt", "password_hash",
  src\migrations\runner.py:3180:        "role", "is_active", "failed_login_attempts", "locked_until",
> src\migrations\runner.py:3181:        "created_at", "updated_at", "last_login_at",
  src\migrations\runner.py:3182:    }
  src\migrations\runner.py:3183:    if not required_users.issubset(user_columns):
  src\migrations\runner.py:3184:        raise RuntimeError("APPLICATION_AUTH_SCHEMA_MISMATCH")
  src\migrations\runner.py:3191:    connection.exec_driver_sql(
  src\migrations\runner.py:3192:        "CREATE TRIGGER IF NOT EXISTS trg_application_user_identity_immutable "
> src\migrations\runner.py:3193:        "BEFORE UPDATE OF username, display_name, password_salt, created_at ON
application_users "
  src\migrations\runner.py:3194:        "BEGIN SELECT RAISE(ABORT,'APPLICATION_USER_IDENTITY_IMMUTABLE'); END"
  src\migrations\runner.py:3195:    )
  src\migrations\runner.py:3196:    connection.exec_driver_sql(
  src\migrations\runner.py:3200:    )
  src\migrations\runner.py:3201:    connection.exec_driver_sql(
> src\migrations\runner.py:3202:        "CREATE TRIGGER IF NOT EXISTS trg_application_session_update_guard "
> src\migrations\runner.py:3203:        "BEFORE UPDATE ON application_sessions WHEN "
  src\migrations\runner.py:3204:        "NEW.session_id!=OLD.session_id OR NEW.user_id!=OLD.user_id "
  src\migrations\runner.py:3205:        "OR NEW.token_sha256!=OLD.token_sha256 OR NEW.created_at!=OLD.created_at "
  src\migrations\runner.py:3206:        "OR NEW.expires_at!=OLD.expires_at OR OLD.revoked_at IS NOT NULL "
  src\migrations\runner.py:3222:        Migration(3, "normalized_fact_multi_source_provenance",
apply_connection=_apply_normalized_provenance_schema_connection),
  src\migrations\runner.py:3223:        Migration(4, "one_current_report_version",
apply_connection=_apply_report_current_version_index_connection),
> src\migrations\runner.py:3224:        Migration(5, "market_daily_jalali_components",
apply_connection=_apply_market_daily_jalali_components_connection),
> src\migrations\runner.py:3225:        Migration(6, "fx_rates_jalali_components",
apply_connection=_apply_fx_rates_jalali_components_connection),
  src\migrations\runner.py:3226:        Migration(7, "forecast_version_repository",
apply_connection=_apply_forecast_version_repository_connection),
  src\migrations\runner.py:3227:        Migration(8, "remove_forecast_output_persistence",
apply_connection=_apply_remove_forecast_output_persistence_connection),
  src\migrations\runner.py:3228:        Migration(9, "canonical_jalali_excel_writer",
apply_connection=_apply_canonical_jalali_excel_schema_connection),
  src\migrations\runner.py:3242:        Migration(23, "versioned_feed_profile_catalog",
apply_connection=_apply_feed_profile_catalog_connection),
  src\migrations\runner.py:3243:        Migration(24, "market_csv_source_columns",
apply_connection=_apply_market_csv_source_columns_connection),
> src\migrations\runner.py:3244:        Migration(25, "market_daily_correction_workflow",
apply_connection=_apply_market_correction_workflow_connection),
  src\migrations\runner.py:3245:        Migration(26, "application_user_authentication",
apply_connection=_apply_application_authentication_connection),
  src\migrations\runner.py:3246:        Migration(27, "historical_share_effective_dates_before_onboarding",
apply_connection=_apply_historical_share_effective_dates_connection),
  src\migrations\runner.py:3247:    )
  src\migrations\runner.py:3267:        Migration(24, "versioned_feed_profile_catalog_after_legacy_v9",
apply_connection=_apply_feed_profile_catalog_connection),
  src\migrations\runner.py:3268:        Migration(25, "market_csv_source_columns_after_legacy_v9",
apply_connection=_apply_market_csv_source_columns_connection),
> src\migrations\runner.py:3269:        Migration(26, "market_daily_correction_workflow_after_legacy_v9",
apply_connection=_apply_market_correction_workflow_connection),
  src\migrations\runner.py:3270:        Migration(27, "application_user_authentication_after_legacy_v9",
apply_connection=_apply_application_authentication_connection),
  src\migrations\runner.py:3271:        Migration(28,
"historical_share_effective_dates_before_onboarding_after_legacy_v9",
apply_connection=_apply_historical_share_effective_dates_connection),
  src\migrations\runner.py:3272:    )
  src\migrations\runner.py:3295:        }
  src\migrations\runner.py:3296:        expected_names[9] = "codal_excel_source_metadata"
> src\migrations\runner.py:3297:        expected_names.update({
  src\migrations\runner.py:3298:            migration.version: migration.name
  src\migrations\runner.py:3299:            for migration in _legacy_v9_recovery_migration_list()
  src\migrations\runner.py:3300:        })
  src\models\application_session.py:1:"""Revocable local desktop authentication sessions."""
> src\models\application_session.py:2:from sqlalchemy import Column, DateTime, ForeignKey, Integer, String, text
  src\models\application_session.py:3:from src.core.database import Base
  src\models\application_session.py:4:
  src\models\application_session.py:5:
  src\models\application_session.py:9:    session_id = Column(Integer, primary_key=True, autoincrement=True)
  src\models\application_session.py:10:    user_id = Column(
> src\models\application_session.py:11:        Integer, ForeignKey("application_users.user_id", ondelete="RESTRICT"),
  src\models\application_session.py:12:        nullable=False, index=True,
  src\models\application_session.py:13:    )
  src\models\application_session.py:14:    token_sha256 = Column(String(64), nullable=False, unique=True)
  src\models\application_user.py:1:"""Local application accounts for the desktop Analyzer client."""
> src\models\application_user.py:2:from sqlalchemy import Boolean, CheckConstraint, Column, DateTime, Integer, String,
text
  src\models\application_user.py:3:from src.core.database import Base
  src\models\application_user.py:4:
  src\models\application_user.py:5:
  src\models\application_user.py:7:    __tablename__ = "application_users"
  src\models\application_user.py:8:    __table_args__ = (
> src\models\application_user.py:9:        CheckConstraint("role IN ('ADMIN','MARKET_APPROVER','VIEWER')",
  src\models\application_user.py:10:                        name="ck_application_user_role"),
> src\models\application_user.py:11:        CheckConstraint("length(trim(username)) BETWEEN 3 AND 80",
  src\models\application_user.py:12:                        name="ck_application_user_username"),
> src\models\application_user.py:13:        CheckConstraint("length(password_salt) >= 16 AND length(password_hash) =
64",
  src\models\application_user.py:14:                        name="ck_application_user_password_material"),
  src\models\application_user.py:15:    )
  src\models\application_user.py:16:
  src\models\application_user.py:25:    locked_until = Column(DateTime, nullable=True)
  src\models\application_user.py:26:    created_at = Column(DateTime, nullable=False,
server_default=text("CURRENT_TIMESTAMP"))
> src\models\application_user.py:27:    updated_at = Column(DateTime, nullable=False,
server_default=text("CURRENT_TIMESTAMP"))
  src\models\application_user.py:28:    last_login_at = Column(DateTime, nullable=True)
> src\models\audit.py:1:from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
  src\models\audit.py:2:from datetime import datetime, timezone
  src\models\audit.py:3:from src.core.database import Base
  src\models\audit.py:4:
  src\models\audit.py:16:    feed_profile_version_id = Column(
  src\models\audit.py:17:        Integer,
> src\models\audit.py:18:        ForeignKey("feed_profile_versions.feed_profile_version_id", ondelete="RESTRICT"),
  src\models\audit.py:19:        nullable=True,
  src\models\audit.py:20:    )
  src\models\audit.py:21:    started_at = Column(DateTime, nullable=False, default=_utc_now_naive)
  src\models\audit.py:24:    records_found = Column(Integer, default=0)
  src\models\audit.py:25:    records_inserted = Column(Integer, default=0)
> src\models\audit.py:26:    records_updated = Column(Integer, default=0)
  src\models\audit.py:27:    records_failed = Column(Integer, default=0)
  src\models\audit.py:28:    error_log = Column(String, nullable=True)
  src\models\canonical.py:7:
  src\models\canonical.py:8:from sqlalchemy import (
> src\models\canonical.py:9:    BigInteger, Boolean, CheckConstraint, Column, DateTime, ForeignKey,
  src\models\canonical.py:10:    Integer, String, Text, UniqueConstraint, text,
  src\models\canonical.py:11:)
  src\models\canonical.py:12:
  src\models\canonical.py:35:    external_identity = Column(String(200), nullable=False)
  src\models\canonical.py:36:    internal_id = Column(Integer, nullable=False)
> src\models\canonical.py:37:    approval_ref = Column(String(200), ForeignKey("canonical_approvals.approval_ref"),
nullable=False)
  src\models\canonical.py:38:    is_active = Column(Boolean, nullable=False, default=True)
  src\models\canonical.py:39:    __table_args__ = (UniqueConstraint("identity_kind", "external_identity",
name="uq_canonical_binding_external"),)
  src\models\canonical.py:40:
  src\models\canonical.py:43:    """Explicit company fiscal-year start; absence means unknown/fail-closed."""
  src\models\canonical.py:44:    __tablename__ = "canonical_company_fiscal_calendars"
> src\models\canonical.py:45:    company_id = Column(Integer, ForeignKey("companies.company_id", ondelete="CASCADE"),
primary_key=True)
  src\models\canonical.py:46:    fiscal_year_start_month = Column(Integer, nullable=False)
  src\models\canonical.py:47:    source_identity = Column(String(200), nullable=False)
> src\models\canonical.py:48:    approval_ref = Column(String(200), ForeignKey("canonical_approvals.approval_ref"),
nullable=False)
> src\models\canonical.py:49:    __table_args__ = (CheckConstraint("fiscal_year_start_month BETWEEN 1 AND 12",
name="chk_canonical_fiscal_start_month"),)
  src\models\canonical.py:50:
  src\models\canonical.py:51:
  src\models\canonical.py:52:class CanonicalIngestionAudit(Base):
  src\models\canonical.py:53:    __tablename__ = "canonical_ingestion_audits"
> src\models\canonical.py:54:    ingestion_id = Column(Integer, ForeignKey("ingestion_runs.ingestion_id",
ondelete="CASCADE"), primary_key=True)
  src\models\canonical.py:55:    records_accepted = Column(Integer, nullable=False, default=0)
  src\models\canonical.py:56:    records_duplicate = Column(Integer, nullable=False, default=0)
  src\models\canonical.py:57:    records_rejected = Column(Integer, nullable=False, default=0)
  src\models\canonical.py:58:    error_code = Column(String(80), nullable=True)
  src\models\canonical.py:59:    __table_args__ = (
> src\models\canonical.py:60:        CheckConstraint("records_accepted >= 0 AND records_duplicate >= 0 AND
records_rejected >= 0", name="chk_canonical_audit_counts"),
  src\models\canonical.py:61:    )
  src\models\canonical.py:62:
  src\models\canonical.py:63:
  src\models\canonical.py:66:    canonical_report_id = Column(Integer, primary_key=True, autoincrement=True)
  src\models\canonical.py:67:    external_report_id = Column(String(200), nullable=False, unique=True)
> src\models\canonical.py:68:    company_id = Column(Integer, ForeignKey("companies.company_id"), nullable=False)
  src\models\canonical.py:69:    report_type_id = Column(String(200), nullable=False)
  src\models\canonical.py:70:    title = Column(String(300), nullable=False)
  src\models\canonical.py:71:    created_at = Column(DateTime, nullable=False, default=_utc_now_naive)
  src\models\canonical.py:75:    __tablename__ = "canonical_report_versions"
  src\models\canonical.py:76:    canonical_report_version_id = Column(Integer, primary_key=True, autoincrement=True)
> src\models\canonical.py:77:    canonical_report_id = Column(Integer,
ForeignKey("canonical_reports.canonical_report_id"), nullable=False)
  src\models\canonical.py:78:    external_version_id = Column(String(200), nullable=False, unique=True)
  src\models\canonical.py:79:    version_number = Column(Integer, nullable=False)
  src\models\canonical.py:80:    publication_datetime = Column(DateTime, nullable=False)
  src\models\canonical.py:81:    is_audited = Column(Boolean, nullable=False)
  src\models\canonical.py:82:    is_restated = Column(Boolean, nullable=False)
> src\models\canonical.py:83:    scenario_approval_ref = Column(String(200),
ForeignKey("canonical_approvals.approval_ref"), nullable=False)
  src\models\canonical.py:84:    source_identity = Column(String(200), nullable=False)
  src\models\canonical.py:85:    revision_identity = Column(String(200), nullable=False)
  src\models\canonical.py:86:    source_artifact_sha256 = Column(String(64), nullable=False)
  src\models\canonical.py:87:    extraction_standard_id = Column(String(200), nullable=False)
> src\models\canonical.py:88:    extraction_standard_approval_ref = Column(String(200),
ForeignKey("canonical_approvals.approval_ref"), nullable=False)
  src\models\canonical.py:89:    template_id = Column(String(200), nullable=False)
  src\models\canonical.py:90:    template_version = Column(String(100), nullable=False)
  src\models\canonical.py:91:    template_sha256 = Column(String(64), nullable=False)
> src\models\canonical.py:92:    template_approval_ref = Column(String(200),
ForeignKey("canonical_approvals.approval_ref"), nullable=False)
> src\models\canonical.py:93:    template_version_id = Column(Integer,
ForeignKey("company_table_template_version.template_version_id", ondelete="RESTRICT"), nullable=True)
  src\models\canonical.py:94:    extraction_owner = Column(String(200), nullable=False)
> src\models\canonical.py:95:    supersedes_version_id = Column(Integer,
ForeignKey("canonical_report_versions.canonical_report_version_id"), nullable=True)
  src\models\canonical.py:96:    created_at = Column(DateTime, nullable=False, default=_utc_now_naive)
  src\models\canonical.py:97:    __table_args__ = (
  src\models\canonical.py:98:        UniqueConstraint("canonical_report_id", "version_number",
name="uq_canonical_report_version_number"),
  src\models\canonical.py:99:        UniqueConstraint("canonical_report_id", "source_identity", "revision_identity",
name="uq_canonical_source_revision"),
> src\models\canonical.py:100:        CheckConstraint("version_number > 0", name="chk_canonical_version_positive"),
  src\models\canonical.py:101:    )
  src\models\canonical.py:102:
  src\models\canonical.py:103:
  src\models\canonical.py:105:    __tablename__ = "canonical_financial_periods"
  src\models\canonical.py:106:    period_id = Column(Integer, primary_key=True, autoincrement=True)
> src\models\canonical.py:107:    company_id = Column(Integer, ForeignKey("companies.company_id"), nullable=False)
  src\models\canonical.py:108:    temporal_type = Column(String(10), nullable=False)
  src\models\canonical.py:109:    start_year = Column(Integer, nullable=False)
  src\models\canonical.py:110:    start_month = Column(Integer, nullable=False)
  src\models\canonical.py:116:    __table_args__ = (
  src\models\canonical.py:117:        UniqueConstraint("company_id", "temporal_type", "start_year", "start_month",
"start_day", "end_year", "end_month", "end_day", name="uq_canonical_period_identity"),
> src\models\canonical.py:118:        CheckConstraint("temporal_type IN ('INSTANT','DURATION')",
name="chk_canonical_period_temporal"),
> src\models\canonical.py:119:        CheckConstraint("start_year > 0 AND end_year > 0 AND start_month BETWEEN 1 AND
12 AND end_month BETWEEN 1 AND 12 AND start_day BETWEEN 1 AND 31 AND end_day BETWEEN 1 AND 31",
name="chk_canonical_period_components"),
> src\models\canonical.py:120:        CheckConstraint("start_year < end_year OR (start_year = end_year AND
(start_month < end_month OR (start_month = end_month AND start_day <= end_day)))", name="chk_canonical_period_order"),
> src\models\canonical.py:121:        CheckConstraint("(temporal_type = 'INSTANT' AND start_year = end_year AND
start_month = end_month AND start_day = end_day) OR (temporal_type = 'DURATION' AND (start_year < end_year OR
start_month < end_month OR start_day < end_day))", name="chk_canonical_period_range"),
> src\models\canonical.py:122:        CheckConstraint("months_length IS NULL OR months_length >= 0",
name="chk_canonical_period_months"),
> src\models\canonical.py:123:        CheckConstraint("(temporal_type = 'INSTANT' AND months_length IS NOT NULL AND
months_length = 0) OR (temporal_type = 'DURATION' AND (months_length IS NULL OR months_length > 0))",
name="chk_canonical_period_month_length_semantics"),
  src\models\canonical.py:124:    )
  src\models\canonical.py:125:
  src\models\canonical.py:126:
  src\models\canonical.py:134:    __tablename__ = "canonical_dimension_members"
  src\models\canonical.py:135:    member_id = Column(Integer, primary_key=True, autoincrement=True)
> src\models\canonical.py:136:    dimension_set_id = Column(Integer,
ForeignKey("canonical_dimension_sets.dimension_set_id", ondelete="CASCADE"), nullable=False)
  src\models\canonical.py:137:    dimension_id = Column(String(200), nullable=False)
  src\models\canonical.py:138:    dimension_value_id = Column(String(200), nullable=False)
> src\models\canonical.py:139:    dimension_approval_ref = Column(String(200),
ForeignKey("canonical_approvals.approval_ref"), nullable=False)
> src\models\canonical.py:140:    value_approval_ref = Column(String(200),
ForeignKey("canonical_approvals.approval_ref"), nullable=False)
  src\models\canonical.py:141:    __table_args__ = (UniqueConstraint("dimension_set_id", "dimension_id",
name="uq_canonical_dimension_member"),)
  src\models\canonical.py:142:
  src\models\canonical.py:143:
  src\models\canonical.py:145:    __tablename__ = "canonical_financial_facts"
  src\models\canonical.py:146:    fact_id = Column(Integer, primary_key=True, autoincrement=True)
> src\models\canonical.py:147:    report_version_id = Column(Integer,
ForeignKey("canonical_report_versions.canonical_report_version_id"), nullable=False)
> src\models\canonical.py:148:    period_id = Column(Integer, ForeignKey("canonical_financial_periods.period_id"),
nullable=False)
> src\models\canonical.py:149:    metric_id = Column(Integer, ForeignKey("financial_metrics.metric_id"),
nullable=False)
> src\models\canonical.py:150:    dimension_set_id = Column(Integer,
ForeignKey("canonical_dimension_sets.dimension_set_id"), nullable=False)
  src\models\canonical.py:151:    temporal_type = Column(String(10), nullable=False)
  src\models\canonical.py:152:    duration_basis = Column(String(12), nullable=True)
  src\models\canonical.py:153:    value_integer = Column(BigInteger, nullable=True)
  src\models\canonical.py:162:    __table_args__ = (
  src\models\canonical.py:163:        UniqueConstraint("report_version_id", "period_id", "metric_id",
"dimension_set_id", name="uq_canonical_fact_identity"),
> src\models\canonical.py:164:        CheckConstraint("(value_state = 'REPORTED_VALUE' AND value_integer IS NOT NULL)
OR (value_state = 'ZERO_FALLBACK' AND value_integer IS NOT NULL AND value_integer = 0) OR (value_state =
'REPORTED_NULL' AND value_integer IS NULL)", name="chk_canonical_fact_value_state"),
> src\models\canonical.py:165:        CheckConstraint("(value_state = 'ZERO_FALLBACK' AND value_origin =
'ZERO_FALLBACK') OR (value_state IN ('REPORTED_VALUE','REPORTED_NULL') AND value_origin = 'SOURCE_REPORTED')",
name="chk_canonical_fact_origin_state"),
> src\models\canonical.py:166:        CheckConstraint("temporal_type IN ('INSTANT','DURATION')",
name="chk_canonical_fact_temporal"),
> src\models\canonical.py:167:        CheckConstraint("(temporal_type = 'INSTANT' AND duration_basis IS NULL) OR
(temporal_type = 'DURATION' AND duration_basis IS NOT NULL AND duration_basis IN ('YTD','STANDALONE'))",
name="chk_canonical_fact_basis"),
> src\models\canonical.py:168:        CheckConstraint("value_origin IN ('SOURCE_REPORTED','ZERO_FALLBACK')",
name="chk_canonical_fact_origin"),
> src\models\canonical.py:169:        CheckConstraint("scenario IN ('ACTUAL','FORECAST','PLAN')",
name="chk_canonical_fact_scenario"),
  src\models\canonical.py:170:    )
  src\models\canonical.py:171:
  src\models\canonical.py:172:
  src\models\canonical.py:174:    __tablename__ = "canonical_fact_provenance"
  src\models\canonical.py:175:    provenance_id = Column(Integer, primary_key=True, autoincrement=True)
> src\models\canonical.py:176:    fact_id = Column(Integer, ForeignKey("canonical_financial_facts.fact_id",
ondelete="CASCADE"), nullable=False, unique=True)
  src\models\canonical.py:177:    source_identity = Column(String(200), nullable=False)
  src\models\canonical.py:178:    revision_identity = Column(String(200), nullable=False)
  src\models\canonical.py:179:    source_artifact_sha256 = Column(String(64), nullable=False)
  src\models\canonical_share.py:1:"""Append-only, company-total canonical share observations."""
  src\models\canonical_share.py:2:from sqlalchemy import (
> src\models\canonical_share.py:3:    BigInteger, CheckConstraint, Column, DateTime, ForeignKey, Index, Integer,
  src\models\canonical_share.py:4:    String, UniqueConstraint, text,
  src\models\canonical_share.py:5:)
  src\models\canonical_share.py:6:
  src\models\canonical_share.py:12:
  src\models\canonical_share.py:13:    share_observation_id = Column(Integer, primary_key=True, autoincrement=True)
> src\models\canonical_share.py:14:    company_id = Column(Integer, ForeignKey("companies.company_id",
ondelete="CASCADE"), nullable=False)
  src\models\canonical_share.py:15:    shares_outstanding = Column(BigInteger, nullable=False)
  src\models\canonical_share.py:16:    effective_jalali_year = Column(Integer, nullable=False)
  src\models\canonical_share.py:17:    effective_jalali_month = Column(Integer, nullable=False)
  src\models\canonical_share.py:25:    supersedes_observation_id = Column(
  src\models\canonical_share.py:26:        Integer,
> src\models\canonical_share.py:27:        ForeignKey("canonical_share_observations.share_observation_id"),
  src\models\canonical_share.py:28:        nullable=True,
  src\models\canonical_share.py:29:    )
  src\models\canonical_share.py:30:
  src\models\canonical_share.py:31:    __table_args__ = (
> src\models\canonical_share.py:32:        CheckConstraint("shares_outstanding >= 0",
name="chk_share_observation_nonnegative"),
> src\models\canonical_share.py:33:        CheckConstraint("effective_jalali_year > 0",
name="chk_share_observation_year"),
> src\models\canonical_share.py:34:        CheckConstraint("effective_jalali_month BETWEEN 1 AND 12",
name="chk_share_observation_month"),
> src\models\canonical_share.py:35:        CheckConstraint("effective_jalali_day BETWEEN 1 AND 31",
name="chk_share_observation_day"),
  src\models\canonical_share.py:36:        UniqueConstraint("supersedes_observation_id",
name="uq_share_observation_successor"),
  src\models\canonical_share.py:37:        Index(
  src\models\canonical_share.py:38:            "uq_share_observation_root_identity",
  src\models\canonical_share.py:48:    __tablename__ = "company_software_lifecycle"
  src\models\canonical_share.py:49:
> src\models\canonical_share.py:50:    company_id = Column(Integer, ForeignKey("companies.company_id",
ondelete="CASCADE"), primary_key=True)
  src\models\canonical_share.py:51:    software_use_start_jalali_year = Column(Integer, nullable=False)
  src\models\canonical_share.py:52:    software_use_start_jalali_month = Column(Integer, nullable=False)
  src\models\canonical_share.py:53:    software_use_start_jalali_day = Column(Integer, nullable=False)
  src\models\canonical_share.py:54:
  src\models\canonical_share.py:55:    __table_args__ = (
> src\models\canonical_share.py:56:        CheckConstraint("software_use_start_jalali_year > 0",
name="chk_software_start_year"),
> src\models\canonical_share.py:57:        CheckConstraint("software_use_start_jalali_month BETWEEN 1 AND 12",
name="chk_software_start_month"),
> src\models\canonical_share.py:58:        CheckConstraint("software_use_start_jalali_day BETWEEN 1 AND 31",
name="chk_software_start_day"),
  src\models\canonical_share.py:59:    )
> src\models\entity.py:1:from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey, Index, text,
CheckConstraint
  src\models\entity.py:2:from datetime import datetime, timezone
  src\models\entity.py:3:from src.core.database import Base
  src\models\entity.py:4:
  src\models\entity.py:15:    industry_code = Column(String(50), nullable=False, unique=True)
  src\models\entity.py:16:    industry_name = Column(String(150), nullable=False)
> src\models\entity.py:17:    parent_industry_id = Column(Integer, ForeignKey("industries.industry_id", ondelete="SET
NULL"), nullable=True)
  src\models\entity.py:18:
  src\models\entity.py:19:
  src\models\entity.py:20:class Company(Base):
  src\models\entity.py:34:    ticker = Column(String(50), nullable=False)
  src\models\entity.py:35:    company_name = Column(String(200), nullable=False)
> src\models\entity.py:36:    industry_id = Column(Integer, ForeignKey("industries.industry_id"), nullable=False)
  src\models\entity.py:37:    codal_symbol = Column(String(50), nullable=True)
  src\models\entity.py:38:    fiscal_year_end = Column(String(10), nullable=True)
  src\models\entity.py:39:    status = Column(String(30), nullable=False, default="ACTIVE")
  src\models\entity.py:47:    __tablename__ = "industry_catalog_seed_history"
  src\models\entity.py:48:    __table_args__ = (
> src\models\entity.py:49:        CheckConstraint("seed_version > 0",
name="ck_industry_seed_history_version_positive"),
> src\models\entity.py:50:        CheckConstraint("length(definition_sha256) = 64",
name="ck_industry_seed_history_hash_length"),
  src\models\entity.py:51:    )
  src\models\entity.py:52:
  src\models\entity.py:53:    seed_version = Column(Integer, primary_key=True)
  src\models\feed_profile.py:3:
  src\models\feed_profile.py:4:from sqlalchemy import (
> src\models\feed_profile.py:5:    Boolean, CheckConstraint, Column, DateTime, ForeignKey, Index,
  src\models\feed_profile.py:6:    Integer, String, Text, UniqueConstraint, text,
  src\models\feed_profile.py:7:)
  src\models\feed_profile.py:8:
  src\models\feed_profile.py:20:    domain = Column(String(16), nullable=False)
  src\models\feed_profile.py:21:    profile_key = Column(String(120), nullable=False)
> src\models\feed_profile.py:22:    company_id = Column(Integer, ForeignKey("companies.company_id",
ondelete="RESTRICT"), nullable=True)
  src\models\feed_profile.py:23:    created_at = Column(DateTime, nullable=False, default=_utc_now_naive)
  src\models\feed_profile.py:24:    created_by = Column(String(120), nullable=False)
  src\models\feed_profile.py:25:
  src\models\feed_profile.py:26:    __table_args__ = (
  src\models\feed_profile.py:27:        UniqueConstraint("domain", "profile_key", name="uq_feed_profile_domain_key"),
> src\models\feed_profile.py:28:        CheckConstraint("domain IN ('MARKET','FX')", name="chk_feed_profile_domain"),
> src\models\feed_profile.py:29:        CheckConstraint(
  src\models\feed_profile.py:30:            "(domain='MARKET' AND company_id IS NOT NULL) OR (domain='FX' AND
company_id IS NULL)",
  src\models\feed_profile.py:31:            name="chk_feed_profile_company_scope",
  src\models\feed_profile.py:32:        ),
  src\models\feed_profile.py:35:            sqlite_where=text("domain = 'MARKET'"),
  src\models\feed_profile.py:36:        ),
> src\models\feed_profile.py:37:        CheckConstraint("length(trim(profile_key)) BETWEEN 1 AND 120",
name="chk_feed_profile_key"),
> src\models\feed_profile.py:38:        CheckConstraint("length(trim(created_by)) BETWEEN 1 AND 120",
name="chk_feed_profile_created_by"),
  src\models\feed_profile.py:39:    )
  src\models\feed_profile.py:40:
  src\models\feed_profile.py:41:
  src\models\feed_profile.py:44:
  src\models\feed_profile.py:45:    feed_profile_version_id = Column(Integer, primary_key=True, autoincrement=True)
> src\models\feed_profile.py:46:    feed_profile_id = Column(Integer, ForeignKey("feed_profiles.feed_profile_id",
ondelete="RESTRICT"), nullable=False)
  src\models\feed_profile.py:47:    version_number = Column(Integer, nullable=False)
  src\models\feed_profile.py:48:    config_schema_version = Column(Integer, nullable=False, default=1,
server_default=text("1"))
  src\models\feed_profile.py:49:    config_sha256 = Column(String(64), nullable=False)
  src\models\feed_profile.py:50:    status = Column(String(12), nullable=False, default="DRAFT",
server_default=text("'DRAFT'"))
> src\models\feed_profile.py:51:    approval_ref = Column(String(200), ForeignKey("canonical_approvals.approval_ref",
ondelete="RESTRICT"), nullable=True)
  src\models\feed_profile.py:52:    approved_by = Column(String(120), nullable=True)
  src\models\feed_profile.py:53:    approved_at = Column(DateTime, nullable=True)
  src\models\feed_profile.py:54:    retired_by = Column(String(120), nullable=True)
  src\models\feed_profile.py:55:    retired_at = Column(DateTime, nullable=True)
> src\models\feed_profile.py:56:    supersedes_version_id = Column(Integer,
ForeignKey("feed_profile_versions.feed_profile_version_id", ondelete="RESTRICT"), nullable=True)
  src\models\feed_profile.py:57:    created_at = Column(DateTime, nullable=False, default=_utc_now_naive)
  src\models\feed_profile.py:58:    created_by = Column(String(120), nullable=False)
  src\models\feed_profile.py:59:
  src\models\feed_profile.py:61:        UniqueConstraint("feed_profile_id", "version_number",
name="uq_feed_profile_version_number"),
  src\models\feed_profile.py:62:        UniqueConstraint("feed_profile_id", "supersedes_version_id",
name="uq_feed_profile_single_successor"),
> src\models\feed_profile.py:63:        CheckConstraint("version_number > 0",
name="chk_feed_profile_version_positive"),
> src\models\feed_profile.py:64:        CheckConstraint("config_schema_version > 0",
name="chk_feed_profile_schema_version_positive"),
> src\models\feed_profile.py:65:        CheckConstraint("length(config_sha256) = 64",
name="chk_feed_profile_digest_length"),
> src\models\feed_profile.py:66:        CheckConstraint("status IN ('DRAFT','APPROVED','RETIRED')",
name="chk_feed_profile_version_status"),
> src\models\feed_profile.py:67:        CheckConstraint(
  src\models\feed_profile.py:68:            "(status='DRAFT' AND approval_ref IS NULL AND approved_by IS NULL AND
approved_at IS NULL AND retired_by IS NULL AND retired_at IS NULL) OR "
  src\models\feed_profile.py:69:            "(status='APPROVED' AND approval_ref IS NOT NULL AND approved_by IS NOT
NULL AND approved_at IS NOT NULL AND retired_by IS NULL AND retired_at IS NULL) OR "
  src\models\feed_profile.py:70:            "(status='RETIRED' AND approval_ref IS NOT NULL AND approved_by IS NOT
NULL AND approved_at IS NOT NULL AND retired_by IS NOT NULL AND retired_at IS NOT NULL)",
  src\models\feed_profile.py:82:
  src\models\feed_profile.py:83:    feed_profile_version_id = Column(
> src\models\feed_profile.py:84:        Integer, ForeignKey("feed_profile_versions.feed_profile_version_id",
ondelete="RESTRICT"),
  src\models\feed_profile.py:85:        primary_key=True,
  src\models\feed_profile.py:86:    )
> src\models\feed_profile.py:87:    company_id = Column(Integer, ForeignKey("companies.company_id",
ondelete="RESTRICT"), nullable=False)
  src\models\feed_profile.py:88:    ticker = Column(String(100), nullable=False)
  src\models\feed_profile.py:89:    market_identity = Column(String(80), nullable=False)
  src\models\feed_profile.py:90:    source_identity = Column(String(120), nullable=False)
  src\models\feed_profile.py:93:
  src\models\feed_profile.py:94:    __table_args__ = (
> src\models\feed_profile.py:95:        CheckConstraint("length(trim(ticker)) BETWEEN 1 AND 100",
name="chk_feed_market_ticker"),
> src\models\feed_profile.py:96:        CheckConstraint("length(trim(market_identity)) BETWEEN 1 AND 80",
name="chk_feed_market_identity"),
> src\models\feed_profile.py:97:        CheckConstraint("calendar = 'JALALI'", name="chk_feed_market_calendar"),
  src\models\feed_profile.py:98:    )
  src\models\feed_profile.py:99:
  src\models\feed_profile.py:100:
  src\models\feed_profile.py:103:
  src\models\feed_profile.py:104:    feed_profile_version_id = Column(
> src\models\feed_profile.py:105:        Integer, ForeignKey("feed_profile_versions.feed_profile_version_id",
ondelete="RESTRICT"),
  src\models\feed_profile.py:106:        primary_key=True,
  src\models\feed_profile.py:107:    )
  src\models\feed_profile.py:108:    source_identity = Column(String(120), nullable=False)
  src\models\feed_profile.py:118:
  src\models\feed_profile.py:119:    __table_args__ = (
> src\models\feed_profile.py:120:        CheckConstraint("rate_type IN ('FREE_MARKET','EXCHANGE_CENTER')",
name="chk_feed_fx_v1_rate_type"),
> src\models\feed_profile.py:121:        CheckConstraint("currency_from='USD' AND currency_to='IRR'",
name="chk_feed_fx_currency_pair"),
> src\models\feed_profile.py:122:        CheckConstraint("quote_side='SELL'", name="chk_feed_fx_quote_side"),
> src\models\feed_profile.py:123:        CheckConstraint(
  src\models\feed_profile.py:124:            "(rate_type='FREE_MARKET' AND input_unit='TOMAN' AND
canonical_unit='RIAL' AND multiplier=10) OR "
  src\models\feed_profile.py:125:            "(rate_type='EXCHANGE_CENTER' AND input_unit='RIAL' AND
canonical_unit='RIAL' AND multiplier=1)",
  src\models\feed_profile.py:126:            name="chk_feed_fx_conversion",
  src\models\feed_profile.py:127:        ),
> src\models\feed_profile.py:128:        CheckConstraint("calendar='JALALI'", name="chk_feed_fx_calendar"),
  src\models\feed_profile.py:129:    )
  src\models\forecast.py:7:
  src\models\forecast.py:8:from sqlalchemy import (
> src\models\forecast.py:9:    CheckConstraint,
  src\models\forecast.py:10:    Column,
  src\models\forecast.py:11:    DateTime,
> src\models\forecast.py:12:    ForeignKey,
  src\models\forecast.py:13:    Index,
  src\models\forecast.py:14:    Integer,
  src\models\forecast.py:15:    Numeric,
  src\models\forecast.py:46:
  src\models\forecast.py:47:    forecast_version_id = Column(Integer, primary_key=True, autoincrement=True)
> src\models\forecast.py:48:    company_id = Column(Integer, ForeignKey("companies.company_id"), nullable=False)
> src\models\forecast.py:49:    forecast_period_id = Column(Integer, ForeignKey("financial_periods.period_id"),
nullable=False)
  src\models\forecast.py:50:    forecast_horizon = Column(String(10), nullable=False)
  src\models\forecast.py:51:    scenario = Column(String(20), nullable=False)
  src\models\forecast.py:52:    version_number = Column(Integer, nullable=False)
  src\models\forecast.py:79:            name="uq_forecast_version",
  src\models\forecast.py:80:        ),
> src\models\forecast.py:81:        CheckConstraint("version_number >= 1", name="chk_forecast_version_number"),
> src\models\forecast.py:82:        CheckConstraint(
  src\models\forecast.py:83:            "forecast_horizon IN ('1M','3M','6M','12M')",
  src\models\forecast.py:84:            name="chk_forecast_horizon",
  src\models\forecast.py:85:        ),
> src\models\forecast.py:86:        CheckConstraint(
  src\models\forecast.py:87:            "scenario IN ('BEAR','BASE','BULL')",
  src\models\forecast.py:88:            name="chk_forecast_scenario",
  src\models\forecast.py:89:        ),
  src\models\forecast.py:106:    forecast_version_id = Column(
  src\models\forecast.py:107:        Integer,
> src\models\forecast.py:108:        ForeignKey("forecast_versions.forecast_version_id", ondelete="CASCADE"),
  src\models\forecast.py:109:        nullable=False,
  src\models\forecast.py:110:    )
  src\models\forecast.py:111:    fact_key = Column(String(200), nullable=False)
  src\models\forecast.py:112:    report_version_id = Column(
  src\models\forecast.py:113:        Integer,
> src\models\forecast.py:114:        ForeignKey("report_versions.report_version_id", ondelete="SET NULL"),
  src\models\forecast.py:115:        nullable=True,
  src\models\forecast.py:116:    )
  src\models\forecast.py:117:    available_at = Column(DateTime, nullable=True)
> src\models\fx.py:1:from sqlalchemy import Column, Integer, String, Date, Numeric, UniqueConstraint, CheckConstraint,
Index, text
  src\models\fx.py:2:from src.core.database import Base
  src\models\fx.py:3:
  src\models\fx.py:4:
  src\models\fx.py:5:class FXRate(Base):
> src\models\fx.py:6:    __tablename__ = "fx_rates"
  src\models\fx.py:7:
  src\models\fx.py:8:    fx_rate_id = Column(Integer, primary_key=True, autoincrement=True)
> src\models\fx.py:9:    # Gregorian Date retained for backward compatibility; NULL for Jalali-sourced rows (same
policy as market_daily.trade_date).
  src\models\fx.py:10:    rate_date = Column(Date, nullable=True)
> src\models\fx.py:11:    # Jalali components from source string only — no Jalali→Gregorian conversion (same as
CHANGE-005 / market_daily).
  src\models\fx.py:12:    jalali_year = Column(Integer, nullable=True)
  src\models\fx.py:13:    jalali_month = Column(Integer, nullable=True)  # 1..12
  src\models\fx.py:14:    jalali_day = Column(Integer, nullable=True)
  src\models\fx.py:21:    __table_args__ = (
  src\models\fx.py:22:        UniqueConstraint("rate_date", "currency_from", "currency_to", "rate_type",
name="uq_fx_rate"),
> src\models\fx.py:23:        CheckConstraint(
  src\models\fx.py:24:            "rate_type IN
('FREE_MARKET','EXCHANGE_CENTER','OPERATIONAL','OFFICIAL','ESTIMATED','MANUAL_OPERATOR')",
  src\models\fx.py:25:            name="chk_fx_rate_type",
  src\models\fx.py:26:        ),
> src\models\fx.py:27:        CheckConstraint(
  src\models\fx.py:28:            "jalali_month IS NULL OR (jalali_month >= 1 AND jalali_month <= 12)",
  src\models\fx.py:29:            name="chk_fx_jalali_month",
  src\models\fx.py:30:        ),
> src\models\fx.py:31:        CheckConstraint(
  src\models\fx.py:32:            "jalali_day IS NULL OR (jalali_day >= 1 AND jalali_day <= 31)",
  src\models\fx.py:33:            name="chk_fx_jalali_day",
  src\models\fx.py:34:        ),
> src\models\fx.py:35:        CheckConstraint(
  src\models\fx.py:36:            "(jalali_year IS NULL AND jalali_month IS NULL AND jalali_day IS NULL) OR "
  src\models\fx.py:37:            "(jalali_year IS NOT NULL AND jalali_month IS NOT NULL AND jalali_day IS NOT NULL)",
  src\models\fx.py:38:            name="chk_fx_jalali_identity_complete",
  src\models\fx.py:54:
  src\models\fx.py:55:    __table_args__ = (
> src\models\fx.py:56:        CheckConstraint(
  src\models\fx.py:57:            "metric_type IN ('FLOW','STOCK','MARKET_VALUE')",
  src\models\fx.py:58:            name="chk_fx_metric_type",
  src\models\fx.py:59:        ),
> src\models\fx.py:60:        CheckConstraint(
  src\models\fx.py:61:            "rate_type IN
('FREE_MARKET','EXCHANGE_CENTER','OPERATIONAL','OFFICIAL','ESTIMATED','MANUAL_OPERATOR')",
  src\models\fx.py:62:            name="chk_fx_rule_rate_type",
  src\models\fx.py:63:        ),
> src\models\market.py:1:from sqlalchemy import Column, Integer, Date, Numeric, ForeignKey, UniqueConstraint, String,
CheckConstraint, Index, text, DateTime
  src\models\market.py:2:from src.core.database import Base
  src\models\market.py:3:
  src\models\market.py:4:
  src\models\market.py:5:class MarketDaily(Base):
> src\models\market.py:6:    __tablename__ = "market_daily"
  src\models\market.py:7:
  src\models\market.py:8:    market_data_id = Column(Integer, primary_key=True, autoincrement=True)
> src\models\market.py:9:    company_id = Column(Integer, ForeignKey("companies.company_id"), nullable=False)
  src\models\market.py:10:    trade_date = Column(Date, nullable=True)  # retained for backward compatibility; may be
null for Jalali-sourced rows
  src\models\market.py:11:    # Jalali components (source calendar). Month is independent of year for cross-year
same-month analysis.
  src\models\market.py:12:    jalali_year = Column(Integer, nullable=True)
  src\models\market.py:28:    __table_args__ = (
  src\models\market.py:29:        UniqueConstraint("company_id", "trade_date", name="uq_company_trade_date"),
> src\models\market.py:30:        CheckConstraint(
  src\models\market.py:31:            "jalali_month IS NULL OR (jalali_month >= 1 AND jalali_month <= 12)",
  src\models\market.py:32:            name="chk_jalali_month",
  src\models\market.py:33:        ),
> src\models\market.py:34:        CheckConstraint(
  src\models\market.py:35:            "jalali_day IS NULL OR (jalali_day >= 1 AND jalali_day <= 31)",
  src\models\market.py:36:            name="chk_jalali_day",
  src\models\market.py:37:        ),
> src\models\market.py:38:        CheckConstraint(
  src\models\market.py:39:            "(jalali_year IS NULL AND jalali_month IS NULL AND jalali_day IS NULL) OR "
  src\models\market.py:40:            "(jalali_year IS NOT NULL AND jalali_month IS NOT NULL AND jalali_day IS NOT
NULL)",
  src\models\market.py:41:            name="chk_market_jalali_identity_complete",
  src\models\market.py:42:        ),
> src\models\market.py:43:        Index("uq_market_daily_jalali_identity", "company_id", "jalali_year",
"jalali_month", "jalali_day",
  src\models\market.py:44:              unique=True,
  src\models\market.py:45:              sqlite_where=text("jalali_year IS NOT NULL AND jalali_month IS NOT NULL AND
jalali_day IS NOT NULL")),
  src\models\market.py:46:    )
  src\models\market.py:50:    """Append-only audit record authorizing one exact MarketDaily payload correction."""
  src\models\market.py:51:
> src\models\market.py:52:    __tablename__ = "market_daily_corrections"
  src\models\market.py:53:
  src\models\market.py:54:    correction_id = Column(Integer, primary_key=True, autoincrement=True)
  src\models\market.py:55:    market_data_id = Column(
> src\models\market.py:56:        Integer, ForeignKey("market_daily.market_data_id", ondelete="RESTRICT"),
  src\models\market.py:57:        nullable=False, index=True,
  src\models\market.py:58:    )
  src\models\market.py:59:    prior_payload_json = Column(String, nullable=False)
  src\models\market.py:64:
  src\models\market.py:65:    __table_args__ = (
> src\models\market.py:66:        CheckConstraint("length(trim(reason)) > 0 AND length(reason) <= 500",
  src\models\market.py:67:                        name="chk_market_correction_reason"),
> src\models\market.py:68:        CheckConstraint("length(trim(authorized_actor)) > 0 AND length(authorized_actor) <=
120",
  src\models\market.py:69:                        name="chk_market_correction_actor"),
> src\models\market.py:70:        CheckConstraint("prior_payload_json != corrected_payload_json",
  src\models\market.py:71:                        name="chk_market_correction_changes_payload"),
  src\models\market.py:72:        UniqueConstraint("market_data_id", "prior_payload_json",
  src\models\market.py:73:                         name="uq_market_correction_prior_payload"),
  src\models\normalized.py:3:from sqlalchemy import (
  src\models\normalized.py:4:    Boolean,
> src\models\normalized.py:5:    CheckConstraint,
  src\models\normalized.py:6:    Column,
  src\models\normalized.py:7:    DateTime,
> src\models\normalized.py:8:    ForeignKey,
  src\models\normalized.py:9:    Integer,
  src\models\normalized.py:10:    Index,
  src\models\normalized.py:11:    Numeric,
  src\models\normalized.py:27:
  src\models\normalized.py:28:    raw_fact_id = Column(Integer, primary_key=True, autoincrement=True)
> src\models\normalized.py:29:    company_id = Column(Integer, ForeignKey("companies.company_id"), nullable=False)
> src\models\normalized.py:30:    report_version_id = Column(Integer, ForeignKey("report_versions.report_version_id"),
nullable=False)
> src\models\normalized.py:31:    period_id = Column(Integer, ForeignKey("financial_periods.period_id"),
nullable=False)
  src\models\normalized.py:32:    raw_item_name = Column(String(300), nullable=False)
  src\models\normalized.py:33:    raw_item_code = Column(String(100), nullable=True)
  src\models\normalized.py:34:    value = Column(Numeric(precision=30, scale=4), nullable=True)
  src\models\normalized.py:47:    metric_name = Column(String(200), nullable=False)
  src\models\normalized.py:48:    category = Column(String(50), nullable=False)
> src\models\normalized.py:49:    industry_id = Column(Integer, ForeignKey("industries.industry_id", ondelete="SET
NULL"), nullable=True)
  src\models\normalized.py:50:    statement_type = Column(String(30), nullable=True)
> src\models\normalized.py:51:    parent_metric_id = Column(Integer, ForeignKey("financial_metrics.metric_id",
ondelete="SET NULL"), nullable=True)
  src\models\normalized.py:52:    value_type = Column(String(30), nullable=False, default="CURRENCY_IRR")
  src\models\normalized.py:53:    flow_or_stock = Column(String(10), nullable=False)
  src\models\normalized.py:54:    sign_convention = Column(String(20), nullable=False, default="NATURAL")
  src\models\normalized.py:56:
  src\models\normalized.py:57:    __table_args__ = (
> src\models\normalized.py:58:        CheckConstraint("flow_or_stock IN ('FLOW','STOCK')",
name="chk_metric_flow_stock"),
> src\models\normalized.py:59:        CheckConstraint(
  src\models\normalized.py:60:            "statement_type IS NULL OR statement_type IN
('INCOME','BALANCE_SHEET','CASH_FLOW','EQUITY','GENERAL')",
  src\models\normalized.py:61:            name="chk_metric_statement_type",
  src\models\normalized.py:62:        ),
> src\models\normalized.py:63:        CheckConstraint(
  src\models\normalized.py:64:            "sign_convention IN ('NATURAL','EXPENSE_POSITIVE','EXPENSE_NEGATIVE')",
  src\models\normalized.py:65:            name="chk_metric_sign_convention",
  src\models\normalized.py:66:        ),
  src\models\normalized.py:86:
  src\models\normalized.py:87:    mapping_decision_id = Column(Integer, primary_key=True, autoincrement=True)
> src\models\normalized.py:88:    raw_fact_id = Column(Integer, ForeignKey("raw_financial_facts.raw_fact_id"),
nullable=False)
> src\models\normalized.py:89:    metric_id = Column(Integer, ForeignKey("financial_metrics.metric_id"), nullable=True)
> src\models\normalized.py:90:    mapping_rule_id = Column(Integer, ForeignKey("mapping_rules.mapping_rule_id"),
nullable=True)
  src\models\normalized.py:91:    mapping_method = Column(String(30), nullable=False)
  src\models\normalized.py:92:    confidence = Column(Numeric(precision=5, scale=2), nullable=True)
  src\models\normalized.py:93:    review_status = Column(String(20), nullable=False, default="REVIEW_REQUIRED")
  src\models\normalized.py:99:
  src\models\normalized.py:100:    __table_args__ = (
> src\models\normalized.py:101:        CheckConstraint(
  src\models\normalized.py:102:            "mapping_method IN
('TITLE_EXACT','ALIAS','PATTERN','POSITION','MANUAL','DERIVED')",
  src\models\normalized.py:103:            name="chk_mapping_method",
  src\models\normalized.py:104:        ),
> src\models\normalized.py:105:        CheckConstraint(
  src\models\normalized.py:106:            "review_status IN
('AUTO_MAPPED','REVIEW_REQUIRED','APPROVED','REJECTED','UNMAPPED')",
  src\models\normalized.py:107:            name="chk_mapping_review_status",
  src\models\normalized.py:108:        ),
> src\models\normalized.py:109:        CheckConstraint(
  src\models\normalized.py:110:            "composition_role IS NULL OR composition_role IN
('COMPONENT','SUBTOTAL','TOTAL','DISCLOSURE')",
  src\models\normalized.py:111:            name="chk_mapping_composition_role",
  src\models\normalized.py:112:        ),
> src\models\normalized.py:113:        CheckConstraint(
  src\models\normalized.py:114:            "confidence IS NULL OR (confidence >= 0 AND confidence <= 100)",
  src\models\normalized.py:115:            name="chk_mapping_confidence",
  src\models\normalized.py:116:        ),
  src\models\normalized.py:122:
  src\models\normalized.py:123:    fact_id = Column(Integer, primary_key=True, autoincrement=True)
> src\models\normalized.py:124:    company_id = Column(Integer, ForeignKey("companies.company_id"), nullable=False)
> src\models\normalized.py:125:    period_id = Column(Integer, ForeignKey("financial_periods.period_id"),
nullable=False)
> src\models\normalized.py:126:    metric_id = Column(Integer, ForeignKey("financial_metrics.metric_id"),
nullable=False)
> src\models\normalized.py:127:    raw_fact_id = Column(Integer, ForeignKey("raw_financial_facts.raw_fact_id"),
nullable=True)
> src\models\normalized.py:128:    mapping_decision_id = Column(Integer,
ForeignKey("mapping_decisions.mapping_decision_id"), nullable=True)
  src\models\normalized.py:129:    value_irr = Column(Numeric(precision=30, scale=4), nullable=True)
> src\models\normalized.py:130:    source_report_version_id = Column(Integer,
ForeignKey("report_versions.report_version_id"), nullable=False)
  src\models\normalized.py:131:    normalization_rule_id = Column(Integer, nullable=True)
  src\models\normalized.py:132:    quality_status = Column(String(20), nullable=False, default="VALID")
  src\models\normalized.py:133:
  src\models\normalized.py:137:            name="uq_normalized_fact",
  src\models\normalized.py:138:        ),
> src\models\normalized.py:139:        CheckConstraint(
  src\models\normalized.py:140:            "quality_status IN
('VALID','MISSING','ESTIMATED','RESTATED','SUSPICIOUS','UNMAPPED')",
  src\models\normalized.py:141:            name="chk_normalized_quality_status",
  src\models\normalized.py:142:        ),
  src\models\normalized.py:148:
  src\models\normalized.py:149:    derived_fact_id = Column(Integer, primary_key=True, autoincrement=True)
> src\models\normalized.py:150:    company_id = Column(Integer, ForeignKey("companies.company_id"), nullable=False)
> src\models\normalized.py:151:    period_id = Column(Integer, ForeignKey("financial_periods.period_id"),
nullable=False)
> src\models\normalized.py:152:    metric_id = Column(Integer, ForeignKey("financial_metrics.metric_id"),
nullable=False)
  src\models\normalized.py:153:    value_irr = Column(Numeric(precision=30, scale=4), nullable=True)
  src\models\normalized.py:154:    formula_code = Column(String(100), nullable=False)
  src\models\normalized.py:155:    formula_version = Column(String(30), nullable=False)
> src\models\normalized.py:156:    source_report_version_id = Column(Integer,
ForeignKey("report_versions.report_version_id"), nullable=False)
  src\models\normalized.py:157:    quality_status = Column(String(20), nullable=False, default="VALID")
  src\models\normalized.py:158:    data_cutoff_datetime = Column(DateTime, nullable=False)
  src\models\normalized.py:159:    calculated_at = Column(DateTime, nullable=False, default=_utc_now_naive)
  src\models\normalized.py:164:            "source_report_version_id", name="uq_derived_financial_fact",
  src\models\normalized.py:165:        ),
> src\models\normalized.py:166:        CheckConstraint(
  src\models\normalized.py:167:            "quality_status IN ('VALID','MISSING','ESTIMATED','SUSPICIOUS')",
  src\models\normalized.py:168:            name="chk_derived_quality_status",
  src\models\normalized.py:169:        ),
  src\models\normalized.py:175:
  src\models\normalized.py:176:    input_id = Column(Integer, primary_key=True, autoincrement=True)
> src\models\normalized.py:177:    derived_fact_id = Column(Integer,
ForeignKey("derived_financial_facts.derived_fact_id"), nullable=False)
> src\models\normalized.py:178:    normalized_fact_id = Column(Integer,
ForeignKey("normalized_financial_facts.fact_id"), nullable=True)
> src\models\normalized.py:179:    derived_input_fact_id = Column(Integer,
ForeignKey("derived_financial_facts.derived_fact_id"), nullable=True)
  src\models\normalized.py:180:    input_role = Column(String(100), nullable=False)
  src\models\normalized.py:181:
  src\models\normalized.py:182:    __table_args__ = (
> src\models\normalized.py:183:        CheckConstraint(
  src\models\normalized.py:184:            "(normalized_fact_id IS NOT NULL AND derived_input_fact_id IS NULL) OR "
  src\models\normalized.py:185:            "(normalized_fact_id IS NULL AND derived_input_fact_id IS NOT NULL)",
  src\models\normalized.py:186:            name="chk_derived_input_source",
> src\models\normalized_provenance.py:1:from sqlalchemy import CheckConstraint, Column, ForeignKey, Integer, String,
UniqueConstraint
  src\models\normalized_provenance.py:2:
  src\models\normalized_provenance.py:3:from src.core.database import Base
  src\models\normalized_provenance.py:4:
  src\models\normalized_provenance.py:12:    normalized_fact_id = Column(
  src\models\normalized_provenance.py:13:        Integer,
> src\models\normalized_provenance.py:14:        ForeignKey("normalized_financial_facts.fact_id"),
  src\models\normalized_provenance.py:15:        nullable=False,
  src\models\normalized_provenance.py:16:    )
  src\models\normalized_provenance.py:17:    raw_fact_id = Column(
  src\models\normalized_provenance.py:18:        Integer,
> src\models\normalized_provenance.py:19:        ForeignKey("raw_financial_facts.raw_fact_id"),
  src\models\normalized_provenance.py:20:        nullable=False,
  src\models\normalized_provenance.py:21:    )
  src\models\normalized_provenance.py:22:    mapping_decision_id = Column(
  src\models\normalized_provenance.py:23:        Integer,
> src\models\normalized_provenance.py:24:        ForeignKey("mapping_decisions.mapping_decision_id"),
  src\models\normalized_provenance.py:25:        nullable=False,
  src\models\normalized_provenance.py:26:    )
  src\models\normalized_provenance.py:27:    input_role = Column(String(20), nullable=False)
  src\models\normalized_provenance.py:28:
  src\models\normalized_provenance.py:29:    __table_args__ = (
> src\models\normalized_provenance.py:30:        CheckConstraint(
  src\models\normalized_provenance.py:31:            "input_role IN
('DIRECT','COMPONENT','TOTAL','SUBTOTAL','DISCLOSURE')",
  src\models\normalized_provenance.py:32:            name="chk_normalized_input_role",
  src\models\normalized_provenance.py:33:        ),
> src\models\period.py:1:from sqlalchemy import Column, Integer, String, Boolean, Date, CheckConstraint,
UniqueConstraint, ForeignKey
  src\models\period.py:2:from src.core.database import Base
  src\models\period.py:3:
  src\models\period.py:4:
  src\models\period.py:17:
  src\models\period.py:18:    period_id = Column(Integer, primary_key=True, autoincrement=True)
> src\models\period.py:19:    company_id = Column(Integer, ForeignKey("companies.company_id"), nullable=False)
  src\models\period.py:20:    period_type = Column(String(20), nullable=False)
  src\models\period.py:21:    start_date = Column(Date, nullable=False)
  src\models\period.py:22:    end_date = Column(Date, nullable=False)
  src\models\period.py:27:
  src\models\period.py:28:    __table_args__ = (
> src\models\period.py:29:        CheckConstraint("end_date >= start_date", name="chk_period_dates"),
> src\models\period.py:30:        CheckConstraint(
  src\models\period.py:31:            "period_type IN ('MONTH','QUARTER','SEMI_ANNUAL','NINE_MONTH','ANNUAL','TTM')",
  src\models\period.py:32:            name="chk_period_type",
  src\models\period.py:33:        ),
  src\models\report.py:5:    Column,
  src\models\report.py:6:    DateTime,
> src\models\report.py:7:    ForeignKey,
  src\models\report.py:8:    Index,
  src\models\report.py:9:    Integer,
  src\models\report.py:10:    String,
  src\models\report.py:24:
  src\models\report.py:25:    report_id = Column(Integer, primary_key=True, autoincrement=True)
> src\models\report.py:26:    company_id = Column(Integer, ForeignKey("companies.company_id"), nullable=False)
  src\models\report.py:27:    report_type = Column(String(100), nullable=False)
  src\models\report.py:28:    codal_tracking_id = Column(String(100), unique=True, nullable=True)
  src\models\report.py:29:    title = Column(String(300), nullable=False)
> src\models\report.py:30:    financial_period_id = Column(Integer, ForeignKey("financial_periods.period_id"),
nullable=False)
  src\models\report.py:31:    source_url = Column(String(500), nullable=True)
> src\models\report.py:32:    original_report_id = Column(Integer, ForeignKey("reports.report_id"), nullable=True)
  src\models\report.py:33:    is_correction = Column(Boolean, nullable=False, default=False)
  src\models\report.py:34:    created_at = Column(DateTime, default=_utc_now_naive)
  src\models\report.py:35:
  src\models\report.py:39:
  src\models\report.py:40:    report_version_id = Column(Integer, primary_key=True, autoincrement=True)
> src\models\report.py:41:    report_id = Column(Integer, ForeignKey("reports.report_id"), nullable=False)
  src\models\report.py:42:    version_number = Column(Integer, nullable=False, default=1)
  src\models\report.py:43:    publication_datetime = Column(DateTime, nullable=False)
  src\models\report.py:44:    is_current_version = Column(Boolean, nullable=False, default=True)
  src\models\report.py:45:    is_restated = Column(Boolean, nullable=False, default=False)
> src\models\report.py:46:    supersedes_version_id = Column(Integer, ForeignKey("report_versions.report_version_id"),
nullable=True)
  src\models\report.py:47:    created_at = Column(DateTime, default=_utc_now_naive)
  src\models\report.py:48:
  src\models\report.py:49:    __table_args__ = (
> src\models\share_action.py:1:from sqlalchemy import Column, Integer, String, Date, Numeric, ForeignKey,
UniqueConstraint
  src\models\share_action.py:2:from src.core.database import Base
  src\models\share_action.py:3:
  src\models\share_action.py:4:
  src\models\share_action.py:7:
  src\models\share_action.py:8:    share_history_id = Column(Integer, primary_key=True, autoincrement=True)
> src\models\share_action.py:9:    company_id = Column(Integer, ForeignKey("companies.company_id"), nullable=False)
  src\models\share_action.py:10:    effective_date = Column(Date, nullable=False)
  src\models\share_action.py:11:    shares_outstanding = Column(Integer, nullable=False)
  src\models\share_action.py:12:    capital = Column(Numeric(precision=24, scale=2), nullable=False)
  src\models\share_action.py:22:
  src\models\share_action.py:23:    action_id = Column(Integer, primary_key=True, autoincrement=True)
> src\models\share_action.py:24:    company_id = Column(Integer, ForeignKey("companies.company_id"), nullable=False)
  src\models\share_action.py:25:    announcement_date = Column(Date, nullable=True)
  src\models\share_action.py:26:    effective_date = Column(Date, nullable=False)
  src\models\share_action.py:27:    action_type = Column(String(50), nullable=False)
  src\models\template_catalog.py:4:from sqlalchemy import (
  src\models\template_catalog.py:5:    Boolean,
> src\models\template_catalog.py:6:    CheckConstraint,
  src\models\template_catalog.py:7:    Column,
  src\models\template_catalog.py:8:    DateTime,
> src\models\template_catalog.py:9:    ForeignKey,
> src\models\template_catalog.py:10:    ForeignKeyConstraint,
  src\models\template_catalog.py:11:    Index,
  src\models\template_catalog.py:12:    Integer,
  src\models\template_catalog.py:13:    String,
  src\models\template_catalog.py:30:    display_name = Column(String(120), nullable=False)
  src\models\template_catalog.py:31:    __table_args__ = (
> src\models\template_catalog.py:32:        CheckConstraint(
  src\models\template_catalog.py:33:            "report_type_id IN ('MONTHLY_ACTIVITY','PERIODIC_FINANCIAL')",
  src\models\template_catalog.py:34:            name="chk_canonical_report_type_code",
  src\models\template_catalog.py:35:        ),
  src\models\template_catalog.py:42:    template_id = Column(String(200), primary_key=True)
  src\models\template_catalog.py:43:    scope_type = Column(String(12), nullable=False, default="COMPANY",
server_default=text("'COMPANY'"))
> src\models\template_catalog.py:44:    company_id = Column(Integer, ForeignKey("companies.company_id",
ondelete="RESTRICT"), nullable=True)
> src\models\template_catalog.py:45:    industry_code = Column(String(50), ForeignKey("industries.industry_code",
ondelete="RESTRICT"), nullable=True)
  src\models\template_catalog.py:46:    report_type_id = Column(
> src\models\template_catalog.py:47:        String(40), ForeignKey("canonical_report_types.report_type_id",
ondelete="RESTRICT"), nullable=False
  src\models\template_catalog.py:48:    )
  src\models\template_catalog.py:49:    created_at = Column(DateTime, nullable=False, default=_utc_now_naive)
  src\models\template_catalog.py:50:    created_by = Column(String(200), nullable=False)
  src\models\template_catalog.py:54:        Index("uq_industry_template_report_type", "industry_code",
"report_type_id", unique=True,
  src\models\template_catalog.py:55:              sqlite_where=text("scope_type = 'INDUSTRY'")),
> src\models\template_catalog.py:56:        CheckConstraint(
  src\models\template_catalog.py:57:            "(scope_type = 'COMPANY' AND company_id IS NOT NULL AND industry_code
IS NULL) OR "
  src\models\template_catalog.py:58:            "(scope_type = 'INDUSTRY' AND company_id IS NULL AND industry_code IS
NOT NULL AND industry_code = 'BANK')",
  src\models\template_catalog.py:59:            name="chk_company_template_scope",
  src\models\template_catalog.py:60:        ),
> src\models\template_catalog.py:61:        CheckConstraint("length(trim(template_id)) > 0",
name="chk_template_id_nonempty"),
  src\models\template_catalog.py:62:    )
  src\models\template_catalog.py:63:
  src\models\template_catalog.py:64:
  src\models\template_catalog.py:68:    template_version_id = Column(Integer, primary_key=True, autoincrement=True)
  src\models\template_catalog.py:69:    template_id = Column(
> src\models\template_catalog.py:70:        String(200), ForeignKey("company_table_template.template_id",
ondelete="RESTRICT"), nullable=False
  src\models\template_catalog.py:71:    )
  src\models\template_catalog.py:72:    version_number = Column(Integer, nullable=False)
  src\models\template_catalog.py:73:    version_label = Column(String(100), nullable=False)
  src\models\template_catalog.py:81:    approved_by = Column(String(200), nullable=True)
  src\models\template_catalog.py:82:    approval_ref = Column(
> src\models\template_catalog.py:83:        String(200), ForeignKey("canonical_approvals.approval_ref",
ondelete="RESTRICT"), nullable=True
  src\models\template_catalog.py:84:    )
  src\models\template_catalog.py:85:    retired_at = Column(DateTime, nullable=True)
  src\models\template_catalog.py:86:    retired_by = Column(String(200), nullable=True)
  src\models\template_catalog.py:87:    supersedes_version_id = Column(Integer, nullable=True)
  src\models\template_catalog.py:88:    __table_args__ = (
> src\models\template_catalog.py:89:        ForeignKeyConstraint(
  src\models\template_catalog.py:90:            ["supersedes_version_id", "template_id"],
  src\models\template_catalog.py:91:            ["company_table_template_version.template_version_id",
"company_table_template_version.template_id"],
  src\models\template_catalog.py:92:            ondelete="RESTRICT",
  src\models\template_catalog.py:102:        UniqueConstraint("template_version_id", "template_id",
name="uq_template_version_scope_identity"),
  src\models\template_catalog.py:103:        UniqueConstraint("template_id", "supersedes_version_id",
name="uq_template_version_successor"),
> src\models\template_catalog.py:104:        CheckConstraint("version_number > 0",
name="chk_template_version_positive"),
> src\models\template_catalog.py:105:        CheckConstraint("length(trim(version_label)) > 0",
name="chk_template_version_label_nonempty"),
> src\models\template_catalog.py:106:        CheckConstraint("status IN ('DRAFT','APPROVED','RETIRED')",
name="chk_template_version_status"),
> src\models\template_catalog.py:107:        CheckConstraint("template_schema_version > 0",
name="chk_template_schema_version_positive"),
> src\models\template_catalog.py:108:        CheckConstraint(
  src\models\template_catalog.py:109:            "length(source_workbook_sha256) = 64 AND source_workbook_sha256 NOT
GLOB '*[^0-9a-fA-F]*'",
  src\models\template_catalog.py:110:            name="chk_template_source_sha256",
  src\models\template_catalog.py:111:        ),
> src\models\template_catalog.py:112:        CheckConstraint(
  src\models\template_catalog.py:113:            "length(template_sha256) = 64 AND template_sha256 NOT GLOB
'*[^0-9a-fA-F]*'",
  src\models\template_catalog.py:114:            name="chk_template_sha256",
  src\models\template_catalog.py:115:        ),
> src\models\template_catalog.py:116:        CheckConstraint(
  src\models\template_catalog.py:117:            "(status = 'DRAFT' AND approved_at IS NULL AND approved_by IS NULL
AND approval_ref IS NULL AND retired_at IS NULL AND retired_by IS NULL) OR "
  src\models\template_catalog.py:118:            "(status = 'APPROVED' AND approved_at IS NOT NULL AND approved_by IS
NOT NULL AND length(trim(approved_by)) > 0 AND approval_ref IS NOT NULL AND retired_at IS NULL AND retired_by IS NULL)
OR "
  src\models\template_catalog.py:119:            "(status = 'RETIRED' AND retired_at IS NOT NULL AND retired_by IS NOT
NULL AND length(trim(retired_by)) > 0 AND ((approved_at IS NULL AND approved_by IS NULL AND approval_ref IS NULL) OR
(approved_at IS NOT NULL AND approved_by IS NOT NULL AND length(trim(approved_by)) > 0 AND approval_ref IS NOT
NULL)))",
  src\models\template_catalog.py:120:            name="chk_template_version_lifecycle_fields",
  src\models\template_catalog.py:121:        ),
> src\models\template_catalog.py:122:        CheckConstraint(
  src\models\template_catalog.py:123:            "supersedes_version_id IS NULL OR supersedes_version_id !=
template_version_id",
  src\models\template_catalog.py:124:            name="chk_template_version_not_self_superseding",
  src\models\template_catalog.py:125:        ),
  src\models\template_catalog.py:139:    worksheet_id = Column(Integer, primary_key=True, autoincrement=True)
  src\models\template_catalog.py:140:    template_version_id = Column(
> src\models\template_catalog.py:141:        Integer, ForeignKey("company_table_template_version.template_version_id",
ondelete="RESTRICT"), nullable=False
  src\models\template_catalog.py:142:    )
  src\models\template_catalog.py:143:    sample_ordinal = Column(Integer, nullable=False)
  src\models\template_catalog.py:144:    sample_name = Column(String(200), nullable=False)
  src\models\template_catalog.py:149:        UniqueConstraint("template_version_id", "sample_name",
name="uq_template_worksheet_name"),
  src\models\template_catalog.py:150:        UniqueConstraint("worksheet_id", "template_version_id",
name="uq_template_worksheet_scope"),
> src\models\template_catalog.py:151:        CheckConstraint("sample_ordinal > 0",
name="chk_template_worksheet_ordinal_positive"),
> src\models\template_catalog.py:152:        CheckConstraint("identity_strategy IN ('NAME_AND_ORDINAL')",
name="chk_template_worksheet_identity_strategy"),
  src\models\template_catalog.py:153:    )
  src\models\template_catalog.py:154:
  src\models\template_catalog.py:155:
  src\models\template_catalog.py:176:    structural_fingerprint = Column(String(64), nullable=True)
  src\models\template_catalog.py:177:    __table_args__ = (
> src\models\template_catalog.py:178:        ForeignKeyConstraint(
  src\models\template_catalog.py:179:            ["worksheet_id", "template_version_id"],
  src\models\template_catalog.py:180:            ["template_worksheet.worksheet_id",
"template_worksheet.template_version_id"],
  src\models\template_catalog.py:181:            ondelete="RESTRICT", name="fk_template_node_worksheet_version",
  src\models\template_catalog.py:182:        ),
> src\models\template_catalog.py:183:        ForeignKeyConstraint(
  src\models\template_catalog.py:184:            ["parent_node_id", "worksheet_id"],
  src\models\template_catalog.py:185:            ["template_layout_node.node_id", "template_layout_node.worksheet_id"],
  src\models\template_catalog.py:186:            ondelete="RESTRICT", name="fk_template_node_parent_same_worksheet",
  src\models\template_catalog.py:189:        UniqueConstraint("worksheet_id", "order_index",
name="uq_template_node_order"),
  src\models\template_catalog.py:190:        UniqueConstraint("node_id", "worksheet_id",
name="uq_template_node_worksheet_identity"),
> src\models\template_catalog.py:191:        CheckConstraint("node_kind IN ('TABLE','SUBTABLE')",
name="chk_template_node_kind"),
> src\models\template_catalog.py:192:        CheckConstraint("order_index > 0",
name="chk_template_node_order_positive"),
> src\models\template_catalog.py:193:        CheckConstraint(
  src\models\template_catalog.py:194:            "min_row > 0 AND max_row >= min_row AND min_column > 0 AND max_column
>= min_column",
  src\models\template_catalog.py:195:            name="chk_template_node_bounds",
  src\models\template_catalog.py:196:        ),
> src\models\template_catalog.py:197:        CheckConstraint(
  src\models\template_catalog.py:198:            "(node_kind = 'TABLE' AND parent_node_id IS NULL AND
title_cell_coordinate IS NOT NULL AND title_text IS NOT NULL) OR "
  src\models\template_catalog.py:199:            "(node_kind = 'SUBTABLE' AND parent_node_id IS NOT NULL AND
marker_cell_coordinate IS NOT NULL AND marker_text IS NOT NULL)",
  src\models\template_catalog.py:200:            name="chk_template_node_parent_title_marker",
  src\models\template_catalog.py:207:
  src\models\template_catalog.py:208:    range_id = Column(Integer, primary_key=True, autoincrement=True)
> src\models\template_catalog.py:209:    node_id = Column(Integer, ForeignKey("template_layout_node.node_id",
ondelete="RESTRICT"), nullable=False)
  src\models\template_catalog.py:210:    range_role = Column(String(20), nullable=False)
  src\models\template_catalog.py:211:    range_order = Column(Integer, nullable=False)
  src\models\template_catalog.py:212:    header_level = Column(Integer, nullable=True)
  src\models\template_catalog.py:218:    __table_args__ = (
  src\models\template_catalog.py:219:        UniqueConstraint("node_id", "range_role", "range_order",
name="uq_template_node_range_order"),
> src\models\template_catalog.py:220:        CheckConstraint("range_role IN
('HEADER','BODY','FOOTER','EXCLUSION','TITLE_SEARCH')", name="chk_template_range_role"),
> src\models\template_catalog.py:221:        CheckConstraint("range_order > 0",
name="chk_template_range_order_positive"),
> src\models\template_catalog.py:222:        CheckConstraint(
  src\models\template_catalog.py:223:            "min_row > 0 AND max_row >= min_row AND min_column > 0 AND max_column
>= min_column",
  src\models\template_catalog.py:224:            name="chk_template_range_bounds",
  src\models\template_catalog.py:225:        ),
> src\models\template_catalog.py:226:        CheckConstraint("header_level IS NULL OR header_level > 0",
name="chk_template_header_level"),
> src\models\template_catalog.py:227:        CheckConstraint("(range_role = 'HEADER' AND header_level IS NOT NULL) OR
(range_role != 'HEADER' AND header_level IS NULL)", name="chk_template_header_range_level"),
  src\models\template_catalog.py:228:    )
  src\models\template_catalog.py:229:
  src\models\template_catalog.py:230:
  src\models\template_catalog.py:232:    __tablename__ = "template_header_binding"
  src\models\template_catalog.py:233:
> src\models\template_catalog.py:234:    node_id = Column(Integer, ForeignKey("template_layout_node.node_id",
ondelete="RESTRICT"), primary_key=True)
  src\models\template_catalog.py:235:    binding_mode = Column(String(10), nullable=False)
> src\models\template_catalog.py:236:    source_node_id = Column(Integer, ForeignKey("template_layout_node.node_id",
ondelete="RESTRICT"), nullable=True)
  src\models\template_catalog.py:237:    definition_version = Column(Integer, nullable=True)
  src\models\template_catalog.py:238:    __table_args__ = (
> src\models\template_catalog.py:239:        CheckConstraint("binding_mode IN ('OWN','INHERIT')",
name="chk_template_header_binding_mode"),
> src\models\template_catalog.py:240:        CheckConstraint(
  src\models\template_catalog.py:241:            "(binding_mode = 'OWN' AND source_node_id IS NULL) OR (binding_mode =
'INHERIT' AND source_node_id IS NOT NULL)",
  src\models\template_catalog.py:242:            name="chk_template_header_binding_source",
  src\models\template_catalog.py:243:        ),
> src\models\template_catalog.py:244:        CheckConstraint("definition_version IS NULL OR definition_version > 0",
name="chk_template_header_definition_version"),
  src\models\template_catalog.py:245:    )
  src\models\template_catalog.py:246:
  src\models\template_catalog.py:247:
  src\models\template_catalog.py:250:
  src\models\template_catalog.py:251:    header_cell_id = Column(Integer, primary_key=True, autoincrement=True)
> src\models\template_catalog.py:252:    node_id = Column(Integer, ForeignKey("template_layout_node.node_id",
ondelete="RESTRICT"), nullable=False)
  src\models\template_catalog.py:253:    ordinal = Column(Integer, nullable=False)
  src\models\template_catalog.py:254:    cell_coordinate = Column(String(30), nullable=False)
  src\models\template_catalog.py:255:    expected_text = Column(Text, nullable=False)
  src\models\template_catalog.py:257:        UniqueConstraint("node_id", "ordinal",
name="uq_template_header_cell_order"),
  src\models\template_catalog.py:258:        UniqueConstraint("node_id", "cell_coordinate",
name="uq_template_header_cell_coordinate"),
> src\models\template_catalog.py:259:        CheckConstraint("ordinal > 0",
name="chk_template_header_cell_order_positive"),
  src\models\template_catalog.py:260:    )
  src\models\template_catalog.py:261:
  src\models\template_catalog.py:262:
  src\models\template_catalog.py:265:
  src\models\template_catalog.py:266:    column_slot_id = Column(Integer, primary_key=True, autoincrement=True)
> src\models\template_catalog.py:267:    node_id = Column(Integer, ForeignKey("template_layout_node.node_id",
ondelete="RESTRICT"), nullable=False)
  src\models\template_catalog.py:268:    slot_code = Column(String(100), nullable=False)
  src\models\template_catalog.py:269:    ordinal = Column(Integer, nullable=False)
  src\models\template_catalog.py:270:    source_column_index = Column(Integer, nullable=False)
  src\models\template_catalog.py:275:        UniqueConstraint("node_id", "ordinal",
name="uq_template_column_slot_order"),
  src\models\template_catalog.py:276:        UniqueConstraint("node_id", "source_column_index",
name="uq_template_column_slot_source"),
> src\models\template_catalog.py:277:        CheckConstraint("ordinal > 0 AND source_column_index > 0",
name="chk_template_column_slot_positive"),
> src\models\template_catalog.py:278:        CheckConstraint("column_role IN
('DATA','LABEL','CONTEXT','UNCLASSIFIED')", name="chk_template_column_role"),
  src\models\template_catalog.py:279:    )
  src\models\template_catalog.py:280:
  src\models\template_catalog.py:281:
  src\models\template_catalog.py:284:
  src\models\template_catalog.py:285:    span_id = Column(Integer, primary_key=True, autoincrement=True)
> src\models\template_catalog.py:286:    node_id = Column(Integer, ForeignKey("template_layout_node.node_id",
ondelete="RESTRICT"), nullable=False)
  src\models\template_catalog.py:287:    source_column_index = Column(Integer, nullable=False)
  src\models\template_catalog.py:288:    start_row = Column(Integer, nullable=False)
  src\models\template_catalog.py:289:    end_row = Column(Integer, nullable=False)
  src\models\template_catalog.py:293:        UniqueConstraint("node_id", "source_column_index", "start_row",
"end_row", name="uq_template_extraction_span"),
  src\models\template_catalog.py:294:        UniqueConstraint("node_id", "span_order",
name="uq_template_extraction_span_order"),
> src\models\template_catalog.py:295:        CheckConstraint("source_column_index > 0 AND start_row > 0 AND end_row >=
start_row", name="chk_template_extraction_span_bounds"),
> src\models\template_catalog.py:296:        CheckConstraint("value_state_policy = 'BLANK_GRAY_AS_ZERO'",
name="chk_template_extraction_span_policy"),
> src\models\template_catalog.py:297:        CheckConstraint("span_order > 0",
name="chk_template_extraction_span_order_positive"),
  src\models\template_catalog.py:298:        Index("ix_template_extraction_span_column_row", "node_id",
"source_column_index", "start_row"),
  src\models\template_catalog.py:299:    )
  src\preflight\market_fx.py:29:    with resolved.open("rb") as stream:
  src\preflight\market_fx.py:30:        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
> src\preflight\market_fx.py:31:            h.update(chunk)
  src\preflight\market_fx.py:32:    return {"path": str(resolved), "sha256": h.hexdigest(), "size_bytes":
resolved.stat().st_size,
  src\preflight\market_fx.py:33:            "file_type": resolved.suffix.lower().lstrip("."), "worksheet_names": []}
  src\preflight\market_fx.py:34:
  src\preflight\market_fx_jalali_query.py:24:
  src\preflight\market_fx_jalali_query.py:25:_TABLES: tuple[tuple[str, str], ...] = (
> src\preflight\market_fx_jalali_query.py:26:    ("market_daily", "market_data_id"),
> src\preflight\market_fx_jalali_query.py:27:    ("fx_rates", "fx_rate_id"),
  src\preflight\market_fx_jalali_query.py:28:)
  src\preflight\market_fx_jalali_query.py:29:_COMPONENTS = ("jalali_year", "jalali_month", "jalali_day")
  src\preflight\market_fx_jalali_query.py:30:_REQUIRED_COLUMNS = {
  src\preflight\market_fx_jalali_query.py:32:}
  src\preflight\market_fx_jalali_query.py:33:_FIXED_SELECTS = MappingProxyType({
> src\preflight\market_fx_jalali_query.py:34:    "market_daily": (
  src\preflight\market_fx_jalali_query.py:35:        "SELECT market_data_id, jalali_year, jalali_month, jalali_day "
> src\preflight\market_fx_jalali_query.py:36:        "FROM market_daily "
  src\preflight\market_fx_jalali_query.py:37:        "WHERE jalali_year IS NOT NULL OR jalali_month IS NOT NULL "
  src\preflight\market_fx_jalali_query.py:38:        "OR jalali_day IS NOT NULL ORDER BY market_data_id ASC"
  src\preflight\market_fx_jalali_query.py:39:    ),
> src\preflight\market_fx_jalali_query.py:40:    "fx_rates": (
  src\preflight\market_fx_jalali_query.py:41:        "SELECT fx_rate_id, jalali_year, jalali_month, jalali_day "
> src\preflight\market_fx_jalali_query.py:42:        "FROM fx_rates "
  src\preflight\market_fx_jalali_query.py:43:        "WHERE jalali_year IS NOT NULL OR jalali_month IS NOT NULL "
  src\preflight\market_fx_jalali_query.py:44:        "OR jalali_day IS NOT NULL ORDER BY fx_rate_id ASC"
  src\preflight\market_fx_jalali_query.py:45:    ),
  src\preflight\market_fx_jalali_query.py:53:
  src\preflight\market_fx_jalali_query.py:54:_DENIED_ACTION_NAMES = (
> src\preflight\market_fx_jalali_query.py:55:    "SQLITE_INSERT", "SQLITE_UPDATE", "SQLITE_DELETE",
  src\preflight\market_fx_jalali_query.py:56:    "SQLITE_CREATE_INDEX", "SQLITE_CREATE_TABLE",
"SQLITE_CREATE_TEMP_INDEX",
  src\preflight\market_fx_jalali_query.py:57:    "SQLITE_CREATE_TEMP_TABLE", "SQLITE_CREATE_TEMP_TRIGGER",
"SQLITE_CREATE_TEMP_VIEW",
  src\preflight\market_fx_jalali_query.py:58:    "SQLITE_CREATE_TRIGGER", "SQLITE_CREATE_VIEW", "SQLITE_DROP_INDEX",
  src\preflight\market_fx_jalali_query.py:89:    connection.executescript(
  src\preflight\market_fx_jalali_query.py:90:        """
> src\preflight\market_fx_jalali_query.py:91:        CREATE TABLE market_daily (
  src\preflight\market_fx_jalali_query.py:92:            market_data_id INTEGER,
  src\preflight\market_fx_jalali_query.py:93:            jalali_year INTEGER,
  src\preflight\market_fx_jalali_query.py:94:            jalali_month INTEGER,
  src\preflight\market_fx_jalali_query.py:95:            jalali_day INTEGER
  src\preflight\market_fx_jalali_query.py:96:        );
> src\preflight\market_fx_jalali_query.py:97:        CREATE TABLE fx_rates (
  src\preflight\market_fx_jalali_query.py:98:            fx_rate_id INTEGER,
  src\preflight\market_fx_jalali_query.py:99:            jalali_year INTEGER,
  src\preflight\market_fx_jalali_query.py:100:            jalali_month INTEGER,
  src\preflight\market_fx_jalali_query.py:132:        pragma = (arg1 or "").lower()
  src\preflight\market_fx_jalali_query.py:133:        if pragma == "table_xinfo" and arg2 in {
> src\preflight\market_fx_jalali_query.py:134:            "market_daily", "fx_rates"
  src\preflight\market_fx_jalali_query.py:135:        }:
  src\preflight\market_fx_jalali_query.py:136:            return sqlite3.SQLITE_OK
  src\preflight\market_fx_jalali_query.py:137:        if pragma == "query_only" and arg2 is None:
  src\preflight\recovery_artifact_schemas_v1.py:382:
primary_key_constraints.append([term["column_name"] for term in terms])
  src\preflight\recovery_artifact_schemas_v1.py:383:            else:
> src\preflight\recovery_artifact_schemas_v1.py:384:                d = _exact(details, p + ".details",
{"parent_table", "column_pairs", "on_update", "on_delete", "match_name", "deferrable", "initially_deferred"})
  src\preflight\recovery_artifact_schemas_v1.py:385:                _str(d["parent_table"], p +
".details.parent_table")
  src\preflight\recovery_artifact_schemas_v1.py:386:                pairs = _array(d["column_pairs"], p +
".details.column_pairs", 1)
  src\preflight\recovery_artifact_schemas_v1.py:387:                for j, pair_raw in enumerate(pairs):
  src\preflight\recovery_artifact_schemas_v1.py:398:                    _fail(p + ".columns", "must preserve the
ordered foreign-key child-column projection")
  src\preflight\recovery_artifact_schemas_v1.py:399:                actions = {"NO ACTION", "RESTRICT", "SET NULL",
"SET DEFAULT", "CASCADE"}
> src\preflight\recovery_artifact_schemas_v1.py:400:                _enum(d["on_update"], p + ".details.on_update",
actions)
  src\preflight\recovery_artifact_schemas_v1.py:401:                _enum(d["on_delete"], p + ".details.on_delete",
actions)
  src\preflight\recovery_artifact_schemas_v1.py:402:                if d["match_name"] is not None:
  src\preflight\recovery_artifact_schemas_v1.py:403:                    _str(d["match_name"], p +
".details.match_name")
  src\preflight\recovery_artifact_schemas_v1.py:472:        _str(obj["raw_sql"], path + ".raw_sql", 0)
  src\preflight\recovery_artifact_schemas_v1.py:473:    elif kind == "trigger":
> src\preflight\recovery_artifact_schemas_v1.py:474:        obj = _exact(value, path, {"attached_table", "timing",
"event", "update_of_columns", "when_sql", "body_sql", "raw_sql"})
  src\preflight\recovery_artifact_schemas_v1.py:475:        _str(obj["attached_table"], path + ".attached_table")
  src\preflight\recovery_artifact_schemas_v1.py:476:        _enum(obj["timing"], path + ".timing", {"BEFORE", "AFTER",
"INSTEAD_OF"})
> src\preflight\recovery_artifact_schemas_v1.py:477:        _enum(obj["event"], path + ".event", {"INSERT", "UPDATE",
"DELETE"})
> src\preflight\recovery_artifact_schemas_v1.py:478:        _strings(obj["update_of_columns"], path +
".update_of_columns")
  src\preflight\recovery_artifact_schemas_v1.py:479:        for field in ("when_sql",):
  src\preflight\recovery_artifact_schemas_v1.py:480:            if obj[field] is not None:
  src\preflight\recovery_artifact_schemas_v1.py:481:                _str(obj[field], path + "." + field, 0)
  src\scripts\audit_historical_v9_recovery_candidate.py:18:    (3, "normalized_fact_multi_source_provenance"),
  src\scripts\audit_historical_v9_recovery_candidate.py:19:    (4, "one_current_report_version"),
> src\scripts\audit_historical_v9_recovery_candidate.py:20:    (5, "market_daily_jalali_components"),
> src\scripts\audit_historical_v9_recovery_candidate.py:21:    (6, "fx_rates_jalali_components"),
  src\scripts\audit_historical_v9_recovery_candidate.py:22:    (7, "forecast_version_repository"),
  src\scripts\audit_historical_v9_recovery_candidate.py:23:    (8, "remove_forecast_output_persistence"),
  src\scripts\audit_historical_v9_recovery_candidate.py:24:    (9, "codal_excel_source_metadata"),
  src\scripts\audit_historical_v9_recovery_candidate.py:38:REQUIRED_INDEXES = {
  src\scripts\audit_historical_v9_recovery_candidate.py:39:    "uq_company_ticker", "uq_company_codal_symbol",
> src\scripts\audit_historical_v9_recovery_candidate.py:40:    "uq_market_daily_jalali_identity",
"uq_fx_jalali_identity",
  src\scripts\audit_historical_v9_recovery_candidate.py:41:    "uq_derived_input_normalized_source_role",
  src\scripts\audit_historical_v9_recovery_candidate.py:42:    "uq_derived_input_derived_source_role",
  src\scripts\audit_historical_v9_recovery_candidate.py:43:    "uq_share_observation_root_identity",
  src\scripts\audit_historical_v9_recovery_candidate.py:45:REQUIRED_TRIGGERS = {
  src\scripts\audit_historical_v9_recovery_candidate.py:46:    "trg_company_use_start_immutable",
"trg_company_use_start_no_delete",
> src\scripts\audit_historical_v9_recovery_candidate.py:47:    "trg_share_observations_no_update",
"trg_share_observations_no_delete",
  src\scripts\audit_historical_v9_recovery_candidate.py:48:    "trg_share_observation_insert_guard",
"trg_share_observation_supersedes_guard",
> src\scripts\audit_historical_v9_recovery_candidate.py:49:    "trg_market_jalali_valid_insert",
"trg_market_jalali_valid_update",
> src\scripts\audit_historical_v9_recovery_candidate.py:50:    "trg_fx_jalali_valid_insert",
"trg_fx_jalali_valid_update",
  src\scripts\audit_historical_v9_recovery_candidate.py:51:    "trg_canonical_period_start_jalali_valid_insert",
> src\scripts\audit_historical_v9_recovery_candidate.py:52:    "trg_canonical_period_start_jalali_valid_update",
  src\scripts\audit_historical_v9_recovery_candidate.py:53:    "trg_canonical_period_end_jalali_valid_insert",
> src\scripts\audit_historical_v9_recovery_candidate.py:54:    "trg_canonical_period_end_jalali_valid_update",
  src\scripts\audit_historical_v9_recovery_candidate.py:55:    "trg_share_effective_jalali_valid_insert",
> src\scripts\audit_historical_v9_recovery_candidate.py:56:    "trg_share_effective_jalali_valid_update",
  src\scripts\audit_historical_v9_recovery_candidate.py:57:    "trg_software_use_start_jalali_valid_insert",
> src\scripts\audit_historical_v9_recovery_candidate.py:58:    "trg_software_use_start_jalali_valid_update",
  src\scripts\audit_historical_v9_recovery_candidate.py:59:    "trg_canonical_period_date_order_insert",
> src\scripts\audit_historical_v9_recovery_candidate.py:60:    "trg_canonical_period_date_order_update",
  src\scripts\audit_historical_v9_recovery_candidate.py:61:    "trg_market_jalali_identity_insert_complete",
> src\scripts\audit_historical_v9_recovery_candidate.py:62:    "trg_market_jalali_identity_update_complete",
  src\scripts\audit_historical_v9_recovery_candidate.py:63:    "trg_fx_jalali_identity_insert_complete",
> src\scripts\audit_historical_v9_recovery_candidate.py:64:    "trg_fx_jalali_identity_update_complete",
  src\scripts\audit_historical_v9_recovery_candidate.py:65:}
  src\scripts\audit_historical_v9_recovery_candidate.py:66:
  src\scripts\audit_historical_v9_recovery_candidate.py:67:
  src\scripts\audit_historical_v9_recovery_candidate.py:74:    with path.open("rb") as f:
  src\scripts\audit_historical_v9_recovery_candidate.py:75:        for block in iter(lambda: f.read(1024 * 1024), b""):
> src\scripts\audit_historical_v9_recovery_candidate.py:76:            h.update(block)
  src\scripts\audit_historical_v9_recovery_candidate.py:77:    return h.hexdigest()
  src\scripts\audit_historical_v9_recovery_candidate.py:78:
  src\scripts\audit_historical_v9_recovery_candidate.py:79:
  src\scripts\audit_historical_v9_recovery_candidate.py:199:            raise AuditFailure(f"Required triggers
missing: {sorted(missing_triggers)}")
  src\scripts\audit_historical_v9_recovery_candidate.py:200:
> src\scripts\audit_historical_v9_recovery_candidate.py:201:        for table in ("fx_rates", "fx_conversion_rules"):
  src\scripts\audit_historical_v9_recovery_candidate.py:202:            ddl = dst.execute(
  src\scripts\audit_historical_v9_recovery_candidate.py:203:                "SELECT sql FROM sqlite_master WHERE
type='table' AND name=?", (table,)
  src\scripts\audit_historical_v9_recovery_candidate.py:204:            ).fetchone()
  src\scripts\audit_legacy_raw_fact_links.py:162:            "- A raw fact with zero references is not automatically
safe to delete.",
  src\scripts\audit_legacy_raw_fact_links.py:163:            "- A normalized fact with a raw_fact_id may also have
other provenance through normalized_financial_fact_inputs and mapping_decisions.",
> src\scripts\audit_legacy_raw_fact_links.py:164:            "- No rows were changed, deleted, updated, or migrated.",
  src\scripts\audit_legacy_raw_fact_links.py:165:            "",
  src\scripts\audit_legacy_raw_fact_links.py:166:        ])
  src\scripts\audit_legacy_raw_fact_links.py:167:    finally:
  src\scripts\audit_migration_9_database_state.py:144:                lines.append(
  src\scripts\audit_migration_9_database_state.py:145:                    f"- {fk['from']} ->
{fk['table']}.{fk['to']}; "
> src\scripts\audit_migration_9_database_state.py:146:                    f"on_update={fk['on_update']};
on_delete={fk['on_delete']}"
  src\scripts\audit_migration_9_database_state.py:147:                )
  src\scripts\audit_migration_9_database_state.py:148:
  src\scripts\audit_migration_9_database_state.py:149:            lines += ["", "### Triggers", ""]
  src\scripts\init_db.py:30:    tables = [
  src\scripts\init_db.py:31:        table for table in Base.metadata.sorted_tables
> src\scripts\init_db.py:32:        if table.name not in {"industry_catalog_seed_history", "application_users",
"application_sessions", "market_daily_corrections"}
  src\scripts\init_db.py:33:    ]
  src\scripts\init_db.py:34:    Base.metadata.create_all(bind=engine, tables=tables)
  src\scripts\init_db.py:35:    print("جداول با موفقیت ساخته شدند.")
  src\scripts\inspect_database_migration_state.py:282:        "ORDER BY type, name"
  src\scripts\inspect_database_migration_state.py:283:    ).fetchall()
> src\scripts\inspect_database_migration_state.py:284:    tokens = ("market_daily_jalali", "market_jalali",
"fx_jalali",
  src\scripts\inspect_database_migration_state.py:285:              "share_observation", "company_use_start")
  src\scripts\inspect_database_migration_state.py:286:    matches = [dict(row) for row in relevant_objects
  src\scripts\inspect_database_migration_state.py:287:               if any(token in (row["name"] or "").lower() for
token in tokens)]
  src\scripts\inventory_synthetic_sqlite_schema.py:27:            writer.executescript(
  src\scripts\inventory_synthetic_sqlite_schema.py:28:                """
> src\scripts\inventory_synthetic_sqlite_schema.py:29:                CREATE TABLE parent (
  src\scripts\inventory_synthetic_sqlite_schema.py:30:                    parent_id INTEGER PRIMARY KEY,
  src\scripts\inventory_synthetic_sqlite_schema.py:31:                    label TEXT NOT NULL
  src\scripts\inventory_synthetic_sqlite_schema.py:32:                );
> src\scripts\inventory_synthetic_sqlite_schema.py:33:                CREATE TABLE child (
  src\scripts\inventory_synthetic_sqlite_schema.py:34:                    child_id INTEGER PRIMARY KEY,
  src\scripts\inventory_synthetic_sqlite_schema.py:35:                    parent_id INTEGER NOT NULL,
  src\scripts\inventory_synthetic_sqlite_schema.py:36:                    amount INTEGER CHECK(amount >= 0),
  src\scripts\recover_historical_v9_database.py:23:    (3, "normalized_fact_multi_source_provenance"),
  src\scripts\recover_historical_v9_database.py:24:    (4, "one_current_report_version"),
> src\scripts\recover_historical_v9_database.py:25:    (5, "market_daily_jalali_components"),
> src\scripts\recover_historical_v9_database.py:26:    (6, "fx_rates_jalali_components"),
  src\scripts\recover_historical_v9_database.py:27:    (7, "forecast_version_repository"),
  src\scripts\recover_historical_v9_database.py:28:    (8, "remove_forecast_output_persistence"),
  src\scripts\recover_historical_v9_database.py:29:    (9, "codal_excel_source_metadata"),
  src\scripts\recover_historical_v9_database.py:45:    with path.open("rb") as stream:
  src\scripts\recover_historical_v9_database.py:46:        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
> src\scripts\recover_historical_v9_database.py:47:            digest.update(chunk)
  src\scripts\recover_historical_v9_database.py:48:    return digest.hexdigest()
  src\scripts\recover_historical_v9_database.py:49:
  src\scripts\recover_historical_v9_database.py:50:
  src\scripts\restore_audited_recovery_candidate.py:37:    (3, "normalized_fact_multi_source_provenance"),
  src\scripts\restore_audited_recovery_candidate.py:38:    (4, "one_current_report_version"),
> src\scripts\restore_audited_recovery_candidate.py:39:    (5, "market_daily_jalali_components"),
> src\scripts\restore_audited_recovery_candidate.py:40:    (6, "fx_rates_jalali_components"),
  src\scripts\restore_audited_recovery_candidate.py:41:    (7, "forecast_version_repository"),
  src\scripts\restore_audited_recovery_candidate.py:42:    (8, "remove_forecast_output_persistence"),
  src\scripts\restore_audited_recovery_candidate.py:43:    (9, "codal_excel_source_metadata"),
  src\scripts\restore_audited_recovery_candidate.py:53:    with path.open("rb") as stream:
  src\scripts\restore_audited_recovery_candidate.py:54:        for chunk in iter(lambda: stream.read(1024 * 1024),
b""):
> src\scripts\restore_audited_recovery_candidate.py:55:            digest.update(chunk)
  src\scripts\restore_audited_recovery_candidate.py:56:    return digest.hexdigest()
  src\scripts\restore_audited_recovery_candidate.py:57:
  src\scripts\restore_audited_recovery_candidate.py:58:
  src\scripts\run_staging_migrations_9_11.py:34:    (3, "normalized_fact_multi_source_provenance"),
  src\scripts\run_staging_migrations_9_11.py:35:    (4, "one_current_report_version"),
> src\scripts\run_staging_migrations_9_11.py:36:    (5, "market_daily_jalali_components"),
> src\scripts\run_staging_migrations_9_11.py:37:    (6, "fx_rates_jalali_components"),
  src\scripts\run_staging_migrations_9_11.py:38:    (7, "forecast_version_repository"),
  src\scripts\run_staging_migrations_9_11.py:39:    (8, "remove_forecast_output_persistence"),
  src\scripts\run_staging_migrations_9_11.py:40:]
  src\scripts\run_staging_migrations_9_11.py:57:EXPECTED_NEW_INDEXES = {
  src\scripts\run_staging_migrations_9_11.py:58:    9: {"uq_company_ticker", "uq_company_codal_symbol"},
> src\scripts\run_staging_migrations_9_11.py:59:    10: {"uq_market_daily_jalali_identity", "uq_fx_jalali_identity"},
  src\scripts\run_staging_migrations_9_11.py:60:    11: {"uq_share_observation_root_identity"},
  src\scripts\run_staging_migrations_9_11.py:61:}
  src\scripts\run_staging_migrations_9_11.py:62:EXPECTED_NEW_TRIGGERS = {
  src\scripts\run_staging_migrations_9_11.py:63:    "trg_market_jalali_identity_insert_complete",
> src\scripts\run_staging_migrations_9_11.py:64:    "trg_market_jalali_identity_update_complete",
  src\scripts\run_staging_migrations_9_11.py:65:    "trg_fx_jalali_identity_insert_complete",
> src\scripts\run_staging_migrations_9_11.py:66:    "trg_fx_jalali_identity_update_complete",
  src\scripts\run_staging_migrations_9_11.py:67:    "trg_company_use_start_immutable",
  src\scripts\run_staging_migrations_9_11.py:68:    "trg_company_use_start_no_delete",
> src\scripts\run_staging_migrations_9_11.py:69:    "trg_share_observations_no_update",
  src\scripts\run_staging_migrations_9_11.py:70:    "trg_share_observations_no_delete",
  src\scripts\run_staging_migrations_9_11.py:71:    "trg_share_observation_insert_guard",
  src\scripts\run_staging_migrations_9_11.py:72:    "trg_share_observation_supersedes_guard",
  src\scripts\run_staging_migrations_9_11.py:82:    with path.open("rb") as stream:
  src\scripts\run_staging_migrations_9_11.py:83:        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
> src\scripts\run_staging_migrations_9_11.py:84:            h.update(chunk)
  src\scripts\run_staging_migrations_9_11.py:85:    return h.hexdigest()
  src\scripts\run_staging_migrations_9_11.py:86:
  src\scripts\run_staging_migrations_9_11.py:87:
  src\scripts\run_staging_migrations_9_11.py:251:    changed = sorted(k for k in set(before) & set(after) if
before[k][3] != after[k][3])
  src\scripts\run_staging_migrations_9_11.py:252:    allowed_changed_tables = {
> src\scripts\run_staging_migrations_9_11.py:253:        ("table", "fx_rates"), ("table", "fx_conversion_rules"),
  src\scripts\run_staging_migrations_9_11.py:254:        ("table", "canonical_approvals"), ("table",
"canonical_fact_provenance"),
  src\scripts\run_staging_migrations_9_11.py:255:    }
  src\scripts\run_staging_migrations_9_11.py:256:    if version != 10 and changed:
  src\scripts\run_staging_migrations_9_11.py:269:        10: {
  src\scripts\run_staging_migrations_9_11.py:270:            "trg_market_jalali_identity_insert_complete",
> src\scripts\run_staging_migrations_9_11.py:271:            "trg_market_jalali_identity_update_complete",
  src\scripts\run_staging_migrations_9_11.py:272:            "trg_fx_jalali_identity_insert_complete",
> src\scripts\run_staging_migrations_9_11.py:273:            "trg_fx_jalali_identity_update_complete",
  src\scripts\run_staging_migrations_9_11.py:274:        },
  src\scripts\run_staging_migrations_9_11.py:275:        11: {
  src\scripts\run_staging_migrations_9_11.py:276:            "trg_company_use_start_immutable",
"trg_company_use_start_no_delete",
> src\scripts\run_staging_migrations_9_11.py:277:            "trg_share_observations_no_update",
"trg_share_observations_no_delete",
  src\scripts\run_staging_migrations_9_11.py:278:            "trg_share_observation_insert_guard",
"trg_share_observation_supersedes_guard",
  src\scripts\run_staging_migrations_9_11.py:279:        },
  src\scripts\run_staging_migrations_9_11.py:280:    }[version])
  src\scripts\run_staging_migrations_9_11.py:387:                            raise StopRehearsal(f"Migration 10 did
not add {needed} to {table}")
  src\scripts\run_staging_migrations_9_11.py:388:                    indexes = {r[0] for r in ro.execute("SELECT name
FROM sqlite_master WHERE type='index'")}
> src\scripts\run_staging_migrations_9_11.py:389:                    required_indexes =
{"uq_market_daily_jalali_identity", "uq_fx_jalali_identity"}
  src\scripts\run_staging_migrations_9_11.py:390:                    if not required_indexes.issubset(indexes):
  src\scripts\run_staging_migrations_9_11.py:391:                        raise StopRehearsal("Migration 10 Jalali
unique indexes are incomplete")
  src\scripts\run_staging_migrations_9_11.py:392:                    triggers = {r[0] for r in ro.execute("SELECT name
FROM sqlite_master WHERE type='trigger'")}
  src\scripts\run_staging_migrations_9_11.py:393:                    required_triggers = {
  src\scripts\run_staging_migrations_9_11.py:394:                        "trg_market_jalali_identity_insert_complete",
> src\scripts\run_staging_migrations_9_11.py:395:                        "trg_market_jalali_identity_update_complete",
  src\scripts\run_staging_migrations_9_11.py:396:                        "trg_fx_jalali_identity_insert_complete",
> src\scripts\run_staging_migrations_9_11.py:397:                        "trg_fx_jalali_identity_update_complete",
  src\scripts\run_staging_migrations_9_11.py:398:                    }
  src\scripts\run_staging_migrations_9_11.py:399:                    if not required_triggers.issubset(triggers):
  src\scripts\run_staging_migrations_9_11.py:400:                        raise StopRehearsal("Migration 10 Jalali
completeness trigger set is incomplete")
  src\scripts\run_staging_migrations_9_11.py:405:                    triggers = {r[0] for r in ro.execute("SELECT name
FROM sqlite_master WHERE type='trigger'")}
  src\scripts\run_staging_migrations_9_11.py:406:                    required_triggers =
{"trg_company_use_start_immutable", "trg_company_use_start_no_delete",
> src\scripts\run_staging_migrations_9_11.py:407:
"trg_share_observations_no_update", "trg_share_observations_no_delete",
  src\scripts\run_staging_migrations_9_11.py:408:
"trg_share_observation_insert_guard", "trg_share_observation_supersedes_guard"}
  src\scripts\run_staging_migrations_9_11.py:409:                    if not required_triggers.issubset(triggers):
  src\scripts\run_staging_migrations_9_11.py:410:                        raise StopRehearsal("Migration 11
append-only/lifecycle trigger set is incomplete")
  src\scripts\run_staging_migrations_9_11.py:413:            with engine.begin() as connection:
  src\scripts\run_staging_migrations_9_11.py:414:                connection.execute(text(
> src\scripts\run_staging_migrations_9_11.py:415:                    "INSERT INTO schema_migrations(version, name,
applied_at) "
  src\scripts\run_staging_migrations_9_11.py:416:                    "VALUES (:version, :name, :applied_at)"
  src\scripts\run_staging_migrations_9_11.py:417:                ), {"version": version, "name": migration.name,
  src\scripts\run_staging_migrations_9_11.py:418:                    "applied_at":
datetime.now(timezone.utc).replace(tzinfo=None)})
  src\scripts\run_staging_migrations_9_12.py:34:    (3, "normalized_fact_multi_source_provenance"),
  src\scripts\run_staging_migrations_9_12.py:35:    (4, "one_current_report_version"),
> src\scripts\run_staging_migrations_9_12.py:36:    (5, "market_daily_jalali_components"),
> src\scripts\run_staging_migrations_9_12.py:37:    (6, "fx_rates_jalali_components"),
  src\scripts\run_staging_migrations_9_12.py:38:    (7, "forecast_version_repository"),
  src\scripts\run_staging_migrations_9_12.py:39:    (8, "remove_forecast_output_persistence"),
  src\scripts\run_staging_migrations_9_12.py:40:]
  src\scripts\run_staging_migrations_9_12.py:59:EXPECTED_NEW_INDEXES = {
  src\scripts\run_staging_migrations_9_12.py:60:    9: {"uq_company_ticker", "uq_company_codal_symbol"},
> src\scripts\run_staging_migrations_9_12.py:61:    10: {"uq_market_daily_jalali_identity", "uq_fx_jalali_identity"},
  src\scripts\run_staging_migrations_9_12.py:62:    11: {"uq_share_observation_root_identity"},
  src\scripts\run_staging_migrations_9_12.py:63:    12: {"uq_derived_input_normalized_source_role",
"uq_derived_input_derived_source_role"},
  src\scripts\run_staging_migrations_9_12.py:64:}
  src\scripts\run_staging_migrations_9_12.py:65:EXPECTED_NEW_TRIGGERS = {
  src\scripts\run_staging_migrations_9_12.py:66:    "trg_market_jalali_identity_insert_complete",
> src\scripts\run_staging_migrations_9_12.py:67:    "trg_market_jalali_identity_update_complete",
  src\scripts\run_staging_migrations_9_12.py:68:    "trg_fx_jalali_identity_insert_complete",
> src\scripts\run_staging_migrations_9_12.py:69:    "trg_fx_jalali_identity_update_complete",
  src\scripts\run_staging_migrations_9_12.py:70:    "trg_company_use_start_immutable",
  src\scripts\run_staging_migrations_9_12.py:71:    "trg_company_use_start_no_delete",
> src\scripts\run_staging_migrations_9_12.py:72:    "trg_share_observations_no_update",
  src\scripts\run_staging_migrations_9_12.py:73:    "trg_share_observations_no_delete",
  src\scripts\run_staging_migrations_9_12.py:74:    "trg_share_observation_insert_guard",
  src\scripts\run_staging_migrations_9_12.py:75:    "trg_share_observation_supersedes_guard",
  src\scripts\run_staging_migrations_9_12.py:85:    with path.open("rb") as stream:
  src\scripts\run_staging_migrations_9_12.py:86:        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
> src\scripts\run_staging_migrations_9_12.py:87:            h.update(chunk)
  src\scripts\run_staging_migrations_9_12.py:88:    return h.hexdigest()
  src\scripts\run_staging_migrations_9_12.py:89:
  src\scripts\run_staging_migrations_9_12.py:90:
  src\scripts\run_staging_migrations_9_12.py:254:    changed = sorted(k for k in set(before) & set(after) if
before[k][3] != after[k][3])
  src\scripts\run_staging_migrations_9_12.py:255:    allowed_changed_tables = {
> src\scripts\run_staging_migrations_9_12.py:256:        ("table", "fx_rates"), ("table", "fx_conversion_rules"),
  src\scripts\run_staging_migrations_9_12.py:257:        ("table", "canonical_approvals"), ("table",
"canonical_fact_provenance"),
  src\scripts\run_staging_migrations_9_12.py:258:    }
  src\scripts\run_staging_migrations_9_12.py:259:    if version != 10 and changed:
  src\scripts\run_staging_migrations_9_12.py:272:        10: {
  src\scripts\run_staging_migrations_9_12.py:273:            "trg_market_jalali_identity_insert_complete",
> src\scripts\run_staging_migrations_9_12.py:274:            "trg_market_jalali_identity_update_complete",
  src\scripts\run_staging_migrations_9_12.py:275:            "trg_fx_jalali_identity_insert_complete",
> src\scripts\run_staging_migrations_9_12.py:276:            "trg_fx_jalali_identity_update_complete",
  src\scripts\run_staging_migrations_9_12.py:277:        },
  src\scripts\run_staging_migrations_9_12.py:278:        11: {
  src\scripts\run_staging_migrations_9_12.py:279:            "trg_company_use_start_immutable",
"trg_company_use_start_no_delete",
> src\scripts\run_staging_migrations_9_12.py:280:            "trg_share_observations_no_update",
"trg_share_observations_no_delete",
  src\scripts\run_staging_migrations_9_12.py:281:            "trg_share_observation_insert_guard",
"trg_share_observation_supersedes_guard",
  src\scripts\run_staging_migrations_9_12.py:282:        },
  src\scripts\run_staging_migrations_9_12.py:283:        12: {
> src\scripts\run_staging_migrations_9_12.py:284:            "trg_market_jalali_valid_insert",
"trg_market_jalali_valid_update",
> src\scripts\run_staging_migrations_9_12.py:285:            "trg_fx_jalali_valid_insert",
"trg_fx_jalali_valid_update",
  src\scripts\run_staging_migrations_9_12.py:286:            "trg_canonical_period_start_jalali_valid_insert",
> src\scripts\run_staging_migrations_9_12.py:287:            "trg_canonical_period_start_jalali_valid_update",
  src\scripts\run_staging_migrations_9_12.py:288:            "trg_canonical_period_end_jalali_valid_insert",
> src\scripts\run_staging_migrations_9_12.py:289:            "trg_canonical_period_end_jalali_valid_update",
  src\scripts\run_staging_migrations_9_12.py:290:            "trg_share_effective_jalali_valid_insert",
> src\scripts\run_staging_migrations_9_12.py:291:            "trg_share_effective_jalali_valid_update",
  src\scripts\run_staging_migrations_9_12.py:292:            "trg_software_use_start_jalali_valid_insert",
> src\scripts\run_staging_migrations_9_12.py:293:            "trg_software_use_start_jalali_valid_update",
  src\scripts\run_staging_migrations_9_12.py:294:            "trg_canonical_period_date_order_insert",
> src\scripts\run_staging_migrations_9_12.py:295:            "trg_canonical_period_date_order_update",
  src\scripts\run_staging_migrations_9_12.py:296:        },
  src\scripts\run_staging_migrations_9_12.py:297:    }[version])
  src\scripts\run_staging_migrations_9_12.py:298:    # SQLite's internal sqlite_autoindex_* objects are intentionally
omitted by schema_objects().
  src\scripts\run_staging_migrations_9_12.py:404:                            raise StopRehearsal(f"Migration 10 did
not add {needed} to {table}")
  src\scripts\run_staging_migrations_9_12.py:405:                    indexes = {r[0] for r in ro.execute("SELECT name
FROM sqlite_master WHERE type='index'")}
> src\scripts\run_staging_migrations_9_12.py:406:                    required_indexes =
{"uq_market_daily_jalali_identity", "uq_fx_jalali_identity"}
  src\scripts\run_staging_migrations_9_12.py:407:                    if not required_indexes.issubset(indexes):
  src\scripts\run_staging_migrations_9_12.py:408:                        raise StopRehearsal("Migration 10 Jalali
unique indexes are incomplete")
  src\scripts\run_staging_migrations_9_12.py:409:                    triggers = {r[0] for r in ro.execute("SELECT name
FROM sqlite_master WHERE type='trigger'")}
  src\scripts\run_staging_migrations_9_12.py:410:                    required_triggers = {
  src\scripts\run_staging_migrations_9_12.py:411:                        "trg_market_jalali_identity_insert_complete",
> src\scripts\run_staging_migrations_9_12.py:412:                        "trg_market_jalali_identity_update_complete",
  src\scripts\run_staging_migrations_9_12.py:413:                        "trg_fx_jalali_identity_insert_complete",
> src\scripts\run_staging_migrations_9_12.py:414:                        "trg_fx_jalali_identity_update_complete",
  src\scripts\run_staging_migrations_9_12.py:415:                    }
  src\scripts\run_staging_migrations_9_12.py:416:                    if not required_triggers.issubset(triggers):
  src\scripts\run_staging_migrations_9_12.py:417:                        raise StopRehearsal("Migration 10 Jalali
completeness trigger set is incomplete")
  src\scripts\run_staging_migrations_9_12.py:422:                    triggers = {r[0] for r in ro.execute("SELECT name
FROM sqlite_master WHERE type='trigger'")}
  src\scripts\run_staging_migrations_9_12.py:423:                    required_triggers =
{"trg_company_use_start_immutable", "trg_company_use_start_no_delete",
> src\scripts\run_staging_migrations_9_12.py:424:
"trg_share_observations_no_update", "trg_share_observations_no_delete",
  src\scripts\run_staging_migrations_9_12.py:425:
"trg_share_observation_insert_guard", "trg_share_observation_supersedes_guard"}
  src\scripts\run_staging_migrations_9_12.py:426:                    if not required_triggers.issubset(triggers):
  src\scripts\run_staging_migrations_9_12.py:427:                        raise StopRehearsal("Migration 11
append-only/lifecycle trigger set is incomplete")
  src\scripts\run_staging_migrations_9_12.py:444:                    triggers = {r[0] for r in ro.execute("SELECT name
FROM sqlite_master WHERE type='trigger'")}
  src\scripts\run_staging_migrations_9_12.py:445:                    required_triggers = {
> src\scripts\run_staging_migrations_9_12.py:446:                        "trg_market_jalali_valid_insert",
"trg_market_jalali_valid_update",
> src\scripts\run_staging_migrations_9_12.py:447:                        "trg_fx_jalali_valid_insert",
"trg_fx_jalali_valid_update",
  src\scripts\run_staging_migrations_9_12.py:448:
"trg_canonical_period_start_jalali_valid_insert",
> src\scripts\run_staging_migrations_9_12.py:449:
"trg_canonical_period_start_jalali_valid_update",
  src\scripts\run_staging_migrations_9_12.py:450:
"trg_canonical_period_end_jalali_valid_insert",
> src\scripts\run_staging_migrations_9_12.py:451:
"trg_canonical_period_end_jalali_valid_update",
  src\scripts\run_staging_migrations_9_12.py:452:                        "trg_share_effective_jalali_valid_insert",
> src\scripts\run_staging_migrations_9_12.py:453:                        "trg_share_effective_jalali_valid_update",
  src\scripts\run_staging_migrations_9_12.py:454:                        "trg_software_use_start_jalali_valid_insert",
> src\scripts\run_staging_migrations_9_12.py:455:                        "trg_software_use_start_jalali_valid_update",
  src\scripts\run_staging_migrations_9_12.py:456:                        "trg_canonical_period_date_order_insert",
> src\scripts\run_staging_migrations_9_12.py:457:                        "trg_canonical_period_date_order_update",
  src\scripts\run_staging_migrations_9_12.py:458:                    }
  src\scripts\run_staging_migrations_9_12.py:459:                    if not required_triggers.issubset(triggers):
  src\scripts\run_staging_migrations_9_12.py:460:                        raise StopRehearsal("Migration 12 Jalali
validation/period-order trigger set is incomplete")
  src\scripts\run_staging_migrations_9_12.py:463:            with engine.begin() as connection:
  src\scripts\run_staging_migrations_9_12.py:464:                connection.execute(text(
> src\scripts\run_staging_migrations_9_12.py:465:                    "INSERT INTO schema_migrations(version, name,
applied_at) "
  src\scripts\run_staging_migrations_9_12.py:466:                    "VALUES (:version, :name, :applied_at)"
  src\scripts\run_staging_migrations_9_12.py:467:                ), {"version": version, "name": migration.name,
  src\scripts\run_staging_migrations_9_12.py:468:                    "applied_at":
datetime.now(timezone.utc).replace(tzinfo=None)})
  src\scripts\seed_data.py:60:
  src\scripts\seed_data.py:61:    required_triggers = {
> src\scripts\seed_data.py:62:        "trg_industry_catalog_seed_history_no_update",
  src\scripts\seed_data.py:63:        "trg_industry_catalog_seed_history_no_delete",
  src\scripts\seed_data.py:64:        "trg_industry_catalog_seed_history_monotonic_insert",
  src\scripts\seed_data.py:65:    }
  src\scripts\seed_data.py:73:    }
  src\scripts\seed_data.py:74:    expected_fragments = {
> src\scripts\seed_data.py:75:        "trg_industry_catalog_seed_history_no_update": (
> src\scripts\seed_data.py:76:            "BEFORE UPDATE ON INDUSTRY_CATALOG_SEED_HISTORY",
  src\scripts\seed_data.py:77:            "INDUSTRY_SEED_HISTORY_IMMUTABLE",
  src\scripts\seed_data.py:78:        ),
  src\scripts\seed_data.py:79:        "trg_industry_catalog_seed_history_no_delete": (
  src\scripts\sqlite_migration_safety.py:27:    with path.open("rb") as stream:
  src\scripts\sqlite_migration_safety.py:28:        for block in iter(lambda: stream.read(1024 * 1024), b""):
> src\scripts\sqlite_migration_safety.py:29:            digest.update(block)
  src\scripts\sqlite_migration_safety.py:30:    return digest.hexdigest()
  src\scripts\sqlite_migration_safety.py:31:
  src\scripts\sqlite_migration_safety.py:32:
  src\tests\test_canonical_share_history.py:266:        ))}
  src\tests\test_canonical_share_history.py:267:    assert version == "canonical_share_history"
> src\tests\test_canonical_share_history.py:268:    assert {"trg_share_observations_no_update",
"trg_share_observations_no_delete",
  src\tests\test_canonical_share_history.py:269:            "trg_share_observation_insert_guard",
"trg_share_observation_supersedes_guard"}.issubset(triggers)
  src\tests\test_canonical_share_history.py:270:    assert "share_count_history" in tables and "corporate_actions" in
tables
  src\tests\test_canonical_share_history.py:271:    assert {"recorded_by", "change_reason"}.issubset(
  src\tests\test_canonical_share_history.py:276:
  src\tests\test_canonical_share_history.py:277:
> src\tests\test_canonical_share_history.py:278:def test_migration_eleven_rejects_in_place_share_update(share_session):
  src\tests\test_canonical_share_history.py:279:    session, company_id = share_session
  src\tests\test_canonical_share_history.py:280:    receipt = record_share_observation(
  src\tests\test_canonical_share_history.py:281:        session, company_id=company_id, shares_outstanding=100,
  src\tests\test_canonical_share_history.py:285:    with pytest.raises(DBAPIError,
match="SHARE_OBSERVATIONS_APPEND_ONLY"):
  src\tests\test_canonical_share_history.py:286:        session.execute(text(
> src\tests\test_canonical_share_history.py:287:            "UPDATE canonical_share_observations SET
shares_outstanding=200 "
  src\tests\test_canonical_share_history.py:288:            "WHERE share_observation_id=:id"
  src\tests\test_canonical_share_history.py:289:        ), {"id": receipt.share_observation_id})
  src\tests\test_canonical_share_history.py:290:
  src\tests\test_canonical_stage5_adapter.py:256:
  src\tests\test_canonical_stage5_adapter.py:257:    def load_shares_stub(*_args, **kwargs):
> src\tests\test_canonical_stage5_adapter.py:258:        captured_share_kwargs.update(kwargs)
  src\tests\test_canonical_stage5_adapter.py:259:        return share_result
  src\tests\test_canonical_stage5_adapter.py:260:
  src\tests\test_canonical_stage5_adapter.py:261:    monkeypatch.setattr(
  src\tests\test_canonical_stage5_adapter.py:266:
  src\tests\test_canonical_stage5_adapter.py:267:    def fake_forecast(_self, *args, **_kwargs):
> src\tests\test_canonical_stage5_adapter.py:268:        captured.update(args[3])
  src\tests\test_canonical_stage5_adapter.py:269:        chain = SimpleNamespace(assumptions={})
  src\tests\test_canonical_stage5_adapter.py:270:        return SimpleNamespace(
  src\tests\test_canonical_stage5_adapter.py:271:            assumptions={}, scenario_forecasts=SimpleNamespace(
  src\tests\test_canonical_stage6_adapter.py:159:    def read(_session, company_id, **kwargs):
  src\tests\test_canonical_stage6_adapter.py:160:        seen["company_id"] = company_id
> src\tests\test_canonical_stage6_adapter.py:161:        seen.update(kwargs)
  src\tests\test_canonical_stage6_adapter.py:162:        return facts
  src\tests\test_canonical_stage6_adapter.py:163:
  src\tests\test_canonical_stage6_adapter.py:164:    monkeypatch.setattr(canonical_adapter,
"load_canonical_financial_facts", read)
  src\tests\test_canonical_writer.py:381:    engine, _factory = db
  src\tests\test_canonical_writer.py:382:    with engine.begin() as connection:
> src\tests\test_canonical_writer.py:383:        connection.execute(text("CREATE TABLE preserved_legacy (id INTEGER
PRIMARY KEY, value TEXT NOT NULL)"))
> src\tests\test_canonical_writer.py:384:        connection.execute(text("INSERT INTO preserved_legacy VALUES (1,
'keep')"))
  src\tests\test_canonical_writer.py:385:    assert MigrationRunner(engine).upgrade() == 27
  src\tests\test_canonical_writer.py:386:    with engine.connect() as connection:
  src\tests\test_canonical_writer.py:387:        assert connection.execute(text("SELECT value FROM preserved_legacy
WHERE id=1")).scalar_one() == "keep"
  src\tests\test_canonical_writer.py:395:    assert MigrationRunner(engine).upgrade() == 8
  src\tests\test_canonical_writer.py:396:    with engine.begin() as connection:
> src\tests\test_canonical_writer.py:397:        connection.execute(text("CREATE TABLE legacy_sentinel (id INTEGER
PRIMARY KEY, payload TEXT NOT NULL)"))
> src\tests\test_canonical_writer.py:398:        connection.execute(text("INSERT INTO legacy_sentinel VALUES (1,
'preserve')"))
  src\tests\test_canonical_writer.py:399:    monkeypatch.setattr(migration_runner, "_migration_list", lambda:
migrations)
  src\tests\test_canonical_writer.py:400:    assert MigrationRunner(engine).upgrade() == 27
  src\tests\test_canonical_writer.py:401:    with engine.connect() as connection:
  src\tests\test_canonical_writer.py:419:        connection.execute(text("DROP INDEX IF EXISTS uq_company_ticker"))
  src\tests\test_canonical_writer.py:420:        connection.execute(text("DROP INDEX IF EXISTS
uq_company_codal_symbol"))
> src\tests\test_canonical_writer.py:421:        connection.execute(text("INSERT INTO industries (industry_code,
industry_name) VALUES ('BANK','Bank')"))
> src\tests\test_canonical_writer.py:422:        connection.execute(text("INSERT INTO companies (ticker, company_name,
industry_id, codal_symbol, status, is_active) VALUES
('DUP1','One',1,'DUP-CODAL','ACTIVE',1),('DUP2','Two',1,'DUP-CODAL','ACTIVE',1)"))
  src\tests\test_canonical_writer.py:423:    monkeypatch.setattr(migration_runner, "_migration_list", lambda:
all_migrations)
  src\tests\test_canonical_writer.py:424:    with pytest.raises(RuntimeError, match="duplicate legacy values"):
  src\tests\test_canonical_writer.py:425:        MigrationRunner(engine).upgrade()
  src\tests\test_canonical_writer.py:442:    with engine.begin() as connection:
  src\tests\test_canonical_writer.py:443:        connection.execute(text(
> src\tests\test_canonical_writer.py:444:            "INSERT INTO schema_migrations(version,name,applied_at) "
  src\tests\test_canonical_writer.py:445:            "VALUES (9, 'codal_excel_source_metadata', '2026-01-01')"
  src\tests\test_canonical_writer.py:446:        ))
  src\tests\test_canonical_writer.py:447:
  src\tests\test_canonical_writer.py:456:        assert ledger[9][1] == "canonical_jalali_excel_writer_after_legacy_v9"
  src\tests\test_canonical_writer.py:457:        assert ledger[10][1] ==
"market_fx_approval_scope_schema_after_legacy_v9"
> src\tests\test_canonical_writer.py:458:        assert {"canonical_approvals", "canonical_fact_provenance",
"market_daily", "fx_rates"}.issubset(
  src\tests\test_canonical_writer.py:459:            set(inspect(engine).get_table_names())
  src\tests\test_canonical_writer.py:460:        )
  src\tests\test_canonical_writer.py:461:    engine.dispose()
  src\tests\test_canonical_writer.py:465:    engine, _factory = db
  src\tests\test_canonical_writer.py:466:    with engine.connect() as connection:
> src\tests\test_canonical_writer.py:467:        indexes = {item["name"] for item in
inspect(engine).get_indexes("market_daily")}
> src\tests\test_canonical_writer.py:468:        fx_indexes = {item["name"] for item in
inspect(engine).get_indexes("fx_rates")}
  src\tests\test_canonical_writer.py:469:        approval_columns = {item["name"] for item in
inspect(engine).get_columns("canonical_approvals")}
  src\tests\test_canonical_writer.py:470:        provenance_columns = {item["name"] for item in
inspect(engine).get_columns("canonical_fact_provenance")}
  src\tests\test_canonical_writer.py:471:        versions = connection.execute(text("SELECT version FROM
schema_migrations ORDER BY version")).scalars().all()
> src\tests\test_canonical_writer.py:472:    assert "uq_market_daily_jalali_identity" in indexes
  src\tests\test_canonical_writer.py:473:    assert "uq_fx_jalali_identity" in fx_indexes
  src\tests\test_canonical_writer.py:474:    assert "scope_json" in approval_columns and "source_token" in
provenance_columns
  src\tests\test_canonical_writer.py:475:    assert versions == list(range(1, 28))
  src\tests\test_canonical_writer.py:478:
  src\tests\test_canonical_writer.py:479:@pytest.mark.parametrize("table_name,drop_index,insert_sql", [
> src\tests\test_canonical_writer.py:480:    ("market_daily", "uq_market_daily_jalali_identity",
> src\tests\test_canonical_writer.py:481:     "INSERT INTO market_daily
(company_id,jalali_year,jalali_month,jalali_day) VALUES (1,1404,1,1),(1,1404,1,1)"),
> src\tests\test_canonical_writer.py:482:    ("fx_rates", "uq_fx_jalali_identity",
> src\tests\test_canonical_writer.py:483:     "INSERT INTO fx_rates
(jalali_year,jalali_month,jalali_day,currency_from,currency_to,rate,rate_type) "
  src\tests\test_canonical_writer.py:484:     "VALUES
(1404,1,1,'USD','IRR',100,'FREE_MARKET'),(1404,1,1,'USD','IRR',101,'FREE_MARKET')"),
  src\tests\test_canonical_writer.py:485:])
  src\tests\test_canonical_writer.py:486:def test_migration_ten_duplicate_preflight_rolls_back_and_preserves_rows(
  src\tests\test_canonical_writer.py:491:    monkeypatch.setattr(migration_runner, "_migration_list", lambda:
migrations[:9])
  src\tests\test_canonical_writer.py:492:    assert MigrationRunner(engine).upgrade() == 9
> src\tests\test_canonical_writer.py:493:    if table_name == "market_daily":
  src\tests\test_canonical_writer.py:494:        with engine.begin() as connection:
> src\tests\test_canonical_writer.py:495:            connection.execute(text("INSERT INTO industries
(industry_code,industry_name) VALUES ('BANK','Bank')"))
> src\tests\test_canonical_writer.py:496:            connection.execute(text("INSERT INTO companies
(ticker,company_name,industry_id,status,is_active) VALUES ('DUP','Duplicate',1,'ACTIVE',1)"))
  src\tests\test_canonical_writer.py:497:    with engine.begin() as connection:
  src\tests\test_canonical_writer.py:498:        connection.execute(text(f'DROP INDEX "{drop_index}"'))
  src\tests\test_canonical_writer.py:499:        connection.execute(text(insert_sql))
  src\tests\test_canonical_writer.py:512:    with engine.begin() as connection:
  src\tests\test_canonical_writer.py:513:        connection.execute(text(
> src\tests\test_canonical_writer.py:514:            "CREATE TABLE fx_rates (fx_rate_id INTEGER PRIMARY KEY, rate_type
TEXT NOT NULL, "
  src\tests\test_canonical_writer.py:515:            "CONSTRAINT chk_fx_rate_type CHECK (rate_type IN
('FREE_MARKET','OPERATIONAL','OFFICIAL','ESTIMATED','MANUAL_OPERATOR')))"
  src\tests\test_canonical_writer.py:516:        ))
> src\tests\test_canonical_writer.py:517:        connection.execute(text("INSERT INTO fx_rates VALUES
(1,'FREE_MARKET')"))
> src\tests\test_canonical_writer.py:518:        connection.execute(text("CREATE TABLE fx_rates__migration10 (payload
TEXT NOT NULL)"))
> src\tests\test_canonical_writer.py:519:        connection.execute(text("INSERT INTO fx_rates__migration10 VALUES
('preserve')"))
  src\tests\test_canonical_writer.py:520:    with engine.connect() as connection:
  src\tests\test_canonical_writer.py:521:        with pytest.raises(RuntimeError, match="reserved temporary name"):
> src\tests\test_canonical_writer.py:522:            migration_runner._sqlite_rebuild_rate_type_check(connection,
"fx_rates")
  src\tests\test_canonical_writer.py:523:    with engine.connect() as connection:
> src\tests\test_canonical_writer.py:524:        assert connection.execute(text("SELECT payload FROM
fx_rates__migration10")).scalar_one() == "preserve"
  src\tests\test_canonical_writer.py:525:    engine.dispose()
  src\tests\test_canonical_writer.py:526:
  src\tests\test_canonical_writer.py:527:
  src\tests\test_canonical_writer.py:1248:
  src\tests\test_canonical_writer.py:1249:    def capture_engine(_self, company_id_arg, period_id_arg, industry_code,
context, **kwargs):
> src\tests\test_canonical_writer.py:1250:        captured.update({"company_id": company_id_arg, "period_id":
period_id_arg,
  src\tests\test_canonical_writer.py:1251:                         "industry_code": industry_code, "context": context,
  src\tests\test_canonical_writer.py:1252:                         "kwargs": kwargs})
  src\tests\test_canonical_writer.py:1253:        chains = [SimpleNamespace(assumptions={}) for _ in range(3)]
  src\tests\test_codal_extraction.py:120:    runs =
session.query(IngestionRun).order_by(IngestionRun.ingestion_id).all()
  src\tests\test_codal_extraction.py:121:    assert [run.status for run in runs] == ["COMPLETED", "COMPLETED"]
> src\tests\test_codal_extraction.py:122:    assert runs[1].records_updated == 1 and runs[1].records_inserted == 0
  src\tests\test_codal_extraction.py:123:
  src\tests\test_codal_extraction.py:124:
  src\tests\test_codal_extraction.py:125:def
test_later_publication_preserves_version_history_and_point_in_time_selection(session):
  src\tests\test_company_fiscal_calendar_ui.py:7:    class Menu:
  src\tests\test_company_fiscal_calendar_ui.py:8:        def add_command(self, **kwargs):
> src\tests\test_company_fiscal_calendar_ui.py:9:            calls.update(kwargs)
  src\tests\test_company_fiscal_calendar_ui.py:10:
  src\tests\test_company_fiscal_calendar_ui.py:11:    class Window:
  src\tests\test_company_fiscal_calendar_ui.py:12:        def __init__(self, parent):
  src\tests\test_company_fiscal_calendar_ui.py:25:
  src\tests\test_company_fiscal_calendar_ui.py:26:
> src\tests\test_company_fiscal_calendar_ui.py:27:def
test_company_fiscal_calendar_ui_loads_and_explicitly_updates_saved_month(monkeypatch):
  src\tests\test_company_fiscal_calendar_ui.py:28:    from sqlalchemy import create_engine
  src\tests\test_company_fiscal_calendar_ui.py:29:    from sqlalchemy.orm import Session, sessionmaker
  src\tests\test_company_fiscal_calendar_ui.py:30:
  src\tests\test_company_registration_ui.py:7:    class Menu:
  src\tests\test_company_registration_ui.py:8:        def add_command(self, **kwargs):
> src\tests\test_company_registration_ui.py:9:            calls.update(kwargs)
  src\tests\test_company_registration_ui.py:10:
  src\tests\test_company_registration_ui.py:11:    class Window:
  src\tests\test_company_registration_ui.py:12:        def __init__(self, parent, on_registered=None):
  src\tests\test_feed_profile_migration.py:132:        with engine.begin() as connection:
  src\tests\test_feed_profile_migration.py:133:            connection.exec_driver_sql(
> src\tests\test_feed_profile_migration.py:134:                "INSERT INTO
feed_profiles(domain,profile_key,company_id,created_at,created_by) "
  src\tests\test_feed_profile_migration.py:135:                "VALUES ('FX','blocked',NULL,'2026-12-18
00:00:00','test')"
  src\tests\test_feed_profile_migration.py:136:            )
  src\tests\test_feed_profile_migration.py:137:            profile_id = connection.exec_driver_sql(
  src\tests\test_feed_profile_migration.py:140:            try:
  src\tests\test_feed_profile_migration.py:141:                connection.exec_driver_sql(
> src\tests\test_feed_profile_migration.py:142:                    "INSERT INTO
feed_profile_versions(feed_profile_id,version_number,"
  src\tests\test_feed_profile_migration.py:143:
"config_schema_version,config_sha256,status,created_at,created_by) "
  src\tests\test_feed_profile_migration.py:144:                    "VALUES (?,1,1,?,'APPROVED','2026-12-18
00:00:00','test')",
  src\tests\test_feed_profile_migration.py:145:                    (profile_id, "a" * 64),
  src\tests\test_historical_v9_recovery_lineage.py:28:        )
  src\tests\test_historical_v9_recovery_lineage.py:29:        connection.execute(text(
> src\tests\test_historical_v9_recovery_lineage.py:30:            "INSERT INTO
schema_migrations(version,name,applied_at) "
  src\tests\test_historical_v9_recovery_lineage.py:31:            "VALUES (9,'codal_excel_source_metadata','2026-11-07
11:15:36')"
  src\tests\test_historical_v9_recovery_lineage.py:32:        ))
  src\tests\test_historical_v9_recovery_lineage.py:33:
  src\tests\test_historical_v9_recovery_lineage.py:48:    with engine.begin() as connection:
  src\tests\test_historical_v9_recovery_lineage.py:49:        connection.exec_driver_sql(
> src\tests\test_historical_v9_recovery_lineage.py:50:            "CREATE TABLE lineage_rehearsal_sentinel
(sentinel_key TEXT PRIMARY KEY, sentinel_value TEXT NOT NULL)"
  src\tests\test_historical_v9_recovery_lineage.py:51:        )
  src\tests\test_historical_v9_recovery_lineage.py:52:        connection.execute(text(
> src\tests\test_historical_v9_recovery_lineage.py:53:            "INSERT INTO
lineage_rehearsal_sentinel(sentinel_key,sentinel_value) "
  src\tests\test_historical_v9_recovery_lineage.py:54:            "VALUES ('historical-v9','preserve-through-v20')"
  src\tests\test_historical_v9_recovery_lineage.py:55:        ))
  src\tests\test_historical_v9_recovery_lineage.py:56:        connection.execute(text(
> src\tests\test_historical_v9_recovery_lineage.py:57:            "INSERT INTO forecast_versions "
  src\tests\test_historical_v9_recovery_lineage.py:58:            "(company_id, forecast_period_id, forecast_horizon,
scenario, "
  src\tests\test_historical_v9_recovery_lineage.py:59:            "version_number, forecast_timestamp,
data_cutoff_datetime, "
  src\tests\test_historical_v9_recovery_lineage.py:60:            "model_version, forecast_method, data_quality,
baseline_method, industry_code) "
  src\tests\test_historical_v9_recovery_lineage.py:66:        )).scalar_one()
  src\tests\test_historical_v9_recovery_lineage.py:67:        connection.execute(text(
> src\tests\test_historical_v9_recovery_lineage.py:68:            "INSERT INTO
forecast_input_refs(forecast_version_id,fact_key) "
  src\tests\test_historical_v9_recovery_lineage.py:69:            "VALUES (:forecast_id,'REVENUE')"
  src\tests\test_historical_v9_recovery_lineage.py:70:        ), {"forecast_id": forecast_id})
  src\tests\test_historical_v9_recovery_lineage.py:71:
  src\tests\test_historical_v9_recovery_lineage.py:111:        (24, "versioned_feed_profile_catalog_after_legacy_v9"),
  src\tests\test_historical_v9_recovery_lineage.py:112:        (25, "market_csv_source_columns_after_legacy_v9"),
> src\tests\test_historical_v9_recovery_lineage.py:113:        (26,
"market_daily_correction_workflow_after_legacy_v9"),
  src\tests\test_historical_v9_recovery_lineage.py:114:        (27, "application_user_authentication_after_legacy_v9"),
  src\tests\test_historical_v9_recovery_lineage.py:115:        (28,
"historical_share_effective_dates_before_onboarding_after_legacy_v9"),
  src\tests\test_historical_v9_recovery_lineage.py:116:    ]
  src\tests\test_historical_v9_recovery_lineage.py:132:    assert {
  src\tests\test_historical_v9_recovery_lineage.py:133:        "trg_template_node_parent_insert",
> src\tests\test_historical_v9_recovery_lineage.py:134:        "trg_template_node_parent_update",
  src\tests\test_historical_v9_recovery_lineage.py:135:        "trg_template_header_binding_insert",
> src\tests\test_historical_v9_recovery_lineage.py:136:        "trg_template_header_binding_update",
  src\tests\test_historical_v9_recovery_lineage.py:137:        "trg_template_version_immutable",
> src\tests\test_historical_v9_recovery_lineage.py:138:        "trg_template_parent_bounds_update",
  src\tests\test_historical_v9_recovery_lineage.py:139:        "trg_template_span_no_overlap_insert",
  src\tests\test_historical_v9_recovery_lineage.py:140:        "trg_template_span_body_insert",
  src\tests\test_historical_v9_recovery_lineage.py:141:        "trg_template_span_slot_insert",
  src\tests\test_historical_v9_recovery_lineage.py:142:        "trg_template_span_cross_node_insert",
> src\tests\test_historical_v9_recovery_lineage.py:143:        "trg_template_span_cross_node_update",
> src\tests\test_historical_v9_recovery_lineage.py:144:        "trg_template_body_range_update_guard",
  src\tests\test_historical_v9_recovery_lineage.py:145:        "trg_template_body_range_delete_guard",
> src\tests\test_historical_v9_recovery_lineage.py:146:        "trg_template_slot_span_update_guard",
  src\tests\test_historical_v9_recovery_lineage.py:147:        "trg_template_slot_span_delete_guard",
> src\tests\test_historical_v9_recovery_lineage.py:148:        "trg_template_header_binding_update_guard",
  src\tests\test_historical_v9_recovery_lineage.py:149:        "trg_template_header_binding_delete_guard",
  src\tests\test_historical_v9_recovery_lineage.py:150:        "trg_canonical_fact_conversion_policy_insert",
> src\tests\test_historical_v9_recovery_lineage.py:151:        "trg_canonical_fact_conversion_policy_update",
  src\tests\test_historical_v9_recovery_lineage.py:152:    }.issubset(catalog_triggers)
  src\tests\test_historical_v9_recovery_lineage.py:153:    engine.dispose()
  src\tests\test_historical_v9_recovery_lineage.py:154:
  src\tests\test_historical_v9_recovery_lineage.py:161:    with engine.begin() as connection:
  src\tests\test_historical_v9_recovery_lineage.py:162:        connection.execute(text(
> src\tests\test_historical_v9_recovery_lineage.py:163:            "INSERT INTO
schema_migrations(version,name,applied_at) "
  src\tests\test_historical_v9_recovery_lineage.py:164:            "VALUES (9,'unrecognized_migration','2026-11-07
11:15:36')"
  src\tests\test_historical_v9_recovery_lineage.py:165:        ))
  src\tests\test_historical_v9_recovery_lineage.py:166:
  src\tests\test_historical_v9_recovery_lineage.py:201:    assert {
  src\tests\test_historical_v9_recovery_lineage.py:202:        "trg_template_node_parent_insert",
> src\tests\test_historical_v9_recovery_lineage.py:203:        "trg_template_node_parent_update",
  src\tests\test_historical_v9_recovery_lineage.py:204:        "trg_template_header_binding_insert",
> src\tests\test_historical_v9_recovery_lineage.py:205:        "trg_template_header_binding_update",
  src\tests\test_historical_v9_recovery_lineage.py:206:        "trg_template_version_immutable",
> src\tests\test_historical_v9_recovery_lineage.py:207:        "trg_template_parent_bounds_update",
  src\tests\test_historical_v9_recovery_lineage.py:208:        "trg_template_span_no_overlap_insert",
  src\tests\test_historical_v9_recovery_lineage.py:209:        "trg_template_span_body_insert",
  src\tests\test_historical_v9_recovery_lineage.py:210:        "trg_template_span_slot_insert",
  src\tests\test_historical_v9_recovery_lineage.py:211:        "trg_template_span_cross_node_insert",
> src\tests\test_historical_v9_recovery_lineage.py:212:        "trg_template_span_cross_node_update",
> src\tests\test_historical_v9_recovery_lineage.py:213:        "trg_template_body_range_update_guard",
  src\tests\test_historical_v9_recovery_lineage.py:214:        "trg_template_body_range_delete_guard",
> src\tests\test_historical_v9_recovery_lineage.py:215:        "trg_template_slot_span_update_guard",
  src\tests\test_historical_v9_recovery_lineage.py:216:        "trg_template_slot_span_delete_guard",
> src\tests\test_historical_v9_recovery_lineage.py:217:        "trg_template_header_binding_update_guard",
  src\tests\test_historical_v9_recovery_lineage.py:218:        "trg_template_header_binding_delete_guard",
  src\tests\test_historical_v9_recovery_lineage.py:219:        "trg_canonical_fact_conversion_policy_insert",
> src\tests\test_historical_v9_recovery_lineage.py:220:        "trg_canonical_fact_conversion_policy_update",
  src\tests\test_historical_v9_recovery_lineage.py:221:    }.issubset(catalog_triggers)
  src\tests\test_historical_v9_recovery_lineage.py:222:    engine.dispose()
  src\tests\test_historical_v9_recovery_lineage.py:223:
  src\tests\test_historical_v9_recovery_lineage.py:230:    with engine.begin() as connection:
  src\tests\test_historical_v9_recovery_lineage.py:231:        connection.execute(text(
> src\tests\test_historical_v9_recovery_lineage.py:232:            "INSERT INTO
canonical_reports(external_report_id,company_id,report_type_id,title,created_at) "
  src\tests\test_historical_v9_recovery_lineage.py:233:            "VALUES
('legacy-report',1,'LEGACY_UNKNOWN','Legacy','2026-01-01 00:00:00')"
  src\tests\test_historical_v9_recovery_lineage.py:234:        ))
  src\tests\test_historical_v9_recovery_lineage.py:235:    monkeypatch.setattr(migration_runner, "_migration_list",
lambda: migrations)
  src\tests\test_historical_v9_recovery_lineage.py:269:    with engine.begin() as connection:
  src\tests\test_historical_v9_recovery_lineage.py:270:        connection.execute(text(
> src\tests\test_historical_v9_recovery_lineage.py:271:            "INSERT INTO
schema_migrations(version,name,applied_at) "
  src\tests\test_historical_v9_recovery_lineage.py:272:            "VALUES
(9,'codal_excel_source_metadata','2026-12-16 00:00:00')"
  src\tests\test_historical_v9_recovery_lineage.py:273:        ))
  src\tests\test_historical_v9_recovery_lineage.py:274:
  src\tests\test_historical_v9_recovery_lineage.py:305:    with engine.begin() as connection:
  src\tests\test_historical_v9_recovery_lineage.py:306:        connection.exec_driver_sql(
> src\tests\test_historical_v9_recovery_lineage.py:307:            "CREATE TABLE schema_migrations ("
  src\tests\test_historical_v9_recovery_lineage.py:308:            "version INTEGER PRIMARY KEY, name VARCHAR(200) NOT
NULL, applied_at DATETIME NOT NULL)"
  src\tests\test_historical_v9_recovery_lineage.py:309:        )
  src\tests\test_historical_v9_recovery_lineage.py:310:        connection.execute(text(
> src\tests\test_historical_v9_recovery_lineage.py:311:            "INSERT INTO
schema_migrations(version,name,applied_at) "
  src\tests\test_historical_v9_recovery_lineage.py:312:            "VALUES (1,'legacy_baseline','2026-12-16 00:00:00')"
  src\tests\test_historical_v9_recovery_lineage.py:313:        ))
  src\tests\test_historical_v9_recovery_lineage.py:314:
  src\tests\test_industry_seed.py:57:        with pytest.raises(IntegrityError,
match="INDUSTRY_SEED_HISTORY_IMMUTABLE"):
  src\tests\test_industry_seed.py:58:            connection.exec_driver_sql(
> src\tests\test_industry_seed.py:59:                "UPDATE industry_catalog_seed_history SET definition_sha256 = '"
+ "0" * 64 + "' WHERE seed_version=1"
  src\tests\test_industry_seed.py:60:            )
  src\tests\test_industry_seed.py:61:        with pytest.raises(IntegrityError,
match="INDUSTRY_SEED_HISTORY_IMMUTABLE"):
  src\tests\test_industry_seed.py:62:            connection.exec_driver_sql(
  src\tests\test_industry_seed.py:140:        with pytest.raises(IntegrityError,
match="INDUSTRY_SEED_HISTORY_NON_MONOTONIC"):
  src\tests\test_industry_seed.py:141:            connection.exec_driver_sql(
> src\tests\test_industry_seed.py:142:                "INSERT INTO industry_catalog_seed_history "
  src\tests\test_industry_seed.py:143:                "(seed_version,catalog_name,definition_sha256,applied_at) "
  src\tests\test_industry_seed.py:144:                "VALUES (1,'INDUSTRY','" + "1" * 64 + "',CURRENT_TIMESTAMP)"
  src\tests\test_industry_seed.py:145:            )
  src\tests\test_industry_seed.py:217:    with engine.begin() as connection:
  src\tests\test_industry_seed.py:218:        connection.exec_driver_sql(
> src\tests\test_industry_seed.py:219:            "DROP TRIGGER trg_industry_catalog_seed_history_no_update"
  src\tests\test_industry_seed.py:220:        )
  src\tests\test_industry_seed.py:221:        connection.exec_driver_sql(
> src\tests\test_industry_seed.py:222:            "CREATE TRIGGER trg_industry_catalog_seed_history_no_update "
> src\tests\test_industry_seed.py:223:            "BEFORE UPDATE ON industry_catalog_seed_history "
  src\tests\test_industry_seed.py:224:            "BEGIN SELECT 1; END"
  src\tests\test_industry_seed.py:225:        )
  src\tests\test_industry_seed.py:226:    monkeypatch.setattr(seed_data, "SessionLocal", session_factory)
  src\tests\test_ingestion_fx.py:12:
  src\tests\test_ingestion_fx.py:13:from src.core.database import Base
> src\tests\test_ingestion_fx.py:14:from src.ingestion.service import FxRateInput, ingest_fx_rates, ingest_fx_xlsx
  src\tests\test_ingestion_fx.py:15:from src.ingestion.fx.validator import validate_fx_input
  src\tests\test_ingestion_fx.py:16:from src.migrations.runner import MigrationRunner
  src\tests\test_ingestion_fx.py:17:from src.models.audit import IngestionRun
  src\tests\test_ingestion_fx.py:33:def test_free_market_and_operational_are_stored_separately(session):
  src\tests\test_ingestion_fx.py:34:    """CHANGE-001: same date/pair with different rate_type must both persist."""
> src\tests\test_ingestion_fx.py:35:    result = ingest_fx_rates(
  src\tests\test_ingestion_fx.py:36:        session,
  src\tests\test_ingestion_fx.py:37:        [
  src\tests\test_ingestion_fx.py:38:            FxRateInput(
  src\tests\test_ingestion_fx.py:71:
  src\tests\test_ingestion_fx.py:72:def test_fx_replay_conflict_does_not_overwrite_jalali(session):
> src\tests\test_ingestion_fx.py:73:    r1 = ingest_fx_rates(
  src\tests\test_ingestion_fx.py:74:        session,
  src\tests\test_ingestion_fx.py:75:        [
  src\tests\test_ingestion_fx.py:76:            FxRateInput(
  src\tests\test_ingestion_fx.py:87:    assert session.query(FXRate).count() == 1
  src\tests\test_ingestion_fx.py:88:
> src\tests\test_ingestion_fx.py:89:    r2 = ingest_fx_rates(
  src\tests\test_ingestion_fx.py:90:        session,
  src\tests\test_ingestion_fx.py:91:        [
  src\tests\test_ingestion_fx.py:92:            FxRateInput(
  src\tests\test_ingestion_fx.py:101:    )
  src\tests\test_ingestion_fx.py:102:    assert r2.status == "FAILED"
> src\tests\test_ingestion_fx.py:103:    assert r2.records_updated == 0
  src\tests\test_ingestion_fx.py:104:    assert r2.records_invalid == 1
  src\tests\test_ingestion_fx.py:105:    assert r2.records_inserted == 0
  src\tests\test_ingestion_fx.py:106:    assert session.query(FXRate).count() == 1
  src\tests\test_ingestion_fx.py:111:
  src\tests\test_ingestion_fx.py:112:def test_invalid_rate_type_and_non_positive_rate_fail_explicitly(session):
> src\tests\test_ingestion_fx.py:113:    result = ingest_fx_rates(
  src\tests\test_ingestion_fx.py:114:        session,
  src\tests\test_ingestion_fx.py:115:        [
  src\tests\test_ingestion_fx.py:116:            FxRateInput(rate=Decimal("100"), rate_type="BLACK_MARKET",
rate_date=date(2024, 6, 1)),
  src\tests\test_ingestion_fx.py:128:
  src\tests\test_ingestion_fx.py:129:def test_operational_never_defaults_to_free_market(session):
> src\tests\test_ingestion_fx.py:130:    ingest_fx_rates(
  src\tests\test_ingestion_fx.py:131:        session,
  src\tests\test_ingestion_fx.py:132:        [
  src\tests\test_ingestion_fx.py:133:            FxRateInput(
  src\tests\test_ingestion_fx.py:157:
  src\tests\test_ingestion_fx.py:158:def test_fx_ingestion_run_audit(session):
> src\tests\test_ingestion_fx.py:159:    result = ingest_fx_rates(
  src\tests\test_ingestion_fx.py:160:        session,
  src\tests\test_ingestion_fx.py:161:        [
  src\tests\test_ingestion_fx.py:162:            FxRateInput(rate=Decimal("620000"), rate_type="FREE_MARKET",
jalali_year=1404, jalali_month=8, jalali_day=1),
  src\tests\test_ingestion_fx.py:174:
  src\tests\test_ingestion_fx.py:175:def test_same_month_across_years_fx(session):
> src\tests\test_ingestion_fx.py:176:    """jalali_month independent of year — same policy as market_daily."""
> src\tests\test_ingestion_fx.py:177:    ingest_fx_rates(
  src\tests\test_ingestion_fx.py:178:        session,
  src\tests\test_ingestion_fx.py:179:        [
  src\tests\test_ingestion_fx.py:180:            FxRateInput(rate=Decimal("100"), rate_type="FREE_MARKET",
jalali_year=1402, jalali_month=2, jalali_day=1),
  src\tests\test_ingestion_fx.py:234:
  src\tests\test_ingestion_fx.py:235:    # Supported legacy Rial inputs pass through unchanged; service performs no
unit conversion.
> src\tests\test_ingestion_fx.py:236:    r_ops = ingest_fx_rates(session, [FxRateInput(
  src\tests\test_ingestion_fx.py:237:        rate=Decimal("687390"), rate_type="OPERATIONAL", jalali_year=1404,
  src\tests\test_ingestion_fx.py:238:        jalali_month=1, jalali_day=5, source="OPS_XLSX")])
  src\tests\test_ingestion_fx.py:239:    assert r_ops.records_inserted == 1
  src\tests\test_ingestion_fx.py:242:
  src\tests\test_ingestion_fx.py:243:def test_fx_ingestion_rejects_invalid_and_partial_jalali_identities(session):
> src\tests\test_ingestion_fx.py:244:    result = ingest_fx_rates(
  src\tests\test_ingestion_fx.py:245:        session,
  src\tests\test_ingestion_fx.py:246:        [
  src\tests\test_ingestion_fx.py:247:            FxRateInput(rate=Decimal("100"), rate_type="FREE_MARKET",
  src\tests\test_ingestion_fx.py:283:    version = runner.upgrade()
  src\tests\test_ingestion_fx.py:284:    assert version >= 6
> src\tests\test_ingestion_fx.py:285:    cols = {c["name"] for c in inspect(engine).get_columns("fx_rates")}
  src\tests\test_ingestion_fx.py:286:    assert {"jalali_year", "jalali_month", "jalali_day"}.issubset(cols)
  src\tests\test_ingestion_fx.py:287:    assert runner.upgrade() == version
  src\tests\test_ingestion_ohlc.py:223:    company = session.query(Company).one()
  src\tests\test_ingestion_ohlc.py:224:    # Reproduce duplicate rows from a legacy schema without Migration 10's
index.
> src\tests\test_ingestion_ohlc.py:225:    session.execute(text("DROP INDEX uq_market_daily_jalali_identity"))
  src\tests\test_ingestion_ohlc.py:226:    _add_market_observation(session, company.company_id, (1403, 1, 8),
close_price=105)
  src\tests\test_ingestion_ohlc.py:227:    _add_market_observation(session, company.company_id, (1403, 1, 8),
close_price=106)
  src\tests\test_ingestion_ohlc.py:228:
  src\tests\test_ingestion_ohlc.py:298:    assert r2.status == "FAILED"
  src\tests\test_ingestion_ohlc.py:299:    assert session.query(MarketDaily).count() == 2
> src\tests\test_ingestion_ohlc.py:300:    assert r2.records_updated == 0
  src\tests\test_ingestion_ohlc.py:301:    assert r2.records_duplicated == 0
  src\tests\test_ingestion_ohlc.py:302:    assert r2.records_invalid == 2
  src\tests\test_ingestion_ohlc.py:303:    selected = select_market_price_as_of(session, company.company_id, (1402, 1,
9))
  src\tests\test_ingestion_ohlc.py:320:    assert version >= 5
  src\tests\test_ingestion_ohlc.py:321:
> src\tests\test_ingestion_ohlc.py:322:    cols = {c["name"] for c in inspect(engine).get_columns("market_daily")}
  src\tests\test_ingestion_ohlc.py:323:    assert "jalali_year" in cols
  src\tests\test_ingestion_ohlc.py:324:    assert "jalali_month" in cols
  src\tests\test_ingestion_ohlc.py:325:    assert "jalali_day" in cols
  src\tests\test_inspect_company_industry_state.py:18:    connection.row_factory = sqlite3.Row
  src\tests\test_inspect_company_industry_state.py:19:    connection.executescript("""
> src\tests\test_inspect_company_industry_state.py:20:        CREATE TABLE industries (
  src\tests\test_inspect_company_industry_state.py:21:            industry_id INTEGER PRIMARY KEY,
  src\tests\test_inspect_company_industry_state.py:22:            industry_code TEXT NOT NULL,
  src\tests\test_inspect_company_industry_state.py:23:            industry_name TEXT NOT NULL,
  src\tests\test_inspect_company_industry_state.py:24:            parent_industry_id INTEGER
  src\tests\test_inspect_company_industry_state.py:25:        );
> src\tests\test_inspect_company_industry_state.py:26:        CREATE TABLE companies (
  src\tests\test_inspect_company_industry_state.py:27:            company_id INTEGER PRIMARY KEY,
  src\tests\test_inspect_company_industry_state.py:28:            ticker TEXT,
  src\tests\test_inspect_company_industry_state.py:29:            codal_symbol TEXT,
  src\tests\test_inspect_company_industry_state.py:37:        CREATE UNIQUE INDEX uq_company_codal_symbol
  src\tests\test_inspect_company_industry_state.py:38:            ON companies(codal_symbol) WHERE codal_symbol IS NOT
NULL;
> src\tests\test_inspect_company_industry_state.py:39:        INSERT INTO industries VALUES (1, 'BANK', 'Banks', NULL);
> src\tests\test_inspect_company_industry_state.py:40:        INSERT INTO industries VALUES (2, 'FOOD', 'Food', 1);
> src\tests\test_inspect_company_industry_state.py:41:        INSERT INTO industries VALUES (3, 'EXTRA', 'Unexpected',
NULL);
> src\tests\test_inspect_company_industry_state.py:42:        INSERT INTO companies VALUES (1, 'AAA', 'CODAL_A', 'N1',
'ACTIVE', 1, 'now', 1);
> src\tests\test_inspect_company_industry_state.py:43:        INSERT INTO companies VALUES (2, '', NULL, NULL,
'INACTIVE', 0, NULL, 2);
> src\tests\test_inspect_company_industry_state.py:44:        INSERT INTO companies VALUES (3, 'BBB', 'CODAL_B', NULL,
NULL, 1, 'now', 1);
  src\tests\test_inspect_company_industry_state.py:45:    """)
  src\tests\test_inspect_company_industry_state.py:46:    return connection
  src\tests\test_inspect_company_industry_state.py:47:
  src\tests\test_inspect_company_industry_state.py:96:    try:
  src\tests\test_inspect_company_industry_state.py:97:        connection.execute(
> src\tests\test_inspect_company_industry_state.py:98:            "UPDATE industries SET industry_name = 'Changed
name' "
  src\tests\test_inspect_company_industry_state.py:99:            "WHERE industry_code = 'BANK'"
  src\tests\test_inspect_company_industry_state.py:100:        )
  src\tests\test_inspect_company_industry_state.py:101:        result = _collect_company_industry_evidence(connection,
CATALOG)
  src\tests\test_inspect_company_industry_state.py:113:    connection.row_factory = sqlite3.Row
  src\tests\test_inspect_company_industry_state.py:114:    connection.executescript("""
> src\tests\test_inspect_company_industry_state.py:115:        CREATE TABLE industries (
  src\tests\test_inspect_company_industry_state.py:116:            industry_id INTEGER PRIMARY KEY,
  src\tests\test_inspect_company_industry_state.py:117:            industry_code TEXT,
  src\tests\test_inspect_company_industry_state.py:118:            industry_name TEXT
  src\tests\test_inspect_company_industry_state.py:119:        );
> src\tests\test_inspect_company_industry_state.py:120:        CREATE TABLE companies (
  src\tests\test_inspect_company_industry_state.py:121:            company_id INTEGER PRIMARY KEY,
  src\tests\test_inspect_company_industry_state.py:122:            ticker TEXT
  src\tests\test_inspect_company_industry_state.py:123:        );
> src\tests\test_inspect_company_industry_state.py:124:        INSERT INTO industries VALUES (1, 'BANK', 'Banks');
> src\tests\test_inspect_company_industry_state.py:125:        INSERT INTO companies VALUES (1, 'AAA');
  src\tests\test_inspect_company_industry_state.py:126:    """)
  src\tests\test_inspect_company_industry_state.py:127:    try:
  src\tests\test_inspect_company_industry_state.py:128:        result = _collect_company_industry_evidence(connection,
CATALOG)
  src\tests\test_inspect_company_industry_state.py:145:    connection = sqlite3.connect(":memory:")
  src\tests\test_inspect_company_industry_state.py:146:    connection.row_factory = sqlite3.Row
> src\tests\test_inspect_company_industry_state.py:147:    connection.execute("CREATE TABLE companies (company_id
INTEGER PRIMARY KEY)")
  src\tests\test_inspect_company_industry_state.py:148:    try:
  src\tests\test_inspect_company_industry_state.py:149:        with pytest.raises(RuntimeError, match="Required
companies/industries table"):
  src\tests\test_inspect_company_industry_state.py:150:            _collect_company_industry_evidence(connection,
CATALOG)
  src\tests\test_market_daily_correction.py:5:from sqlalchemy.orm import sessionmaker
  src\tests\test_market_daily_correction.py:6:
> src\tests\test_market_daily_correction.py:7:from src.ingestion.market.correction import correct_market_daily
  src\tests\test_market_daily_correction.py:8:from src.migrations.runner import MigrationRunner
  src\tests\test_market_daily_correction.py:9:from src.models.entity import Company, Industry
  src\tests\test_market_daily_correction.py:10:from src.models.market import MarketDaily, MarketDailyCorrection
  src\tests\test_market_daily_correction.py:65:    session.rollback()
  src\tests\test_market_daily_correction.py:66:
> src\tests\test_market_daily_correction.py:67:    correction = correct_market_daily(
  src\tests\test_market_daily_correction.py:68:        session, market_data_id=row_id,
  src\tests\test_market_daily_correction.py:69:        corrected_values={"close_price": Decimal("106")},
  src\tests\test_market_daily_correction.py:70:        reason="Corrected close from verified exchange record",
  src\tests\test_market_daily_correction.py:82:    with pytest.raises(Exception,
match="MARKET_ECONOMIC_KEY_IMMUTABLE"):
  src\tests\test_market_daily_correction.py:83:        session.execute(
> src\tests\test_market_daily_correction.py:84:            text("UPDATE market_daily SET jalali_day=11 WHERE
market_data_id=:id"),
  src\tests\test_market_daily_correction.py:85:            {"id": row_id},
  src\tests\test_market_daily_correction.py:86:        )
  src\tests\test_market_daily_correction.py:87:    session.rollback()
  src\tests\test_market_daily_correction.py:91:    session, row = db
  src\tests\test_market_daily_correction.py:92:    with pytest.raises(ValueError,
match="MARKET_CORRECTION_REASON_REQUIRED"):
> src\tests\test_market_daily_correction.py:93:        correct_market_daily(
  src\tests\test_market_daily_correction.py:94:            session, market_data_id=row.market_data_id,
  src\tests\test_market_daily_correction.py:95:            corrected_values={"close_price": Decimal("106")},
  src\tests\test_market_daily_correction.py:96:            reason=" ", authorizer=_AllowMarketCorrection(),
  src\tests\test_market_daily_correction.py:97:        )
  src\tests\test_market_daily_correction.py:98:    with pytest.raises(PermissionError,
match="MARKET_CORRECTION_AUTHENTICATED_ACTOR_REQUIRED"):
> src\tests\test_market_daily_correction.py:99:        correct_market_daily(
  src\tests\test_market_daily_correction.py:100:            session, market_data_id=row.market_data_id,
  src\tests\test_market_daily_correction.py:101:            corrected_values={"close_price": Decimal("106")},
  src\tests\test_market_daily_correction.py:102:            reason="valid reason",
authorizer=_MissingActorMarketCorrection(),
  src\tests\test_market_daily_correction.py:103:        )
  src\tests\test_market_daily_correction.py:104:    with pytest.raises(ValueError,
match="MARKET_CORRECTION_NO_PAYLOAD_CHANGE"):
> src\tests\test_market_daily_correction.py:105:        correct_market_daily(
  src\tests\test_market_daily_correction.py:106:            session, market_data_id=row.market_data_id,
  src\tests\test_market_daily_correction.py:107:            corrected_values={"close_price": row.close_price},
  src\tests\test_market_daily_correction.py:108:            reason="No actual change",
authorizer=_AllowMarketCorrection(),
  src\tests\test_market_daily_correction.py:113:def test_correction_audit_is_append_only(db):
  src\tests\test_market_daily_correction.py:114:    session, row = db
> src\tests\test_market_daily_correction.py:115:    correction = correct_market_daily(
  src\tests\test_market_daily_correction.py:116:        session, market_data_id=row.market_data_id,
  src\tests\test_market_daily_correction.py:117:        corrected_values={"close_price": Decimal("106")},
  src\tests\test_market_daily_correction.py:118:        reason="Verified correction",
authorizer=_AllowMarketCorrection(),
  src\tests\test_market_daily_correction.py:120:    with pytest.raises(Exception,
match="MARKET_CORRECTION_AUDIT_APPEND_ONLY"):
  src\tests\test_market_daily_correction.py:121:        session.execute(
> src\tests\test_market_daily_correction.py:122:            text("UPDATE market_daily_corrections SET
reason='rewritten' WHERE correction_id=:id"),
  src\tests\test_market_daily_correction.py:123:            {"id": correction.correction_id},
  src\tests\test_market_daily_correction.py:124:        )
  src\tests\test_market_daily_correction.py:125:    session.rollback()
  src\tests\test_market_daily_correction.py:126:    with pytest.raises(Exception,
match="MARKET_CORRECTION_AUDIT_APPEND_ONLY"):
  src\tests\test_market_daily_correction.py:127:        session.execute(
> src\tests\test_market_daily_correction.py:128:            text("DELETE FROM market_daily_corrections WHERE
correction_id=:id"),
  src\tests\test_market_daily_correction.py:129:            {"id": correction.correction_id},
  src\tests\test_market_daily_correction.py:130:        )
  src\tests\test_market_daily_correction.py:131:    session.rollback()
  src\tests\test_market_daily_correction.py:136:    session, row = db
  src\tests\test_market_daily_correction.py:137:    with pytest.raises(PermissionError,
match="MARKET_CORRECTION_PERMISSION_DENIED"):
> src\tests\test_market_daily_correction.py:138:        correct_market_daily(
  src\tests\test_market_daily_correction.py:139:            session, market_data_id=row.market_data_id,
  src\tests\test_market_daily_correction.py:140:            corrected_values={"close_price": Decimal("106")},
  src\tests\test_market_daily_correction.py:141:            reason="Attempt without permission",
  src\tests\test_market_daily_correction.py:149:    session, row = db
  src\tests\test_market_daily_correction.py:150:    with pytest.raises(TypeError):
> src\tests\test_market_daily_correction.py:151:        correct_market_daily(
  src\tests\test_market_daily_correction.py:152:            session, market_data_id=row.market_data_id,
  src\tests\test_market_daily_correction.py:153:            corrected_values={"close_price": Decimal("106")},
  src\tests\test_market_daily_correction.py:154:            reason="Caller cannot assert identity",
  src\tests\test_market_fx_atomic_ingestion.py:7:
  src\tests\test_market_fx_atomic_ingestion.py:8:from src.core.database import Base
> src\tests\test_market_fx_atomic_ingestion.py:9:from src.ingestion.service import FxRateInput, ingest_fx_rates,
ingest_ohlc_csv
  src\tests\test_market_fx_atomic_ingestion.py:10:from src.models.audit import IngestionRun
  src\tests\test_market_fx_atomic_ingestion.py:11:from src.models.entity import Company, Industry
  src\tests\test_market_fx_atomic_ingestion.py:12:from src.models.fx import FXRate
  src\tests\test_market_fx_atomic_ingestion.py:151:    _, factory = db
  src\tests\test_market_fx_atomic_ingestion.py:152:    with factory() as session:
> src\tests\test_market_fx_atomic_ingestion.py:153:        result = ingest_fx_rates(session, [fx("123456.78"),
fx("123456.78")])
  src\tests\test_market_fx_atomic_ingestion.py:154:        assert result.status == "COMPLETED" and
result.records_inserted == 1
  src\tests\test_market_fx_atomic_ingestion.py:155:        assert result.records_duplicated == 1
  src\tests\test_market_fx_atomic_ingestion.py:156:        assert session.query(FXRate).one().rate ==
Decimal("123456.7800")
  src\tests\test_market_fx_atomic_ingestion.py:157:        run = session.get(IngestionRun, result.ingestion_id)
> src\tests\test_market_fx_atomic_ingestion.py:158:        assert run.records_found == 2 and run.records_inserted == 1
and run.records_updated == 0
  src\tests\test_market_fx_atomic_ingestion.py:159:        assert "duplicate_count=1" in run.error_log and
"invalid_count=0" in run.error_log
  src\tests\test_market_fx_atomic_ingestion.py:160:    with factory() as session:
> src\tests\test_market_fx_atomic_ingestion.py:161:        replay = ingest_fx_rates(session, [fx("123456.78")])
  src\tests\test_market_fx_atomic_ingestion.py:162:        assert replay.status == "COMPLETED" and
replay.records_duplicated == 1
  src\tests\test_market_fx_atomic_ingestion.py:163:        assert replay.records_inserted == 0
  src\tests\test_market_fx_atomic_ingestion.py:164:
  src\tests\test_market_fx_atomic_ingestion.py:167:    _, factory = db
  src\tests\test_market_fx_atomic_ingestion.py:168:    with factory() as session:
> src\tests\test_market_fx_atomic_ingestion.py:169:        result = ingest_fx_rates(session, [fx("123"), fx("0",
day=2)])
  src\tests\test_market_fx_atomic_ingestion.py:170:        assert result.status == "FAILED" and
result.records_inserted == 0
  src\tests\test_market_fx_atomic_ingestion.py:171:        assert result.records_failed == 2 and
result.records_invalid == 1
  src\tests\test_market_fx_atomic_ingestion.py:172:        assert session.query(FXRate).count() == 0
  src\tests\test_market_fx_atomic_ingestion.py:176:    _, factory = db
  src\tests\test_market_fx_atomic_ingestion.py:177:    with factory() as session:
> src\tests\test_market_fx_atomic_ingestion.py:178:        result = ingest_fx_rates(session, [fx("100"), fx("101")])
  src\tests\test_market_fx_atomic_ingestion.py:179:        assert result.status == "FAILED" and
session.query(FXRate).count() == 0
> src\tests\test_market_fx_atomic_ingestion.py:180:        assert ingest_fx_rates(session,
[fx("100")]).records_inserted == 1
  src\tests\test_market_fx_atomic_ingestion.py:181:    with factory() as session:
> src\tests\test_market_fx_atomic_ingestion.py:182:        result = ingest_fx_rates(session, [fx("101"), fx("200",
day=2)])
  src\tests\test_market_fx_atomic_ingestion.py:183:        assert result.status == "FAILED" and
result.records_inserted == 0
  src\tests\test_market_fx_atomic_ingestion.py:184:        assert session.query(FXRate).count() == 1
  src\tests\test_market_fx_atomic_ingestion.py:185:        assert session.query(FXRate).one().rate ==
Decimal("100.0000")
  src\tests\test_market_fx_atomic_ingestion.py:189:    _, factory = db
  src\tests\test_market_fx_atomic_ingestion.py:190:    with factory() as session:
> src\tests\test_market_fx_atomic_ingestion.py:191:        result = ingest_fx_rates(session, [fx("100",
rate_type="EXCHANGE_CENTER")])
  src\tests\test_market_fx_atomic_ingestion.py:192:        assert result.status == "COMPLETED" and
result.records_inserted == 1
  src\tests\test_market_fx_atomic_ingestion.py:193:        assert
session.query(FXRate).filter_by(rate_type="EXCHANGE_CENTER").count() == 1
  src\tests\test_market_fx_atomic_ingestion.py:194:        run = session.get(IngestionRun, result.ingestion_id)
  src\tests\test_market_fx_atomic_ingestion.py:208:            return real_commit()
  src\tests\test_market_fx_atomic_ingestion.py:209:        monkeypatch.setattr(session, "commit", fail_second_commit)
> src\tests\test_market_fx_atomic_ingestion.py:210:        result = ingest_fx_rates(session, [fx("123"), fx("456",
day=2)])
  src\tests\test_market_fx_atomic_ingestion.py:211:        monkeypatch.setattr(session, "commit", real_commit)
  src\tests\test_market_fx_atomic_ingestion.py:212:        assert result.status == "FAILED" and
session.query(FXRate).count() == 0
  src\tests\test_market_fx_atomic_ingestion.py:213:        assert session.get(IngestionRun,
result.ingestion_id).status == "FAILED"
  src\tests\test_market_fx_atomic_ingestion.py:220:        monkeypatch.setattr(session, "commit", lambda: (_ for _ in
()).throw(RuntimeError("audit unavailable")))
  src\tests\test_market_fx_atomic_ingestion.py:221:        with pytest.raises(RuntimeError, match="unable to persist
STARTED or FAILED"):
> src\tests\test_market_fx_atomic_ingestion.py:222:            ingest_fx_rates(session, [fx("123")])
  src\tests\test_market_fx_atomic_ingestion.py:223:        monkeypatch.setattr(session, "commit", real_commit)
  src\tests\test_market_fx_atomic_ingestion.py:224:        assert session.query(FXRate).count() == 0
  src\tests\test_market_fx_atomic_ingestion.py:225:        assert session.query(IngestionRun).count() == 0
  src\tests\test_market_fx_atomic_ingestion.py:229:    _, factory = db
  src\tests\test_market_fx_atomic_ingestion.py:230:    with factory() as first_session:
> src\tests\test_market_fx_atomic_ingestion.py:231:        first = ingest_fx_rates(first_session, [fx("123")])
  src\tests\test_market_fx_atomic_ingestion.py:232:        assert first.records_inserted == 1
  src\tests\test_market_fx_atomic_ingestion.py:233:    with factory() as second_session:
> src\tests\test_market_fx_atomic_ingestion.py:234:        replay = ingest_fx_rates(second_session, [fx("123")])
  src\tests\test_market_fx_atomic_ingestion.py:235:        assert replay.records_duplicated == 1 and
replay.records_inserted == 0
  src\tests\test_market_fx_atomic_ingestion.py:236:    with factory() as third_session:
> src\tests\test_market_fx_atomic_ingestion.py:237:        conflict = ingest_fx_rates(third_session, [fx("124")])
  src\tests\test_market_fx_atomic_ingestion.py:238:        assert conflict.status == "FAILED" and
third_session.query(FXRate).count() == 1
  src\tests\test_market_fx_atomic_ingestion.py:239:    market_path = market_csv(tmp_path, [market_row(3)])
  src\tests\test_market_fx_atomic_ingestion.py:240:    with factory() as market_session_one:
  src\tests\test_market_fx_jalali_query.py:12:    connection = sqlite3.connect(":memory:",
factory=query._SyntheticConnection)
  src\tests\test_market_fx_jalali_query.py:13:    connection.execute(
> src\tests\test_market_fx_jalali_query.py:14:        "CREATE TABLE market_daily ("
  src\tests\test_market_fx_jalali_query.py:15:        "market_data_id INTEGER, jalali_year INTEGER, jalali_month
INTEGER"
  src\tests\test_market_fx_jalali_query.py:16:        + (", jalali_day INTEGER" if include_market_day else "")
  src\tests\test_market_fx_jalali_query.py:17:        + ")"
  src\tests\test_market_fx_jalali_query.py:19:    if include_fx:
  src\tests\test_market_fx_jalali_query.py:20:        connection.execute(
> src\tests\test_market_fx_jalali_query.py:21:            "CREATE TABLE fx_rates ("
  src\tests\test_market_fx_jalali_query.py:22:            "fx_rate_id INTEGER, jalali_year INTEGER, jalali_month
INTEGER, "
  src\tests\test_market_fx_jalali_query.py:23:            f"jalali_day {fx_declared}, rate_date TEXT)"
  src\tests\test_market_fx_jalali_query.py:24:        )
  src\tests\test_market_fx_jalali_query.py:30:                   year, month, day) -> None:
  src\tests\test_market_fx_jalali_query.py:31:    connection.execute(
> src\tests\test_market_fx_jalali_query.py:32:        "INSERT INTO market_daily VALUES (?, ?, ?, ?)",
  src\tests\test_market_fx_jalali_query.py:33:        (key, year, month, day),
  src\tests\test_market_fx_jalali_query.py:34:    )
  src\tests\test_market_fx_jalali_query.py:35:    connection.commit()
  src\tests\test_market_fx_jalali_query.py:39:               year, month, day, rate_date=None) -> None:
  src\tests\test_market_fx_jalali_query.py:40:    connection.execute(
> src\tests\test_market_fx_jalali_query.py:41:        "INSERT INTO fx_rates VALUES (?, ?, ?, ?, ?)",
  src\tests\test_market_fx_jalali_query.py:42:        (key, year, month, day, rate_date),
  src\tests\test_market_fx_jalali_query.py:43:    )
  src\tests\test_market_fx_jalali_query.py:44:    connection.commit()
  src\tests\test_market_fx_jalali_query.py:272:
  src\tests\test_market_fx_jalali_query.py:273:            def broken_fetch(conn, table_name):
> src\tests\test_market_fx_jalali_query.py:274:                if table_name == "market_daily":
  src\tests\test_market_fx_jalali_query.py:275:                    raise sqlite3.OperationalError("synthetic query
failure")
  src\tests\test_market_fx_jalali_query.py:276:                return original(conn, table_name)
  src\tests\test_market_fx_jalali_query.py:277:
  src\tests\test_market_fx_jalali_query.py:281:
  src\tests\test_market_fx_jalali_query.py:282:            def truncated_fetch(conn, table_name):
> src\tests\test_market_fx_jalali_query.py:283:                if table_name == "market_daily":
  src\tests\test_market_fx_jalali_query.py:284:                    raise query._QueryFailure("RESULT_TRUNCATED")
  src\tests\test_market_fx_jalali_query.py:285:                return original(conn, table_name)
  src\tests\test_market_fx_jalali_query.py:286:
  src\tests\test_market_fx_jalali_query.py:331:        assert result["status"] == "PASS"
  src\tests\test_market_fx_jalali_query.py:332:        attempts = [
> src\tests\test_market_fx_jalali_query.py:333:            "CREATE TABLE forbidden_table (id INTEGER)",
> src\tests\test_market_fx_jalali_query.py:334:            "INSERT INTO market_daily VALUES (1, 1403, 1, 1)",
> src\tests\test_market_fx_jalali_query.py:335:            "UPDATE market_daily SET jalali_year=1404",
> src\tests\test_market_fx_jalali_query.py:336:            "DELETE FROM market_daily",
  src\tests\test_market_fx_jalali_query.py:337:            "ATTACH DATABASE ':memory:' AS forbidden_attachment",
  src\tests\test_market_fx_jalali_query.py:338:            "PRAGMA user_version=9",
  src\tests\test_market_fx_jalali_query.py:339:            "SELECT load_extension('not-a-real-extension')",
  src\tests\test_market_fx_jalali_query.py:344:        with pytest.raises(sqlite3.DatabaseError):
  src\tests\test_market_fx_jalali_query.py:345:            connection.execute("PRAGMA query_only=OFF")
> src\tests\test_market_fx_jalali_query.py:346:        assert connection.execute("SELECT COUNT(*) FROM
market_daily").fetchone()[0] == 1
  src\tests\test_market_fx_jalali_query.py:347:    finally:
  src\tests\test_market_fx_jalali_query.py:348:        connection.close()
  src\tests\test_market_fx_jalali_query.py:349:
  src\tests\test_market_fx_jalali_query.py:368:    connection = sqlite3.connect(":memory:")
  src\tests\test_market_fx_jalali_query.py:369:    try:
> src\tests\test_market_fx_jalali_query.py:370:        connection.execute("CREATE TABLE sentinel (value INTEGER)")
> src\tests\test_market_fx_jalali_query.py:371:        connection.execute("INSERT INTO sentinel VALUES (7)")
  src\tests\test_market_fx_jalali_query.py:372:        _assert_empty_failure(
  src\tests\test_market_fx_jalali_query.py:373:
query.run_synthetic_market_fx_jalali_query(connection=connection),
  src\tests\test_market_fx_jalali_query.py:374:            "BLOCKED",
  src\tests\test_market_fx_jalali_query.py:393:    assert result["status"] == "PASS"
  src\tests\test_market_fx_jalali_query.py:394:    assert [table["table_name"] for table in result["tables"]] == [
> src\tests\test_market_fx_jalali_query.py:395:        "market_daily", "fx_rates"
  src\tests\test_market_fx_jalali_query.py:396:    ]
  src\tests\test_market_fx_jalali_query.py:397:    assert query.COMPARATOR == "SET_EQUALS"
  src\tests\test_market_fx_jalali_query.py:398:
  src\tests\test_market_fx_jalali_query.py:403:    try:
  src\tests\test_market_fx_jalali_query.py:404:        connection.execute(
> src\tests\test_market_fx_jalali_query.py:405:            "CREATE TABLE market_daily (market_data_id INTEGER, "
  src\tests\test_market_fx_jalali_query.py:406:            "jalali_year INTEGER, jalali_month INTEGER, jalali_day
INTEGER)"
  src\tests\test_market_fx_jalali_query.py:407:        )
  src\tests\test_market_fx_jalali_query.py:408:        connection.execute(
> src\tests\test_market_fx_jalali_query.py:409:            "CREATE TABLE fx_rates (fx_rate_id INTEGER, jalali_year
INTEGER, "
  src\tests\test_market_fx_jalali_query.py:410:            "jalali_month INTEGER, jalali_day INTEGER)"
  src\tests\test_market_fx_jalali_query.py:411:        )
  src\tests\test_market_fx_jalali_query.py:412:        result, diagnostic = _run(connection)
  src\tests\test_market_fx_jalali_query.py:435:    )
  src\tests\test_market_fx_jalali_query.py:436:    assert set(query._QUERY_ALLOWLIST[(query.QUERY_ID,
query.QUERY_VERSION)]["statements"]) == {
> src\tests\test_market_fx_jalali_query.py:437:        "market_daily", "fx_rates"
  src\tests\test_market_fx_jalali_query.py:438:    }
  src\tests\test_market_fx_jalali_query.py:439:
  src\tests\test_market_fx_jalali_query.py:440:    with pytest.raises(TypeError):
  src\tests\test_market_fx_jalali_query.py:441:        query._QUERY_ALLOWLIST[(query.QUERY_ID, query.QUERY_VERSION)] =
{}
  src\tests\test_market_fx_jalali_query.py:442:    with pytest.raises(TypeError):
> src\tests\test_market_fx_jalali_query.py:443:        query._QUERY_ALLOWLIST[(query.QUERY_ID,
query.QUERY_VERSION)]["statements"]["market_daily"] = "SELECT 1"
  src\tests\test_market_fx_jalali_query.py:444:
  src\tests\test_market_fx_jalali_query.py:445:def
test_c14_caller_created_in_memory_connection_is_blocked_before_query_only() -> None:
  src\tests\test_market_fx_jalali_query.py:446:    connection = sqlite3.connect(":memory:")
  src\tests\test_market_fx_jalali_query.py:447:    try:
  src\tests\test_market_fx_jalali_query.py:448:        connection.execute(
> src\tests\test_market_fx_jalali_query.py:449:            "CREATE TABLE market_daily (market_data_id INTEGER, "
  src\tests\test_market_fx_jalali_query.py:450:            "jalali_year INTEGER, jalali_month INTEGER, jalali_day
INTEGER)"
  src\tests\test_market_fx_jalali_query.py:451:        )
  src\tests\test_market_fx_jalali_query.py:452:        connection.execute(
> src\tests\test_market_fx_jalali_query.py:453:            "CREATE TABLE fx_rates (fx_rate_id INTEGER, jalali_year
INTEGER, "
  src\tests\test_market_fx_jalali_query.py:454:            "jalali_month INTEGER, jalali_day INTEGER)"
  src\tests\test_market_fx_jalali_query.py:455:        )
  src\tests\test_market_fx_jalali_query.py:456:        result, diagnostic = _run(connection)
  src\tests\test_market_fx_preflight.py:26:
  src\tests\test_market_fx_preflight.py:27:
> src\tests\test_market_fx_preflight.py:28:def test_valid_market_daily(tmp_path):
  src\tests\test_market_fx_preflight.py:29:    assert validate_market(market_file(tmp_path))["status"] == "WARNING"  #
provenance gap
  src\tests\test_market_fx_preflight.py:30:
  src\tests\test_market_fx_preflight.py:31:
  src\tests\test_market_history_query.py:48:        close_price=Decimal(close),
  src\tests\test_market_history_query.py:49:    )
> src\tests\test_market_history_query.py:50:    values.update(overrides)
  src\tests\test_market_history_query.py:51:    return MarketDaily(**values)
  src\tests\test_market_history_query.py:52:
  src\tests\test_market_history_query.py:53:
  src\tests\test_market_history_query.py:175:    # A legacy schema can lack Migration 10's natural-key index; remove
it only
  src\tests\test_market_history_query.py:176:    # in this disposable fixture to exercise query-side defense.
> src\tests\test_market_history_query.py:177:    session.execute(text("DROP INDEX uq_market_daily_jalali_identity"))
  src\tests\test_market_history_query.py:178:    session.add_all([
  src\tests\test_market_history_query.py:179:        _row(company_id, (1405, 2, 1)),
  src\tests\test_market_history_query.py:180:        _row(company_id, (1405, 2, 2), close="101.00"),
  src\tests\test_market_history_query.py:189:def
test_history_duplicate_after_as_of_does_not_block_earlier_history(history_session):
  src\tests\test_market_history_query.py:190:    session, company_id, _ = history_session
> src\tests\test_market_history_query.py:191:    session.execute(text("DROP INDEX uq_market_daily_jalali_identity"))
  src\tests\test_market_history_query.py:192:    session.add_all([
  src\tests\test_market_history_query.py:193:        _row(company_id, (1405, 2, 1)),
  src\tests\test_market_history_query.py:194:        _row(company_id, (1405, 2, 20), close="101.00"),
  src\tests\test_migration_12_constraints.py:21:    with migrated_db.begin() as connection:
  src\tests\test_migration_12_constraints.py:22:        connection.execute(text(
> src\tests\test_migration_12_constraints.py:23:            "INSERT INTO company_software_lifecycle "
  src\tests\test_migration_12_constraints.py:24:
"(company_id,software_use_start_jalali_year,software_use_start_jalali_month,"
  src\tests\test_migration_12_constraints.py:25:            "software_use_start_jalali_day) VALUES (901,1405,9,28)"
  src\tests\test_migration_12_constraints.py:26:        ))
  src\tests\test_migration_12_constraints.py:27:        connection.execute(text(
> src\tests\test_migration_12_constraints.py:28:            "INSERT INTO canonical_share_observations "
  src\tests\test_migration_12_constraints.py:29:
"(company_id,shares_outstanding,effective_jalali_year,effective_jalali_month,"
  src\tests\test_migration_12_constraints.py:30:            "effective_jalali_day,recorded_by,change_reason) "
  src\tests\test_migration_12_constraints.py:31:            "VALUES (901,1000000,1404,8,20,'test-operator','Historical
legal baseline')"
  src\tests\test_migration_12_constraints.py:42:        with migrated_db.begin() as connection:
  src\tests\test_migration_12_constraints.py:43:            connection.execute(text(
> src\tests\test_migration_12_constraints.py:44:                "INSERT INTO canonical_share_observations "
  src\tests\test_migration_12_constraints.py:45:
"(company_id,shares_outstanding,effective_jalali_year,effective_jalali_month,"
  src\tests\test_migration_12_constraints.py:46:                "effective_jalali_day,recorded_by,change_reason) "
  src\tests\test_migration_12_constraints.py:47:                "VALUES
(902,1000000,1404,8,20,'test-operator','Missing lifecycle')"
  src\tests\test_migration_12_constraints.py:64:    with migrated_db.begin() as connection:
  src\tests\test_migration_12_constraints.py:65:        connection.execute(text(
> src\tests\test_migration_12_constraints.py:66:            f"INSERT INTO derived_financial_fact_inputs "
  src\tests\test_migration_12_constraints.py:67:
f"(derived_fact_id,{source_column},{other_column},input_role) VALUES "
  src\tests\test_migration_12_constraints.py:68:            "(10,20,NULL,'REVENUE')"
  src\tests\test_migration_12_constraints.py:69:        ))
  src\tests\test_migration_12_constraints.py:71:            with pytest.raises(IntegrityError):
  src\tests\test_migration_12_constraints.py:72:                connection.execute(text(
> src\tests\test_migration_12_constraints.py:73:                    f"INSERT INTO derived_financial_fact_inputs "
  src\tests\test_migration_12_constraints.py:74:
f"(derived_fact_id,{source_column},{other_column},input_role) VALUES "
  src\tests\test_migration_12_constraints.py:75:                    "(10,20,NULL,'REVENUE')"
  src\tests\test_migration_12_constraints.py:76:                ))
  src\tests\test_migration_12_constraints.py:77:        # Different source IDs and the other valid branch remain
accepted.
  src\tests\test_migration_12_constraints.py:78:        connection.execute(text(
> src\tests\test_migration_12_constraints.py:79:            f"INSERT INTO derived_financial_fact_inputs "
  src\tests\test_migration_12_constraints.py:80:
f"(derived_fact_id,{source_column},{other_column},input_role) VALUES "
  src\tests\test_migration_12_constraints.py:81:            "(10,21,NULL,'REVENUE')"
  src\tests\test_migration_12_constraints.py:82:        ))
  src\tests\test_migration_12_constraints.py:83:        connection.execute(text(
> src\tests\test_migration_12_constraints.py:84:            f"INSERT INTO derived_financial_fact_inputs "
  src\tests\test_migration_12_constraints.py:85:
f"(derived_fact_id,{other_column},{source_column},input_role) VALUES "
  src\tests\test_migration_12_constraints.py:86:            "(10,30,NULL,'REVENUE')"
  src\tests\test_migration_12_constraints.py:87:        ))
  src\tests\test_migration_12_constraints.py:102:        connection.exec_driver_sql("DROP INDEX IF EXISTS
uq_derived_input_derived_source_role")
  src\tests\test_migration_12_constraints.py:103:        connection.execute(text(
> src\tests\test_migration_12_constraints.py:104:            f"INSERT INTO derived_financial_fact_inputs "
  src\tests\test_migration_12_constraints.py:105:            f"(derived_fact_id,{source_column},{other},input_role)
VALUES "
  src\tests\test_migration_12_constraints.py:106:            "(10,20,NULL,'INPUT'),(10,20,NULL,'INPUT')"
  src\tests\test_migration_12_constraints.py:107:        ))
  src\tests\test_migration_12_constraints.py:123:    with engine.begin() as connection:
  src\tests\test_migration_12_constraints.py:124:        connection.execute(text(
> src\tests\test_migration_12_constraints.py:125:            "INSERT INTO
market_daily(company_id,jalali_year,jalali_month,jalali_day) "
  src\tests\test_migration_12_constraints.py:126:            "VALUES (1,1404,7,31)"
  src\tests\test_migration_12_constraints.py:127:        ))
  src\tests\test_migration_12_constraints.py:128:    monkeypatch.setattr(migration_runner, "_migration_list", lambda:
migrations)
> src\tests\test_migration_12_constraints.py:129:    with pytest.raises(RuntimeError, match="invalid or incomplete
Jalali date data in market_daily"):
  src\tests\test_migration_12_constraints.py:130:        MigrationRunner(engine).upgrade()
  src\tests\test_migration_12_constraints.py:131:    with engine.connect() as connection:
> src\tests\test_migration_12_constraints.py:132:        assert connection.execute(text("SELECT jalali_day FROM
market_daily")).scalar_one() == 31
  src\tests\test_migration_12_constraints.py:133:        assert connection.execute(text("SELECT COUNT(*) FROM
schema_migrations WHERE version=12")).scalar_one() == 0
  src\tests\test_migration_12_constraints.py:134:    engine.dispose()
  src\tests\test_migration_12_constraints.py:135:
  src\tests\test_migration_12_constraints.py:143:    with migrated_db.begin() as connection:
  src\tests\test_migration_12_constraints.py:144:        connection.execute(text(
> src\tests\test_migration_12_constraints.py:145:            "INSERT INTO
market_daily(company_id,jalali_year,jalali_month,jalali_day) "
  src\tests\test_migration_12_constraints.py:146:            "VALUES (:id,:year,:month,:day)"
  src\tests\test_migration_12_constraints.py:147:        ), {"id": year * 100 + month, "year": year, "month": month,
"day": day})
  src\tests\test_migration_12_constraints.py:148:
  src\tests\test_migration_12_constraints.py:157:        with migrated_db.begin() as connection:
  src\tests\test_migration_12_constraints.py:158:            connection.execute(text(
> src\tests\test_migration_12_constraints.py:159:                "INSERT INTO
market_daily(company_id,jalali_year,jalali_month,jalali_day) "
  src\tests\test_migration_12_constraints.py:160:                "VALUES (1,:year,:month,:day)"
  src\tests\test_migration_12_constraints.py:161:            ), {"year": year, "month": month, "day": day})
  src\tests\test_migration_12_constraints.py:162:
  src\tests\test_migration_12_constraints.py:191:    with migrated_db.begin() as connection:
  src\tests\test_migration_12_constraints.py:192:        connection.execute(text(
> src\tests\test_migration_12_constraints.py:193:            "INSERT INTO
market_daily(company_id,jalali_year,jalali_month,jalali_day) "
  src\tests\test_migration_12_constraints.py:194:            "VALUES (30001,9377,12,30)"
  src\tests\test_migration_12_constraints.py:195:        ))
  src\tests\test_migration_12_constraints.py:196:        for year in (0, 9378):
  src\tests\test_migration_12_constraints.py:197:            with pytest.raises(DBAPIError):
  src\tests\test_migration_12_constraints.py:198:                connection.execute(text(
> src\tests\test_migration_12_constraints.py:199:                    "INSERT INTO
market_daily(company_id,jalali_year,jalali_month,jalali_day) "
  src\tests\test_migration_12_constraints.py:200:                    "VALUES (:id,:year,1,1)"
  src\tests\test_migration_12_constraints.py:201:                ), {"id": 30000 + year, "year": year})
  src\tests\test_migration_12_constraints.py:202:
  src\tests\test_migration_12_constraints.py:203:
> src\tests\test_migration_12_constraints.py:204:@pytest.mark.parametrize("table,insert_sql,update_sql", [
> src\tests\test_migration_12_constraints.py:205:    ("market_daily",
> src\tests\test_migration_12_constraints.py:206:     "INSERT INTO
market_daily(company_id,jalali_year,jalali_month,jalali_day) VALUES (501,1404,1,1)",
> src\tests\test_migration_12_constraints.py:207:     "UPDATE market_daily SET jalali_month=7,jalali_day=31 WHERE
company_id=501"),
> src\tests\test_migration_12_constraints.py:208:    ("fx_rates",
> src\tests\test_migration_12_constraints.py:209:     "INSERT INTO
fx_rates(jalali_year,jalali_month,jalali_day,currency_from,currency_to,rate,rate_type) VALUES
(1404,1,1,'USD','IRR',1,'FREE_MARKET')",
> src\tests\test_migration_12_constraints.py:210:     "UPDATE fx_rates SET jalali_month=7,jalali_day=31 WHERE
fx_rate_id=1"),
  src\tests\test_migration_12_constraints.py:211:    ("canonical_financial_periods",
> src\tests\test_migration_12_constraints.py:212:     "INSERT INTO canonical_financial_periods(company_id,temporal_type
,start_year,start_month,start_day,end_year,end_month,end_day,months_length) VALUES
(502,'INSTANT',1404,1,1,1404,1,1,0)",
> src\tests\test_migration_12_constraints.py:213:     "UPDATE canonical_financial_periods SET
start_month=7,start_day=31,end_month=7,end_day=31 WHERE period_id=1"),
  src\tests\test_migration_12_constraints.py:214:    ("canonical_share_observations",
> src\tests\test_migration_12_constraints.py:215:     "INSERT INTO canonical_share_observations(company_id,shares_outst
anding,effective_jalali_year,effective_jalali_month,effective_jalali_day,recorded_by,change_reason) VALUES
(503,10,1404,1,1,'test-operator','Jalali guard fixture')",
> src\tests\test_migration_12_constraints.py:216:     "UPDATE canonical_share_observations SET
effective_jalali_month=7,effective_jalali_day=31 WHERE share_observation_id=1"),
  src\tests\test_migration_12_constraints.py:217:    ("company_software_lifecycle",
> src\tests\test_migration_12_constraints.py:218:     "INSERT INTO company_software_lifecycle(company_id,software_use_s
tart_jalali_year,software_use_start_jalali_month,software_use_start_jalali_day) VALUES (504,1404,1,1)",
> src\tests\test_migration_12_constraints.py:219:     "UPDATE company_software_lifecycle SET
software_use_start_jalali_month=7,software_use_start_jalali_day=31 WHERE company_id=504"),
  src\tests\test_migration_12_constraints.py:220:])
> src\tests\test_migration_12_constraints.py:221:def test_direct_sql_insert_and_update_guards_cover_each_jalali_table(
> src\tests\test_migration_12_constraints.py:222:    migrated_db, table, insert_sql, update_sql,
  src\tests\test_migration_12_constraints.py:223:):
  src\tests\test_migration_12_constraints.py:224:    with migrated_db.begin() as connection:
  src\tests\test_migration_12_constraints.py:225:        # A lifecycle row is mandatory for observations. The
effective date is
> src\tests\test_migration_12_constraints.py:226:        # independently checked by the Jalali INSERT/UPDATE guards.
  src\tests\test_migration_12_constraints.py:227:        if table == "canonical_share_observations":
  src\tests\test_migration_12_constraints.py:228:            connection.execute(text(
> src\tests\test_migration_12_constraints.py:229:                "INSERT INTO company_software_lifecycle "
  src\tests\test_migration_12_constraints.py:230:                "(company_id,software_use_start_jalali_year,"
  src\tests\test_migration_12_constraints.py:231:
"software_use_start_jalali_month,software_use_start_jalali_day) "
  src\tests\test_migration_12_constraints.py:232:                "VALUES (503,1403,1,1)"
  src\tests\test_migration_12_constraints.py:234:        connection.execute(text(insert_sql))
  src\tests\test_migration_12_constraints.py:235:        with pytest.raises(DBAPIError):
> src\tests\test_migration_12_constraints.py:236:            connection.execute(text(update_sql))
  src\tests\test_migration_12_constraints.py:237:    with migrated_db.begin() as connection:
  src\tests\test_migration_12_constraints.py:238:        with pytest.raises(DBAPIError):
  src\tests\test_migration_12_constraints.py:239:            connection.execute(text(insert_sql.replace("1404,1,1",
"1404,7,31")))
  src\tests\test_migration_12_constraints.py:244:        with pytest.raises(DBAPIError):
  src\tests\test_migration_12_constraints.py:245:            connection.execute(text(
> src\tests\test_migration_12_constraints.py:246:                "INSERT INTO canonical_financial_periods "
  src\tests\test_migration_12_constraints.py:247:
"(company_id,temporal_type,start_year,start_month,start_day,end_year,end_month,end_day,months_length) "
  src\tests\test_migration_12_constraints.py:248:                "VALUES (1,'DURATION',1404,2,1,1404,1,1,1)"
  src\tests\test_migration_12_constraints.py:249:            ))
  src\tests\test_migration_12_constraints.py:256:    with engine.begin() as connection:
  src\tests\test_migration_12_constraints.py:257:        connection.execute(text(
> src\tests\test_migration_12_constraints.py:258:            "INSERT INTO
market_daily(company_id,jalali_year,jalali_month,jalali_day) VALUES (601,1404,1,1)"
  src\tests\test_migration_12_constraints.py:259:        ))
  src\tests\test_migration_12_constraints.py:260:        before_objects = dict(connection.execute(text(
  src\tests\test_migration_12_constraints.py:261:            "SELECT type || ':' || name, sql FROM sqlite_master "
  src\tests\test_migration_12_constraints.py:266:    assert MigrationRunner(engine).upgrade() == 27
  src\tests\test_migration_12_constraints.py:267:    with engine.connect() as connection:
> src\tests\test_migration_12_constraints.py:268:        assert connection.execute(text("SELECT COUNT(*) FROM
market_daily WHERE company_id=601")).scalar_one() == 1
  src\tests\test_migration_12_constraints.py:269:        assert connection.execute(text("SELECT version FROM
schema_migrations ORDER BY version")).scalars().all() == list(range(1, 28))
  src\tests\test_migration_12_constraints.py:270:        after_objects = dict(connection.execute(text(
  src\tests\test_migration_12_constraints.py:271:            "SELECT type || ':' || name, sql FROM sqlite_master "
  src\tests\test_migration_12_constraints.py:286:        )).scalars())
  src\tests\test_migration_12_constraints.py:287:    assert "trg_market_jalali_valid_insert" in triggers
> src\tests\test_migration_12_constraints.py:288:    assert "trg_canonical_period_date_order_update" in triggers
  src\tests\test_migration_12_constraints.py:289:    engine.dispose()
  src\tests\test_migration_12_constraints.py:290:
  src\tests\test_migration_2_foreign_key_retrofit.py:31:    ).scalars())
  src\tests\test_migration_2_foreign_key_retrofit.py:32:    assert trigger_names == {
> src\tests\test_migration_2_foreign_key_retrofit.py:33:        "trg_industry_catalog_seed_history_no_update",
  src\tests\test_migration_2_foreign_key_retrofit.py:34:        "trg_industry_catalog_seed_history_no_delete",
  src\tests\test_migration_2_foreign_key_retrofit.py:35:        "trg_industry_catalog_seed_history_monotonic_insert",
  src\tests\test_migration_2_foreign_key_retrofit.py:36:    }
  src\tests\test_migration_2_foreign_key_retrofit.py:41:    with engine.begin() as connection:
  src\tests\test_migration_2_foreign_key_retrofit.py:42:        connection.exec_driver_sql(
> src\tests\test_migration_2_foreign_key_retrofit.py:43:            "CREATE TABLE financial_metrics (metric_id INTEGER
PRIMARY KEY AUTOINCREMENT, "
  src\tests\test_migration_2_foreign_key_retrofit.py:44:            "metric_code TEXT NOT NULL, parent_metric_id
INTEGER, extension_note TEXT)"
  src\tests\test_migration_2_foreign_key_retrofit.py:45:        )
  src\tests\test_migration_2_foreign_key_retrofit.py:46:        connection.exec_driver_sql(
> src\tests\test_migration_2_foreign_key_retrofit.py:47:            "CREATE TABLE raw_financial_facts (raw_fact_id
INTEGER PRIMARY KEY)"
  src\tests\test_migration_2_foreign_key_retrofit.py:48:        )
  src\tests\test_migration_2_foreign_key_retrofit.py:49:        connection.exec_driver_sql(
> src\tests\test_migration_2_foreign_key_retrofit.py:50:            "CREATE TABLE mapping_decisions
(mapping_decision_id INTEGER PRIMARY KEY)"
  src\tests\test_migration_2_foreign_key_retrofit.py:51:        )
  src\tests\test_migration_2_foreign_key_retrofit.py:52:        connection.exec_driver_sql(
> src\tests\test_migration_2_foreign_key_retrofit.py:53:            "CREATE TABLE normalized_financial_facts (fact_id
INTEGER PRIMARY KEY AUTOINCREMENT, "
  src\tests\test_migration_2_foreign_key_retrofit.py:54:            "raw_fact_id INTEGER, mapping_decision_id INTEGER,
extension_note TEXT)"
  src\tests\test_migration_2_foreign_key_retrofit.py:55:        )
  src\tests\test_migration_2_foreign_key_retrofit.py:56:        connection.exec_driver_sql(
  src\tests\test_migration_2_foreign_key_retrofit.py:61:        )
  src\tests\test_migration_2_foreign_key_retrofit.py:62:        connection.exec_driver_sql(
> src\tests\test_migration_2_foreign_key_retrofit.py:63:            "CREATE TRIGGER trg_financial_metrics_audit AFTER
UPDATE ON financial_metrics "
  src\tests\test_migration_2_foreign_key_retrofit.py:64:            "BEGIN SELECT 1; END"
  src\tests\test_migration_2_foreign_key_retrofit.py:65:        )
  src\tests\test_migration_2_foreign_key_retrofit.py:66:        connection.exec_driver_sql(
> src\tests\test_migration_2_foreign_key_retrofit.py:67:            "CREATE TRIGGER trg_normalized_audit AFTER UPDATE
ON normalized_financial_facts "
  src\tests\test_migration_2_foreign_key_retrofit.py:68:            "BEGIN SELECT 1; END"
  src\tests\test_migration_2_foreign_key_retrofit.py:69:        )
  src\tests\test_migration_2_foreign_key_retrofit.py:70:        connection.exec_driver_sql(
  src\tests\test_migration_2_foreign_key_retrofit.py:73:        )
  src\tests\test_migration_2_foreign_key_retrofit.py:74:        connection.exec_driver_sql(
> src\tests\test_migration_2_foreign_key_retrofit.py:75:            "CREATE TABLE schema_migrations (version INTEGER
PRIMARY KEY, "
  src\tests\test_migration_2_foreign_key_retrofit.py:76:            "name TEXT NOT NULL, applied_at DATETIME NOT NULL)"
  src\tests\test_migration_2_foreign_key_retrofit.py:77:        )
  src\tests\test_migration_2_foreign_key_retrofit.py:78:        connection.exec_driver_sql(
> src\tests\test_migration_2_foreign_key_retrofit.py:79:            "INSERT INTO financial_metrics VALUES
(10,'PARENT',NULL,'keep-parent')"
  src\tests\test_migration_2_foreign_key_retrofit.py:80:        )
  src\tests\test_migration_2_foreign_key_retrofit.py:81:        connection.exec_driver_sql(
> src\tests\test_migration_2_foreign_key_retrofit.py:82:            "INSERT INTO financial_metrics VALUES
(11,'CHILD',10,'keep-child')"
  src\tests\test_migration_2_foreign_key_retrofit.py:83:        )
> src\tests\test_migration_2_foreign_key_retrofit.py:84:        connection.exec_driver_sql("INSERT INTO
raw_financial_facts VALUES (20)")
> src\tests\test_migration_2_foreign_key_retrofit.py:85:        connection.exec_driver_sql("INSERT INTO
mapping_decisions VALUES (30)")
  src\tests\test_migration_2_foreign_key_retrofit.py:86:        connection.exec_driver_sql(
> src\tests\test_migration_2_foreign_key_retrofit.py:87:            "INSERT INTO normalized_financial_facts VALUES
(40,20,30,'keep-fact')"
  src\tests\test_migration_2_foreign_key_retrofit.py:88:        )
  src\tests\test_migration_2_foreign_key_retrofit.py:89:        connection.exec_driver_sql(
> src\tests\test_migration_2_foreign_key_retrofit.py:90:            "UPDATE sqlite_sequence SET seq=500 WHERE
name='financial_metrics'"
  src\tests\test_migration_2_foreign_key_retrofit.py:91:        )
  src\tests\test_migration_2_foreign_key_retrofit.py:92:        connection.exec_driver_sql(
> src\tests\test_migration_2_foreign_key_retrofit.py:93:            "UPDATE sqlite_sequence SET seq=600 WHERE
name='normalized_financial_facts'"
  src\tests\test_migration_2_foreign_key_retrofit.py:94:        )
  src\tests\test_migration_2_foreign_key_retrofit.py:95:
  src\tests\test_migration_2_foreign_key_retrofit.py:96:    with engine.connect() as connection:
  src\tests\test_migration_2_foreign_key_retrofit.py:186:    with engine.begin() as connection:
  src\tests\test_migration_2_foreign_key_retrofit.py:187:        connection.exec_driver_sql(
> src\tests\test_migration_2_foreign_key_retrofit.py:188:            "CREATE TABLE financial_metrics (metric_id
INTEGER PRIMARY KEY, parent_metric_id INTEGER)"
  src\tests\test_migration_2_foreign_key_retrofit.py:189:        )
  src\tests\test_migration_2_foreign_key_retrofit.py:190:        connection.exec_driver_sql(
> src\tests\test_migration_2_foreign_key_retrofit.py:191:            "CREATE TABLE raw_financial_facts (raw_fact_id
INTEGER PRIMARY KEY)"
  src\tests\test_migration_2_foreign_key_retrofit.py:192:        )
  src\tests\test_migration_2_foreign_key_retrofit.py:193:        connection.exec_driver_sql(
> src\tests\test_migration_2_foreign_key_retrofit.py:194:            "CREATE TABLE mapping_decisions
(mapping_decision_id INTEGER PRIMARY KEY)"
  src\tests\test_migration_2_foreign_key_retrofit.py:195:        )
  src\tests\test_migration_2_foreign_key_retrofit.py:196:        connection.exec_driver_sql(
> src\tests\test_migration_2_foreign_key_retrofit.py:197:            "CREATE TABLE normalized_financial_facts (fact_id
INTEGER PRIMARY KEY, "
  src\tests\test_migration_2_foreign_key_retrofit.py:198:            "raw_fact_id INTEGER, mapping_decision_id
INTEGER)"
  src\tests\test_migration_2_foreign_key_retrofit.py:199:        )
  src\tests\test_migration_2_foreign_key_retrofit.py:200:        connection.exec_driver_sql(
> src\tests\test_migration_2_foreign_key_retrofit.py:201:            f'INSERT INTO "{source_table}"
("{source_column}") VALUES (?)',
  src\tests\test_migration_2_foreign_key_retrofit.py:202:            (orphan_value,),
  src\tests\test_migration_2_foreign_key_retrofit.py:203:        )
  src\tests\test_migration_2_foreign_key_retrofit.py:204:    with engine.connect() as connection:
  src\tests\test_migration_2_foreign_key_retrofit.py:251:    with legacy_engine.begin() as connection:
  src\tests\test_migration_2_foreign_key_retrofit.py:252:        connection.execute(text(
> src\tests\test_migration_2_foreign_key_retrofit.py:253:            "INSERT INTO
schema_migrations(version,name,applied_at) "
  src\tests\test_migration_2_foreign_key_retrofit.py:254:            "VALUES
(9,'codal_excel_source_metadata','2026-12-17 00:00:00')"
  src\tests\test_migration_2_foreign_key_retrofit.py:255:        ))
  src\tests\test_migration_2_foreign_key_retrofit.py:256:    monkeypatch.setattr(migration_runner, "_migration_list",
lambda: clean_migrations)
  src\tests\test_migration_2_foreign_key_retrofit.py:283:    with engine.begin() as connection:
  src\tests\test_migration_2_foreign_key_retrofit.py:284:        connection.exec_driver_sql(
> src\tests\test_migration_2_foreign_key_retrofit.py:285:            "CREATE TABLE financial_metrics (metric_id
INTEGER PRIMARY KEY, parent_metric_id INTEGER)"
  src\tests\test_migration_2_foreign_key_retrofit.py:286:        )
  src\tests\test_migration_2_foreign_key_retrofit.py:287:        connection.exec_driver_sql(
> src\tests\test_migration_2_foreign_key_retrofit.py:288:            "CREATE TABLE raw_financial_facts (raw_fact_id
INTEGER PRIMARY KEY)"
  src\tests\test_migration_2_foreign_key_retrofit.py:289:        )
  src\tests\test_migration_2_foreign_key_retrofit.py:290:        connection.exec_driver_sql(
> src\tests\test_migration_2_foreign_key_retrofit.py:291:            "CREATE TABLE mapping_decisions
(mapping_decision_id INTEGER PRIMARY KEY)"
  src\tests\test_migration_2_foreign_key_retrofit.py:292:        )
  src\tests\test_migration_2_foreign_key_retrofit.py:293:        connection.exec_driver_sql(
> src\tests\test_migration_2_foreign_key_retrofit.py:294:            "CREATE TABLE normalized_financial_facts (fact_id
INTEGER PRIMARY KEY, "
  src\tests\test_migration_2_foreign_key_retrofit.py:295:            "raw_fact_id INTEGER, mapping_decision_id
INTEGER)"
  src\tests\test_migration_2_foreign_key_retrofit.py:296:        )
  src\tests\test_migration_2_foreign_key_retrofit.py:297:        connection.exec_driver_sql(
  src\tests\test_migration_2_foreign_key_retrofit.py:325:    with engine.begin() as connection:
  src\tests\test_migration_2_foreign_key_retrofit.py:326:        connection.exec_driver_sql(
> src\tests\test_migration_2_foreign_key_retrofit.py:327:            "CREATE TABLE financial_metrics (metric_id
INTEGER PRIMARY KEY, parent_metric_id INTEGER)"
  src\tests\test_migration_2_foreign_key_retrofit.py:328:        )
  src\tests\test_migration_2_foreign_key_retrofit.py:329:        connection.exec_driver_sql(
> src\tests\test_migration_2_foreign_key_retrofit.py:330:            "CREATE TABLE raw_financial_facts (raw_fact_id
INTEGER PRIMARY KEY)"
  src\tests\test_migration_2_foreign_key_retrofit.py:331:        )
  src\tests\test_migration_2_foreign_key_retrofit.py:332:        connection.exec_driver_sql(
> src\tests\test_migration_2_foreign_key_retrofit.py:333:            "CREATE TABLE mapping_decisions
(mapping_decision_id INTEGER PRIMARY KEY)"
  src\tests\test_migration_2_foreign_key_retrofit.py:334:        )
  src\tests\test_migration_2_foreign_key_retrofit.py:335:        connection.exec_driver_sql(
> src\tests\test_migration_2_foreign_key_retrofit.py:336:            "CREATE TABLE normalized_financial_facts (fact_id
INTEGER PRIMARY KEY, "
  src\tests\test_migration_2_foreign_key_retrofit.py:337:            "raw_fact_id INTEGER, mapping_decision_id
INTEGER)"
  src\tests\test_migration_2_foreign_key_retrofit.py:338:        )
  src\tests\test_migration_2_foreign_key_retrofit.py:339:        connection.exec_driver_sql(
> src\tests\test_migration_2_foreign_key_retrofit.py:340:            "CREATE TABLE schema_migrations (version INTEGER
PRIMARY KEY, "
  src\tests\test_migration_2_foreign_key_retrofit.py:341:            "name TEXT NOT NULL, applied_at DATETIME NOT
NULL)"
  src\tests\test_migration_2_foreign_key_retrofit.py:342:        )
> src\tests\test_migration_2_foreign_key_retrofit.py:343:        connection.exec_driver_sql("INSERT INTO
financial_metrics VALUES (1,NULL)")
> src\tests\test_migration_2_foreign_key_retrofit.py:344:        connection.exec_driver_sql("INSERT INTO
financial_metrics VALUES (2,1)")
> src\tests\test_migration_2_foreign_key_retrofit.py:345:        connection.exec_driver_sql("INSERT INTO
raw_financial_facts VALUES (3)")
> src\tests\test_migration_2_foreign_key_retrofit.py:346:        connection.exec_driver_sql("INSERT INTO
mapping_decisions VALUES (4)")
  src\tests\test_migration_2_foreign_key_retrofit.py:347:        connection.exec_driver_sql(
> src\tests\test_migration_2_foreign_key_retrofit.py:348:            "INSERT INTO normalized_financial_facts VALUES
(5,3,4)"
  src\tests\test_migration_2_foreign_key_retrofit.py:349:        )
  src\tests\test_migration_2_foreign_key_retrofit.py:350:
  src\tests\test_migration_2_foreign_key_retrofit.py:351:    def fail_after_rebuild(connection):
  src\tests\test_migration_connection_transactions.py:11:    with engine.begin() as connection:
  src\tests\test_migration_connection_transactions.py:12:        connection.exec_driver_sql(
> src\tests\test_migration_connection_transactions.py:13:            "CREATE TABLE schema_migrations ("
  src\tests\test_migration_connection_transactions.py:14:            "version INTEGER PRIMARY KEY, "
  src\tests\test_migration_connection_transactions.py:15:            "name VARCHAR(200) NOT NULL, "
  src\tests\test_migration_connection_transactions.py:16:            "applied_at DATETIME NOT NULL)"
  src\tests\test_migration_connection_transactions.py:24:    def apply(connection):
  src\tests\test_migration_connection_transactions.py:25:        connection.exec_driver_sql(
> src\tests\test_migration_connection_transactions.py:26:            "CREATE TABLE migration_side_effect (id INTEGER
PRIMARY KEY)"
  src\tests\test_migration_connection_transactions.py:27:        )
  src\tests\test_migration_connection_transactions.py:28:        raise RuntimeError("injected failure after DDL")
  src\tests\test_migration_connection_transactions.py:29:
  src\tests\test_migration_connection_transactions.py:60:
migration_connection_ids.append(id(connection.connection.driver_connection))
  src\tests\test_migration_connection_transactions.py:61:        connection.exec_driver_sql(
> src\tests\test_migration_connection_transactions.py:62:            "CREATE TABLE migration_side_effect (id INTEGER
PRIMARY KEY)"
  src\tests\test_migration_connection_transactions.py:63:        )
  src\tests\test_migration_connection_transactions.py:64:        connection.exec_driver_sql(
> src\tests\test_migration_connection_transactions.py:65:            "INSERT INTO migration_side_effect(id) VALUES (7)"
  src\tests\test_migration_connection_transactions.py:66:        )
  src\tests\test_migration_connection_transactions.py:67:
  src\tests\test_migration_connection_transactions.py:68:    migration = Migration(
  src\tests\test_migration_connection_transactions.py:101:    def apply(connection):
  src\tests\test_migration_connection_transactions.py:102:        connection.exec_driver_sql(
> src\tests\test_migration_connection_transactions.py:103:            "CREATE TABLE migration_side_effect (id INTEGER
PRIMARY KEY)"
  src\tests\test_migration_connection_transactions.py:104:        )
  src\tests\test_migration_connection_transactions.py:105:
  src\tests\test_migration_connection_transactions.py:106:    try:
  src\tests\test_migration_connection_transactions.py:136:        )
  src\tests\test_migration_connection_transactions.py:137:        connection.exec_driver_sql(
> src\tests\test_migration_connection_transactions.py:138:            "CREATE TABLE migration_side_effect (id INTEGER
PRIMARY KEY)"
  src\tests\test_migration_connection_transactions.py:139:        )
  src\tests\test_migration_connection_transactions.py:140:
  src\tests\test_migration_connection_transactions.py:141:    try:
  src\tests\test_migration_connection_transactions.py:169:        observed.append(int(raw.execute("PRAGMA
foreign_keys").fetchone()[0]))
  src\tests\test_migration_connection_transactions.py:170:        connection.exec_driver_sql(
> src\tests\test_migration_connection_transactions.py:171:            "CREATE TABLE migration_side_effect (id INTEGER
PRIMARY KEY)"
  src\tests\test_migration_connection_transactions.py:172:        )
  src\tests\test_migration_connection_transactions.py:173:
  src\tests\test_migration_connection_transactions.py:174:    try:
  src\tests\test_migration_connection_transactions.py:198:    def apply(connection):
  src\tests\test_migration_connection_transactions.py:199:        connection.exec_driver_sql(
> src\tests\test_migration_connection_transactions.py:200:            "CREATE TABLE migration_side_effect (id INTEGER
PRIMARY KEY)"
  src\tests\test_migration_connection_transactions.py:201:        )
  src\tests\test_migration_connection_transactions.py:202:        raise RuntimeError("injected callback failure")
  src\tests\test_migration_connection_transactions.py:203:
  src\tests\test_migration_connection_transactions.py:237:    def apply(connection):
  src\tests\test_migration_connection_transactions.py:238:        connection.exec_driver_sql(
> src\tests\test_migration_connection_transactions.py:239:            "CREATE TABLE migration_side_effect (id INTEGER
PRIMARY KEY)"
  src\tests\test_migration_connection_transactions.py:240:        )
  src\tests\test_migration_connection_transactions.py:241:        raw = connection.connection.driver_connection
  src\tests\test_migration_connection_transactions.py:242:
  src\tests\test_phaseb_synthetic_schema_inventory.py:14:    connection.executescript(
  src\tests\test_phaseb_synthetic_schema_inventory.py:15:        """
> src\tests\test_phaseb_synthetic_schema_inventory.py:16:        CREATE TABLE parent (
  src\tests\test_phaseb_synthetic_schema_inventory.py:17:            parent_a INTEGER NOT NULL,
  src\tests\test_phaseb_synthetic_schema_inventory.py:18:            parent_b INTEGER NOT NULL,
  src\tests\test_phaseb_synthetic_schema_inventory.py:19:            code TEXT NOT NULL UNIQUE,
  src\tests\test_phaseb_synthetic_schema_inventory.py:20:            PRIMARY KEY(parent_a, parent_b)
  src\tests\test_phaseb_synthetic_schema_inventory.py:21:        );
> src\tests\test_phaseb_synthetic_schema_inventory.py:22:        CREATE TABLE child (
  src\tests\test_phaseb_synthetic_schema_inventory.py:23:            child_id INTEGER PRIMARY KEY,
  src\tests\test_phaseb_synthetic_schema_inventory.py:24:            parent_a INTEGER NOT NULL,
  src\tests\test_phaseb_synthetic_schema_inventory.py:25:            parent_b INTEGER NOT NULL,
  src\tests\test_phaseb_synthetic_schema_inventory.py:34:        CREATE TRIGGER child_audit
  src\tests\test_phaseb_synthetic_schema_inventory.py:35:            AFTER INSERT ON child
> src\tests\test_phaseb_synthetic_schema_inventory.py:36:            BEGIN UPDATE parent SET code = code WHERE
parent_a = NEW.parent_a AND parent_b = NEW.parent_b; END;
  src\tests\test_phaseb_synthetic_schema_inventory.py:37:        """
  src\tests\test_phaseb_synthetic_schema_inventory.py:38:    )
  src\tests\test_phaseb_synthetic_schema_inventory.py:39:    connection.commit()
  src\tests\test_phaseb_synthetic_schema_inventory.py:70:        assert report["capabilities"]["query_only_enforced"]
is True
  src\tests\test_phaseb_synthetic_schema_inventory.py:71:        with pytest.raises(sqlite3.OperationalError):
> src\tests\test_phaseb_synthetic_schema_inventory.py:72:            connection.execute("INSERT INTO parent(parent_a,
parent_b, code) VALUES (1, 1, 'x')")
  src\tests\test_phaseb_synthetic_schema_inventory.py:73:    finally:
  src\tests\test_phaseb_synthetic_schema_inventory.py:74:        connection.close()
  src\tests\test_phaseb_synthetic_schema_inventory.py:75:
  src\tests\test_phaseb_synthetic_schema_inventory.py:109:        connection.executescript(
  src\tests\test_phaseb_synthetic_schema_inventory.py:110:            """
> src\tests\test_phaseb_synthetic_schema_inventory.py:111:            CREATE TABLE parent(id INTEGER PRIMARY KEY);
> src\tests\test_phaseb_synthetic_schema_inventory.py:112:            CREATE TABLE child(parent_id INTEGER REFERENCES
parent(id));
> src\tests\test_phaseb_synthetic_schema_inventory.py:113:            INSERT INTO child(parent_id) VALUES (404);
  src\tests\test_phaseb_synthetic_schema_inventory.py:114:            """
  src\tests\test_phaseb_synthetic_schema_inventory.py:115:        )
  src\tests\test_phaseb_synthetic_schema_inventory.py:116:        report = inventory.inventory_connection(connection)
  src\tests\test_phaseb_synthetic_schema_inventory.py:183:    connection = sqlite3.connect(database)
  src\tests\test_phaseb_synthetic_schema_inventory.py:184:    try:
> src\tests\test_phaseb_synthetic_schema_inventory.py:185:        connection.execute("CREATE TABLE sample(id INTEGER
PRIMARY KEY)")
  src\tests\test_phaseb_synthetic_schema_inventory.py:186:        connection.commit()
  src\tests\test_phaseb_synthetic_schema_inventory.py:187:        report = inventory.inventory_connection(connection)
  src\tests\test_phaseb_synthetic_schema_inventory.py:188:        assert report["status"] == "BLOCKED"
  src\tests\test_recovery_artifact_schemas_v1.py:39:        "without_rowid": False,
  src\tests\test_recovery_artifact_schemas_v1.py:40:        "strict": False,
> src\tests\test_recovery_artifact_schemas_v1.py:41:        "raw_sql": "CREATE TABLE synthetic(id INTEGER PRIMARY
KEY)",
  src\tests\test_recovery_artifact_schemas_v1.py:42:    }
  src\tests\test_recovery_artifact_schemas_v1.py:43:
  src\tests\test_recovery_artifact_schemas_v1.py:44:
  src\tests\test_recovery_artifact_schemas_v1.py:228:    definition = _table_canonical_definition()
  src\tests\test_recovery_artifact_schemas_v1.py:229:    definition["columns"][0]["primary_key_ordinal"] = 0
> src\tests\test_recovery_artifact_schemas_v1.py:230:    definition["raw_sql"] = "CREATE TABLE synthetic(id INTEGER,
UNIQUE(id))"
  src\tests\test_recovery_artifact_schemas_v1.py:231:    definition["constraints"] = [{
  src\tests\test_recovery_artifact_schemas_v1.py:232:        "ordinal": 0, "kind": "UNIQUE", "raw_sql": "UNIQUE(id)",
  src\tests\test_recovery_artifact_schemas_v1.py:233:        "columns": ["id"], "name": None,
  src\tests\test_recovery_artifact_schemas_v1.py:248:    definition = _table_canonical_definition()
  src\tests\test_recovery_artifact_schemas_v1.py:249:    definition["columns"][0]["primary_key_ordinal"] = 0
> src\tests\test_recovery_artifact_schemas_v1.py:250:    definition["raw_sql"] = "CREATE TABLE synthetic(id INTEGER,
FOREIGN KEY(id) REFERENCES parent(id))"
  src\tests\test_recovery_artifact_schemas_v1.py:251:    definition["constraints"] = [{
  src\tests\test_recovery_artifact_schemas_v1.py:252:        "ordinal": 0, "kind": "FOREIGN_KEY", "raw_sql": "FOREIGN
KEY(id) REFERENCES parent(id)",
  src\tests\test_recovery_artifact_schemas_v1.py:253:        "columns": ["id"], "name": None,
  src\tests\test_recovery_artifact_schemas_v1.py:257:                "ordinal": 0, "child_column": "id",
"parent_column": "id",
  src\tests\test_recovery_artifact_schemas_v1.py:258:            }],
> src\tests\test_recovery_artifact_schemas_v1.py:259:            "on_update": "NO ACTION", "on_delete": "NO ACTION",
"match_name": None,
  src\tests\test_recovery_artifact_schemas_v1.py:260:            "deferrable": False, "initially_deferred": False,
  src\tests\test_recovery_artifact_schemas_v1.py:261:        },
  src\tests\test_recovery_artifact_schemas_v1.py:262:    }]
  src\tests\test_recovery_artifact_schemas_v1.py:301:    definition = _table_canonical_definition()
  src\tests\test_recovery_artifact_schemas_v1.py:302:    definition["columns"][0]["primary_key_ordinal"] = 0
> src\tests\test_recovery_artifact_schemas_v1.py:303:    definition["raw_sql"] = "CREATE TABLE synthetic(id INTEGER,
FOREIGN KEY(id) REFERENCES parent(id) DEFERRABLE INITIALLY DEFERRED)"
  src\tests\test_recovery_artifact_schemas_v1.py:304:    definition["constraints"] = [{
  src\tests\test_recovery_artifact_schemas_v1.py:305:        "ordinal": 0, "kind": "FOREIGN_KEY", "raw_sql": "FOREIGN
KEY(id) REFERENCES parent(id) DEFERRABLE INITIALLY DEFERRED",
  src\tests\test_recovery_artifact_schemas_v1.py:306:        "columns": ["id"], "name": None,
  src\tests\test_recovery_artifact_schemas_v1.py:310:                "ordinal": 0, "child_column": "id",
"parent_column": "id",
  src\tests\test_recovery_artifact_schemas_v1.py:311:            }],
> src\tests\test_recovery_artifact_schemas_v1.py:312:            "on_update": "NO ACTION", "on_delete": "NO ACTION",
"match_name": None,
  src\tests\test_recovery_artifact_schemas_v1.py:313:            "deferrable": False, "initially_deferred": True,
  src\tests\test_recovery_artifact_schemas_v1.py:314:        },
  src\tests\test_recovery_artifact_schemas_v1.py:315:    }]
  src\tests\test_recovery_artifact_schemas_v1.py:324:        "attached_table": "synthetic",
  src\tests\test_recovery_artifact_schemas_v1.py:325:        "timing": "AFTER",
> src\tests\test_recovery_artifact_schemas_v1.py:326:        "event": "UPDATE",
> src\tests\test_recovery_artifact_schemas_v1.py:327:        "update_of_columns": ["value", "status"],
  src\tests\test_recovery_artifact_schemas_v1.py:328:        "when_sql": "NEW.value > 0",
> src\tests\test_recovery_artifact_schemas_v1.py:329:        "body_sql": "UPDATE audit SET changed = 1",
> src\tests\test_recovery_artifact_schemas_v1.py:330:        "raw_sql": "CREATE TRIGGER synthetic_trigger AFTER UPDATE
ON synthetic",
  src\tests\test_recovery_artifact_schemas_v1.py:331:    }),
  src\tests\test_recovery_artifact_schemas_v1.py:332:    ("virtual_table", {
  src\tests\test_recovery_artifact_schemas_v1.py:333:        "module_name": "synthetic_module",
"module_arguments_raw": "arg",
  src\tests\test_recovery_artifact_schemas_v1.py:597:    return {
  src\tests\test_recovery_artifact_schemas_v1.py:598:        "table_present": True,
> src\tests\test_recovery_artifact_schemas_v1.py:599:        "table_schema_sql": "CREATE TABLE
synthetic_history(version, migration_name)",
  src\tests\test_recovery_artifact_schemas_v1.py:600:        "row_count": 3,
  src\tests\test_recovery_artifact_schemas_v1.py:601:        "raw_rows": raw_rows,
  src\tests\test_recovery_artifact_schemas_v1.py:602:        "parsed_rows": [
  src\tests\test_recovery_artifact_schemas_v1.py:614:def _report_payload():
  src\tests\test_recovery_artifact_schemas_v1.py:615:    snapshot = _backup_snapshot()
> src\tests\test_recovery_artifact_schemas_v1.py:616:    snapshot.update({
  src\tests\test_recovery_artifact_schemas_v1.py:617:        "snapshot_id": "snapshot-1",
  src\tests\test_recovery_artifact_schemas_v1.py:618:        "source_locator": "synthetic:memory",
  src\tests\test_recovery_artifact_schemas_v1.py:619:        "backup_artifact_id": "backup-artifact-1",
  src\tests\test_rehearse_sqlite_migration_candidate.py:52:        )
  src\tests\test_rehearse_sqlite_migration_candidate.py:53:        connection.execute(text(
> src\tests\test_rehearse_sqlite_migration_candidate.py:54:            "INSERT INTO
schema_migrations(version,name,applied_at) "
  src\tests\test_rehearse_sqlite_migration_candidate.py:55:            "VALUES
(9,'codal_excel_source_metadata','2026-11-07 11:15:36')"
  src\tests\test_rehearse_sqlite_migration_candidate.py:56:        ))
  src\tests\test_rehearse_sqlite_migration_candidate.py:57:        connection.exec_driver_sql(
> src\tests\test_rehearse_sqlite_migration_candidate.py:58:            "CREATE TABLE rehearsal_sentinel (sentinel_key
TEXT PRIMARY KEY, sentinel_value TEXT NOT NULL)"
  src\tests\test_rehearse_sqlite_migration_candidate.py:59:        )
  src\tests\test_rehearse_sqlite_migration_candidate.py:60:        connection.execute(text(
> src\tests\test_rehearse_sqlite_migration_candidate.py:61:            "INSERT INTO
rehearsal_sentinel(sentinel_key,sentinel_value) "
  src\tests\test_rehearse_sqlite_migration_candidate.py:62:            "VALUES ('historical-v9','preserve')"
  src\tests\test_rehearse_sqlite_migration_candidate.py:63:        ))
  src\tests\test_rehearse_sqlite_migration_candidate.py:64:
  src\tests\test_report_import_ui.py:288:    def fake_writer(source, **kwargs):
  src\tests\test_report_import_ui.py:289:        captured["source"] = source
> src\tests\test_report_import_ui.py:290:        captured.update(kwargs)
  src\tests\test_report_import_ui.py:291:        return object(), expected_result
  src\tests\test_report_import_ui.py:292:
  src\tests\test_report_import_ui.py:293:    monkeypatch.setattr(report_import, "ingest_excel_source", fake_writer)
  src\tests\test_report_type_contract.py:10:
  src\tests\test_report_type_contract.py:11:The persisted SQL guard (``canonical_report_types`` rows plus the
> src\tests\test_report_type_contract.py:12:``trg_canonical_report_type_insert``/``trg_canonical_report_type_update``
  src\tests\test_report_type_contract.py:13:triggers) is the durable copy of the same contract and is covered by the
  src\tests\test_report_type_contract.py:14:migration acceptance matrix, not here.
  src\tests\test_report_type_contract.py:15:"""
  src\tests\test_schema_integrity_parity.py:18:    with engine.begin() as connection:
  src\tests\test_schema_integrity_parity.py:19:        connection.exec_driver_sql(
> src\tests\test_schema_integrity_parity.py:20:            "CREATE TABLE canonical_financial_periods "
  src\tests\test_schema_integrity_parity.py:21:            "(id INTEGER PRIMARY KEY, temporal_type TEXT, months_length
INTEGER)"
  src\tests\test_schema_integrity_parity.py:22:        )
  src\tests\test_schema_integrity_parity.py:23:        connection.exec_driver_sql(
> src\tests\test_schema_integrity_parity.py:24:            "CREATE TABLE canonical_financial_facts "
  src\tests\test_schema_integrity_parity.py:25:            "(id INTEGER PRIMARY KEY, temporal_type TEXT,
duration_basis TEXT, "
  src\tests\test_schema_integrity_parity.py:26:            "value_state TEXT, value_integer INTEGER)"
  src\tests\test_schema_integrity_parity.py:27:        )
  src\tests\test_schema_integrity_parity.py:28:        connection.exec_driver_sql(
> src\tests\test_schema_integrity_parity.py:29:            "CREATE TABLE company_table_template "
  src\tests\test_schema_integrity_parity.py:30:            "(template_id TEXT PRIMARY KEY, scope_type TEXT,
industry_code TEXT)"
  src\tests\test_schema_integrity_parity.py:31:        )
  src\tests\test_schema_integrity_parity.py:32:        connection.exec_driver_sql(
> src\tests\test_schema_integrity_parity.py:33:            "CREATE TABLE company_table_template_version "
  src\tests\test_schema_integrity_parity.py:34:            "(id INTEGER PRIMARY KEY, status TEXT, approved_by TEXT,
retired_by TEXT)"
  src\tests\test_schema_integrity_parity.py:35:        )
  src\tests\test_schema_integrity_parity.py:36:    migration_runner._apply_nullable_integrity_guards(engine)
  src\tests\test_schema_integrity_parity.py:41:NULL_CASES = (
  src\tests\test_schema_integrity_parity.py:42:    ("instant-months",
> src\tests\test_schema_integrity_parity.py:43:     "INSERT INTO canonical_financial_periods VALUES (1,'INSTANT',0)",
> src\tests\test_schema_integrity_parity.py:44:     "UPDATE canonical_financial_periods SET months_length=NULL WHERE
id=1",
> src\tests\test_schema_integrity_parity.py:45:     "INSERT INTO canonical_financial_periods VALUES
(2,'INSTANT',NULL)"),
  src\tests\test_schema_integrity_parity.py:46:    ("duration-basis",
> src\tests\test_schema_integrity_parity.py:47:     "INSERT INTO canonical_financial_facts VALUES
(1,'DURATION','YTD','REPORTED_VALUE',5)",
> src\tests\test_schema_integrity_parity.py:48:     "UPDATE canonical_financial_facts SET duration_basis=NULL WHERE
id=1",
> src\tests\test_schema_integrity_parity.py:49:     "INSERT INTO canonical_financial_facts VALUES
(2,'DURATION',NULL,'REPORTED_VALUE',5)"),
  src\tests\test_schema_integrity_parity.py:50:    ("zero-fallback-value",
> src\tests\test_schema_integrity_parity.py:51:     "INSERT INTO canonical_financial_facts VALUES
(1,'INSTANT',NULL,'REPORTED_VALUE',5)",
> src\tests\test_schema_integrity_parity.py:52:     "UPDATE canonical_financial_facts SET
value_state='ZERO_FALLBACK',value_integer=NULL WHERE id=1",
> src\tests\test_schema_integrity_parity.py:53:     "INSERT INTO canonical_financial_facts VALUES
(2,'INSTANT',NULL,'ZERO_FALLBACK',NULL)"),
  src\tests\test_schema_integrity_parity.py:54:    ("industry-code",
> src\tests\test_schema_integrity_parity.py:55:     "INSERT INTO company_table_template VALUES ('one','COMPANY',NULL)",
> src\tests\test_schema_integrity_parity.py:56:     "UPDATE company_table_template SET
scope_type='INDUSTRY',industry_code=NULL WHERE template_id='one'",
> src\tests\test_schema_integrity_parity.py:57:     "INSERT INTO company_table_template VALUES
('two','INDUSTRY',NULL)"),
  src\tests\test_schema_integrity_parity.py:58:    ("approved-actor",
> src\tests\test_schema_integrity_parity.py:59:     "INSERT INTO company_table_template_version VALUES
(1,'DRAFT',NULL,NULL)",
> src\tests\test_schema_integrity_parity.py:60:     "UPDATE company_table_template_version SET
status='APPROVED',approved_by=NULL WHERE id=1",
> src\tests\test_schema_integrity_parity.py:61:     "INSERT INTO company_table_template_version VALUES
(2,'APPROVED',NULL,NULL)"),
  src\tests\test_schema_integrity_parity.py:62:    ("retired-actor",
> src\tests\test_schema_integrity_parity.py:63:     "INSERT INTO company_table_template_version VALUES
(1,'DRAFT',NULL,NULL)",
> src\tests\test_schema_integrity_parity.py:64:     "UPDATE company_table_template_version SET
status='RETIRED',retired_by=NULL WHERE id=1",
> src\tests\test_schema_integrity_parity.py:65:     "INSERT INTO company_table_template_version VALUES
(2,'RETIRED',NULL,NULL)"),
  src\tests\test_schema_integrity_parity.py:66:)
  src\tests\test_schema_integrity_parity.py:67:
  src\tests\test_schema_integrity_parity.py:68:
> src\tests\test_schema_integrity_parity.py:69:@pytest.mark.parametrize("case,seed_sql,update_sql,insert_sql",
NULL_CASES,
  src\tests\test_schema_integrity_parity.py:70:                         ids=[case[0] for case in NULL_CASES])
> src\tests\test_schema_integrity_parity.py:71:def test_nullable_integrity_guards_reject_direct_sql_insert_and_update(
> src\tests\test_schema_integrity_parity.py:72:    nullable_guard_db, case, seed_sql, update_sql, insert_sql
  src\tests\test_schema_integrity_parity.py:73:):
  src\tests\test_schema_integrity_parity.py:74:    with nullable_guard_db.begin() as connection:
  src\tests\test_schema_integrity_parity.py:75:        connection.exec_driver_sql(seed_sql)
  src\tests\test_schema_integrity_parity.py:76:        with pytest.raises(DBAPIError):
> src\tests\test_schema_integrity_parity.py:77:            connection.exec_driver_sql(update_sql)
  src\tests\test_schema_integrity_parity.py:78:        with pytest.raises(DBAPIError):
  src\tests\test_schema_integrity_parity.py:79:            connection.exec_driver_sql(insert_sql)
  src\tests\test_schema_integrity_parity.py:80:
  src\tests\test_schema_integrity_parity.py:84:    with nullable_guard_db.begin() as connection:
  src\tests\test_schema_integrity_parity.py:85:        connection.exec_driver_sql(
> src\tests\test_schema_integrity_parity.py:86:            "INSERT INTO canonical_financial_periods VALUES
(10,'INSTANT',0)"
  src\tests\test_schema_integrity_parity.py:87:        )
  src\tests\test_schema_integrity_parity.py:88:        connection.exec_driver_sql(
> src\tests\test_schema_integrity_parity.py:89:            "INSERT INTO canonical_financial_facts VALUES
(10,'DURATION','YTD','REPORTED_VALUE',10)"
  src\tests\test_schema_integrity_parity.py:90:        )
  src\tests\test_schema_integrity_parity.py:91:        connection.exec_driver_sql(
> src\tests\test_schema_integrity_parity.py:92:            "INSERT INTO company_table_template VALUES
('company','COMPANY',NULL)"
  src\tests\test_schema_integrity_parity.py:93:        )
  src\tests\test_schema_integrity_parity.py:94:        connection.exec_driver_sql(
> src\tests\test_schema_integrity_parity.py:95:            "INSERT INTO company_table_template_version VALUES
(10,'DRAFT',NULL,NULL)"
  src\tests\test_schema_integrity_parity.py:96:        )
  src\tests\test_schema_integrity_parity.py:97:    with nullable_guard_db.connect() as connection:
  src\tests\test_schema_integrity_parity.py:98:        count = connection.execute(text(
  src\tests\test_schema_integrity_parity.py:106:    with engine.begin() as connection:
  src\tests\test_schema_integrity_parity.py:107:        connection.exec_driver_sql(
> src\tests\test_schema_integrity_parity.py:108:            "CREATE TABLE canonical_financial_periods "
  src\tests\test_schema_integrity_parity.py:109:            "(id INTEGER PRIMARY KEY, temporal_type TEXT,
months_length INTEGER)"
  src\tests\test_schema_integrity_parity.py:110:        )
  src\tests\test_schema_integrity_parity.py:111:        connection.exec_driver_sql(
> src\tests\test_schema_integrity_parity.py:112:            "CREATE TABLE canonical_financial_facts "
  src\tests\test_schema_integrity_parity.py:113:            "(id INTEGER PRIMARY KEY, temporal_type TEXT,
duration_basis TEXT, "
  src\tests\test_schema_integrity_parity.py:114:            "value_state TEXT, value_integer INTEGER)"
  src\tests\test_schema_integrity_parity.py:115:        )
  src\tests\test_schema_integrity_parity.py:116:        connection.exec_driver_sql(
> src\tests\test_schema_integrity_parity.py:117:            "CREATE TABLE company_table_template "
  src\tests\test_schema_integrity_parity.py:118:            "(template_id TEXT PRIMARY KEY, scope_type TEXT,
industry_code TEXT)"
  src\tests\test_schema_integrity_parity.py:119:        )
  src\tests\test_schema_integrity_parity.py:120:        connection.exec_driver_sql(
> src\tests\test_schema_integrity_parity.py:121:            "CREATE TABLE company_table_template_version "
  src\tests\test_schema_integrity_parity.py:122:            "(id INTEGER PRIMARY KEY, status TEXT, approved_by TEXT,
retired_by TEXT)"
  src\tests\test_schema_integrity_parity.py:123:        )
  src\tests\test_schema_integrity_parity.py:124:        connection.exec_driver_sql(
> src\tests\test_schema_integrity_parity.py:125:            "INSERT INTO canonical_financial_periods VALUES
(1,'INSTANT',NULL)"
  src\tests\test_schema_integrity_parity.py:126:        )
  src\tests\test_schema_integrity_parity.py:127:    with pytest.raises(RuntimeError, match="existing
INSTANT_MONTHS_LENGTH violation"):
  src\tests\test_schema_integrity_parity.py:128:        migration_runner._apply_nullable_integrity_guards(engine)
  src\tests\test_schema_integrity_parity.py:147:    engines = (metadata_engine, clean_engine, historical_engine)
  src\tests\test_schema_integrity_parity.py:148:    statement = (
> src\tests\test_schema_integrity_parity.py:149:        "INSERT INTO canonical_approvals "
  src\tests\test_schema_integrity_parity.py:150:        "(approval_ref,approval_kind,external_identity) "
  src\tests\test_schema_integrity_parity.py:151:        "VALUES ('default-parity','template','template:1')"
  src\tests\test_schema_integrity_parity.py:152:    )
  src\tests\test_schema_integrity_parity.py:192:        )
  src\tests\test_schema_integrity_parity.py:193:        connection.execute(text(
> src\tests\test_schema_integrity_parity.py:194:            "INSERT INTO schema_migrations(version,name,applied_at) "
  src\tests\test_schema_integrity_parity.py:195:            "VALUES (9,'codal_excel_source_metadata','2026-11-07
11:15:36')"
  src\tests\test_schema_integrity_parity.py:196:        ))
  src\tests\test_schema_integrity_parity.py:197:    monkeypatch.setattr(migration_runner, "_migration_list", lambda:
migrations)
  src\tests\test_schema_integrity_parity.py:200:
  src\tests\test_schema_integrity_parity.py:201:@pytest.mark.parametrize("lineage", ["clean", "historical_v9"])
> src\tests\test_schema_integrity_parity.py:202:@pytest.mark.parametrize("table", ["market_daily", "fx_rates"])
> src\tests\test_schema_integrity_parity.py:203:def test_jalali_guards_reject_invalid_direct_sql_insert_and_update(
  src\tests\test_schema_integrity_parity.py:204:    tmp_path, monkeypatch, lineage, table
  src\tests\test_schema_integrity_parity.py:205:):
  src\tests\test_schema_integrity_parity.py:206:    engine = create_engine(f"sqlite:///{tmp_path /
f'{lineage}_{table}.sqlite'}")
  src\tests\test_schema_integrity_parity.py:211:
  src\tests\test_schema_integrity_parity.py:212:    with engine.begin() as connection:
> src\tests\test_schema_integrity_parity.py:213:        if table == "market_daily":
  src\tests\test_schema_integrity_parity.py:214:            connection.exec_driver_sql(
> src\tests\test_schema_integrity_parity.py:215:                "INSERT INTO
market_daily(company_id,jalali_year,jalali_month,jalali_day) "
  src\tests\test_schema_integrity_parity.py:216:                "VALUES (8001,1404,1,1)"
  src\tests\test_schema_integrity_parity.py:217:            )
> src\tests\test_schema_integrity_parity.py:218:            update_sql = (
> src\tests\test_schema_integrity_parity.py:219:                "UPDATE market_daily SET jalali_month=7,jalali_day=31
WHERE company_id=8001"
  src\tests\test_schema_integrity_parity.py:220:            )
  src\tests\test_schema_integrity_parity.py:221:            insert_sql = (
> src\tests\test_schema_integrity_parity.py:222:                "INSERT INTO
market_daily(company_id,jalali_year,jalali_month,jalali_day) "
  src\tests\test_schema_integrity_parity.py:223:                "VALUES (8002,1404,7,31)"
  src\tests\test_schema_integrity_parity.py:224:            )
  src\tests\test_schema_integrity_parity.py:225:            valid_sql = (
> src\tests\test_schema_integrity_parity.py:226:                "INSERT INTO
market_daily(company_id,jalali_year,jalali_month,jalali_day) "
  src\tests\test_schema_integrity_parity.py:227:                "VALUES (8003,1403,12,30)"
  src\tests\test_schema_integrity_parity.py:228:            )
  src\tests\test_schema_integrity_parity.py:229:            impossible_sql = (
> src\tests\test_schema_integrity_parity.py:230:                "INSERT INTO
market_daily(company_id,jalali_year,jalali_month,jalali_day) "
  src\tests\test_schema_integrity_parity.py:231:                "VALUES (8004,1404,12,30)"
  src\tests\test_schema_integrity_parity.py:232:            )
> src\tests\test_schema_integrity_parity.py:233:            partial_update_sql = (
> src\tests\test_schema_integrity_parity.py:234:                "UPDATE market_daily SET jalali_month=NULL WHERE
company_id=8001"
  src\tests\test_schema_integrity_parity.py:235:            )
  src\tests\test_schema_integrity_parity.py:236:            partial_insert_sql = (
> src\tests\test_schema_integrity_parity.py:237:                "INSERT INTO
market_daily(company_id,jalali_year,jalali_month,jalali_day) "
  src\tests\test_schema_integrity_parity.py:238:                "VALUES (8005,1404,1,NULL)"
  src\tests\test_schema_integrity_parity.py:239:            )
  src\tests\test_schema_integrity_parity.py:240:        else:
  src\tests\test_schema_integrity_parity.py:241:            connection.exec_driver_sql(
> src\tests\test_schema_integrity_parity.py:242:                "INSERT INTO
fx_rates(jalali_year,jalali_month,jalali_day,currency_from,currency_to,rate,rate_type) "
  src\tests\test_schema_integrity_parity.py:243:                "VALUES (1404,1,1,'USD','IRR',1,'FREE_MARKET')"
  src\tests\test_schema_integrity_parity.py:244:            )
> src\tests\test_schema_integrity_parity.py:245:            update_sql = (
> src\tests\test_schema_integrity_parity.py:246:                "UPDATE fx_rates SET jalali_month=7,jalali_day=31
WHERE fx_rate_id=1"
  src\tests\test_schema_integrity_parity.py:247:            )
  src\tests\test_schema_integrity_parity.py:248:            insert_sql = (
> src\tests\test_schema_integrity_parity.py:249:                "INSERT INTO
fx_rates(jalali_year,jalali_month,jalali_day,currency_from,currency_to,rate,rate_type) "
  src\tests\test_schema_integrity_parity.py:250:                "VALUES (1404,7,31,'USD','IRR',1,'FREE_MARKET')"
  src\tests\test_schema_integrity_parity.py:251:            )
  src\tests\test_schema_integrity_parity.py:252:            valid_sql = (
> src\tests\test_schema_integrity_parity.py:253:                "INSERT INTO
fx_rates(jalali_year,jalali_month,jalali_day,currency_from,currency_to,rate,rate_type) "
  src\tests\test_schema_integrity_parity.py:254:                "VALUES (1403,12,30,'EUR','IRR',1,'FREE_MARKET')"
  src\tests\test_schema_integrity_parity.py:255:            )
  src\tests\test_schema_integrity_parity.py:256:            impossible_sql = (
> src\tests\test_schema_integrity_parity.py:257:                "INSERT INTO
fx_rates(jalali_year,jalali_month,jalali_day,currency_from,currency_to,rate,rate_type) "
  src\tests\test_schema_integrity_parity.py:258:                "VALUES (1404,12,30,'EUR','USD',1,'FREE_MARKET')"
  src\tests\test_schema_integrity_parity.py:259:            )
> src\tests\test_schema_integrity_parity.py:260:            partial_update_sql = (
> src\tests\test_schema_integrity_parity.py:261:                "UPDATE fx_rates SET jalali_month=NULL WHERE
fx_rate_id=1"
  src\tests\test_schema_integrity_parity.py:262:            )
  src\tests\test_schema_integrity_parity.py:263:            partial_insert_sql = (
> src\tests\test_schema_integrity_parity.py:264:                "INSERT INTO
fx_rates(jalali_year,jalali_month,jalali_day,currency_from,currency_to,rate,rate_type) "
  src\tests\test_schema_integrity_parity.py:265:                "VALUES (1404,1,NULL,'EUR','USD',1,'FREE_MARKET')"
  src\tests\test_schema_integrity_parity.py:266:            )
  src\tests\test_schema_integrity_parity.py:267:        with pytest.raises(DBAPIError):
> src\tests\test_schema_integrity_parity.py:268:            connection.exec_driver_sql(update_sql)
  src\tests\test_schema_integrity_parity.py:269:        with pytest.raises(DBAPIError):
  src\tests\test_schema_integrity_parity.py:270:            connection.exec_driver_sql(insert_sql)
  src\tests\test_schema_integrity_parity.py:271:        connection.exec_driver_sql(valid_sql)
  src\tests\test_schema_integrity_parity.py:273:            connection.exec_driver_sql(impossible_sql)
  src\tests\test_schema_integrity_parity.py:274:        with pytest.raises(DBAPIError):
> src\tests\test_schema_integrity_parity.py:275:            connection.exec_driver_sql(partial_update_sql)
  src\tests\test_schema_integrity_parity.py:276:        with pytest.raises(DBAPIError):
  src\tests\test_schema_integrity_parity.py:277:            connection.exec_driver_sql(partial_insert_sql)
  src\tests\test_schema_integrity_parity.py:278:    engine.dispose()
  src\tests\test_schema_integrity_parity.py:291:        )
  src\tests\test_schema_integrity_parity.py:292:        connection.execute(text(
> src\tests\test_schema_integrity_parity.py:293:            "INSERT INTO schema_migrations(version,name,applied_at) "
  src\tests\test_schema_integrity_parity.py:294:            "VALUES (9,'codal_excel_source_metadata','2026-11-07
11:15:36')"
  src\tests\test_schema_integrity_parity.py:295:        ))
  src\tests\test_schema_integrity_parity.py:296:    monkeypatch.setattr(migration_runner, "_migration_list", lambda:
migrations)
  src\tests\test_schema_integrity_parity.py:317:        for metric_id in range(1, 5):
  src\tests\test_schema_integrity_parity.py:318:            connection.execute(text(
> src\tests\test_schema_integrity_parity.py:319:                "INSERT INTO financial_metrics "
  src\tests\test_schema_integrity_parity.py:320:
"(metric_id,metric_code,metric_name,category,value_type,flow_or_stock,sign_convention,is_derived) "
  src\tests\test_schema_integrity_parity.py:321:                "VALUES
(:id,:code,:name,'TEST','CURRENCY_IRR','FLOW','NATURAL',0)"
  src\tests\test_schema_integrity_parity.py:322:            ), {
  src\tests\test_schema_integrity_parity.py:335:        "instant-months",
  src\tests\test_schema_integrity_parity.py:336:        "trg_f02_instant_months_length_insert",
> src\tests\test_schema_integrity_parity.py:337:        "INSERT INTO canonical_financial_periods "
  src\tests\test_schema_integrity_parity.py:338:
"(period_id,company_id,temporal_type,start_year,start_month,start_day,"
  src\tests\test_schema_integrity_parity.py:339:        "end_year,end_month,end_day,months_length) "
  src\tests\test_schema_integrity_parity.py:340:        "VALUES (1,1,'INSTANT',1404,1,1,1404,1,1,0)",
> src\tests\test_schema_integrity_parity.py:341:        "UPDATE canonical_financial_periods SET months_length=NULL
WHERE period_id=1",
> src\tests\test_schema_integrity_parity.py:342:        "INSERT INTO canonical_financial_periods "
  src\tests\test_schema_integrity_parity.py:343:
"(period_id,company_id,temporal_type,start_year,start_month,start_day,"
  src\tests\test_schema_integrity_parity.py:344:        "end_year,end_month,end_day,months_length) "
  src\tests\test_schema_integrity_parity.py:345:        "VALUES (2,1,'INSTANT',1404,1,2,1404,1,2,NULL)",
  src\tests\test_schema_integrity_parity.py:348:        "duration-basis",
  src\tests\test_schema_integrity_parity.py:349:        "trg_f02_duration_basis_insert",
> src\tests\test_schema_integrity_parity.py:350:        "INSERT INTO canonical_financial_facts "
  src\tests\test_schema_integrity_parity.py:351:
"(fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,"
  src\tests\test_schema_integrity_parity.py:352:
"duration_basis,value_integer,value_state,value_origin,source_unit,source_currency,source_scale,"
  src\tests\test_schema_integrity_parity.py:353:        "scenario,value_conversion_policy) "
  src\tests\test_schema_integrity_parity.py:354:        "VALUES
(1,1,1,1,1,'DURATION','YTD',5,'REPORTED_VALUE','SOURCE_REPORTED','UNIT','IRR','1',"
  src\tests\test_schema_integrity_parity.py:355:        "'ACTUAL','BANK_MONETARY_MILLION_RIAL_TO_RIAL_V1')",
> src\tests\test_schema_integrity_parity.py:356:        "UPDATE canonical_financial_facts SET duration_basis=NULL
WHERE fact_id=1",
> src\tests\test_schema_integrity_parity.py:357:        "INSERT INTO canonical_financial_facts "
  src\tests\test_schema_integrity_parity.py:358:
"(fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,"
  src\tests\test_schema_integrity_parity.py:359:
"duration_basis,value_integer,value_state,value_origin,source_unit,source_currency,source_scale,"
  src\tests\test_schema_integrity_parity.py:360:        "scenario,value_conversion_policy) "
  src\tests\test_schema_integrity_parity.py:365:        "zero-fallback-value",
  src\tests\test_schema_integrity_parity.py:366:        "trg_f02_zero_fallback_value_insert",
> src\tests\test_schema_integrity_parity.py:367:        "INSERT INTO canonical_financial_facts "
  src\tests\test_schema_integrity_parity.py:368:
"(fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,"
  src\tests\test_schema_integrity_parity.py:369:
"duration_basis,value_integer,value_state,value_origin,source_unit,source_currency,source_scale,"
  src\tests\test_schema_integrity_parity.py:370:        "scenario,value_conversion_policy) "
  src\tests\test_schema_integrity_parity.py:371:        "VALUES
(1,1,1,1,1,'INSTANT',NULL,0,'ZERO_FALLBACK','ZERO_FALLBACK','UNIT','IRR','1',"
  src\tests\test_schema_integrity_parity.py:372:        "'ACTUAL','BANK_MONETARY_MILLION_RIAL_TO_RIAL_V1')",
> src\tests\test_schema_integrity_parity.py:373:        "UPDATE canonical_financial_facts SET value_integer=NULL WHERE
fact_id=1",
> src\tests\test_schema_integrity_parity.py:374:        "INSERT INTO canonical_financial_facts "
  src\tests\test_schema_integrity_parity.py:375:
"(fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,"
  src\tests\test_schema_integrity_parity.py:376:
"duration_basis,value_integer,value_state,value_origin,source_unit,source_currency,source_scale,"
  src\tests\test_schema_integrity_parity.py:377:        "scenario,value_conversion_policy) "
  src\tests\test_schema_integrity_parity.py:382:        "industry-code",
  src\tests\test_schema_integrity_parity.py:383:        "trg_f02_industry_scope_code_insert",
> src\tests\test_schema_integrity_parity.py:384:        "INSERT INTO company_table_template "
  src\tests\test_schema_integrity_parity.py:385:
"(template_id,scope_type,company_id,industry_code,report_type_id,created_at,created_by) "
  src\tests\test_schema_integrity_parity.py:386:        "VALUES
('seed','COMPANY',1,NULL,'R',CURRENT_TIMESTAMP,'test')",
> src\tests\test_schema_integrity_parity.py:387:        "UPDATE company_table_template SET scope_type='INDUSTRY' WHERE
template_id='seed'",
> src\tests\test_schema_integrity_parity.py:388:        "INSERT INTO company_table_template "
  src\tests\test_schema_integrity_parity.py:389:
"(template_id,scope_type,company_id,industry_code,report_type_id,created_at,created_by) "
  src\tests\test_schema_integrity_parity.py:390:        "VALUES
('bad','INDUSTRY',NULL,NULL,'R',CURRENT_TIMESTAMP,'test')",
  src\tests\test_schema_integrity_parity.py:391:    ),
  src\tests\test_schema_integrity_parity.py:393:        "approved-actor",
  src\tests\test_schema_integrity_parity.py:394:        "trg_f02_approved_actor_insert",
> src\tests\test_schema_integrity_parity.py:395:        "INSERT INTO company_table_template_version "
  src\tests\test_schema_integrity_parity.py:396:
"(template_version_id,template_id,version_number,version_label,status,source_workbook_sha256,"
  src\tests\test_schema_integrity_parity.py:397:
"template_sha256,template_schema_version,created_at,created_by) "
  src\tests\test_schema_integrity_parity.py:398:        f"VALUES (1,'T',1,'v1','DRAFT','{'a' * 64}','{'b' *
64}',1,CURRENT_TIMESTAMP,'test')",
> src\tests\test_schema_integrity_parity.py:399:        "UPDATE company_table_template_version SET
status='APPROVED',approved_at=CURRENT_TIMESTAMP,"
  src\tests\test_schema_integrity_parity.py:400:        "approval_ref='approval',approved_by=NULL WHERE
template_version_id=1",
> src\tests\test_schema_integrity_parity.py:401:        "INSERT INTO company_table_template_version "
  src\tests\test_schema_integrity_parity.py:402:
"(template_version_id,template_id,version_number,version_label,status,source_workbook_sha256,"
  src\tests\test_schema_integrity_parity.py:403:
"template_sha256,template_schema_version,created_at,created_by,approved_at,approval_ref,approved_by) "
  src\tests\test_schema_integrity_parity.py:404:        f"VALUES (2,'T2',1,'v1','APPROVED','{'a' * 64}','{'b' *
64}',1,CURRENT_TIMESTAMP,'test',"
  src\tests\test_schema_integrity_parity.py:408:        "retired-actor",
  src\tests\test_schema_integrity_parity.py:409:        "trg_f02_retired_actor_insert",
> src\tests\test_schema_integrity_parity.py:410:        "INSERT INTO company_table_template_version "
  src\tests\test_schema_integrity_parity.py:411:
"(template_version_id,template_id,version_number,version_label,status,source_workbook_sha256,"
  src\tests\test_schema_integrity_parity.py:412:
"template_sha256,template_schema_version,created_at,created_by) "
  src\tests\test_schema_integrity_parity.py:413:        f"VALUES (1,'T',1,'v1','DRAFT','{'a' * 64}','{'b' *
64}',1,CURRENT_TIMESTAMP,'test')",
> src\tests\test_schema_integrity_parity.py:414:        "UPDATE company_table_template_version SET
status='RETIRED',retired_at=CURRENT_TIMESTAMP,"
  src\tests\test_schema_integrity_parity.py:415:        "retired_by=NULL WHERE template_version_id=1",
> src\tests\test_schema_integrity_parity.py:416:        "INSERT INTO company_table_template_version "
  src\tests\test_schema_integrity_parity.py:417:
"(template_version_id,template_id,version_number,version_label,status,source_workbook_sha256,"
  src\tests\test_schema_integrity_parity.py:418:
"template_sha256,template_schema_version,created_at,created_by,retired_at,retired_by) "
  src\tests\test_schema_integrity_parity.py:419:        f"VALUES (2,'T2',1,'v1','RETIRED','{'a' * 64}','{'b' *
64}',1,CURRENT_TIMESTAMP,'test',"
  src\tests\test_schema_integrity_parity.py:424:
  src\tests\test_schema_integrity_parity.py:425:@pytest.mark.parametrize(
> src\tests\test_schema_integrity_parity.py:426:    "case,trigger_name,seed_sql,update_sql,insert_sql",
  src\tests\test_schema_integrity_parity.py:427:    F02_BEHAVIOR_CASES,
  src\tests\test_schema_integrity_parity.py:428:    ids=[case[0] for case in F02_BEHAVIOR_CASES],
  src\tests\test_schema_integrity_parity.py:429:)
  src\tests\test_schema_integrity_parity.py:430:def test_f02_null_variants_are_rejected_on_full_supported_schemas(
> src\tests\test_schema_integrity_parity.py:431:    f02_lineage_engine, case, trigger_name, seed_sql, update_sql,
insert_sql
  src\tests\test_schema_integrity_parity.py:432:):
  src\tests\test_schema_integrity_parity.py:433:    with f02_lineage_engine.connect() as connection:
  src\tests\test_schema_integrity_parity.py:434:        trigger_exists = connection.execute(text(
  src\tests\test_schema_integrity_parity.py:436:        ), {"name": trigger_name}).first()
  src\tests\test_schema_integrity_parity.py:437:    assert trigger_exists is not None
> src\tests\test_schema_integrity_parity.py:438:    update_trigger = trigger_name.replace("_insert", "_update")
  src\tests\test_schema_integrity_parity.py:439:    with f02_lineage_engine.connect() as connection:
  src\tests\test_schema_integrity_parity.py:440:        assert connection.execute(text(
  src\tests\test_schema_integrity_parity.py:441:            "SELECT 1 FROM sqlite_master WHERE type='trigger' AND
name=:name"
> src\tests\test_schema_integrity_parity.py:442:        ), {"name": update_trigger}).first() is not None
  src\tests\test_schema_integrity_parity.py:443:
  src\tests\test_schema_integrity_parity.py:444:    with f02_lineage_engine.begin() as connection:
  src\tests\test_schema_integrity_parity.py:445:        connection.exec_driver_sql(seed_sql)
  src\tests\test_schema_integrity_parity.py:446:
  src\tests\test_schema_integrity_parity.py:447:    # Remove only unrelated lifecycle/identity guards in this
disposable
> src\tests\test_schema_integrity_parity.py:448:    # fixture so the UPDATE rejection is attributable to the F-02
trigger.
  src\tests\test_schema_integrity_parity.py:449:    unrelated_guards = {
  src\tests\test_schema_integrity_parity.py:450:        "industry-code": ("trg_template_identity_immutable",),
  src\tests\test_schema_integrity_parity.py:451:        "approved-actor": (
  src\tests\test_schema_integrity_parity.py:475:    with pytest.raises(DBAPIError, match=expected_error):
  src\tests\test_schema_integrity_parity.py:476:        with f02_lineage_engine.begin() as connection:
> src\tests\test_schema_integrity_parity.py:477:            connection.exec_driver_sql(update_sql)
  src\tests\test_schema_integrity_parity.py:478:
  src\tests\test_schema_integrity_parity.py:479:    with pytest.raises(DBAPIError, match=expected_error):
  src\tests\test_schema_integrity_parity.py:480:        with f02_lineage_engine.begin() as connection:
  src\tests\test_schema_integrity_parity.py:483:
  src\tests\test_schema_integrity_parity.py:484:F02_VALID_CONTROL_SQL = (
> src\tests\test_schema_integrity_parity.py:485:    "INSERT INTO canonical_financial_periods "
  src\tests\test_schema_integrity_parity.py:486:
"(period_id,company_id,temporal_type,start_year,start_month,start_day,"
  src\tests\test_schema_integrity_parity.py:487:    "end_year,end_month,end_day,months_length) "
  src\tests\test_schema_integrity_parity.py:488:    "VALUES (3,1,'INSTANT',1404,1,3,1404,1,3,0)",
> src\tests\test_schema_integrity_parity.py:489:    "INSERT INTO canonical_financial_facts "
  src\tests\test_schema_integrity_parity.py:490:
"(fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,"
  src\tests\test_schema_integrity_parity.py:491:
"duration_basis,value_integer,value_state,value_origin,source_unit,source_currency,source_scale,"
  src\tests\test_schema_integrity_parity.py:492:    "scenario,value_conversion_policy) "
  src\tests\test_schema_integrity_parity.py:493:    "VALUES
(3,3,3,3,3,'DURATION','YTD',5,'REPORTED_VALUE','SOURCE_REPORTED','UNIT','IRR','1',"
  src\tests\test_schema_integrity_parity.py:494:    "'ACTUAL','BANK_MONETARY_MILLION_RIAL_TO_RIAL_V1')",
> src\tests\test_schema_integrity_parity.py:495:    "INSERT INTO canonical_financial_facts "
  src\tests\test_schema_integrity_parity.py:496:
"(fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,"
  src\tests\test_schema_integrity_parity.py:497:
"duration_basis,value_integer,value_state,value_origin,source_unit,source_currency,source_scale,"
  src\tests\test_schema_integrity_parity.py:498:    "scenario,value_conversion_policy) "
  src\tests\test_schema_integrity_parity.py:499:    "VALUES
(4,4,4,4,4,'INSTANT',NULL,0,'ZERO_FALLBACK','ZERO_FALLBACK','UNIT','IRR','1',"
  src\tests\test_schema_integrity_parity.py:500:    "'ACTUAL','BANK_MONETARY_MILLION_RIAL_TO_RIAL_V1')",
> src\tests\test_schema_integrity_parity.py:501:    "INSERT INTO company_table_template "
  src\tests\test_schema_integrity_parity.py:502:
"(template_id,scope_type,company_id,industry_code,report_type_id,created_at,created_by) "
  src\tests\test_schema_integrity_parity.py:503:    "VALUES
('valid-industry','INDUSTRY',NULL,'BANK','R',CURRENT_TIMESTAMP,'test')",
> src\tests\test_schema_integrity_parity.py:504:    "INSERT INTO company_table_template_version "
  src\tests\test_schema_integrity_parity.py:505:
"(template_version_id,template_id,version_number,version_label,status,source_workbook_sha256,"
  src\tests\test_schema_integrity_parity.py:506:
"template_sha256,template_schema_version,created_at,created_by,approved_at,approved_by,approval_ref) "
  src\tests\test_schema_integrity_parity.py:507:    f"VALUES (3,'T3',1,'v1','APPROVED','{'a' * 64}','{'b' *
64}',1,CURRENT_TIMESTAMP,'test',"
  src\tests\test_schema_integrity_parity.py:508:    "CURRENT_TIMESTAMP,'owner','approval')",
> src\tests\test_schema_integrity_parity.py:509:    "INSERT INTO company_table_template_version "
  src\tests\test_schema_integrity_parity.py:510:
"(template_version_id,template_id,version_number,version_label,status,source_workbook_sha256,"
  src\tests\test_schema_integrity_parity.py:511:
"template_sha256,template_schema_version,created_at,created_by,retired_at,retired_by) "
  src\tests\test_schema_integrity_parity.py:512:    f"VALUES (4,'T4',1,'v1','RETIRED','{'a' * 64}','{'b' *
64}',1,CURRENT_TIMESTAMP,'test',"
  src\tests\test_schema_integrity_parity.py:533:    with engine.begin() as connection:
  src\tests\test_schema_integrity_parity.py:534:        connection.exec_driver_sql(
> src\tests\test_schema_integrity_parity.py:535:            "CREATE TABLE canonical_financial_periods "
  src\tests\test_schema_integrity_parity.py:536:            "(id INTEGER PRIMARY KEY, temporal_type TEXT,
months_length INTEGER)"
  src\tests\test_schema_integrity_parity.py:537:        )
  src\tests\test_schema_integrity_parity.py:538:        connection.exec_driver_sql(
> src\tests\test_schema_integrity_parity.py:539:            "CREATE TABLE canonical_financial_facts "
  src\tests\test_schema_integrity_parity.py:540:            "(id INTEGER PRIMARY KEY, temporal_type TEXT,
duration_basis TEXT, "
  src\tests\test_schema_integrity_parity.py:541:            "value_state TEXT, value_integer INTEGER)"
  src\tests\test_schema_integrity_parity.py:542:        )
  src\tests\test_schema_integrity_parity.py:543:        connection.exec_driver_sql(
> src\tests\test_schema_integrity_parity.py:544:            "CREATE TABLE company_table_template "
  src\tests\test_schema_integrity_parity.py:545:            "(template_id TEXT PRIMARY KEY, scope_type TEXT,
industry_code TEXT)"
  src\tests\test_schema_integrity_parity.py:546:        )
  src\tests\test_schema_integrity_parity.py:547:        connection.exec_driver_sql(
> src\tests\test_schema_integrity_parity.py:548:            "CREATE TABLE company_table_template_version "
  src\tests\test_schema_integrity_parity.py:549:            "(id INTEGER PRIMARY KEY, status TEXT, approved_by TEXT,
retired_by TEXT)"
  src\tests\test_schema_integrity_parity.py:550:        )
  src\tests\test_schema_integrity_parity.py:551:        connection.exec_driver_sql(
  src\tests\test_share_history_ui.py:7:    class Menu:
  src\tests\test_share_history_ui.py:8:        def add_command(self, **kwargs):
> src\tests\test_share_history_ui.py:9:            calls.update(kwargs)
  src\tests\test_share_history_ui.py:10:
  src\tests\test_share_history_ui.py:11:    class Window:
  src\tests\test_share_history_ui.py:12:        def __init__(self, parent):
  src\tests\test_share_history_ui.py:69:    ui.supersedes_var = Value("")
  src\tests\test_share_history_ui.py:70:    ui.recorded_by_var = Value("owner-operator")
> src\tests\test_share_history_ui.py:71:    ui.reason_var = Value("manual share-count update")
  src\tests\test_share_history_ui.py:72:    ui._company_changed = lambda: None
  src\tests\test_share_history_ui.py:73:
  src\tests\test_share_history_ui.py:74:    monkeypatch.setattr(share_history.messagebox, "showinfo", lambda *args,
**kwargs: None)
  src\tests\test_share_history_ui.py:93:        assert observation.shares_outstanding == 1_250_000
  src\tests\test_share_history_ui.py:94:        assert observation.recorded_by == "owner-operator"
> src\tests\test_share_history_ui.py:95:        assert observation.change_reason == "manual share-count update"
  src\tests\test_share_history_ui.py:96:        assert (
  src\tests\test_share_history_ui.py:97:            observation.effective_jalali_year,
  src\tests\test_share_history_ui.py:98:            observation.effective_jalali_month,
  src\tests\test_sqlite_migration_safety.py:12:    connection = sqlite3.connect(path)
  src\tests\test_sqlite_migration_safety.py:13:    try:
> src\tests\test_sqlite_migration_safety.py:14:        connection.execute("CREATE TABLE payload (value TEXT NOT NULL)")
> src\tests\test_sqlite_migration_safety.py:15:        connection.execute("INSERT INTO payload(value) VALUES (?)",
(value,))
  src\tests\test_sqlite_migration_safety.py:16:        connection.execute(
> src\tests\test_sqlite_migration_safety.py:17:            "CREATE TABLE schema_migrations (version INTEGER PRIMARY
KEY, name TEXT NOT NULL, applied_at TEXT NOT NULL)"
  src\tests\test_sqlite_migration_safety.py:18:        )
  src\tests\test_sqlite_migration_safety.py:19:        connection.execute(
> src\tests\test_sqlite_migration_safety.py:20:            "INSERT INTO schema_migrations(version,name,applied_at)
VALUES (1,'baseline_schema','now')"
  src\tests\test_sqlite_migration_safety.py:21:        )
  src\tests\test_sqlite_migration_safety.py:22:        connection.commit()
  src\tests\test_sqlite_migration_safety.py:23:    finally:
  src\tests\test_sqlite_migration_safety.py:172:    with sqlite3.connect(source) as connection:
  src\tests\test_sqlite_migration_safety.py:173:        connection.execute("PRAGMA foreign_keys=ON")
> src\tests\test_sqlite_migration_safety.py:174:        connection.execute("CREATE TABLE parent (id INTEGER PRIMARY
KEY, payload TEXT NOT NULL)")
  src\tests\test_sqlite_migration_safety.py:175:        connection.execute(
> src\tests\test_sqlite_migration_safety.py:176:            "CREATE TABLE child (id INTEGER PRIMARY KEY, parent_id
INTEGER NOT NULL "
  src\tests\test_sqlite_migration_safety.py:177:            "REFERENCES parent(id), payload TEXT NOT NULL)"
  src\tests\test_sqlite_migration_safety.py:178:        )
> src\tests\test_sqlite_migration_safety.py:179:        connection.execute("INSERT INTO parent(id,payload) VALUES
(1,'approved-parent')")
  src\tests\test_sqlite_migration_safety.py:180:        connection.execute(
> src\tests\test_sqlite_migration_safety.py:181:            "INSERT INTO child(id,parent_id,payload) VALUES
(10,1,'approved-child')"
  src\tests\test_sqlite_migration_safety.py:182:        )
  src\tests\test_sqlite_migration_safety.py:183:        connection.execute(
> src\tests\test_sqlite_migration_safety.py:184:            "CREATE TABLE schema_migrations (version INTEGER PRIMARY
KEY, name TEXT NOT NULL, applied_at TEXT NOT NULL)"
  src\tests\test_sqlite_migration_safety.py:185:        )
  src\tests\test_sqlite_migration_safety.py:186:        connection.execute(
> src\tests\test_sqlite_migration_safety.py:187:            "INSERT INTO schema_migrations(version,name,applied_at) "
  src\tests\test_sqlite_migration_safety.py:188:            "VALUES
(13,'valid_jalali_and_derived_input_guards_after_legacy_v9','now')"
  src\tests\test_sqlite_migration_safety.py:189:        )
  src\tests\test_sqlite_migration_safety.py:190:
  src\tests\test_stage1_database_integrity.py:40:    assert "canonical_financial_facts" in tables
  src\tests\test_stage1_database_integrity.py:41:    assert "canonical_financial_periods" in tables
> src\tests\test_stage1_database_integrity.py:42:    market_cols = {c["name"] for c in
inspect(engine).get_columns("market_daily")}
  src\tests\test_stage1_database_integrity.py:43:    assert {"jalali_year", "jalali_month",
"jalali_day"}.issubset(market_cols)
> src\tests\test_stage1_database_integrity.py:44:    fx_cols = {c["name"] for c in
inspect(engine).get_columns("fx_rates")}
  src\tests\test_stage1_database_integrity.py:45:    assert {"jalali_year", "jalali_month",
"jalali_day"}.issubset(fx_cols)
  src\tests\test_stage1_database_integrity.py:46:
  src\tests\test_stage1_database_integrity.py:47:    with engine.connect() as connection:
  src\tests\test_stage1_database_integrity.py:68:    with engine.begin() as connection:
  src\tests\test_stage1_database_integrity.py:69:        connection.execute(text(
> src\tests\test_stage1_database_integrity.py:70:            "INSERT INTO raw_financial_facts "
  src\tests\test_stage1_database_integrity.py:71:            "(company_id, report_version_id, period_id,
raw_item_name) "
  src\tests\test_stage1_database_integrity.py:72:            "VALUES (1, 1, 1, 'task056-raw-sentinel')"
  src\tests\test_stage1_database_integrity.py:73:        ))
  src\tests\test_stage1_database_integrity.py:74:        connection.execute(text(
> src\tests\test_stage1_database_integrity.py:75:            "INSERT INTO normalized_financial_facts "
  src\tests\test_stage1_database_integrity.py:76:            "(company_id, period_id, metric_id, raw_fact_id,
value_irr, "
  src\tests\test_stage1_database_integrity.py:77:            "source_report_version_id, quality_status) "
  src\tests\test_stage1_database_integrity.py:78:            "VALUES (1, 1, 1, 1, 456, 1, 'VALID')"
  src\tests\test_stage1_database_integrity.py:79:        ))
  src\tests\test_stage1_database_integrity.py:80:        connection.execute(text(
> src\tests\test_stage1_database_integrity.py:81:            "INSERT INTO forecast_versions "
  src\tests\test_stage1_database_integrity.py:82:            "(company_id, forecast_period_id, forecast_horizon,
scenario, "
  src\tests\test_stage1_database_integrity.py:83:            "version_number, forecast_timestamp,
data_cutoff_datetime, "
  src\tests\test_stage1_database_integrity.py:84:            "model_version, forecast_method, data_quality,
baseline_method, industry_code) "
  src\tests\test_stage1_database_integrity.py:90:        )).scalar_one()
  src\tests\test_stage1_database_integrity.py:91:        connection.execute(text(
> src\tests\test_stage1_database_integrity.py:92:            "INSERT INTO forecast_input_refs (forecast_version_id,
fact_key) "
  src\tests\test_stage1_database_integrity.py:93:            "VALUES (:forecast_id, 'REVENUE')"
  src\tests\test_stage1_database_integrity.py:94:        ), {"forecast_id": forecast_id})
  src\tests\test_stage1_database_integrity.py:95:
  src\tests\test_stage1_database_integrity.py:121:    LegacyForecastBase.metadata.create_all(bind=engine)
  src\tests\test_stage1_database_integrity.py:122:    with engine.begin() as connection:
> src\tests\test_stage1_database_integrity.py:123:        connection.execute(text("CREATE TABLE schema_migrations
(version INTEGER PRIMARY KEY, name VARCHAR(200) NOT NULL, applied_at DATETIME NOT NULL)"))
  src\tests\test_stage1_database_integrity.py:124:        for migration in migration_runner._migration_list():
  src\tests\test_stage1_database_integrity.py:125:            if migration.version > 7:
  src\tests\test_stage1_database_integrity.py:126:                break
  src\tests\test_stage1_database_integrity.py:127:            connection.execute(
> src\tests\test_stage1_database_integrity.py:128:                text("INSERT INTO schema_migrations (version, name,
applied_at) VALUES (:v, :n, '2024-01-01')"),
  src\tests\test_stage1_database_integrity.py:129:                {"v": migration.version, "n": migration.name},
  src\tests\test_stage1_database_integrity.py:130:            )
> src\tests\test_stage1_database_integrity.py:131:        connection.execute(text("INSERT INTO raw_financial_facts
(company_id, report_version_id, period_id, raw_item_name) VALUES (1, 1, 1, 'preserve-me')"))
> src\tests\test_stage1_database_integrity.py:132:        connection.execute(text("INSERT INTO
normalized_financial_facts (company_id, period_id, metric_id, raw_fact_id, value_irr, source_report_version_id,
quality_status) VALUES (1, 1, 1, 1, 123, 1, 'VALID')"))
> src\tests\test_stage1_database_integrity.py:133:        connection.execute(text("INSERT INTO reports (company_id,
report_type, title, financial_period_id, is_correction) VALUES (1, 'QUARTERLY', 'preserve-report', 1, 0)"))
> src\tests\test_stage1_database_integrity.py:134:        connection.execute(text("INSERT INTO report_versions
(report_id, version_number, publication_datetime, is_current_version, is_restated) VALUES (1, 1, '2024-01-01', 1, 0)"))
> src\tests\test_stage1_database_integrity.py:135:        connection.execute(text("INSERT INTO share_count_history
(company_id, effective_date, shares_outstanding, capital, source) VALUES (1, '2024-01-01', 1000, 1000,
'preserve-share')"))
> src\tests\test_stage1_database_integrity.py:136:        connection.execute(text("INSERT INTO corporate_actions
(company_id, effective_date, action_type, source) VALUES (1, '2024-02-01', 'SPLIT', 'preserve-action')"))
> src\tests\test_stage1_database_integrity.py:137:        connection.execute(text("INSERT INTO forecast_versions
(company_id, forecast_period_id, forecast_horizon, scenario, version_number, forecast_timestamp, data_cutoff_datetime,
model_version, forecast_method, data_quality, baseline_method, industry_code) VALUES (1, 1, '12M', 'BASE', 1,
'2024-01-01', '2023-12-31', 'V1', 'test', 'OK', 'test', 'T')"))
  src\tests\test_stage1_database_integrity.py:138:        forecast_id = connection.execute(text("SELECT
forecast_version_id FROM forecast_versions")).scalar_one()
> src\tests\test_stage1_database_integrity.py:139:        connection.execute(text("INSERT INTO forecast_input_refs
(forecast_version_id, fact_key) VALUES (:id, 'REV')"), {"id": forecast_id})
  src\tests\test_stage1_database_integrity.py:140:
  src\tests\test_stage1_database_integrity.py:141:    runner = MigrationRunner(engine)
  src\tests\test_stage1_database_integrity.py:142:    assert runner.upgrade() == 27
  src\tests\test_stage1_database_integrity.py:163:        # Use the runner's exact legacy-v9 history names for the
shared suffix.
  src\tests\test_stage1_database_integrity.py:164:        connection.execute(text(
> src\tests\test_stage1_database_integrity.py:165:            "UPDATE schema_migrations SET
name='codal_excel_source_metadata' WHERE version=9"
  src\tests\test_stage1_database_integrity.py:166:        ))
  src\tests\test_stage1_database_integrity.py:167:        for version, name in (
  src\tests\test_stage1_database_integrity.py:168:            (10, "canonical_jalali_excel_writer_after_legacy_v9"),
  src\tests\test_stage1_database_integrity.py:177:        ):
  src\tests\test_stage1_database_integrity.py:178:            connection.execute(text(
> src\tests\test_stage1_database_integrity.py:179:                "UPDATE schema_migrations SET name=:name WHERE
version=:version"
  src\tests\test_stage1_database_integrity.py:180:            ), {"name": name, "version": version})
  src\tests\test_stage1_database_integrity.py:181:        # Rewind the recorded suffix to v18 so the legacy-v9 v19
removal
  src\tests\test_stage1_database_integrity.py:182:        # migration runs against the legacy forecast tables created
below.
> src\tests\test_stage1_database_integrity.py:183:        connection.exec_driver_sql("DROP TRIGGER IF EXISTS
trg_industry_catalog_seed_history_no_update")
  src\tests\test_stage1_database_integrity.py:184:        connection.exec_driver_sql("DROP TRIGGER IF EXISTS
trg_industry_catalog_seed_history_no_delete")
  src\tests\test_stage1_database_integrity.py:185:        connection.exec_driver_sql("DROP TABLE
industry_catalog_seed_history")
  src\tests\test_stage1_database_integrity.py:186:        connection.execute(text("DELETE FROM schema_migrations WHERE
version >= 19"))
  src\tests\test_stage1_database_integrity.py:188:    with engine.begin() as connection:
  src\tests\test_stage1_database_integrity.py:189:        connection.execute(text(
> src\tests\test_stage1_database_integrity.py:190:            "INSERT INTO raw_financial_facts "
  src\tests\test_stage1_database_integrity.py:191:            "(company_id, report_version_id, period_id,
raw_item_name) "
  src\tests\test_stage1_database_integrity.py:192:            "VALUES (1, 1, 1, 'task056-legacy-raw-sentinel')"
  src\tests\test_stage1_database_integrity.py:193:        ))
  src\tests\test_stage1_database_integrity.py:194:        connection.execute(text(
> src\tests\test_stage1_database_integrity.py:195:            "INSERT INTO normalized_financial_facts "
  src\tests\test_stage1_database_integrity.py:196:            "(company_id, period_id, metric_id, raw_fact_id,
value_irr, "
  src\tests\test_stage1_database_integrity.py:197:            "source_report_version_id, quality_status) "
  src\tests\test_stage1_database_integrity.py:198:            "VALUES (1, 1, 1, 1, 789, 1, 'VALID')"
  src\tests\test_stage1_database_integrity.py:231:    ])
  src\tests\test_stage1_database_integrity.py:232:    with engine.begin() as connection:
> src\tests\test_stage1_database_integrity.py:233:        connection.execute(text("CREATE TABLE preserved_source (id
INTEGER PRIMARY KEY, value TEXT NOT NULL)"))
> src\tests\test_stage1_database_integrity.py:234:        connection.execute(text("INSERT INTO preserved_source (id,
value) VALUES (1, 'keep-me')"))
  src\tests\test_stage1_database_integrity.py:235:
  src\tests\test_stage1_database_integrity.py:236:    _apply_remove_forecast_output_persistence_final(engine)
  src\tests\test_stage1_database_integrity.py:237:    with engine.connect() as connection:
  src\tests\test_stage1_database_integrity.py:243:@pytest.mark.parametrize("dependency_ddl,expected_error", [
  src\tests\test_stage1_database_integrity.py:244:    (
> src\tests\test_stage1_database_integrity.py:245:        "CREATE TABLE external_forecast_ref (id INTEGER PRIMARY KEY,
forecast_id INTEGER "
  src\tests\test_stage1_database_integrity.py:246:        "REFERENCES forecast_versions(forecast_version_id))",
  src\tests\test_stage1_database_integrity.py:247:        "FORECAST_OUTPUT_DROP_EXTERNAL_FOREIGN_KEY",
  src\tests\test_stage1_database_integrity.py:248:    ),
  src\tests\test_stage1_database_integrity.py:258:    (
  src\tests\test_stage1_database_integrity.py:259:        "CREATE TRIGGER external_forecast_insert_trigger AFTER
INSERT ON external_trigger_host "
> src\tests\test_stage1_database_integrity.py:260:        "BEGIN INSERT INTO forecast_versions (company_id,
forecast_period_id, forecast_horizon, scenario, version_number, forecast_timestamp, data_cutoff_datetime,
model_version, forecast_method, data_quality, baseline_method, industry_code) VALUES (1, 1, '12M', 'BASE', 1,
'2026-01-01', '2025-12-31', 'V1', 'test', 'VALID', 'test', 'TEST'); END",
  src\tests\test_stage1_database_integrity.py:261:        "FORECAST_OUTPUT_DROP_EXTERNAL_TRIGGER",
  src\tests\test_stage1_database_integrity.py:262:    ),
  src\tests\test_stage1_database_integrity.py:263:    (
  src\tests\test_stage1_database_integrity.py:264:        "CREATE TRIGGER external_forecast_input_insert_trigger AFTER
INSERT ON external_trigger_host "
> src\tests\test_stage1_database_integrity.py:265:        "BEGIN INSERT INTO forecast_input_refs (forecast_version_id,
fact_key) VALUES (1, 'REVENUE'); END",
  src\tests\test_stage1_database_integrity.py:266:        "FORECAST_OUTPUT_DROP_EXTERNAL_TRIGGER",
  src\tests\test_stage1_database_integrity.py:267:    ),
  src\tests\test_stage1_database_integrity.py:268:    (
> src\tests\test_stage1_database_integrity.py:269:        "CREATE TRIGGER external_forecast_update_trigger AFTER
INSERT ON external_trigger_host "
> src\tests\test_stage1_database_integrity.py:270:        "BEGIN UPDATE forecast_versions SET
forecast_version_id=forecast_version_id; END",
  src\tests\test_stage1_database_integrity.py:271:        "FORECAST_OUTPUT_DROP_EXTERNAL_TRIGGER",
  src\tests\test_stage1_database_integrity.py:272:    ),
  src\tests\test_stage1_database_integrity.py:273:    (
  src\tests\test_stage1_database_integrity.py:284:    ])
  src\tests\test_stage1_database_integrity.py:285:    with engine.begin() as connection:
> src\tests\test_stage1_database_integrity.py:286:        connection.execute(text("CREATE TABLE external_trigger_host
(id INTEGER PRIMARY KEY)"))
> src\tests\test_stage1_database_integrity.py:287:        connection.execute(text("INSERT INTO external_trigger_host
(id) VALUES (1)"))
  src\tests\test_stage1_database_integrity.py:288:        connection.execute(text(dependency_ddl))
  src\tests\test_stage1_database_integrity.py:289:    with pytest.raises(RuntimeError, match=expected_error):
  src\tests\test_stage1_database_integrity.py:290:        _apply_remove_forecast_output_persistence_final(engine)
  src\tests\test_stage1_rules.py:131:        "normalized_financial_facts", "normalized_financial_fact_inputs",
  src\tests\test_stage1_rules.py:132:        "derived_financial_facts", "derived_financial_fact_inputs",
> src\tests\test_stage1_rules.py:133:        "fx_rates", "fx_conversion_rules", "market_daily", "share_count_history",
  src\tests\test_stage1_rules.py:134:        "corporate_actions", "ingestion_runs",
  src\tests\test_stage1_rules.py:135:    }
  src\tests\test_stage1_rules.py:136:    assert expected.issubset(set(Base.metadata.tables))
  src\tests\test_stage1_rules.py:265:
  src\tests\test_stage1_rules.py:266:
> src\tests\test_stage1_rules.py:267:def test_market_daily_allows_missing_adjusted_close_and_keeps_source(db_session):
  src\tests\test_stage1_rules.py:268:    company, _ = seed_company(db_session)
  src\tests\test_stage1_rules.py:269:    row = MarketDaily(company_id=company.company_id, trade_date=date(2024, 4, 1),
close_price=1000, adjusted_close=None, source="TEST_OHLC")
  src\tests\test_stage1_rules.py:270:    db_session.add(row)
  src\tests\test_stage1_rules.py:286:
  src\tests\test_stage1_rules.py:287:def test_ingestion_run_contract(db_session):
> src\tests\test_stage1_rules.py:288:    run = IngestionRun(source="CODAL", status="COMPLETED", records_found=10,
records_inserted=9, records_updated=1, records_failed=0, finished_at=datetime.now(timezone.utc).replace(tzinfo=None))
  src\tests\test_stage1_rules.py:289:    db_session.add(run)
  src\tests\test_stage1_rules.py:290:    db_session.commit()
  src\tests\test_stage1_rules.py:291:    saved = db_session.get(IngestionRun, run.ingestion_id)
  src\tests\test_stage1_rules.py:373:    migration_engine = create_engine("sqlite:///:memory:")
  src\tests\test_stage1_rules.py:374:    with migration_engine.begin() as connection:
> src\tests\test_stage1_rules.py:375:        connection.execute(text("CREATE TABLE financial_metrics (metric_id
INTEGER PRIMARY KEY, metric_code VARCHAR(100) NOT NULL, metric_name VARCHAR(200) NOT NULL, category VARCHAR(50) NOT
NULL, value_type VARCHAR(30) NOT NULL, flow_or_stock VARCHAR(10) NOT NULL)"))
> src\tests\test_stage1_rules.py:376:        connection.execute(text("CREATE TABLE normalized_financial_facts (fact_id
INTEGER PRIMARY KEY, company_id INTEGER NOT NULL, period_id INTEGER NOT NULL, metric_id INTEGER NOT NULL, value_irr
NUMERIC, source_report_version_id INTEGER NOT NULL, normalization_rule_id INTEGER, quality_status VARCHAR(20) NOT
NULL)"))
> src\tests\test_stage1_rules.py:377:        connection.execute(text("CREATE TABLE report_versions (report_version_id
INTEGER PRIMARY KEY, report_id INTEGER NOT NULL, version_number INTEGER NOT NULL, publication_datetime DATETIME NOT
NULL, is_current_version BOOLEAN NOT NULL DEFAULT 1, is_restated BOOLEAN NOT NULL DEFAULT 0, supersedes_version_id
INTEGER, created_at DATETIME)"))
  src\tests\test_stage1_rules.py:378:    runner = MigrationRunner(migration_engine)
  src\tests\test_stage1_rules.py:379:    with pytest.raises(RuntimeError, match="requires the completed v9
canonical/Market/FX schema"):
  src\tests\test_stage1_rules.py:380:        runner.upgrade()
  src\tests\test_stage1_rules.py:386:    assert any(index["name"] == "uq_report_current_version" and index["unique"]
for index in inspect(migration_engine).get_indexes("report_versions"))
  src\tests\test_stage1_rules.py:387:    assert "canonical_approvals" in inspect(migration_engine).get_table_names()
> src\tests\test_stage1_rules.py:388:    assert "market_daily" not in inspect(migration_engine).get_table_names()
  src\tests\test_stage1_rules.py:389:    with migration_engine.connect() as connection:
  src\tests\test_stage1_rules.py:390:        versions = connection.execute(text("SELECT version FROM schema_migrations
ORDER BY version")).scalars().all()
  src\tests\test_stage1_rules.py:391:    assert versions == list(range(1, 10))
  src\tests\test_stage4_trend.py:50:        historical_3m=None, historical_6m=None, historical_12m=None,
  src\tests\test_stage4_trend.py:51:    )
> src\tests\test_stage4_trend.py:52:    defaults.update(kwargs)
  src\tests\test_stage4_trend.py:53:    return engine.evaluate_trend(**defaults)
  src\tests\test_stage4_trend.py:54:
  src\tests\test_stage4_trend.py:55:
  src\tests\test_stage5_forecast.py:33:        "net_profit_is_attributable": True,
  src\tests\test_stage5_forecast.py:34:    }
> src\tests\test_stage5_forecast.py:35:    base.update(overrides)
  src\tests\test_stage5_forecast.py:36:    return base
  src\tests\test_stage5_forecast.py:37:
  src\tests\test_stage5_forecast.py:38:
  src\tests\test_stage5_forecast.py:1169:        },
  src\tests\test_stage5_forecast.py:1170:    }
> src\tests\test_stage5_forecast.py:1171:    kwargs.update(overrides)
  src\tests\test_stage5_forecast.py:1172:    return kwargs
  src\tests\test_stage5_forecast.py:1173:
  src\tests\test_stage5_forecast.py:1174:
  src\tests\test_stage5_forecast.py:1249:
  src\tests\test_stage5_forecast.py:1250:    def _record_sql(_conn, _cursor, statement, _params, _context, _many):
> src\tests\test_stage5_forecast.py:1251:        if statement.lstrip().upper().startswith(("INSERT", "UPDATE",
"DELETE", "REPLACE")):
  src\tests\test_stage5_forecast.py:1252:            statements.append(statement)
  src\tests\test_stage5_forecast.py:1253:
  src\tests\test_stage5_forecast.py:1254:    engine = production_db.get_bind()
  src\tests\test_stage5_forecast.py:1392:        "net_profit_is_attributable": True,
  src\tests\test_stage5_forecast.py:1393:    }
> src\tests\test_stage5_forecast.py:1394:    context.update(overrides)
  src\tests\test_stage5_forecast.py:1395:    return context
  src\tests\test_stage5_forecast.py:1396:
  src\tests\test_stage5_forecast.py:1397:
  src\tests\test_stage5_forecast.py:1731:    context["forecast_weighted_average_shares"] =
build_weighted_average_shares(
  src\tests\test_stage5_forecast.py:1732:        history, actions, cutoff=cutoff)
> src\tests\test_stage5_forecast.py:1733:    context.update(overrides)
  src\tests\test_stage5_forecast.py:1734:    return context
  src\tests\test_stage5_forecast.py:1735:
  src\tests\test_stage5_forecast.py:1736:
  src\tests\test_stage5_forecast.py:2055:        "model_parameters": {"scenario_financial_growth_spread": 0.05},
  src\tests\test_stage5_forecast.py:2056:    }
> src\tests\test_stage5_forecast.py:2057:    context.update(overrides)
  src\tests\test_stage5_forecast.py:2058:    return context
  src\tests\test_stage5_forecast.py:2059:
  src\tests\test_stage5_forecast.py:2060:
  src\tests\test_stage5_forecast.py:2092:        "model_parameters": {"scenario_financial_growth_spread": 0.05},
  src\tests\test_stage5_forecast.py:2093:    }
> src\tests\test_stage5_forecast.py:2094:    context.update(overrides)
  src\tests\test_stage5_forecast.py:2095:    return context
  src\tests\test_stage5_forecast.py:2096:
  src\tests\test_stage5_forecast.py:2097:
  src\tests\test_stage5_forecast.py:2345:    context["fx_exposed_revenue_share"] = 0.50
  src\tests\test_stage5_forecast.py:2346:    context["fx_revenue_sensitivity"] = 0.80
> src\tests\test_stage5_forecast.py:2347:    context.update(overrides)
  src\tests\test_stage5_forecast.py:2348:    return context
  src\tests\test_stage5_forecast.py:2349:
  src\tests\test_stage5_forecast.py:2350:
  src\tests\test_stage5_forecast.py:2374:    context = _fx_context()
  src\tests\test_stage5_forecast.py:2375:    context["operational_fx_rate"] = OperationalFx(
> src\tests\test_stage5_forecast.py:2376:        rate=_FX_NEW_RATE, source="fx_rates_table", confidence="HIGH")
  src\tests\test_stage5_forecast.py:2377:    result = _core_forecast(context)
> src\tests\test_stage5_forecast.py:2378:    assert result.assumptions["operational_fx_source"] == "fx_rates_table"
  src\tests\test_stage5_forecast.py:2379:    assert result.assumptions["operational_fx"] == _FX_NEW_RATE
  src\tests\test_stage5_forecast.py:2380:
  src\tests\test_stage5_forecast.py:2381:
  src\tests\test_stage5_forecast.py:2681:                            sign_change=sign_change)
  src\tests\test_stage5_forecast.py:2682:    context.pop("baseline_revenue_growth", None)
> src\tests\test_stage5_forecast.py:2683:    context.update(overrides)
  src\tests\test_stage5_forecast.py:2684:    return context
  src\tests\test_stage5_forecast.py:2685:
  src\tests\test_stage5_forecast.py:2686:
  src\tests\test_stage5_forecast.py:2693:    # no translation from evidence to a growth adjustment at all.
  src\tests\test_stage5_forecast.py:2694:    context = _core_context()
> src\tests\test_stage5_forecast.py:2695:    context.update({
  src\tests\test_stage5_forecast.py:2696:        "momentum_12m_pct": momentum_pct,
  src\tests\test_stage5_forecast.py:2697:        "trend_direction": direction,
  src\tests\test_stage5_forecast.py:2698:        "trend_state": direction,
  src\tests\test_stage5_forecast.py:2739:def test_momentum_strength_is_never_a_growth_multiplier():
  src\tests\test_stage5_forecast.py:2740:    context = _core_context()
> src\tests\test_stage5_forecast.py:2741:    context.update({"momentum_12m_strength": "STRONG",
  src\tests\test_stage5_forecast.py:2742:                    "momentum_12m_pct": 0.50})
  src\tests\test_stage5_forecast.py:2743:    result = _core_forecast(context)
  src\tests\test_stage5_forecast.py:2744:    # A 50% momentum reading is evidence, not a 50% forecast growth rate.
  src\tests\test_stage5_forecast.py:3763:        historical_net_series=list(_NET_PAIRS_A),
  src\tests\test_stage5_forecast.py:3764:    )
> src\tests\test_stage5_forecast.py:3765:    context.update(overrides)
  src\tests\test_stage5_forecast.py:3766:    return context
  src\tests\test_stage5_forecast.py:3767:
  src\tests\test_stage5_forecast.py:3768:
  src\tests\test_stage6_artifact_boundary.py:51:        input_refs=(),
  src\tests\test_stage6_artifact_boundary.py:52:    )
> src\tests\test_stage6_artifact_boundary.py:53:    fields.update(overrides)
  src\tests\test_stage6_artifact_boundary.py:54:    return ForecastRecord(**fields)
  src\tests\test_stage6_artifact_boundary.py:55:
  src\tests\test_stage6_artifact_boundary.py:56:
  src\tests\test_stage6_artifact_boundary.py:64:        publication_datetime=AFTER,
  src\tests\test_stage6_artifact_boundary.py:65:    )
> src\tests\test_stage6_artifact_boundary.py:66:    fields.update(overrides)
  src\tests\test_stage6_artifact_boundary.py:67:    return ActualObservation(**fields)
  src\tests\test_stage6_artifact_boundary.py:68:
  src\tests\test_stage6_artifact_boundary.py:69:
  src\tests\test_stage6_artifact_identity.py:63:        input_refs=(),
  src\tests\test_stage6_artifact_identity.py:64:    )
> src\tests\test_stage6_artifact_identity.py:65:    fields.update(overrides)
  src\tests\test_stage6_artifact_identity.py:66:    return ForecastRecord(**fields)
  src\tests\test_stage6_artifact_identity.py:67:
  src\tests\test_stage6_artifact_identity.py:68:
  src\tests\test_stage6_artifact_identity.py:76:        publication_datetime=AFTER,
  src\tests\test_stage6_artifact_identity.py:77:    )
> src\tests\test_stage6_artifact_identity.py:78:    fields.update(overrides)
  src\tests\test_stage6_artifact_identity.py:79:    return ActualObservation(**fields)
  src\tests\test_stage6_artifact_identity.py:80:
  src\tests\test_stage6_artifact_identity.py:81:
  src\tests\test_stage6_evaluation_foundation.py:61:        input_refs=(),
  src\tests\test_stage6_evaluation_foundation.py:62:    )
> src\tests\test_stage6_evaluation_foundation.py:63:    fields.update(overrides)
  src\tests\test_stage6_evaluation_foundation.py:64:    return ForecastRecord(**fields)
  src\tests\test_stage6_evaluation_foundation.py:65:
  src\tests\test_stage6_evaluation_foundation.py:66:
  src\tests\test_stage6_evaluation_foundation.py:74:        publication_datetime=AFTER,
  src\tests\test_stage6_evaluation_foundation.py:75:    )
> src\tests\test_stage6_evaluation_foundation.py:76:    fields.update(overrides)
  src\tests\test_stage6_evaluation_foundation.py:77:    return ActualObservation(**fields)
  src\tests\test_stage6_evaluation_foundation.py:78:
  src\tests\test_stage6_evaluation_foundation.py:79:
  src\tests\test_stage6_evaluation_metrics.py:57:        input_refs=(),
  src\tests\test_stage6_evaluation_metrics.py:58:    )
> src\tests\test_stage6_evaluation_metrics.py:59:    fields.update(overrides)
  src\tests\test_stage6_evaluation_metrics.py:60:    return ForecastRecord(**fields)
  src\tests\test_stage6_evaluation_metrics.py:61:
  src\tests\test_stage6_evaluation_metrics.py:62:
  src\tests\test_stage6_evaluation_metrics.py:70:        publication_datetime=AFTER,
  src\tests\test_stage6_evaluation_metrics.py:71:    )
> src\tests\test_stage6_evaluation_metrics.py:72:    fields.update(overrides)
  src\tests\test_stage6_evaluation_metrics.py:73:    return ActualObservation(**fields)
  src\tests\test_stage6_evaluation_metrics.py:74:
  src\tests\test_stage6_evaluation_metrics.py:75:
  src\tests\test_stage6_p25_adversarial.py:46:        input_refs=(),
  src\tests\test_stage6_p25_adversarial.py:47:    )
> src\tests\test_stage6_p25_adversarial.py:48:    fields.update(overrides)
  src\tests\test_stage6_p25_adversarial.py:49:    return ForecastRecord(**fields)
  src\tests\test_stage6_p25_adversarial.py:50:
  src\tests\test_stage6_p25_adversarial.py:51:
  src\tests\test_stage6_p25_adversarial.py:59:        publication_datetime=MID,
  src\tests\test_stage6_p25_adversarial.py:60:    )
> src\tests\test_stage6_p25_adversarial.py:61:    fields.update(overrides)
  src\tests\test_stage6_p25_adversarial.py:62:    return ActualObservation(**fields)
  src\tests\test_stage6_p25_adversarial.py:63:
  src\tests\test_stage6_p25_adversarial.py:64:
  src\tests\test_stage6_p25_selection.py:60:        input_refs=(),
  src\tests\test_stage6_p25_selection.py:61:    )
> src\tests\test_stage6_p25_selection.py:62:    fields.update(overrides)
  src\tests\test_stage6_p25_selection.py:63:    return ForecastRecord(**fields)
  src\tests\test_stage6_p25_selection.py:64:
  src\tests\test_stage6_p25_selection.py:65:
  src\tests\test_stage6_p25_selection.py:73:        publication_datetime=MID,
  src\tests\test_stage6_p25_selection.py:74:    )
> src\tests\test_stage6_p25_selection.py:75:    fields.update(overrides)
  src\tests\test_stage6_p25_selection.py:76:    return ActualObservation(**fields)
  src\tests\test_stage6_p25_selection.py:77:
  src\tests\test_stage6_p25_selection.py:78:
  src\tests\test_stage6_p38_closure.py:61:        input_refs=(),
  src\tests\test_stage6_p38_closure.py:62:    )
> src\tests\test_stage6_p38_closure.py:63:    fields.update(overrides)
  src\tests\test_stage6_p38_closure.py:64:    return ForecastRecord(**fields)
  src\tests\test_stage6_p38_closure.py:65:
  src\tests\test_stage6_p38_closure.py:66:
  src\tests\test_stage6_p38_closure.py:74:        publication_datetime=AFTER,
  src\tests\test_stage6_p38_closure.py:75:    )
> src\tests\test_stage6_p38_closure.py:76:    fields.update(overrides)
  src\tests\test_stage6_p38_closure.py:77:    return ActualObservation(**fields)
  src\tests\test_stage6_p38_closure.py:78:
  src\tests\test_stage6_p38_closure.py:79:
  src\tests\test_stage6_p39_cutoff.py:53:        input_refs=(),
  src\tests\test_stage6_p39_cutoff.py:54:    )
> src\tests\test_stage6_p39_cutoff.py:55:    fields.update(overrides)
  src\tests\test_stage6_p39_cutoff.py:56:    return ForecastRecord(**fields)
  src\tests\test_stage6_p39_cutoff.py:57:
  src\tests\test_stage6_p39_cutoff.py:58:
  src\tests\test_stage6_p39_cutoff.py:66:        publication_datetime=AFTER,
  src\tests\test_stage6_p39_cutoff.py:67:    )
> src\tests\test_stage6_p39_cutoff.py:68:    fields.update(overrides)
  src\tests\test_stage6_p39_cutoff.py:69:    return ActualObservation(**fields)
  src\tests\test_stage6_p39_cutoff.py:70:
  src\tests\test_stage6_p39_cutoff.py:71:
  src\tests\test_stage6_p40_duplicates.py:54:        input_refs=(),
  src\tests\test_stage6_p40_duplicates.py:55:    )
> src\tests\test_stage6_p40_duplicates.py:56:    fields.update(overrides)
  src\tests\test_stage6_p40_duplicates.py:57:    return ForecastRecord(**fields)
  src\tests\test_stage6_p40_duplicates.py:58:
  src\tests\test_stage6_p40_duplicates.py:59:
  src\tests\test_stage6_p40_duplicates.py:68:        data_quality_state=state,
  src\tests\test_stage6_p40_duplicates.py:69:    )
> src\tests\test_stage6_p40_duplicates.py:70:    fields.update(overrides)
  src\tests\test_stage6_p40_duplicates.py:71:    return ActualObservation(**fields)
  src\tests\test_stage6_p40_duplicates.py:72:
  src\tests\test_stage6_p40_duplicates.py:73:
  src\tests\test_stage6_p41_cutoff_identity.py:53:        input_refs=(),
  src\tests\test_stage6_p41_cutoff_identity.py:54:    )
> src\tests\test_stage6_p41_cutoff_identity.py:55:    fields.update(overrides)
  src\tests\test_stage6_p41_cutoff_identity.py:56:    return ForecastRecord(**fields)
  src\tests\test_stage6_p41_cutoff_identity.py:57:
  src\tests\test_stage6_p41_cutoff_identity.py:58:
  src\tests\test_stage6_p41_cutoff_identity.py:66:        publication_datetime=AFTER,
  src\tests\test_stage6_p41_cutoff_identity.py:67:    )
> src\tests\test_stage6_p41_cutoff_identity.py:68:    fields.update(overrides)
  src\tests\test_stage6_p41_cutoff_identity.py:69:    return ActualObservation(**fields)
  src\tests\test_stage6_p41_cutoff_identity.py:70:
  src\tests\test_stage6_p41_cutoff_identity.py:71:
  src\tests\test_stage6_production_pipeline.py:88:        input_refs=(),
  src\tests\test_stage6_production_pipeline.py:89:    )
> src\tests\test_stage6_production_pipeline.py:90:    fields.update(overrides)
  src\tests\test_stage6_production_pipeline.py:91:    return ForecastRecord(**fields)
  src\tests\test_stage6_production_pipeline.py:92:
  src\tests\test_stage6_production_pipeline.py:93:
  src\tests\test_stage6_reliability_governance.py:75:        input_refs=(),
  src\tests\test_stage6_reliability_governance.py:76:    )
> src\tests\test_stage6_reliability_governance.py:77:    fields.update(overrides)
  src\tests\test_stage6_reliability_governance.py:78:    return ForecastRecord(**fields)
  src\tests\test_stage6_reliability_governance.py:79:
  src\tests\test_stage6_reliability_governance.py:80:
  src\tests\test_stage6_reliability_governance.py:88:        publication_datetime=AFTER,
  src\tests\test_stage6_reliability_governance.py:89:    )
> src\tests\test_stage6_reliability_governance.py:90:    fields.update(overrides)
  src\tests\test_stage6_reliability_governance.py:91:    return ActualObservation(**fields)
  src\tests\test_stage6_reliability_governance.py:92:
  src\tests\test_stage6_reliability_governance.py:93:
  src\tests\test_stage6_reliability_governance.py:128:        parameters_version="STAGE6_V1",
  src\tests\test_stage6_reliability_governance.py:129:    )
> src\tests\test_stage6_reliability_governance.py:130:    fields.update(overrides)
  src\tests\test_stage6_reliability_governance.py:131:    return VersionedComponentScores(**fields)
  src\tests\test_stage6_reliability_governance.py:132:
  src\tests\test_stage6_reliability_governance.py:133:
  src\tests\test_stage6_scenario_isolation.py:54:        input_refs=(),
  src\tests\test_stage6_scenario_isolation.py:55:    )
> src\tests\test_stage6_scenario_isolation.py:56:    fields.update(overrides)
  src\tests\test_stage6_scenario_isolation.py:57:    return ForecastRecord(**fields)
  src\tests\test_stage6_scenario_isolation.py:58:
  src\tests\test_stage6_scenario_isolation.py:59:
  src\tests\test_stage6_scenario_isolation.py:67:        publication_datetime=AFTER,
  src\tests\test_stage6_scenario_isolation.py:68:    )
> src\tests\test_stage6_scenario_isolation.py:69:    fields.update(overrides)
  src\tests\test_stage6_scenario_isolation.py:70:    return ActualObservation(**fields)
  src\tests\test_stage6_scenario_isolation.py:71:
  src\tests\test_stage6_scenario_isolation.py:72:
  src\tests\test_stage789_service_interface.py:131:    session.flush()
  src\tests\test_stage789_service_interface.py:132:    forecast = _forecast(company_id)
> src\tests\test_stage789_service_interface.py:133:    forecast.assumptions.update({
  src\tests\test_stage789_service_interface.py:134:        "input_refs": [{
  src\tests\test_stage789_service_interface.py:135:            "fact_key": "EPS",
  src\tests\test_stage789_service_interface.py:136:            "report_version_id": 7,
  src\tests\test_stage7_valuation.py:1577:        historical_pe_values=[7.0],
  src\tests\test_stage7_valuation.py:1578:    )
> src\tests\test_stage7_valuation.py:1579:    params.update(overrides)
  src\tests\test_stage7_valuation.py:1580:    return params
  src\tests\test_stage7_valuation.py:1581:
  src\tests\test_stage7_valuation.py:1582:
  src\tests\test_stage7_valuation.py:1968:def _p35_version(
  src\tests\test_stage7_valuation.py:1969:    key, effective_from, overrides=None, drop=(), duplicate=None,
> src\tests\test_stage7_valuation.py:1970:    record_updates=None, effective_until=None, model_version="STAGE7_V1",
  src\tests\test_stage7_valuation.py:1971:):
  src\tests\test_stage7_valuation.py:1972:    from dataclasses import replace
  src\tests\test_stage7_valuation.py:1973:    from src.valuation.parameters import ParameterRecord,
ParameterSetVersion, live_genesis_parameter_set
  src\tests\test_stage7_valuation.py:1974:
  src\tests\test_stage7_valuation.py:1975:    overrides = overrides or {}
> src\tests\test_stage7_valuation.py:1976:    record_updates = record_updates or {}
  src\tests\test_stage7_valuation.py:1977:    records = []
  src\tests\test_stage7_valuation.py:1978:    for record in live_genesis_parameter_set().records:
  src\tests\test_stage7_valuation.py:1979:        if record.parameter_name in drop:
  src\tests\test_stage7_valuation.py:1980:            continue
> src\tests\test_stage7_valuation.py:1981:        updates = dict(record_updates.get(record.parameter_name, {}))
> src\tests\test_stage7_valuation.py:1982:        updates["parameter_value"] = updates.get(
  src\tests\test_stage7_valuation.py:1983:            "parameter_value", overrides.get(record.parameter_name,
record.parameter_value)
  src\tests\test_stage7_valuation.py:1984:        )
> src\tests\test_stage7_valuation.py:1985:        records.append(replace(record, **updates))
  src\tests\test_stage7_valuation.py:1986:    if duplicate:
  src\tests\test_stage7_valuation.py:1987:        records.append(ParameterRecord(duplicate, 1.0, None, "duplicate"))
  src\tests\test_stage7_valuation.py:1988:    return ParameterSetVersion(
  src\tests\test_stage7_valuation.py:2003:        forecast_reliability_score=85.0, historical_pe_values=[7.0],
  src\tests\test_stage7_valuation.py:2004:    )
> src\tests\test_stage7_valuation.py:2005:    base.update(kwargs)
  src\tests\test_stage7_valuation.py:2006:    return ValuationEngine().calculate_valuation(**base)
  src\tests\test_stage7_valuation.py:2007:
  src\tests\test_stage7_valuation.py:2008:
  src\tests\test_stage7_valuation.py:2565:        value["L"].extend([1])
  src\tests\test_stage7_valuation.py:2566:    with pytest.raises((AttributeError, TypeError)):
> src\tests\test_stage7_valuation.py:2567:        value["K"].update({"z": 1})
  src\tests\test_stage7_valuation.py:2568:    with pytest.raises(TypeError):
  src\tests\test_stage7_valuation.py:2569:        del value["L"]
  src\tests\test_stage7_valuation.py:2570:    assert record.parameter_value == _t4_nested_value()
  src\tests\test_stage7_valuation.py:2939:        "TEST/S1/V2",
  src\tests\test_stage7_valuation.py:2940:        datetime(2025, 1, 1),
> src\tests\test_stage7_valuation.py:2941:        record_updates={parameter_name: {field: new_value}},
  src\tests\test_stage7_valuation.py:2942:    )
  src\tests\test_stage7_valuation.py:2943:    registry = _p35_registry(original)
  src\tests\test_stage7_valuation.py:2944:    original_fingerprint = original.material_fingerprint
  src\tests\test_stage7_valuation.py:2978:
  src\tests\test_stage7_valuation.py:2979:
> src\tests\test_stage7_valuation.py:2980:def
test_s1_identical_registration_is_a_deterministic_noop_and_metadata_updates_are_audited(monkeypatch):
  src\tests\test_stage7_valuation.py:2981:    from src.valuation.parameters import ParameterRegistry
  src\tests\test_stage7_valuation.py:2982:
  src\tests\test_stage7_valuation.py:2983:    _install_test_only_target_pe(monkeypatch)
  src\tests\test_stage7_valuation.py:2991:
  src\tests\test_stage7_valuation.py:2992:    before = _p35_call(parameter_registry=registry,
parameter_version_key=version.version_key)
> src\tests\test_stage7_valuation.py:2993:    updated = registry.update_descriptive_metadata(
  src\tests\test_stage7_valuation.py:2994:        version.version_key,
  src\tests\test_stage7_valuation.py:2995:        parameter_name,
  src\tests\test_stage7_valuation.py:2996:        "Reviewed display description only.",
  src\tests\test_stage7_valuation.py:2999:        recorded_at=datetime(2026, 12, 15, tzinfo=timezone.utc),
  src\tests\test_stage7_valuation.py:3000:    )
> src\tests\test_stage7_valuation.py:3001:    updated_version = updated.versions[0]
> src\tests\test_stage7_valuation.py:3002:    after = _p35_call(parameter_registry=updated,
parameter_version_key=version.version_key)
  src\tests\test_stage7_valuation.py:3003:
  src\tests\test_stage7_valuation.py:3004:    assert registry.versions[0] is version
  src\tests\test_stage7_valuation.py:3005:    assert next(
  src\tests\test_stage7_valuation.py:3007:    ) == original_description
  src\tests\test_stage7_valuation.py:3008:    assert next(
> src\tests\test_stage7_valuation.py:3009:        record.description for record in updated_version.records if
record.parameter_name == parameter_name
  src\tests\test_stage7_valuation.py:3010:    ) == "Reviewed display description only."
> src\tests\test_stage7_valuation.py:3011:    assert updated_version.version_key == version.version_key
> src\tests\test_stage7_valuation.py:3012:    assert updated_version.material_fingerprint ==
version.material_fingerprint
> src\tests\test_stage7_valuation.py:3013:    assert updated.metadata_audit[-1].previous_description ==
original_description
> src\tests\test_stage7_valuation.py:3014:    assert updated.metadata_audit[-1].new_description == "Reviewed display
description only."
> src\tests\test_stage7_valuation.py:3015:    assert updated.metadata_audit[-1].actor == "test-reviewer"
> src\tests\test_stage7_valuation.py:3016:    assert updated.metadata_audit[-1].reason.startswith("Corrected wording")
> src\tests\test_stage7_valuation.py:3017:    assert updated.metadata_audit[-1].recorded_at == datetime(2026, 12, 15,
tzinfo=timezone.utc)
  src\tests\test_stage7_valuation.py:3018:    assert after.metadata["parameter_selection"]["version_key"] ==
version.version_key
  src\tests\test_stage7_valuation.py:3019:    assert after.metadata["parameter_selection"]["material_fingerprint"] ==
before.metadata["parameter_selection"]["material_fingerprint"]
  src\tests\test_stage7_valuation.py:3020:    assert after.expected_fair_value == before.expected_fair_value
  src\tests\test_stage7_valuation.py:3021:    assert after.valuation_status == before.valuation_status
> src\tests\test_stage7_valuation.py:3022:    assert updated.update_descriptive_metadata(
  src\tests\test_stage7_valuation.py:3023:        version.version_key,
  src\tests\test_stage7_valuation.py:3024:        parameter_name,
  src\tests\test_stage7_valuation.py:3025:        "Reviewed display description only.",
  src\tests\test_stage7_valuation.py:3027:        reason="No-op check.",
  src\tests\test_stage7_valuation.py:3028:        recorded_at=datetime(2026, 12, 15, tzinfo=timezone.utc),
> src\tests\test_stage7_valuation.py:3029:    ) is updated
  src\tests\test_stage7_valuation.py:3030:
  src\tests\test_stage7_valuation.py:3031:
  src\tests\test_stage7_valuation.py:3032:def
test_s1_canonical_identity_is_order_independent_and_rejects_unknown_objects():
  src\tests\test_stage8_market_service.py:57:        close_price=None if close is None else Decimal(str(close)),
  src\tests\test_stage8_market_service.py:58:    )
> src\tests\test_stage8_market_service.py:59:    values.update(overrides)
  src\tests\test_stage8_market_service.py:60:    return MarketDaily(**values)
  src\tests\test_stage8_market_service.py:61:
  src\tests\test_stage8_market_service.py:62:
  src\tests\test_stage8_market_service.py:76:        volume=None, value=None, trade_count=None, source=None,
  src\tests\test_stage8_market_service.py:77:    )
> src\tests\test_stage8_market_service.py:78:    values.update(overrides)
  src\tests\test_stage8_market_service.py:79:    return MarketHistoryObservation(**values)
  src\tests\test_stage8_market_service.py:80:
  src\tests\test_stage8_market_service.py:81:
  src\tests\test_stage8_market_service.py:201:    # Reproduce an old database state so the adapter's defensive
duplicate
  src\tests\test_stage8_market_service.py:202:    # handling remains testable without weakening the current
model/index.
> src\tests\test_stage8_market_service.py:203:    session.execute(text("DROP INDEX uq_market_daily_jalali_identity"))
  src\tests\test_stage8_market_service.py:204:    _add_series(session, company_id, range(1, 30))
  src\tests\test_stage8_market_service.py:205:    session.add(_row(company_id, jd(5), 77))
  src\tests\test_stage8_market_service.py:206:    session.flush()
  src\tests\test_stage8_market_service.py:298:    ]
  src\tests\test_stage8_market_service.py:299:    values = dict(volume=1000, value=Decimal("100000.00"))
> src\tests\test_stage8_market_service.py:300:    values.update(last_overrides)
  src\tests\test_stage8_market_service.py:301:    history.append(_observation(company_id, jd(size - 1),
market_data_id=size, **values))
  src\tests\test_stage8_market_service.py:302:    return tuple(history)
  src\tests\test_stage8_market_service.py:303:
  src\tests\test_task001_compiled_metadata_parity.py:37:        )
  src\tests\test_task001_compiled_metadata_parity.py:38:        connection.execute(text(
> src\tests\test_task001_compiled_metadata_parity.py:39:            "INSERT INTO
schema_migrations(version,name,applied_at) "
  src\tests\test_task001_compiled_metadata_parity.py:40:            "VALUES
(9,'codal_excel_source_metadata','2026-11-07 11:15:36')"
  src\tests\test_task001_compiled_metadata_parity.py:41:        ))
  src\tests\test_task001_compiled_metadata_parity.py:42:
  src\tests\test_task001_compiled_metadata_parity.py:301:            )
  src\tests\test_task001_compiled_metadata_parity.py:302:            for constraint in table.constraints
> src\tests\test_task001_compiled_metadata_parity.py:303:            if constraint.__class__.__name__ ==
"CheckConstraint"
  src\tests\test_task001_compiled_metadata_parity.py:304:        ], key=repr))
  src\tests\test_task001_compiled_metadata_parity.py:305:        inventory[(table_name, "unique_constraints")] =
tuple(sorted([
  src\tests\test_task001_compiled_metadata_parity.py:306:            (
  src\tests\test_task017_model_constraints.py:119:        fields = dict(company_id=company.company_id,
period_type="MONTH", start_date=date(2024, 1, 1),
  src\tests\test_task017_model_constraints.py:120:            end_date=date(2024, 1, 31), fiscal_year=1403,
months_length=1)
> src\tests\test_task017_model_constraints.py:121:        fields.update(changes)
  src\tests\test_task017_model_constraints.py:122:        _rejected(s, FinancialPeriod(**fields))
  src\tests\test_task017_model_constraints.py:123:
  src\tests\test_task017_model_constraints.py:124:
  src\tests\test_task017_model_constraints.py:231:            )
  src\tests\test_task017_model_constraints.py:232:            connection.execute(text(
> src\tests\test_task017_model_constraints.py:233:                "INSERT INTO
schema_migrations(version,name,applied_at) "
  src\tests\test_task017_model_constraints.py:234:                "VALUES (9,'codal_excel_source_metadata','2026-11-07
11:15:36')"
  src\tests\test_task017_model_constraints.py:235:            ))
  src\tests\test_task017_model_constraints.py:236:        monkeypatch.setattr(migration_runner, "_migration_list",
lambda: migrations)
  src\tests\test_task017_model_constraints.py:247:    # disabled just as the migration runner's schema-only fixture
does.
  src\tests\test_task017_model_constraints.py:248:    insert = text(
> src\tests\test_task017_model_constraints.py:249:        "INSERT INTO canonical_financial_periods "
  src\tests\test_task017_model_constraints.py:250:        "(company_id, temporal_type, start_year, start_month,
start_day, "
  src\tests\test_task017_model_constraints.py:251:        "end_year, end_month, end_day, months_length) "
  src\tests\test_task017_model_constraints.py:252:        "VALUES (1, 'INSTANT', :year, :month, :day, :year, :month,
:day, 0)"
  src\tests\test_task017_model_constraints.py:257:        connection.execute(insert, {"year": 1403, "month": 12,
"day": 30})
  src\tests\test_task017_model_constraints.py:258:
> src\tests\test_task017_model_constraints.py:259:    # Invalid Esfand 30, invalid month/day, and invalid dates on
UPDATE fail.
  src\tests\test_task017_model_constraints.py:260:    for year, month, day in ((1402, 12, 30), (1403, 13, 1), (1403,
7, 31), (1403, 1, 32)):
  src\tests\test_task017_model_constraints.py:261:        with pytest.raises(IntegrityError):
  src\tests\test_task017_model_constraints.py:262:            with engine.begin() as connection:
  src\tests\test_task017_model_constraints.py:271:            with engine.begin() as connection:
  src\tests\test_task017_model_constraints.py:272:                connection.execute(text(
> src\tests\test_task017_model_constraints.py:273:                    f"UPDATE canonical_financial_periods SET
{assignment} "
  src\tests\test_task017_model_constraints.py:274:                    "WHERE period_id=1"
  src\tests\test_task017_model_constraints.py:275:                ))
  src\tests\test_task017_model_constraints.py:276:
  src\tests\test_task017_model_constraints.py:279:    with engine.begin() as connection:
  src\tests\test_task017_model_constraints.py:280:        connection.execute(text(
> src\tests\test_task017_model_constraints.py:281:            "INSERT INTO derived_financial_fact_inputs "
  src\tests\test_task017_model_constraints.py:282:            "(derived_fact_id, normalized_fact_id, input_role) "
  src\tests\test_task017_model_constraints.py:283:            "VALUES (91001, 92001, 'SOURCE')"
  src\tests\test_task017_model_constraints.py:284:        ))
  src\tests\test_task017_model_constraints.py:285:        connection.execute(text(
> src\tests\test_task017_model_constraints.py:286:            "INSERT INTO derived_financial_fact_inputs "
  src\tests\test_task017_model_constraints.py:287:            "(derived_fact_id, derived_input_fact_id, input_role) "
  src\tests\test_task017_model_constraints.py:288:            "VALUES (91002, 93001, 'SOURCE')"
  src\tests\test_task017_model_constraints.py:289:        ))
  src\tests\test_task017_model_constraints.py:292:        with engine.begin() as second_connection:
  src\tests\test_task017_model_constraints.py:293:            second_connection.execute(text(
> src\tests\test_task017_model_constraints.py:294:                "INSERT INTO derived_financial_fact_inputs "
  src\tests\test_task017_model_constraints.py:295:                "(derived_fact_id, normalized_fact_id, input_role) "
  src\tests\test_task017_model_constraints.py:296:                "VALUES (91001, 92001, 'SOURCE')"
  src\tests\test_task017_model_constraints.py:297:            ))
  src\tests\test_task017_model_constraints.py:300:        with engine.begin() as second_connection:
  src\tests\test_task017_model_constraints.py:301:            second_connection.execute(text(
> src\tests\test_task017_model_constraints.py:302:                "INSERT INTO derived_financial_fact_inputs "
  src\tests\test_task017_model_constraints.py:303:                "(derived_fact_id, derived_input_fact_id,
input_role) "
  src\tests\test_task017_model_constraints.py:304:                "VALUES (91002, 93001, 'SOURCE')"
  src\tests\test_task017_model_constraints.py:305:            ))
  src\tests\test_task017_model_constraints.py:320:def
test_runner_recognizes_legacy_baseline_without_losing_business_row(db):
  src\tests\test_task017_model_constraints.py:321:    with db.begin() as c:
> src\tests\test_task017_model_constraints.py:322:        c.execute(text("CREATE TABLE legacy_business (id INTEGER
PRIMARY KEY, payload TEXT NOT NULL)"))
> src\tests\test_task017_model_constraints.py:323:        c.execute(text("INSERT INTO legacy_business VALUES (1,
'keep')"))
  src\tests\test_task017_model_constraints.py:324:    assert MigrationRunner(db).upgrade() == 27
  src\tests\test_task017_model_constraints.py:325:    with db.connect() as c:
  src\tests\test_task017_model_constraints.py:326:        assert c.execute(text("SELECT payload FROM legacy_business
WHERE id=1")).scalar_one() == "keep"
  src\tests\test_task017_model_constraints.py:331:    Base.metadata.create_all(db)
  src\tests\test_task017_model_constraints.py:332:    with db.begin() as c:
> src\tests\test_task017_model_constraints.py:333:        c.execute(text("INSERT INTO industries (industry_code,
industry_name) VALUES ('I','Industry')"))
> src\tests\test_task017_model_constraints.py:334:        c.execute(text("INSERT INTO companies (ticker, company_name,
industry_id, status, is_active) VALUES ('T','Test',1,'ACTIVE',1)"))
> src\tests\test_task017_model_constraints.py:335:        c.execute(text("INSERT INTO financial_periods
(company_id,period_type,start_date,end_date,fiscal_year,months_length,is_ytd) VALUES
(1,'QUARTER','2024-01-01','2024-03-31',1403,3,0)"))
> src\tests\test_task017_model_constraints.py:336:        c.execute(text("INSERT INTO reports
(company_id,report_type,title,financial_period_id,is_correction) VALUES (1,'Q','Q',1,0)"))
  src\tests\test_task017_model_constraints.py:337:        c.execute(text("DROP INDEX uq_report_current_version"))
> src\tests\test_task017_model_constraints.py:338:        c.execute(text("INSERT INTO report_versions
(report_id,version_number,publication_datetime,is_current_version,is_restated) VALUES
(1,1,'2024-04-01',1,0),(1,2,'2024-05-01',1,0)"))
> src\tests\test_task017_model_constraints.py:339:        c.execute(text("CREATE TABLE schema_migrations (version
INTEGER PRIMARY KEY, name VARCHAR(200) NOT NULL, applied_at DATETIME NOT NULL)"))
  src\tests\test_task017_model_constraints.py:340:        # Seed the exact supported migration prefix so the runner
reaches
  src\tests\test_task017_model_constraints.py:341:        # migration 4's duplicate-current-version preflight instead
of rejecting
  src\tests\test_task017_model_constraints.py:342:        # this fixture's synthetic, unknown ledger identities first.
  src\tests\test_task017_model_constraints.py:343:        for migration in
tuple(migration_runner._migration_list())[:3]:
  src\tests\test_task017_model_constraints.py:344:            c.execute(
> src\tests\test_task017_model_constraints.py:345:                text("INSERT INTO schema_migrations VALUES
(:n,:name,'2024-01-01')"),
  src\tests\test_task017_model_constraints.py:346:                {"n": migration.version, "name": migration.name},
  src\tests\test_task017_model_constraints.py:347:            )
  src\tests\test_task017_model_constraints.py:348:    with pytest.raises(RuntimeError, match="multiple current"):
  src\tests\test_template_catalog_repository.py:107:    with engine.begin() as connection:
  src\tests\test_template_catalog_repository.py:108:        connection.execute(text(
> src\tests\test_template_catalog_repository.py:109:            "INSERT INTO
schema_migrations(version,name,applied_at) "
  src\tests\test_template_catalog_repository.py:110:            "VALUES (9,'codal_excel_source_metadata','2026-11-07
11:15:36')"))
  src\tests\test_template_catalog_repository.py:111:    monkeypatch.setattr(migration_runner, "_migration_list",
lambda: migrations)
  src\tests\test_template_catalog_repository.py:112:    assert MigrationRunner(engine).upgrade() == 28
  src\tests\test_template_catalog_repository.py:143:        connection.exec_driver_sql("BEGIN IMMEDIATE")
  src\tests\test_template_catalog_repository.py:144:        connection.exec_driver_sql(
> src\tests\test_template_catalog_repository.py:145:            "INSERT INTO industries(industry_code,industry_name)
VALUES ('BANK','Bank')"
  src\tests\test_template_catalog_repository.py:146:        )
  src\tests\test_template_catalog_repository.py:147:        connection.exec_driver_sql(
> src\tests\test_template_catalog_repository.py:148:            "INSERT INTO
companies(ticker,company_name,industry_id,codal_symbol,status,is_active) "
  src\tests\test_template_catalog_repository.py:149:            "VALUES ('LEGACY','Legacy
Bank',1,'legacy-bank','ACTIVE',1)"
  src\tests\test_template_catalog_repository.py:150:        )
  src\tests\test_template_catalog_repository.py:151:        connection.exec_driver_sql(
> src\tests\test_template_catalog_repository.py:152:            "INSERT INTO
companies(ticker,company_name,industry_id,codal_symbol,status,is_active) "
  src\tests\test_template_catalog_repository.py:153:            "VALUES ('LEGACY2','Second Legacy
Bank',1,'legacy-bank-2','ACTIVE',1)"
  src\tests\test_template_catalog_repository.py:154:        )
> src\tests\test_template_catalog_repository.py:155:        connection.exec_driver_sql("CREATE TABLE
template_scope_audit (template_id TEXT NOT NULL)")
  src\tests\test_template_catalog_repository.py:156:        connection.exec_driver_sql("DROP TABLE
company_table_template")
  src\tests\test_template_catalog_repository.py:157:        connection.exec_driver_sql(
> src\tests\test_template_catalog_repository.py:158:            "CREATE TABLE company_table_template ("
  src\tests\test_template_catalog_repository.py:159:            "template_id VARCHAR(200) NOT NULL PRIMARY KEY, "
  src\tests\test_template_catalog_repository.py:160:            "company_id INTEGER NOT NULL, report_type_id
VARCHAR(40) NOT NULL, "
  src\tests\test_template_catalog_repository.py:161:            "created_at DATETIME NOT NULL, created_by VARCHAR(200)
NOT NULL, "
  src\tests\test_template_catalog_repository.py:166:        )
  src\tests\test_template_catalog_repository.py:167:        connection.exec_driver_sql(
> src\tests\test_template_catalog_repository.py:168:            "INSERT INTO company_table_template VALUES "
  src\tests\test_template_catalog_repository.py:169:
"('legacy-company-template',1,'PERIODIC_FINANCIAL','2026-01-01 00:00:00','legacy-test')"
  src\tests\test_template_catalog_repository.py:170:        )
  src\tests\test_template_catalog_repository.py:171:        connection.exec_driver_sql(
  src\tests\test_template_catalog_repository.py:175:        connection.exec_driver_sql(
  src\tests\test_template_catalog_repository.py:176:            "CREATE TRIGGER trg_custom_template_audit AFTER INSERT
ON company_table_template "
> src\tests\test_template_catalog_repository.py:177:            "BEGIN INSERT INTO template_scope_audit(template_id)
VALUES (NEW.template_id); END"
  src\tests\test_template_catalog_repository.py:178:        )
  src\tests\test_template_catalog_repository.py:179:        connection.exec_driver_sql(
> src\tests\test_template_catalog_repository.py:180:            "INSERT INTO company_table_template_version "
  src\tests\test_template_catalog_repository.py:181:
"(template_id,version_number,version_label,status,source_workbook_sha256,template_sha256,"
  src\tests\test_template_catalog_repository.py:182:            "template_schema_version,created_at,created_by) "
  src\tests\test_template_catalog_repository.py:183:            "VALUES
('legacy-company-template',1,'1','DRAFT',:source,:template,1,"
  src\tests\test_template_catalog_repository.py:207:        }
  src\tests\test_template_catalog_repository.py:208:        connection.exec_driver_sql(
> src\tests\test_template_catalog_repository.py:209:            "INSERT INTO company_table_template "
  src\tests\test_template_catalog_repository.py:210:
"(template_id,scope_type,company_id,industry_code,report_type_id,created_at,created_by) "
  src\tests\test_template_catalog_repository.py:211:            "VALUES
('post-rebuild-template','COMPANY',2,NULL,'PERIODIC_FINANCIAL',"
  src\tests\test_template_catalog_repository.py:212:            "'2026-01-02 00:00:00','post-rebuild')"
  src\tests\test_template_catalog_repository.py:232:        connection.exec_driver_sql("BEGIN IMMEDIATE")
  src\tests\test_template_catalog_repository.py:233:        connection.exec_driver_sql(
> src\tests\test_template_catalog_repository.py:234:            "INSERT INTO industries(industry_code,industry_name)
VALUES ('BANK','Bank')"
  src\tests\test_template_catalog_repository.py:235:        )
  src\tests\test_template_catalog_repository.py:236:        connection.exec_driver_sql(
> src\tests\test_template_catalog_repository.py:237:            "INSERT INTO
companies(ticker,company_name,industry_id,codal_symbol,status,is_active) "
  src\tests\test_template_catalog_repository.py:238:            "VALUES ('ROLLBACK','Rollback
Bank',1,'rollback-bank','ACTIVE',1)"
  src\tests\test_template_catalog_repository.py:239:        )
  src\tests\test_template_catalog_repository.py:240:        connection.exec_driver_sql("DROP TABLE
company_table_template")
  src\tests\test_template_catalog_repository.py:241:        connection.exec_driver_sql(
> src\tests\test_template_catalog_repository.py:242:            "CREATE TABLE company_table_template ("
  src\tests\test_template_catalog_repository.py:243:            "template_id VARCHAR(200) NOT NULL PRIMARY KEY, "
  src\tests\test_template_catalog_repository.py:244:            "company_id INTEGER NOT NULL, report_type_id
VARCHAR(40) NOT NULL, "
  src\tests\test_template_catalog_repository.py:245:            "created_at DATETIME NOT NULL, created_by VARCHAR(200)
NOT NULL, "
  src\tests\test_template_catalog_repository.py:250:        )
  src\tests\test_template_catalog_repository.py:251:        connection.exec_driver_sql(
> src\tests\test_template_catalog_repository.py:252:            "INSERT INTO company_table_template VALUES "
  src\tests\test_template_catalog_repository.py:253:
"('rollback-template',1,'PERIODIC_FINANCIAL','2026-01-01 00:00:00','rollback-test')"
  src\tests\test_template_catalog_repository.py:254:        )
  src\tests\test_template_catalog_repository.py:255:        connection.exec_driver_sql(
> src\tests\test_template_catalog_repository.py:256:            "CREATE TABLE template_scope_audit (template_id TEXT
NOT NULL)"
  src\tests\test_template_catalog_repository.py:257:        )
  src\tests\test_template_catalog_repository.py:258:        connection.exec_driver_sql(
  src\tests\test_template_catalog_repository.py:259:            "CREATE TRIGGER trg_custom_template_restore_failure
AFTER INSERT ON company_table_template "
> src\tests\test_template_catalog_repository.py:260:            "BEGIN INSERT INTO template_scope_audit(template_id)
VALUES (NEW.template_id); END"
  src\tests\test_template_catalog_repository.py:261:        )
  src\tests\test_template_catalog_repository.py:262:        connection.commit()
  src\tests\test_template_catalog_repository.py:263:        connection.exec_driver_sql("PRAGMA foreign_keys=ON")
  src\tests\test_template_catalog_repository.py:666:                start_row=3, end_row=4, span_order=3)
  src\tests\test_template_catalog_repository.py:667:        with pytest.raises(TemplateResolutionError,
match="TEMPLATE_SPAN_BODY_INVALID"):
> src\tests\test_template_catalog_repository.py:668:            repository.update_extraction_span(first.span_id,
node_id=node.node_id,
  src\tests\test_template_catalog_repository.py:669:                source_column_index=2, start_row=1, end_row=2)
  src\tests\test_template_catalog_repository.py:670:        with pytest.raises(TemplateResolutionError,
match="TEMPLATE_SPAN_SLOT_INVALID"):
  src\tests\test_template_catalog_repository.py:671:            repository.add_extraction_span(node_id=node.node_id,
source_column_index=3,
  src\tests\test_template_catalog_repository.py:674:            with session.begin_nested():
  src\tests\test_template_catalog_repository.py:675:                session.execute(text(
> src\tests\test_template_catalog_repository.py:676:                    "INSERT INTO template_extraction_span "
  src\tests\test_template_catalog_repository.py:677:
"(node_id,source_column_index,start_row,end_row,value_state_policy,span_order) "
  src\tests\test_template_catalog_repository.py:678:                    "VALUES
(:node,2,3,4,'BLANK_GRAY_AS_ZERO',3)"), {"node": node.node_id})
  src\tests\test_template_catalog_repository.py:679:        second =
session.scalar(select(TemplateExtractionSpan).where(
  src\tests\test_template_catalog_repository.py:683:            with session.begin_nested():
  src\tests\test_template_catalog_repository.py:684:                session.execute(text(
> src\tests\test_template_catalog_repository.py:685:                    "UPDATE template_extraction_span SET
start_row=3 WHERE span_id=:span"),
  src\tests\test_template_catalog_repository.py:686:                    {"span": second.span_id})
  src\tests\test_template_catalog_repository.py:687:        with pytest.raises(IntegrityError):
  src\tests\test_template_catalog_repository.py:688:            with session.begin_nested():
  src\tests\test_template_catalog_repository.py:689:                session.execute(text(
> src\tests\test_template_catalog_repository.py:690:                    "INSERT INTO template_extraction_span "
  src\tests\test_template_catalog_repository.py:691:
"(node_id,source_column_index,start_row,end_row,value_state_policy,span_order) "
  src\tests\test_template_catalog_repository.py:692:                    "VALUES
(:node,2,5,5,'BLANK_GRAY_AS_ZERO',3)"), {"node": node.node_id})
  src\tests\test_template_catalog_repository.py:693:        with pytest.raises(IntegrityError):
  src\tests\test_template_catalog_repository.py:694:            with session.begin_nested():
  src\tests\test_template_catalog_repository.py:695:                session.execute(text(
> src\tests\test_template_catalog_repository.py:696:                    "INSERT INTO template_extraction_span "
  src\tests\test_template_catalog_repository.py:697:
"(node_id,source_column_index,start_row,end_row,value_state_policy,span_order) "
  src\tests\test_template_catalog_repository.py:698:                    "VALUES
(:node,3,2,2,'BLANK_GRAY_AS_ZERO',3)"), {"node": node.node_id})
  src\tests\test_template_catalog_repository.py:699:
  src\tests\test_template_catalog_repository.py:725:                start_row=2, end_row=2, span_order=2)
  src\tests\test_template_catalog_repository.py:726:        with pytest.raises(TemplateResolutionError,
match="TEMPLATE_SPAN_SLOT_INVALID"):
> src\tests\test_template_catalog_repository.py:727:            repository.update_header_binding(child.node_id,
binding_mode="OWN", source_node_id=None)
  src\tests\test_template_catalog_repository.py:728:        with pytest.raises(IntegrityError):
  src\tests\test_template_catalog_repository.py:729:            with session.begin_nested():
  src\tests\test_template_catalog_repository.py:730:                session.execute(text(
> src\tests\test_template_catalog_repository.py:731:                    "UPDATE template_header_binding SET
binding_mode='OWN',source_node_id=NULL WHERE node_id=:id"),
  src\tests\test_template_catalog_repository.py:732:                    {"id": child.node_id})
  src\tests\test_template_catalog_repository.py:733:
  src\tests\test_template_catalog_repository.py:734:
  src\tests\test_template_catalog_repository.py:756:            start_row=4, end_row=4, span_order=1)
  src\tests\test_template_catalog_repository.py:757:        with pytest.raises(TemplateResolutionError,
match="TEMPLATE_SPAN_OWNERSHIP_OVERLAP"):
> src\tests\test_template_catalog_repository.py:758:            repository.update_extraction_span(
  src\tests\test_template_catalog_repository.py:759:
session.scalar(select(TemplateExtractionSpan.span_id).where(
  src\tests\test_template_catalog_repository.py:760:                    TemplateExtractionSpan.node_id ==
second.node_id)),
  src\tests\test_template_catalog_repository.py:761:                node_id=second.node_id, source_column_index=2,
start_row=3, end_row=4)
  src\tests\test_template_catalog_repository.py:763:            with session.begin_nested():
  src\tests\test_template_catalog_repository.py:764:                session.execute(text(
> src\tests\test_template_catalog_repository.py:765:                    "UPDATE template_extraction_span SET
start_row=3 WHERE node_id=:node"),
  src\tests\test_template_catalog_repository.py:766:                    {"node": second.node_id})
  src\tests\test_template_catalog_repository.py:767:        with pytest.raises(IntegrityError):
  src\tests\test_template_catalog_repository.py:768:            with session.begin_nested():
  src\tests\test_template_catalog_repository.py:769:                session.execute(text(
> src\tests\test_template_catalog_repository.py:770:                    "INSERT INTO template_extraction_span "
  src\tests\test_template_catalog_repository.py:771:
"(node_id,source_column_index,start_row,end_row,value_state_policy,span_order) "
  src\tests\test_template_catalog_repository.py:772:                    "VALUES
(:node,2,3,4,'BLANK_GRAY_AS_ZERO',1)"), {"node": third.node_id})
  src\tests\test_template_catalog_repository.py:773:        other_sheet =
TemplateWorksheet(template_version_id=version.template_version_id,
  src\tests\test_template_catalog_repository.py:834:            TemplateNodeRange.node_id == node.node_id,
TemplateNodeRange.range_role == "BODY"))
  src\tests\test_template_catalog_repository.py:835:        with pytest.raises(TemplateResolutionError,
match="TEMPLATE_SPAN_BODY_INVALID"):
> src\tests\test_template_catalog_repository.py:836:            repository.update_body_range(body.range_id,
range_role="BODY", min_row=3,
  src\tests\test_template_catalog_repository.py:837:                max_row=4, min_column=2, max_column=2)
  src\tests\test_template_catalog_repository.py:838:        with pytest.raises(IntegrityError):
  src\tests\test_template_catalog_repository.py:839:            with session.begin_nested():
  src\tests\test_template_catalog_repository.py:840:                session.execute(text(
> src\tests\test_template_catalog_repository.py:841:                    "UPDATE template_node_range SET min_row=3
WHERE range_id=:id"), {"id": body.range_id})
  src\tests\test_template_catalog_repository.py:842:        with pytest.raises(IntegrityError):
  src\tests\test_template_catalog_repository.py:843:            with session.begin_nested():
  src\tests\test_template_catalog_repository.py:844:                session.execute(text("DELETE FROM
template_node_range WHERE range_id=:id"), {"id": body.range_id})
> src\tests\test_template_catalog_repository.py:845:        repository.update_body_range(body.range_id,
range_role="BODY", min_row=1,
  src\tests\test_template_catalog_repository.py:846:            max_row=4, min_column=1, max_column=3)
  src\tests\test_template_catalog_repository.py:847:        extra_body = TemplateNodeRange(node_id=node.node_id,
range_role="BODY", range_order=2,
  src\tests\test_template_catalog_repository.py:848:            min_row=2, max_row=3, min_column=2, max_column=2,
source_a1_range="B2:B3")
  src\tests\test_template_catalog_repository.py:855:            repository.delete_column_slot(slot.column_slot_id)
  src\tests\test_template_catalog_repository.py:856:        with pytest.raises(TemplateResolutionError,
match="TEMPLATE_SPAN_SLOT_INVALID"):
> src\tests\test_template_catalog_repository.py:857:
repository.update_column_slot_source(slot.column_slot_id, 3)
  src\tests\test_template_catalog_repository.py:858:        with pytest.raises(IntegrityError):
  src\tests\test_template_catalog_repository.py:859:            with session.begin_nested():
  src\tests\test_template_catalog_repository.py:860:                session.execute(text("DELETE FROM
template_column_slot WHERE column_slot_id=:id"),
  src\tests\test_template_catalog_repository.py:863:            with session.begin_nested():
  src\tests\test_template_catalog_repository.py:864:                session.execute(text(
> src\tests\test_template_catalog_repository.py:865:                    "UPDATE template_column_slot SET
source_column_index=3 WHERE column_slot_id=:id"),
  src\tests\test_template_catalog_repository.py:866:                    {"id": slot.column_slot_id})
  src\tests\test_template_catalog_repository.py:867:        session.execute(text(
> src\tests\test_template_catalog_repository.py:868:            "UPDATE template_column_slot SET column_role='CONTEXT'
WHERE column_slot_id=:id"),
  src\tests\test_template_catalog_repository.py:869:            {"id": slot.column_slot_id})
  src\tests\test_template_catalog_repository.py:870:        unused = TemplateColumnSlot(node_id=node.node_id,
slot_code="UNUSED", ordinal=2,
  src\tests\test_template_catalog_repository.py:871:            source_column_index=3, column_role="CONTEXT")
  src\tests\test_template_catalog_repository.py:872:        session.add(unused)
  src\tests\test_template_catalog_repository.py:873:        session.flush()
> src\tests\test_template_catalog_repository.py:874:
repository.update_column_slot_source(unused.column_slot_id, 1)
  src\tests\test_template_catalog_repository.py:875:        repository.delete_column_slot(unused.column_slot_id)
  src\tests\test_template_catalog_repository.py:876:        binding = session.get(TemplateHeaderBinding, node.node_id)
  src\tests\test_template_catalog_repository.py:877:        with pytest.raises(TemplateResolutionError,
match="TEMPLATE_SPAN_SLOT_INVALID"):
> src\tests\test_template_catalog_repository.py:878:            repository.update_header_binding(node.node_id,
binding_mode="INHERIT", source_node_id=node.node_id)
  src\tests\test_template_catalog_repository.py:879:        with pytest.raises(TemplateResolutionError,
match="TEMPLATE_SPAN_SLOT_INVALID"):
  src\tests\test_template_catalog_repository.py:880:            repository.delete_header_binding(node.node_id)
  src\tests\test_template_catalog_repository.py:881:        with pytest.raises(IntegrityError):
  src\tests\test_template_catalog_repository.py:882:            with session.begin_nested():
  src\tests\test_template_catalog_repository.py:883:                session.execute(text(
> src\tests\test_template_catalog_repository.py:884:                    "UPDATE template_header_binding SET
binding_mode='INHERIT',source_node_id=node_id WHERE node_id=:id"),
  src\tests\test_template_catalog_repository.py:885:                    {"id": node.node_id})
  src\tests\test_template_catalog_repository.py:886:        with pytest.raises(IntegrityError):
  src\tests\test_template_catalog_repository.py:887:            with session.begin_nested():
  src\tests\test_template_catalog_repository.py:920:        with pytest.raises(IntegrityError):
  src\tests\test_template_catalog_repository.py:921:            with session.begin_nested():
> src\tests\test_template_catalog_repository.py:922:                session.execute(text("UPDATE template_layout_node
SET min_row=3 WHERE node_id=:id"),
  src\tests\test_template_catalog_repository.py:923:                    {"id": parent.node_id})
  src\tests\test_template_catalog_repository.py:924:        parent_body =
session.scalar(select(TemplateNodeRange).where(
  src\tests\test_template_catalog_repository.py:925:            TemplateNodeRange.node_id == parent.node_id,
TemplateNodeRange.range_role == "BODY"))
> src\tests\test_template_catalog_repository.py:926:        session.execute(text("UPDATE template_node_range SET
min_row=1 WHERE range_id=:id"),
  src\tests\test_template_catalog_repository.py:927:            {"id": parent_body.range_id})
  src\tests\test_template_catalog_repository.py:928:        child_body =
session.scalar(select(TemplateNodeRange).where(
  src\tests\test_template_catalog_repository.py:929:            TemplateNodeRange.node_id == child.node_id,
TemplateNodeRange.range_role == "BODY"))
  src\tests\test_template_catalog_repository.py:930:        with pytest.raises(IntegrityError):
  src\tests\test_template_catalog_repository.py:931:            with session.begin_nested():
> src\tests\test_template_catalog_repository.py:932:                session.execute(text("UPDATE template_node_range
SET max_row=3 WHERE range_id=:id"),
  src\tests\test_template_catalog_repository.py:933:                    {"id": child_body.range_id})
  src\tests\test_template_catalog_repository.py:934:        parent_slot =
session.scalar(select(TemplateColumnSlot).where(
  src\tests\test_template_catalog_repository.py:935:            TemplateColumnSlot.node_id == parent.node_id,
  src\tests\test_template_catalog_repository.py:944:            with session.begin_nested():
  src\tests\test_template_catalog_repository.py:945:                session.execute(text(
> src\tests\test_template_catalog_repository.py:946:                    "UPDATE template_column_slot SET
source_column_index=3 WHERE column_slot_id=:id"),
  src\tests\test_template_catalog_repository.py:947:                    {"id": parent_slot.column_slot_id})
> src\tests\test_template_catalog_repository.py:948:        session.execute(text("UPDATE template_column_slot SET
column_role='CONTEXT' WHERE column_slot_id=:id"),
  src\tests\test_template_catalog_repository.py:949:            {"id": parent_slot.column_slot_id})
  src\tests\test_template_catalog_repository.py:950:        assert session.get(TemplateExtractionSpan,
child_span.span_id) is not None
  src\tests\test_template_catalog_repository.py:951:
  src\tests\test_template_catalog_repository.py:1075:            with session.begin_nested():
  src\tests\test_template_catalog_repository.py:1076:                session.execute(text(
> src\tests\test_template_catalog_repository.py:1077:                    "INSERT INTO template_extraction_span "
  src\tests\test_template_catalog_repository.py:1078:
"(node_id,source_column_index,start_row,end_row,value_state_policy,span_order) "
  src\tests\test_template_catalog_repository.py:1079:                    "VALUES
(:node,2,3,4,'BLANK_GRAY_AS_ZERO',1)"),
  src\tests\test_template_catalog_repository.py:1080:                    {"node": third.node_id})
  src\tests\test_template_catalog_repository.py:1088:            with session.begin_nested():
  src\tests\test_template_catalog_repository.py:1089:                session.execute(text(
> src\tests\test_template_catalog_repository.py:1090:                    "UPDATE template_extraction_span SET
start_row=3,end_row=4 "
  src\tests\test_template_catalog_repository.py:1091:                    "WHERE span_id=:span"), {"span":
adjacent.span_id})
  src\tests\test_template_catalog_repository.py:1092:
  src\tests\test_template_catalog_repository.py:1093:        unchanged = session.get(TemplateExtractionSpan,
adjacent.span_id)
  src\tests\test_template_catalog_repository.py:1094:        assert (unchanged.start_row, unchanged.end_row) == (4, 4)
  src\tests\test_template_catalog_repository.py:1095:
> src\tests\test_template_catalog_repository.py:1096:        # A self-update and an adjacent interval remain valid.
  src\tests\test_template_catalog_repository.py:1097:        session.execute(text(
> src\tests\test_template_catalog_repository.py:1098:            "UPDATE template_extraction_span SET
start_row=4,end_row=4 "
  src\tests\test_template_catalog_repository.py:1099:            "WHERE span_id=:span"), {"span": adjacent.span_id})
  src\tests\test_template_catalog_repository.py:1100:        other_sheet =
TemplateWorksheet(template_version_id=version.template_version_id,
  src\tests\test_template_catalog_repository.py:1101:            sample_ordinal=2, sample_name="Historical independent
sheet")
  src\tests\test_template_catalog_repository.py:1202:            with session.begin_nested():
  src\tests\test_template_catalog_repository.py:1203:                session.execute(text(
> src\tests\test_template_catalog_repository.py:1204:                    "UPDATE template_column_slot SET
node_id=:target,source_column_index=3,"
  src\tests\test_template_catalog_repository.py:1205:                    "slot_code='MOVED_SLOT',ordinal=2 WHERE
column_slot_id=:slot"),
  src\tests\test_template_catalog_repository.py:1206:                    {"target": target.node_id, "slot":
original.column_slot_id})
  src\tests\test_template_catalog_repository.py:1207:
  src\tests\test_template_catalog_repository.py:1290:    with engine.begin() as connection:
  src\tests\test_template_catalog_repository.py:1291:        connection.execute(text(
> src\tests\test_template_catalog_repository.py:1292:            "INSERT INTO company_table_template "
  src\tests\test_template_catalog_repository.py:1293:
"(template_id,company_id,report_type_id,created_at,created_by) "
  src\tests\test_template_catalog_repository.py:1294:            "VALUES
('clean-lineage-template',:company_id,'PERIODIC_FINANCIAL',"
  src\tests\test_template_catalog_repository.py:1295:            "'2026-01-01 00:00:00','before-v17')"
  src\tests\test_template_catalog_repository.py:1296:        ), {"company_id": company_id})
  src\tests\test_template_catalog_repository.py:1297:        connection.execute(text(
> src\tests\test_template_catalog_repository.py:1298:            "INSERT INTO company_table_template_version "
  src\tests\test_template_catalog_repository.py:1299:
"(template_id,version_number,version_label,status,source_workbook_sha256,"
  src\tests\test_template_catalog_repository.py:1300:
"template_sha256,template_schema_version,created_at,created_by) "
  src\tests\test_template_catalog_repository.py:1301:            "VALUES
('clean-lineage-template',1,'1','DRAFT',:source,:template,1,"
  src\tests\test_template_catalog_repository.py:1307:        )
  src\tests\test_template_catalog_repository.py:1308:        connection.exec_driver_sql(
> src\tests\test_template_catalog_repository.py:1309:            "CREATE TABLE clean_lineage_template_audit
(template_id TEXT NOT NULL)"
  src\tests\test_template_catalog_repository.py:1310:        )
  src\tests\test_template_catalog_repository.py:1311:        connection.exec_driver_sql(
  src\tests\test_template_catalog_repository.py:1312:            "CREATE TRIGGER trg_clean_lineage_template_audit "
  src\tests\test_template_catalog_repository.py:1313:            "AFTER INSERT ON company_table_template "
> src\tests\test_template_catalog_repository.py:1314:            "BEGIN INSERT INTO
clean_lineage_template_audit(template_id) "
  src\tests\test_template_catalog_repository.py:1315:            "VALUES (NEW.template_id); END"
  src\tests\test_template_catalog_repository.py:1316:        )
  src\tests\test_template_catalog_repository.py:1317:
  src\tests\test_template_catalog_repository.py:1323:    with engine.begin() as connection:
  src\tests\test_template_catalog_repository.py:1324:        connection.execute(text(
> src\tests\test_template_catalog_repository.py:1325:            "INSERT INTO company_table_template "
  src\tests\test_template_catalog_repository.py:1326:
"(template_id,scope_type,company_id,industry_code,report_type_id,created_at,created_by) "
  src\tests\test_template_catalog_repository.py:1327:            "VALUES
('clean-lineage-template-2','COMPANY',:company_id,NULL,'PERIODIC_FINANCIAL',"
  src\tests\test_template_catalog_repository.py:1328:            "'2026-01-02 00:00:00','after-v17')"
  src\ui\company_fiscal_calendar.py:21:
  src\ui\company_fiscal_calendar.py:22:class CompanyFiscalCalendarWindow:
> src\ui\company_fiscal_calendar.py:23:    """View and explicitly update the saved fiscal-year start month per
company."""
  src\ui\company_fiscal_calendar.py:24:
  src\ui\company_fiscal_calendar.py:25:    def __init__(
  src\ui\company_fiscal_calendar.py:26:        self,
  src\valuation\parameters.py:524:@dataclass(frozen=True)
  src\valuation\parameters.py:525:class ParameterMetadataAuditEvent:
> src\valuation\parameters.py:526:    """Immutable audit entry for a presentation-only description update."""
  src\valuation\parameters.py:527:
  src\valuation\parameters.py:528:    version_key: str
  src\valuation\parameters.py:529:    parameter_name: str
  src\valuation\parameters.py:554:    Construct this type to load an initial registry snapshot. For changes to an
  src\valuation\parameters.py:555:    already published snapshot use ``register_version`` or
> src\valuation\parameters.py:556:    ``update_descriptive_metadata`` so key conflicts and metadata audit cannot
  src\valuation\parameters.py:557:    be silently bypassed.
  src\valuation\parameters.py:558:    """
  src\valuation\parameters.py:559:
  src\valuation\parameters.py:606:                raise ParameterVersionConflictError(
  src\valuation\parameters.py:607:                    f"Description change for published version
{version.version_key!r} "
> src\valuation\parameters.py:608:                    "must use update_descriptive_metadata with an audit reason."
  src\valuation\parameters.py:609:                )
  src\valuation\parameters.py:610:            raise ParameterVersionConflictError(
  src\valuation\parameters.py:611:                f"Published version_key {version.version_key!r} cannot be reused for
"
  src\valuation\parameters.py:617:        )
  src\valuation\parameters.py:618:
> src\valuation\parameters.py:619:    def update_descriptive_metadata(
  src\valuation\parameters.py:620:        self,
  src\valuation\parameters.py:621:        version_key: str,
  src\valuation\parameters.py:622:        parameter_name: str,
  src\valuation\parameters.py:627:        recorded_at: datetime,
  src\valuation\parameters.py:628:    ) -> "ParameterRegistry":
> src\valuation\parameters.py:629:        """Return a new snapshot with a description-only, auditable update.
  src\valuation\parameters.py:630:
  src\valuation\parameters.py:631:        Computational definitions and version identity are preserved. The old
  src\valuation\parameters.py:632:        registry and version remain untouched; the new registry carries an
  src\valuation\parameters.py:656:            recorded_at=recorded_at,
  src\valuation\parameters.py:657:        )
> src\valuation\parameters.py:658:        updated_record = replace(previous, description=description)
> src\valuation\parameters.py:659:        updated_records = version.records[:index] + (updated_record,) +
version.records[index + 1:]
> src\valuation\parameters.py:660:        updated_version = replace(version, records=updated_records)
> src\valuation\parameters.py:661:        updated_versions = tuple(
> src\valuation\parameters.py:662:            updated_version if item.version_key == version_key else item
  src\valuation\parameters.py:663:            for item in self.versions
  src\valuation\parameters.py:664:        )
  src\valuation\parameters.py:665:        return ParameterRegistry(
> src\valuation\parameters.py:666:            versions=updated_versions,
  src\valuation\parameters.py:667:            metadata_audit=self.metadata_audit + (event,),
  src\valuation\parameters.py:668:        )
  src\valuation\parameters.py:669:


PS D:\winprojects\analyzer>
(analyzer) Stop-Transcript
**********************
Windows PowerShell transcript end
End time: 20261221175712
**********************
