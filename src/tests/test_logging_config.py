from __future__ import annotations

import logging
from pathlib import Path
import multiprocessing


def _write_process_log(log_dir: str, worker_id: str) -> None:
    path = configure_logging("multiprocess", log_dir=log_dir)
    logger = logging.getLogger("analyzer.multiprocess.worker")
    for index in range(40):
        logger.info("concurrent_worker_event worker_id=%s index=%s", worker_id, index)
    for handler in logging.getLogger("analyzer").handlers:
        handler.flush()

from src.core.logging_config import configure_logging


def test_configure_logging_writes_structured_process_log(tmp_path: Path) -> None:
    path = configure_logging("test_component", log_dir=tmp_path)
    logging.getLogger("analyzer.test").info("operation_completed operation_id=abc123")
    for handler in logging.getLogger("analyzer").handlers:
        handler.flush()

    content = path.read_text(encoding="utf-8")
    assert "logging_initialized" in content
    assert "operation_completed" in content
    assert "pid=" in content
    assert f"path={path}" not in content


def test_configure_logging_restricts_posix_file_permissions(tmp_path: Path) -> None:
    import os
    import stat

    if os.name != "posix":
        return
    # Explicit caller-owned directories may be shared; configuring logging
    # must not silently change their permissions.
    os.chmod(tmp_path, 0o750)
    path = configure_logging("private_permissions", log_dir=tmp_path)
    directory_mode = stat.S_IMODE(tmp_path.stat().st_mode)
    file_mode = stat.S_IMODE(path.stat().st_mode)
    assert directory_mode == 0o750
    assert file_mode == 0o600


def test_configure_logging_keeps_application_owned_directory_private(
    tmp_path: Path, monkeypatch
) -> None:
    import os
    import stat
    import src.core.logging_config as logging_config

    if os.name != "posix":
        return
    private_dir = tmp_path / "application-logs"
    monkeypatch.setattr(logging_config, "_LOG_DIR", private_dir)
    path = configure_logging("default_private_dir", log_dir=None)

    assert path.parent == private_dir
    assert stat.S_IMODE(private_dir.stat().st_mode) == 0o700
    assert stat.S_IMODE(path.stat().st_mode) == 0o600


def test_configure_logging_refuses_symlink_default_directory(tmp_path: Path, monkeypatch) -> None:
    import os
    import pytest
    import src.core.logging_config as logging_config

    if os.name != "posix":
        return
    outside = tmp_path / "outside"
    outside.mkdir()
    link = tmp_path / "application-logs"
    link.symlink_to(outside, target_is_directory=True)
    monkeypatch.setattr(logging_config, "_LOG_DIR", link)

    with pytest.raises(OSError, match="LOG_DIRECTORY_SYMLINK"):
        configure_logging("default_dir_symlink", log_dir=None)
    assert outside.is_dir()
    assert not list(outside.iterdir())


def test_configure_logging_redacts_common_secret_fields(tmp_path: Path) -> None:
    path = configure_logging("test_redaction", log_dir=tmp_path)
    logging.getLogger("analyzer.test").error(
        "request_failed password=hunter2 token=abc123 authorization: Bearer xyz987"
    )
    for handler in logging.getLogger().handlers:
        handler.flush()

    content = path.read_text(encoding="utf-8")
    assert "hunter2" not in content
    assert "abc123" not in content
    assert "xyz987" not in content
    assert content.count("[REDACTED]") >= 3


def test_configure_logging_is_idempotent_for_same_process_and_component(tmp_path: Path) -> None:
    first = configure_logging("idempotent", log_dir=tmp_path)
    handlers_before = tuple(logging.getLogger().handlers)
    second = configure_logging("idempotent", log_dir=tmp_path)

    assert first == second
    assert tuple(logging.getLogger().handlers) == handlers_before


def test_configure_logging_uses_distinct_file_per_process(tmp_path: Path, monkeypatch) -> None:
    import src.core.logging_config as logging_config

    monkeypatch.setattr(logging_config.os, "getpid", lambda: 41001)
    first = configure_logging("isolated", log_dir=tmp_path)
    logging.getLogger("analyzer.test").info("first_process_event")
    for handler in logging.getLogger("analyzer").handlers:
        handler.flush()

    monkeypatch.setattr(logging_config.os, "getpid", lambda: 41002)
    second = configure_logging("isolated", log_dir=tmp_path)
    logging.getLogger("analyzer.test").info("second_process_event")
    for handler in logging.getLogger("analyzer").handlers:
        handler.flush()

    assert first != second
    assert first.name == "isolated-41001.log"
    assert second.name == "isolated-41002.log"
    assert "first_process_event" in first.read_text(encoding="utf-8")
    assert "second_process_event" not in first.read_text(encoding="utf-8")
    assert "second_process_event" in second.read_text(encoding="utf-8")
    assert "first_process_event" not in second.read_text(encoding="utf-8")


def test_configure_logging_rotates_and_retains_bounded_backups(tmp_path: Path, monkeypatch) -> None:
    import src.core.logging_config as logging_config

    monkeypatch.setattr(logging_config, "_MAX_BYTES", 300)
    monkeypatch.setattr(logging_config, "_BACKUP_COUNT", 2)
    path = configure_logging("rotationtest", log_dir=tmp_path)
    logger = logging.getLogger("analyzer.rotationtest")
    for index in range(12):
        logger.info("rotation_probe index=%s payload=%s", index, "x" * 100)
    for handler in logging.getLogger("analyzer").handlers:
        handler.flush()

    assert path.exists()
    assert Path(f"{path}.1").exists()
    assert Path(f"{path}.2").exists()
    assert not Path(f"{path}.3").exists()
    assert path.stat().st_size <= 300
    if __import__("os").name == "posix":
        import stat
        for rotated_path in (path, Path(f"{path}.1"), Path(f"{path}.2")):
            assert stat.S_IMODE(rotated_path.stat().st_mode) == 0o600



