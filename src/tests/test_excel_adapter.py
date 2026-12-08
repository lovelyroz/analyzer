"""Synthetic end-to-end coverage; fixtures are not production approvals."""
from dataclasses import replace
from decimal import Decimal
from hashlib import sha256
from io import BytesIO

from openpyxl import Workbook
from openpyxl.styles import PatternFill

from src.ingestion.canonical_admission import RevisionContext, ValueOrigin
from src.ingestion.excel.adapter import adapt_excel_source as _adapt_excel_source
from src.ingestion.excel.canonical_input import (
    ApprovedSelection,
    CanonicalInputSpec,
    DurationBasis,
    JalaliPeriod,
    TemporalType,
)
from src.ingestion.excel.deterministic_matcher import TableRule, TemplateVersion
from src.ingestion.excel.dto import CellValueKind
from src.ingestion.excel.period_assignment import (
    PeriodAssignmentGroup,
    PeriodAssignmentOrigin,
)


def _approved(identity, *, count=1):
    return ApprovedSelection(identity, True, count, f"approval-{identity}")


def _spec(*, metric_count=1, period=None):
    return CanonicalInputSpec(
        company=_approved("company-1"),
        report_type=_approved("PERIODIC_FINANCIAL"),
        report_version=_approved("version-1"),
        metric=_approved("metric-sales", count=metric_count),
        source_unit=_approved("unit-rial"),
        source_currency=_approved("currency-irr"),
        source_scale=_approved("scale-unit"),
        period=period or JalaliPeriod(
            TemporalType.DURATION,
            (1404, 1, 1),
            (1404, 12, 29),
            DurationBasis.YTD,
        ),
        period_mapping=_approved("period-1404-ytd"),
        source_label=_approved("label-sales"),
        source_header=_approved("header-current"),
    )


def adapt_excel_source(source, *, template, selections_by_coordinate, **kwargs):
    """Use a disposable persistent BANK catalog fixture for adapter coverage."""
    import json
    from sqlalchemy import create_engine
    from sqlalchemy.orm import Session
    from src.core.database import Base
    from src.models.entity import Company, Industry
    from src.models.canonical import CanonicalApproval, CanonicalIdentityBinding
    from src.models.template_catalog import CanonicalReportType
    from src.ingestion.excel.template_repository import TemplateCatalogRepository
    from src.ingestion.excel.template_lifecycle import TemplateLifecycleService

    engine = create_engine("sqlite://")
    needed = {"industries", "companies", "canonical_approvals", "canonical_identity_bindings", "canonical_report_types",
              "company_table_template", "company_table_template_version", "template_worksheet",
              "template_layout_node", "template_node_range", "template_header_binding",
              "template_header_cell", "template_column_slot", "template_extraction_span"}
    Base.metadata.create_all(engine, tables=[t for t in Base.metadata.sorted_tables if t.name in needed])
    with Session(engine) as session, session.begin():
        industry = Industry(industry_code="BANK", industry_name="Bank")
        session.add(industry)
        session.flush()
        company = Company(ticker="TEST", company_name="Test", codal_symbol="company-1",
                          industry_id=industry.industry_id)
        session.add_all([company, CanonicalReportType(report_type_id="PERIODIC_FINANCIAL",
                                                      display_name="Periodic financial")])
        session.flush()
        session.add(CanonicalApproval(approval_ref="company-fixture", approval_kind="company",
            external_identity="company-1", scope_json='{"industry_code":"BANK"}', is_active=True))
        session.add(CanonicalIdentityBinding(identity_kind="company", external_identity="company-1",
            internal_id=company.company_id, approval_ref="company-fixture", is_active=True))
        session.add(CanonicalApproval(approval_ref="industry-fixture", approval_kind="industry",
            external_identity="BANK", scope_json='{}', is_active=True))
        session.add(CanonicalIdentityBinding(identity_kind="industry", external_identity="BANK",
            internal_id=industry.industry_id, approval_ref="industry-fixture", is_active=True))
        session.flush()
        repo = TemplateCatalogRepository(session)
        version = repo.create_draft(template_id=template.template_id, company_id=company.company_id,
            report_type_id="PERIODIC_FINANCIAL", version_label=template.version,
            source_workbook_sha256=template.source_workbook_sha256, actor="test-fixture",
            definition=template)
        if template.approved:
            ref = "test-template-approval"
            identity = f"{template.template_id}:{template.version}:{template.template_sha256}"
            scope = {"industry_code": "BANK", "report_type_id": "PERIODIC_FINANCIAL",
                     "template_id": template.template_id, "template_version": template.version,
                     "template_sha256": template.template_sha256.lower()}
            session.add(CanonicalApproval(approval_ref=ref, approval_kind="template",
                external_identity=identity, scope_json=json.dumps(scope, sort_keys=True, separators=(",", ":")),
                is_active=True))
            session.flush()
            TemplateLifecycleService(session).approve(version.template_version_id,
                actor="test-fixture", approval_ref=ref, company_external_id="company-1")
        company_id = kwargs.pop("company_id", "company-1")
        report_type_id = kwargs.pop("report_type_id", "PERIODIC_FINANCIAL")
        return _adapt_excel_source(source, template_repository=repo, template_session=session,
            company_id=company_id, report_type_id=report_type_id,
            selections_by_coordinate=selections_by_coordinate, **kwargs)


