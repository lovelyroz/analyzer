from src.ui import report_import


class _Menu:
    def __init__(self):
        self.commands = []

    def add_command(self, **kwargs):
        self.commands.append(kwargs)


def test_report_menu_exposes_excel_selection_for_signed_in_users(monkeypatch):
    root = object()
    opened = []
    monkeypatch.setattr(report_import, "ReportImportWindow", lambda parent: opened.append(parent))
    menu = _Menu()

    report_import.register_report_import_menu_action(menu, root)

    assert len(menu.commands) == 1
    assert menu.commands[0]["label"] == "انتخاب و بررسی فایل گزارش اکسل"
    menu.commands[0]["command"]()
    assert opened == [root]


def test_only_controlled_report_types_are_exposed():
    assert report_import.REPORT_TYPES == {
        "گزارش فعالیت ماهانه": "MONTHLY_ACTIVITY",
        "گزارش مالی دوره‌ای": "PERIODIC_FINANCIAL",
    }


def test_rejected_source_summary_contains_fingerprint_but_no_financial_values():
    summary = report_import.ReportImportWindow._source_summary(
        "report.xlsx", 4096, "a" * 64,
    )

    assert "report.xlsx" in summary
    assert "4,096 بایت" in summary
    assert "a" * 64 in summary
    assert "فایل خوانده شد اما قرارداد منبع را رعایت نمی‌کند." in summary

def test_owned_cell_preview_shows_only_cells_inside_approved_owned_ranges():
    from enum import StrEnum
    from types import SimpleNamespace

    class Kind(StrEnum):
        PRESENT_TEXT = "PRESENT_TEXT"
        PRESENT_NUMBER = "PRESENT_NUMBER"
        BLANK = "BLANK"

    def cell(coordinate, kind, **values):
        return SimpleNamespace(
            cell_ref=SimpleNamespace(worksheet_ordinal=1, coordinate=coordinate),
            value_kind=kind,
            text_value=values.get("text_value"),
            numeric_lexical=values.get("numeric_lexical"),
            numeric_value=values.get("numeric_value"),
        )

    observation = SimpleNamespace(cells=(
        cell("B3", Kind.PRESENT_TEXT, text_value="123"),
        cell("B2", Kind.PRESENT_NUMBER, numeric_lexical="4500", numeric_value=4500),
        cell("C3", Kind.BLANK),
        cell("D3", Kind.PRESENT_TEXT, text_value="not owned"),
    ))
    match = SimpleNamespace(
        status="MATCHED",
        worksheet_ordinal=1,
        owned_coordinate_map=(("table-a", "B2:C3"),),
    )

    preview = report_import.build_owned_cell_preview(observation, match)

    assert preview == (
        ("B2", "table-a", "PRESENT_NUMBER", "4500"),
        ("B3", "table-a", "PRESENT_TEXT", "123"),
        ("C3", "table-a", "BLANK", "[خالی]"),
    )


def test_owned_cell_preview_fails_closed_for_non_matching_template():
    observation = type("Observation", (), {"cells": ()})()
    match = type("Match", (), {"status": "TEMPLATE_AMBIGUOUS"})()

    assert report_import.build_owned_cell_preview(observation, match) == ()



def _valid_report_draft_values():
    return {
        "title": "گزارش مالی دوره‌ای",
        "report_id": "parsian-1404-q1",
        "report_version_id": "parsian-1404-q1-v1",
        "version_number": "1",
        "publication_datetime": "2025-07-22T10:30:00+03:30",
        "source_identity": "local-xlsx-upload",
        "revision_identity": "parsian-1404-q1-rev1",
        "is_audited": "خیر",
        "is_restated": "خیر",
        "scenario": "ACTUAL",
        "scenario_approval_ref": "approved-actual",
        "extraction_standard_id": "excel-literal-v1",
        "extraction_standard_approval_ref": "approved-excel-literal",
        "temporal_type": "DURATION",
        "period_start": "1404/01/01",
        "period_end": "1404/03/31",
        "duration_basis": "YTD",
    }


def test_report_import_draft_builds_explicit_revision_metadata_and_jalali_period():
    from src.ui.report_import import build_report_import_draft

    revision, metadata, period = build_report_import_draft(
        company_id="parsian",
        report_type_id="PERIODIC_FINANCIAL",
        source_sha256="a" * 64,
        values=_valid_report_draft_values(),
    )

    assert revision.report_id == "parsian-1404-q1"
    assert revision.report_version_id == "parsian-1404-q1-v1"
    assert revision.company_id == "parsian"
    assert revision.source_artifact_sha256 == "a" * 64
    assert revision.extraction_standard_approval_ref == "approved-excel-literal"
    assert metadata.version_number == 1
    assert metadata.publication_datetime.utcoffset() is not None
    assert metadata.scenario == "ACTUAL"
    assert period.start == (1404, 1, 1)
    assert period.end == (1404, 3, 31)
    assert period.duration_basis.value == "YTD"


