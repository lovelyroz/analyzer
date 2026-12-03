"""Owner-run persistence and lifecycle coverage for the BANK template catalog."""
import json

import pytest
from sqlalchemy import create_engine, inspect, select
from sqlalchemy.exc import IntegrityError
from sqlalchemy import text
from sqlalchemy.orm import Session

from src.ingestion.excel.deterministic_matcher import PartitionRule, TableRule, TemplateVersion
from src.ingestion.excel.template_lifecycle import TemplateLifecycleService
from src.ingestion.excel.template_repository import TemplateCatalogRepository
from src.ingestion.excel.template_catalog import TemplateResolutionError
from src.migrations.runner import MigrationRunner
from src.models.canonical import CanonicalApproval, CanonicalIdentityBinding
from src.models.entity import Company, Industry
from src.models.template_catalog import (
    CompanyTableTemplate, CompanyTableTemplateVersion, TemplateColumnSlot,
    TemplateHeaderBinding, TemplateLayoutNode, TemplateWorksheet,
    TemplateExtractionSpan, TemplateNodeRange,
)


def _definition(version: str) -> TemplateVersion:
    return TemplateVersion("template-test", version, False, "a" * 64, "Annual", 1,
        (TableRule("income", "A1", "Income", "A1:B2", header_cells=(("B1", "Amount"),),
                   owned_ranges=("B2:B2",)),))


@pytest.fixture
def catalog_session(tmp_path):
    engine = create_engine(f"sqlite:///{tmp_path / 'template_catalog.sqlite'}")
    MigrationRunner(engine).upgrade()
    with Session(engine) as session:
        with session.begin():
            industry = Industry(industry_code="BANK", industry_name="Bank")
            session.add(industry)
            session.flush()
            company = Company(ticker="TEST", company_name="Test", codal_symbol="company-test",
                              industry_id=industry.industry_id)
            session.add(company)
            session.flush()
            session.add(CanonicalIdentityBinding(identity_kind="company", external_identity="company-test",
                internal_id=company.company_id, approval_ref="company-test-binding", is_active=True))
            session.add(CanonicalApproval(approval_ref="company-test-binding", approval_kind="company",
                external_identity="company-test", scope_json='{"industry_code":"BANK"}', is_active=True))
            yield session, company.company_id
    engine.dispose()


def _create_approved(session, company_id: int, version: str, supersedes: int | None = None) -> int:
    definition = _definition(version)
    repository = TemplateCatalogRepository(session)
    record = repository.create_draft(template_id="template-test", company_id=company_id,
        report_type_id="PERIODIC_FINANCIAL", version_label=version,
        source_workbook_sha256=definition.source_workbook_sha256, actor="test-operator",
        definition=definition, supersedes_version_id=supersedes)
    reference = f"approval-{version}"
    identity = f"template-test:{version}:{definition.template_sha256}"
    scope = {"company_id": "company-test", "report_type_id": "PERIODIC_FINANCIAL",
             "template_id": "template-test", "template_version": version,
             "template_sha256": definition.template_sha256.lower()}
    session.add(CanonicalApproval(approval_ref=reference, approval_kind="template",
        external_identity=identity, scope_json=json.dumps(scope, sort_keys=True, separators=(",", ":")),
        is_active=True))
    session.flush()
    TemplateLifecycleService(session).approve(record.template_version_id,
        actor="test-operator", approval_ref=reference, company_external_id="company-test")
    return record.template_version_id


def test_repository_resolves_exact_approved_version_and_retires_predecessor(catalog_session):
    session, company_id = catalog_session
    fks = inspect(session.bind).get_foreign_keys("canonical_report_versions")
    assert any("template_version_id" in fk["constrained_columns"]
               and fk["referred_table"] == "company_table_template_version" for fk in fks)
    with session.begin_nested():
        first_id = _create_approved(session, company_id, "1")
        repository = TemplateCatalogRepository(session)
        first, definition = repository.resolve(company_external_id="company-test",
            report_type_id="PERIODIC_FINANCIAL")
        assert first.template_version_id == first_id
        assert definition.template_sha256 == first.template_sha256
        second_id = _create_approved(session, company_id, "2", first_id)
        second, _ = repository.resolve(company_external_id="company-test",
            report_type_id="PERIODIC_FINANCIAL")
        assert second.template_version_id == second_id
        assert session.get(CompanyTableTemplateVersion, first_id).status == "RETIRED"
        assert len(list(session.scalars(select(CompanyTableTemplateVersion).where(
            CompanyTableTemplateVersion.status == "APPROVED")))) == 1


