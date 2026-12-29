#!/usr/bin/env python3
"""Fail-closed SQLite backup and whole-file restore primitives.

This tool deliberately does not run schema migrations. It requires explicit
source/target paths and never guesses the application's configured database.
Use only while all application writers are stopped.
"""
from __future__ import annotations

import argparse
from contextlib import closing
import hashlib
import logging
import os
from pathlib import Path
import shutil
import sqlite3
import sys
import tempfile

from src.core.logging_config import configure_logging, install_exception_hooks
from src.core.service_operation_logging import service_operation

_logger = logging.getLogger("analyzer.cli")


class SafetyStop(RuntimeError):
    """Raised when a safety precondition or verification fails."""


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def _reject_nonempty_sidecars(path: Path) -> None:
    for suffix in ("-wal", "-shm", "-journal"):
        sidecar = Path(str(path) + suffix)
        if sidecar.exists() and sidecar.stat().st_size:
            raise SafetyStop(f"Non-empty SQLite sidecar; stop and inspect: {sidecar}")


def _connect_readonly(path: Path) -> sqlite3.Connection:
    if not path.is_file():
        raise SafetyStop(f"Database file does not exist: {path}")
    connection = sqlite3.connect(path.resolve().as_uri() + "?mode=ro", uri=True, timeout=5.0)
    connection.execute("PRAGMA query_only=ON")
    return connection


def verify_database(
    path: Path,
    *,
    expected_sha256: str | None = None,
    expected_ledger: tuple[tuple[int, str], ...] | None = None,
) -> dict[str, object]:
    path = path.resolve()
    if not path.is_file():
        raise SafetyStop(f"Database file does not exist: {path}")
    actual_hash = sha256_file(path)
    if expected_sha256 is not None and actual_hash != expected_sha256:
        raise SafetyStop(
            f"SHA256 mismatch for {path}: expected={expected_sha256}; actual={actual_hash}"
        )
    with closing(_connect_readonly(path)) as connection:
        integrity = [row[0] for row in connection.execute("PRAGMA integrity_check")]
        if integrity != ["ok"]:
            raise SafetyStop(f"SQLite integrity_check failed for {path}: {integrity!r}")
        fk_violations = connection.execute("PRAGMA foreign_key_check").fetchall()
        if fk_violations:
            raise SafetyStop(f"SQLite foreign_key_check failed for {path}: {fk_violations[:10]!r}")
        tables = {
            row[0] for row in connection.execute(
                "SELECT name FROM sqlite_master WHERE type='table' AND name='schema_migrations'"
            )
        }
        ledger: tuple[tuple[int, str], ...] = ()
        if tables:
            ledger = tuple(
                (int(row[0]), str(row[1]))
                for row in connection.execute(
                    "SELECT version, name FROM schema_migrations ORDER BY version"
                )
            )
        if expected_ledger is not None and ledger != expected_ledger:
            raise SafetyStop(
                f"Migration ledger mismatch for {path}: expected={expected_ledger!r}; actual={ledger!r}"
            )
    return {"path": str(path), "sha256": actual_hash, "ledger": ledger}


