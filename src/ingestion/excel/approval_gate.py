"""Concrete, session-injected approval resolver for the Excel adapter.

The adapter never trusts an ``approval_ref`` carried by a candidate on its own.
It accepts a single callable (``approval_validator``) that must resolve every
declared reference against the canonical approval catalog with an exact scope.
This module supplies that callable so the real path is not a test-only stub and
so the adapter and the transactional writer share one approval boundary
(``resolve_plan_approvals``).

The gate owns no session of its own: the caller injects a ``sessionmaker`` and
the report metadata explicitly. Nothing is persisted here; the gate only reads
the catalog inside a short read transaction.
"""
from __future__ import annotations

from dataclasses import dataclass

from sqlalchemy.orm import Session, sessionmaker

from src.ingestion.canonical_admission import CanonicalPersistencePlan


class ApprovalGateError(ValueError):
    """Stable, payload-free rejection raised by the gate."""

    def __init__(self, code: str) -> None:
        self.code = code
        super().__init__(code)


@dataclass(frozen=True, slots=True)
class ApprovalGate:
    """Resolve a canonical plan's approvals through the shared writer boundary."""

    session_factory: sessionmaker[Session]
    metadata: object

    def __call__(self, plan: CanonicalPersistencePlan) -> None:
        # Imported lazily: the writer imports the adapter lazily as well, so a
        # module-level import here would create an import cycle.
        from src.ingestion.canonical_writer import CanonicalWriteError, resolve_plan_approvals

        try:
            with self.session_factory() as session:
                with session.begin():
                    resolve_plan_approvals(session, plan, self.metadata)
        except CanonicalWriteError as exc:
            raise ApprovalGateError(exc.code) from exc


def build_approval_gate(
    session_factory: sessionmaker[Session], metadata: object
) -> ApprovalGate:
    """Build the adapter-facing resolver with explicit session injection."""
    if not callable(session_factory):
        raise ApprovalGateError("APPROVAL_SESSION_FACTORY_INVALID")
    if metadata is None:
        raise ApprovalGateError("APPROVAL_METADATA_MISSING")
    return ApprovalGate(session_factory=session_factory, metadata=metadata)