def test_repository_fails_closed_for_an_unapproved_draft(catalog_session):
    session, company_id = catalog_session
    with session.begin_nested():
        definition = _definition("1")
        TemplateCatalogRepository(session).create_draft(template_id="template-test",
            company_id=company_id, report_type_id="PERIODIC_FINANCIAL", version_label="1",
            source_workbook_sha256=definition.source_workbook_sha256, actor="test-operator",
            definition=definition)
        with pytest.raises(TemplateResolutionError, match="TEMPLATE_INACTIVE"):
            TemplateCatalogRepository(session).resolve(company_external_id="company-test",
                report_type_id="PERIODIC_FINANCIAL")


def test_draft_revision_requires_valid_predecessor_and_exact_scope(catalog_session):
    session, company_id = catalog_session
    with session.begin_nested():
        definition = _definition("1")
        first = TemplateCatalogRepository(session).create_draft(template_id="template-test",
            company_id=company_id, report_type_id="PERIODIC_FINANCIAL", version_label="1",
            source_workbook_sha256=definition.source_workbook_sha256, actor="test-operator",
            definition=definition)
        next_definition = _definition("2")
        with pytest.raises(ValueError, match="TEMPLATE_SUPERSESSION_INVALID"):
            TemplateCatalogRepository(session).create_draft(template_id="template-test",
                company_id=company_id, report_type_id="PERIODIC_FINANCIAL", version_label="2",
                source_workbook_sha256=next_definition.source_workbook_sha256,
                actor="test-operator", definition=next_definition,
                supersedes_version_id=first.template_version_id)
        with pytest.raises(TemplateResolutionError, match="TEMPLATE_NOT_FOUND"):
            TemplateCatalogRepository(session).resolve(company_external_id="other-company",
                report_type_id="PERIODIC_FINANCIAL")


def test_approved_template_structure_is_immutable(catalog_session):
    session, company_id = catalog_session
    with session.begin_nested():
        version_id = _create_approved(session, company_id, "1")
        with pytest.raises(IntegrityError):
            with session.begin_nested():
                row = session.get(CompanyTableTemplateVersion, version_id)
                row.template_sha256 = "c" * 64
                session.flush()


def test_retired_template_approval_audit_is_immutable(catalog_session):
    session, company_id = catalog_session
    with session.begin_nested():
        first_id = _create_approved(session, company_id, "1")
        _create_approved(session, company_id, "2", first_id)
        with pytest.raises(IntegrityError):
            with session.begin_nested():
                retired = session.get(CompanyTableTemplateVersion, first_id)
                retired.approved_by = "forged-operator"
                session.flush()


