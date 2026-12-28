from __future__ import annotations

import logging

from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker

from src.core.database import install_session_transaction_logging


def test_session_factory_logs_transaction_boundaries_without_session_payloads(caplog):
    engine = create_engine("sqlite://")
    factory = sessionmaker(bind=engine)
    install_session_transaction_logging(factory)
    install_session_transaction_logging(factory)

    session = factory()
    session.info["analyzer_logging_context"] = {
        "request_id": "request-123",
        "method": "POST",
        "path": "/api/v1/companies",
        "password": "must-not-appear",
        "payload": {"token": "must-not-appear"},
    }

    with caplog.at_level(logging.INFO, logger="analyzer.database.session"):
        session.execute(text("SELECT 1"))
        session.commit()
        session.execute(text("SELECT 1"))
        session.rollback()

    messages = [record.getMessage() for record in caplog.records]
    assert sum("db_transaction_started" in message for message in messages) == 2
    assert sum("db_transaction_committed" in message for message in messages) == 1
    assert sum("db_transaction_rolled_back" in message for message in messages) == 1
    assert all("request-123" in message for message in messages)
    assert all("/api/v1/companies" in message for message in messages)
    assert all("must-not-appear" not in message for message in messages)
    assert all("password" not in message for message in messages)
    session.close()
    engine.dispose()


def test_session_factory_logs_unscoped_sessions_without_serializing_info(caplog):
    engine = create_engine("sqlite://")
    factory = sessionmaker(bind=engine)
    install_session_transaction_logging(factory)

    session = factory()
    session.info["unrelated_private_data"] = "private-value"
    with caplog.at_level(logging.INFO, logger="analyzer.database.session"):
        session.execute(text("SELECT 1"))
        session.commit()

    messages = [record.getMessage() for record in caplog.records]
    assert any("db_transaction_started" in message for message in messages)
    assert any("db_transaction_committed" in message for message in messages)
    assert all("private-value" not in message for message in messages)
    session.close()
    engine.dispose()
