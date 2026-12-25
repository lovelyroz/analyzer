from dataclasses import dataclass
from datetime import datetime, timezone
import sqlite3
import re
from typing import Callable, Iterable

from sqlalchemy import DateTime, bindparam, inspect, text
from sqlalchemy.engine import Connection, Engine

from src.core.database import Base

# Import all models before metadata-based bootstrap or table creation.
from src.models.audit import IngestionRun  # noqa: F401
from src.models.application_user import ApplicationUser  # noqa: F401
from src.models.application_session import ApplicationSession  # noqa: F401
from src.models import feed_profile as _feed_profile  # noqa: F401
from src.models.entity import Company, Industry  # noqa: F401
from src.models.fx import FXConversionRule, FXRate  # noqa: F401
from src.models.market import MarketDaily, MarketDailyCorrection  # noqa: F401
from src.models.normalized import (  # noqa: F401
    DerivedFinancialFact,
    DerivedFinancialFactInput,
    FinancialMetric,
    MappingDecision,
    MappingRule,
    NormalizedFinancialFact,
    RawFinancialFact,
)
from src.models.normalized_provenance import NormalizedFinancialFactInput  # noqa: F401
from src.models.forecast import (
    ForecastInputRefModel,
    ForecastVersion,
    LegacyForecastBase,
)  # noqa: F401
from src.models.period import FinancialPeriod  # noqa: F401
from src.models.report import Report, ReportVersion  # noqa: F401
from src.models.share_action import CorporateAction, ShareCountHistory  # noqa: F401
from src.models.canonical_share import (  # noqa: F401
    CanonicalShareObservation, CompanySoftwareLifecycle,
)
from src.models import canonical as _canonical  # noqa: F401
from src.models import template_catalog as _template_catalog  # noqa: F401


@dataclass(frozen=True)
class Migration:
    version: int
    name: str
    apply: Callable[[Engine], None] | None = None
    apply_connection: Callable[[Connection], None] | None = None
    sqlite_foreign_keys_off: bool = False


MIGRATION_TABLE = "schema_migrations"


def _utc_now_naive() -> datetime:
    """Return naive UTC for the existing migration timestamp column."""
    return datetime.now(timezone.utc).replace(tzinfo=None)


_INSERT_MIGRATION = text(
    "INSERT INTO schema_migrations(version, name, applied_at) "
    "VALUES (:version, :name, :applied_at)"
).bindparams(bindparam("applied_at", type_=DateTime()))


def _ensure_migration_table(engine: Engine) -> None:
    with engine.begin() as connection:
        connection.execute(text(
            "CREATE TABLE IF NOT EXISTS schema_migrations ("
            "version INTEGER PRIMARY KEY, "
            "name VARCHAR(200) NOT NULL, "
            "applied_at DATETIME NOT NULL)"
        ))


def _baseline_exists(engine: Engine) -> bool:
    tables = set(inspect(engine).get_table_names())
    return bool(tables - {MIGRATION_TABLE})


def _apply_baseline(engine: Engine) -> None:
    # Keep the v1 bootstrap frozen: canonical tables belong to migration 9.
    canonical_tables = {
        "canonical_approvals", "canonical_identity_bindings", "canonical_reports",
        "canonical_company_fiscal_calendars",
        "canonical_ingestion_audits",
        "canonical_report_versions", "canonical_financial_periods",
        "canonical_dimension_sets", "canonical_dimension_members",
        "canonical_financial_facts", "canonical_fact_provenance",
        "canonical_share_observations",
        "company_software_lifecycle",
        "canonical_report_types", "company_table_template", "company_table_template_version",
        "template_worksheet", "template_layout_node", "template_node_range",
        "template_header_binding", "template_header_cell", "template_column_slot",
        "template_extraction_span",
        "industry_catalog_seed_history",
        "feed_profiles", "feed_profile_versions",
        "feed_profile_market_config", "feed_profile_fx_config",
        "market_daily_corrections", "application_users", "application_sessions",
    }
    Base.metadata.create_all(
        bind=engine,
        tables=[table for table in Base.metadata.sorted_tables if table.name not in canonical_tables],
    )


def _add_column_if_missing(engine: Engine, table_name: str, column_name: str, definition: str) -> None:
    tables = set(inspect(engine).get_table_names())
    if table_name not in tables:
        return
    columns = {column["name"] for column in inspect(engine).get_columns(table_name)}
    if column_name not in columns:
        with engine.begin() as connection:
            connection.execute(text(f"ALTER TABLE {table_name} ADD COLUMN {column_name} {definition}"))


def _apply_mapping_and_derived_schema(engine: Engine) -> None:
    _add_column_if_missing(engine, "financial_metrics", "statement_type", "VARCHAR(30)")
    _add_column_if_missing(engine, "financial_metrics", "parent_metric_id", "INTEGER")
    _add_column_if_missing(engine, "financial_metrics", "sign_convention", "VARCHAR(20) NOT NULL DEFAULT 'NATURAL'")
    _add_column_if_missing(engine, "financial_metrics", "is_derived", "BOOLEAN NOT NULL DEFAULT 0")
    _add_column_if_missing(engine, "normalized_financial_facts", "raw_fact_id", "INTEGER")
    _add_column_if_missing(engine, "normalized_financial_facts", "mapping_decision_id", "INTEGER")

    Base.metadata.create_all(bind=engine, tables=[
        Base.metadata.tables["mapping_rules"],
        Base.metadata.tables["mapping_decisions"],
        Base.metadata.tables["derived_financial_facts"],
        Base.metadata.tables["derived_financial_fact_inputs"],
    ])


def _apply_normalized_provenance_schema(engine: Engine) -> None:
    Base.metadata.create_all(bind=engine, tables=[
        Base.metadata.tables["normalized_financial_fact_inputs"],
    ])


def _apply_report_current_version_index(engine: Engine) -> None:
    with engine.connect() as connection:
        duplicate_count = connection.execute(text(
            "SELECT COUNT(*) FROM ("
            "SELECT report_id FROM report_versions "
            "WHERE is_current_version = 1 "
            "GROUP BY report_id HAVING COUNT(*) > 1"
            ")"
        )).scalar_one()
    if duplicate_count:
        raise RuntimeError(
            "Cannot enforce one current ReportVersion per report: "
            "existing data contains multiple current versions. Resolve the data explicitly before migration 4."
        )

    with engine.begin() as connection:
        connection.execute(text(
            "CREATE UNIQUE INDEX IF NOT EXISTS uq_report_current_version "
            "ON report_versions(report_id) WHERE is_current_version = 1"
        ))


def _apply_market_daily_jalali_components(engine: Engine) -> None:
    """CHANGE-005: additive Jalali components for cross-year same-month analysis.

    Safe on legacy DBs that do not yet have market_daily (no-op).
    """
    _add_column_if_missing(engine, "market_daily", "jalali_year", "INTEGER")
    _add_column_if_missing(engine, "market_daily", "jalali_month", "INTEGER")
    _add_column_if_missing(engine, "market_daily", "jalali_day", "INTEGER")


def _apply_fx_rates_jalali_components(engine: Engine) -> None:
    """CHANGE-006: same Jalali date policy as market_daily for fx_rates.

    Additive jalali_year/month/day. rate_date remains for Gregorian-oriented rows;
    Jalali-sourced FX leaves rate_date NULL (no calendar conversion).
    """
    _add_column_if_missing(engine, "fx_rates", "jalali_year", "INTEGER")
    _add_column_if_missing(engine, "fx_rates", "jalali_month", "INTEGER")
    _add_column_if_missing(engine, "fx_rates", "jalali_day", "INTEGER")


def _apply_forecast_version_repository(engine: Engine) -> None:
    """CHANGE-007: Stage 5 append-only forecast version store (spec sections 24/28/29)."""
    LegacyForecastBase.metadata.create_all(bind=engine, tables=[
        LegacyForecastBase.metadata.tables["forecast_versions"],
        LegacyForecastBase.metadata.tables["forecast_input_refs"],
    ])


def _apply_remove_forecast_output_persistence(engine: Engine) -> None:
    """CHANGE-008: remove output storage while preserving input-side schema."""
    with engine.begin() as connection:
        connection.execute(text("DROP TABLE IF EXISTS forecast_input_refs"))
        connection.execute(text("DROP TABLE IF EXISTS forecast_versions"))


_FORECAST_OUTPUT_TABLES = frozenset({
    "forecast_input_refs",
    "forecast_versions",
})


def _quote_sqlite_identifier(identifier: str) -> str:
    return '"' + identifier.replace('"', '""') + '"'


def _sqlite_statement_table_accesses(connection, statement: str) -> tuple[set[str], set[str]]:
    """Return tables read and written while SQLite compiles a statement."""
    dbapi_connection = connection.connection.driver_connection
    tables_read: set[str] = set()
    tables_written: set[str] = set()

    def _authorize(action, arg1, _arg2, _database, _source):
        if not arg1:
            return sqlite3.SQLITE_OK
        if action == sqlite3.SQLITE_READ:
            tables_read.add(arg1)
        elif action in {
            sqlite3.SQLITE_INSERT,
            sqlite3.SQLITE_UPDATE,
            sqlite3.SQLITE_DELETE,
        }:
            tables_written.add(arg1)
        return sqlite3.SQLITE_OK

    dbapi_connection.set_authorizer(_authorize)
    try:
        cursor = dbapi_connection.cursor()
        try:
            cursor.execute("EXPLAIN " + statement).fetchall()
        finally:
            cursor.close()
    finally:
        dbapi_connection.set_authorizer(None)
    return tables_read, tables_written


def _sqlite_view_and_trigger_dependencies(connection) -> None:
    """Fail closed when a view or trigger depends on a Forecast output table."""
    inspector = inspect(connection)
    for view_name in inspector.get_view_names():
        definition = inspector.get_view_definition(view_name)
        if definition is None:
            raise RuntimeError(
                "FORECAST_OUTPUT_DROP_UNKNOWN_VIEW: "
                f"could not inspect view {view_name!r}; no Forecast table was dropped."
            )
        try:
            reads, _writes = _sqlite_statement_table_accesses(
                connection,
                f"SELECT * FROM {_quote_sqlite_identifier(view_name)}",
            )
        except Exception as exc:
            raise RuntimeError(
                "FORECAST_OUTPUT_DROP_VIEW_INSPECTION_FAILED: "
                f"could not resolve view {view_name!r}; no Forecast table was dropped."
            ) from exc
        dependency = reads & _FORECAST_OUTPUT_TABLES
        if dependency:
            raise RuntimeError(
                "FORECAST_OUTPUT_DROP_EXTERNAL_VIEW: "
                f"view {view_name!r} depends on {sorted(dependency)!r}; "
                "no Forecast table was dropped."
            )

    triggers = connection.exec_driver_sql(
        "SELECT name, tbl_name FROM sqlite_master "
        "WHERE type = 'trigger' AND name NOT LIKE 'sqlite_%'"
    ).mappings().all()
    tables = set(inspector.get_table_names())
    for trigger in triggers:
        trigger_name = trigger["name"]
        trigger_table = trigger["tbl_name"]
        if trigger_table in _FORECAST_OUTPUT_TABLES:
            raise RuntimeError(
                "FORECAST_OUTPUT_DROP_EXTERNAL_TRIGGER: "
                f"trigger {trigger_name!r} is attached to a Forecast output table; "
                "no Forecast table was dropped."
            )
        if trigger_table not in tables:
            raise RuntimeError(
                "FORECAST_OUTPUT_DROP_UNKNOWN_TRIGGER: "
                f"trigger {trigger_name!r} has unknown table {trigger_table!r}; "
                "no Forecast table was dropped."
            )
        table_columns = inspector.get_columns(trigger_table)
        writable_columns = [
            column["name"] for column in table_columns
            if column.get("computed") is None and column.get("identity") is None
        ]
        quoted_table = _quote_sqlite_identifier(trigger_table)
        if writable_columns:
            assignments = ", ".join(
                f"{_quote_sqlite_identifier(column)} = "
                f"{_quote_sqlite_identifier(column)}"
                for column in writable_columns
            )
            statements = (
                f"UPDATE {quoted_table} SET {assignments} WHERE 0",
                f"INSERT INTO {quoted_table} DEFAULT VALUES",
                f"DELETE FROM {quoted_table} WHERE 0",
            )
        else:
            statements = (
                f"UPDATE {quoted_table} SET rowid = rowid WHERE 0",
                f"INSERT INTO {quoted_table} DEFAULT VALUES",
                f"DELETE FROM {quoted_table} WHERE 0",
            )
        try:
            accesses = [
                _sqlite_statement_table_accesses(connection, statement)
                for statement in statements
            ]
            reads = set().union(*(item[0] for item in accesses))
            writes = set().union(*(item[1] for item in accesses))
        except Exception as exc:
            raise RuntimeError(
                "FORECAST_OUTPUT_DROP_TRIGGER_INSPECTION_FAILED: "
                f"could not resolve trigger {trigger_name!r}; "
                "no Forecast table was dropped."
            ) from exc
        dependency = (reads | writes) & _FORECAST_OUTPUT_TABLES
        if dependency:
            raise RuntimeError(
                "FORECAST_OUTPUT_DROP_EXTERNAL_TRIGGER: "
                f"trigger {trigger_name!r} depends on {sorted(dependency)!r}; "
                "no Forecast table was dropped."
            )


def _apply_remove_forecast_output_persistence_final(engine: Engine) -> None:
    """CHANGE-018/019: remove only retired Forecast output tables safely."""
    if engine.dialect.name != "sqlite":
        tables = set(inspect(engine).get_table_names())
        if tables & _FORECAST_OUTPUT_TABLES:
            raise RuntimeError(
                "FORECAST_OUTPUT_DROP_UNVERIFIED_DIALECT: refusing to remove "
                "Forecast tables because FK/view/trigger dependencies cannot "
                "be verified safely for this dialect."
            )
        return

    with engine.connect() as connection:
        # Take a write reservation before dependency inspection. The checks and
        # both DDL statements then share one transaction; any failure rolls back.
        connection.exec_driver_sql("BEGIN IMMEDIATE")
        try:
            tables = set(inspect(connection).get_table_names())
            present = tables & _FORECAST_OUTPUT_TABLES
            if not present:
                connection.commit()
                return

            inspector = inspect(connection)
            try:
                for table_name in sorted(tables):
                    for foreign_key in inspector.get_foreign_keys(table_name):
                        referred_table = foreign_key.get("referred_table")
                        if not referred_table:
                            raise RuntimeError(
                                "FORECAST_OUTPUT_DROP_UNKNOWN_FOREIGN_KEY: "
                                f"could not identify a referenced table from {table_name!r}."
                            )
                        if (
                            table_name not in _FORECAST_OUTPUT_TABLES
                            and referred_table in _FORECAST_OUTPUT_TABLES
                        ):
                            raise RuntimeError(
                                "FORECAST_OUTPUT_DROP_EXTERNAL_FOREIGN_KEY: "
                                f"table {table_name!r} references {referred_table!r}; "
                                "no Forecast table was dropped."
                            )
                _sqlite_view_and_trigger_dependencies(connection)
            except RuntimeError:
                raise
            except Exception as exc:
                raise RuntimeError(
                    "FORECAST_OUTPUT_DROP_DEPENDENCY_INSPECTION_FAILED: "
                    "could not verify all FK/view/trigger dependencies; "
                    "no Forecast table was dropped."
                ) from exc

            # Child first: forecast_input_refs references forecast_versions.
            connection.exec_driver_sql(
                'DROP TABLE IF EXISTS "forecast_input_refs"'
            )
            connection.exec_driver_sql(
                'DROP TABLE IF EXISTS "forecast_versions"'
            )
            connection.commit()
        except Exception:
            connection.rollback()
            raise


def _apply_canonical_jalali_excel_schema(engine: Engine) -> None:
    """CHANGE-009: additive canonical write store; never reinterpret legacy dates.

    Historical installations used version 9 for a different, unrecovered
    migration. The runner checks that history before invoking this migration.
    """
    if "companies" in set(inspect(engine).get_table_names()):
        with engine.connect() as connection:
            duplicate_tickers = connection.execute(text(
                "SELECT COUNT(*) FROM (SELECT ticker FROM companies GROUP BY ticker HAVING COUNT(*) > 1)"
            )).scalar_one()
            duplicate_symbols = connection.execute(text(
                "SELECT COUNT(*) FROM (SELECT codal_symbol FROM companies WHERE codal_symbol IS NOT NULL GROUP BY codal_symbol HAVING COUNT(*) > 1)"
            )).scalar_one()
        if duplicate_tickers or duplicate_symbols:
            raise RuntimeError(
                "Cannot enforce unique company symbols: duplicate legacy values require explicit resolution."
            )
        with engine.begin() as connection:
            connection.execute(text(
                "CREATE UNIQUE INDEX IF NOT EXISTS uq_company_ticker ON companies(ticker)"
            ))
            connection.execute(text(
                "CREATE UNIQUE INDEX IF NOT EXISTS uq_company_codal_symbol "
                "ON companies(codal_symbol) WHERE codal_symbol IS NOT NULL"
            ))
    with engine.begin() as connection:
        connection.execute(text(
            "CREATE TABLE IF NOT EXISTS canonical_approvals ("
            "approval_id INTEGER PRIMARY KEY, approval_ref VARCHAR(200) NOT NULL UNIQUE, "
            "approval_kind VARCHAR(40) NOT NULL, external_identity VARCHAR(200) NOT NULL, "
            "is_active BOOLEAN NOT NULL DEFAULT 1, "
            "CONSTRAINT uq_canonical_approval_identity UNIQUE(approval_kind, external_identity, approval_ref))"
        ))
    tables = [
        "canonical_identity_bindings", "canonical_reports", "canonical_report_versions",
        "canonical_company_fiscal_calendars",
        "canonical_ingestion_audits",
        "canonical_financial_periods", "canonical_dimension_sets",
        "canonical_dimension_members", "canonical_financial_facts",
        "canonical_fact_provenance",
    ]
    Base.metadata.create_all(bind=engine, tables=[Base.metadata.tables[name] for name in tables])


def _sqlite_rebuild_rate_type_check(connection, table_name: str) -> None:
    """Rebuild one FX table without discarding rows or caller-created objects."""
    row = connection.execute(text(
        "SELECT sql FROM sqlite_master WHERE type='table' AND name=:name"
    ), {"name": table_name}).first()
    if row is None or not row[0] or "EXCHANGE_CENTER" in row[0]:
        return
    if table_name not in {"fx_rates", "fx_conversion_rules"}:
        raise RuntimeError("Migration 10 encountered an unsupported FX table.")
    references = connection.execute(text(
        "SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%' AND name != :name"
    ), {"name": table_name}).scalars().all()
    for ref_table in references:
        escaped = ref_table.replace('"', '""')
        if any(str(item[2]).lower() == table_name.lower()
               for item in connection.exec_driver_sql(f'PRAGMA foreign_key_list("{escaped}")').all()):
            raise RuntimeError(f"Migration 10 cannot rebuild {table_name}: another table references it.")

    temp_name = f"{table_name}__migration10"
    occupied = connection.execute(text(
        "SELECT 1 FROM sqlite_master WHERE name=:name LIMIT 1"
    ), {"name": temp_name}).first()
    if occupied:
        raise RuntimeError(f"Migration 10 stopped because reserved temporary name {temp_name} already exists.")
    schema_objects = connection.execute(text(
        "SELECT sql FROM sqlite_master WHERE tbl_name=:name "
        "AND type IN ('index','trigger') AND sql IS NOT NULL ORDER BY type, name"
    ), {"name": table_name}).scalars().all()
    ddl = re.sub(
        rf"^CREATE TABLE\s+{re.escape(table_name)}\b",
        f'CREATE TABLE "{temp_name}"', row[0], count=1, flags=re.IGNORECASE,
    )
    if ddl == row[0]:
        raise RuntimeError(f"Migration 10 cannot identify the CREATE TABLE statement for {table_name}.")
    ddl = re.sub(
        r"(rate_type\s+IN\s*\()([^)]*)(\))",
        lambda match: match.group(1) + match.group(2) + ",'EXCHANGE_CENTER'" + match.group(3),
        ddl, count=1, flags=re.IGNORECASE,
    )
    if "EXCHANGE_CENTER" not in ddl:
        raise RuntimeError(f"Migration 10 could not locate the rate_type constraint on {table_name}.")
    connection.exec_driver_sql(ddl)
    columns = [item[1] for item in connection.exec_driver_sql(f'PRAGMA table_info("{table_name}")').all()]
    names = ", ".join(f'"{name}"' for name in columns)
    connection.exec_driver_sql(f'INSERT INTO "{temp_name}" ({names}) SELECT {names} FROM "{table_name}"')
    connection.exec_driver_sql(f'DROP TABLE "{table_name}"')
    connection.exec_driver_sql(f'ALTER TABLE "{temp_name}" RENAME TO "{table_name}"')
    for sql in schema_objects:
        connection.exec_driver_sql(sql)


def _apply_market_fx_approval_scope_schema(engine: Engine) -> None:
    """CHANGE-010: EXCHANGE_CENTER, Jalali natural keys, and approval scopes."""
    if engine.dialect.name != "sqlite":
        raise RuntimeError("Migration 10 currently supports the repository's SQLite schema only.")
    tables = set(inspect(engine).get_table_names())
    required = {"market_daily", "fx_rates", "fx_conversion_rules", "canonical_approvals", "canonical_fact_provenance"}
    if not required.issubset(tables):
        raise RuntimeError("Migration 10 requires the completed v9 canonical/Market/FX schema.")

    with engine.begin() as connection:
        duplicate_market = connection.execute(text(
            "SELECT COUNT(*) FROM (SELECT company_id, jalali_year, jalali_month, jalali_day "
            "FROM market_daily WHERE jalali_year IS NOT NULL AND jalali_month IS NOT NULL AND jalali_day IS NOT NULL "
            "GROUP BY company_id, jalali_year, jalali_month, jalali_day HAVING COUNT(*) > 1)"
        )).scalar_one()
        duplicate_fx = connection.execute(text(
            "SELECT COUNT(*) FROM (SELECT jalali_year, jalali_month, jalali_day, currency_from, currency_to, rate_type "
            "FROM fx_rates WHERE jalali_year IS NOT NULL AND jalali_month IS NOT NULL AND jalali_day IS NOT NULL "
            "GROUP BY jalali_year, jalali_month, jalali_day, currency_from, currency_to, rate_type HAVING COUNT(*) > 1)"
        )).scalar_one()
        if duplicate_market or duplicate_fx:
            raise RuntimeError("Cannot enforce Jalali uniqueness: duplicate MarketDaily or FX natural keys exist.")
        for table_name in ("market_daily", "fx_rates"):
            partial = connection.execute(text(
                f'SELECT COUNT(*) FROM "{table_name}" WHERE '
                "(jalali_year IS NOT NULL OR jalali_month IS NOT NULL OR jalali_day IS NOT NULL) AND "
                "(jalali_year IS NULL OR jalali_month IS NULL OR jalali_day IS NULL)"
            )).scalar_one()
            if partial:
                raise RuntimeError(f"Cannot enforce Jalali identity completeness: partial date exists in {table_name}.")

        _sqlite_rebuild_rate_type_check(connection, "fx_rates")
        _sqlite_rebuild_rate_type_check(connection, "fx_conversion_rules")
        approval_columns = {item["name"] for item in inspect(connection).get_columns("canonical_approvals")}
        if "scope_json" not in approval_columns:
            connection.exec_driver_sql("ALTER TABLE canonical_approvals ADD COLUMN scope_json TEXT NOT NULL DEFAULT '{}'")
        provenance_columns = {item["name"] for item in inspect(connection).get_columns("canonical_fact_provenance")}
        if "source_token" not in provenance_columns:
            connection.exec_driver_sql("ALTER TABLE canonical_fact_provenance ADD COLUMN source_token TEXT NULL")

        connection.exec_driver_sql(
            "CREATE UNIQUE INDEX IF NOT EXISTS uq_market_daily_jalali_identity "
            "ON market_daily(company_id, jalali_year, jalali_month, jalali_day) "
            "WHERE jalali_year IS NOT NULL AND jalali_month IS NOT NULL AND jalali_day IS NOT NULL"
        )
        connection.exec_driver_sql(
            "CREATE UNIQUE INDEX IF NOT EXISTS uq_fx_jalali_identity "
            "ON fx_rates(jalali_year, jalali_month, jalali_day, currency_from, currency_to, rate_type) "
            "WHERE jalali_year IS NOT NULL AND jalali_month IS NOT NULL AND jalali_day IS NOT NULL"
        )
        for table_name, prefix in (("market_daily", "market"), ("fx_rates", "fx")):
            for operation in ("INSERT", "UPDATE"):
                trigger = f"trg_{prefix}_jalali_identity_{operation.lower()}_complete"
                connection.exec_driver_sql(
                    f'CREATE TRIGGER IF NOT EXISTS "{trigger}" BEFORE {operation} ON "{table_name}" '
                    "WHEN (NEW.jalali_year IS NULL AND (NEW.jalali_month IS NOT NULL OR NEW.jalali_day IS NOT NULL)) "
                    "OR (NEW.jalali_month IS NULL AND (NEW.jalali_year IS NOT NULL OR NEW.jalali_day IS NOT NULL)) "
                    "OR (NEW.jalali_day IS NULL AND (NEW.jalali_year IS NOT NULL OR NEW.jalali_month IS NOT NULL)) "
                    "BEGIN SELECT RAISE(ABORT, 'JALALI_IDENTITY_INCOMPLETE'); END"
                )


