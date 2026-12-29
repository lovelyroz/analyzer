"""Consistent, non-destructive SQLite online backups."""
from __future__ import annotations

from src.core.service_operation_logging import service_operation

from contextlib import closing
from datetime import datetime, timezone
import os
from pathlib import Path
import sqlite3
from urllib.parse import quote

from src.core.database import engine


class DatabaseBackupError(RuntimeError):
    """Stable failure code for the backup API."""

    def __init__(self, code: str) -> None:
        self.code = code
        super().__init__(code)


@service_operation("backup.service.create_database_backup")
def create_database_backup(
    backup_directory: str | Path | None = None,
) -> dict[str, object]:
    """Create and verify a timestamped SQLite snapshot using the online API.

    The live database is opened read-only. SQLite's backup API includes a
    consistent snapshot when WAL mode is enabled; source DB/WAL files are
    never copied, renamed, checkpointed, or modified by this service.
    """
    database_name = engine.url.database
    if not database_name or database_name == ":memory:":
        raise DatabaseBackupError("BACKUP_SOURCE_NOT_FILE_BASED")
    source_path = Path(database_name).expanduser().resolve()
    if not source_path.is_file():
        raise DatabaseBackupError("BACKUP_SOURCE_NOT_FOUND")

    configured_directory = (
        backup_directory
        if backup_directory is not None
        else os.environ.get("ANALYZER_BACKUP_DIR", "backups")
    )
    target_directory = Path(configured_directory).expanduser().resolve()
    try:
        target_directory.mkdir(parents=True, exist_ok=True)
    except OSError as exc:
        raise DatabaseBackupError("BACKUP_DIRECTORY_UNAVAILABLE") from exc

    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S.%fZ")
    destination = target_directory / f"analyzer-{stamp}.sqlite3"
    suffix = 1
    while destination.exists():
        destination = target_directory / f"analyzer-{stamp}-{suffix}.sqlite3"
        suffix += 1

    source_uri = f"file:{quote(str(source_path))}?mode=ro"
    try:
        # Exclusive creation prevents accidental overwrite even under a
        # concurrent backup request with the same timestamp.
        with destination.open("xb"):
            pass
        with closing(sqlite3.connect(
            source_uri, uri=True, timeout=30.0
        )) as source:
            source.execute("PRAGMA busy_timeout=30000")
            with closing(sqlite3.connect(
                str(destination), timeout=30.0
            )) as target:
                source.backup(target, pages=256, sleep=0.1)
                result = target.execute("PRAGMA integrity_check").fetchone()
                if not result or result[0] != "ok":
                    raise DatabaseBackupError("BACKUP_INTEGRITY_CHECK_FAILED")
        size = destination.stat().st_size
        if size <= 0:
            raise DatabaseBackupError("BACKUP_ARTIFACT_EMPTY")
        return {
            "path": str(destination),
            "size_bytes": size,
            "integrity": "ok",
            "source": str(source_path),
        }
    except DatabaseBackupError:
        destination.unlink(missing_ok=True)
        raise
    except (OSError, sqlite3.Error) as exc:
        destination.unlink(missing_ok=True)
        raise DatabaseBackupError("BACKUP_CREATION_FAILED") from exc
