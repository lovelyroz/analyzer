"""Real in-process Excel-to-plan integration coverage without database access.

The template catalog and approval catalog are database-backed in production.
This suite injects only those lookup boundaries; the Reader, matcher, candidate
builder, adapter, approval gate wrapper, and canonical admission remain real.
It intentionally stops at CANONICAL_PLAN_READY and never calls the Writer.
"""
from dataclasses import replace
from datetime import datetime, timezone
from hashlib import sha256
from io import BytesIO
from types import SimpleNamespace

import pytest
from openpyxl import Workbook

from src.ingestion.canonical_admission import RevisionContext
from src.ingestion.canonical_writer import CanonicalWriteError, ReportWriteMetadata
from src.ingestion.excel.adapter import (
    ADMISSION_REJECTED,
    APPROVAL_REJECTED,
    CANONICAL_PLAN_READY,
    CANDIDATE_REJECTED,
    TEMPLATE_AMBIGUOUS,
    TEMPLATE_NOT_FOUND,
    WORKBOOK_REJECTED,
    adapt_excel_source,
)
from src.ingestion.excel.approval_gate import build_approval_gate
from src.ingestion.excel.canonical_input import (
    ApprovedSelection,
    CanonicalInputSpec,
    DurationBasis,
    JalaliPeriod,
    TemporalType,
)
from src.ingestion.excel.deterministic_matcher import TableRule, TemplateVersion
from src.ingestion.excel.template_catalog import TemplateResolutionError

_DEFAULT_PERIOD = object()


def _approved(identity):
    return ApprovedSelection(identity, True, 1, f"approval-{identity}")


def _workbook(*, value="0", duplicate_title=False):
    workbook = Workbook()
    sheet = workbook.active
    sheet.title = "Annual"
    sheet["A1"] = "Revenue"
    sheet["B1"] = "Amount"
    sheet["B2"] = value
    if duplicate_title:
        sheet["A3"] = "Revenue"
    stream = BytesIO()
    workbook.save(stream)
    return stream.getvalue()


def _template(source_hash, *, title_search_range=None):
    return TemplateVersion(
        template_id="template-fixture",
        version="v3",
        approved=True,
        source_workbook_sha256=source_hash,
        worksheet_name="Annual",
        worksheet_ordinal=1,
        tables=(TableRule(
            code="sales-table",
            title_cell="A1",
            title_text="Revenue",
            bounds="A1:B2",
            title_search_range=title_search_range,
            header_cells=(("B1", "Amount"),),
            owned_ranges=("B2:B2",),
        ),),
    )


def _spec(*, report_type="PERIODIC_FINANCIAL", period=_DEFAULT_PERIOD):
    return CanonicalInputSpec(
        company=_approved("company-1"),
        report_type=_approved(report_type),
        report_version=_approved("version-1"),
        metric=_approved("metric-sales"),
        source_unit=_approved("unit-rial"),
        source_currency=_approved("currency-irr"),
        source_scale=_approved("scale-unit"),
        period=(
            JalaliPeriod(
                TemporalType.DURATION,
                (1404, 1, 1),
                (1404, 12, 29),
                DurationBasis.YTD,
            )
            if period is _DEFAULT_PERIOD
            else period
        ),
        period_mapping=_approved("period-1404-ytd"),
        source_label=_approved("label-sales"),
        source_header=_approved("header-amount"),
    )


def _revision(source_hash):
    return RevisionContext(
        report_id="report-1",
        report_version_id="version-1",
        company_id="company-1",
        source_identity="source-artifact-1",
        revision_identity="revision-1",
        source_artifact_sha256=source_hash,
        extraction_standard_id="excel-literal-v1",
        extraction_standard_approval_ref="approval-excel-literal-v1",
    )


class _TemplateRepository:
    def __init__(self, session, template=None, error=None):
        self.session = session
        self.template = template
        self.error = error

    def resolve(self, *, company_external_id, report_type_id):
        if self.error is not None:
            raise self.error
        assert company_external_id == "company-1"
        return SimpleNamespace(template_version_id=31), self.template