def test_layout_parent_bounds_and_inherited_header_are_database_guarded(catalog_session):
    session, company_id = catalog_session
    with session.begin_nested():
        definition = _definition("1")
        version = TemplateCatalogRepository(session).create_draft(
            template_id="template-test", company_id=company_id,
            report_type_id="PERIODIC_FINANCIAL", version_label="1",
            source_workbook_sha256=definition.source_workbook_sha256,
            actor="test-operator", definition=definition,
        )
        worksheet = session.scalar(select(TemplateWorksheet).where(
            TemplateWorksheet.template_version_id == version.template_version_id))
        parent = session.scalar(select(TemplateLayoutNode).where(
            TemplateLayoutNode.template_version_id == version.template_version_id))
        child = TemplateLayoutNode(
            worksheet_id=worksheet.worksheet_id,
            template_version_id=version.template_version_id,
            parent_node_id=parent.node_id, node_kind="SUBTABLE", node_code="outside",
            display_name="Outside", order_index=2,
            min_row=3, max_row=3, min_column=1, max_column=2,
            marker_cell_coordinate="A3", marker_text="Section",
        )
        with pytest.raises(IntegrityError):
            with session.begin_nested():
                session.add(child)
                session.flush()
        with pytest.raises(IntegrityError):
            with session.begin_nested():
                session.add(TemplateHeaderBinding(
                    node_id=parent.node_id, binding_mode="INHERIT",
                    source_node_id=parent.node_id,
                ))
                session.flush()
        child = TemplateLayoutNode(
            worksheet_id=worksheet.worksheet_id,
            template_version_id=version.template_version_id,
            parent_node_id=parent.node_id, node_kind="SUBTABLE", node_code="inheriting",
            display_name="Inheriting", order_index=2,
            min_row=2, max_row=2, min_column=1, max_column=2,
            marker_cell_coordinate="A2", marker_text="Section",
        )
        session.add(child)
        session.flush()
        with pytest.raises(IntegrityError):
            with session.begin_nested():
                child.max_row = 3
                session.flush()
        child.max_row = 2
        session.flush()
        parent.min_row = 2  # Still contains the existing SUBTABLE.
        session.flush()
        with pytest.raises(IntegrityError):
            with session.begin_nested():
                parent.min_row = 3
                session.flush()
        session.add(TemplateHeaderBinding(
            node_id=child.node_id, binding_mode="INHERIT", source_node_id=parent.node_id,
        ))
        session.flush()
        with pytest.raises(IntegrityError):
            with session.begin_nested():
                session.add(TemplateColumnSlot(
                    node_id=child.node_id, slot_code="DUPLICATE_PARENT_SLOT",
                    ordinal=1, source_column_index=2, column_role="DATA",
                ))
                session.flush()


def test_inherited_child_references_parent_slots_without_copying(catalog_session):
    session, company_id = catalog_session
    definition = TemplateVersion(
        "template-test", "1", False, "a" * 64, "Annual", 1,
        (TableRule(
            "income", "A1", "Income", "A1:B4",
            header_cells=(("B1", "Amount"),), owned_ranges=("B2:B4",),
            partitions=(PartitionRule(
                code="income-detail", marker_cell="A2", marker_text="Detail",
                bounds="A2:B4", header_inheritance="PARENT",
                owned_ranges=("B2:B4",),
            ),),
        ),),
    )
    with session.begin_nested():
        version = TemplateCatalogRepository(session).create_draft(
            template_id="template-test", company_id=company_id,
            report_type_id="PERIODIC_FINANCIAL", version_label="1",
            source_workbook_sha256=definition.source_workbook_sha256,
            actor="test-operator", definition=definition,
        )
        nodes = list(session.scalars(select(TemplateLayoutNode).where(
            TemplateLayoutNode.template_version_id == version.template_version_id
        ).order_by(TemplateLayoutNode.order_index)))
        assert len(list(session.scalars(select(TemplateColumnSlot).where(
            TemplateColumnSlot.node_id == nodes[0].node_id)))) == 1
        assert list(session.scalars(select(TemplateColumnSlot).where(
            TemplateColumnSlot.node_id == nodes[1].node_id))) == []