def _apply_canonical_share_history(engine: Engine) -> None:
    """CHANGE-011: manual append-only total-share history and use-start date."""
    Base.metadata.create_all(bind=engine, tables=[
        Base.metadata.tables["canonical_share_observations"],
        Base.metadata.tables["company_software_lifecycle"],
    ])
    with engine.begin() as connection:
        connection.exec_driver_sql(
            "CREATE TRIGGER IF NOT EXISTS trg_company_use_start_immutable "
            "BEFORE UPDATE ON company_software_lifecycle "
            "WHEN EXISTS (SELECT 1 FROM canonical_share_observations "
            "WHERE company_id = OLD.company_id) "
            "BEGIN SELECT RAISE(ABORT, 'COMPANY_SOFTWARE_USE_START_LOCKED'); END"
        )
        connection.exec_driver_sql(
            "CREATE TRIGGER IF NOT EXISTS trg_company_use_start_no_delete "
            "BEFORE DELETE ON company_software_lifecycle "
            "WHEN EXISTS (SELECT 1 FROM canonical_share_observations "
            "WHERE company_id = OLD.company_id) "
            "BEGIN SELECT RAISE(ABORT, 'COMPANY_SOFTWARE_USE_START_LOCKED'); END"
        )
        for operation in ("UPDATE", "DELETE"):
            connection.exec_driver_sql(
                f"CREATE TRIGGER IF NOT EXISTS trg_share_observations_no_{operation.lower()} "
                f"BEFORE {operation} ON canonical_share_observations "
                "BEGIN SELECT RAISE(ABORT, 'SHARE_OBSERVATIONS_APPEND_ONLY'); END"
            )
        connection.exec_driver_sql(
            "CREATE TRIGGER IF NOT EXISTS trg_share_observation_insert_guard "
            "BEFORE INSERT ON canonical_share_observations "
            "WHEN NOT EXISTS (SELECT 1 FROM company_software_lifecycle AS lifecycle "
            "WHERE lifecycle.company_id = NEW.company_id "
            "AND (NEW.effective_jalali_year > lifecycle.software_use_start_jalali_year OR "
            "(NEW.effective_jalali_year = lifecycle.software_use_start_jalali_year AND "
            "NEW.effective_jalali_month > lifecycle.software_use_start_jalali_month) OR "
            "(NEW.effective_jalali_year = lifecycle.software_use_start_jalali_year AND "
            "NEW.effective_jalali_month = lifecycle.software_use_start_jalali_month AND "
            "NEW.effective_jalali_day >= lifecycle.software_use_start_jalali_day))) "
            "BEGIN SELECT RAISE(ABORT, 'SHARE_EFFECTIVE_DATE_BEFORE_SOFTWARE_USE'); END"
        )
        connection.exec_driver_sql(
            "CREATE TRIGGER IF NOT EXISTS trg_share_observation_supersedes_guard "
            "BEFORE INSERT ON canonical_share_observations "
            "WHEN NEW.supersedes_observation_id IS NOT NULL AND ("
            "NOT EXISTS (SELECT 1 FROM canonical_share_observations AS previous "
            "WHERE previous.share_observation_id = NEW.supersedes_observation_id "
            "AND previous.company_id = NEW.company_id "
            "AND previous.effective_jalali_year = NEW.effective_jalali_year "
            "AND previous.effective_jalali_month = NEW.effective_jalali_month "
            "AND previous.effective_jalali_day = NEW.effective_jalali_day) OR "
            "EXISTS (SELECT 1 FROM canonical_share_observations AS successor "
            "WHERE successor.supersedes_observation_id = NEW.supersedes_observation_id)) "
            "BEGIN SELECT RAISE(ABORT, 'SHARE_SUPERSESSION_IDENTITY_MISMATCH'); END"
        )


def _apply_company_report_template_catalog(engine: Engine) -> None:
    """Add the normalized, BANK-only Excel template catalog atomically."""
    if engine.dialect.name != "sqlite":
        raise RuntimeError("Template catalog migration currently supports SQLite only.")
    from src.models.template_catalog import (
        CanonicalReportType, CompanyTableTemplate, CompanyTableTemplateVersion,
        TemplateWorksheet, TemplateLayoutNode, TemplateNodeRange,
        TemplateHeaderBinding, TemplateHeaderCell, TemplateColumnSlot, TemplateExtractionSpan,
    )
    tables = [CanonicalReportType.__table__, CompanyTableTemplate.__table__,
              CompanyTableTemplateVersion.__table__, TemplateWorksheet.__table__,
              TemplateLayoutNode.__table__, TemplateNodeRange.__table__,
              TemplateHeaderBinding.__table__, TemplateHeaderCell.__table__,
              TemplateColumnSlot.__table__, TemplateExtractionSpan.__table__]
    with engine.begin() as connection:
        # sqlite3's legacy transaction mode does not implicitly BEGIN for DDL.
        # Start the physical transaction before the first schema statement.
        connection.exec_driver_sql("BEGIN IMMEDIATE")
        existing = {row[0] for row in connection.exec_driver_sql(
            "SELECT name FROM sqlite_master WHERE type='table'").all()}
        if "canonical_reports" in existing:
            invalid = connection.exec_driver_sql(
                "SELECT DISTINCT report_type_id FROM canonical_reports "
                "WHERE report_type_id NOT IN ('MONTHLY_ACTIVITY','PERIODIC_FINANCIAL') LIMIT 1"
            ).first()
            if invalid:
                raise RuntimeError("TEMPLATE_CATALOG_PREFLIGHT_UNSUPPORTED_REPORT_TYPE")
        Base.metadata.create_all(bind=connection, tables=tables)
        connection.exec_driver_sql(
            "INSERT OR IGNORE INTO canonical_report_types(report_type_id,display_name) VALUES "
            "('MONTHLY_ACTIVITY','Monthly activity'),('PERIODIC_FINANCIAL','Periodic financial')"
        )
        columns = {row[1] for row in connection.exec_driver_sql(
            "PRAGMA table_info(canonical_report_versions)").all()}
        if "template_version_id" not in columns:
            connection.exec_driver_sql(
                "ALTER TABLE canonical_report_versions ADD COLUMN template_version_id INTEGER "
                "REFERENCES company_table_template_version(template_version_id) ON DELETE RESTRICT"
            )
        for operation in ("INSERT", "UPDATE"):
            connection.exec_driver_sql(
                f"CREATE TRIGGER IF NOT EXISTS trg_canonical_report_type_{operation.lower()} "
                f"BEFORE {operation} ON canonical_reports WHEN NOT EXISTS "
                "(SELECT 1 FROM canonical_report_types WHERE report_type_id=NEW.report_type_id) "
                "BEGIN SELECT RAISE(ABORT, 'CANONICAL_REPORT_TYPE_UNSUPPORTED'); END"
            )
        connection.exec_driver_sql(
            "CREATE TRIGGER IF NOT EXISTS trg_template_identity_immutable "
            "BEFORE UPDATE ON company_table_template BEGIN SELECT RAISE(ABORT,'TEMPLATE_IDENTITY_IMMUTABLE'); END"
        )
        connection.exec_driver_sql(
            "CREATE TRIGGER IF NOT EXISTS trg_template_identity_delete_guard "
            "BEFORE DELETE ON company_table_template BEGIN SELECT RAISE(ABORT,'TEMPLATE_IDENTITY_IMMUTABLE'); END"
        )
        connection.exec_driver_sql(
            "CREATE TRIGGER IF NOT EXISTS trg_canonical_report_type_delete_guard "
            "BEFORE DELETE ON canonical_report_types BEGIN SELECT RAISE(ABORT,'CANONICAL_REPORT_TYPE_IMMUTABLE'); END"
        )
        connection.exec_driver_sql(
            "CREATE TRIGGER IF NOT EXISTS trg_canonical_report_type_update_guard "
            "BEFORE UPDATE ON canonical_report_types BEGIN SELECT RAISE(ABORT,'CANONICAL_REPORT_TYPE_IMMUTABLE'); END"
        )
        connection.exec_driver_sql(
            "CREATE TRIGGER IF NOT EXISTS trg_template_version_delete_guard "
            "BEFORE DELETE ON company_table_template_version BEGIN SELECT RAISE(ABORT,'TEMPLATE_VERSION_IMMUTABLE'); END"
        )
        connection.exec_driver_sql(
            "CREATE TRIGGER IF NOT EXISTS trg_template_version_immutable "
            "BEFORE UPDATE ON company_table_template_version WHEN "
            "OLD.template_id!=NEW.template_id OR OLD.version_number!=NEW.version_number OR "
            "OLD.version_label!=NEW.version_label OR OLD.source_workbook_sha256!=NEW.source_workbook_sha256 OR "
            "OLD.template_sha256!=NEW.template_sha256 OR OLD.template_schema_version!=NEW.template_schema_version OR "
            "OLD.created_at!=NEW.created_at OR OLD.created_by!=NEW.created_by OR "
            "OLD.supersedes_version_id IS NOT NEW.supersedes_version_id OR "
            "(OLD.status IN ('APPROVED','RETIRED') AND (OLD.approved_at IS NOT NEW.approved_at OR OLD.approved_by IS NOT NEW.approved_by OR OLD.approval_ref IS NOT NEW.approval_ref)) OR "
            "(OLD.status='RETIRED' AND (OLD.retired_at IS NOT NEW.retired_at OR OLD.retired_by IS NOT NEW.retired_by)) "
            "BEGIN SELECT RAISE(ABORT,'TEMPLATE_VERSION_IMMUTABLE'); END"
        )
        connection.exec_driver_sql(
            "CREATE TRIGGER IF NOT EXISTS trg_template_version_lifecycle_transition "
            "BEFORE UPDATE ON company_table_template_version WHEN NOT "
            "((OLD.status='DRAFT' AND NEW.status IN ('APPROVED','RETIRED')) OR "
            "(OLD.status='APPROVED' AND NEW.status='RETIRED')) "
            "BEGIN SELECT RAISE(ABORT,'TEMPLATE_LIFECYCLE_TRANSITION_INVALID'); END"
        )
        connection.exec_driver_sql(
            "CREATE TRIGGER IF NOT EXISTS trg_template_version_approval_guard "
            "BEFORE UPDATE ON company_table_template_version WHEN OLD.status='DRAFT' AND NEW.status='APPROVED' AND NOT EXISTS ("
            "SELECT 1 FROM canonical_approvals a JOIN company_table_template t ON t.template_id=NEW.template_id "
            "JOIN companies c ON c.company_id=t.company_id "
            "JOIN canonical_identity_bindings b ON b.internal_id=c.company_id AND b.identity_kind='company' AND b.is_active=1 "
            "WHERE a.approval_ref=NEW.approval_ref "
            "AND a.approval_kind='template' AND a.is_active=1 "
            "AND a.external_identity=(NEW.template_id || ':' || NEW.version_label || ':' || NEW.template_sha256) "
            "AND json_extract(a.scope_json,'$.company_id')=b.external_identity "
            "AND json_extract(a.scope_json,'$.report_type_id')=t.report_type_id "
            "AND json_extract(a.scope_json,'$.template_id')=NEW.template_id "
            "AND json_extract(a.scope_json,'$.template_version')=NEW.version_label "
            "AND lower(json_extract(a.scope_json,'$.template_sha256'))=lower(NEW.template_sha256)) "
            "BEGIN SELECT RAISE(ABORT,'TEMPLATE_APPROVAL_INVALID'); END"
        )
        connection.exec_driver_sql(
            "CREATE TRIGGER IF NOT EXISTS trg_template_supersedes_insert_guard "
            "BEFORE INSERT ON company_table_template_version WHEN "
            "(NOT EXISTS (SELECT 1 FROM company_table_template_version p WHERE p.template_id=NEW.template_id) AND "
            "(NEW.version_number!=1 OR NEW.supersedes_version_id IS NOT NULL)) OR "
            "(EXISTS (SELECT 1 FROM company_table_template_version p WHERE p.template_id=NEW.template_id) AND "
            "(NEW.supersedes_version_id IS NULL OR NEW.version_number != (SELECT max(p.version_number)+1 FROM company_table_template_version p WHERE p.template_id=NEW.template_id))) OR "
            "(NEW.supersedes_version_id IS NOT NULL AND NOT EXISTS "
            "(SELECT 1 FROM company_table_template_version p WHERE p.template_version_id=NEW.supersedes_version_id "
            "AND p.template_id=NEW.template_id AND p.status!='DRAFT' AND p.version_number<NEW.version_number)) "
            "BEGIN SELECT RAISE(ABORT,'TEMPLATE_SUPERSESSION_INVALID'); END"
        )
        for operation in ("INSERT", "UPDATE"):
            connection.exec_driver_sql(
                f"CREATE TRIGGER IF NOT EXISTS trg_template_node_parent_{operation.lower()} "
                f"BEFORE {operation} ON template_layout_node WHEN NEW.parent_node_id IS NOT NULL AND NOT EXISTS ("
                "SELECT 1 FROM template_layout_node p WHERE p.node_id=NEW.parent_node_id "
                "AND p.worksheet_id=NEW.worksheet_id AND p.template_version_id=NEW.template_version_id "
                "AND p.node_kind='TABLE' AND NEW.node_kind='SUBTABLE' "
                "AND NEW.min_row>=p.min_row AND NEW.max_row<=p.max_row "
                "AND NEW.min_column>=p.min_column AND NEW.max_column<=p.max_column) "
                "BEGIN SELECT RAISE(ABORT,'TEMPLATE_NODE_PARENT_INVALID'); END"
            )
        for operation in ("INSERT", "UPDATE"):
            connection.exec_driver_sql(
                f"CREATE TRIGGER IF NOT EXISTS trg_template_header_binding_{operation.lower()} "
                f"BEFORE {operation} ON template_header_binding WHEN NEW.binding_mode='INHERIT' AND (NOT EXISTS ("
                "SELECT 1 FROM template_layout_node n JOIN template_layout_node p "
                "ON p.node_id=n.parent_node_id WHERE n.node_id=NEW.node_id "
                "AND n.node_kind='SUBTABLE' AND p.node_kind='TABLE' "
                "AND NEW.source_node_id=p.node_id) OR "
                "EXISTS (SELECT 1 FROM template_node_range r WHERE r.node_id=NEW.node_id AND r.range_role='HEADER') OR "
                "EXISTS (SELECT 1 FROM template_column_slot c WHERE c.node_id=NEW.node_id)) "
                "BEGIN SELECT RAISE(ABORT,'TEMPLATE_HEADER_INHERITANCE_INVALID'); END"
            )
        for table, condition in (
            ("template_node_range", "NEW.range_role='HEADER'"),
            ("template_column_slot", "1=1"),
        ):
            for operation in ("INSERT", "UPDATE"):
                connection.exec_driver_sql(
                    f"CREATE TRIGGER IF NOT EXISTS trg_{table}_no_local_inherited_{operation.lower()} "
                    f"BEFORE {operation} ON {table} WHEN {condition} AND EXISTS ("
                    "SELECT 1 FROM template_header_binding b WHERE b.node_id=NEW.node_id "
                    "AND b.binding_mode='INHERIT') "
                    "BEGIN SELECT RAISE(ABORT,'TEMPLATE_HEADER_INHERITANCE_INVALID'); END"
                )
        for table, lookup in (
            ("template_worksheet", "SELECT 1 FROM company_table_template_version v WHERE v.template_version_id=NEW.template_version_id AND v.status!='DRAFT'"),
            ("template_layout_node", "SELECT 1 FROM company_table_template_version v WHERE v.template_version_id=NEW.template_version_id AND v.status!='DRAFT'"),
            ("template_node_range", "SELECT 1 FROM template_layout_node n JOIN company_table_template_version v ON v.template_version_id=n.template_version_id WHERE n.node_id=NEW.node_id AND v.status!='DRAFT'"),
            ("template_header_binding", "SELECT 1 FROM template_layout_node n JOIN company_table_template_version v ON v.template_version_id=n.template_version_id WHERE n.node_id=NEW.node_id AND v.status!='DRAFT'"),
            ("template_header_cell", "SELECT 1 FROM template_layout_node n JOIN company_table_template_version v ON v.template_version_id=n.template_version_id WHERE n.node_id=NEW.node_id AND v.status!='DRAFT'"),
            ("template_column_slot", "SELECT 1 FROM template_layout_node n JOIN company_table_template_version v ON v.template_version_id=n.template_version_id WHERE n.node_id=NEW.node_id AND v.status!='DRAFT'"),
            ("template_extraction_span", "SELECT 1 FROM template_layout_node n JOIN company_table_template_version v ON v.template_version_id=n.template_version_id WHERE n.node_id=NEW.node_id AND v.status!='DRAFT'"),
        ):
            for operation in ("INSERT", "UPDATE", "DELETE"):
                ref = "OLD" if operation == "DELETE" else "NEW"
                predicate = lookup.replace("NEW.", f"{ref}.")
                when = f"EXISTS ({predicate})"
                if operation == "UPDATE":
                    when += f" OR EXISTS ({lookup.replace('NEW.', 'OLD.')})"
                connection.exec_driver_sql(
                    f"CREATE TRIGGER IF NOT EXISTS trg_{table}_draft_only_{operation.lower()} "
                    f"BEFORE {operation} ON {table} WHEN {when} "
                    f"BEGIN SELECT RAISE(ABORT,'TEMPLATE_LAYOUT_IMMUTABLE'); END"
                )


def _apply_template_catalog_guard_hardening(engine: Engine) -> None:
    """Forward-only guard additions for databases that already applied catalog DDL."""
    if engine.dialect.name != "sqlite":
        raise RuntimeError("Template catalog migration currently supports SQLite only.")
    with engine.begin() as connection:
        connection.exec_driver_sql("BEGIN IMMEDIATE")
        tables = {row[0] for row in connection.exec_driver_sql(
            "SELECT name FROM sqlite_master WHERE type='table'").all()}
        required = {"company_table_template_version", "template_layout_node", "template_node_range",
                    "template_header_binding", "template_column_slot", "template_extraction_span"}
        if not required.issubset(tables):
            raise RuntimeError("TEMPLATE_CATALOG_SCHEMA_INCOMPLETE")
        # Rebuild this trigger in the forward migration so previously applied
        # catalog migrations also receive the retired-version audit guard.
        connection.exec_driver_sql("DROP TRIGGER IF EXISTS trg_template_version_immutable")
        connection.exec_driver_sql(
            "CREATE TRIGGER trg_template_version_immutable BEFORE UPDATE ON company_table_template_version WHEN "
            "OLD.template_id!=NEW.template_id OR OLD.version_number!=NEW.version_number OR "
            "OLD.version_label!=NEW.version_label OR OLD.source_workbook_sha256!=NEW.source_workbook_sha256 OR "
            "OLD.template_sha256!=NEW.template_sha256 OR OLD.template_schema_version!=NEW.template_schema_version OR "
            "OLD.created_at!=NEW.created_at OR OLD.created_by!=NEW.created_by OR "
            "OLD.supersedes_version_id IS NOT NEW.supersedes_version_id OR "
            "(OLD.status IN ('APPROVED','RETIRED') AND (OLD.approved_at IS NOT NEW.approved_at OR OLD.approved_by IS NOT NEW.approved_by OR OLD.approval_ref IS NOT NEW.approval_ref)) OR "
            "(OLD.status='RETIRED' AND (OLD.retired_at IS NOT NEW.retired_at OR OLD.retired_by IS NOT NEW.retired_by)) "
            "BEGIN SELECT RAISE(ABORT,'TEMPLATE_VERSION_IMMUTABLE'); END"
        )
        for operation in ("INSERT", "UPDATE"):
            connection.exec_driver_sql(
                f"CREATE TRIGGER IF NOT EXISTS trg_template_node_parent_{operation.lower()} "
                f"BEFORE {operation} ON template_layout_node WHEN NEW.parent_node_id IS NOT NULL AND NOT EXISTS ("
                "SELECT 1 FROM template_layout_node p WHERE p.node_id=NEW.parent_node_id "
                "AND p.worksheet_id=NEW.worksheet_id AND p.template_version_id=NEW.template_version_id "
                "AND p.node_kind='TABLE' AND NEW.node_kind='SUBTABLE' "
                "AND NEW.min_row>=p.min_row AND NEW.max_row<=p.max_row "
                "AND NEW.min_column>=p.min_column AND NEW.max_column<=p.max_column) "
                "BEGIN SELECT RAISE(ABORT,'TEMPLATE_NODE_PARENT_INVALID'); END"
            )
            connection.exec_driver_sql(
                f"CREATE TRIGGER IF NOT EXISTS trg_template_header_binding_{operation.lower()} "
                f"BEFORE {operation} ON template_header_binding WHEN NEW.binding_mode='INHERIT' AND (NOT EXISTS ("
                "SELECT 1 FROM template_layout_node n JOIN template_layout_node p "
                "ON p.node_id=n.parent_node_id WHERE n.node_id=NEW.node_id "
                "AND n.node_kind='SUBTABLE' AND p.node_kind='TABLE' AND NEW.source_node_id=p.node_id) OR "
                "EXISTS (SELECT 1 FROM template_node_range r WHERE r.node_id=NEW.node_id AND r.range_role='HEADER') OR "
                "EXISTS (SELECT 1 FROM template_column_slot c WHERE c.node_id=NEW.node_id)) "
                "BEGIN SELECT RAISE(ABORT,'TEMPLATE_HEADER_INHERITANCE_INVALID'); END"
            )
        for table, condition in (("template_node_range", "NEW.range_role='HEADER'"),
                                 ("template_column_slot", "1=1")):
            for operation in ("INSERT", "UPDATE"):
                connection.exec_driver_sql(
                    f"CREATE TRIGGER IF NOT EXISTS trg_{table}_no_local_inherited_{operation.lower()} "
                    f"BEFORE {operation} ON {table} WHEN {condition} AND EXISTS ("
                    "SELECT 1 FROM template_header_binding b WHERE b.node_id=NEW.node_id AND b.binding_mode='INHERIT') "
                    "BEGIN SELECT RAISE(ABORT,'TEMPLATE_HEADER_INHERITANCE_INVALID'); END"
                )
        ddl = (
            "CREATE TRIGGER IF NOT EXISTS trg_template_parent_bounds_update "
            "BEFORE UPDATE ON template_layout_node WHEN NEW.node_kind='TABLE' AND EXISTS ("
            "SELECT 1 FROM template_layout_node c WHERE c.parent_node_id=OLD.node_id "
            "AND c.node_kind='SUBTABLE' AND (c.min_row<NEW.min_row OR c.max_row>NEW.max_row "
            "OR c.min_column<NEW.min_column OR c.max_column>NEW.max_column)) "
            "BEGIN SELECT RAISE(ABORT,'TEMPLATE_NODE_PARENT_INVALID'); END",
            "CREATE TRIGGER IF NOT EXISTS trg_template_span_no_overlap_insert "
            "BEFORE INSERT ON template_extraction_span WHEN EXISTS (SELECT 1 FROM template_extraction_span s "
            "WHERE s.node_id=NEW.node_id AND s.source_column_index=NEW.source_column_index "
            "AND NOT (s.end_row<NEW.start_row OR s.start_row>NEW.end_row)) "
            "BEGIN SELECT RAISE(ABORT,'TEMPLATE_SPAN_OVERLAP'); END",
            "CREATE TRIGGER IF NOT EXISTS trg_template_span_no_overlap_update "
            "BEFORE UPDATE ON template_extraction_span WHEN EXISTS (SELECT 1 FROM template_extraction_span s "
            "WHERE s.span_id!=OLD.span_id AND s.node_id=NEW.node_id AND s.source_column_index=NEW.source_column_index "
            "AND NOT (s.end_row<NEW.start_row OR s.start_row>NEW.end_row)) "
            "BEGIN SELECT RAISE(ABORT,'TEMPLATE_SPAN_OVERLAP'); END",
        )
        for statement in ddl:
            connection.exec_driver_sql(statement)
        for operation in ("INSERT", "UPDATE"):
            connection.exec_driver_sql(
                f"CREATE TRIGGER IF NOT EXISTS trg_template_span_body_{operation.lower()} "
                f"BEFORE {operation} ON template_extraction_span WHEN NOT EXISTS ("
                "SELECT 1 FROM template_node_range r WHERE r.node_id=NEW.node_id AND r.range_role='BODY' "
                "AND r.min_row<=NEW.start_row AND r.max_row>=NEW.end_row "
                "AND r.min_column<=NEW.source_column_index AND r.max_column>=NEW.source_column_index) "
                "BEGIN SELECT RAISE(ABORT,'TEMPLATE_SPAN_BODY_INVALID'); END"
            )
            connection.exec_driver_sql(
                f"CREATE TRIGGER IF NOT EXISTS trg_template_span_slot_{operation.lower()} "
                f"BEFORE {operation} ON template_extraction_span WHEN NOT EXISTS ("
                "SELECT 1 FROM template_header_binding b JOIN template_layout_node n ON n.node_id=b.node_id "
                "JOIN template_column_slot c ON c.node_id=CASE WHEN b.binding_mode='INHERIT' "
                "THEN b.source_node_id ELSE b.node_id END "
                "WHERE b.node_id=NEW.node_id AND c.source_column_index=NEW.source_column_index "
                "AND ((b.binding_mode='OWN' AND b.source_node_id IS NULL) OR "
                "(b.binding_mode='INHERIT' AND n.node_kind='SUBTABLE' AND n.parent_node_id=b.source_node_id))) "
                "BEGIN SELECT RAISE(ABORT,'TEMPLATE_SPAN_SLOT_INVALID'); END"
            )