class _Transaction:
    def __enter__(self):
        return self

    def __exit__(self, *_):
        return False


class _Session:
    def __init__(self):
        self.begin_count = 0
        self.closed = False

    def __enter__(self):
        return self

    def __exit__(self, *_):
        self.closed = True
        return False

    def begin(self):
        self.begin_count += 1
        return _Transaction()


class _SessionFactory:
    def __init__(self):
        self.sessions = []

    def __call__(self):
        session = _Session()
        self.sessions.append(session)
        return session


def _metadata():
    return ReportWriteMetadata(
        title="Synthetic integration fixture",
        version_number=1,
        publication_datetime=datetime(2025, 3, 21, tzinfo=timezone.utc),
        is_audited=False,
        is_restated=False,
        scenario_approval_ref="approval-actual-scenario",
        scenario="ACTUAL",
    )


def _adapt(source, template, *, selections=None, revision=None, repository_error=None,
           approval_validator=None, expected_source_sha256=None,
           report_type_id="PERIODIC_FINANCIAL"):
    session = object()
    repository = _TemplateRepository(session, template, repository_error)
    return adapt_excel_source(
        source,
        template_repository=repository,
        template_session=session,
        company_id="company-1",
        report_type_id=report_type_id,
        selections_by_coordinate={"B2": _spec()} if selections is None else selections,
        expected_source_sha256=expected_source_sha256,
        admit=revision is not None,
        revision=revision,
        approval_validator=approval_validator,
    )


def test_real_excel_components_build_plan_through_approval_gate_without_persisting(monkeypatch):
    source = _workbook(value="0")
    source_hash = sha256(source).hexdigest()
    template = _template(source_hash)
    factory = _SessionFactory()
    resolved = []

    def resolve_approvals(session, plan, metadata):
        resolved.append((session, plan, metadata))
        return 1, "BANK", "approval-template-v3"

    monkeypatch.setattr("src.ingestion.canonical_writer.resolve_plan_approvals", resolve_approvals)
    monkeypatch.setattr(
        "src.ingestion.canonical_writer.write_canonical_plan",
        lambda *args, **kwargs: pytest.fail("integration path must stop before persistence"),
    )
    gate = build_approval_gate(factory, _metadata())

    result = _adapt(
        source,
        template,
        revision=_revision(source_hash),
        expected_source_sha256=source_hash,
        approval_validator=gate,
    )

    assert result.status == CANONICAL_PLAN_READY
    assert result.accepted
    assert result.observation is not None and result.match is not None
    assert result.observation.source.sha256 == source_hash
    assert result.match.template_id == template.template_id
    assert result.match.template_version == template.version
    submission, = result.submissions
    candidate = submission.candidate
    assert candidate.source_coordinate == "B2"
    assert candidate.source_text == "0"
    assert candidate.value == 0
    assert result.admission_plan is not None
    fact, = result.admission_plan.facts
    assert fact.source_value_decimal == 0
    assert fact.value_origin.value == "SOURCE_REPORTED"
    assert fact.source_artifact_sha256 == source_hash
    assert fact.template_id == template.template_id
    assert fact.template_version == template.version
    assert fact.template_sha256 == template.template_sha256
    assert fact.worksheet_name == "Annual" and fact.worksheet_ordinal == 1
    assert fact.source_coordinate == "B2"
    assert fact.source_token == "0"
    assert fact.source_value_kind == "PRESENT_TEXT"
    assert resolved == [(factory.sessions[0], result.admission_plan, gate.metadata)]
    assert factory.sessions[0].begin_count == 1 and factory.sessions[0].closed


def test_reader_rejection_and_template_resolution_failure_keep_boundary_statuses():
    source = _workbook()
    source_hash = sha256(source).hexdigest()
    template = _template(source_hash)

    unreadable = _adapt(b"not-an-xlsx", template)
    assert unreadable.status == WORKBOOK_REJECTED
    assert "EXCEL_INVALID_PACKAGE" in {item.code for item in unreadable.diagnostics}
    assert unreadable.submissions == () and unreadable.admission_plan is None

    missing = _adapt(
        source,
        template,
        repository_error=TemplateResolutionError("TEMPLATE_NOT_FOUND"),
    )
    assert missing.status == TEMPLATE_NOT_FOUND
    assert [item.code for item in missing.diagnostics] == ["TEMPLATE_NOT_FOUND"]
    assert missing.submissions == () and missing.admission_plan is None