@service_operation("cli.sqlite_migration_safety.backup_database")
def backup_database(source: Path, destination: Path) -> dict[str, object]:
    source = source.resolve()
    destination = destination.resolve()
    if source == destination:
        raise SafetyStop("Source and backup paths must be different.")
    if not source.is_file():
        raise SafetyStop(f"Source database does not exist: {source}")
    if destination.exists():
        raise SafetyStop(f"Refusing to overwrite an existing backup: {destination}")
    _reject_nonempty_sidecars(source)
    destination.parent.mkdir(parents=True, exist_ok=True)

    # O_EXCL makes the destination reservation non-overwriting.
    fd = os.open(destination, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    os.close(fd)
    try:
        with closing(_connect_readonly(source)) as src:
            dst = sqlite3.connect(destination, timeout=5.0)
            try:
                src.backup(dst)
                dst.commit()
            finally:
                dst.close()
        return verify_database(destination)
    except Exception:
        # A failed new backup is not a valid recovery artifact.
        if destination.exists():
            destination.unlink()
        raise


@service_operation("cli.sqlite_migration_safety.restore_database")
def restore_database(
    backup: Path,
    target: Path,
    *,
    expected_backup_sha256: str,
    safety_copy: Path,
) -> dict[str, object]:
    backup = backup.resolve()
    target = target.resolve()
    safety_copy = safety_copy.resolve()
    if backup == target or safety_copy in {backup, target}:
        raise SafetyStop("Backup, target, and safety-copy paths must be distinct.")
    if not target.is_file():
        raise SafetyStop(f"Restore target does not exist: {target}")
    if safety_copy.exists():
        raise SafetyStop(f"Refusing to overwrite safety copy: {safety_copy}")
    if backup.parent == target.parent and backup.name == target.name:
        raise SafetyStop("Invalid backup/target identity.")
    _reject_nonempty_sidecars(target)
    _reject_nonempty_sidecars(backup)
    failed_evidence = target.with_name(target.name + ".failed-restore")
    rollback_stage = target.with_name(target.name + ".rollback.tmp")
    if failed_evidence.exists():
        raise SafetyStop(f"Refusing restore; failed-target evidence path already exists: {failed_evidence}")
    if rollback_stage.exists():
        raise SafetyStop(f"Refusing restore; rollback staging path already exists: {rollback_stage}")

    backup_report = verify_database(backup, expected_sha256=expected_backup_sha256)
    target_report = verify_database(target)
    safety_report = backup_database(target, safety_copy)
    if safety_report["ledger"] != target_report["ledger"]:
        raise SafetyStop("Safety copy ledger differs from pre-restore target.")

    # Stage beside target so os.replace remains a same-volume atomic rename.
    fd, staged_name = tempfile.mkstemp(
        prefix=f".{target.name}.restore-", suffix=".tmp", dir=str(target.parent)
    )
    os.close(fd)
    staged = Path(staged_name)
    try:
        shutil.copy2(backup, staged)
        if sha256_file(staged) != expected_backup_sha256:
            raise SafetyStop("Staged restore hash differs from the verified backup.")
        verify_database(staged, expected_sha256=expected_backup_sha256)
        os.replace(staged, target)
        try:
            restored = verify_database(target, expected_sha256=expected_backup_sha256)
        except Exception:
            # Preserve the failed target as evidence before attempting rollback.
            os.replace(target, failed_evidence)
            shutil.copy2(safety_copy, rollback_stage)
            os.replace(rollback_stage, target)
            verify_database(target, expected_sha256=str(safety_report["sha256"]))
            raise
        return {
            "target": str(target),
            "restored_sha256": restored["sha256"],
            "safety_copy": str(safety_copy),
            "safety_copy_sha256": safety_report["sha256"],
            "backup_sha256": backup_report["sha256"],
        }
    finally:
        staged.unlink(missing_ok=True)


@service_operation("cli.sqlite_migration_safety.main")
def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    backup_parser = commands.add_parser("backup", help="Create and verify a new SQLite backup.")
    backup_parser.add_argument("--source", required=True, type=Path)
    backup_parser.add_argument("--destination", required=True, type=Path)
    restore_parser = commands.add_parser("restore", help="Restore a hash-pinned backup atomically.")
    restore_parser.add_argument("--backup", required=True, type=Path)
    restore_parser.add_argument("--target", required=True, type=Path)
    restore_parser.add_argument("--expected-backup-sha256", required=True)
    restore_parser.add_argument("--safety-copy", required=True, type=Path)
    args = parser.parse_args(argv)
    if args.command == "backup":
        result = backup_database(args.source, args.destination)
    else:
        result = restore_database(
            args.backup,
            args.target,
            expected_backup_sha256=args.expected_backup_sha256,
            safety_copy=args.safety_copy,
        )
    for key, value in result.items():
        print(f"{key.upper()}={value}")
    print("SAFETY_OPERATION=PASS")
    return 0


if __name__ == "__main__":
    configure_logging("cli")
    install_exception_hooks("cli")
    try:
        raise SystemExit(main())
    except (SafetyStop, OSError, sqlite3.Error) as exc:
        _logger.error("cli_operation_failed operation=cli.sqlite_migration_safety.main error_type=%s", type(exc).__name__)
        print("SAFETY_OPERATION=STOP: see sanitized operation log for diagnostics.", file=sys.stderr)
        raise SystemExit(2)