def test_extraction_spans_validate_overlap_body_and_local_slot(catalog_session):
    session, company_id = catalog_session
    definition = TemplateVersion("template-test", "1", False, "a" * 64, "Annual", 1,
        (TableRule("income", "A1", "Income", "A1:B4",
                   header_cells=(("B1", "Amount"),), owned_ranges=("B2:B4",)),))
    with session.begin_nested():
        version = TemplateCatalogRepository(session).create_draft(
            template_id="template-test", company_id=company_id,
            report_type_id="PERIODIC_FINANCIAL", version_label="1",
            source_workbook_sha256=definition.source_workbook_sha256,
            actor="test-operator", definition=definition)
        node = session.scalar(select(TemplateLayoutNode).where(
            TemplateLayoutNode.template_version_id == version.template_version_id))
        session.add(TemplateNodeRange(node_id=node.node_id, range_role="BODY", range_order=2,
            min_row=2, max_row=4, min_column=3, max_column=3, source_a1_range="C2:C4"))
        session.flush()
        repository = TemplateCatalogRepository(session)
        first = repository.add_extraction_span(node_id=node.node_id, source_column_index=2,
            start_row=2, end_row=3, span_order=1)
        repository.add_extraction_span(node_id=node.node_id, source_column_index=2,
            start_row=4, end_row=4, span_order=2)
        with pytest.raises(TemplateResolutionError, match="TEMPLATE_SPAN_OVERLAP"):
            repository.add_extraction_span(node_id=node.node_id, source_column_index=2,
                start_row=3, end_row=4, span_order=3)
        with pytest.raises(TemplateResolutionError, match="TEMPLATE_SPAN_BODY_INVALID"):
            repository.update_extraction_span(first.span_id, node_id=node.node_id,
                source_column_index=2, start_row=1, end_row=2)
        with pytest.raises(TemplateResolutionError, match="TEMPLATE_SPAN_SLOT_INVALID"):
            repository.add_extraction_span(node_id=node.node_id, source_column_index=3,
                start_row=2, end_row=2, span_order=3)
        with pytest.raises(IntegrityError):
            with session.begin_nested():
                session.execute(text(
                    "INSERT INTO template_extraction_span "
                    "(node_id,source_column_index,start_row,end_row,value_state_policy,span_order) "
                    "VALUES (:node,2,3,4,'BLANK_GRAY_AS_ZERO',3)"), {"node": node.node_id})
        second = session.scalar(select(TemplateExtractionSpan).where(
            TemplateExtractionSpan.node_id == node.node_id,
            TemplateExtractionSpan.span_order == 2))
        with pytest.raises(IntegrityError):
            with session.begin_nested():
                session.execute(text(
                    "UPDATE template_extraction_span SET start_row=3 WHERE span_id=:span"),
                    {"span": second.span_id})
        with pytest.raises(IntegrityError):
            with session.begin_nested():
                session.execute(text(
                    "INSERT INTO template_extraction_span "
                    "(node_id,source_column_index,start_row,end_row,value_state_policy,span_order) "
                    "VALUES (:node,2,5,5,'BLANK_GRAY_AS_ZERO',3)"), {"node": node.node_id})
        with pytest.raises(IntegrityError):
            with session.begin_nested():
                session.execute(text(
                    "INSERT INTO template_extraction_span "
                    "(node_id,source_column_index,start_row,end_row,value_state_policy,span_order) "
                    "VALUES (:node,3,2,2,'BLANK_GRAY_AS_ZERO',3)"), {"node": node.node_id})


def test_extraction_spans_resolve_inherited_parent_slot(catalog_session):
    session, company_id = catalog_session
    definition = TemplateVersion("template-test", "1", False, "a" * 64, "Annual", 1,
        (TableRule("income", "A1", "Income", "A1:B4",
            header_cells=(("B1", "Amount"),), owned_ranges=("B2:B4",),
            partitions=(PartitionRule("detail", "A2", "Detail", "A2:B4",
                header_inheritance="PARENT", owned_ranges=("B2:B4",)),)),))
    with session.begin_nested():
        version = TemplateCatalogRepository(session).create_draft(
            template_id="template-test", company_id=company_id,
            report_type_id="PERIODIC_FINANCIAL", version_label="1",
            source_workbook_sha256=definition.source_workbook_sha256,
            actor="test-operator", definition=definition)
        child = session.scalar(select(TemplateLayoutNode).where(
            TemplateLayoutNode.template_version_id == version.template_version_id,
            TemplateLayoutNode.node_kind == "SUBTABLE"))
        session.add(TemplateNodeRange(node_id=child.node_id, range_role="BODY", range_order=2,
            min_row=2, max_row=4, min_column=3, max_column=3, source_a1_range="C2:C4"))
        session.flush()
        repository = TemplateCatalogRepository(session)
        repository.add_extraction_span(node_id=child.node_id, source_column_index=2,
            start_row=2, end_row=4, span_order=1)
        with pytest.raises(TemplateResolutionError, match="TEMPLATE_SPAN_SLOT_INVALID"):
            repository.add_extraction_span(node_id=child.node_id, source_column_index=3,
                start_row=2, end_row=2, span_order=2)


def test_template_company_report_scope_is_unique(catalog_session):
    session, company_id = catalog_session
    template = CompanyTableTemplate(template_id="template-test", company_id=company_id,
        report_type_id="PERIODIC_FINANCIAL", created_by="test-operator")
    session.add(template)
    session.flush()
    duplicate = CompanyTableTemplate(template_id="template-duplicate", company_id=company_id,
        report_type_id="PERIODIC_FINANCIAL", created_by="test-operator")
    with pytest.raises(IntegrityError):
        with session.begin_nested():
            session.add(duplicate)
            session.flush()
