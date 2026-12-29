"""Server-owned temporary XLSX draft lifecycle for CODAL canonical admission."""
from __future__ import annotations

from src.core.service_operation_logging import service_operation
from dataclasses import dataclass, field
from pathlib import Path
import hashlib
import json
import logging
import secrets
import shutil
import tempfile
import threading
import time


_logger = logging.getLogger("analyzer.api.codal_draft")


@dataclass
class CodalDraft:
    draft_id: str
    path: Path
    filename: str
    source_sha256: str
    byte_length: int
    company_id: int
    company_external_id: str
    company_name: str
    report_type_id: str
    template_id: str
    template_version: str
    template_sha256: str
    owned_cells: tuple[tuple[str, str, str, str], ...]
    created_at: float = field(default_factory=time.monotonic)
    validated_payload_sha256: str | None = None
    committed: bool = False


def payload_digest(payload: object) -> str:
    canonical = json.dumps(
        payload, ensure_ascii=False, sort_keys=True, separators=(",", ":")
    ).encode("utf-8")
    return hashlib.sha256(canonical).hexdigest()


class CodalDraftStore:
    def __init__(self, *, ttl_seconds: float = 1800, cleanup_interval: float = 60):
        if ttl_seconds <= 0 or cleanup_interval <= 0:
            raise ValueError("CODAL_DRAFT_LIFETIME_INVALID")
        self.ttl_seconds = ttl_seconds
        self.cleanup_interval = cleanup_interval
        self.root = Path(tempfile.mkdtemp(prefix="analyzer-codal-drafts-"))
        self._drafts: dict[str, CodalDraft] = {}
        self._lock = threading.RLock()
        self._stop = threading.Event()
        self._worker = threading.Thread(
            target=self._cleanup_loop,
            name="analyzer-codal-draft-cleanup",
            daemon=True,
        )
        self._worker.start()

    @service_operation("api.codal_draft.create")
    def create(self, *, content: bytes, **metadata: object) -> CodalDraft:
        if not content:
            raise ValueError("CODAL_UPLOAD_EMPTY")
        draft_id = secrets.token_urlsafe(32)
        path = self.root / f"{draft_id}.xlsx"
        path.write_bytes(content)
        draft = CodalDraft(
            draft_id=draft_id,
            path=path,
            source_sha256=hashlib.sha256(content).hexdigest(),
            byte_length=len(content),
            **metadata,
        )
        with self._lock:
            self._purge_locked()
            self._drafts[draft_id] = draft
        return draft

    @service_operation("api.codal_draft.get")
    def get(self, draft_id: str) -> CodalDraft:
        with self._lock:
            self._purge_locked()
            draft = self._drafts.get(draft_id)
            if draft is None or draft.committed:
                raise KeyError("CODAL_DRAFT_NOT_FOUND_OR_EXPIRED")
            return draft

    @service_operation("api.codal_draft.mark_validated")
    def mark_validated(self, draft: CodalDraft, digest: str) -> None:
        with self._lock:
            if self._drafts.get(draft.draft_id) is not draft:
                raise KeyError("CODAL_DRAFT_NOT_FOUND_OR_EXPIRED")
            draft.validated_payload_sha256 = digest

    @service_operation("api.codal_draft.mark_committed")
    def mark_committed(self, draft: CodalDraft) -> None:
        with self._lock:
            if self._drafts.get(draft.draft_id) is not draft:
                raise KeyError("CODAL_DRAFT_NOT_FOUND_OR_EXPIRED")
            draft.committed = True
            draft.path.unlink(missing_ok=True)

    def _purge_locked(self) -> None:
        now = time.monotonic()
        expired = [
            draft_id for draft_id, draft in self._drafts.items()
            if now - draft.created_at >= self.ttl_seconds or draft.committed
        ]
        for draft_id in expired:
            draft = self._drafts.pop(draft_id)
            draft.path.unlink(missing_ok=True)

    def _cleanup_loop(self) -> None:
        while not self._stop.wait(self.cleanup_interval):
            try:
                with self._lock:
                    self._purge_locked()
            except Exception as exc:
                # A transient filesystem/cleanup failure must not silently kill
                # the daemon thread. Record only the exception type, not its
                # message or temporary-file details, then retry next interval.
                _logger.error(
                    "codal_draft_cleanup_failed operation=api.codal_draft.cleanup "
                    "failure_code=CODAL_DRAFT_CLEANUP_FAILED exception_type=%s",
                    type(exc).__name__,
                )

    @service_operation("api.codal_draft.close")
    def close(self) -> None:
        self._stop.set()
        if self._worker.is_alive():
            self._worker.join(timeout=max(1.0, self.cleanup_interval + 0.5))
        with self._lock:
            self._drafts.clear()
        shutil.rmtree(self.root, ignore_errors=True)

