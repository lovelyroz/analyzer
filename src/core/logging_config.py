"""Central, process-isolated operational logging for Analyzer.

Each process writes to its own rotating UTF-8 file. This avoids unsafe
multi-process rotation against a shared file while keeping one event schema.
"""
from __future__ import annotations

import logging
import os
import re
import stat
import sys
import threading
import time
import traceback
from logging.handlers import RotatingFileHandler
from pathlib import Path

_LOG_DIR = Path(__file__).resolve().parents[2] / "logs"
_MAX_BYTES = 5 * 1024 * 1024
_BACKUP_COUNT = 5
_SAFE_FRAME_TOKEN = re.compile(r"[^A-Za-z0-9_.-]+")
_CONFIGURED: set[tuple[int, str]] = set()
_SECRET_PATTERNS = (
    re.compile(r"(?i)(password|passwd|token|secret|api[_-]?key)(\s*[=:]\s*)[^\s,;]+"),
    re.compile(r"(?i)(authorization\s*:\s*bearer\s+)[^\s,;]+"),
)


def _safe_frame_token(value: object) -> str:
    if not isinstance(value, str):
        return "unavailable"
    return _SAFE_FRAME_TOKEN.sub("_", value)[:96].strip("._-") or "unavailable"


def _redact(value: str) -> str:
    safe = value
    for pattern in _SECRET_PATTERNS:
        safe = pattern.sub(r"\1\2[REDACTED]" if pattern.groups == 2 else r"\1[REDACTED]", safe)
    return safe


def _emergency(message: str) -> None:
    """Best-effort fallback that never recursively invokes logging."""
    try:
        sys.__stderr__.write(f"ANALYZER_LOGGING_FAILURE {message}\n")
        sys.__stderr__.flush()
    except Exception:
        pass


class SafeFormatter(logging.Formatter):
    """Format exception locations without serializing untrusted exception text."""

    def formatException(self, exc_info) -> str:
        exc_type, _exc_value, exc_traceback = exc_info
        frames = ""
        if exc_traceback is not None:
            frames = "".join(
                f'  File "{_safe_frame_token(Path(frame.filename).name)}", '
                f"line {frame.lineno}, in {_safe_frame_token(frame.name)}\n"
                for frame in traceback.extract_tb(exc_traceback)[-20:]
            )
        type_name = _safe_frame_token(getattr(exc_type, "__name__", "Exception"))
        return f"Traceback (most recent call last):\n{frames}{type_name}: [exception message omitted]"

    def format(self, record: logging.LogRecord) -> str:
        # A previous handler may have populated exc_text using an unsafe formatter.
        if record.exc_info:
            record.exc_text = None
        return _redact(super().format(record))


class SafeRotatingFileHandler(RotatingFileHandler):
    """Rotating handler with private files and sanitized secondary failures."""

    def _open(self):
        if os.name != "posix":
            return super()._open()

        # Open the file descriptor with O_NOFOLLOW so a pre-existing symlink
        # cannot redirect log output outside the private log directory.
        flags = os.O_WRONLY | os.O_CREAT | os.O_APPEND
        flags |= getattr(os, "O_NOFOLLOW", 0) | getattr(os, "O_CLOEXEC", 0)
        descriptor = os.open(self.baseFilename, flags, 0o600)
        try:
            if not stat.S_ISREG(os.fstat(descriptor).st_mode):
                raise OSError("LOG_FILE_NOT_REGULAR")
            os.fchmod(descriptor, 0o600)
            return os.fdopen(
                descriptor, self.mode, encoding=self.encoding, errors=self.errors
            )
        except Exception:
            os.close(descriptor)
            raise

    def handleError(self, record: logging.LogRecord) -> None:
        error_type, _error, _traceback = sys.exc_info()
        safe_type = _safe_frame_token(
            getattr(error_type, "__name__", "LoggingError")
        )
        _emergency(f"write_or_rotation_failed error_type={safe_type}")


def configure_logging(component: str, *, log_dir: str | Path | None = None) -> Path:
    """Configure idempotent root logging to a per-process rotating file."""
    if not re.fullmatch(r"[a-z][a-z0-9_-]{0,31}", component):
        raise ValueError("LOG_COMPONENT_INVALID")
    pid = os.getpid()
    key = (pid, component)
    directory = Path(log_dir).resolve() if log_dir is not None else _LOG_DIR
    path = directory / f"{component}-{pid}.log"
    if key in _CONFIGURED:
        return path
    try:
        if log_dir is None and directory.is_symlink():
            raise OSError("LOG_DIRECTORY_SYMLINK")
        directory.mkdir(parents=True, exist_ok=True)
        if log_dir is None and (directory.is_symlink() or not directory.is_dir()):
            raise OSError("LOG_DIRECTORY_NOT_PRIVATE_DIRECTORY")
        # The application-owned default directory is private. A caller-supplied
        # directory may be shared or managed by the caller; never change its
        # permissions as a side effect of configuring a file handler.
        if os.name == "posix" and log_dir is None:
            os.chmod(directory, 0o700)
        handler = SafeRotatingFileHandler(
            path, maxBytes=_MAX_BYTES, backupCount=_BACKUP_COUNT,
            encoding="utf-8", delay=False,
        )
        handler.setLevel(logging.INFO)
        # SafeRotatingFileHandler._open applies mode 0600 to the opened
        # descriptor itself. Avoid a second path-based chmod, which could
        # follow a substituted symlink after the file was opened.
        handler.setFormatter(SafeFormatter(
            "%(asctime)sZ %(levelname)s %(name)s pid=%(process)d "
            "thread=%(threadName)s %(message)s",
            datefmt="%Y-%m-%dT%H:%M:%S",
        ))
        handler._analyzer_handler = True  # type: ignore[attr-defined]
        root = logging.getLogger("analyzer")
        root.setLevel(logging.INFO)
        root.propagate = False
        for existing in tuple(root.handlers):
            if getattr(existing, "_analyzer_handler", False):
                root.removeHandler(existing)
                existing.close()
        root.addHandler(handler)
        SafeFormatter.converter = time.gmtime
        _CONFIGURED.add(key)
        logging.getLogger("analyzer.logging").info(
            "logging_initialized component=%s pid=%s",
            component, pid,
        )
        return path
    except Exception as exc:
        _emergency(f"initialization_failed component={component} error_type={type(exc).__name__}")
        raise


def install_exception_hooks(component: str) -> None:
    """Record uncaught main-thread and worker-thread exceptions."""
    logger = logging.getLogger(f"analyzer.{component}.uncaught")

    def main_hook(exc_type, exc_value, exc_traceback) -> None:
        if issubclass(exc_type, KeyboardInterrupt):
            sys.__excepthook__(exc_type, exc_value, exc_traceback)
            return
        logger.critical("uncaught_exception component=%s", component,
                        exc_info=(exc_type, exc_value, exc_traceback))

    def thread_hook(args: threading.ExceptHookArgs) -> None:
        logger.critical(
            "uncaught_thread_exception component=%s thread=%s",
            component, getattr(args.thread, "name", "unknown"),
            exc_info=(args.exc_type, args.exc_value, args.exc_traceback),
        )

    sys.excepthook = main_hook
    threading.excepthook = thread_hook
