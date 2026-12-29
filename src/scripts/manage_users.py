"""Bootstrap the first local application administrator.

Run from the repository root after deploying the application schema:
python -m src.scripts.manage_users bootstrap-admin
"""
from __future__ import annotations

import argparse
import getpass
import logging

from src.authentication import create_initial_admin
from src.core.database import SessionLocal, engine
from src.core.logging_config import configure_logging, install_exception_hooks
from src.core.service_operation_logging import service_operation
from src.migrations.runner import MigrationRunner


logger = logging.getLogger("analyzer.cli.manage_users")


@service_operation("cli.manage_users.bootstrap_admin")
def _bootstrap_admin() -> int:
    MigrationRunner(engine).upgrade()
    username = input("Admin username: ").strip()
    display_name = input("Admin display name: ").strip()
    password = getpass.getpass("Admin password (minimum 12 characters): ")
    confirmation = getpass.getpass("Confirm password: ")
    if password != confirmation:
        logger.warning("admin_bootstrap_rejected error_code=PASSWORD_CONFIRMATION_MISMATCH")
        print("Passwords do not match.")
        return 2

    session = SessionLocal()
    try:
        create_initial_admin(
            session, username=username, display_name=display_name,
            password=password,
        )
        session.commit()
    except Exception:
        session.rollback()
        raise
    finally:
        session.close()

    print("Initial administrator created.")
    return 0


def main() -> int:
    configure_logging("manage_users")
    install_exception_hooks("manage_users")
    parser = argparse.ArgumentParser(description="Manage local Analyzer accounts")
    parser.add_argument("command", choices=("bootstrap-admin",))
    args = parser.parse_args()
    if args.command != "bootstrap-admin":
        return 2
    try:
        return _bootstrap_admin()
    except Exception:
        # service_operation records only safe failure metadata; never print exception text.
        print("Administrator bootstrap failed. See logs/manage_users.log.")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
