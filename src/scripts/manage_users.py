"""Bootstrap the first local application administrator.

Run from the repository root after deploying the application schema:
python -m src.scripts.manage_users bootstrap-admin
"""
from __future__ import annotations

import argparse
import getpass

from src.core.database import SessionLocal, engine
from src.migrations.runner import MigrationRunner
from src.authentication import AuthenticationError, create_initial_admin


def main() -> int:
    parser = argparse.ArgumentParser(description="Manage local Analyzer accounts")
    parser.add_argument("command", choices=("bootstrap-admin",))
    args = parser.parse_args()
    MigrationRunner(engine).upgrade()
    if args.command == "bootstrap-admin":
        username = input("Admin username: ").strip()
        display_name = input("Admin display name: ").strip()
        password = getpass.getpass("Admin password (minimum 12 characters): ")
        confirmation = getpass.getpass("Confirm password: ")
        if password != confirmation:
            print("Passwords do not match.")
            return 2
        session = SessionLocal()
        try:
            create_initial_admin(
                session, username=username, display_name=display_name,
                password=password,
            )
            session.commit()
        except (AuthenticationError, Exception) as exc:
            session.rollback()
            print(f"Administrator bootstrap failed: {exc}")
            return 1
        finally:
            session.close()
        print("Initial administrator created.")
        return 0
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