def _source_and_template(values=("125.50",)):
    """Build a synthetic workbook and matching test-only template fixture."""
    workbook = Workbook()
    sheet = workbook.active
    sheet.title = "Annual"
    sheet["A1"] = "Revenue"
    sheet["B1"] = "Amount"
    coordinates = ("B2", "C2", "D2")
    for coordinate, value in zip(coordinates, values):
        if value is None:
            sheet[coordinate].fill = PatternFill(fill_type="solid", fgColor="FFFFFF")
        else:
            sheet[coordinate] = value
    stream = BytesIO()
    workbook.save(stream)
    source = stream.getvalue()
    last_column = coordinates[len(values) - 1][0]
    template = TemplateVersion(
        template_id="fixture-template",
        version="3",
        approved=True,
        source_workbook_sha256="a" * 64,
        worksheet_name="Annual",
        worksheet_ordinal=1,
        tables=(TableRule(
            code="income-statement",
            title_cell="A1",
            title_text="Revenue",
            bounds=f"A1:{last_column}2",
            header_cells=(("B1", "Amount"),),
            owned_ranges=(f"B2:{last_column}2",),
        ),),
    )
    return source, template


def _revision(source_hash):
    return RevisionContext(
        report_id="report-1",
        report_version_id="version-1",
        company_id="company-1",
        source_identity="fixture-source-1",
        revision_identity="fixture-revision-1",
        source_artifact_sha256=source_hash,
        extraction_standard_id="standard-v1",
        extraction_standard_approval_ref="approval-standard-v1",
    )