def test_report_import_draft_rejects_periodic_financial_standalone_duration():
    import pytest
    from src.ui.report_import import ReportDraftValidationError, build_report_import_draft

    values = _valid_report_draft_values()
    values["duration_basis"] = "STANDALONE"

    with pytest.raises(ReportDraftValidationError) as error:
        build_report_import_draft(
            company_id="parsian",
            report_type_id="PERIODIC_FINANCIAL",
            source_sha256="a" * 64,
            values=values,
        )

    assert error.value.code == "BANK_PERIODIC_DURATION_MUST_BE_YTD"


def test_report_import_draft_rejects_timezone_naive_publication_datetime():
    import pytest
    from src.ui.report_import import ReportDraftValidationError, build_report_import_draft

    values = _valid_report_draft_values()
    values["publication_datetime"] = "2025-07-22T10:30:00"

    with pytest.raises(ReportDraftValidationError) as error:
        build_report_import_draft(
            company_id="parsian",
            report_type_id="PERIODIC_FINANCIAL",
            source_sha256="a" * 64,
            values=values,
        )

    assert error.value.code == "PUBLICATION_TIMEZONE_REQUIRED"


def test_report_import_draft_rejects_invalid_jalali_calendar_date():
    import pytest
    from src.ui.report_import import ReportDraftValidationError, build_report_import_draft

    values = _valid_report_draft_values()
    values["period_start"] = "1404/12/31"

    with pytest.raises(ReportDraftValidationError) as error:
        build_report_import_draft(
            company_id="parsian",
            report_type_id="PERIODIC_FINANCIAL",
            source_sha256="a" * 64,
            values=values,
        )

    assert error.value.code == "JALALI_DATE_INVALID"


def test_report_import_draft_rejects_uncontrolled_scenario_identity():
    import pytest
    from src.ui.report_import import ReportDraftValidationError, build_report_import_draft

    values = _valid_report_draft_values()
    values["scenario"] = "UNAPPROVED_SCENARIO"

    with pytest.raises(ReportDraftValidationError) as error:
        build_report_import_draft(
            company_id="parsian",
            report_type_id="PERIODIC_FINANCIAL",
            source_sha256="a" * 64,
            values=values,
        )

    assert error.value.code == "SCENARIO_INVALID"


def test_report_import_draft_requires_single_date_and_no_basis_for_instant_period():
    import pytest
    from src.ui.report_import import ReportDraftValidationError, build_report_import_draft

    values = _valid_report_draft_values()
    values["temporal_type"] = "INSTANT"
    values["period_start"] = "1404/03/31"
    values["period_end"] = "1404/04/01"
    values["duration_basis"] = ""

    with pytest.raises(ReportDraftValidationError) as error:
        build_report_import_draft(
            company_id="parsian",
            report_type_id="PERIODIC_FINANCIAL",
            source_sha256="a" * 64,
            values=values,
        )

    assert error.value.code == "INSTANT_PERIOD_INVALID"



def test_admission_review_summary_lists_exact_plan_identity_and_source_provenance():
    from decimal import Decimal
    from types import SimpleNamespace
    from src.ui.report_import import build_admission_review_summary

    fact = SimpleNamespace(
        worksheet_ordinal=1,
        worksheet_name="Sheet1",
        source_coordinate="D17",
        metric_id="cash-and-equivalents",
        period_identity=("DURATION", (1404, 1, 1), (1404, 3, 31)),
        duration_basis="YTD",
        source_value_decimal=Decimal("1250.75"),
        source_unit="RIAL",
        source_currency="IRR",
        source_scale="MILLION",
        value_origin=SimpleNamespace(value="SOURCE_REPORTED"),
        dimensions=(("company_scope", "consolidated"),),
    )
    plan = SimpleNamespace(
        report_id="parsian-1404-q1",
        report_version_id="parsian-1404-q1-v1",
        facts=(fact,),
        duplicate_count=2,
    )

    summary = build_admission_review_summary(plan, source_sha256="a" * 64)

    assert "parsian-1404-q1-v1" in summary
    assert "a" * 64 in summary
    assert "Sheet1!D17" in summary
    assert "cash-and-equivalents" in summary
    assert "1250.75" in summary
    assert "YTD" in summary
    assert "هیچ گزارش، نسخه یا واقعیت مالی" in summary


def test_admission_review_summary_rejects_empty_plan():
    import pytest
    from types import SimpleNamespace
    from src.ui.report_import import ReportDraftValidationError, build_admission_review_summary

    with pytest.raises(ReportDraftValidationError) as error:
        build_admission_review_summary(
            SimpleNamespace(report_id="r1", report_version_id="v1", facts=(), duplicate_count=0),
            source_sha256="a" * 64,
        )

    assert error.value.code == "ADMISSION_PLAN_EMPTY"


