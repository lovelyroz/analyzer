from __future__ import annotations

import os

from sqlalchemy import create_engine, event
from sqlalchemy.orm import declarative_base, sessionmaker

# مسیر فایل پایگاه داده SQLite
DATABASE_URL = "sqlite:///./tehran_stock.db"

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
            "configured_url": engine.url.render_as_string(hide_password=True),
            "databases": databases,
        }
    finally:
        session.close()
