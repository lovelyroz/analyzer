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

def test_connection_migration_rolls_back_when_ledger_insert_fails(tmp_path):
    engine = _engine_with_ledger(tmp_path / "ledger-failure.db")
    with engine.begin() as connection:
        connection.exec_driver_sql(
            "CREATE TRIGGER reject_migration_ledger BEFORE INSERT ON schema_migrations "
            "BEGIN SELECT RAISE(ABORT, 'injected ledger failure'); END"
        )

    def apply(connection):
        connection.exec_driver_sql(
            "CREATE TABLE migration_side_effect (id INTEGER PRIMARY KEY)"
        )

    try:
        with pytest.raises(Exception, match="injected ledger failure"):
            _execute_connection_migration(
                engine,
                Migration(21, "ledger_failure_probe", apply_connection=apply),
            )
        assert not inspect(engine).has_table("migration_side_effect")
        with engine.connect() as connection:
            assert connection.execute(
                text("SELECT COUNT(*) FROM schema_migrations")
            ).scalar_one() == 0
    finally:
        engine.dispose()


def test_sqlite_migration_uses_one_begin_immediate_and_active_dbapi_transaction(tmp_path):
    engine = _engine_with_ledger(tmp_path / "begin-immediate.db")
    statements = []
    observed_transaction_state = []

    def before_cursor_execute(
        _connection, _cursor, statement, _parameters, _context, _executemany
    ):
        statements.append(statement.strip().upper())

    event.listen(engine, "before_cursor_execute", before_cursor_execute)

    def apply(connection):
        observed_transaction_state.append(
            bool(connection.connection.driver_connection.in_transaction)
        )
        connection.exec_driver_sql(
            "CREATE TABLE migration_side_effect (id INTEGER PRIMARY KEY)"
        )

    try:
        _execute_connection_migration(
            engine,
            Migration(22, "begin_immediate_probe", apply_connection=apply),
        )
        assert statements.count("BEGIN IMMEDIATE") == 1
        assert observed_transaction_state == [True]
    finally:
        event.remove(engine, "before_cursor_execute", before_cursor_execute)
        engine.dispose()


def _enable_foreign_keys_on_connect(engine):
    def enable_foreign_keys(dbapi_connection, _connection_record):
        dbapi_connection.execute("PRAGMA foreign_keys=ON")

    event.listen(engine, "connect", enable_foreign_keys)
    engine.dispose()
    return enable_foreign_keys


def test_foreign_keys_are_disabled_for_migration_and_restored_after_commit(tmp_path):
    engine = _engine_with_ledger(tmp_path / "fk-restore-success.db")
    listener = _enable_foreign_keys_on_connect(engine)
    observed = []

    def apply(connection):
        raw = connection.connection.driver_connection
        observed.append(int(raw.execute("PRAGMA foreign_keys").fetchone()[0]))
        connection.exec_driver_sql(
            "CREATE TABLE migration_side_effect (id INTEGER PRIMARY KEY)"
        )

    try:
        _execute_connection_migration(
            engine,
            Migration(
                23,
                "fk_restore_success_probe",
                apply_connection=apply,
                sqlite_foreign_keys_off=True,
            ),
        )
        assert observed == [0]
        with engine.connect() as connection:
            assert connection.exec_driver_sql(
                "PRAGMA foreign_keys"
            ).scalar_one() == 1
    finally:
        event.remove(engine, "connect", listener)
        engine.dispose()


def test_foreign_keys_are_restored_after_callback_failure(tmp_path):
    engine = _engine_with_ledger(tmp_path / "fk-restore-failure.db")
    listener = _enable_foreign_keys_on_connect(engine)

    def apply(connection):
        connection.exec_driver_sql(
            "CREATE TABLE migration_side_effect (id INTEGER PRIMARY KEY)"
        )
        raise RuntimeError("injected callback failure")

    try:
        with pytest.raises(RuntimeError, match="injected callback failure"):
            _execute_connection_migration(
                engine,
                Migration(
                    24,
                    "fk_restore_callback_failure_probe",
                    apply_connection=apply,
                    sqlite_foreign_keys_off=True,
                ),
            )
        assert not inspect(engine).has_table("migration_side_effect")
        with engine.connect() as connection:
            assert connection.exec_driver_sql(
                "PRAGMA foreign_keys"
            ).scalar_one() == 1
    finally:
        event.remove(engine, "connect", listener)
        engine.dispose()


def test_foreign_key_restore_failure_invalidates_connection_after_commit(tmp_path):
    import sqlite3

    engine = _engine_with_ledger(tmp_path / "fk-restore-invalidate.db")
    listener = _enable_foreign_keys_on_connect(engine)
    invalidations = []

    def on_invalidate(_dbapi_connection, _connection_record, exception):
        invalidations.append(exception)

    event.listen(engine, "invalidate", on_invalidate)

    def apply(connection):
        connection.exec_driver_sql(
            "CREATE TABLE migration_side_effect (id INTEGER PRIMARY KEY)"
        )
        raw = connection.connection.driver_connection

        def deny_foreign_key_restore(action, arg1, arg2, _database, _source):
            if (
                action == sqlite3.SQLITE_PRAGMA
                and str(arg1).lower() == "foreign_keys"
                and str(arg2).upper() == "1"
            ):
                return sqlite3.SQLITE_DENY
            return sqlite3.SQLITE_OK

        raw.set_authorizer(deny_foreign_key_restore)

    try:
        with pytest.raises(
            RuntimeError, match="MIGRATION_COMMITTED_CLEANUP_FAILED"
        ):
            _execute_connection_migration(
                engine,
                Migration(
                    25,
                    "fk_restore_invalidate_probe",
                    apply_connection=apply,
                    sqlite_foreign_keys_off=True,
                ),
            )
        assert len(invalidations) == 1
        with engine.connect() as connection:
            assert connection.exec_driver_sql(
                "PRAGMA foreign_keys"
            ).scalar_one() == 1
            assert connection.execute(
                text("SELECT version, name FROM schema_migrations")
            ).all() == [(25, "fk_restore_invalidate_probe")]
            assert inspect(connection).has_table("migration_side_effect")
    finally:
        event.remove(engine, "invalidate", on_invalidate)
        event.remove(engine, "connect", listener)
        engine.dispose()