def test_valid_source_matches_builds_explicit_candidate_and_admits_only_on_request():
    source, template = _source_and_template()
    source_hash = sha256(source).hexdigest()
    selections = {"B2": _spec()}

    prepared = adapt_excel_source(
        source,
        template=template,
        selections_by_coordinate=selections,
        expected_source_sha256=source_hash,
    )
    assert prepared.accepted
    assert prepared.admission_plan is None
    assert len(prepared.submissions) == 1
    candidate = prepared.submissions[0].candidate
    assert candidate.source_workbook_sha256 == source_hash
    assert candidate.worksheet_name == "Annual"
    assert candidate.source_coordinate == "B2"
    assert candidate.source_text == "125.50"
    assert candidate.template_id == template.template_id
    assert candidate.template_version == template.version
    assert candidate.template_sha256 == template.template_sha256
    assert prepared.observation is not None
    assert next(cell for cell in prepared.observation.cells if cell.cell_ref.coordinate == "B1").text_value == "Amount"
    assert prepared.match is not None and prepared.match.coordinate_map == (("income-statement", "A1:B2"),)

    admitted = adapt_excel_source(
        source,
        template=template,
        selections_by_coordinate=selections,
        admit=True,
        revision=_revision(source_hash),
    )
    assert admitted.accepted
    assert admitted.admission_plan is not None
    assert admitted.admission_plan.execution_allowed is True
    assert admitted.admission_plan.physical_persistence_compatible is True
    assert admitted.admission_plan.atomicity_unit == "REPORT_VERSION"
    fact, = admitted.admission_plan.facts
    assert fact.company_id == "company-1"
    assert fact.report_type_id == "PERIODIC_FINANCIAL"
    assert fact.report_version_id == "version-1"
    assert fact.metric_id == "metric-sales"
    assert fact.source_unit == "unit-rial"
    assert fact.source_currency == "currency-irr"
    assert fact.source_scale == "scale-unit"
    assert fact.period_identity == ("DURATION", (1404, 1, 1), (1404, 12, 29))
    assert fact.duration_basis == "YTD"
    assert fact.source_value_decimal == Decimal("125.50")
    assert fact.value_integer == 126
    assert fact.source_artifact_sha256 == source_hash
    assert fact.template_id == "fixture-template"
    assert fact.template_version == "3"
    assert fact.template_sha256 == template.template_sha256
    assert fact.extraction_owner == "income-statement"
    assert set(fact.approval_references) >= {
        ("company", "company-1", "approval-company-1"),
        ("report_type", "PERIODIC_FINANCIAL", "approval-PERIODIC_FINANCIAL"),
        ("report_version", "version-1", "approval-version-1"),
        ("metric", "metric-sales", "approval-metric-sales"),
        ("unit", "unit-rial", "approval-unit-rial"),
        ("currency", "currency-irr", "approval-currency-irr"),
        ("scale", "scale-unit", "approval-scale-unit"),
        ("period_mapping", "period-1404-ytd", "approval-period-1404-ytd"),
    }
    assert admitted.submissions[0].candidate.source_coordinate == "B2"
    assert fact.source_coordinate == "B2"
    assert fact.worksheet_ordinal == 1 and fact.worksheet_name == "Annual"


def test_adapter_resolves_template_by_scope_and_rejects_cross_scope_selections():
    source, template = _source_and_template()
    wrong_scope = adapt_excel_source(source, template=template, company_id="company-2",
        selections_by_coordinate={"B2": _spec()})
    assert "TEMPLATE_NOT_FOUND" in {item.code for item in wrong_scope.diagnostics}
    assert wrong_scope.submissions == ()

    mismatched_selection = adapt_excel_source(source, template=template,
        selections_by_coordinate={"B2": replace(_spec(), company=_approved("company-2"))})
    assert "TEMPLATE_SCOPE_SELECTION_MISMATCH" in {
        item.code for item in mismatched_selection.diagnostics
    }
    assert mismatched_selection.submissions == ()


def test_multi_period_bank_report_preserves_distinct_explicit_ytd_periods():
    source, template = _source_and_template(("1240", "980"))
    current_ytd = replace(
        _spec(),
        period=JalaliPeriod(
            TemporalType.DURATION,
            (1404, 1, 1),
            (1404, 6, 31),
            DurationBasis.YTD,
        ),
        period_mapping=_approved("period-1404-six-month-ytd"),
    )
    comparative_ytd = replace(
        _spec(),
        period=JalaliPeriod(
            TemporalType.DURATION,
            (1403, 1, 1),
            (1403, 6, 31),
            DurationBasis.YTD,
        ),
        period_mapping=_approved("period-1403-six-month-ytd"),
    )
    source_hash = sha256(source).hexdigest()

    result = adapt_excel_source(
        source,
        template=template,
        selections_by_coordinate={"B2": current_ytd, "C2": comparative_ytd},
        admit=True,
        revision=_revision(source_hash),
    )

    assert result.accepted
    assert result.admission_plan is not None
    facts_by_period = {fact.period_identity: fact for fact in result.admission_plan.facts}
    assert len(facts_by_period) == 2
    assert facts_by_period[("DURATION", (1404, 1, 1), (1404, 6, 31))].duration_basis == "YTD"
    assert facts_by_period[("DURATION", (1403, 1, 1), (1403, 6, 31))].duration_basis == "YTD"
    assert {fact.value_integer for fact in facts_by_period.values()} == {1240, 980}
    assert {submission.candidate.source_coordinate for submission in result.submissions} == {"B2", "C2"}


