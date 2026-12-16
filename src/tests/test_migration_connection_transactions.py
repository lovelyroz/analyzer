from __future__ import annotations

import pytest
from sqlalchemy import create_engine, event, inspect, text

from src.migrations.runner import Migration, _execute_connection_migration


def _engine_with_ledger(path):
    engine = create_engine(f"sqlite:///{path}")
    with engine.begin() as connection:
        connection.exec_driver_sql(
            "CREATE TABLE schema_migrations ("
            "version INTEGER PRIMARY KEY, "
            "name VARCHAR(200) NOT NULL, "
            "applied_at DATETIME NOT NULL)"
        )
    return engine


def test_connection_migration_rolls_back_ddl_and_ledger_together(tmp_path):
    engine = _engine_with_ledger(tmp_path / "atomic-rollback.db")

    def apply(connection):
        connection.exec_driver_sql(
            "CREATE TABLE migration_side_effect (id INTEGER PRIMARY KEY)"
        )
        raise RuntimeError("injected failure after DDL")

    migration = Migration(
        20,
        "atomic_rollback_probe",
        apply_connection=apply,
    )
    try:
        with pytest.raises(RuntimeError, match="injected failure after DDL"):
            _execute_connection_migration(engine, migration)

        assert not inspect(engine).has_table("migration_side_effect")
        with engine.connect() as connection:
            rows = connection.execute(
                text("SELECT version, name FROM schema_migrations")
            ).all()
        assert rows == []
    finally:
        engine.dispose()


def test_connection_migration_commits_ddl_and_ledger_on_one_checkout(tmp_path):
    engine = _engine_with_ledger(tmp_path / "atomic-commit.db")
    checkouts = []
    migration_connection_ids = []

    def on_checkout(_dbapi_connection, _connection_record, _connection_proxy):
        checkouts.append(id(_dbapi_connection))

    event.listen(engine, "checkout", on_checkout)

    def apply(connection):
        migration_connection_ids.append(id(connection.connection.driver_connection))
        connection.exec_driver_sql(
            "CREATE TABLE migration_side_effect (id INTEGER PRIMARY KEY)"
        )
        connection.exec_driver_sql(
            "INSERT INTO migration_side_effect(id) VALUES (7)"
        )

    migration = Migration(
        20,
        "atomic_commit_probe",
        apply_connection=apply,
    )
    try:
        _execute_connection_migration(engine, migration)
        assert len(checkouts) == 1
        assert checkouts[0] == migration_connection_ids[0]

        assert inspect(engine).has_table("migration_side_effect")
        with engine.connect() as connection:
            assert connection.execute(
                text("SELECT id FROM migration_side_effect")
            ).scalar_one() == 7
            ledger = connection.execute(
                text("SELECT version, name FROM schema_migrations")
            ).all()
        assert ledger == [(20, "atomic_commit_probe")]
        # The migration callback and ledger insert share the executor's single
        # checked-out DBAPI connection; later assertions use separate checkouts.
    finally:
        event.remove(engine, "checkout", on_checkout)
        engine.dispose()