def _apply_template_catalog_mutation_hardening(engine: Engine) -> None:
    """Protect persisted extraction ownership when its ranges or slots change."""
    if engine.dialect.name != "sqlite":
        raise RuntimeError("Template catalog migration currently supports SQLite only.")
    required = {"template_layout_node", "template_node_range", "template_header_binding",
                "template_column_slot", "template_extraction_span"}
    with engine.begin() as connection:
        connection.exec_driver_sql("BEGIN IMMEDIATE")
        tables = {row[0] for row in connection.exec_driver_sql(
            "SELECT name FROM sqlite_master WHERE type='table'").all()}
        if not required.issubset(tables):
            raise RuntimeError("TEMPLATE_CATALOG_SCHEMA_INCOMPLETE")

        for operation in ("INSERT", "UPDATE"):
            exclude = "" if operation == "INSERT" else "AND s.span_id!=OLD.span_id "
            connection.exec_driver_sql(
                f"CREATE TRIGGER IF NOT EXISTS trg_template_span_cross_node_{operation.lower()} "
                f"BEFORE {operation} ON template_extraction_span WHEN EXISTS ("
                "SELECT 1 FROM template_extraction_span s "
                "JOIN template_layout_node existing_node ON existing_node.node_id=s.node_id "
                "JOIN template_layout_node new_node ON new_node.node_id=NEW.node_id "
                "WHERE s.node_id!=NEW.node_id AND existing_node.worksheet_id=new_node.worksheet_id "
                "AND existing_node.template_version_id=new_node.template_version_id "
                "AND s.source_column_index=NEW.source_column_index "
                f"{exclude}AND NOT (s.end_row<NEW.start_row OR s.start_row>NEW.end_row)) "
                "BEGIN SELECT RAISE(ABORT,'TEMPLATE_SPAN_OWNERSHIP_OVERLAP'); END"
            )

        connection.exec_driver_sql(
            "CREATE TRIGGER IF NOT EXISTS trg_template_body_range_update_guard "
            "BEFORE UPDATE ON template_node_range WHEN OLD.range_role='BODY' AND EXISTS ("
            "SELECT 1 FROM template_extraction_span s WHERE s.node_id=OLD.node_id AND NOT ("
            "(NEW.range_role='BODY' AND NEW.node_id=s.node_id AND NEW.min_row<=s.start_row AND NEW.max_row>=s.end_row "
            "AND NEW.min_column<=s.source_column_index AND NEW.max_column>=s.source_column_index) OR EXISTS ("
            "SELECT 1 FROM template_node_range r WHERE r.range_id!=OLD.range_id AND r.node_id=s.node_id "
            "AND r.range_role='BODY' AND r.min_row<=s.start_row AND r.max_row>=s.end_row "
            "AND r.min_column<=s.source_column_index AND r.max_column>=s.source_column_index))) "
            "BEGIN SELECT RAISE(ABORT,'TEMPLATE_SPAN_BODY_INVALID'); END"
        )
        connection.exec_driver_sql(
            "CREATE TRIGGER IF NOT EXISTS trg_template_body_range_delete_guard "
            "BEFORE DELETE ON template_node_range WHEN OLD.range_role='BODY' AND EXISTS ("
            "SELECT 1 FROM template_extraction_span s WHERE s.node_id=OLD.node_id AND NOT EXISTS ("
            "SELECT 1 FROM template_node_range r WHERE r.range_id!=OLD.range_id AND r.node_id=s.node_id "
            "AND r.range_role='BODY' AND r.min_row<=s.start_row AND r.max_row>=s.end_row "
            "AND r.min_column<=s.source_column_index AND r.max_column>=s.source_column_index)) "
            "BEGIN SELECT RAISE(ABORT,'TEMPLATE_SPAN_BODY_INVALID'); END"
        )

        for operation in ("UPDATE", "DELETE"):
            mutation = ("((NEW.node_id=OLD.node_id AND NEW.source_column_index=OLD.source_column_index) OR EXISTS ("
                        "SELECT 1 FROM template_column_slot replacement WHERE replacement.node_id=OLD.node_id "
                        "AND replacement.source_column_index=OLD.source_column_index "
                        "AND replacement.column_slot_id!=OLD.column_slot_id))" if operation == "UPDATE"
                        else "EXISTS (SELECT 1 FROM template_column_slot replacement WHERE replacement.node_id=OLD.node_id "
                             "AND replacement.source_column_index=OLD.source_column_index "
                             "AND replacement.column_slot_id!=OLD.column_slot_id)")
            connection.exec_driver_sql(
                f"CREATE TRIGGER IF NOT EXISTS trg_template_slot_span_{operation.lower()}_guard "
                f"BEFORE {operation} ON template_column_slot WHEN EXISTS ("
                "SELECT 1 FROM template_extraction_span s WHERE s.source_column_index=OLD.source_column_index AND ("
                "s.node_id=OLD.node_id OR EXISTS (SELECT 1 FROM template_header_binding b "
                "JOIN template_layout_node child ON child.node_id=b.node_id "
                "WHERE b.binding_mode='INHERIT' AND b.source_node_id=OLD.node_id AND child.node_id=s.node_id)) "
                f"AND NOT {mutation}) "
                "BEGIN SELECT RAISE(ABORT,'TEMPLATE_SPAN_SLOT_INVALID'); END"
            )

        connection.exec_driver_sql(
            "CREATE TRIGGER IF NOT EXISTS trg_template_header_binding_update_guard "
            "BEFORE UPDATE ON template_header_binding WHEN EXISTS ("
            "SELECT 1 FROM template_extraction_span s JOIN template_layout_node n ON n.node_id=NEW.node_id "
            "WHERE s.node_id=NEW.node_id AND NOT ("
            "(NEW.binding_mode='OWN' AND NEW.source_node_id IS NULL AND EXISTS ("
            "SELECT 1 FROM template_column_slot c WHERE c.node_id=NEW.node_id AND c.source_column_index=s.source_column_index)) OR "
            "(NEW.binding_mode='INHERIT' AND n.node_kind='SUBTABLE' AND n.parent_node_id=NEW.source_node_id AND EXISTS ("
            "SELECT 1 FROM template_column_slot c WHERE c.node_id=NEW.source_node_id AND c.source_column_index=s.source_column_index)))) "
            "BEGIN SELECT RAISE(ABORT,'TEMPLATE_SPAN_SLOT_INVALID'); END"
        )
        connection.exec_driver_sql(
            "CREATE TRIGGER IF NOT EXISTS trg_template_header_binding_delete_guard "
            "BEFORE DELETE ON template_header_binding WHEN EXISTS ("
            "SELECT 1 FROM template_extraction_span s WHERE s.node_id=OLD.node_id) "
            "BEGIN SELECT RAISE(ABORT,'TEMPLATE_SPAN_SLOT_INVALID'); END"
        )



def _apply_shared_bank_template_scope(engine: Engine) -> None:
    """Compatibility entry point for direct migration tests and maintenance callers.

    Production MigrationRunner uses the connection-native callback so schema
    changes and the migration ledger share one transaction.
    """
    if engine.dialect.name != "sqlite":
        raise RuntimeError("Shared BANK template scope migration supports SQLite only.")
    with engine.connect() as connection:
        raw_dbapi = connection.connection.driver_connection
        original_foreign_keys = int(
            raw_dbapi.execute("PRAGMA foreign_keys").fetchone()[0]
        )
        raw_dbapi.execute("PRAGMA foreign_keys=OFF")
        transaction = connection.begin()
        try:
            connection.exec_driver_sql("BEGIN IMMEDIATE")
            _apply_shared_bank_template_scope_connection(connection)
            transaction.commit()
        except Exception:
            if transaction.is_active:
                transaction.rollback()
            raise
        finally:
            raw_dbapi.execute(
                f"PRAGMA foreign_keys={original_foreign_keys}"
            )


def _apply_shared_bank_template_scope_connection(connection: Connection) -> None:
    """Rebuild the template root inside the migration's outer transaction."""
    if connection.dialect.name != "sqlite":
        raise RuntimeError("Shared BANK template scope migration supports SQLite only.")

    raw = connection.connection.driver_connection
    cursor = raw.cursor()
    try:
        # Existing databases may contain unrelated historical FK violations.
        # This migration must not introduce additional violations while rebuilding
        # the template root, but it must preserve the connection's FK setting.
        prior_fk_violations = {
            tuple(row) for row in cursor.execute("PRAGMA foreign_key_check").fetchall()
        }
        tables = {row[0] for row in cursor.execute(
            "SELECT name FROM sqlite_master WHERE type='table'").fetchall()}
        if "company_table_template" not in tables:
            raise RuntimeError("TEMPLATE_CATALOG_SCHEMA_INCOMPLETE")
        columns = {row[1] for row in cursor.execute(
            "PRAGMA table_info(company_table_template)").fetchall()}
        required = {"template_id", "company_id", "report_type_id", "created_at", "created_by"}
        if not required.issubset(columns):
            raise RuntimeError("TEMPLATE_CATALOG_SCHEMA_INCOMPLETE")

        # A hard-coded rebuild cannot safely carry unknown columns or table-level
        # constraints forward. Fail closed rather than silently discard schema drift.
        scoped_columns = required | {"scope_type", "industry_code"}
        if not columns.issubset(scoped_columns):
            raise RuntimeError("TEMPLATE_SCOPE_UNSUPPORTED_LEGACY_COLUMNS")

        # Snapshot caller-created SQL objects attached to the table. SQLite drops
        # them with the old table; replay them only after the replacement is renamed.
        # The migration-owned root guards are recreated from their canonical DDL below.
        preserved_objects = []
        if not {"scope_type", "industry_code"}.issubset(columns):
            original_ddl_row = cursor.execute(
                "SELECT sql FROM sqlite_master WHERE type='table' AND name='company_table_template'"
            ).fetchone()
            original_ddl = original_ddl_row[0] if original_ddl_row else ""
            if len(re.findall(r"\bCHECK\s*\(", original_ddl, re.IGNORECASE)) != 1:
                raise RuntimeError("TEMPLATE_SCOPE_UNSUPPORTED_LEGACY_CONSTRAINTS")

            # The legacy contract has exactly one non-PK UNIQUE constraint. Any
            # additional auto-index means a table-level uniqueness rule would be lost.
            unique_auto_indexes = []
            for index_row in cursor.execute(
                "PRAGMA index_list(company_table_template)"
            ).fetchall():
                if index_row[3] == "u":
                    index_name = _quote_sqlite_identifier(index_row[1])
                    indexed_columns = tuple(
                        item[2] for item in cursor.execute(
                            f"PRAGMA index_info({index_name})"
                        ).fetchall()
                    )
                    unique_auto_indexes.append(indexed_columns)
            if unique_auto_indexes != [("company_id", "report_type_id")]:
                raise RuntimeError("TEMPLATE_SCOPE_UNSUPPORTED_LEGACY_CONSTRAINTS")

            original_fks = {
                (row[3], row[2], row[4], row[6].upper())
                for row in cursor.execute(
                    "PRAGMA foreign_key_list(company_table_template)"
                ).fetchall()
            }
            expected_legacy_fks = {
                ("company_id", "companies", "company_id", "RESTRICT"),
                ("report_type_id", "canonical_report_types", "report_type_id", "RESTRICT"),
            }
            if original_fks != expected_legacy_fks:
                raise RuntimeError("TEMPLATE_SCOPE_UNSUPPORTED_LEGACY_FOREIGN_KEYS")

            preserved_objects = cursor.execute(
                "SELECT type, name, sql FROM sqlite_master "
                "WHERE tbl_name='company_table_template' "
                "AND type IN ('index','trigger') AND sql IS NOT NULL "
                "AND name NOT IN ('trg_template_identity_immutable', "
                "'trg_template_identity_delete_guard') "
                "ORDER BY CASE type WHEN 'index' THEN 0 ELSE 1 END, name"
            ).fetchall()
            migration_object_names = {
                "uq_company_template_report_type",
                "uq_industry_template_report_type",
            }
            if migration_object_names.intersection(
                {item[1] for item in preserved_objects}
            ):
                raise RuntimeError("TEMPLATE_SCOPE_RESERVED_SCHEMA_OBJECT_NAME")
            original_rows = cursor.execute(
                "SELECT template_id,company_id,report_type_id,created_at,created_by "
                "FROM company_table_template ORDER BY template_id"
            ).fetchall()
            original_count = len(original_rows)
            original_ids = {row[0] for row in original_rows}

        # This trigger references the root table being rebuilt. Remove it before
        # dropping the old root so SQLite never has to parse a temporarily broken
        # trigger during the rename; recreate it after the new root is in place.
        cursor.execute("DROP TRIGGER IF EXISTS trg_template_version_approval_guard")

        if not {"scope_type", "industry_code"}.issubset(columns):
            reserved = cursor.execute(
                "SELECT 1 FROM sqlite_master WHERE name='company_table_template__scope_new' LIMIT 1"
            ).fetchone()
            if reserved:
                raise RuntimeError("TEMPLATE_SCOPE_RESERVED_TEMPORARY_NAME")
            invalid = cursor.execute(
                "SELECT 1 FROM company_table_template WHERE company_id IS NULL "
                "OR report_type_id NOT IN ('MONTHLY_ACTIVITY','PERIODIC_FINANCIAL') LIMIT 1"
            ).fetchone()
            if invalid:
                raise RuntimeError("TEMPLATE_SCOPE_LEGACY_ROW_INVALID")
            cursor.execute(
                "CREATE TABLE company_table_template__scope_new ("
                "template_id VARCHAR(200) NOT NULL PRIMARY KEY, "
                "scope_type VARCHAR(12) NOT NULL DEFAULT 'COMPANY', "
                "company_id INTEGER NULL, industry_code VARCHAR(50) NULL, "
                "report_type_id VARCHAR(40) NOT NULL, created_at DATETIME NOT NULL, "
                "created_by VARCHAR(200) NOT NULL, "
                "CONSTRAINT chk_company_template_scope CHECK ("
                "(scope_type='COMPANY' AND company_id IS NOT NULL AND industry_code IS NULL) OR "
                "(scope_type='INDUSTRY' AND company_id IS NULL AND industry_code='BANK')), "
                "CONSTRAINT chk_template_id_nonempty CHECK (length(trim(template_id)) > 0), "
                "FOREIGN KEY(company_id) REFERENCES companies(company_id) ON DELETE RESTRICT, "
                "FOREIGN KEY(industry_code) REFERENCES industries(industry_code) ON DELETE RESTRICT, "
                "FOREIGN KEY(report_type_id) REFERENCES canonical_report_types(report_type_id) ON DELETE RESTRICT)"
            )
            cursor.execute(
                "INSERT INTO company_table_template__scope_new "
                "(template_id,scope_type,company_id,industry_code,report_type_id,created_at,created_by) "
                "SELECT template_id,'COMPANY',company_id,NULL,report_type_id,created_at,created_by "
                "FROM company_table_template"
            )
            cursor.execute("DROP TABLE company_table_template")
            cursor.execute(
                "ALTER TABLE company_table_template__scope_new RENAME TO company_table_template"
            )

            copied_count = cursor.execute(
                "SELECT COUNT(*) FROM company_table_template"
            ).fetchone()[0]
            copied_rows = cursor.execute(
                "SELECT template_id,company_id,report_type_id,created_at,created_by "
                "FROM company_table_template ORDER BY template_id"
            ).fetchall()
            copied_ids = {row[0] for row in copied_rows}
            if (
                copied_count != original_count
                or copied_ids != original_ids
                or copied_rows != original_rows
            ):
                raise RuntimeError("TEMPLATE_SCOPE_DATA_PRESERVATION_FAILED")

            # Verify the exact FK contract introduced by this migration before
            # restoring caller objects or committing the rebuild.
            actual_fks = {
                (row[3], row[2], row[4], row[6].upper())
                for row in cursor.execute(
                    "PRAGMA foreign_key_list(company_table_template)"
                ).fetchall()
            }
            expected_fks = {
                ("company_id", "companies", "company_id", "RESTRICT"),
                ("industry_code", "industries", "industry_code", "RESTRICT"),
                ("report_type_id", "canonical_report_types", "report_type_id", "RESTRICT"),
            }
            if actual_fks != expected_fks:
                raise RuntimeError("TEMPLATE_SCOPE_FOREIGN_KEY_DEFINITION_MISMATCH")

            for object_type, _object_name, object_sql in preserved_objects:
                try:
                    cursor.execute(object_sql)
                except sqlite3.Error as exc:
                    raise RuntimeError(
                        "TEMPLATE_SCOPE_CUSTOM_SCHEMA_OBJECT_RESTORE_FAILED"
                    ) from exc

        invalid_scope = cursor.execute(
            "SELECT 1 FROM company_table_template WHERE NOT ("
            "(scope_type='COMPANY' AND company_id IS NOT NULL AND industry_code IS NULL) OR "
            "(scope_type='INDUSTRY' AND company_id IS NULL AND industry_code='BANK')) LIMIT 1"
        ).fetchone()
        if invalid_scope:
            raise RuntimeError("TEMPLATE_SCOPE_EXISTING_ROW_INVALID")

        cursor.execute(
            "CREATE UNIQUE INDEX IF NOT EXISTS uq_company_template_report_type "
            "ON company_table_template(company_id,report_type_id) WHERE scope_type='COMPANY'"
        )
        cursor.execute(
            "CREATE UNIQUE INDEX IF NOT EXISTS uq_industry_template_report_type "
            "ON company_table_template(industry_code,report_type_id) WHERE scope_type='INDUSTRY'"
        )
        cursor.execute("DROP TRIGGER IF EXISTS trg_template_identity_immutable")
        cursor.execute("DROP TRIGGER IF EXISTS trg_template_identity_delete_guard")
        cursor.execute("DROP TRIGGER IF EXISTS trg_template_version_approval_guard")
        cursor.execute(
            "CREATE TRIGGER trg_template_identity_immutable BEFORE UPDATE ON company_table_template "
            "BEGIN SELECT RAISE(ABORT,'TEMPLATE_IDENTITY_IMMUTABLE'); END"
        )
        cursor.execute(
            "CREATE TRIGGER trg_template_identity_delete_guard BEFORE DELETE ON company_table_template "
            "BEGIN SELECT RAISE(ABORT,'TEMPLATE_IDENTITY_IMMUTABLE'); END"
        )
        cursor.execute(
            "CREATE TRIGGER trg_template_version_approval_guard "
            "BEFORE UPDATE ON company_table_template_version "
            "WHEN OLD.status='DRAFT' AND NEW.status='APPROVED' AND NOT EXISTS ("
            "SELECT 1 FROM canonical_approvals a "
            "JOIN company_table_template t ON t.template_id=NEW.template_id "
            "WHERE a.approval_ref=NEW.approval_ref AND a.approval_kind='template' AND a.is_active=1 "
            "AND a.external_identity=(NEW.template_id || ':' || NEW.version_label || ':' || NEW.template_sha256) "
            "AND json_extract(a.scope_json,'$.report_type_id')=t.report_type_id "
            "AND json_extract(a.scope_json,'$.template_id')=NEW.template_id "
            "AND json_extract(a.scope_json,'$.template_version')=NEW.version_label "
            "AND lower(json_extract(a.scope_json,'$.template_sha256'))=lower(NEW.template_sha256) "
            "AND ((t.scope_type='COMPANY' AND EXISTS ("
            "SELECT 1 FROM canonical_identity_bindings b "
            "WHERE b.internal_id=t.company_id AND b.identity_kind='company' AND b.is_active=1 "
            "AND json_extract(a.scope_json,'$.company_id')=b.external_identity)) "
            "OR (t.scope_type='INDUSTRY' AND "
            "json_extract(a.scope_json,'$.industry_code')=t.industry_code AND EXISTS ("
            "SELECT 1 FROM canonical_identity_bindings ib "
            "JOIN canonical_approvals ia ON ia.approval_ref=ib.approval_ref "
            "JOIN industries i ON i.industry_id=ib.internal_id "
            "WHERE ib.identity_kind='industry' AND ib.external_identity=t.industry_code "
            "AND i.industry_code=t.industry_code AND ib.is_active=1 "
            "AND ia.approval_kind='industry' AND ia.external_identity=t.industry_code "
            "AND ia.is_active=1 AND ia.scope_json='{}')))) "
            "BEGIN SELECT RAISE(ABORT,'TEMPLATE_APPROVAL_INVALID'); END"
        )
        # Check referential integrity before committing the rebuild so a
        # failed check rolls the entire DDL/data-copy transaction back.
        violations = {
            tuple(row) for row in cursor.execute("PRAGMA foreign_key_check").fetchall()
        }
        if violations - prior_fk_violations:
            raise RuntimeError("TEMPLATE_SCOPE_FOREIGN_KEY_CHECK_FAILED")

    except Exception:
        raise
    finally:
        cursor.close()


_JALALI_LEAP_REMAINDERS = "1,5,9,13,17,22,26,30"


def _sqlite_jalali_date_valid(year: str, month: str, day: str) -> str:
    """SQLite expression matching jdatetime 6.1.1 date validation."""
    leap = f"(({year} % 33) IN ({_JALALI_LEAP_REMAINDERS}))"
    return (
        "(CASE "
        f"WHEN typeof({year}) = 'integer' AND {year} BETWEEN 1 AND 9377 "
        f"AND typeof({month}) = 'integer' AND {month} BETWEEN 1 AND 12 "
        f"AND typeof({day}) = 'integer' AND {day} BETWEEN 1 AND 31 THEN "
        f"CASE WHEN {month} BETWEEN 1 AND 6 THEN 1 "
        f"WHEN {month} BETWEEN 7 AND 11 THEN CASE WHEN {day} <= 30 THEN 1 ELSE 0 END "
        f"WHEN {month} = 12 THEN CASE WHEN {day} <= 29 OR ({day} = 30 AND {leap}) THEN 1 ELSE 0 END "
        "ELSE 0 END ELSE 0 END) = 1"
    )


def _apply_valid_jalali_and_derived_input_guards(engine: Engine) -> None:
    """CHANGE-012: enforce source-input uniqueness and real Jalali dates in SQLite."""
    if engine.dialect.name != "sqlite":
        raise RuntimeError("Migration 12 currently supports SQLite only.")

    required = {
        "derived_financial_fact_inputs": {
            "derived_fact_id", "normalized_fact_id", "derived_input_fact_id", "input_role",
        },
        "market_daily": {"jalali_year", "jalali_month", "jalali_day"},
        "fx_rates": {"jalali_year", "jalali_month", "jalali_day"},
        "canonical_financial_periods": {
            "start_year", "start_month", "start_day", "end_year", "end_month", "end_day",
        },
        "canonical_share_observations": {
            "effective_jalali_year", "effective_jalali_month", "effective_jalali_day",
        },
        "company_software_lifecycle": {
            "software_use_start_jalali_year", "software_use_start_jalali_month",
            "software_use_start_jalali_day",
        },
    }
    inspector = inspect(engine)
    tables = set(inspector.get_table_names())
    missing_tables = set(required) - tables
    if missing_tables:
        raise RuntimeError(
            "Migration 12 requires v11 tables; missing: " + ", ".join(sorted(missing_tables))
        )
    for table, expected in required.items():
        actual = {column["name"] for column in inspector.get_columns(table)}
        if not expected.issubset(actual):
            raise RuntimeError(
                f"Migration 12 found an incompatible {table} schema; missing columns: "
                + ", ".join(sorted(expected - actual))
            )

    date_specs = (
        ("market_daily", ("jalali_year", "jalali_month", "jalali_day"), True),
        ("fx_rates", ("jalali_year", "jalali_month", "jalali_day"), True),
        ("canonical_financial_periods", ("start_year", "start_month", "start_day"), False),
        ("canonical_financial_periods", ("end_year", "end_month", "end_day"), False),
        ("canonical_share_observations", ("effective_jalali_year", "effective_jalali_month", "effective_jalali_day"), False),
        ("company_software_lifecycle", ("software_use_start_jalali_year", "software_use_start_jalali_month", "software_use_start_jalali_day"), False),
    )

    with engine.begin() as connection:
        for source_column in ("normalized_fact_id", "derived_input_fact_id"):
            role = source_column
            duplicates = connection.execute(text(
                "SELECT 1 FROM derived_financial_fact_inputs "
                f"WHERE {source_column} IS NOT NULL GROUP BY derived_fact_id, {source_column}, input_role "
                "HAVING COUNT(*) > 1 LIMIT 1"
            )).first()
            if duplicates:
                raise RuntimeError(
                    f"Migration 12 cannot enforce {role} uniqueness: duplicate existing inputs "
                    "require explicit resolution; no rows were changed."
                )

        for table, columns, optional in date_specs:
            year, month, day = columns
            valid = _sqlite_jalali_date_valid(f'"{year}"', f'"{month}"', f'"{day}"')
            if optional:
                incomplete = (
                    f'("{year}" IS NULL OR "{month}" IS NULL OR "{day}" IS NULL) AND '
                    f'NOT ("{year}" IS NULL AND "{month}" IS NULL AND "{day}" IS NULL)'
                )
                invalid = f"({incomplete} OR NOT ({valid}))"
                where = f'("{year}" IS NOT NULL OR "{month}" IS NOT NULL OR "{day}" IS NOT NULL) AND {invalid}'
            else:
                where = f"NOT {valid}"
            if connection.execute(text(f'SELECT 1 FROM "{table}" WHERE {where} LIMIT 1')).first():
                raise RuntimeError(
                    f"Migration 12 found invalid or incomplete Jalali date data in {table}; "
                    "resolve it explicitly before migration; no rows were changed."
                )

        periods = connection.execute(text(
            "SELECT 1 FROM canonical_financial_periods WHERE "
            "(start_year, start_month, start_day) > (end_year, end_month, end_day) LIMIT 1"
        )).first()
        if periods:
            raise RuntimeError(
                "Migration 12 found a canonical period whose Jalali start follows its end; "
                "no rows were changed."
            )

        connection.exec_driver_sql(
            "CREATE UNIQUE INDEX IF NOT EXISTS uq_derived_input_normalized_source_role "
            "ON derived_financial_fact_inputs(derived_fact_id, normalized_fact_id, input_role) "
            "WHERE normalized_fact_id IS NOT NULL"
        )
        connection.exec_driver_sql(
            "CREATE UNIQUE INDEX IF NOT EXISTS uq_derived_input_derived_source_role "
            "ON derived_financial_fact_inputs(derived_fact_id, derived_input_fact_id, input_role) "
            "WHERE derived_input_fact_id IS NOT NULL"
        )

        # Optional Market/FX tuples may be wholly absent; partial tuples are invalid.
        for table, prefix, cols in (
            ("market_daily", "market", ("jalali_year", "jalali_month", "jalali_day")),
            ("fx_rates", "fx", ("jalali_year", "jalali_month", "jalali_day")),
            ("canonical_financial_periods", "canonical_period_start", ("start_year", "start_month", "start_day")),
            ("canonical_financial_periods", "canonical_period_end", ("end_year", "end_month", "end_day")),
            ("canonical_share_observations", "share_effective", ("effective_jalali_year", "effective_jalali_month", "effective_jalali_day")),
            ("company_software_lifecycle", "software_use_start", ("software_use_start_jalali_year", "software_use_start_jalali_month", "software_use_start_jalali_day")),
        ):
            y, m, d = (f'NEW."{column}"' for column in cols)
            valid = _sqlite_jalali_date_valid(y, m, d)
            trigger_when = f"NOT ({valid})"
            if table in {"market_daily", "fx_rates"}:
                trigger_when = (
                    f"NOT ({y} IS NULL AND {m} IS NULL AND {d} IS NULL) AND NOT ({valid})"
                )
            for operation in ("INSERT", "UPDATE"):
                trigger = f"trg_{prefix}_jalali_valid_{operation.lower()}"
                connection.exec_driver_sql(
                    f'CREATE TRIGGER IF NOT EXISTS "{trigger}" BEFORE {operation} ON "{table}" '
                    f"WHEN {trigger_when} BEGIN SELECT RAISE(ABORT, 'INVALID_JALALI_DATE'); END"
                )

        connection.exec_driver_sql(
            "CREATE TRIGGER IF NOT EXISTS trg_canonical_period_date_order_insert "
            "BEFORE INSERT ON canonical_financial_periods WHEN "
            "(NEW.start_year, NEW.start_month, NEW.start_day) > (NEW.end_year, NEW.end_month, NEW.end_day) "
            "BEGIN SELECT RAISE(ABORT, 'INVALID_JALALI_PERIOD_ORDER'); END"
        )
        connection.exec_driver_sql(
            "CREATE TRIGGER IF NOT EXISTS trg_canonical_period_date_order_update "
            "BEFORE UPDATE ON canonical_financial_periods WHEN "
            "(NEW.start_year, NEW.start_month, NEW.start_day) > (NEW.end_year, NEW.end_month, NEW.end_day) "
            "BEGIN SELECT RAISE(ABORT, 'INVALID_JALALI_PERIOD_ORDER'); END"
        )


