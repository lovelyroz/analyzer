from __future__ import annotations

import os

from sqlalchemy import create_engine, event
from sqlalchemy.orm import declarative_base, sessionmaker


DEFAULT_DEVELOPMENT_DATABASE_URL = "sqlite:///./tehran_stock.db"


def resolve_database_settings(environ=None) -> tuple[str, str]:
    """Resolve the database target before the API process creates its engine.

    Production deliberately has no implicit fallback: it must be pointed at
    an explicitly configured database file so it cannot silently open the
    legacy development database.
    """
    values = os.environ if environ is None else environ
    environment = str(values.get("ANALYZER_ENV", "development")).strip().lower()
    if environment not in {"development", "test", "production"}:
        raise RuntimeError("ANALYZER_ENV_INVALID")

    configured_url = values.get("ANALYZER_DATABASE_URL")
    if configured_url is not None and not configured_url.strip():
        raise RuntimeError("ANALYZER_DATABASE_URL_EMPTY")

    if environment == "production" and not configured_url:
        raise RuntimeError("PRODUCTION_DATABASE_URL_REQUIRED")

    database_url = configured_url or DEFAULT_DEVELOPMENT_DATABASE_URL
    if not database_url.startswith("sqlite:///"):
        raise RuntimeError("DATABASE_URL_MUST_BE_SQLITE")

    if environment == "production" and not values.get("ANALYZER_BACKUP_DIR", "").strip():
        raise RuntimeError("PRODUCTION_BACKUP_DIR_REQUIRED")

    return environment, database_url


DATABASE_ENVIRONMENT, DATABASE_URL = resolve_database_settings()

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False},
)


# فعال‌سازی کلیدهای خارجی در SQLite
@event.listens_for(engine, "connect")
def set_sqlite_pragma(dbapi_connection, connection_record):
    cursor = dbapi_connection.cursor()
    cursor.execute("PRAGMA foreign_keys=ON")
    cursor.close()


SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


def get_runtime_database_identity(session_factory=SessionLocal) -> dict:
    """Return the SQLite file actually opened by this process and close the probe session."""
    session = session_factory()
    try:
        rows = session.connection().exec_driver_sql("PRAGMA database_list").fetchall()
        databases = [
            {"sequence": int(row[0]), "name": str(row[1]), "file": str(row[2] or "")}
            for row in rows
        ]
        return {
            "pid": os.getpid(),
            "environment": DATABASE_ENVIRONMENT,
            "configured_url": engine.url.render_as_string(hide_password=True),
            "databases": databases,
        }
    finally:
        session.close()