def test_persist_admitted_excel_import_calls_atomic_writer_with_reviewed_source_hash(monkeypatch):
    from datetime import datetime, timezone
    from src.ingestion.canonical_admission import RevisionContext
    from src.ingestion.canonical_writer import ReportWriteMetadata

    captured = {}
    expected_result = object()

    def fake_writer(source, **kwargs):
        captured["source"] = source
        captured.update(kwargs)
        return object(), expected_result

    monkeypatch.setattr(report_import, "ingest_excel_source", fake_writer)
    revision = RevisionContext(
        report_id="report-1",
        report_version_id="version-1",
        company_id="parsian",
        source_identity="upload",
        revision_identity="revision-1",
        source_artifact_sha256="b" * 64,
        extraction_standard_id="excel-literal-v1",
        extraction_standard_approval_ref="approval-extraction",
    )
    metadata = ReportWriteMetadata(
        title="گزارش آزمایشی",
        version_number=1,
        publication_datetime=datetime(2025, 7, 22, tzinfo=timezone.utc),
        is_audited=False,
        is_restated=False,
        scenario_approval_ref="approval-actual",
        scenario="ACTUAL",
    )
    specs = {"B2": object()}
    factory = lambda: None

    adapted, result = report_import.persist_admitted_excel_import(
        source_path="report.xlsx",
        company_id="parsian",
        report_type_id="PERIODIC_FINANCIAL",
        selections_by_coordinate=specs,
        revision=revision,
        metadata=metadata,
        session_factory=factory,
    )

    from pathlib import Path
    assert isinstance(captured["source"], Path)
    assert captured["source"] == Path("report.xlsx")
    assert captured["company_id"] == "parsian"
    assert captured["report_type_id"] == "PERIODIC_FINANCIAL"
    assert captured["selections_by_coordinate"] is specs
    assert captured["revision"] is revision
    assert captured["metadata"] is metadata
    assert captured["session_factory"] is factory
    assert captured["expected_source_sha256"] == "b" * 64
    assert result is expected_result


def test_persist_admitted_excel_import_rejects_empty_mapping_before_writer(monkeypatch):
    import pytest
    from datetime import datetime, timezone
    from src.ingestion.canonical_admission import RevisionContext
    from src.ingestion.canonical_writer import ReportWriteMetadata
    from src.ui.report_import import ReportDraftValidationError

    monkeypatch.setattr(
        report_import, "ingest_excel_source",
        lambda *args, **kwargs: pytest.fail("writer must not run for an empty mapping"),
    )
    revision = RevisionContext(
        report_id="report-1", report_version_id="version-1", company_id="parsian",
        source_identity="upload", revision_identity="revision-1",
        source_artifact_sha256="b" * 64,
        extraction_standard_id="excel-literal-v1",
        extraction_standard_approval_ref="approval-extraction",
    )
    metadata = ReportWriteMetadata(
        title="گزارش آزمایشی", version_number=1,
        publication_datetime=datetime(2025, 7, 22, tzinfo=timezone.utc),
        is_audited=False, is_restated=False,
        scenario_approval_ref="approval-actual", scenario="ACTUAL",
    )

    with pytest.raises(ReportDraftValidationError) as error:
        report_import.persist_admitted_excel_import(
            source_path="report.xlsx", company_id="parsian",
            report_type_id="PERIODIC_FINANCIAL",
            selections_by_coordinate={}, revision=revision,
            metadata=metadata, session_factory=lambda: None,
        )

    assert error.value.code == "SEMANTIC_SELECTIONS_MISSING"


def test_persist_admitted_excel_import_rejects_company_context_mismatch(monkeypatch):
    import pytest
    from datetime import datetime, timezone
    from src.ingestion.canonical_admission import RevisionContext
    from src.ingestion.canonical_writer import ReportWriteMetadata
    from src.ui.report_import import ReportDraftValidationError

    monkeypatch.setattr(
        report_import, "ingest_excel_source",
        lambda *args, **kwargs: pytest.fail("writer must not run for a mismatched company"),
    )
    revision = RevisionContext(
        report_id="report-1", report_version_id="version-1", company_id="other-company",
        source_identity="upload", revision_identity="revision-1",
        source_artifact_sha256="b" * 64,
        extraction_standard_id="excel-literal-v1",
        extraction_standard_approval_ref="approval-extraction",
    )
    metadata = ReportWriteMetadata(
        title="گزارش آزمایشی", version_number=1,
        publication_datetime=datetime(2025, 7, 22, tzinfo=timezone.utc),
        is_audited=False, is_restated=False,
        scenario_approval_ref="approval-actual", scenario="ACTUAL",
    )

    with pytest.raises(ReportDraftValidationError) as error:
        report_import.persist_admitted_excel_import(
            source_path="report.xlsx", company_id="parsian",
            report_type_id="PERIODIC_FINANCIAL",
            selections_by_coordinate={"B2": object()}, revision=revision,
            metadata=metadata, session_factory=lambda: None,
        )

    assert error.value.code == "IMPORT_CONTEXT_INVALID"