def test_exception_formatter_omits_exception_and_source_line_text(tmp_path: Path) -> None:
    path = configure_logging("safe_traceback_test", log_dir=tmp_path)
    logger = logging.getLogger("analyzer.test.safe_traceback")

    def raise_sensitive_exception() -> None:
        raise RuntimeError("EXCEPTION_VALUE_SECRET_MARKER")

    try:
        raise_sensitive_exception()
    except RuntimeError:
        logger.exception("controlled_failure")

    for handler in logging.getLogger("analyzer").handlers:
        handler.flush()

    content = path.read_text(encoding="utf-8")
    assert "controlled_failure" in content
    assert "RuntimeError" in content
    assert "raise_sensitive_exception" in content
    assert "EXCEPTION_VALUE_SECRET_MARKER" not in content
    assert "raise RuntimeError" not in content
    assert str(Path(__file__).resolve().parents[1]) not in content



def test_independent_processes_write_concurrently_to_isolated_log_files(tmp_path: Path) -> None:
    context = multiprocessing.get_context("spawn")
    workers = [
        context.Process(target=_write_process_log, args=(str(tmp_path), worker_id))
        for worker_id in ("worker_a", "worker_b")
    ]
    for worker in workers:
        worker.start()
    for worker in workers:
        worker.join(timeout=20)
    for worker in workers:
        if worker.is_alive():
            worker.terminate()
            worker.join(timeout=5)
            raise AssertionError("logging worker process did not exit")
        assert worker.exitcode == 0

    files = sorted(tmp_path.glob("multiprocess-*.log"))
    assert len(files) == 2
    contents = [path.read_text(encoding="utf-8") for path in files]
    assert all(content.count("concurrent_worker_event") == 40 for content in contents)
    assert sum("worker_id=worker_a" in content for content in contents) == 1
    assert sum("worker_id=worker_b" in content for content in contents) == 1
    assert all(
        not ("worker_id=worker_a" in content and "worker_id=worker_b" in content)
        for content in contents
    )



def test_file_handler_write_failure_uses_sanitized_non_recursive_fallback(
    tmp_path: Path, monkeypatch
) -> None:
    import io
    import src.core.logging_config as logging_config

    fallback_stderr = io.StringIO()
    monkeypatch.setattr(logging_config.sys, "__stderr__", fallback_stderr)
    path = configure_logging("handler_failure", log_dir=tmp_path)
    handler = next(
        item for item in logging.getLogger("analyzer").handlers
        if getattr(item, "_analyzer_handler", False)
    )

    class FailingStream:
        def write(self, _value: str) -> None:
            raise OSError("private/path/token=DO_NOT_LEAK")

        def flush(self) -> None:
            return None

        def seek(self, *_args) -> None:
            return None

        def tell(self) -> int:
            return 0

    monkeypatch.setattr(handler, "stream", FailingStream())
    # A handler I/O failure must not escape the logging call or expose the
    # underlying OS error, record contents, or exception details to stderr.
    logging.getLogger("analyzer.handler_failure").error(
        "safe_event password=DO_NOT_LEAK"
    )
    captured = fallback_stderr.getvalue()
    assert "ANALYZER_LOGGING_FAILURE write_or_rotation_failed error_type=OSError" in captured
    assert "DO_NOT_LEAK" not in captured
    assert "private/path" not in captured
    assert path.name == f"handler_failure-{logging_config.os.getpid()}.log"


def test_configure_logging_refuses_preexisting_symlink_log_file(tmp_path: Path) -> None:
    import os
    import pytest

    if os.name != "posix" or not hasattr(os, "O_NOFOLLOW"):
        return

    from src.core.logging_config import configure_logging

    target = tmp_path / "outside-target.log"
    target.write_text("do-not-modify\\n", encoding="utf-8")
    component = "symlink_guard"
    link = tmp_path / f"{component}-{os.getpid()}.log"
    link.symlink_to(target)

    with pytest.raises(OSError):
        configure_logging(component, log_dir=tmp_path)

    assert link.is_symlink()
    assert target.read_text(encoding="utf-8") == "do-not-modify\\n"


def test_log_rotation_replaces_backup_symlink_without_touching_target(
    tmp_path: Path, monkeypatch
) -> None:
    import os
    import src.core.logging_config as logging_config

    if os.name != "posix" or not hasattr(os, "O_NOFOLLOW"):
        return

    monkeypatch.setattr(logging_config, "_MAX_BYTES", 220)
    monkeypatch.setattr(logging_config, "_BACKUP_COUNT", 1)
    path = configure_logging("rotation_symlink", log_dir=tmp_path)
    outside = tmp_path / "outside-backup-target.log"
    outside.write_text("outside-data-must-survive\n", encoding="utf-8")
    backup = Path(f"{path}.1")
    backup.symlink_to(outside)

    logger = logging.getLogger("analyzer.rotation_symlink")
    for index in range(8):
        logger.info("rotation_probe index=%s payload=%s", index, "x" * 100)
    for handler in logging.getLogger("analyzer").handlers:
        handler.flush()

    assert outside.read_text(encoding="utf-8") == "outside-data-must-survive\n"
    assert not backup.is_symlink()
    assert backup.is_file()
    assert path.is_file()
    assert __import__("stat").S_IMODE(backup.stat().st_mode) == 0o600
