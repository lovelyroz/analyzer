from src.core.database import engine
from src.core.logging_config import configure_logging, install_exception_hooks
from src.core.service_operation_logging import service_operation
from src.migrations.runner import MigrationRunner


@service_operation("cli.migrate_db.upgrade_schema")
def upgrade_database() -> int:
    return MigrationRunner(engine).upgrade()


def main() -> None:
    configure_logging("migrate_db")
    install_exception_hooks("migrate_db")
    try:
        version = upgrade_database()
    except Exception:
        print("Database migration failed. See logs/migrate_db.log.")
        raise SystemExit(1)
    print(f"Database schema upgraded to version {version}.")


if __name__ == "__main__":
    main()
