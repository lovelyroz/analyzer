# scripts/init_db.py
from src.core.database import engine, Base
from src.core.logging_config import configure_logging, install_exception_hooks
from src.core.service_operation_logging import service_operation

# Import all models so SQLAlchemy registers every table before create_all().
from src.models.entity import Industry, Company
from src.models.period import FinancialPeriod
from src.models.report import Report, ReportVersion
from src.models.normalized import (
    DerivedFinancialFact,
    DerivedFinancialFactInput,
    FinancialMetric,
    MappingDecision,
    MappingRule,
    NormalizedFinancialFact,
    RawFinancialFact,
)
from src.models.normalized_provenance import NormalizedFinancialFactInput
from src.models.fx import FXRate, FXConversionRule
from src.models.market import MarketDaily, MarketDailyCorrection
from src.models.application_user import ApplicationUser
from src.models.application_session import ApplicationSession
from src.models.share_action import ShareCountHistory, CorporateAction
from src.models.audit import IngestionRun


@service_operation("cli.init_db.create_tables")
def init_db():
    print("در حال ساخت جداول پایگاه داده SQLite...")
    # Seed history is introduced only by its registered forward-only migration.
    # Keep metadata bootstrap from bypassing the append-only trigger installation.
    tables = [
        table for table in Base.metadata.sorted_tables
        if table.name not in {"industry_catalog_seed_history", "application_users", "application_sessions", "market_daily_corrections"}
    ]
    Base.metadata.create_all(bind=engine, tables=tables)
    print("جداول با موفقیت ساخته شدند.")


def main() -> None:
    configure_logging("init_db")
    install_exception_hooks("init_db")
    try:
        init_db()
    except Exception:
        print("Database initialization failed. See logs/init_db.log.")
        raise SystemExit(1)


if __name__ == "__main__":
    main()