def _apply_canonical_value_conversion_policy(engine: Engine) -> None:
    """CHANGE-016: persist the exact normalization policy used for each fact.

    Existing canonical rows are intentionally left NULL: their stored values
    cannot safely be inferred or rewritten. The Canonical Forecast reader
    rejects those rows until they are explicitly re-ingested under this policy.
    """
    if engine.dialect.name != "sqlite":
        raise RuntimeError("Migration 16 currently supports SQLite only.")
    required = {"canonical_financial_facts", "financial_metrics"}
    tables = set(inspect(engine).get_table_names())
    if not required.issubset(tables):
        raise RuntimeError("CANONICAL_VALUE_CONVERSION_SCHEMA_INCOMPLETE")
    _add_column_if_missing(
        engine, "canonical_financial_facts", "value_conversion_policy",
        "VARCHAR(60)",
    )
    # Preserve historical NULL markers, but prevent any new or updated fact
    # from entering storage without a policy consistent with its Metric type.
    monetary = "BANK_MONETARY_MILLION_RIAL_TO_RIAL_V1"
    non_monetary = "BANK_NON_MONETARY_NO_SCALE_V1"
    non_monetary_types = "'PER_SHARE_IRR','PERCENTAGE','SHARES','SHARE_COUNT','COUNT','TRADE_COUNT'"
    with engine.begin() as connection:
        for operation in ("INSERT", "UPDATE"):
            trigger = f"trg_canonical_fact_conversion_policy_{operation.lower()}"
            connection.exec_driver_sql(
                f'CREATE TRIGGER IF NOT EXISTS "{trigger}" BEFORE {operation} '
                "ON canonical_financial_facts WHEN NOT EXISTS ("
                "SELECT 1 FROM financial_metrics m WHERE m.metric_id=NEW.metric_id AND ("
                f"(m.value_type='CURRENCY_IRR' AND NEW.value_conversion_policy='{monetary}') OR "
                f"(m.value_type IN ({non_monetary_types}) AND NEW.value_conversion_policy='{non_monetary}'))"
                ") BEGIN SELECT RAISE(ABORT, 'CANONICAL_VALUE_CONVERSION_POLICY_INVALID'); END"
            )


def _apply_nullable_integrity_guards(engine: Engine) -> None:
    """Reject the six nullable CHECK combinations that SQLite treats as UNKNOWN."""
    if engine.dialect.name != "sqlite":
        raise RuntimeError("Migration nullable_integrity_guards currently supports SQLite only.")
    violations = (
        ("canonical_financial_periods", "temporal_type='INSTANT' AND months_length IS NULL", "INSTANT_MONTHS_LENGTH"),
        ("canonical_financial_facts", "temporal_type='DURATION' AND duration_basis IS NULL", "DURATION_BASIS"),
        ("canonical_financial_facts", "value_state='ZERO_FALLBACK' AND value_integer IS NULL", "ZERO_FALLBACK_VALUE"),
        ("company_table_template", "scope_type='INDUSTRY' AND industry_code IS NULL", "INDUSTRY_SCOPE_CODE"),
        ("company_table_template_version", "status='APPROVED' AND approved_by IS NULL", "APPROVED_ACTOR"),
        ("company_table_template_version", "status='RETIRED' AND retired_by IS NULL", "RETIRED_ACTOR"),
    )
    guard_specs = (
        ("canonical_financial_periods", ("NEW.temporal_type='INSTANT'", "NEW.months_length IS NULL"), "INSTANT_MONTHS_LENGTH"),
        ("canonical_financial_facts", ("NEW.temporal_type='DURATION'", "NEW.duration_basis IS NULL"), "DURATION_BASIS"),
        ("canonical_financial_facts", ("NEW.value_state='ZERO_FALLBACK'", "NEW.value_integer IS NULL"), "ZERO_FALLBACK_VALUE"),
        ("company_table_template", ("NEW.scope_type='INDUSTRY'", "NEW.industry_code IS NULL"), "INDUSTRY_SCOPE_CODE"),
        ("company_table_template_version", ("NEW.status='APPROVED'", "NEW.approved_by IS NULL"), "APPROVED_ACTOR"),
        ("company_table_template_version", ("NEW.status='RETIRED'", "NEW.retired_by IS NULL"), "RETIRED_ACTOR"),
    )
    required = {table for table, _predicate, _code in violations}
    inspector = inspect(engine)
    tables = set(inspector.get_table_names())
    missing = required - tables
    if missing:
        raise RuntimeError(
            "NULL integrity migration requires tables: " + ", ".join(sorted(missing))
        )
    for table in required:
        columns = {column["name"] for column in inspector.get_columns(table)}
        expected = {
            "canonical_financial_periods": {"temporal_type", "months_length"},
            "canonical_financial_facts": {"temporal_type", "duration_basis", "value_state", "value_integer"},
            "company_table_template": {"scope_type", "industry_code"},
            "company_table_template_version": {"status", "approved_by", "retired_by"},
        }[table]
        if not expected.issubset(columns):
            raise RuntimeError(
                f"NULL integrity migration found incompatible {table} columns; "
                "no guards were installed."
            )

    def trigger_ddl(table: str, operation: str, predicate_parts: tuple[str, ...], code: str) -> tuple[str, str]:
        name = f"trg_f02_{code.lower()}_{operation.lower()}"
        when = " AND ".join(predicate_parts)
        ddl = (
            f'CREATE TRIGGER "{name}" BEFORE {operation} ON "{table}" '
            f"WHEN {when} BEGIN SELECT RAISE(ABORT, 'F02_{code}_REQUIRED'); END"
        )
        return name, ddl

    expected_triggers = {
        name: ddl
        for table, predicate_parts, code in guard_specs
        for operation in ("INSERT", "UPDATE")
        for name, ddl in (trigger_ddl(table, operation, predicate_parts, code),)
    }

    def normalized_sql(value: str) -> str:
        return " ".join(value.strip().rstrip(";").split()).casefold()

    with engine.begin() as connection:
        # A pre-existing object with a migration-owned name must be the exact
        # guard this migration owns. IF NOT EXISTS alone would silently accept
        # a stale or hostile trigger and report success with an absent guard.
        existing = dict(connection.execute(text(
            "SELECT name, sql FROM sqlite_master WHERE type='trigger' "
            "AND name LIKE 'trg_f02_%'"
        )).all())
        for name, ddl in expected_triggers.items():
            if name in existing and normalized_sql(existing[name]) != normalized_sql(ddl):
                raise RuntimeError(
                    f"NULL integrity migration found conflicting reserved trigger {name}; "
                    "no guards were installed."
                )

        for table, predicate, code in violations:
            if connection.execute(
                text(f'SELECT 1 FROM "{table}" WHERE {predicate} LIMIT 1')
            ).first():
                raise RuntimeError(
                    f"NULL integrity migration found existing {code} violation in {table}; "
                    "resolve it explicitly; no rows were changed or guards installed."
                )

        for name, ddl in expected_triggers.items():
            if name not in existing:
                connection.exec_driver_sql(ddl)


def _add_column_if_missing_on_connection(
    connection: Connection, table_name: str, column_name: str, definition: str
) -> None:
    inspector = inspect(connection)
    if table_name not in set(inspector.get_table_names()):
        return
    columns = {column["name"] for column in inspector.get_columns(table_name)}
    if column_name not in columns:
        connection.execute(
            text(f"ALTER TABLE {table_name} ADD COLUMN {column_name} {definition}")
        )


def _apply_baseline_connection(connection: Connection) -> None:
    # Keep the v1 bootstrap frozen: canonical tables belong to migration 9.
    canonical_tables = {
        "canonical_approvals", "canonical_identity_bindings", "canonical_reports",
        "canonical_company_fiscal_calendars", "canonical_ingestion_audits",
        "canonical_report_versions", "canonical_financial_periods",
        "canonical_dimension_sets", "canonical_dimension_members",
        "canonical_financial_facts", "canonical_fact_provenance",
        "canonical_share_observations", "company_software_lifecycle",
        "canonical_report_types", "company_table_template", "company_table_template_version",
        "template_worksheet", "template_layout_node", "template_node_range",
        "template_header_binding", "template_header_cell", "template_column_slot",
        "template_extraction_span",
        "industry_catalog_seed_history",
        "market_daily_corrections", "application_users", "application_sessions",
        "feed_profiles", "feed_profile_versions",
        "feed_profile_market_config", "feed_profile_fx_config",
    }
    Base.metadata.create_all(
        bind=connection,
        tables=[
            table for table in Base.metadata.sorted_tables
            if table.name not in canonical_tables
        ],
    )


def _apply_mapping_and_derived_schema_connection(connection: Connection) -> None:
    for table_name, column_name, definition in (
        ("financial_metrics", "statement_type", "VARCHAR(30)"),
        ("financial_metrics", "parent_metric_id", "INTEGER"),
        ("financial_metrics", "sign_convention", "VARCHAR(20) NOT NULL DEFAULT 'NATURAL'"),
        ("financial_metrics", "is_derived", "BOOLEAN NOT NULL DEFAULT 0"),
        ("normalized_financial_facts", "raw_fact_id", "INTEGER"),
        ("normalized_financial_facts", "mapping_decision_id", "INTEGER"),
    ):
        _add_column_if_missing_on_connection(
            connection, table_name, column_name, definition
        )
    Base.metadata.create_all(bind=connection, tables=[
        Base.metadata.tables["mapping_rules"],
        Base.metadata.tables["mapping_decisions"],
        Base.metadata.tables["derived_financial_facts"],
        Base.metadata.tables["derived_financial_fact_inputs"],
    ])


def _apply_normalized_provenance_schema_connection(connection: Connection) -> None:
    Base.metadata.create_all(bind=connection, tables=[
        Base.metadata.tables["normalized_financial_fact_inputs"],
    ])


def _apply_report_current_version_index_connection(connection: Connection) -> None:
    duplicate_count = connection.execute(text(
        "SELECT COUNT(*) FROM ("
        "SELECT report_id FROM report_versions "
        "WHERE is_current_version = 1 "
        "GROUP BY report_id HAVING COUNT(*) > 1"
        ")"
    )).scalar_one()
    if duplicate_count:
        raise RuntimeError(
            "Cannot enforce one current ReportVersion per report: "
            "existing data contains multiple current versions. Resolve the data explicitly before migration 4."
        )
    connection.execute(text(
        "CREATE UNIQUE INDEX IF NOT EXISTS uq_report_current_version "
        "ON report_versions(report_id) WHERE is_current_version = 1"
    ))


def _apply_market_daily_jalali_components_connection(connection: Connection) -> None:
    for column_name in ("jalali_year", "jalali_month", "jalali_day"):
        _add_column_if_missing_on_connection(
            connection, "market_daily", column_name, "INTEGER"
        )


def _apply_fx_rates_jalali_components_connection(connection: Connection) -> None:
    for column_name in ("jalali_year", "jalali_month", "jalali_day"):
        _add_column_if_missing_on_connection(
            connection, "fx_rates", column_name, "INTEGER"
        )


def _apply_forecast_version_repository_connection(connection: Connection) -> None:
    LegacyForecastBase.metadata.create_all(bind=connection, tables=[
        LegacyForecastBase.metadata.tables["forecast_versions"],
        LegacyForecastBase.metadata.tables["forecast_input_refs"],
    ])


def _apply_remove_forecast_output_persistence_connection(connection: Connection) -> None:
    connection.execute(text("DROP TABLE IF EXISTS forecast_input_refs"))
    connection.execute(text("DROP TABLE IF EXISTS forecast_versions"))


def _apply_canonical_share_history_connection(connection: Connection) -> None:
    """CHANGE-011: manual append-only total-share history and use-start date."""
    Base.metadata.create_all(bind=connection, tables=[
        Base.metadata.tables["canonical_share_observations"],
        Base.metadata.tables["company_software_lifecycle"],
    ])
    if True:
        connection.exec_driver_sql(
            "CREATE TRIGGER IF NOT EXISTS trg_company_use_start_immutable "
            "BEFORE UPDATE ON company_software_lifecycle "
            "WHEN EXISTS (SELECT 1 FROM canonical_share_observations "
            "WHERE company_id = OLD.company_id) "
            "BEGIN SELECT RAISE(ABORT, 'COMPANY_SOFTWARE_USE_START_LOCKED'); END"
        )
        connection.exec_driver_sql(
            "CREATE TRIGGER IF NOT EXISTS trg_company_use_start_no_delete "
            "BEFORE DELETE ON company_software_lifecycle "
            "WHEN EXISTS (SELECT 1 FROM canonical_share_observations "
            "WHERE company_id = OLD.company_id) "
            "BEGIN SELECT RAISE(ABORT, 'COMPANY_SOFTWARE_USE_START_LOCKED'); END"
        )
        for operation in ("UPDATE", "DELETE"):
            connection.exec_driver_sql(
                f"CREATE TRIGGER IF NOT EXISTS trg_share_observations_no_{operation.lower()} "
                f"BEFORE {operation} ON canonical_share_observations "
                "BEGIN SELECT RAISE(ABORT, 'SHARE_OBSERVATIONS_APPEND_ONLY'); END"
            )
        connection.exec_driver_sql(
            "CREATE TRIGGER IF NOT EXISTS trg_share_observation_insert_guard "
            "BEFORE INSERT ON canonical_share_observations "
            "WHEN NOT EXISTS (SELECT 1 FROM company_software_lifecycle AS lifecycle "
            "WHERE lifecycle.company_id = NEW.company_id "
            "AND (NEW.effective_jalali_year > lifecycle.software_use_start_jalali_year OR "
            "(NEW.effective_jalali_year = lifecycle.software_use_start_jalali_year AND "
            "NEW.effective_jalali_month > lifecycle.software_use_start_jalali_month) OR "
            "(NEW.effective_jalali_year = lifecycle.software_use_start_jalali_year AND "
            "NEW.effective_jalali_month = lifecycle.software_use_start_jalali_month AND "
            "NEW.effective_jalali_day >= lifecycle.software_use_start_jalali_day))) "
            "BEGIN SELECT RAISE(ABORT, 'SHARE_EFFECTIVE_DATE_BEFORE_SOFTWARE_USE'); END"
        )
        connection.exec_driver_sql(
            "CREATE TRIGGER IF NOT EXISTS trg_share_observation_supersedes_guard "
            "BEFORE INSERT ON canonical_share_observations "
            "WHEN NEW.supersedes_observation_id IS NOT NULL AND ("
            "NOT EXISTS (SELECT 1 FROM canonical_share_observations AS previous "
            "WHERE previous.share_observation_id = NEW.supersedes_observation_id "
            "AND previous.company_id = NEW.company_id "
            "AND previous.effective_jalali_year = NEW.effective_jalali_year "
            "AND previous.effective_jalali_month = NEW.effective_jalali_month "
            "AND previous.effective_jalali_day = NEW.effective_jalali_day) OR "
            "EXISTS (SELECT 1 FROM canonical_share_observations AS successor "
            "WHERE successor.supersedes_observation_id = NEW.supersedes_observation_id)) "
            "BEGIN SELECT RAISE(ABORT, 'SHARE_SUPERSESSION_IDENTITY_MISMATCH'); END"
        )

def _apply_template_catalog_guard_hardening_connection(connection: Connection) -> None:
    """Forward-only guard additions for databases that already applied catalog DDL."""
    if connection.dialect.name != "sqlite":
        raise RuntimeError("Template catalog migration currently supports SQLite only.")
    if True:
        tables = {row[0] for row in connection.exec_driver_sql(
            "SELECT name FROM sqlite_master WHERE type='table'").all()}
        required = {"company_table_template_version", "template_layout_node", "template_node_range",
                    "template_header_binding", "template_column_slot", "template_extraction_span"}
        if not required.issubset(tables):
            raise RuntimeError("TEMPLATE_CATALOG_SCHEMA_INCOMPLETE")
        # Rebuild this trigger in the forward migration so previously applied
        # catalog migrations also receive the retired-version audit guard.
        connection.exec_driver_sql("DROP TRIGGER IF EXISTS trg_template_version_immutable")
        connection.exec_driver_sql(
            "CREATE TRIGGER trg_template_version_immutable BEFORE UPDATE ON company_table_template_version WHEN "
            "OLD.template_id!=NEW.template_id OR OLD.version_number!=NEW.version_number OR "
            "OLD.version_label!=NEW.version_label OR OLD.source_workbook_sha256!=NEW.source_workbook_sha256 OR "
            "OLD.template_sha256!=NEW.template_sha256 OR OLD.template_schema_version!=NEW.template_schema_version OR "
            "OLD.created_at!=NEW.created_at OR OLD.created_by!=NEW.created_by OR "
            "OLD.supersedes_version_id IS NOT NEW.supersedes_version_id OR "
            "(OLD.status IN ('APPROVED','RETIRED') AND (OLD.approved_at IS NOT NEW.approved_at OR OLD.approved_by IS NOT NEW.approved_by OR OLD.approval_ref IS NOT NEW.approval_ref)) OR "
            "(OLD.status='RETIRED' AND (OLD.retired_at IS NOT NEW.retired_at OR OLD.retired_by IS NOT NEW.retired_by)) "
            "BEGIN SELECT RAISE(ABORT,'TEMPLATE_VERSION_IMMUTABLE'); END"
        )
        for operation in ("INSERT", "UPDATE"):
            connection.exec_driver_sql(
                f"CREATE TRIGGER IF NOT EXISTS trg_template_node_parent_{operation.lower()} "
                f"BEFORE {operation} ON template_layout_node WHEN NEW.parent_node_id IS NOT NULL AND NOT EXISTS ("
                "SELECT 1 FROM template_layout_node p WHERE p.node_id=NEW.parent_node_id "
                "AND p.worksheet_id=NEW.worksheet_id AND p.template_version_id=NEW.template_version_id "
                "AND p.node_kind='TABLE' AND NEW.node_kind='SUBTABLE' "
                "AND NEW.min_row>=p.min_row AND NEW.max_row<=p.max_row "
                "AND NEW.min_column>=p.min_column AND NEW.max_column<=p.max_column) "
                "BEGIN SELECT RAISE(ABORT,'TEMPLATE_NODE_PARENT_INVALID'); END"
            )
            connection.exec_driver_sql(
                f"CREATE TRIGGER IF NOT EXISTS trg_template_header_binding_{operation.lower()} "
                f"BEFORE {operation} ON template_header_binding WHEN NEW.binding_mode='INHERIT' AND (NOT EXISTS ("
                "SELECT 1 FROM template_layout_node n JOIN template_layout_node p "
                "ON p.node_id=n.parent_node_id WHERE n.node_id=NEW.node_id "
                "AND n.node_kind='SUBTABLE' AND p.node_kind='TABLE' AND NEW.source_node_id=p.node_id) OR "
                "EXISTS (SELECT 1 FROM template_node_range r WHERE r.node_id=NEW.node_id AND r.range_role='HEADER') OR "
                "EXISTS (SELECT 1 FROM template_column_slot c WHERE c.node_id=NEW.node_id)) "
                "BEGIN SELECT RAISE(ABORT,'TEMPLATE_HEADER_INHERITANCE_INVALID'); END"
            )
        for table, condition in (("template_node_range", "NEW.range_role='HEADER'"),
                                 ("template_column_slot", "1=1")):
            for operation in ("INSERT", "UPDATE"):
                connection.exec_driver_sql(
                    f"CREATE TRIGGER IF NOT EXISTS trg_{table}_no_local_inherited_{operation.lower()} "
                    f"BEFORE {operation} ON {table} WHEN {condition} AND EXISTS ("
                    "SELECT 1 FROM template_header_binding b WHERE b.node_id=NEW.node_id AND b.binding_mode='INHERIT') "
                    "BEGIN SELECT RAISE(ABORT,'TEMPLATE_HEADER_INHERITANCE_INVALID'); END"
                )
        ddl = (
            "CREATE TRIGGER IF NOT EXISTS trg_template_parent_bounds_update "
            "BEFORE UPDATE ON template_layout_node WHEN NEW.node_kind='TABLE' AND EXISTS ("
            "SELECT 1 FROM template_layout_node c WHERE c.parent_node_id=OLD.node_id "
            "AND c.node_kind='SUBTABLE' AND (c.min_row<NEW.min_row OR c.max_row>NEW.max_row "
            "OR c.min_column<NEW.min_column OR c.max_column>NEW.max_column)) "
            "BEGIN SELECT RAISE(ABORT,'TEMPLATE_NODE_PARENT_INVALID'); END",
            "CREATE TRIGGER IF NOT EXISTS trg_template_span_no_overlap_insert "
            "BEFORE INSERT ON template_extraction_span WHEN EXISTS (SELECT 1 FROM template_extraction_span s "
            "WHERE s.node_id=NEW.node_id AND s.source_column_index=NEW.source_column_index "
            "AND NOT (s.end_row<NEW.start_row OR s.start_row>NEW.end_row)) "
            "BEGIN SELECT RAISE(ABORT,'TEMPLATE_SPAN_OVERLAP'); END",
            "CREATE TRIGGER IF NOT EXISTS trg_template_span_no_overlap_update "
            "BEFORE UPDATE ON template_extraction_span WHEN EXISTS (SELECT 1 FROM template_extraction_span s "
            "WHERE s.span_id!=OLD.span_id AND s.node_id=NEW.node_id AND s.source_column_index=NEW.source_column_index "
            "AND NOT (s.end_row<NEW.start_row OR s.start_row>NEW.end_row)) "
            "BEGIN SELECT RAISE(ABORT,'TEMPLATE_SPAN_OVERLAP'); END",
        )
        for statement in ddl:
            connection.exec_driver_sql(statement)
        for operation in ("INSERT", "UPDATE"):
            connection.exec_driver_sql(
                f"CREATE TRIGGER IF NOT EXISTS trg_template_span_body_{operation.lower()} "
                f"BEFORE {operation} ON template_extraction_span WHEN NOT EXISTS ("
                "SELECT 1 FROM template_node_range r WHERE r.node_id=NEW.node_id AND r.range_role='BODY' "
                "AND r.min_row<=NEW.start_row AND r.max_row>=NEW.end_row "
                "AND r.min_column<=NEW.source_column_index AND r.max_column>=NEW.source_column_index) "
                "BEGIN SELECT RAISE(ABORT,'TEMPLATE_SPAN_BODY_INVALID'); END"
            )
            connection.exec_driver_sql(
                f"CREATE TRIGGER IF NOT EXISTS trg_template_span_slot_{operation.lower()} "
                f"BEFORE {operation} ON template_extraction_span WHEN NOT EXISTS ("
                "SELECT 1 FROM template_header_binding b JOIN template_layout_node n ON n.node_id=b.node_id "
                "JOIN template_column_slot c ON c.node_id=CASE WHEN b.binding_mode='INHERIT' "
                "THEN b.source_node_id ELSE b.node_id END "
                "WHERE b.node_id=NEW.node_id AND c.source_column_index=NEW.source_column_index "
                "AND ((b.binding_mode='OWN' AND b.source_node_id IS NULL) OR "
                "(b.binding_mode='INHERIT' AND n.node_kind='SUBTABLE' AND n.parent_node_id=b.source_node_id))) "
                "BEGIN SELECT RAISE(ABORT,'TEMPLATE_SPAN_SLOT_INVALID'); END"
            )

