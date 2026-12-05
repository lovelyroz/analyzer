"""Contract coverage for the session-injected approval gate (Task 014 B).

The gate is the adapter-facing resolver that connects the Excel adapter to the
single shared approval boundary in the transactional writer
(``resolve_plan_approvals``). These tests pin the wiring contract only:

* construction validates the injected session factory and metadata,
* the gate opens exactly one short read transaction and persists nothing,
* the plan and metadata are forwarded unchanged,
* writer rejection codes are re-raised payload-free as ``ApprovalGateError``,
* unexpected failures are never masked into a stable code.

Owner execution only; this suite is intentionally not run by the implementer.
The writer module is replaced by a stub so the contract can be exercised
without a database, without migrations and without touching any DB file.
"""
from __future__ import annotations

import sys
import types

import pytest

from src.ingestion.excel.approval_gate import (
    ApprovalGate,
    ApprovalGateError,
    build_approval_gate,
)


class _FakeSession:
    def __init__(self, log: list[str]) -> None:
        self._log = log

    def __enter__(self) -> "_FakeSession":
        self._log.append("enter")
        return self

    def __exit__(self, *exc_info: object) -> bool:
        self._log.append("exit")
        return False

    def begin(self) -> "_FakeTransaction":
        self._log.append("begin")
        return _FakeTransaction(self._log)

    def commit(self) -> None:  # pragma: no cover - must never be reached
        self._log.append("commit")

    def rollback(self) -> None:  # pragma: no cover - must never be reached
        self._log.append("rollback")


class _FakeTransaction:
    def __init__(self, log: list[str]) -> None:
        self._log = log

    def __enter__(self) -> "_FakeTransaction":
        self._log.append("tx-enter")
        return self

    def __exit__(self, *exc_info: object) -> bool:
        self._log.append("tx-exit")
        return False


class _FakeSessionFactory:
    """Callable session factory that records every use."""

    def __init__(self) -> None:
        self.log: list[str] = []
        self.calls = 0

    def __call__(self) -> _FakeSession:
        self.calls += 1
        self.log.append("factory")
        return _FakeSession(self.log)


def _install_stub_writer(monkeypatch, behaviour):
    """Replace the writer module with a stub exposing the shared boundary."""
    calls: list[tuple[object, ...]] = []

    class StubCanonicalWriteError(ValueError):
        def __init__(self, code: str) -> None:
            self.code = code
            super().__init__(code)

    def stub_resolve_plan_approvals(session, plan, metadata):
        calls.append((session, plan, metadata))
        return behaviour()

    module = types.ModuleType("src.ingestion.canonical_writer")
    module.CanonicalWriteError = StubCanonicalWriteError
    module.resolve_plan_approvals = stub_resolve_plan_approvals
    monkeypatch.setitem(sys.modules, "src.ingestion.canonical_writer", module)
    return StubCanonicalWriteError, calls


def _plan():
    return object()


def _metadata():
    return object()


# --- construction contract -------------------------------------------------


def test_build_approval_gate_rejects_non_callable_session_factory():
    with pytest.raises(ApprovalGateError) as excinfo:
        build_approval_gate("not-a-factory", _metadata())
    assert excinfo.value.code == "APPROVAL_SESSION_FACTORY_INVALID"


def test_build_approval_gate_rejects_missing_metadata():
    with pytest.raises(ApprovalGateError) as excinfo:
        build_approval_gate(_FakeSessionFactory(), None)
    assert excinfo.value.code == "APPROVAL_METADATA_MISSING"


def test_build_approval_gate_validates_factory_before_metadata():
    # A bad factory and missing metadata must not be reported as the metadata
    # problem: validation order is part of the contract.
    with pytest.raises(ApprovalGateError) as excinfo:
        build_approval_gate(None, None)
    assert excinfo.value.code == "APPROVAL_SESSION_FACTORY_INVALID"


def test_build_approval_gate_returns_frozen_gate_holding_injected_inputs():
    factory = _FakeSessionFactory()
    metadata = _metadata()
    gate = build_approval_gate(factory, metadata)
    assert isinstance(gate, ApprovalGate)
    assert gate.session_factory is factory
    assert gate.metadata is metadata
    with pytest.raises(Exception):
        gate.metadata = object()  # frozen dataclass


def test_build_approval_gate_does_not_open_a_session():
    factory = _FakeSessionFactory()
    build_approval_gate(factory, _metadata())
    assert factory.calls == 0
    assert factory.log == []


# --- call contract ---------------------------------------------------------


