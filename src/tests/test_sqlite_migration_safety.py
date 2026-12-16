from __future__ import annotations

import sqlite3
from pathlib import Path

import pytest

from src.scripts import sqlite_migration_safety as safety


def make_db(path: Path, value: str) -> None:
    connection = sqlite3.connect(path)
    try:
        connection.execute("CREATE TABLE payload (value TEXT NOT NULL)")
        connection.execute("INSERT INTO payload(value) VALUES (?)", (value,))
        connection.execute(
            "CREATE TABLE schema_migrations (version INTEGER PRIMARY KEY, name TEXT NOT NULL, applied_at TEXT NOT NULL)"
        )
        connection.execute(
            "INSERT INTO schema_migrations(version,name,applied_at) VALUES (1,'baseline_schema','now')"
        )
        connection.commit()
    finally:
        connection.close()


def read_value(path: Path) -> str:
    with sqlite3.connect(path) as connection:
        return connection.execute("SELECT value FROM payload").fetchone()[0]


def test_backup_uses_new_destination_and_verifies_integrity_and_ledger(tmp_path):
    source = tmp_path / "source.db"
    backup = tmp_path / "backups" / "source-backup.db"
    make_db(source, "original")

    result = safety.backup_database(source, backup)

    assert result["path"] == str(backup.resolve())
    assert result["ledger"] == ((1, "baseline_schema"),)
    assert read_value(backup) == "original"
    with pytest.raises(safety.SafetyStop, match="overwrite"):
        safety.backup_database(source, backup)


def test_backup_refuses_nonempty_sqlite_sidecar(tmp_path):
    source = tmp_path / "source.db"
    make_db(source, "original")
    Path(str(source) + "-wal").write_bytes(b"active-wal")

    with pytest.raises(safety.SafetyStop, match="sidecar"):
        safety.backup_database(source, tmp_path / "backup.db")


def test_restore_is_atomic_and_preserves_pre_restore_safety_copy(tmp_path):
    backup = tmp_path / "verified-backup.db"
    target = tmp_path / "target.db"
    safety_copy = tmp_path / "target-before-restore.db"
    make_db(backup, "approved")
    make_db(target, "unexpected")
    expected = safety.sha256_file(backup)

    result = safety.restore_database(
        backup, target, expected_backup_sha256=expected, safety_copy=safety_copy
    )

    assert read_value(target) == "approved"
    assert read_value(safety_copy) == "unexpected"
    assert result["restored_sha256"] == expected
    assert result["safety_copy"] == str(safety_copy.resolve())


def test_restore_rejects_wrong_backup_hash_without_touching_target(tmp_path):
    backup = tmp_path / "backup.db"
    target = tmp_path / "target.db"
    make_db(backup, "approved")
    make_db(target, "keep-me")
    before = safety.sha256_file(target)

    with pytest.raises(safety.SafetyStop, match="SHA256 mismatch"):
        safety.restore_database(
            backup,
            target,
            expected_backup_sha256="0" * 64,
            safety_copy=tmp_path / "safety.db",
        )

    assert safety.sha256_file(target) == before
    assert read_value(target) == "keep-me"


def test_restore_refuses_existing_safety_copy_without_touching_target(tmp_path):
    backup = tmp_path / "backup.db"
    target = tmp_path / "target.db"
    safety_copy = tmp_path / "safety.db"
    make_db(backup, "approved")
    make_db(target, "keep-me")
    safety_copy.write_bytes(b"do-not-overwrite")
    before = safety.sha256_file(target)

    with pytest.raises(safety.SafetyStop, match="safety copy"):
        safety.restore_database(
            backup,
            target,
            expected_backup_sha256=safety.sha256_file(backup),
            safety_copy=safety_copy,
        )

    assert safety.sha256_file(target) == before
    assert safety_copy.read_bytes() == b"do-not-overwrite"


@pytest.mark.parametrize("suffix", [".failed-restore", ".rollback.tmp"])
def test_restore_refuses_existing_rollback_artifact_paths_before_touching_target(tmp_path, suffix):
    backup = tmp_path / "backup.db"
    target = tmp_path / "target.db"
    make_db(backup, "approved")
    make_db(target, "keep-me")
    artifact = target.with_name(target.name + suffix)
    artifact.write_bytes(b"preserve-existing-evidence")
    before = safety.sha256_file(target)

    with pytest.raises(safety.SafetyStop, match="path already exists"):
        safety.restore_database(
            backup,
            target,
            expected_backup_sha256=safety.sha256_file(backup),
            safety_copy=tmp_path / "safety.db",
        )

    assert safety.sha256_file(target) == before
    assert artifact.read_bytes() == b"preserve-existing-evidence"
    assert not (tmp_path / "safety.db").exists()