def _apply_template_catalog_mutation_hardening_connection(connection: Connection) -> None:
    """Protect persisted extraction ownership when its ranges or slots change."""
    if connection.dialect.name != "sqlite":
        raise RuntimeError("Template catalog migration currently supports SQLite only.")
    required = {"template_layout_node", "template_node_range", "template_header_binding",
                "template_column_slot", "template_extraction_span"}
    if True:
        tables = {row[0] for row in connection.exec_driver_sql(
            "SELECT name FROM sqlite_master WHERE type='table'").all()}
        if not required.issubset(tables):
            raise RuntimeError("TEMPLATE_CATALOG_SCHEMA_INCOMPLETE")

        for operation in ("INSERT", "UPDATE"):
            exclude = "" if operation == "INSERT" else "AND s.span_id!=OLD.span_id "
            connection.exec_driver_sql(
                f"CREATE TRIGGER IF NOT EXISTS trg_template_span_cross_node_{operation.lower()} "
                f"BEFORE {operation} ON template_extraction_span WHEN EXISTS ("
                "SELECT 1 FROM template_extraction_span s "
                "JOIN template_layout_node existing_node ON existing_node.node_id=s.node_id "
                "JOIN template_layout_node new_node ON new_node.node_id=NEW.node_id "
                "WHERE s.node_id!=NEW.node_id AND existing_node.worksheet_id=new_node.worksheet_id "
                "AND existing_node.template_version_id=new_node.template_version_id "
                "AND s.source_column_index=NEW.source_column_index "
                f"{exclude}AND NOT (s.end_row<NEW.start_row OR s.start_row>NEW.end_row)) "
                "BEGIN SELECT RAISE(ABORT,'TEMPLATE_SPAN_OWNERSHIP_OVERLAP'); END"
            )

        connection.exec_driver_sql(
            "CREATE TRIGGER IF NOT EXISTS trg_template_body_range_update_guard "
            "BEFORE UPDATE ON template_node_range WHEN OLD.range_role='BODY' AND EXISTS ("
            "SELECT 1 FROM template_extraction_span s WHERE s.node_id=OLD.node_id AND NOT ("
            "(NEW.range_role='BODY' AND NEW.node_id=s.node_id AND NEW.min_row<=s.start_row AND NEW.max_row>=s.end_row "
            "AND NEW.min_column<=s.source_column_index AND NEW.max_column>=s.source_column_index) OR EXISTS ("
            "SELECT 1 FROM template_node_range r WHERE r.range_id!=OLD.range_id AND r.node_id=s.node_id "
            "AND r.range_role='BODY' AND r.min_row<=s.start_row AND r.max_row>=s.end_row "
            "AND r.min_column<=s.source_column_index AND r.max_column>=s.source_column_index))) "
            "BEGIN SELECT RAISE(ABORT,'TEMPLATE_SPAN_BODY_INVALID'); END"
        )
        connection.exec_driver_sql(
            "CREATE TRIGGER IF NOT EXISTS trg_template_body_range_delete_guard "
            "BEFORE DELETE ON template_node_range WHEN OLD.range_role='BODY' AND EXISTS ("
            "SELECT 1 FROM template_extraction_span s WHERE s.node_id=OLD.node_id AND NOT EXISTS ("
            "SELECT 1 FROM template_node_range r WHERE r.range_id!=OLD.range_id AND r.node_id=s.node_id "
            "AND r.range_role='BODY' AND r.min_row<=s.start_row AND r.max_row>=s.end_row "
            "AND r.min_column<=s.source_column_index AND r.max_column>=s.source_column_index)) "
            "BEGIN SELECT RAISE(ABORT,'TEMPLATE_SPAN_BODY_INVALID'); END"
        )

        for operation in ("UPDATE", "DELETE"):
            mutation = ("((NEW.node_id=OLD.node_id AND NEW.source_column_index=OLD.source_column_index) OR EXISTS ("
                        "SELECT 1 FROM template_column_slot replacement WHERE replacement.node_id=OLD.node_id "
                        "AND replacement.source_column_index=OLD.source_column_index "
                        "AND replacement.column_slot_id!=OLD.column_slot_id))" if operation == "UPDATE"
                        else "EXISTS (SELECT 1 FROM template_column_slot replacement WHERE replacement.node_id=OLD.node_id "
                             "AND replacement.source_column_index=OLD.source_column_index "
                             "AND replacement.column_slot_id!=OLD.column_slot_id)")
            connection.exec_driver_sql(
                f"CREATE TRIGGER IF NOT EXISTS trg_template_slot_span_{operation.lower()}_guard "
                f"BEFORE {operation} ON template_column_slot WHEN EXISTS ("
                "SELECT 1 FROM template_extraction_span s WHERE s.source_column_index=OLD.source_column_index AND ("
                "s.node_id=OLD.node_id OR EXISTS (SELECT 1 FROM template_header_binding b "
                "JOIN template_layout_node child ON child.node_id=b.node_id "
                "WHERE b.binding_mode='INHERIT' AND b.source_node_id=OLD.node_id AND child.node_id=s.node_id)) "
                f"AND NOT {mutation}) "
                "BEGIN SELECT RAISE(ABORT,'TEMPLATE_SPAN_SLOT_INVALID'); END"
            )

        connection.exec_driver_sql(
            "CREATE TRIGGER IF NOT EXISTS trg_template_header_binding_update_guard "
            "BEFORE UPDATE ON template_header_binding WHEN EXISTS ("
            "SELECT 1 FROM template_extraction_span s JOIN template_layout_node n ON n.node_id=NEW.node_id "
            "WHERE s.node_id=NEW.node_id AND NOT ("
            "(NEW.binding_mode='OWN' AND NEW.source_node_id IS NULL AND EXISTS ("
            "SELECT 1 FROM template_column_slot c WHERE c.node_id=NEW.node_id AND c.source_column_index=s.source_column_index)) OR "
            "(NEW.binding_mode='INHERIT' AND n.node_kind='SUBTABLE' AND n.parent_node_id=NEW.source_node_id AND EXISTS ("
            "SELECT 1 FROM template_column_slot c WHERE c.node_id=NEW.source_node_id AND c.source_column_index=s.source_column_index)))) "
            "BEGIN SELECT RAISE(ABORT,'TEMPLATE_SPAN_SLOT_INVALID'); END"
        )
        connection.exec_driver_sql(
            "CREATE TRIGGER IF NOT EXISTS trg_template_header_binding_delete_guard "
            "BEFORE DELETE ON template_header_binding WHEN EXISTS ("
            "SELECT 1 FROM template_extraction_span s WHERE s.node_id=OLD.node_id) "
            "BEGIN SELECT RAISE(ABORT,'TEMPLATE_SPAN_SLOT_INVALID'); END"
        )

def _apply_canonical_jalali_excel_schema_connection(connection: Connection) -> None:
    if "companies" in set(inspect(connection).get_table_names()):
        duplicate_tickers = connection.execute(text(
            "SELECT COUNT(*) FROM (SELECT ticker FROM companies GROUP BY ticker HAVING COUNT(*) > 1)"
        )).scalar_one()
        duplicate_symbols = connection.execute(text(
            "SELECT COUNT(*) FROM (SELECT codal_symbol FROM companies WHERE codal_symbol IS NOT NULL GROUP BY codal_symbol HAVING COUNT(*) > 1)"
        )).scalar_one()
        if duplicate_tickers or duplicate_symbols:
            raise RuntimeError("Cannot enforce unique company symbols: duplicate legacy values require explicit resolution.")
        connection.execute(text("CREATE UNIQUE INDEX IF NOT EXISTS uq_company_ticker ON companies(ticker)"))
        connection.execute(text("CREATE UNIQUE INDEX IF NOT EXISTS uq_company_codal_symbol ON companies(codal_symbol) WHERE codal_symbol IS NOT NULL"))
    connection.execute(text(
        "CREATE TABLE IF NOT EXISTS canonical_approvals ("
        "approval_id INTEGER PRIMARY KEY, approval_ref VARCHAR(200) NOT NULL UNIQUE, "
        "approval_kind VARCHAR(40) NOT NULL, external_identity VARCHAR(200) NOT NULL, "
        "is_active BOOLEAN NOT NULL DEFAULT 1, "
        "CONSTRAINT uq_canonical_approval_identity UNIQUE(approval_kind, external_identity, approval_ref))"
    ))
    tables = [
        "canonical_identity_bindings", "canonical_reports", "canonical_report_versions",
        "canonical_company_fiscal_calendars", "canonical_ingestion_audits",
        "canonical_financial_periods", "canonical_dimension_sets",
        "canonical_dimension_members", "canonical_financial_facts", "canonical_fact_provenance",
    ]
    Base.metadata.create_all(bind=connection, tables=[Base.metadata.tables[name] for name in tables])


def _apply_market_fx_approval_scope_schema_connection(connection: Connection) -> None:
    """CHANGE-010: EXCHANGE_CENTER, Jalali natural keys, and approval scopes."""
    if connection.dialect.name != "sqlite":
        raise RuntimeError("Migration 10 currently supports the repository's SQLite schema only.")
    tables = set(inspect(connection).get_table_names())
    required = {"market_daily", "fx_rates", "fx_conversion_rules", "canonical_approvals", "canonical_fact_provenance"}
    if not required.issubset(tables):
        raise RuntimeError("Migration 10 requires the completed v9 canonical/Market/FX schema.")

    if True:
        duplicate_market = connection.execute(text(
            "SELECT COUNT(*) FROM (SELECT company_id, jalali_year, jalali_month, jalali_day "
            "FROM market_daily WHERE jalali_year IS NOT NULL AND jalali_month IS NOT NULL AND jalali_day IS NOT NULL "
            "GROUP BY company_id, jalali_year, jalali_month, jalali_day HAVING COUNT(*) > 1)"
        )).scalar_one()
        duplicate_fx = connection.execute(text(
            "SELECT COUNT(*) FROM (SELECT jalali_year, jalali_month, jalali_day, currency_from, currency_to, rate_type "
            "FROM fx_rates WHERE jalali_year IS NOT NULL AND jalali_month IS NOT NULL AND jalali_day IS NOT NULL "
            "GROUP BY jalali_year, jalali_month, jalali_day, currency_from, currency_to, rate_type HAVING COUNT(*) > 1)"
        )).scalar_one()
        if duplicate_market or duplicate_fx:
            raise RuntimeError("Cannot enforce Jalali uniqueness: duplicate MarketDaily or FX natural keys exist.")
        for table_name in ("market_daily", "fx_rates"):
            partial = connection.execute(text(
                f'SELECT COUNT(*) FROM "{table_name}" WHERE '
                "(jalali_year IS NOT NULL OR jalali_month IS NOT NULL OR jalali_day IS NOT NULL) AND "
                "(jalali_year IS NULL OR jalali_month IS NULL OR jalali_day IS NULL)"
            )).scalar_one()
            if partial:
                raise RuntimeError(f"Cannot enforce Jalali identity completeness: partial date exists in {table_name}.")

        _sqlite_rebuild_rate_type_check(connection, "fx_rates")
        _sqlite_rebuild_rate_type_check(connection, "fx_conversion_rules")
        approval_columns = {item["name"] for item in inspect(connection).get_columns("canonical_approvals")}
        if "scope_json" not in approval_columns:
            connection.exec_driver_sql("ALTER TABLE canonical_approvals ADD COLUMN scope_json TEXT NOT NULL DEFAULT '{}'")
        provenance_columns = {item["name"] for item in inspect(connection).get_columns("canonical_fact_provenance")}
        if "source_token" not in provenance_columns:
            connection.exec_driver_sql("ALTER TABLE canonical_fact_provenance ADD COLUMN source_token TEXT NULL")

        connection.exec_driver_sql(
            "CREATE UNIQUE INDEX IF NOT EXISTS uq_market_daily_jalali_identity "
            "ON market_daily(company_id, jalali_year, jalali_month, jalali_day) "
            "WHERE jalali_year IS NOT NULL AND jalali_month IS NOT NULL AND jalali_day IS NOT NULL"
        )
        connection.exec_driver_sql(
            "CREATE UNIQUE INDEX IF NOT EXISTS uq_fx_jalali_identity "
            "ON fx_rates(jalali_year, jalali_month, jalali_day, currency_from, currency_to, rate_type) "
            "WHERE jalali_year IS NOT NULL AND jalali_month IS NOT NULL AND jalali_day IS NOT NULL"
        )
        for table_name, prefix in (("market_daily", "market"), ("fx_rates", "fx")):
            for operation in ("INSERT", "UPDATE"):
                trigger = f"trg_{prefix}_jalali_identity_{operation.lower()}_complete"
                connection.exec_driver_sql(
                    f'CREATE TRIGGER IF NOT EXISTS "{trigger}" BEFORE {operation} ON "{table_name}" '
                    "WHEN (NEW.jalali_year IS NULL AND (NEW.jalali_month IS NOT NULL OR NEW.jalali_day IS NOT NULL)) "
                    "OR (NEW.jalali_month IS NULL AND (NEW.jalali_year IS NOT NULL OR NEW.jalali_day IS NOT NULL)) "
                    "OR (NEW.jalali_day IS NULL AND (NEW.jalali_year IS NOT NULL OR NEW.jalali_month IS NOT NULL)) "
                    "BEGIN SELECT RAISE(ABORT, 'JALALI_IDENTITY_INCOMPLETE'); END"
                )


def _apply_valid_jalali_and_derived_input_guards_connection(connection: Connection) -> None:
    """CHANGE-012: enforce source-input uniqueness and real Jalali dates in SQLite."""
    if connection.dialect.name != "sqlite":
        raise RuntimeError("Migration 12 currently supports SQLite only.")

    required = {
        "derived_financial_fact_inputs": {
            "derived_fact_id", "normalized_fact_id", "derived_input_fact_id", "input_role",
        },
        "market_daily": {"jalali_year", "jalali_month", "jalali_day"},
        "fx_rates": {"jalali_year", "jalali_month", "jalali_day"},
        "canonical_financial_periods": {
            "start_year", "start_month", "start_day", "end_year", "end_month", "end_day",
        },
        "canonical_share_observations": {
            "effective_jalali_year", "effective_jalali_month", "effective_jalali_day",
        },
        "company_software_lifecycle": {
            "software_use_start_jalali_year", "software_use_start_jalali_month",
            "software_use_start_jalali_day",
        },
    }
    inspector = inspect(connection)
    tables = set(inspector.get_table_names())
    missing_tables = set(required) - tables
    if missing_tables:
        raise RuntimeError(
            "Migration 12 requires v11 tables; missing: " + ", ".join(sorted(missing_tables))
        )
    for table, expected in required.items():
        actual = {column["name"] for column in inspector.get_columns(table)}
        if not expected.issubset(actual):
            raise RuntimeError(
                f"Migration 12 found an incompatible {table} schema; missing columns: "
                + ", ".join(sorted(expected - actual))
            )

    date_specs = (
        ("market_daily", ("jalali_year", "jalali_month", "jalali_day"), True),
        ("fx_rates", ("jalali_year", "jalali_month", "jalali_day"), True),
        ("canonical_financial_periods", ("start_year", "start_month", "start_day"), False),
        ("canonical_financial_periods", ("end_year", "end_month", "end_day"), False),
        ("canonical_share_observations", ("effective_jalali_year", "effective_jalali_month", "effective_jalali_day"), False),
        ("company_software_lifecycle", ("software_use_start_jalali_year", "software_use_start_jalali_month", "software_use_start_jalali_day"), False),
    )

    if True:
        for source_column in ("normalized_fact_id", "derived_input_fact_id"):
            role = source_column
            duplicates = connection.execute(text(
                "SELECT 1 FROM derived_financial_fact_inputs "
                f"WHERE {source_column} IS NOT NULL GROUP BY derived_fact_id, {source_column}, input_role "
                "HAVING COUNT(*) > 1 LIMIT 1"
            )).first()
            if duplicates:
                raise RuntimeError(
                    f"Migration 12 cannot enforce {role} uniqueness: duplicate existing inputs "
                    "require explicit resolution; no rows were changed."
                )

        for table, columns, optional in date_specs:
            year, month, day = columns
            valid = _sqlite_jalali_date_valid(f'"{year}"', f'"{month}"', f'"{day}"')
            if optional:
                incomplete = (
                    f'("{year}" IS NULL OR "{month}" IS NULL OR "{day}" IS NULL) AND '
                    f'NOT ("{year}" IS NULL AND "{month}" IS NULL AND "{day}" IS NULL)'
                )
                invalid = f"({incomplete} OR NOT ({valid}))"
                where = f'("{year}" IS NOT NULL OR "{month}" IS NOT NULL OR "{day}" IS NOT NULL) AND {invalid}'
            else:
                where = f"NOT {valid}"
            if connection.execute(text(f'SELECT 1 FROM "{table}" WHERE {where} LIMIT 1')).first():
                raise RuntimeError(
                    f"Migration 12 found invalid or incomplete Jalali date data in {table}; "
                    "resolve it explicitly before migration; no rows were changed."
                )

        periods = connection.execute(text(
            "SELECT 1 FROM canonical_financial_periods WHERE "
            "(start_year, start_month, start_day) > (end_year, end_month, end_day) LIMIT 1"
        )).first()
        if periods:
            raise RuntimeError(
                "Migration 12 found a canonical period whose Jalali start follows its end; "
                "no rows were changed."
            )

        connection.exec_driver_sql(
            "CREATE UNIQUE INDEX IF NOT EXISTS uq_derived_input_normalized_source_role "
            "ON derived_financial_fact_inputs(derived_fact_id, normalized_fact_id, input_role) "
            "WHERE normalized_fact_id IS NOT NULL"
        )
        connection.exec_driver_sql(
            "CREATE UNIQUE INDEX IF NOT EXISTS uq_derived_input_derived_source_role "
            "ON derived_financial_fact_inputs(derived_fact_id, derived_input_fact_id, input_role) "
            "WHERE derived_input_fact_id IS NOT NULL"
        )

        # Optional Market/FX tuples may be wholly absent; partial tuples are invalid.
        for table, prefix, cols in (
            ("market_daily", "market", ("jalali_year", "jalali_month", "jalali_day")),
            ("fx_rates", "fx", ("jalali_year", "jalali_month", "jalali_day")),
            ("canonical_financial_periods", "canonical_period_start", ("start_year", "start_month", "start_day")),
            ("canonical_financial_periods", "canonical_period_end", ("end_year", "end_month", "end_day")),
            ("canonical_share_observations", "share_effective", ("effective_jalali_year", "effective_jalali_month", "effective_jalali_day")),
            ("company_software_lifecycle", "software_use_start", ("software_use_start_jalali_year", "software_use_start_jalali_month", "software_use_start_jalali_day")),
        ):
            y, m, d = (f'NEW."{column}"' for column in cols)
            valid = _sqlite_jalali_date_valid(y, m, d)
            trigger_when = f"NOT ({valid})"
            if table in {"market_daily", "fx_rates"}:
                trigger_when = (
                    f"NOT ({y} IS NULL AND {m} IS NULL AND {d} IS NULL) AND NOT ({valid})"
                )
            for operation in ("INSERT", "UPDATE"):
                trigger = f"trg_{prefix}_jalali_valid_{operation.lower()}"
                connection.exec_driver_sql(
                    f'CREATE TRIGGER IF NOT EXISTS "{trigger}" BEFORE {operation} ON "{table}" '
                    f"WHEN {trigger_when} BEGIN SELECT RAISE(ABORT, 'INVALID_JALALI_DATE'); END"
                )

        connection.exec_driver_sql(
            "CREATE TRIGGER IF NOT EXISTS trg_canonical_period_date_order_insert "
            "BEFORE INSERT ON canonical_financial_periods WHEN "
            "(NEW.start_year, NEW.start_month, NEW.start_day) > (NEW.end_year, NEW.end_month, NEW.end_day) "
            "BEGIN SELECT RAISE(ABORT, 'INVALID_JALALI_PERIOD_ORDER'); END"
        )
        connection.exec_driver_sql(
            "CREATE TRIGGER IF NOT EXISTS trg_canonical_period_date_order_update "
            "BEFORE UPDATE ON canonical_financial_periods WHEN "
            "(NEW.start_year, NEW.start_month, NEW.start_day) > (NEW.end_year, NEW.end_month, NEW.end_day) "
            "BEGIN SELECT RAISE(ABORT, 'INVALID_JALALI_PERIOD_ORDER'); END"
        )


def _apply_company_report_template_catalog_connection(connection: Connection) -> None:
    """Add the normalized, BANK-only Excel template catalog atomically."""
    if connection.dialect.name != "sqlite":
        raise RuntimeError("Template catalog migration currently supports SQLite only.")
    from src.models.template_catalog import (
        CanonicalReportType, CompanyTableTemplate, CompanyTableTemplateVersion,
        TemplateWorksheet, TemplateLayoutNode, TemplateNodeRange,
        TemplateHeaderBinding, TemplateHeaderCell, TemplateColumnSlot, TemplateExtractionSpan,
    )
    tables = [CanonicalReportType.__table__, CompanyTableTemplate.__table__,
              CompanyTableTemplateVersion.__table__, TemplateWorksheet.__table__,
              TemplateLayoutNode.__table__, TemplateNodeRange.__table__,
              TemplateHeaderBinding.__table__, TemplateHeaderCell.__table__,
              TemplateColumnSlot.__table__, TemplateExtractionSpan.__table__]
    if True:
        # sqlite3's legacy transaction mode does not implicitly BEGIN for DDL.
        # Start the physical transaction before the first schema statement.
        # Outer migration owns the transaction.
        existing = {row[0] for row in connection.exec_driver_sql(
            "SELECT name FROM sqlite_master WHERE type='table'").all()}
        if "canonical_reports" in existing:
            invalid = connection.exec_driver_sql(
                "SELECT DISTINCT report_type_id FROM canonical_reports "
                "WHERE report_type_id NOT IN ('MONTHLY_ACTIVITY','PERIODIC_FINANCIAL') LIMIT 1"
            ).first()
            if invalid:
                raise RuntimeError("TEMPLATE_CATALOG_PREFLIGHT_UNSUPPORTED_REPORT_TYPE")
        Base.metadata.create_all(bind=connection, tables=tables)
        connection.exec_driver_sql(
            "INSERT OR IGNORE INTO canonical_report_types(report_type_id,display_name) VALUES "
            "('MONTHLY_ACTIVITY','Monthly activity'),('PERIODIC_FINANCIAL','Periodic financial')"
        )
        columns = {row[1] for row in connection.exec_driver_sql(
            "PRAGMA table_info(canonical_report_versions)").all()}
        if "template_version_id" not in columns:
            connection.exec_driver_sql(
                "ALTER TABLE canonical_report_versions ADD COLUMN template_version_id INTEGER "
                "REFERENCES company_table_template_version(template_version_id) ON DELETE RESTRICT"
            )
        for operation in ("INSERT", "UPDATE"):
            connection.exec_driver_sql(
                f"CREATE TRIGGER IF NOT EXISTS trg_canonical_report_type_{operation.lower()} "
                f"BEFORE {operation} ON canonical_reports WHEN NOT EXISTS "
                "(SELECT 1 FROM canonical_report_types WHERE report_type_id=NEW.report_type_id) "
                "BEGIN SELECT RAISE(ABORT, 'CANONICAL_REPORT_TYPE_UNSUPPORTED'); END"
            )
        connection.exec_driver_sql(
            "CREATE TRIGGER IF NOT EXISTS trg_template_identity_immutable "
            "BEFORE UPDATE ON company_table_template BEGIN SELECT RAISE(ABORT,'TEMPLATE_IDENTITY_IMMUTABLE'); END"
        )
        connection.exec_driver_sql(
            "CREATE TRIGGER IF NOT EXISTS trg_template_identity_delete_guard "
            "BEFORE DELETE ON company_table_template BEGIN SELECT RAISE(ABORT,'TEMPLATE_IDENTITY_IMMUTABLE'); END"
        )
        connection.exec_driver_sql(
            "CREATE TRIGGER IF NOT EXISTS trg_canonical_report_type_delete_guard "
            "BEFORE DELETE ON canonical_report_types BEGIN SELECT RAISE(ABORT,'CANONICAL_REPORT_TYPE_IMMUTABLE'); END"
        )
        connection.exec_driver_sql(
            "CREATE TRIGGER IF NOT EXISTS trg_canonical_report_type_update_guard "
            "BEFORE UPDATE ON canonical_report_types BEGIN SELECT RAISE(ABORT,'CANONICAL_REPORT_TYPE_IMMUTABLE'); END"
        )
        connection.exec_driver_sql(
            "CREATE TRIGGER IF NOT EXISTS trg_template_version_delete_guard "
            "BEFORE DELETE ON company_table_template_version BEGIN SELECT RAISE(ABORT,'TEMPLATE_VERSION_IMMUTABLE'); END"
        )
        connection.exec_driver_sql(
            "CREATE TRIGGER IF NOT EXISTS trg_template_version_immutable "
            "BEFORE UPDATE ON company_table_template_version WHEN "
            "OLD.template_id!=NEW.template_id OR OLD.version_number!=NEW.version_number OR "
            "OLD.version_label!=NEW.version_label OR OLD.source_workbook_sha256!=NEW.source_workbook_sha256 OR "
            "OLD.template_sha256!=NEW.template_sha256 OR OLD.template_schema_version!=NEW.template_schema_version OR "
            "OLD.created_at!=NEW.created_at OR OLD.created_by!=NEW.created_by OR "
            "OLD.supersedes_version_id IS NOT NEW.supersedes_version_id OR "
            "(OLD.status IN ('APPROVED','RETIRED') AND (OLD.approved_at IS NOT NEW.approved_at OR OLD.approved_by IS NOT NEW.approved_by OR OLD.approval_ref IS NOT NEW.approval_ref)) OR "
            "(OLD.status='RETIRED' AND (OLD.retired_at IS NOT NEW.retired_at OR OLD.retired_by IS NOT NEW.retired_by)) "
            "BEGIN SELECT RAISE(ABORT,'TEMPLATE_VERSION_IMMUTABLE'); END"
        )
        connection.exec_driver_sql(
            "CREATE TRIGGER IF NOT EXISTS trg_template_version_lifecycle_transition "
            "BEFORE UPDATE ON company_table_template_version WHEN NOT "
            "((OLD.status='DRAFT' AND NEW.status IN ('APPROVED','RETIRED')) OR "
            "(OLD.status='APPROVED' AND NEW.status='RETIRED')) "
            "BEGIN SELECT RAISE(ABORT,'TEMPLATE_LIFECYCLE_TRANSITION_INVALID'); END"
        )
        connection.exec_driver_sql(
            "CREATE TRIGGER IF NOT EXISTS trg_template_version_approval_guard "
            "BEFORE UPDATE ON company_table_template_version WHEN OLD.status='DRAFT' AND NEW.status='APPROVED' AND NOT EXISTS ("
            "SELECT 1 FROM canonical_approvals a JOIN company_table_template t ON t.template_id=NEW.template_id "
            "JOIN companies c ON c.company_id=t.company_id "
            "JOIN canonical_identity_bindings b ON b.internal_id=c.company_id AND b.identity_kind='company' AND b.is_active=1 "
            "WHERE a.approval_ref=NEW.approval_ref "
            "AND a.approval_kind='template' AND a.is_active=1 "
            "AND a.external_identity=(NEW.template_id || ':' || NEW.version_label || ':' || NEW.template_sha256) "
            "AND json_extract(a.scope_json,'$.company_id')=b.external_identity "
            "AND json_extract(a.scope_json,'$.report_type_id')=t.report_type_id "
            "AND json_extract(a.scope_json,'$.template_id')=NEW.template_id "
            "AND json_extract(a.scope_json,'$.template_version')=NEW.version_label "
            "AND lower(json_extract(a.scope_json,'$.template_sha256'))=lower(NEW.template_sha256)) "
            "BEGIN SELECT RAISE(ABORT,'TEMPLATE_APPROVAL_INVALID'); END"
        )
        connection.exec_driver_sql(
            "CREATE TRIGGER IF NOT EXISTS trg_template_supersedes_insert_guard "
            "BEFORE INSERT ON company_table_template_version WHEN "
            "(NOT EXISTS (SELECT 1 FROM company_table_template_version p WHERE p.template_id=NEW.template_id) AND "
            "(NEW.version_number!=1 OR NEW.supersedes_version_id IS NOT NULL)) OR "
            "(EXISTS (SELECT 1 FROM company_table_template_version p WHERE p.template_id=NEW.template_id) AND "
            "(NEW.supersedes_version_id IS NULL OR NEW.version_number != (SELECT max(p.version_number)+1 FROM company_table_template_version p WHERE p.template_id=NEW.template_id))) OR "
            "(NEW.supersedes_version_id IS NOT NULL AND NOT EXISTS "
            "(SELECT 1 FROM company_table_template_version p WHERE p.template_version_id=NEW.supersedes_version_id "
            "AND p.template_id=NEW.template_id AND p.status!='DRAFT' AND p.version_number<NEW.version_number)) "
            "BEGIN SELECT RAISE(ABORT,'TEMPLATE_SUPERSESSION_INVALID'); END"
        )
        for operation in ("INSERT", "UPDATE"):
            connection.exec_driver_sql(
                f"CREATE TRIGGER IF NOT EXISTS trg_template_node_parent_{operation.lower()} "
                f"BEFORE {operation} ON template_layout_node WHEN NEW.parent_node_id IS NOT NULL AND NOT EXISTS ("
                "SELECT 1 FROM template_layout_node p WHERE p.node_id=NEW.parent_node_id "
                "AND p.worksheet_id=NEW.worksheet_id AND p.template_version_id=NEW.template_version_id "
                "AND p.node_kind='TABLE' AND NEW.node_kind='SUBTABLE' "
                "AND NEW.min_row>=p.min_row AND NEW.max_row<=p.max_row "
                "AND NEW.min_column>=p.min_column AND NEW.max_column<=p.max_column) "
                "BEGIN SELECT RAISE(ABORT,'TEMPLATE_NODE_PARENT_INVALID'); END"
            )
        for operation in ("INSERT", "UPDATE"):
            connection.exec_driver_sql(
                f"CREATE TRIGGER IF NOT EXISTS trg_template_header_binding_{operation.lower()} "
                f"BEFORE {operation} ON template_header_binding WHEN NEW.binding_mode='INHERIT' AND (NOT EXISTS ("
                "SELECT 1 FROM template_layout_node n JOIN template_layout_node p "
                "ON p.node_id=n.parent_node_id WHERE n.node_id=NEW.node_id "
                "AND n.node_kind='SUBTABLE' AND p.node_kind='TABLE' "
                "AND NEW.source_node_id=p.node_id) OR "
                "EXISTS (SELECT 1 FROM template_node_range r WHERE r.node_id=NEW.node_id AND r.range_role='HEADER') OR "
                "EXISTS (SELECT 1 FROM template_column_slot c WHERE c.node_id=NEW.node_id)) "
                "BEGIN SELECT RAISE(ABORT,'TEMPLATE_HEADER_INHERITANCE_INVALID'); END"
            )
        for table, condition in (
            ("template_node_range", "NEW.range_role='HEADER'"),
            ("template_column_slot", "1=1"),
        ):
            for operation in ("INSERT", "UPDATE"):
                connection.exec_driver_sql(
                    f"CREATE TRIGGER IF NOT EXISTS trg_{table}_no_local_inherited_{operation.lower()} "
                    f"BEFORE {operation} ON {table} WHEN {condition} AND EXISTS ("
                    "SELECT 1 FROM template_header_binding b WHERE b.node_id=NEW.node_id "
                    "AND b.binding_mode='INHERIT') "
                    "BEGIN SELECT RAISE(ABORT,'TEMPLATE_HEADER_INHERITANCE_INVALID'); END"
                )
        for table, lookup in (
            ("template_worksheet", "SELECT 1 FROM company_table_template_version v WHERE v.template_version_id=NEW.template_version_id AND v.status!='DRAFT'"),
            ("template_layout_node", "SELECT 1 FROM company_table_template_version v WHERE v.template_version_id=NEW.template_version_id AND v.status!='DRAFT'"),
            ("template_node_range", "SELECT 1 FROM template_layout_node n JOIN company_table_template_version v ON v.template_version_id=n.template_version_id WHERE n.node_id=NEW.node_id AND v.status!='DRAFT'"),
            ("template_header_binding", "SELECT 1 FROM template_layout_node n JOIN company_table_template_version v ON v.template_version_id=n.template_version_id WHERE n.node_id=NEW.node_id AND v.status!='DRAFT'"),
            ("template_header_cell", "SELECT 1 FROM template_layout_node n JOIN company_table_template_version v ON v.template_version_id=n.template_version_id WHERE n.node_id=NEW.node_id AND v.status!='DRAFT'"),
            ("template_column_slot", "SELECT 1 FROM template_layout_node n JOIN company_table_template_version v ON v.template_version_id=n.template_version_id WHERE n.node_id=NEW.node_id AND v.status!='DRAFT'"),
            ("template_extraction_span", "SELECT 1 FROM template_layout_node n JOIN company_table_template_version v ON v.template_version_id=n.template_version_id WHERE n.node_id=NEW.node_id AND v.status!='DRAFT'"),
        ):
            for operation in ("INSERT", "UPDATE", "DELETE"):
                ref = "OLD" if operation == "DELETE" else "NEW"
                predicate = lookup.replace("NEW.", f"{ref}.")
                when = f"EXISTS ({predicate})"
                if operation == "UPDATE":
                    when += f" OR EXISTS ({lookup.replace('NEW.', 'OLD.')})"
                connection.exec_driver_sql(
                    f"CREATE TRIGGER IF NOT EXISTS trg_{table}_draft_only_{operation.lower()} "
                    f"BEFORE {operation} ON {table} WHEN {when} "
                    f"BEGIN SELECT RAISE(ABORT,'TEMPLATE_LAYOUT_IMMUTABLE'); END"
                )