def test_gate_opens_one_read_transaction_and_forwards_arguments(monkeypatch):
    _error, calls = _install_stub_writer(monkeypatch, lambda: None)
    factory = _FakeSessionFactory()
    metadata = _metadata()
    plan = _plan()
    gate = build_approval_gate(factory, metadata)

    assert gate(plan) is None

    assert factory.calls == 1
    assert factory.log == ["factory", "enter", "begin", "tx-enter", "tx-exit", "exit"]
    assert len(calls) == 1
    session, forwarded_plan, forwarded_metadata = calls[0]
    assert isinstance(session, _FakeSession)
    assert forwarded_plan is plan
    assert forwarded_metadata is metadata


def test_gate_persists_nothing(monkeypatch):
    _error, _calls = _install_stub_writer(monkeypatch, lambda: None)
    factory = _FakeSessionFactory()
    build_approval_gate(factory, _metadata())(_plan())
    assert "commit" not in factory.log
    assert "rollback" not in factory.log


def test_gate_forwards_writer_rejection_code_payload_free(monkeypatch):
    error, _calls = _install_stub_writer(
        monkeypatch, lambda: (_ for _ in ()).throw(error("APPROVAL_MISSING"))
    )
    gate = build_approval_gate(_FakeSessionFactory(), _metadata())
    with pytest.raises(ApprovalGateError) as excinfo:
        gate(_plan())
    assert excinfo.value.code == "APPROVAL_MISSING"
    assert str(excinfo.value) == "APPROVAL_MISSING"
    assert excinfo.value.__cause__ is not None


@pytest.mark.parametrize(
    "code",
    [
        "APPROVAL_MISSING",
        "APPROVAL_REVOKED",
        "APPROVAL_SCOPE_MISMATCH",
        "APPROVAL_SCOPE_AMBIGUOUS",
        "APPROVAL_SCOPE_KIND_UNSUPPORTED",
        "IDENTITY_BINDING_NOT_RESOLVED",
        "INDUSTRY_BINDING_NOT_RESOLVED",
        "INDUSTRY_OUT_OF_SCOPE",
        "PLAN_NOT_EXECUTABLE",
        "PLAN_IDENTITY_MISMATCH",
        "BATCH_EMPTY",
        "SCENARIO_APPROVAL_MISSING",
        "ZERO_FALLBACK_APPROVAL_MISSING",
        "REPORT_TYPE_UNSUPPORTED",
        "FISCAL_YEAR_START_UNKNOWN",
        "BANK_YTD_PERIOD_ALIGNMENT_INVALID",
    ],
)
def test_gate_forwards_every_writer_code_unchanged(monkeypatch, code):
    error, _calls = _install_stub_writer(
        monkeypatch, lambda: (_ for _ in ()).throw(error(code))
    )
    gate = build_approval_gate(_FakeSessionFactory(), _metadata())
    with pytest.raises(ApprovalGateError) as excinfo:
        gate(_plan())
    assert excinfo.value.code == code


def test_gate_does_not_swallow_unexpected_errors(monkeypatch):
    def boom():
        raise RuntimeError("catalog exploded")

    _install_stub_writer(monkeypatch, boom)
    gate = build_approval_gate(_FakeSessionFactory(), _metadata())
    with pytest.raises(RuntimeError, match="catalog exploded"):
        gate(_plan())


def test_gate_closes_the_session_even_when_the_boundary_rejects(monkeypatch):
    error, _calls = _install_stub_writer(
        monkeypatch, lambda: (_ for _ in ()).throw(error("APPROVAL_REVOKED"))
    )
    factory = _FakeSessionFactory()
    gate = build_approval_gate(factory, _metadata())
    with pytest.raises(ApprovalGateError):
        gate(_plan())
    assert factory.log[-1] == "exit"


def test_gate_reuses_the_injected_factory_on_every_call(monkeypatch):
    _install_stub_writer(monkeypatch, lambda: None)
    factory = _FakeSessionFactory()
    gate = build_approval_gate(factory, _metadata())
    gate(_plan())
    gate(_plan())
    assert factory.calls == 2


def test_approval_gate_error_is_a_value_error_with_stable_code():
    error = ApprovalGateError("APPROVAL_SCOPE_MISMATCH")
    assert isinstance(error, ValueError)
    assert error.code == "APPROVAL_SCOPE_MISMATCH"
    assert str(error) == "APPROVAL_SCOPE_MISMATCH"
    assert error.args == ("APPROVAL_SCOPE_MISMATCH",)