def test_restore_post_replace_verification_failure_rolls_back_target(tmp_path, monkeypatch):
    backup = tmp_path / "backup.db"
    target = tmp_path / "target.db"
    safety_copy = tmp_path / "safety.db"
    make_db(backup, "approved")
    make_db(target, "original-target")
    expected = safety.sha256_file(backup)
    real_verify = safety.verify_database
    target_checks = 0

    def fail_first_target_postcheck(path, **kwargs):
        nonlocal target_checks
        if Path(path).resolve() == target.resolve() and kwargs.get("expected_sha256") == expected:
            target_checks += 1
            if target_checks == 1:
                raise safety.SafetyStop("injected post-replace verification failure")
        return real_verify(path, **kwargs)

    monkeypatch.setattr(safety, "verify_database", fail_first_target_postcheck)
    with pytest.raises(safety.SafetyStop, match="injected"):
        safety.restore_database(
            backup, target, expected_backup_sha256=expected, safety_copy=safety_copy
        )

    assert read_value(target) == "original-target"
    assert read_value(safety_copy) == "original-target"
    assert safety.sha256_file(target) == safety.sha256_file(safety_copy)
    assert (tmp_path / "target.db.failed-restore").is_file()


def test_disposable_backup_mutate_restore_recovery_drill_verifies_exact_state(tmp_path):
    source = tmp_path / "recovery-source.db"
    backup = tmp_path / "recovery-backup.db"
    target = tmp_path / "recovery-target.db"
    safety_copy = tmp_path / "recovery-target-before-restore.db"

    with sqlite3.connect(source) as connection:
        connection.execute("PRAGMA foreign_keys=ON")
        connection.execute("CREATE TABLE parent (id INTEGER PRIMARY KEY, payload TEXT NOT NULL)")
        connection.execute(
            "CREATE TABLE child (id INTEGER PRIMARY KEY, parent_id INTEGER NOT NULL "
            "REFERENCES parent(id), payload TEXT NOT NULL)"
        )
        connection.execute("INSERT INTO parent(id,payload) VALUES (1,'approved-parent')")
        connection.execute(
            "INSERT INTO child(id,parent_id,payload) VALUES (10,1,'approved-child')"
        )
        connection.execute(
            "CREATE TABLE schema_migrations (version INTEGER PRIMARY KEY, name TEXT NOT NULL, applied_at TEXT NOT NULL)"
        )
        connection.execute(
            "INSERT INTO schema_migrations(version,name,applied_at) "
            "VALUES (13,'valid_jalali_and_derived_input_guards_after_legacy_v9','now')"
        )

    source_hash_before = safety.sha256_file(source)
    source_report = safety.verify_database(source)
    backup_report = safety.backup_database(source, backup)
    assert safety.sha256_file(source) == source_hash_before
    assert backup_report["ledger"] == source_report["ledger"]

    make_db(target, "pre-restore-target")
    target_hash_before = safety.sha256_file(target)
    result = safety.restore_database(
        backup,
        target,
        expected_backup_sha256=str(backup_report["sha256"]),
        safety_copy=safety_copy,
    )

    assert result["restored_sha256"] == backup_report["sha256"]
    assert safety.sha256_file(source) == source_hash_before
    assert safety.sha256_file(target) == backup_report["sha256"]
    assert safety.sha256_file(safety_copy) == result["safety_copy_sha256"]
    assert read_value(safety_copy) == "pre-restore-target"
    safety_copy_report = safety.verify_database(
        safety_copy,
        expected_sha256=str(result["safety_copy_sha256"]),
    )
    assert safety_copy_report["ledger"] == ((1, "baseline_schema"),)
    restored = safety.verify_database(
        target,
        expected_sha256=str(backup_report["sha256"]),
        expected_ledger=source_report["ledger"],
    )
    assert restored["ledger"] == (
        (13, "valid_jalali_and_derived_input_guards_after_legacy_v9"),
    )
    with sqlite3.connect(target) as connection:
        assert connection.execute(
            "SELECT payload FROM parent WHERE id=1"
        ).fetchone() == ("approved-parent",)
        assert connection.execute(
            "SELECT payload FROM child WHERE id=10 AND parent_id=1"
        ).fetchone() == ("approved-child",)
        assert connection.execute("PRAGMA integrity_check").fetchall() == [("ok",)]
        assert connection.execute("PRAGMA foreign_key_check").fetchall() == []