def _apply_canonical_value_conversion_policy_connection(connection: Connection) -> None:
    """CHANGE-016: persist the exact normalization policy used for each fact.

    Existing canonical rows are intentionally left NULL: their stored values
    cannot safely be inferred or rewritten. The Canonical Forecast reader
    rejects those rows until they are explicitly re-ingested under this policy.
    """
    if connection.dialect.name != "sqlite":
        raise RuntimeError("Migration 16 currently supports SQLite only.")
    required = {"canonical_financial_facts", "financial_metrics"}
    tables = set(inspect(connection).get_table_names())
    if not required.issubset(tables):
        raise RuntimeError("CANONICAL_VALUE_CONVERSION_SCHEMA_INCOMPLETE")
    _add_column_if_missing_on_connection(
        connection, "canonical_financial_facts", "value_conversion_policy",
        "VARCHAR(60)",
    )
    # Preserve historical NULL markers, but prevent any new or updated fact
    # from entering storage without a policy consistent with its Metric type.
    monetary = "BANK_MONETARY_MILLION_RIAL_TO_RIAL_V1"
    non_monetary = "BANK_NON_MONETARY_NO_SCALE_V1"
    non_monetary_types = "'PER_SHARE_IRR','PERCENTAGE','SHARES','SHARE_COUNT','COUNT','TRADE_COUNT'"
    if True:
        for operation in ("INSERT", "UPDATE"):
            trigger = f"trg_canonical_fact_conversion_policy_{operation.lower()}"
            connection.exec_driver_sql(
                f'CREATE TRIGGER IF NOT EXISTS "{trigger}" BEFORE {operation} '
                "ON canonical_financial_facts WHEN NOT EXISTS ("
                "SELECT 1 FROM financial_metrics m WHERE m.metric_id=NEW.metric_id AND ("
                f"(m.value_type='CURRENCY_IRR' AND NEW.value_conversion_policy='{monetary}') OR "
                f"(m.value_type IN ({non_monetary_types}) AND NEW.value_conversion_policy='{non_monetary}'))"
                ") BEGIN SELECT RAISE(ABORT, 'CANONICAL_VALUE_CONVERSION_POLICY_INVALID'); END"
            )


def _apply_nullable_integrity_guards_connection(connection: Connection) -> None:
    """Reject the six nullable CHECK combinations that SQLite treats as UNKNOWN."""
    if connection.dialect.name != "sqlite":
        raise RuntimeError("Migration nullable_integrity_guards currently supports SQLite only.")
    violations = (
        ("canonical_financial_periods", "temporal_type='INSTANT' AND months_length IS NULL", "INSTANT_MONTHS_LENGTH"),
        ("canonical_financial_facts", "temporal_type='DURATION' AND duration_basis IS NULL", "DURATION_BASIS"),
        ("canonical_financial_facts", "value_state='ZERO_FALLBACK' AND value_integer IS NULL", "ZERO_FALLBACK_VALUE"),
        ("company_table_template", "scope_type='INDUSTRY' AND industry_code IS NULL", "INDUSTRY_SCOPE_CODE"),
        ("company_table_template_version", "status='APPROVED' AND approved_by IS NULL", "APPROVED_ACTOR"),
        ("company_table_template_version", "status='RETIRED' AND retired_by IS NULL", "RETIRED_ACTOR"),
    )
    guard_specs = (
        ("canonical_financial_periods", ("NEW.temporal_type='INSTANT'", "NEW.months_length IS NULL"), "INSTANT_MONTHS_LENGTH"),
        ("canonical_financial_facts", ("NEW.temporal_type='DURATION'", "NEW.duration_basis IS NULL"), "DURATION_BASIS"),
        ("canonical_financial_facts", ("NEW.value_state='ZERO_FALLBACK'", "NEW.value_integer IS NULL"), "ZERO_FALLBACK_VALUE"),
        ("company_table_template", ("NEW.scope_type='INDUSTRY'", "NEW.industry_code IS NULL"), "INDUSTRY_SCOPE_CODE"),
        ("company_table_template_version", ("NEW.status='APPROVED'", "NEW.approved_by IS NULL"), "APPROVED_ACTOR"),
        ("company_table_template_version", ("NEW.status='RETIRED'", "NEW.retired_by IS NULL"), "RETIRED_ACTOR"),
    )
    required = {table for table, _predicate, _code in violations}
    inspector = inspect(connection)
    tables = set(inspector.get_table_names())
    missing = required - tables
    if missing:
        raise RuntimeError(
            "NULL integrity migration requires tables: " + ", ".join(sorted(missing))
        )
    for table in required:
        columns = {column["name"] for column in inspector.get_columns(table)}
        expected = {
            "canonical_financial_periods": {"temporal_type", "months_length"},
            "canonical_financial_facts": {"temporal_type", "duration_basis", "value_state", "value_integer"},
            "company_table_template": {"scope_type", "industry_code"},
            "company_table_template_version": {"status", "approved_by", "retired_by"},
        }[table]
        if not expected.issubset(columns):
            raise RuntimeError(
                f"NULL integrity migration found incompatible {table} columns; "
                "no guards were installed."
            )

    def trigger_ddl(table: str, operation: str, predicate_parts: tuple[str, ...], code: str) -> tuple[str, str]:
        name = f"trg_f02_{code.lower()}_{operation.lower()}"
        when = " AND ".join(predicate_parts)
        ddl = (
            f'CREATE TRIGGER "{name}" BEFORE {operation} ON "{table}" '
            f"WHEN {when} BEGIN SELECT RAISE(ABORT, 'F02_{code}_REQUIRED'); END"
        )
        return name, ddl

    expected_triggers = {
        name: ddl
        for table, predicate_parts, code in guard_specs
        for operation in ("INSERT", "UPDATE")
        for name, ddl in (trigger_ddl(table, operation, predicate_parts, code),)
    }

    def normalized_sql(value: str) -> str:
        return " ".join(value.strip().rstrip(";").split()).casefold()

    if True:
        # A pre-existing object with a migration-owned name must be the exact
        # guard this migration owns. IF NOT EXISTS alone would silently accept
        # a stale or hostile trigger and report success with an absent guard.
        existing = dict(connection.execute(text(
            "SELECT name, sql FROM sqlite_master WHERE type='trigger' "
            "AND name LIKE 'trg_f02_%'"
        )).all())
        for name, ddl in expected_triggers.items():
            if name in existing and normalized_sql(existing[name]) != normalized_sql(ddl):
                raise RuntimeError(
                    f"NULL integrity migration found conflicting reserved trigger {name}; "
                    "no guards were installed."
                )

        for table, predicate, code in violations:
            if connection.execute(
                text(f'SELECT 1 FROM "{table}" WHERE {predicate} LIMIT 1')
            ).first():
                raise RuntimeError(
                    f"NULL integrity migration found existing {code} violation in {table}; "
                    "resolve it explicitly; no rows were changed or guards installed."
                )

        for name, ddl in expected_triggers.items():
            if name not in existing:
                connection.exec_driver_sql(ddl)


def _apply_remove_forecast_output_persistence_final_connection(connection: Connection) -> None:
    if connection.dialect.name != "sqlite":
        if set(inspect(connection).get_table_names()) & _FORECAST_OUTPUT_TABLES:
            raise RuntimeError("FORECAST_OUTPUT_DROP_UNVERIFIED_DIALECT")
        return
    tables = set(inspect(connection).get_table_names())
    if not tables & _FORECAST_OUTPUT_TABLES:
        return
    inspector = inspect(connection)
    try:
        for table_name in sorted(tables):
            for foreign_key in inspector.get_foreign_keys(table_name):
                referred_table = foreign_key.get("referred_table")
                if not referred_table:
                    raise RuntimeError("FORECAST_OUTPUT_DROP_UNKNOWN_FOREIGN_KEY")
                if table_name not in _FORECAST_OUTPUT_TABLES and referred_table in _FORECAST_OUTPUT_TABLES:
                    raise RuntimeError("FORECAST_OUTPUT_DROP_EXTERNAL_FOREIGN_KEY")
        _sqlite_view_and_trigger_dependencies(connection)
    except RuntimeError:
        raise
    except Exception as exc:
        raise RuntimeError("FORECAST_OUTPUT_DROP_DEPENDENCY_INSPECTION_FAILED") from exc
    connection.exec_driver_sql('DROP TABLE IF EXISTS "forecast_input_refs"')
    connection.exec_driver_sql('DROP TABLE IF EXISTS "forecast_versions"')




def _apply_migration_2_foreign_key_retrofit_connection(connection: Connection) -> None:
    """Install Migration-2's three missing physical SQLite foreign keys."""
    if connection.dialect.name != "sqlite":
        raise RuntimeError("MIGRATION_20_FK_RETROFIT_REQUIRES_SQLITE")
    expected = (
        ("financial_metrics", "parent_metric_id", "financial_metrics", "metric_id", "SET NULL"),
        ("normalized_financial_facts", "raw_fact_id", "raw_financial_facts", "raw_fact_id", "NO ACTION"),
        ("normalized_financial_facts", "mapping_decision_id", "mapping_decisions", "mapping_decision_id", "NO ACTION"),
    )
    inspector = inspect(connection)
    tables = set(inspector.get_table_names())
    required = {"financial_metrics", "normalized_financial_facts", "raw_financial_facts", "mapping_decisions"}
    if not required.issubset(tables):
        raise RuntimeError("MIGRATION_20_FK_RETROFIT_SCHEMA_INCOMPLETE")
    orphan_details = []
    for source, column, target, target_column, _action in expected:
        source_columns = {c["name"] for c in inspector.get_columns(source)}
        target_columns = {c["name"] for c in inspector.get_columns(target)}
        if column not in source_columns or target_column not in target_columns:
            raise RuntimeError(f"MIGRATION_20_FK_RETROFIT_COLUMN_MISSING: {source}.{column}")
        orphan = connection.exec_driver_sql(
            f'SELECT s."{column}" FROM "{source}" s LEFT JOIN "{target}" t '
            f'ON t."{target_column}"=s."{column}" '
            f'WHERE s."{column}" IS NOT NULL AND t."{target_column}" IS NULL LIMIT 1'
        ).first()
        if orphan:
            orphan_details.append(f"{source}.{column}={orphan[0]!r}")
    if orphan_details:
        raise RuntimeError(
            "MIGRATION_20_FK_RETROFIT_ORPHAN: "
            + ", ".join(orphan_details)
            + "; no schema changes made."
        )

    def foreign_keys(table):
        return connection.exec_driver_sql(f'PRAGMA foreign_key_list("{table}")').mappings().all()

    missing = {}
    for table in ("financial_metrics", "normalized_financial_facts"):
        rows = foreign_keys(table)
        missing[table] = []
        for source, column, target, target_column, action in expected:
            if source != table:
                continue
            matches = [r for r in rows if r["from"] == column]
            if matches:
                if len(matches) != 1 or (
                    matches[0]["table"] != target or matches[0]["to"] != target_column
                    or matches[0]["on_delete"].upper() != action
                ):
                    raise RuntimeError(f"MIGRATION_20_FK_RETROFIT_CONFLICTING_FK: {table}.{column}")
            else:
                missing[table].append((column, target, target_column, action))
    if not any(missing.values()):
        return

    has_sequence = connection.exec_driver_sql(
        "SELECT 1 FROM sqlite_master WHERE type='table' AND name='sqlite_sequence'"
    ).first() is not None

    snapshots = {}
    for table in missing:
        row = connection.exec_driver_sql(
            "SELECT sql FROM sqlite_master WHERE type='table' AND name=?", (table,)
        ).first()
        if not row or not row[0]:
            raise RuntimeError(f"MIGRATION_20_FK_RETROFIT_TABLE_SQL_UNAVAILABLE: {table}")
        objects = connection.exec_driver_sql(
            "SELECT type,name,sql FROM sqlite_master WHERE tbl_name=? "
            "AND type IN ('index','trigger') AND sql IS NOT NULL ORDER BY type,name",
            (table,),
        ).all()
        sequence_value = None
        if has_sequence:
            sequence_value = connection.exec_driver_sql(
                "SELECT seq FROM sqlite_sequence WHERE name=?", (table,)
            ).scalar_one_or_none()
        original_columns = tuple(
            column["name"] for column in inspector.get_columns(table)
        )
        original_count = connection.exec_driver_sql(
            f'SELECT COUNT(*) FROM "{table}"'
        ).scalar_one()
        snapshots[table] = (
            row[0], objects, sequence_value, original_columns, original_count
        )

    views = {}
    for name in inspect(connection).get_view_names():
        row = connection.exec_driver_sql(
            "SELECT sql FROM sqlite_master WHERE type='view' AND name=?", (name,)
        ).first()
        if not row or not row[0]:
            raise RuntimeError(f"MIGRATION_20_FK_RETROFIT_UNKNOWN_VIEW: {name}")
        views[name] = row[0]
        try:
            connection.exec_driver_sql(f'SELECT * FROM "{name}" LIMIT 0').all()
        except Exception as exc:
            raise RuntimeError(
                f"MIGRATION_20_FK_RETROFIT_VIEW_UNRESOLVABLE: {name}; no schema changes made."
            ) from exc

    # SQLite validates dependent views during DROP/ALTER TABLE. Preserve their
    # exact DDL, remove them before rebuilding either referenced table, then
    # recreate them after both table names and schemas are restored.
    for name in views:
        connection.exec_driver_sql(
            f'DROP VIEW {_quote_sqlite_identifier(name)}'
        )

    import re as _re
    for table in ("financial_metrics", "normalized_financial_facts"):
        if not missing[table]:
            continue
        create_sql, objects, sequence_value, original_columns, original_count = snapshots[table]
        temp = "__db_mig_003_" + table + "_new"
        if connection.exec_driver_sql("SELECT 1 FROM sqlite_master WHERE name=?", (temp,)).first():
            raise RuntimeError(f"MIGRATION_20_FK_RETROFIT_TEMP_OBJECT_EXISTS: {temp}")
        pattern = _re.compile(
            r'^(\s*CREATE\s+TABLE\s+(?:IF\s+NOT\s+EXISTS\s+)?)'
            r'(?:"[^"]+"|\[[^]]+\]|[A-Za-z_][A-Za-z0-9_]*)',
            _re.IGNORECASE,
        )
        match = pattern.search(create_sql)
        if not match:
            raise RuntimeError(f"MIGRATION_20_FK_RETROFIT_UNSUPPORTED_TABLE_SQL: {table}")
        rebuilt = create_sql[:match.start()] + match.group(1) + _quote_sqlite_identifier(temp) + create_sql[match.end():]
        close = rebuilt.rfind(")")
        if close < 0:
            raise RuntimeError(f"MIGRATION_20_FK_RETROFIT_UNSUPPORTED_TABLE_SQL: {table}")
        clauses = [
            f'FOREIGN KEY ("{column}") REFERENCES "{target}"("{target_column}")'
            + (f" ON DELETE {action}" if action != "NO ACTION" else "")
            for column, target, target_column, action in missing[table]
        ]
        rebuilt = rebuilt[:close] + ", " + ", ".join(clauses) + rebuilt[close:]
        connection.exec_driver_sql(rebuilt)
        cols = [
            c["name"] for c in inspect(connection).get_columns(table)
            if c.get("computed") is None and c.get("identity") is None
        ]
        if not cols:
            raise RuntimeError(f"MIGRATION_20_FK_RETROFIT_NO_COPYABLE_COLUMNS: {table}")
        quoted = ", ".join(_quote_sqlite_identifier(c) for c in cols)
        connection.exec_driver_sql(
            f'INSERT INTO "{temp}" ({quoted}) SELECT {quoted} FROM "{table}"'
        )
        connection.exec_driver_sql(f'DROP TABLE "{table}"')
        connection.exec_driver_sql(f'ALTER TABLE "{temp}" RENAME TO "{table}"')
        for _kind, _name, ddl in objects:
            connection.exec_driver_sql(ddl)
        rebuilt_columns = tuple(
            column["name"] for column in inspect(connection).get_columns(table)
        )
        rebuilt_count = connection.exec_driver_sql(
            f'SELECT COUNT(*) FROM "{table}"'
        ).scalar_one()
        if rebuilt_columns != original_columns or rebuilt_count != original_count:
            raise RuntimeError(
                f"MIGRATION_20_FK_RETROFIT_PRESERVATION_CHECK_FAILED: {table}"
            )
        restored_objects = connection.exec_driver_sql(
            "SELECT type,name,sql FROM sqlite_master WHERE tbl_name=? "
            "AND type IN ('index','trigger') AND sql IS NOT NULL ORDER BY type,name",
            (table,),
        ).all()
        if restored_objects != objects:
            raise RuntimeError(
                f"MIGRATION_20_FK_RETROFIT_OBJECT_PRESERVATION_FAILED: {table}"
            )
        if sequence_value is not None and has_sequence:
            current_sequence = connection.exec_driver_sql(
                "SELECT seq FROM sqlite_sequence WHERE name=?", (table,)
            ).scalar_one_or_none()
            preserved_sequence = max(int(sequence_value), int(current_sequence or 0))
            updated_sequence = connection.exec_driver_sql(
                "UPDATE sqlite_sequence SET seq=? WHERE name=?",
                (preserved_sequence, table),
            )
            if updated_sequence.rowcount == 0:
                connection.exec_driver_sql(
                    "INSERT INTO sqlite_sequence(name,seq) VALUES (?,?)",
                    (table, preserved_sequence),
                )

    for name, ddl in views.items():
        connection.exec_driver_sql(ddl)

    violations = connection.exec_driver_sql("PRAGMA foreign_key_check").all()
    if violations:
        raise RuntimeError(f"MIGRATION_20_FK_RETROFIT_FOREIGN_KEY_CHECK_FAILED: {violations[:5]!r}")
    for source, column, target, target_column, action in expected:
        rows = [
            r for r in foreign_keys(source)
            if r["from"] == column and r["table"] == target
            and r["to"] == target_column and r["on_delete"].upper() == action
        ]
        if len(rows) != 1:
            raise RuntimeError(f"MIGRATION_20_FK_RETROFIT_VERIFICATION_FAILED: {source}.{column}")
    for name in views:
        try:
            connection.exec_driver_sql(f'SELECT * FROM "{name}" LIMIT 0').all()
        except Exception as exc:
            raise RuntimeError(f"MIGRATION_20_FK_RETROFIT_VIEW_INVALID: {name}") from exc


