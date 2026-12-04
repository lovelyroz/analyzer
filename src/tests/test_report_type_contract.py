"""Regression coverage for the controlled report-type contract.

These tests are pure: they never open a database, never touch
``tehran_stock.db`` and never build a workbook. They pin the single source of
truth in ``src/ingestion/excel/report_types.py`` and the fail-closed behaviour
of the two runtime layers that must reject an uncontrolled report type:

* ``canonical_admission.prepare_canonical_batch`` -> ``REPORT_TYPE_UNSUPPORTED``
* ``canonical_writer`` plan envelope -> ``CanonicalWriteError("REPORT_TYPE_UNSUPPORTED")``

The persisted SQL guard (``canonical_report_types`` rows plus the
``trg_canonical_report_type_insert``/``trg_canonical_report_type_update``
triggers) is the durable copy of the same contract and is covered by the
migration acceptance matrix, not here.
"""
from datetime import datetime, timezone
from decimal import Decimal

import pytest

from src.ingestion.canonical_admission import (
    AdmissionCode,
    AdmissionRejected,
    CandidateSubmission,
    CanonicalPersistencePlan,
    PlannedFact,
    RevisionContext,
    ValueOrigin,
    prepare_canonical_batch,
)
from src.ingestion.canonical_writer import (
    CanonicalWriteError,
    ReportWriteMetadata,
    resolve_plan_approvals,
)
from src.ingestion.excel.canonical_input import (
    CanonicalInputCandidate,
    DurationBasis,
    TemporalType,
)
from src.ingestion.excel.dto import CellValueKind
from src.ingestion.excel.report_types import (
    CONTROLLED_REPORT_TYPES,
    MONTHLY_ACTIVITY,
    PERIODIC_FINANCIAL,
    is_controlled_report_type,
)

UNCONTROLLED = "INTERIM_NARRATIVE"


# --------------------------------------------------------------------------- #
# 1. Single source of truth
# --------------------------------------------------------------------------- #
def test_controlled_report_types_are_exactly_the_two_bank_report_types():
    assert CONTROLLED_REPORT_TYPES == frozenset({MONTHLY_ACTIVITY, PERIODIC_FINANCIAL})
    assert MONTHLY_ACTIVITY == "MONTHLY_ACTIVITY"
    assert PERIODIC_FINANCIAL == "PERIODIC_FINANCIAL"


@pytest.mark.parametrize("value", [MONTHLY_ACTIVITY, PERIODIC_FINANCIAL])
def test_is_controlled_report_type_accepts_known_types(value):
    assert is_controlled_report_type(value) is True


@pytest.mark.parametrize(
    "value",
    [
        UNCONTROLLED,
        "monthly_activity",
        "Periodic_Financial",
        " MONTHLY_ACTIVITY",
        "MONTHLY_ACTIVITY ",
        "",
        None,
        0,
        b"MONTHLY_ACTIVITY",
        ["MONTHLY_ACTIVITY"],
    ],
)
def test_is_controlled_report_type_is_exact_and_case_sensitive(value):
    assert is_controlled_report_type(value) is False


def test_runtime_layers_share_the_same_whitelist_object():
    """No layer may keep a private literal copy of the whitelist."""
    from src.ingestion.excel import template_catalog, template_repository

    assert template_catalog.CONTROLLED_REPORT_TYPES is CONTROLLED_REPORT_TYPES
    assert template_repository.REPORT_TYPES is CONTROLLED_REPORT_TYPES


# --------------------------------------------------------------------------- #
# 2. Admission boundary
# --------------------------------------------------------------------------- #
def _candidate(*, report_type_id=PERIODIC_FINANCIAL, metric_id="metric-sales",
               value=Decimal("12")):
    return CanonicalInputCandidate(
        company_id="company-1",
        report_type_id=report_type_id,
        report_version_id="version-1",
        template_id="template-fixture",
        template_version="1",
        template_sha256="b" * 64,
        source_workbook_sha256="a" * 64,
        worksheet_ordinal=1,
        worksheet_name="Annual",
        source_coordinate="B2",
        extraction_owner="test-table",
        source_value_kind=CellValueKind.PRESENT_TEXT,
        source_text="12",
        source_native_integer=None,
        metric_id=metric_id,
        source_label_id="label-sales",
        source_header_id="header-current",
        value=value,
        source_unit="unit-rial",
        source_currency="currency-irr",
        source_scale="scale-unit",
        temporal_type=TemporalType.DURATION,
        period_start_jalali=(1404, 1, 1),
        period_end_jalali=(1404, 3, 31),
        duration_basis=DurationBasis.YTD,
        dimensions=(),
        company_approval_ref="approval-company",
        report_type_approval_ref="approval-report-type",
        report_version_approval_ref="approval-report-version",
        metric_approval_ref="approval-metric",
        source_unit_approval_ref="approval-unit",
        source_currency_approval_ref="approval-currency",
        source_scale_approval_ref="approval-scale",
        period_mapping_id="period-1404-q1-ytd",
        period_mapping_approval_ref="approval-period-mapping",
        source_label_approval_ref="approval-label-sales",
        source_header_approval_ref="approval-header-current",
        dimension_approval_refs=(),
    )


def _revision():
    return RevisionContext(
        report_id="report-1",
        report_version_id="version-1",
        company_id="company-1",
        source_identity="source-1",
        revision_identity="revision-1",
        source_artifact_sha256="a" * 64,
        extraction_standard_id="standard-v1",
        extraction_standard_approval_ref="approval-standard-v1",
    )


def _admission_codes(submissions, revision):
    with pytest.raises(AdmissionRejected) as caught:
        prepare_canonical_batch(submissions, revision=revision)
    return {item.code for item in caught.value.diagnostics}


