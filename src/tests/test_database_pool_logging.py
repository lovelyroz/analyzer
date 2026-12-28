from __future__ import annotations

import logging
from pathlib import Path

import pytest
from sqlalchemy import create_engine, text

from src.core.database import install_database_pool_logging
from src.core.logging_config import configure_logging


def _flush_analyzer_handlers() -> None:
    for handler in logging.getLogger("analyzer").handlers:
        handler.flush()


def test_database_pool_events_log_connection_lifecycle_without_sql_or_values(
    tmp_path: Path,
) -> None:
    path = configure_logging("database_pool_test", log_dir=tmp_path)
    test_engine = create_engine("sqlite://")
    install_database_pool_logging(test_engine)

    with test_engine.connect() as connection:
        connection.execute(text("SELECT 1"))

    test_engine.dispose()
    _flush_analyzer_handlers()
    content = path.read_text(encoding="utf-8")

    assert "db_connection_created" in content
    assert "db_connection_checked_out" in content
    assert "db_connection_checked_in" in content
    assert "db_connection_closed" in content
    assert "SELECT 1" not in content
    test_engine.dispose()


def test_database_driver_errors_log_type_only_not_sql_or_bound_values(
    tmp_path: Path,
) -> None:
    path = configure_logging("database_error_test", log_dir=tmp_path)
    test_engine = create_engine("sqlite://")
    install_database_pool_logging(test_engine)

    with test_engine.connect() as connection:
        with pytest.raises(Exception):
            connection.execute(
                text("SELECT * FROM missing_table WHERE secret='do-not-log-this'")
            )

    _flush_analyzer_handlers()
    content = path.read_text(encoding="utf-8")

    assert "db_driver_error" in content
    assert "OperationalError" in content
    assert "missing_table" not in content
    assert "do-not-log-this" not in content
    test_engine.dispose()


def test_database_pool_logging_installation_is_idempotent() -> None:
    test_engine = create_engine("sqlite://")
    install_database_pool_logging(test_engine)
    first_listeners = len(test_engine.pool.dispatch.checkout)
    install_database_pool_logging(test_engine)
    second_listeners = len(test_engine.pool.dispatch.checkout)

    assert first_listeners == second_listeners
    test_engine.dispose()
