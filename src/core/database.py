from __future__ import annotations

import logging
import os
import re
import weakref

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

_session_logger = logging.getLogger("analyzer.database.session")
_instrumented_session_factories: weakref.WeakSet = weakref.WeakSet()
_REQUEST_ID_RE = re.compile(r"[A-Za-z0-9._:-]{1,80}")
_METHOD_RE = re.compile(r"[A-Z]{1,12}")
_PATH_RE = re.compile(r"/[A-Za-z0-9_./{}:-]{0,240}")


def _session_log_context(session) -> tuple[str, str, str]:
    """Return only allow-listed correlation metadata; never serialize session.info."""
    context = session.info.get("analyzer_logging_context")
    if not isinstance(context, dict):
        return "unavailable", "unavailable", "unavailable"
    request_id = context.get("request_id")
    method = context.get("method")
    path = context.get("path")
    return (
        request_id if isinstance(request_id, str) and _REQUEST_ID_RE.fullmatch(request_id) else "unavailable",
        method if isinstance(method, str) and _METHOD_RE.fullmatch(method) else "unavailable",
        path if isinstance(path, str) and _PATH_RE.fullmatch(path) else "unavailable",
    )


def install_session_transaction_logging(session_factory) -> None:
    """Install safe transaction telemetry once for sessions created by a factory."""
    if session_factory in _instrumented_session_factories:
        return

    def transaction_started(session, transaction, connection) -> None:
        request_id, method, path = _session_log_context(session)
        _session_logger.info(
            "db_transaction_started request_id=%s method=%s path=%s",
            request_id, method, path,
        )

    def transaction_committed(session) -> None:
        request_id, method, path = _session_log_context(session)
        _session_logger.info(
            "db_transaction_committed request_id=%s method=%s path=%s",
            request_id, method, path,
        )

    def transaction_rolled_back(session) -> None:
        request_id, method, path = _session_log_context(session)
        _session_logger.warning(
            "db_transaction_rolled_back request_id=%s method=%s path=%s",
            request_id, method, path,
        )

    event.listen(session_factory, "after_begin", transaction_started)
    event.listen(session_factory, "after_commit", transaction_committed)
    event.listen(session_factory, "after_rollback", transaction_rolled_back)
    _instrumented_session_factories.add(session_factory)


install_session_transaction_logging(SessionLocal)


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