def _execute_connection_migration(engine: Engine, migration: Migration) -> None:
    """Atomically apply one connection-native migration and record its ledger row.

    SQLite's SQLAlchemy transaction is the logical transaction boundary; the
    explicit BEGIN IMMEDIATE is the single physical DBAPI transaction start.
    Foreign-key PRAGMA changes are made outside that transaction and are
    restored and verified before the checked-out connection can return to pool.
    """
    if migration.apply_connection is None:
        raise ValueError("MIGRATION_CONNECTION_CALLBACK_REQUIRED")

    with engine.connect() as connection:
        raw_dbapi = connection.connection.driver_connection
        original_foreign_keys = None
        if migration.sqlite_foreign_keys_off:
            if connection.dialect.name != "sqlite":
                raise RuntimeError("MIGRATION_FOREIGN_KEYS_TOGGLE_REQUIRES_SQLITE")
            try:
                original_foreign_keys = int(
                    raw_dbapi.execute("PRAGMA foreign_keys").fetchone()[0]
                )
                raw_dbapi.execute("PRAGMA foreign_keys=OFF")
                actual = int(
                    raw_dbapi.execute("PRAGMA foreign_keys").fetchone()[0]
                )
                if actual != 0:
                    raise RuntimeError(
                        "MIGRATION_FOREIGN_KEYS_DISABLE_VERIFICATION_FAILED"
                    )
            except Exception as exc:
                if original_foreign_keys is not None:
                    try:
                        raw_dbapi.execute(
                            f"PRAGMA foreign_keys={original_foreign_keys}"
                        )
                        restored = int(
                            raw_dbapi.execute("PRAGMA foreign_keys").fetchone()[0]
                        )
                        if restored != original_foreign_keys:
                            raise RuntimeError(
                                "MIGRATION_FOREIGN_KEYS_RESTORE_VERIFICATION_FAILED"
                            )
                    except Exception as cleanup_exc:
                        connection.invalidate()
                        exc.add_note(
                            "Foreign-key PRAGMA cleanup also failed; "
                            f"the DBAPI connection was invalidated: {cleanup_exc!r}"
                        )
                raise

        transaction = None
        primary_error = None
        primary_traceback = None
        cleanup_error = None
        commit_attempted = False
        committed = False
        invalidated = False

        try:
            transaction = connection.begin()
            if connection.dialect.name == "sqlite":
                connection.exec_driver_sql("BEGIN IMMEDIATE")
                if not bool(getattr(raw_dbapi, "in_transaction", True)):
                    raise RuntimeError(
                        "MIGRATION_SQLITE_BEGIN_IMMEDIATE_NOT_ACTIVE"
                    )
            migration.apply_connection(connection)
            connection.execute(
                _INSERT_MIGRATION,
                {
                    "version": migration.version,
                    "name": migration.name,
                    "applied_at": _utc_now_naive(),
                },
            )
            commit_attempted = True
            transaction.commit()
            committed = True
        except Exception as exc:
            primary_error = exc
            primary_traceback = exc.__traceback__
            if commit_attempted:
                # A DBAPI commit exception can be raised after SQLite has
                # committed. Never return this connection to the pool or claim
                # that the migration definitely rolled back.
                connection.invalidate()
                invalidated = True
                primary_error = RuntimeError(
                    "MIGRATION_COMMIT_OUTCOME_UNKNOWN: connection invalidated; "
                    "inspect schema_migrations before retrying."
                )
                primary_error.__cause__ = exc
                primary_traceback = primary_error.__traceback__
            elif transaction is not None and transaction.is_active:
                try:
                    transaction.rollback()
                except Exception as rollback_exc:
                    connection.invalidate()
                    invalidated = True
                    exc.add_note(
                        "Rollback also failed; the DBAPI connection was "
                        f"invalidated: {rollback_exc!r}"
                    )

        if original_foreign_keys is not None and not invalidated:
            try:
                raw_dbapi.execute(
                    f"PRAGMA foreign_keys={original_foreign_keys}"
                )
                restored = int(
                    raw_dbapi.execute("PRAGMA foreign_keys").fetchone()[0]
                )
                if restored != original_foreign_keys:
                    raise RuntimeError(
                        "MIGRATION_FOREIGN_KEYS_RESTORE_VERIFICATION_FAILED"
                    )
            except Exception as exc:
                cleanup_error = exc
                connection.invalidate()
                invalidated = True

        if primary_error is not None:
            if cleanup_error is not None:
                primary_error.add_note(
                    "Foreign-key PRAGMA restoration also failed; "
                    f"the DBAPI connection was invalidated: {cleanup_error!r}"
                )
            raise primary_error.with_traceback(primary_traceback)

        if cleanup_error is not None:
            if committed:
                raise RuntimeError(
                    "MIGRATION_COMMITTED_CLEANUP_FAILED: migration and ledger "
                    "row committed, but the connection was invalidated because "
                    "foreign-key PRAGMA restoration could not be verified."
                ) from cleanup_error
            raise RuntimeError(
                "MIGRATION_CLEANUP_FAILED: connection invalidated after "
                "foreign-key PRAGMA restoration failure."
            ) from cleanup_error



def _apply_market_csv_source_columns_connection(connection: Connection) -> None:
    """Persist all approved Market CSV fields except the explicitly ignored columns."""
    if connection.dialect.name != "sqlite":
        raise RuntimeError("MARKET_CSV_SOURCE_COLUMNS_UNSUPPORTED_DIALECT")
    if "market_daily" not in set(inspect(connection).get_table_names()):
        raise RuntimeError("MARKET_CSV_SOURCE_COLUMNS_SCHEMA_INCOMPLETE")
    columns = {column["name"] for column in inspect(connection).get_columns("market_daily")}
    if "source_jalali_date" not in columns:
        connection.exec_driver_sql("ALTER TABLE market_daily ADD COLUMN source_jalali_date VARCHAR(20)")
    if "source_ticker" not in columns:
        connection.exec_driver_sql("ALTER TABLE market_daily ADD COLUMN source_ticker VARCHAR(100)")
    if "source_name" not in columns:
        connection.exec_driver_sql("ALTER TABLE market_daily ADD COLUMN source_name VARCHAR(200)")
    actual = {column["name"] for column in inspect(connection).get_columns("market_daily")}
    if not {"open_price", "high_price", "low_price", "close_price", "volume", "value",
            "trade_count", "source_jalali_date", "source_ticker", "source_name",
            "jalali_year", "jalali_month",
            "jalali_day"}.issubset(actual):
        raise RuntimeError("MARKET_CSV_SOURCE_COLUMNS_SCHEMA_MISMATCH")



def _apply_market_correction_workflow_connection(connection: Connection) -> None:
    """Install append-only Market correction audit and exact-payload update guards."""
    if connection.dialect.name != "sqlite":
        raise RuntimeError("MARKET_CORRECTION_WORKFLOW_UNSUPPORTED_DIALECT")
    if not {"market_daily", "companies"}.issubset(set(inspect(connection).get_table_names())):
        raise RuntimeError("MARKET_CORRECTION_PREREQUISITE_SCHEMA_INCOMPLETE")
    Base.metadata.create_all(bind=connection, tables=[
        Base.metadata.tables["market_daily_corrections"],
    ])
    payload_columns = tuple(sorted((
        "open_price", "high_price", "low_price", "close_price", "adjusted_close",
        "volume", "value", "trade_count", "source_jalali_date", "source_ticker",
        "source_name", "source",
    )))
    def payload(alias: str) -> str:
        pairs = []
        for column in payload_columns:
            pairs.extend((f"'{column}'", f"CAST({alias}.{column} AS TEXT)"))
        return "json_object(" + ",".join(pairs) + ")"

    connection.exec_driver_sql(
        "CREATE TRIGGER IF NOT EXISTS trg_market_correction_audit_insert_guard "
        "BEFORE INSERT ON market_daily_corrections WHEN "
        "NEW.reason IS NULL OR length(trim(NEW.reason))=0 OR length(NEW.reason)>500 OR "
        "NEW.authorized_actor IS NULL OR length(trim(NEW.authorized_actor))=0 OR length(NEW.authorized_actor)>120 OR "
        "NEW.prior_payload_json IS NULL OR NEW.corrected_payload_json IS NULL OR "
        "NEW.recorded_at IS NOT CURRENT_TIMESTAMP OR "
        "NEW.prior_payload_json=NEW.corrected_payload_json OR NOT EXISTS ("
        "SELECT 1 FROM market_daily m WHERE m.market_data_id=NEW.market_data_id "
        f"AND NEW.prior_payload_json={payload('m')}) "
        "BEGIN SELECT RAISE(ABORT,'MARKET_CORRECTION_AUDIT_INVALID'); END"
    )
    connection.exec_driver_sql(
        "CREATE TRIGGER IF NOT EXISTS trg_market_daily_identity_immutable "
        "BEFORE UPDATE ON market_daily WHEN "
        "OLD.market_data_id!=NEW.market_data_id OR OLD.company_id!=NEW.company_id OR "
        "OLD.trade_date IS NOT NEW.trade_date OR OLD.jalali_year IS NOT NEW.jalali_year OR "
        "OLD.jalali_month IS NOT NEW.jalali_month OR OLD.jalali_day IS NOT NEW.jalali_day "
        "BEGIN SELECT RAISE(ABORT,'MARKET_ECONOMIC_KEY_IMMUTABLE'); END"
    )
    connection.exec_driver_sql(
        "CREATE TRIGGER IF NOT EXISTS trg_market_daily_correction_required "
        "BEFORE UPDATE ON market_daily WHEN "
        f"{payload('OLD')}!={payload('NEW')} AND NOT EXISTS ("
        "SELECT 1 FROM market_daily_corrections c WHERE c.market_data_id=OLD.market_data_id "
        f"AND c.prior_payload_json={payload('OLD')} "
        f"AND c.corrected_payload_json={payload('NEW')}) "
        "BEGIN SELECT RAISE(ABORT,'MARKET_CORRECTION_REQUIRED'); END"
    )
    for operation in ("UPDATE", "DELETE"):
        connection.exec_driver_sql(
            f"CREATE TRIGGER IF NOT EXISTS trg_market_daily_corrections_no_{operation.lower()} "
            f"BEFORE {operation} ON market_daily_corrections "
            "BEGIN SELECT RAISE(ABORT,'MARKET_CORRECTION_AUDIT_APPEND_ONLY'); END"
        )
    required = {"correction_id", "market_data_id", "prior_payload_json",
                "corrected_payload_json", "reason", "authorized_actor", "recorded_at"}
    actual = {column["name"] for column in inspect(connection).get_columns(
        "market_daily_corrections"
    )}
    if not required.issubset(actual):
        raise RuntimeError("MARKET_CORRECTION_SCHEMA_MISMATCH")

def _apply_feed_profile_catalog_connection(connection: Connection) -> None:
    """Create the immutable, approval-gated Feed Profile catalog (G-06)."""
    if connection.dialect.name != "sqlite":
        raise RuntimeError("FEED_PROFILE_MIGRATION_UNSUPPORTED_DIALECT")
    required = {"companies", "canonical_approvals", "ingestion_runs"}
    tables = set(inspect(connection).get_table_names())
    if not required.issubset(tables):
        raise RuntimeError("FEED_PROFILE_PREREQUISITE_SCHEMA_INCOMPLETE")

    Base.metadata.create_all(bind=connection, tables=[
        Base.metadata.tables["feed_profiles"],
        Base.metadata.tables["feed_profile_versions"],
        Base.metadata.tables["feed_profile_market_config"],
        Base.metadata.tables["feed_profile_fx_config"],
    ])

    run_columns = {column["name"] for column in inspect(connection).get_columns("ingestion_runs")}
    if "feed_profile_version_id" not in run_columns:
        connection.exec_driver_sql(
            "ALTER TABLE ingestion_runs ADD COLUMN feed_profile_version_id INTEGER "
            "REFERENCES feed_profile_versions(feed_profile_version_id) ON DELETE RESTRICT"
        )

    trigger_ddl = (
        ("trg_feed_profile_identity_immutable",
         "CREATE TRIGGER trg_feed_profile_identity_immutable BEFORE UPDATE ON feed_profiles "
         "BEGIN SELECT RAISE(ABORT,'FEED_PROFILE_IDENTITY_IMMUTABLE'); END"),
        ("trg_feed_profile_identity_no_delete",
         "CREATE TRIGGER trg_feed_profile_identity_no_delete BEFORE DELETE ON feed_profiles "
         "BEGIN SELECT RAISE(ABORT,'FEED_PROFILE_IDENTITY_IMMUTABLE'); END"),
        ("trg_feed_profile_version_insert_guard",
         "CREATE TRIGGER trg_feed_profile_version_insert_guard BEFORE INSERT ON feed_profile_versions "
         "WHEN NEW.status!='DRAFT' OR NEW.approval_ref IS NOT NULL OR NEW.approved_by IS NOT NULL "
         "OR NEW.approved_at IS NOT NULL OR NEW.retired_by IS NOT NULL OR NEW.retired_at IS NOT NULL "
         "BEGIN SELECT RAISE(ABORT,'FEED_PROFILE_VERSION_MUST_START_DRAFT'); END"),
        ("trg_feed_profile_version_status_transition_guard",
         "CREATE TRIGGER trg_feed_profile_version_status_transition_guard BEFORE UPDATE OF status ON feed_profile_versions "
         "WHEN OLD.status='DRAFT' AND NEW.status NOT IN ('DRAFT','APPROVED') "
         "BEGIN SELECT RAISE(ABORT,'FEED_PROFILE_INVALID_STATUS_TRANSITION'); END"),
        ("trg_feed_profile_version_delete_guard",
         "CREATE TRIGGER trg_feed_profile_version_delete_guard BEFORE DELETE ON feed_profile_versions "
         "WHEN OLD.status!='DRAFT' BEGIN SELECT RAISE(ABORT,'FEED_PROFILE_VERSION_IMMUTABLE'); END"),
        ("trg_feed_profile_version_update_guard",
         "CREATE TRIGGER trg_feed_profile_version_update_guard BEFORE UPDATE ON feed_profile_versions "
         "WHEN OLD.status!='DRAFT' AND NOT (OLD.status='APPROVED' AND NEW.status='RETIRED' "
         "AND NEW.feed_profile_id=OLD.feed_profile_id AND NEW.version_number=OLD.version_number "
         "AND NEW.config_schema_version=OLD.config_schema_version AND NEW.config_sha256=OLD.config_sha256 "
         "AND NEW.approval_ref=OLD.approval_ref AND NEW.approved_by=OLD.approved_by "
         "AND NEW.approved_at=OLD.approved_at AND NEW.supersedes_version_id=OLD.supersedes_version_id "
         "AND NEW.created_at=OLD.created_at AND NEW.created_by=OLD.created_by "
         "AND NEW.retired_by IS NOT NULL AND length(trim(NEW.retired_by)) BETWEEN 1 AND 120 "
         "AND NEW.retired_at IS NOT NULL) "
         "BEGIN SELECT RAISE(ABORT,'FEED_PROFILE_VERSION_IMMUTABLE'); END"),
        ("trg_feed_profile_version_approval_guard",
         "CREATE TRIGGER trg_feed_profile_version_approval_guard BEFORE UPDATE OF status ON feed_profile_versions "
         "WHEN OLD.status='DRAFT' AND NEW.status='APPROVED' AND ("
         "NEW.approval_ref IS NULL OR NEW.approved_by IS NULL OR length(trim(NEW.approved_by)) NOT BETWEEN 1 AND 120 "
         "OR NEW.approved_at IS NULL OR NOT EXISTS (SELECT 1 FROM canonical_approvals a "
         "WHERE a.approval_ref=NEW.approval_ref AND a.approval_kind='feed_profile_version' "
         "AND a.external_identity=CAST(NEW.feed_profile_id AS TEXT)||':'||CAST(NEW.version_number AS TEXT) "
         "AND a.is_active=1 AND a.scope_json = '{' || char(34) || 'config_sha256' || char(34) || ':' || char(34) || NEW.config_sha256 || char(34) || ',' || char(34) || 'domain' || char(34) || ':' || char(34) || (SELECT domain FROM feed_profiles WHERE feed_profile_id=NEW.feed_profile_id) || char(34) || ',' || char(34) || 'feed_profile_id' || char(34) || ':' || char(34) || CAST(NEW.feed_profile_id AS TEXT) || char(34) || ',' || char(34) || 'version_number' || char(34) || ':' || char(34) || CAST(NEW.version_number AS TEXT) || char(34) || '}') "
         "OR NOT EXISTS (SELECT 1 FROM feed_profiles p WHERE p.feed_profile_id=NEW.feed_profile_id "
         "AND ((p.domain='MARKET' AND EXISTS (SELECT 1 FROM feed_profile_market_config m "
         "WHERE m.feed_profile_version_id=NEW.feed_profile_version_id AND m.company_id=p.company_id) AND NOT EXISTS "
         "(SELECT 1 FROM feed_profile_fx_config f WHERE f.feed_profile_version_id=NEW.feed_profile_version_id)) "
         "OR (p.domain='FX' AND EXISTS (SELECT 1 FROM feed_profile_fx_config f "
         "WHERE f.feed_profile_version_id=NEW.feed_profile_version_id) AND NOT EXISTS "
         "(SELECT 1 FROM feed_profile_market_config m WHERE m.feed_profile_version_id=NEW.feed_profile_version_id)))) "
         "OR (NEW.supersedes_version_id IS NOT NULL AND NOT EXISTS (SELECT 1 FROM feed_profile_versions old "
         "WHERE old.feed_profile_version_id=NEW.supersedes_version_id AND old.feed_profile_id=NEW.feed_profile_id "
         "AND old.version_number<NEW.version_number AND old.status IN ('APPROVED','RETIRED')))) "
         "BEGIN SELECT RAISE(ABORT,'FEED_PROFILE_APPROVAL_SCOPE_INVALID'); END"),
        ("trg_feed_market_config_insert_guard",
         "CREATE TRIGGER trg_feed_market_config_insert_guard BEFORE INSERT ON feed_profile_market_config "
         "WHEN NOT EXISTS (SELECT 1 FROM feed_profile_versions v JOIN feed_profiles p "
         "ON p.feed_profile_id=v.feed_profile_id WHERE v.feed_profile_version_id=NEW.feed_profile_version_id "
         "AND v.status='DRAFT' AND p.domain='MARKET' AND p.company_id=NEW.company_id) "
         "BEGIN SELECT RAISE(ABORT,'FEED_PROFILE_CONFIG_NOT_DRAFT_MARKET'); END"),
        ("trg_feed_market_config_update_guard",
         "CREATE TRIGGER trg_feed_market_config_update_guard BEFORE UPDATE ON feed_profile_market_config "
         "WHEN NOT EXISTS (SELECT 1 FROM feed_profile_versions v WHERE "
         "v.feed_profile_version_id=OLD.feed_profile_version_id AND v.status='DRAFT' "
         "AND NEW.feed_profile_version_id=OLD.feed_profile_version_id AND EXISTS ("
         "SELECT 1 FROM feed_profiles p WHERE p.feed_profile_id=v.feed_profile_id "
         "AND p.domain='MARKET' AND p.company_id=NEW.company_id)) "
         "BEGIN SELECT RAISE(ABORT,'FEED_PROFILE_CONFIG_IMMUTABLE'); END"),
        ("trg_feed_market_config_delete_guard",
         "CREATE TRIGGER trg_feed_market_config_delete_guard BEFORE DELETE ON feed_profile_market_config "
         "WHEN NOT EXISTS (SELECT 1 FROM feed_profile_versions v WHERE "
         "v.feed_profile_version_id=OLD.feed_profile_version_id AND v.status='DRAFT') "
         "BEGIN SELECT RAISE(ABORT,'FEED_PROFILE_CONFIG_IMMUTABLE'); END"),
        ("trg_feed_fx_config_insert_guard",
         "CREATE TRIGGER trg_feed_fx_config_insert_guard BEFORE INSERT ON feed_profile_fx_config "
         "WHEN NOT EXISTS (SELECT 1 FROM feed_profile_versions v JOIN feed_profiles p "
         "ON p.feed_profile_id=v.feed_profile_id WHERE v.feed_profile_version_id=NEW.feed_profile_version_id "
         "AND v.status='DRAFT' AND p.domain='FX') "
         "BEGIN SELECT RAISE(ABORT,'FEED_PROFILE_CONFIG_NOT_DRAFT_FX'); END"),
        ("trg_feed_fx_config_update_guard",
         "CREATE TRIGGER trg_feed_fx_config_update_guard BEFORE UPDATE ON feed_profile_fx_config "
         "WHEN NOT EXISTS (SELECT 1 FROM feed_profile_versions v WHERE "
         "v.feed_profile_version_id=OLD.feed_profile_version_id AND v.status='DRAFT' "
         "AND NEW.feed_profile_version_id=OLD.feed_profile_version_id) "
         "BEGIN SELECT RAISE(ABORT,'FEED_PROFILE_CONFIG_IMMUTABLE'); END"),
        ("trg_feed_fx_config_delete_guard",
         "CREATE TRIGGER trg_feed_fx_config_delete_guard BEFORE DELETE ON feed_profile_fx_config "
         "WHEN NOT EXISTS (SELECT 1 FROM feed_profile_versions v WHERE "
         "v.feed_profile_version_id=OLD.feed_profile_version_id AND v.status='DRAFT') "
         "BEGIN SELECT RAISE(ABORT,'FEED_PROFILE_CONFIG_IMMUTABLE'); END"),
        ("trg_ingestion_run_profile_guard",
         "CREATE TRIGGER trg_ingestion_run_profile_guard BEFORE INSERT ON ingestion_runs "
         "WHEN NEW.feed_profile_version_id IS NOT NULL AND NOT EXISTS ("
         "SELECT 1 FROM feed_profile_versions v JOIN feed_profiles p ON p.feed_profile_id=v.feed_profile_id "
         "WHERE v.feed_profile_version_id=NEW.feed_profile_version_id AND v.status='APPROVED' "
         "AND EXISTS (SELECT 1 FROM canonical_approvals a WHERE a.approval_ref=v.approval_ref "
         "AND a.is_active=1 AND a.approval_kind='feed_profile_version' "
         "AND a.external_identity=CAST(v.feed_profile_id AS TEXT)||':'||CAST(v.version_number AS TEXT) "
         "AND a.scope_json = '{' || char(34) || 'config_sha256' || char(34) || ':' || char(34) || v.config_sha256 || char(34) || ',' || char(34) || 'domain' || char(34) || ':' || char(34) || p.domain || char(34) || ',' || char(34) || 'feed_profile_id' || char(34) || ':' || char(34) || CAST(v.feed_profile_id AS TEXT) || char(34) || ',' || char(34) || 'version_number' || char(34) || ':' || char(34) || CAST(v.version_number AS TEXT) || char(34) || '}') "
         "AND ((NEW.source='OHLC' AND p.domain='MARKET') OR (NEW.source='FX' AND p.domain='FX'))) "
         "BEGIN SELECT RAISE(ABORT,'INGESTION_FEED_PROFILE_NOT_APPROVED_OR_DOMAIN_MISMATCH'); END"),
        ("trg_ingestion_run_profile_update_guard",
         "CREATE TRIGGER trg_ingestion_run_profile_update_guard BEFORE UPDATE OF feed_profile_version_id, source ON ingestion_runs "
         "WHEN NEW.feed_profile_version_id IS NOT NULL AND NOT EXISTS ("
         "SELECT 1 FROM feed_profile_versions v JOIN feed_profiles p ON p.feed_profile_id=v.feed_profile_id "
         "WHERE v.feed_profile_version_id=NEW.feed_profile_version_id AND v.status='APPROVED' "
         "AND EXISTS (SELECT 1 FROM canonical_approvals a WHERE a.approval_ref=v.approval_ref "
         "AND a.is_active=1 AND a.approval_kind='feed_profile_version' "
         "AND a.external_identity=CAST(v.feed_profile_id AS TEXT)||':'||CAST(v.version_number AS TEXT) "
         "AND a.scope_json = '{' || char(34) || 'config_sha256' || char(34) || ':' || char(34) || v.config_sha256 || char(34) || ',' || char(34) || 'domain' || char(34) || ':' || char(34) || p.domain || char(34) || ',' || char(34) || 'feed_profile_id' || char(34) || ':' || char(34) || CAST(v.feed_profile_id AS TEXT) || char(34) || ',' || char(34) || 'version_number' || char(34) || ':' || char(34) || CAST(v.version_number AS TEXT) || char(34) || '}') "
         "AND ((NEW.source='OHLC' AND p.domain='MARKET') OR (NEW.source='FX' AND p.domain='FX'))) "
         "BEGIN SELECT RAISE(ABORT,'INGESTION_FEED_PROFILE_NOT_APPROVED_OR_DOMAIN_MISMATCH'); END"),
    )
    for name, ddl in trigger_ddl:
        existing = connection.exec_driver_sql(
            "SELECT sql FROM sqlite_master WHERE type='trigger' AND name=?", (name,)
        ).scalar_one_or_none()
        if existing is not None:
            normalize = lambda value: " ".join(value.strip().rstrip(";").split()).casefold()
            if normalize(existing) != normalize(ddl):
                raise RuntimeError("FEED_PROFILE_RESERVED_TRIGGER_CONFLICT:" + name)
        else:
            connection.exec_driver_sql(ddl)

    # Validate that the nullable audit binding and all catalog tables match the contract.
    inspector = inspect(connection)
    expected_columns = {
        "feed_profiles": {"feed_profile_id", "domain", "profile_key", "company_id", "created_at", "created_by"},
        "feed_profile_versions": {"feed_profile_version_id", "feed_profile_id", "version_number",
            "config_schema_version", "config_sha256", "status", "approval_ref", "approved_by",
            "approved_at", "retired_by", "retired_at", "supersedes_version_id", "created_at", "created_by"},
        "feed_profile_market_config": {"feed_profile_version_id", "company_id", "ticker",
            "market_identity", "source_identity", "calendar", "config_json"},
        "feed_profile_fx_config": {"feed_profile_version_id", "source_identity", "rate_type",
            "currency_from", "currency_to", "quote_side", "input_unit", "canonical_unit",
            "multiplier", "calendar", "config_json"},
        "ingestion_runs": {"feed_profile_version_id"},
    }
    for table, expected in expected_columns.items():
        actual = {column["name"] for column in inspector.get_columns(table)}
        if not expected.issubset(actual):
            raise RuntimeError("FEED_PROFILE_SCHEMA_MISMATCH:" + table)
    fk_rows = connection.exec_driver_sql(
        "PRAGMA foreign_key_list(ingestion_runs)"
    ).mappings().all()
    if not any(row["from"] == "feed_profile_version_id"
               and row["table"] == "feed_profile_versions"
               and row["on_delete"].upper() == "RESTRICT" for row in fk_rows):
        raise RuntimeError("FEED_PROFILE_INGESTION_RUN_FK_MISMATCH")


