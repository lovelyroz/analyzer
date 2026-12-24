from pathlib import Path

import pytest
from sqlalchemy import create_engine

from src.scripts.init_production_db import _production_target


def test_provisioning_refuses_non_production_environment(tmp_path):
    db = create_engine(f"sqlite:///{tmp_path / 'production.sqlite3'}")
    backup = tmp_path / "backups"
    backup.mkdir()
    with pytest.raises(RuntimeError, match="PRODUCTION_ENVIRONMENT_REQUIRED"):
        _production_target(db, "development", str(backup))
    db.dispose()


def test_provisioning_requires_absolute_new_database_path(tmp_path):
    backup = tmp_path / "backups"
    backup.mkdir()
    relative = create_engine("sqlite:///relative-production.sqlite3")
    with pytest.raises(RuntimeError, match="PRODUCTION_DATABASE_PATH_MUST_BE_ABSOLUTE"):
        _production_target(relative, "production", str(backup))
    relative.dispose()


def test_provisioning_refuses_to_overwrite_existing_database(tmp_path):
    target = tmp_path / "production.sqlite3"
    target.write_bytes(b"do-not-touch")
    backup = tmp_path / "backups"
    backup.mkdir()
    db = create_engine(f"sqlite:///{target}")
    with pytest.raises(RuntimeError, match="PRODUCTION_DATABASE_ALREADY_EXISTS"):
        _production_target(db, "production", str(backup))
    assert target.read_bytes() == b"do-not-touch"
    db.dispose()


def test_provisioning_requires_existing_absolute_backup_directory(tmp_path):
    target = tmp_path / "production.sqlite3"
    db = create_engine(f"sqlite:///{target}")
    with pytest.raises(RuntimeError, match="PRODUCTION_BACKUP_DIRECTORY_MUST_EXIST"):
        _production_target(db, "production", str(tmp_path / "missing"))
    db.dispose()