def test_adapter_rejects_standalone_duration_for_bank_periodic_report():
    source, template = _source_and_template(("330",))
    standalone = replace(
        _spec(),
        period=JalaliPeriod(
            TemporalType.DURATION,
            (1404, 4, 1),
            (1404, 6, 31),
            DurationBasis.STANDALONE,
        ),
        period_mapping=_approved("period-1404-q2-standalone"),
    )
    result = adapt_excel_source(
        source,
        template=template,
        selections_by_coordinate={"B2": standalone},
    )
    assert not result.accepted
    assert "BANK_PERIODIC_DURATION_MUST_BE_YTD" in {item.code for item in result.diagnostics}
    assert result.admission_plan is None


def test_instant_period_and_exact_decimal_survive_the_full_chain():
    source, template = _source_and_template(("0.1250",))
    instant = replace(
        _spec(),
        period=JalaliPeriod(TemporalType.INSTANT, (1404, 6, 31), (1404, 6, 31)),
        period_mapping=_approved("period-1404-06-instant"),
    )
    source_hash = sha256(source).hexdigest()

    result = adapt_excel_source(
        source,
        template=template,
        selections_by_coordinate={"B2": instant},
        expected_source_sha256=source_hash,
        admit=True,
        revision=_revision(source_hash),
    )

    assert result.accepted
    submission, = result.submissions
    assert submission.candidate.source_coordinate == "B2"
    assert submission.candidate.temporal_type is TemporalType.INSTANT
    assert submission.candidate.period_start_jalali == (1404, 6, 31)
    assert submission.candidate.period_end_jalali == (1404, 6, 31)
    assert result.admission_plan is not None
    fact, = result.admission_plan.facts
    assert fact.period_identity == ("INSTANT", (1404, 6, 31), (1404, 6, 31))
    assert fact.duration_basis is None
    assert fact.source_value_decimal == Decimal("0.1250")
    assert fact.value_integer == 0


def test_duplicate_and_conflicting_facts_keep_all_or_nothing_admission_semantics():
    same_source, same_template = _source_and_template(("42", "42"))
    same_hash = sha256(same_source).hexdigest()
    same = adapt_excel_source(
        same_source,
        template=same_template,
        selections_by_coordinate={"B2": _spec(), "C2": _spec()},
        admit=True,
        revision=_revision(same_hash),
    )
    # Equal values at different source coordinates are not interchangeable provenance.
    # Reject rather than silently discard one of the two source locations.
    assert not same.accepted
    assert "DUPLICATE_PROVENANCE_CONFLICT" in {item.code for item in same.diagnostics}
    assert same.admission_plan is None
    assert same.submissions == ()

    conflict_source, conflict_template = _source_and_template(("42", "43"))
    conflict_hash = sha256(conflict_source).hexdigest()
    conflict = adapt_excel_source(
        conflict_source,
        template=conflict_template,
        selections_by_coordinate={"B2": _spec(), "C2": _spec()},
        admit=True,
        revision=_revision(conflict_hash),
    )
    assert not conflict.accepted
    assert "INTRA_BATCH_CONFLICT" in {item.code for item in conflict.diagnostics}
    assert conflict.admission_plan is None
    assert conflict.submissions == ()


def test_unapproved_template_and_wrong_worksheet_fail_closed():
    source, template = _source_and_template()
    unapproved = adapt_excel_source(
        source,
        template=replace(template, approved=False),
        selections_by_coordinate={"B2": _spec()},
    )
    assert not unapproved.accepted
    assert "TEMPLATE_INACTIVE" in {item.code for item in unapproved.diagnostics}
    assert unapproved.submissions == ()

    wrong_sheet = adapt_excel_source(
        source,
        template=replace(template, worksheet_name="Other"),
        selections_by_coordinate={"B2": _spec()},
    )
    assert "WORKSHEET_IDENTITY_MISMATCH" in {item.code for item in wrong_sheet.diagnostics}
    assert wrong_sheet.submissions == ()