def _apply_manual_share_observation_audit_connection(connection: Connection) -> None:
    """Require operator-supplied identity and reason on new manual share rows."""
    columns = {column["name"] for column in inspect(connection).get_columns(
        "canonical_share_observations"
    )}
    if "recorded_by" not in columns:
        connection.exec_driver_sql(
            "ALTER TABLE canonical_share_observations ADD COLUMN recorded_by VARCHAR(120)"
        )
    if "change_reason" not in columns:
        connection.exec_driver_sql(
            "ALTER TABLE canonical_share_observations ADD COLUMN change_reason VARCHAR(500)"
        )
    connection.exec_driver_sql(
        "CREATE TRIGGER IF NOT EXISTS trg_share_observation_manual_audit_required "
        "BEFORE INSERT ON canonical_share_observations "
        "WHEN NEW.recorded_by IS NULL OR length(trim(NEW.recorded_by)) = 0 "
        "OR length(NEW.recorded_by) > 120 "
        "OR NEW.change_reason IS NULL OR length(trim(NEW.change_reason)) = 0 "
        "OR length(NEW.change_reason) > 500 "
        "BEGIN SELECT RAISE(ABORT, 'SHARE_OBSERVATION_AUDIT_REQUIRED'); END"
    )
    columns = {column["name"] for column in inspect(connection).get_columns(
        "canonical_share_observations"
    )}
    if not {"recorded_by", "change_reason"}.issubset(columns):
        raise RuntimeError("SHARE_OBSERVATION_AUDIT_SCHEMA_MISMATCH")
    trigger = connection.exec_driver_sql(
        "SELECT sql FROM sqlite_master WHERE type='trigger' "
        "AND name='trg_share_observation_manual_audit_required'"
    ).scalar_one_or_none()
    normalized = " ".join((trigger or "").upper().split())
    if ("BEFORE INSERT ON CANONICAL_SHARE_OBSERVATIONS" not in normalized
            or "SHARE_OBSERVATION_AUDIT_REQUIRED" not in normalized
            or "NEW.RECORDED_BY" not in normalized
            or "NEW.CHANGE_REASON" not in normalized):
        raise RuntimeError("SHARE_OBSERVATION_AUDIT_TRIGGER_MISMATCH")



def _apply_historical_share_effective_dates_connection(connection: Connection) -> None:
    """Allow legal share observations to predate Analyzer onboarding.

    The lifecycle row remains mandatory. The software-use date is an onboarding
    boundary, not a lower bound for historical effective dates. Date validity
    and append-only/supersession rules remain enforced independently.
    """
    if connection.dialect.name != "sqlite":
        raise RuntimeError("Historical share-date migration currently supports SQLite only.")
    trigger_name = "trg_share_observation_insert_guard"
    connection.exec_driver_sql(f'DROP TRIGGER IF EXISTS "{trigger_name}"')
    connection.exec_driver_sql(
        f'CREATE TRIGGER "{trigger_name}" '
        "BEFORE INSERT ON canonical_share_observations "
        "WHEN NOT EXISTS (SELECT 1 FROM company_software_lifecycle "
        "WHERE company_id = NEW.company_id) "
        "BEGIN SELECT RAISE(ABORT, 'COMPANY_SOFTWARE_USE_START_REQUIRED'); END"
    )
    trigger = connection.exec_driver_sql(
        "SELECT sql FROM sqlite_master WHERE type='trigger' AND name=?",
        (trigger_name,),
    ).scalar_one_or_none()
    normalized = " ".join((trigger or "").upper().split())
    if ("BEFORE INSERT ON CANONICAL_SHARE_OBSERVATIONS" not in normalized
            or "COMPANY_SOFTWARE_USE_START_REQUIRED" not in normalized
            or "EFFECTIVE_JALALI_YEAR" in normalized):
        raise RuntimeError("SHARE_EFFECTIVE_DATE_TRIGGER_MISMATCH")


def _apply_industry_catalog_seed_history_connection(connection: Connection) -> None:
    """Create append-only history for approved Industry catalog seed definitions."""
    connection.execute(text(
        "CREATE TABLE IF NOT EXISTS industry_catalog_seed_history ("
        "seed_version INTEGER PRIMARY KEY CHECK (seed_version > 0), "
        "catalog_name VARCHAR(100) NOT NULL, "
        "definition_sha256 VARCHAR(64) NOT NULL "
        "CHECK (length(definition_sha256) = 64), "
        "applied_at DATETIME NOT NULL)"
    ))
    connection.execute(text(
        "CREATE TRIGGER IF NOT EXISTS trg_industry_catalog_seed_history_no_update "
        "BEFORE UPDATE ON industry_catalog_seed_history "
        "BEGIN SELECT RAISE(ABORT, 'INDUSTRY_SEED_HISTORY_IMMUTABLE'); END"
    ))
    connection.execute(text(
        "CREATE TRIGGER IF NOT EXISTS trg_industry_catalog_seed_history_no_delete "
        "BEFORE DELETE ON industry_catalog_seed_history "
        "BEGIN SELECT RAISE(ABORT, 'INDUSTRY_SEED_HISTORY_IMMUTABLE'); END"
    ))
    connection.execute(text(
        "CREATE TRIGGER IF NOT EXISTS trg_industry_catalog_seed_history_monotonic_insert "
        "BEFORE INSERT ON industry_catalog_seed_history "
        "WHEN NEW.seed_version <= COALESCE((SELECT MAX(seed_version) "
        "FROM industry_catalog_seed_history), 0) "
        "BEGIN SELECT RAISE(ABORT, 'INDUSTRY_SEED_HISTORY_NON_MONOTONIC'); END"
    ))
    inspector = inspect(connection)
    columns = {column["name"] for column in inspector.get_columns("industry_catalog_seed_history")}
    required_columns = {"seed_version", "catalog_name", "definition_sha256", "applied_at"}
    if not required_columns.issubset(columns):
        raise RuntimeError(
            "INDUSTRY_SEED_HISTORY_SCHEMA_MISMATCH: required columns are missing"
        )
    checks = inspector.get_check_constraints("industry_catalog_seed_history")
    check_sql = " ".join(item.get("sqltext", "") for item in checks)
    primary_key = inspector.get_pk_constraint("industry_catalog_seed_history")
    if (
        "seed_version > 0" not in check_sql
        or "length(definition_sha256) = 64" not in check_sql
        or primary_key.get("constrained_columns") != ["seed_version"]
    ):
        raise RuntimeError(
            "INDUSTRY_SEED_HISTORY_SCHEMA_MISMATCH: required version/hash checks or primary key are missing"
        )

    trigger_rows = connection.execute(text(
        "SELECT name, sql FROM sqlite_master WHERE type='trigger' "
        "AND name IN ("
        "'trg_industry_catalog_seed_history_no_update', "
        "'trg_industry_catalog_seed_history_no_delete', "
        "'trg_industry_catalog_seed_history_monotonic_insert'"
        ")"
    )).mappings().all()
    trigger_sql = {row["name"]: " ".join((row["sql"] or "").upper().split()) for row in trigger_rows}
    expected_trigger_fragments = {
        "trg_industry_catalog_seed_history_no_update": (
            "BEFORE UPDATE ON INDUSTRY_CATALOG_SEED_HISTORY",
            "INDUSTRY_SEED_HISTORY_IMMUTABLE",
        ),
        "trg_industry_catalog_seed_history_no_delete": (
            "BEFORE DELETE ON INDUSTRY_CATALOG_SEED_HISTORY",
            "INDUSTRY_SEED_HISTORY_IMMUTABLE",
        ),
        "trg_industry_catalog_seed_history_monotonic_insert": (
            "BEFORE INSERT ON INDUSTRY_CATALOG_SEED_HISTORY",
            "INDUSTRY_SEED_HISTORY_NON_MONOTONIC",
            "NEW.SEED_VERSION",
        ),
    }
    for trigger_name, fragments in expected_trigger_fragments.items():
        definition = trigger_sql.get(trigger_name, "")
        if not definition or not all(fragment in definition for fragment in fragments):
            raise RuntimeError(
                "INDUSTRY_SEED_HISTORY_TRIGGER_MISMATCH: "
                f"trigger {trigger_name!r} is missing or has an unexpected definition"
            )



def _apply_application_authentication_connection(connection: Connection) -> None:
    """Create local desktop user accounts and revocable login sessions."""
    if connection.dialect.name != "sqlite":
        raise RuntimeError("APPLICATION_AUTH_UNSUPPORTED_DIALECT")
    Base.metadata.create_all(bind=connection, tables=[
        Base.metadata.tables["application_users"],
        Base.metadata.tables["application_sessions"],
    ])
    user_columns = {column["name"] for column in inspect(connection).get_columns("application_users")}
    required_users = {
        "user_id", "username", "display_name", "password_salt", "password_hash",
        "role", "is_active", "failed_login_attempts", "locked_until",
        "created_at", "updated_at", "last_login_at",
    }
    if not required_users.issubset(user_columns):
        raise RuntimeError("APPLICATION_AUTH_SCHEMA_MISMATCH")
    session_columns = {column["name"] for column in inspect(connection).get_columns("application_sessions")}
    required_sessions = {
        "session_id", "user_id", "token_sha256", "created_at", "expires_at", "revoked_at",
    }
    if not required_sessions.issubset(session_columns):
        raise RuntimeError("APPLICATION_SESSION_SCHEMA_MISMATCH")
    connection.exec_driver_sql(
        "CREATE TRIGGER IF NOT EXISTS trg_application_user_identity_immutable "
        "BEFORE UPDATE OF username, display_name, password_salt, created_at ON application_users "
        "BEGIN SELECT RAISE(ABORT,'APPLICATION_USER_IDENTITY_IMMUTABLE'); END"
    )
    connection.exec_driver_sql(
        "CREATE TRIGGER IF NOT EXISTS trg_application_user_no_delete "
        "BEFORE DELETE ON application_users "
        "BEGIN SELECT RAISE(ABORT,'APPLICATION_USER_DELETE_FORBIDDEN'); END"
    )
    connection.exec_driver_sql(
        "CREATE TRIGGER IF NOT EXISTS trg_application_session_update_guard "
        "BEFORE UPDATE ON application_sessions WHEN "
        "NEW.session_id!=OLD.session_id OR NEW.user_id!=OLD.user_id "
        "OR NEW.token_sha256!=OLD.token_sha256 OR NEW.created_at!=OLD.created_at "
        "OR NEW.expires_at!=OLD.expires_at OR OLD.revoked_at IS NOT NULL "
        "OR NEW.revoked_at IS NULL "
        "BEGIN SELECT RAISE(ABORT,'APPLICATION_SESSION_IMMUTABLE'); END"
    )
    connection.exec_driver_sql(
        "CREATE TRIGGER IF NOT EXISTS trg_application_session_no_delete "
        "BEFORE DELETE ON application_sessions "
        "BEGIN SELECT RAISE(ABORT,'APPLICATION_SESSION_DELETE_FORBIDDEN'); END"
    )


def _apply_ingestion_actor_attribution_connection(connection: Connection) -> None:
    """Add immutable user/role attribution to Market and FX ingestion runs."""
    if connection.dialect.name != "sqlite":
        raise RuntimeError("INGESTION_ACTOR_ATTRIBUTION_UNSUPPORTED_DIALECT")
    tables = set(inspect(connection).get_table_names())
    if "ingestion_runs" not in tables or "application_users" not in tables:
        raise RuntimeError("INGESTION_ACTOR_ATTRIBUTION_BASE_SCHEMA_MISSING")
    columns = {column["name"] for column in inspect(connection).get_columns("ingestion_runs")}
    if "actor_user_id" not in columns:
        connection.exec_driver_sql(
            "ALTER TABLE ingestion_runs ADD COLUMN actor_user_id INTEGER "
            "REFERENCES application_users(user_id) ON DELETE RESTRICT"
        )
    if "actor_role" not in columns:
        connection.exec_driver_sql(
            "ALTER TABLE ingestion_runs ADD COLUMN actor_role VARCHAR(30)"
        )
    columns = {column["name"] for column in inspect(connection).get_columns("ingestion_runs")}
    if not {"actor_user_id", "actor_role"}.issubset(columns):
        raise RuntimeError("INGESTION_ACTOR_ATTRIBUTION_SCHEMA_MISMATCH")


def _apply_application_user_admin_editing_connection(connection: Connection) -> None:
    """Permit audited admin profile edits while protecting password salt and creation time."""
    if connection.dialect.name != "sqlite":
        raise RuntimeError("APPLICATION_USER_ADMIN_EDIT_UNSUPPORTED_DIALECT")
    if "application_users" not in set(inspect(connection).get_table_names()):
        raise RuntimeError("APPLICATION_USER_ADMIN_EDIT_BASE_SCHEMA_MISSING")
    connection.exec_driver_sql(
        "DROP TRIGGER IF EXISTS trg_application_user_identity_immutable"
    )
    connection.exec_driver_sql(
        "CREATE TRIGGER IF NOT EXISTS trg_application_user_protected_fields "
        "BEFORE UPDATE OF password_salt, created_at ON application_users "
        "BEGIN SELECT RAISE(ABORT,'APPLICATION_USER_PROTECTED_FIELDS_IMMUTABLE'); END"
    )
    triggers = set(connection.execute(text(
        "SELECT name FROM sqlite_master WHERE type='trigger'"
    )).scalars())
    if "trg_application_user_identity_immutable" in triggers or "trg_application_user_protected_fields" not in triggers:
        raise RuntimeError("APPLICATION_USER_ADMIN_EDIT_TRIGGER_MISMATCH")


def _apply_share_observation_voiding_connection(connection: Connection) -> None:
    """Add audited, one-way logical voiding while preserving append-only history."""
    if connection.dialect.name != "sqlite":
        raise RuntimeError("SHARE_OBSERVATION_VOID_UNSUPPORTED_DIALECT")
    columns = {column["name"] for column in inspect(connection).get_columns(
        "canonical_share_observations"
    )}
    additions = {
        "voided_at": "DATETIME",
        "voided_by": "VARCHAR(120)",
        "void_reason": "VARCHAR(500)",
    }
    for name, definition in additions.items():
        if name not in columns:
            connection.exec_driver_sql(
                f"ALTER TABLE canonical_share_observations ADD COLUMN {name} {definition}"
            )
    connection.exec_driver_sql("DROP TRIGGER IF EXISTS trg_share_observations_no_update")
    connection.exec_driver_sql(
        "CREATE TRIGGER trg_share_observations_audited_void_only "
        "BEFORE UPDATE ON canonical_share_observations "
        "WHEN OLD.voided_at IS NOT NULL OR NEW.voided_at IS NULL "
        "OR NEW.voided_by IS NULL OR length(trim(NEW.voided_by)) = 0 "
        "OR length(NEW.voided_by) > 120 "
        "OR NEW.void_reason IS NULL OR length(trim(NEW.void_reason)) = 0 "
        "OR length(NEW.void_reason) > 500 "
        "OR NEW.share_observation_id IS NOT OLD.share_observation_id "
        "OR NEW.company_id IS NOT OLD.company_id "
        "OR NEW.shares_outstanding IS NOT OLD.shares_outstanding "
        "OR NEW.effective_jalali_year IS NOT OLD.effective_jalali_year "
        "OR NEW.effective_jalali_month IS NOT OLD.effective_jalali_month "
        "OR NEW.effective_jalali_day IS NOT OLD.effective_jalali_day "
        "OR NEW.recorded_at IS NOT OLD.recorded_at "
        "OR NEW.recorded_by IS NOT OLD.recorded_by "
        "OR NEW.change_reason IS NOT OLD.change_reason "
        "OR NEW.supersedes_observation_id IS NOT OLD.supersedes_observation_id "
        "BEGIN SELECT RAISE(ABORT, 'SHARE_OBSERVATIONS_APPEND_ONLY'); END"
    )
    connection.exec_driver_sql(
        "CREATE TRIGGER IF NOT EXISTS trg_share_observation_void_audit_required "
        "BEFORE UPDATE ON canonical_share_observations "
        "WHEN NEW.voided_at IS NOT NULL AND "
        "(NEW.voided_by IS NULL OR length(trim(NEW.voided_by)) = 0 "
        "OR NEW.void_reason IS NULL OR length(trim(NEW.void_reason)) = 0) "
        "BEGIN SELECT RAISE(ABORT, 'SHARE_OBSERVATION_VOID_AUDIT_REQUIRED'); END"
    )
    verified = {column["name"] for column in inspect(connection).get_columns(
        "canonical_share_observations"
    )}
    if not set(additions).issubset(verified):
        raise RuntimeError("SHARE_OBSERVATION_VOID_SCHEMA_MISMATCH")


def _migration_list() -> Iterable[Migration]:
    """Current clean-install path. Historical v9 recovery uses a separate path."""
    return (
        Migration(1, "baseline_schema", apply_connection=_apply_baseline_connection),
        Migration(2, "mapping_and_derived_schema", apply_connection=_apply_mapping_and_derived_schema_connection),
        Migration(3, "normalized_fact_multi_source_provenance", apply_connection=_apply_normalized_provenance_schema_connection),
        Migration(4, "one_current_report_version", apply_connection=_apply_report_current_version_index_connection),
        Migration(5, "market_daily_jalali_components", apply_connection=_apply_market_daily_jalali_components_connection),
        Migration(6, "fx_rates_jalali_components", apply_connection=_apply_fx_rates_jalali_components_connection),
        Migration(7, "forecast_version_repository", apply_connection=_apply_forecast_version_repository_connection),
        Migration(8, "remove_forecast_output_persistence", apply_connection=_apply_remove_forecast_output_persistence_connection),
        Migration(9, "canonical_jalali_excel_writer", apply_connection=_apply_canonical_jalali_excel_schema_connection),
        Migration(10, "market_fx_approval_scope_schema", apply_connection=_apply_market_fx_approval_scope_schema_connection),
        Migration(11, "canonical_share_history", apply_connection=_apply_canonical_share_history_connection),
        Migration(12, "valid_jalali_and_derived_input_guards", apply_connection=_apply_valid_jalali_and_derived_input_guards_connection),
        Migration(13, "company_report_template_catalog", apply_connection=_apply_company_report_template_catalog_connection),
        Migration(14, "template_catalog_guard_hardening", apply_connection=_apply_template_catalog_guard_hardening_connection),
        Migration(15, "template_catalog_mutation_hardening", apply_connection=_apply_template_catalog_mutation_hardening_connection),
        Migration(16, "canonical_value_conversion_policy", apply_connection=_apply_canonical_value_conversion_policy_connection),
        Migration(17, "shared_bank_template_scope", apply_connection=_apply_shared_bank_template_scope_connection, sqlite_foreign_keys_off=True),
        Migration(18, "forecast_output_persistence_removed_final", apply_connection=_apply_remove_forecast_output_persistence_final_connection),
        Migration(19, "nullable_check_integrity_guards", apply_connection=_apply_nullable_integrity_guards_connection),
        Migration(20, "migration_2_foreign_key_retrofit", apply_connection=_apply_migration_2_foreign_key_retrofit_connection, sqlite_foreign_keys_off=True),
        Migration(21, "industry_catalog_seed_history", apply_connection=_apply_industry_catalog_seed_history_connection),
        Migration(22, "manual_share_observation_audit", apply_connection=_apply_manual_share_observation_audit_connection),
        Migration(23, "versioned_feed_profile_catalog", apply_connection=_apply_feed_profile_catalog_connection),
        Migration(24, "market_csv_source_columns", apply_connection=_apply_market_csv_source_columns_connection),
        Migration(25, "market_daily_correction_workflow", apply_connection=_apply_market_correction_workflow_connection),
        Migration(26, "application_user_authentication", apply_connection=_apply_application_authentication_connection),
        Migration(27, "historical_share_effective_dates_before_onboarding", apply_connection=_apply_historical_share_effective_dates_connection),
        Migration(28, "ingestion_actor_attribution", apply_connection=_apply_ingestion_actor_attribution_connection),
        Migration(29, "share_observation_audited_voiding", apply_connection=_apply_share_observation_voiding_connection),
        Migration(30, "application_user_admin_editable_identity", apply_connection=_apply_application_user_admin_editing_connection),
    )


def _legacy_v9_recovery_migration_list() -> tuple[Migration, ...]:
    """Forward-only continuation for databases whose historical v9 was source metadata."""
    return (
        Migration(10, "canonical_jalali_excel_writer_after_legacy_v9", apply_connection=_apply_canonical_jalali_excel_schema_connection),
        Migration(11, "market_fx_approval_scope_schema_after_legacy_v9", apply_connection=_apply_market_fx_approval_scope_schema_connection),
        Migration(12, "canonical_share_history_after_legacy_v9", apply_connection=_apply_canonical_share_history_connection),
        Migration(13, "valid_jalali_and_derived_input_guards_after_legacy_v9", apply_connection=_apply_valid_jalali_and_derived_input_guards_connection),
        Migration(14, "company_report_template_catalog_after_legacy_v9", apply_connection=_apply_company_report_template_catalog_connection),
        Migration(15, "template_catalog_guard_hardening_after_legacy_v9", apply_connection=_apply_template_catalog_guard_hardening_connection),
        Migration(16, "template_catalog_mutation_hardening_after_legacy_v9", apply_connection=_apply_template_catalog_mutation_hardening_connection),
        Migration(17, "canonical_value_conversion_policy_after_legacy_v9", apply_connection=_apply_canonical_value_conversion_policy_connection),
        Migration(18, "shared_bank_template_scope_after_legacy_v9", apply_connection=_apply_shared_bank_template_scope_connection, sqlite_foreign_keys_off=True),
        Migration(19, "forecast_output_persistence_removed_final_after_legacy_v9", apply_connection=_apply_remove_forecast_output_persistence_final_connection),
        Migration(20, "nullable_check_integrity_guards_after_legacy_v9", apply_connection=_apply_nullable_integrity_guards_connection),
        Migration(21, "migration_2_foreign_key_retrofit_after_legacy_v9", apply_connection=_apply_migration_2_foreign_key_retrofit_connection, sqlite_foreign_keys_off=True),
        Migration(22, "industry_catalog_seed_history_after_legacy_v9", apply_connection=_apply_industry_catalog_seed_history_connection),
        Migration(23, "manual_share_observation_audit_after_legacy_v9", apply_connection=_apply_manual_share_observation_audit_connection),
        Migration(24, "versioned_feed_profile_catalog_after_legacy_v9", apply_connection=_apply_feed_profile_catalog_connection),
        Migration(25, "market_csv_source_columns_after_legacy_v9", apply_connection=_apply_market_csv_source_columns_connection),
        Migration(26, "market_daily_correction_workflow_after_legacy_v9", apply_connection=_apply_market_correction_workflow_connection),
        Migration(27, "application_user_authentication_after_legacy_v9", apply_connection=_apply_application_authentication_connection),
        Migration(28, "historical_share_effective_dates_before_onboarding_after_legacy_v9", apply_connection=_apply_historical_share_effective_dates_connection),
        Migration(29, "ingestion_actor_attribution_after_legacy_v9", apply_connection=_apply_ingestion_actor_attribution_connection),
        Migration(30, "share_observation_audited_voiding_after_legacy_v9", apply_connection=_apply_share_observation_voiding_connection),
        Migration(31, "application_user_admin_editable_identity_after_legacy_v9", apply_connection=_apply_application_user_admin_editing_connection),
    )



def _validate_migration_history_prefix(engine: Engine, *, current_version: int, legacy_v9: bool) -> None:
    """Require the recorded ledger to be the exact contiguous prefix of one lineage."""
    with engine.connect() as connection:
        rows = connection.execute(text(
            "SELECT version, name FROM schema_migrations ORDER BY version"
        )).all()

    actual_versions = [int(version) for version, _name in rows]
    if actual_versions != list(range(1, current_version + 1)):
        raise RuntimeError(
            "MIGRATION_HISTORY_NOT_EXACT_PREFIX: recorded versions are not a contiguous "
            "prefix from version 1; refusing to apply any migration."
        )

    clean = tuple(_migration_list())
    expected_names = {migration.version: migration.name for migration in clean}
    if legacy_v9:
        expected_names = {
            version: name for version, name in expected_names.items() if version < 9
        }
        expected_names[9] = "codal_excel_source_metadata"
        expected_names.update({
            migration.version: migration.name
            for migration in _legacy_v9_recovery_migration_list()
        })

    for version, name in rows:
        version = int(version)
        if version == 1 and name == "legacy_baseline":
            if not _baseline_exists(engine):
                raise RuntimeError(
                    "MIGRATION_HISTORY_NOT_EXACT_PREFIX: legacy_baseline has no matching "
                    "pre-existing schema; refusing to apply any migration."
                )
            continue
        if expected_names.get(version) != name:
            raise RuntimeError(
                f"MIGRATION_HISTORY_NOT_EXACT_PREFIX: unexpected migration identity "
                f"at version {version}; refusing to apply any migration."
            )


class MigrationRunner:
    """Apply ordered, idempotent Stage 1 schema migrations."""

    def __init__(self, engine: Engine):
        self.engine = engine

    def current_version(self) -> int:
        _ensure_migration_table(self.engine)
        with self.engine.connect() as connection:
            value = connection.execute(text("SELECT MAX(version) FROM schema_migrations")).scalar()
        return int(value or 0)

    def upgrade(self) -> int:
        _ensure_migration_table(self.engine)
        current = self.current_version()

        with self.engine.connect() as connection:
            v9_name = connection.execute(text(
                "SELECT name FROM schema_migrations WHERE version = 9"
            )).scalar_one_or_none() if current >= 9 else None

        if current >= 9 and v9_name not in {
            "canonical_jalali_excel_writer",
            "codal_excel_source_metadata",
        }:
            raise RuntimeError(
                "Migration 9 history is unknown; refusing to reinterpret or upgrade this database."
            )

        legacy_v9 = v9_name == "codal_excel_source_metadata"
        migrations = (
            _legacy_v9_recovery_migration_list()
            if legacy_v9 else tuple(_migration_list())
        )

        # Validate the complete ledger before any schema change. Checking only
        # present post-v9 names would miss a deleted/missing earlier version.
        _validate_migration_history_prefix(
            self.engine, current_version=current, legacy_v9=legacy_v9
        )

        if current == 0 and _baseline_exists(self.engine):
            with self.engine.begin() as connection:
                connection.execute(
                    _INSERT_MIGRATION,
                    {"version": 1, "name": "legacy_baseline", "applied_at": _utc_now_naive()},
                )
            current = 1

        for migration in migrations:
            if migration.version <= current:
                continue
            if migration.apply_connection is not None:
                _execute_connection_migration(self.engine, migration)
            else:
                if migration.apply is None:
                    raise RuntimeError("MIGRATION_CALLBACK_MISSING")
                migration.apply(self.engine)
                with self.engine.begin() as connection:
                    connection.execute(
                        _INSERT_MIGRATION,
                        {"version": migration.version, "name": migration.name, "applied_at": _utc_now_naive()},
                    )
            current = migration.version
        return current