def test_admission_accepts_a_controlled_report_type():
    plan = prepare_canonical_batch(
        [CandidateSubmission(_candidate())], revision=_revision()
    )
    assert isinstance(plan, CanonicalPersistencePlan)
    assert [fact.report_type_id for fact in plan.facts] == [PERIODIC_FINANCIAL]


@pytest.mark.parametrize("report_type_id", [UNCONTROLLED, "monthly_activity", ""])
def test_admission_rejects_an_uncontrolled_report_type(report_type_id):
    diagnostics = _admission_codes(
        [CandidateSubmission(_candidate(report_type_id=report_type_id))],
        _revision(),
    )
    # An empty report type is an identity defect; a wrong one is unsupported.
    expected = (
        AdmissionCode.IDENTITY_MISSING
        if report_type_id == ""
        else AdmissionCode.REPORT_TYPE_UNSUPPORTED
    )
    assert expected in diagnostics


def test_admission_reports_unsupported_type_once_per_fact():
    submissions = [
        CandidateSubmission(_candidate(report_type_id=UNCONTROLLED, metric_id="metric-a")),
        CandidateSubmission(_candidate(report_type_id=UNCONTROLLED, metric_id="metric-b")),
    ]
    with pytest.raises(AdmissionRejected) as caught:
        prepare_canonical_batch(submissions, revision=_revision())
    codes = [item.code for item in caught.value.diagnostics]
    assert codes.count(AdmissionCode.REPORT_TYPE_UNSUPPORTED) == 2


def test_admission_does_not_leak_uncontrolled_facts_into_the_plan():
    """A mixed batch must fail closed instead of silently dropping the bad fact."""
    submissions = [
        CandidateSubmission(_candidate()),
        CandidateSubmission(_candidate(report_type_id=UNCONTROLLED, metric_id="metric-b")),
    ]
    with pytest.raises(AdmissionRejected) as caught:
        prepare_canonical_batch(submissions, revision=_revision())
    assert AdmissionCode.REPORT_TYPE_UNSUPPORTED in {
        item.code for item in caught.value.diagnostics
    }


# --------------------------------------------------------------------------- #
# 3. Writer envelope
# --------------------------------------------------------------------------- #
def _fact(*, report_type_id=PERIODIC_FINANCIAL):
    return PlannedFact(
        company_id="company-1",
        report_type_id=report_type_id,
        report_id="report-1",
        report_version_id="version-1",
        period_identity=("DURATION", (1404, 1, 1), (1404, 3, 31)),
        metric_id="metric-sales",
        dimensions=(),
        source_value_decimal=Decimal("12"),
        value_integer=12,
        value_origin=ValueOrigin.SOURCE_REPORTED,
        source_unit="unit-rial",
        source_currency="currency-irr",
        source_scale="scale-unit",
        duration_basis="YTD",
        extraction_standard_id="standard-v1",
        extraction_standard_approval_ref="approval-standard-v1",
        source_identity="source-1",
        revision_identity="revision-1",
        source_artifact_sha256="a" * 64,
        template_id="template-fixture",
        template_version="1",
        template_sha256="b" * 64,
        extraction_owner="test-table",
        approval_references=(
            ("company", "company-1", "approval-company"),
            ("metric", "metric-sales", "approval-metric"),
            ("report_type", report_type_id, "approval-report-type"),
        ),
        worksheet_ordinal=1,
        worksheet_name="Annual",
        source_coordinate="B2",
        source_value_kind="PRESENT_TEXT",
    )


def _plan(*, report_type_id=PERIODIC_FINANCIAL):
    return CanonicalPersistencePlan(
        report_id="report-1",
        report_version_id="version-1",
        source_identity="source-1",
        revision_identity="revision-1",
        source_artifact_sha256="a" * 64,
        extraction_standard_id="standard-v1",
        extraction_standard_approval_ref="approval-standard-v1",
        supersedes_version_id=None,
        facts=(_fact(report_type_id=report_type_id),),
        duplicate_count=0,
        unchanged_existing_count=0,
        preserved_report_version_ids=(),
    )


def _metadata():
    return ReportWriteMetadata(
        title="Periodic report",
        version_number=1,
        publication_datetime=datetime(2025, 4, 1, tzinfo=timezone.utc),
        is_audited=False,
        is_restated=False,
        scenario_approval_ref="approval-scenario-actual",
        scenario="ACTUAL",
    )


def test_writer_envelope_rejects_an_uncontrolled_report_type():
    """The envelope fails closed before any session/DB access occurs."""
    with pytest.raises(CanonicalWriteError) as caught:
        resolve_plan_approvals(None, _plan(report_type_id=UNCONTROLLED), _metadata())
    assert caught.value.code == "REPORT_TYPE_UNSUPPORTED"


@pytest.mark.parametrize("report_type_id", ["monthly_activity", " MONTHLY_ACTIVITY", "INTERIM"])
def test_writer_envelope_rejects_near_miss_report_types(report_type_id):
    with pytest.raises(CanonicalWriteError) as caught:
        resolve_plan_approvals(None, _plan(report_type_id=report_type_id), _metadata())
    assert caught.value.code == "REPORT_TYPE_UNSUPPORTED"


def test_writer_envelope_accepts_a_controlled_report_type():
    """A controlled type passes the envelope and only then needs a session."""
    from src.ingestion.canonical_writer import _validate_plan_envelope

    _validate_plan_envelope(_plan(), _metadata())
    _validate_plan_envelope(_plan(report_type_id=MONTHLY_ACTIVITY), _metadata())