def test_expected_source_hash_mismatch_is_rejected():
    source, template = _source_and_template()
    original_hash = sha256(source).hexdigest()
    changed_source, _ = _source_and_template(("125.51",))
    assert sha256(changed_source).hexdigest() != original_hash
    result = adapt_excel_source(
        changed_source,
        template=template,
        selections_by_coordinate={"B2": _spec()},
        expected_source_sha256=original_hash,
    )
    assert [item.code for item in result.diagnostics] == ["SOURCE_HASH_MISMATCH"]
    assert result.submissions == ()


def test_formula_source_is_rejected_by_existing_reader_contract():
    source, template = _source_and_template(("=1+1",))
    result = adapt_excel_source(
        source,
        template=template,
        selections_by_coordinate={"B2": _spec()},
    )
    assert not result.accepted
    assert "EXCEL_UNSUPPORTED_CELL_VALUE" in {item.code for item in result.diagnostics}
    assert result.match is None
    assert result.submissions == ()


def test_missing_or_ambiguous_semantic_and_temporal_selections_reject():
    source, template = _source_and_template()
    missing = adapt_excel_source(source, template=template, selections_by_coordinate={})
    assert "IN_SCOPE_SELECTION_MISSING" in {item.code for item in missing.diagnostics}

    ambiguous = adapt_excel_source(
        source,
        template=template,
        selections_by_coordinate={"B2": _spec(metric_count=2)},
    )
    assert "MAPPING_AMBIGUOUS" in {item.code for item in ambiguous.diagnostics}

    unapproved = adapt_excel_source(
        source,
        template=template,
        selections_by_coordinate={
            "B2": replace(_spec(), source_currency=ApprovedSelection("currency-irr", False, 1, None))
        },
    )
    assert "MAPPING_NOT_APPROVED" in {item.code for item in unapproved.diagnostics}

    # A missing temporal selection is rejected by the existing candidate builder.
    missing_period = adapt_excel_source(
        source,
        template=template,
        selections_by_coordinate={"B2": replace(_spec(), period=None)},
    )
    assert "PERIOD_MISSING" in {item.code for item in missing_period.diagnostics}


def test_blank_zero_and_zero_fallback_remain_distinct_through_adapter():
    blank_source, blank_template = _source_and_template((None,))
    without_rule = adapt_excel_source(
        blank_source,
        template=blank_template,
        selections_by_coordinate={"B2": _spec()},
    )
    assert "SOURCE_VALUE_MISSING" in {item.code for item in without_rule.diagnostics}
    assert without_rule.submissions == ()

    rule = ApprovedSelection("metric-sales", True, 1, "approved-zero-rule")
    with_fallback = adapt_excel_source(
        blank_source,
        template=blank_template,
        selections_by_coordinate={"B2": _spec()},
        zero_fallback_rules_by_coordinate={"B2": rule},
        admit=True,
        revision=_revision(sha256(blank_source).hexdigest()),
    )
    assert with_fallback.accepted
    fallback_candidate = with_fallback.submissions[0].candidate
    assert fallback_candidate.source_value_kind is CellValueKind.BLANK
    assert fallback_candidate.source_text is None
    assert fallback_candidate.source_native_integer is None
    assert fallback_candidate.value == Decimal(0)
    assert with_fallback.submissions[0].value_origin is ValueOrigin.ZERO_FALLBACK
    assert with_fallback.admission_plan is not None
    assert with_fallback.admission_plan.facts[0].value_origin is ValueOrigin.ZERO_FALLBACK

    zero_source, zero_template = _source_and_template(("0",))
    actual_zero = adapt_excel_source(
        zero_source,
        template=zero_template,
        selections_by_coordinate={"B2": _spec()},
    )
    assert actual_zero.accepted
    assert actual_zero.submissions[0].candidate.source_text == "0"
    assert actual_zero.submissions[0].candidate.value == Decimal(0)
    assert actual_zero.submissions[0].value_origin is ValueOrigin.SOURCE_REPORTED


