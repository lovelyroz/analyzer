import pytest

from src.core.database import (
    DEFAULT_DEVELOPMENT_DATABASE_URL,
    resolve_database_settings,
)


def test_development_defaults_to_existing_database_without_moving_it():
    assert resolve_database_settings({}) == (
        "development",
        DEFAULT_DEVELOPMENT_DATABASE_URL,
    )


def test_test_environment_can_select_an_independent_database():
    assert resolve_database_settings({
        "ANALYZER_ENV": "test",
        "ANALYZER_DATABASE_URL": "sqlite:///./data/analyzer-test.sqlite3",
    }) == ("test", "sqlite:///./data/analyzer-test.sqlite3")


def test_production_requires_explicit_database_and_backup_paths():
    with pytest.raises(RuntimeError, match="PRODUCTION_DATABASE_URL_REQUIRED"):
        resolve_database_settings({"ANALYZER_ENV": "production"})

    with pytest.raises(RuntimeError, match="PRODUCTION_BACKUP_DIR_REQUIRED"):
        resolve_database_settings({
            "ANALYZER_ENV": "production",
            "ANALYZER_DATABASE_URL": "sqlite:///./data/analyzer-production.sqlite3",
        })


def test_invalid_environment_and_non_sqlite_database_are_rejected():
    with pytest.raises(RuntimeError, match="ANALYZER_ENV_INVALID"):
        resolve_database_settings({"ANALYZER_ENV": "staging"})

    with pytest.raises(RuntimeError, match="DATABASE_URL_MUST_BE_SQLITE"):
        resolve_database_settings({
            "ANALYZER_DATABASE_URL": "postgresql://localhost/analyzer",
        })


def test_empty_database_url_is_not_silently_replaced_by_default():
    with pytest.raises(RuntimeError, match="ANALYZER_DATABASE_URL_EMPTY"):
        resolve_database_settings({"ANALYZER_DATABASE_URL": " "})
