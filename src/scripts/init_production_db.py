"""Safely provision a brand-new production SQLite database.

Run with ANALYZER_ENV=production, explicit ANALYZER_DATABASE_URL and
ANALYZER_BACKUP_DIR, then: python -m src.scripts.init_production_db
The command refuses non-production mode and never connects to the development database.
"""
from __future__ import annotations

import argparse
import getpass
import os
from pathlib import Path
import tempfile

from sqlalchemy import create_engine, event, text
from sqlalchemy.engine import URL
from sqlalchemy.orm import sessionmaker

from src.core.database import DATABASE_ENVIRONMENT, engine as configured_engine
from src.authentication import create_initial_admin
from src.migrations.runner import MigrationRunner


def _production_target(configured_engine, environment: str, backup_dir: str) -> tuple[Path, Path]:
    if environment != "production":
        raise RuntimeError("PRODUCTION_ENVIRONMENT_REQUIRED")
    database_value = configured_engine.url.database
    if not database_value or database_value == ":memory:":
        raise RuntimeError("PRODUCTION_DATABASE_FILE_REQUIRED")
    database_path = Path(database_value).expanduser()
    if not database_path.is_absolute():
        raise RuntimeError("PRODUCTION_DATABASE_PATH_MUST_BE_ABSOLUTE")
    if not database_path.parent.is_dir():
        raise RuntimeError("PRODUCTION_DATABASE_PARENT_MISSING")
    if database_path.exists():
        raise RuntimeError("PRODUCTION_DATABASE_ALREADY_EXISTS")
    backup_path = Path(backup_dir).expanduser()
    if not backup_path.is_absolute() or not backup_path.is_dir():
        raise RuntimeError("PRODUCTION_BACKUP_DIRECTORY_MUST_EXIST")
    if not os.access(backup_path, os.W_OK):
        raise RuntimeError("PRODUCTION_BACKUP_DIRECTORY_NOT_WRITABLE")
    return database_path, backup_path


def provision_production_database(
    *, configured_engine, environment: str, backup_dir: str,
    username: str, display_name: str, password: str,
) -> Path:
    target, _backup = _production_target(configured_engine, environment, backup_dir)
    fd, temporary_name = tempfile.mkstemp(
        prefix=target.name + ".provisioning-",
        suffix=".sqlite3",
        dir=str(target.parent),
    )
    os.close(fd)
    temporary_path = Path(temporary_name)
    temporary_engine = create_engine(
        URL.create("sqlite", database=str(temporary_path)),
        connect_args={"check_same_thread": False},
    )

    @event.listens_for(temporary_engine, "connect")
    def _enable_foreign_keys(dbapi_connection, _connection_record):
        cursor = dbapi_connection.cursor()
        cursor.execute("PRAGMA foreign_keys=ON")
        cursor.close()
    try:
        # Apply the same ordered, forward-only schema history as the application.
        final_version = MigrationRunner(temporary_engine).upgrade()
        if final_version not in {30, 31}:
            raise RuntimeError("PRODUCTION_SCHEMA_VERSION_UNEXPECTED")

        Session = sessionmaker(autocommit=False, autoflush=False, bind=temporary_engine)
        session = Session()
        try:
            create_initial_admin(
                session,
                username=username,
                display_name=display_name,
                password=password,
            )
            session.commit()
            admin_count = session.execute(
                text("SELECT COUNT(*) FROM application_users WHERE role='ADMIN' AND is_active=1")
            ).scalar_one()
            if admin_count != 1:
                raise RuntimeError("PRODUCTION_INITIAL_ADMIN_VERIFICATION_FAILED")
        except Exception:
            session.rollback()
            raise
        finally:
            session.close()

        with temporary_engine.connect() as connection:
            integrity = connection.exec_driver_sql("PRAGMA integrity_check").scalar_one()
            if integrity != "ok":
                raise RuntimeError("PRODUCTION_DATABASE_INTEGRITY_CHECK_FAILED")
            foreign_key_errors = connection.exec_driver_sql("PRAGMA foreign_key_check").fetchall()
            if foreign_key_errors:
                raise RuntimeError("PRODUCTION_DATABASE_FOREIGN_KEY_CHECK_FAILED")
            versions = connection.execute(
                text("SELECT MAX(version) FROM schema_migrations")
            ).scalar_one()
            if int(versions or 0) != final_version:
                raise RuntimeError("PRODUCTION_MIGRATION_LEDGER_VERIFICATION_FAILED")

        temporary_engine.dispose()

        # Reserve the destination without overwriting a file created concurrently.
        reservation_fd = os.open(
            str(target), os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600
        )
        os.close(reservation_fd)
        try:
            os.replace(temporary_path, target)
        except Exception:
            target.unlink(missing_ok=True)
            raise
        return target
    except Exception:
        temporary_engine.dispose()
        temporary_path.unlink(missing_ok=True)
        Path(str(temporary_path) + "-wal").unlink(missing_ok=True)
        Path(str(temporary_path) + "-shm").unlink(missing_ok=True)
        raise


def main() -> int:
    parser = argparse.ArgumentParser(description="Provision an empty production SQLite database.")
    parser.add_argument(
        "--confirm-create-production-database",
        action="store_true",
        help="Explicitly authorize creation of the configured new production database file.",
    )
    args = parser.parse_args()
    if not args.confirm_create_production_database:
        parser.error("Pass --confirm-create-production-database to authorize provisioning.")

    target, backup = _production_target(
        configured_engine,
        DATABASE_ENVIRONMENT,
        os.environ.get("ANALYZER_BACKUP_DIR", ""),
    )
    print(f"Production database target: {target}")
    print(f"Backup directory: {backup}")
    username = input("Initial administrator username: ").strip()
    display_name = input("Initial administrator display name: ").strip()
    password = getpass.getpass("Initial administrator password (minimum 12 characters): ")
    repeated = getpass.getpass("Repeat password: ")
    if password != repeated:
        parser.error("Passwords do not match.")

    created = provision_production_database(
        configured_engine=configured_engine,
        environment=DATABASE_ENVIRONMENT,
        backup_dir=str(backup),
        username=username,
        display_name=display_name,
        password=password,
    )
    print(f"Production database provisioned and verified: {created}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