def test_unknown_in_scope_observation_rejects_whole_unit_with_stable_diagnostics():
    source, template = _source_and_template(("1", "2", "3"))
    source_hash = sha256(source).hexdigest()
    first = {"B2": _spec(), "C2": _spec(metric_count=2)}
    second = {"C2": _spec(metric_count=2), "B2": _spec()}
    left = adapt_excel_source(
        source, template=template, selections_by_coordinate=first,
        expected_source_sha256=source_hash, admit=True, revision=_revision(source_hash),
    )
    right = adapt_excel_source(
        source, template=template, selections_by_coordinate=second,
        expected_source_sha256=source_hash, admit=True, revision=_revision(source_hash),
    )
    assert left.diagnostics == right.diagnostics
    assert {item.code for item in left.diagnostics} == {"MAPPING_AMBIGUOUS", "IN_SCOPE_SELECTION_MISSING"}
    assert left.submissions == right.submissions == ()
    assert left.admission_plan is right.admission_plan is None



def test_adapter_expands_period_groups_from_matched_template_owned_cells_and_retains_evidence():
    source, template = _source_and_template(("1240", "980"))
    source_hash = sha256(source).hexdigest()
    groups = (
        PeriodAssignmentGroup(
            group_id="current-six-months",
            coordinates=("B2",),
            period=JalaliPeriod(
                TemporalType.DURATION, (1404, 1, 1), (1404, 6, 31), DurationBasis.YTD
            ),
            origin=PeriodAssignmentOrigin.OWNER_APPROVED_CONTRACT,
            evidence_refs=("DB-ING-012:CURRENT_1403_6M",),
        ),
        PeriodAssignmentGroup(
            group_id="comparative-six-months",
            coordinates=("C2",),
            period=JalaliPeriod(
                TemporalType.DURATION, (1403, 1, 1), (1403, 6, 31), DurationBasis.YTD
            ),
            origin=PeriodAssignmentOrigin.USER_EXPLICIT_SELECTION,
            evidence_refs=("owner-selection:comparative-six-months",),
        ),
    )
    result = adapt_excel_source(
        source,
        template=template,
        selections_by_coordinate={
            "B2": replace(_spec(), period=None),
            "C2": replace(_spec(), period=None),
        },
        period_assignment_groups=groups,
        expected_source_sha256=source_hash,
        admit=True,
        revision=_revision(source_hash),
    )

    assert result.accepted
    assert result.admission_plan is not None
    assert tuple(item.coordinate for item in result.period_assignments) == ("B2", "C2")
    assert result.period_assignments[0].evidence_refs == ("DB-ING-012:CURRENT_1403_6M",)
    assert result.period_assignments[1].origin is PeriodAssignmentOrigin.USER_EXPLICIT_SELECTION
    facts = {fact.source_coordinate: fact for fact in result.admission_plan.facts}
    assert facts["B2"].period_identity == ("DURATION", (1404, 1, 1), (1404, 6, 31))
    assert facts["C2"].period_identity == ("DURATION", (1403, 1, 1), (1403, 6, 31))
    period_mapping_approval = ("period_mapping", "period-1404-ytd", "approval-period-1404-ytd")
    assert period_mapping_approval in facts["B2"].approval_references
    assert period_mapping_approval in facts["C2"].approval_references
    assert facts["B2"].metric_id == facts["C2"].metric_id == "metric-sales"
    assert facts["B2"].source_unit == facts["C2"].source_unit == "unit-rial"


def test_adapter_rejects_period_groups_that_do_not_cover_all_matched_owned_cells():
    source, template = _source_and_template(("1240", "980"))
    result = adapt_excel_source(
        source,
        template=template,
        selections_by_coordinate={
            "B2": replace(_spec(), period=None),
            "C2": replace(_spec(), period=None),
        },
        period_assignment_groups=(
            PeriodAssignmentGroup(
                group_id="current-only",
                coordinates=("B2",),
                period=JalaliPeriod(
                    TemporalType.DURATION, (1404, 1, 1), (1404, 6, 31), DurationBasis.YTD
                ),
                origin=PeriodAssignmentOrigin.OWNER_APPROVED_CONTRACT,
                evidence_refs=("DB-ING-012:CURRENT_1403_6M",),
            ),
        ),
    )

    assert not result.accepted
    assert "PERIOD_ASSIGNMENT_INCOMPLETE" in {item.code for item in result.diagnostics}
    assert result.submissions == ()
    assert result.admission_plan is None