def test_ambiguous_template_anchor_is_rejected_by_matcher_through_adapter():
    source = _workbook(duplicate_title=True)
    source_hash = sha256(source).hexdigest()
    result = _adapt(
        source,
        _template(source_hash, title_search_range="A1:A3"),
        selections={"B2": _spec()},
    )

    assert result.status == TEMPLATE_AMBIGUOUS
    assert "AMBIGUOUS_TABLE_ANCHOR" in {item.code for item in result.diagnostics}
    assert result.submissions == () and result.admission_plan is None


def test_candidate_and_incomplete_batch_rejections_have_no_partial_submissions():
    source = _workbook()
    source_hash = sha256(source).hexdigest()
    template = _template(source_hash)

    invalid_candidate = _adapt(
        source,
        template,
        selections={"B2": replace(_spec(), period=None)},
    )
    assert invalid_candidate.status == CANDIDATE_REJECTED
    assert "PERIOD_MISSING" in {item.code for item in invalid_candidate.diagnostics}
    assert invalid_candidate.submissions == () and invalid_candidate.admission_plan is None

    incomplete = _adapt(source, template, selections={}, revision=_revision(source_hash))
    assert incomplete.status == CANDIDATE_REJECTED
    assert "IN_SCOPE_SELECTION_MISSING" in {item.code for item in incomplete.diagnostics}
    assert incomplete.submissions == () and incomplete.admission_plan is None


@pytest.mark.parametrize(
    ("revision_hash", "expected_code"),
    [
        ("malformed", "BATCH_CONTEXT_INVALID"),
        ("f" * 64, "SOURCE_ARTIFACT_MISMATCH"),
    ],
)
def test_invalid_or_mismatched_source_hash_is_rejected_at_admission(revision_hash, expected_code):
    source = _workbook()
    source_hash = sha256(source).hexdigest()
    result = _adapt(
        source,
        _template(source_hash),
        revision=_revision(revision_hash),
        expected_source_sha256=source_hash,
    )

    assert result.status == ADMISSION_REJECTED
    assert expected_code in {item.code for item in result.diagnostics}
    assert result.submissions == () and result.admission_plan is None


def test_unsupported_report_type_is_rejected_without_a_plan():
    source = _workbook()
    source_hash = sha256(source).hexdigest()
    result = _adapt(
        source,
        _template(source_hash),
        selections={"B2": _spec(report_type="UNSUPPORTED_REPORT")},
        revision=_revision(source_hash),
        report_type_id="UNSUPPORTED_REPORT",
    )

    assert result.status == ADMISSION_REJECTED
    assert "REPORT_TYPE_UNSUPPORTED" in {item.code for item in result.diagnostics}
    assert result.submissions == () and result.admission_plan is None


def test_approval_gate_rejection_is_reported_without_a_ready_plan(monkeypatch):
    source = _workbook()
    source_hash = sha256(source).hexdigest()
    template = _template(source_hash)
    factory = _SessionFactory()

    def reject_scope(_session, _plan, _metadata):
        raise CanonicalWriteError("APPROVAL_SCOPE_MISMATCH")

    monkeypatch.setattr("src.ingestion.canonical_writer.resolve_plan_approvals", reject_scope)
    gate = build_approval_gate(factory, _metadata())
    result = _adapt(
        source,
        template,
        revision=_revision(source_hash),
        approval_validator=gate,
    )

    assert result.status == APPROVAL_REJECTED
    assert [item.code for item in result.diagnostics] == ["APPROVAL_SCOPE_MISMATCH"]
    assert result.submissions == () and result.admission_plan is None
    assert factory.sessions[0].closed
