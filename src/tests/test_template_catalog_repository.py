"""Owner-run persistence and lifecycle coverage for the BANK template catalog."""
import json
import sqlite3
from pathlib import Path

import pytest
from sqlalchemy import create_engine, inspect, select
from sqlalchemy.exc import IntegrityError
from sqlalchemy import text
from sqlalchemy.orm import Session
from src.migrations import runner as migration_runner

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


def _wide_definition(version: str) -> TemplateVersion:
    return TemplateVersion("template-test", version, False, "a" * 64, "Annual", 1,
        (TableRule("income", "A1", "Income", "A1:B4",
            header_cells=(("B1", "Amount"),), owned_ranges=("B2:B4",)),))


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
            session.add(CanonicalIdentityBinding(identity_kind="industry", external_identity="BANK",
                internal_id=industry.industry_id, approval_ref="industry-bank-binding", is_active=True))
            session.add(CanonicalApproval(approval_ref="industry-bank-binding", approval_kind="industry",
                external_identity="BANK", scope_json='{}', is_active=True))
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
    scope = {"industry_code": "BANK", "report_type_id": "PERIODIC_FINANCIAL",
             "template_id": "template-test", "template_version": version,
             "template_sha256": definition.template_sha256.lower()}
    session.add(CanonicalApproval(approval_ref=reference, approval_kind="template",
        external_identity=identity, scope_json=json.dumps(scope, sort_keys=True, separators=(",", ":")),
        is_active=True))
    session.flush()
    TemplateLifecycleService(session).approve(record.template_version_id,
        actor="test-operator", approval_ref=reference, company_external_id="company-test")
    return record.template_version_id


def _add_table_node(session, version_id: int, worksheet_id: int, code: str, order: int):
    node = TemplateLayoutNode(worksheet_id=worksheet_id, template_version_id=version_id,
        node_kind="TABLE", node_code=code, display_name=code, order_index=order,
        min_row=1, max_row=4, min_column=1, max_column=3,
        title_cell_coordinate="A1", title_text=code)
    session.add(node)
    session.flush()
    session.add(TemplateHeaderBinding(node_id=node.node_id, binding_mode="OWN"))
    session.add(TemplateNodeRange(node_id=node.node_id, range_role="BODY", range_order=1,
        min_row=2, max_row=4, min_column=2, max_column=2, source_a1_range="B2:B4"))
    session.add(TemplateColumnSlot(node_id=node.node_id, slot_code="B", ordinal=1,
        source_column_index=2, column_role="DATA"))
    session.flush()
    return node


@pytest.fixture
def historical_catalog_session(tmp_path, monkeypatch):
    engine = create_engine(f"sqlite:///{tmp_path / 'historical_template_catalog.sqlite'}")
    migrations = tuple(migration_runner._migration_list())
    monkeypatch.setattr(migration_runner, "_migration_list", lambda: migrations[:8])
    assert MigrationRunner(engine).upgrade() == 8
    with engine.begin() as connection:
        connection.execute(text(
            "INSERT INTO schema_migrations(version,name,applied_at) "
            "VALUES (9,'codal_excel_source_metadata','2026-11-07 11:15:36')"))
    monkeypatch.setattr(migration_runner, "_migration_list", lambda: migrations)
    assert MigrationRunner(engine).upgrade() == 27
    with Session(engine) as session:
        with session.begin():
            industry = Industry(industry_code="BANK", industry_name="Bank")
            session.add(industry)
            session.flush()
            company = Company(ticker="TESTH", company_name="Test Historical",
                codal_symbol="company-test-historical", industry_id=industry.industry_id)
            session.add(company)
            session.flush()
            session.add(CanonicalIdentityBinding(identity_kind="company",
                external_identity="company-test-historical", internal_id=company.company_id,
                approval_ref="company-test-historical-binding", is_active=True))
            session.add(CanonicalApproval(approval_ref="company-test-historical-binding",
                approval_kind="company", external_identity="company-test-historical",
                scope_json='{"industry_code":"BANK"}', is_active=True))
            session.add(CanonicalIdentityBinding(identity_kind="industry", external_identity="BANK",
                internal_id=industry.industry_id, approval_ref="industry-bank-historical-binding", is_active=True))
            session.add(CanonicalApproval(approval_ref="industry-bank-historical-binding",
                approval_kind="industry", external_identity="BANK", scope_json='{}', is_active=True))
            yield session, company.company_id
    engine.dispose()



def test_shared_bank_scope_migration_rebuilds_legacy_root_and_preserves_version_fk(tmp_path):
    engine = create_engine(f"sqlite:///{tmp_path / 'legacy_template_scope.sqlite'}")
    assert MigrationRunner(engine).upgrade() == 26
    with engine.connect() as connection:
        connection.exec_driver_sql("PRAGMA foreign_keys=OFF")
        connection.commit()
        connection.exec_driver_sql("BEGIN IMMEDIATE")
        connection.exec_driver_sql(
            "INSERT INTO industries(industry_code,industry_name) VALUES ('BANK','Bank')"
        )
        connection.exec_driver_sql(
            "INSERT INTO companies(ticker,company_name,industry_id,codal_symbol,status,is_active) "
            "VALUES ('LEGACY','Legacy Bank',1,'legacy-bank','ACTIVE',1)"
        )
        connection.exec_driver_sql(
            "INSERT INTO companies(ticker,company_name,industry_id,codal_symbol,status,is_active) "
            "VALUES ('LEGACY2','Second Legacy Bank',1,'legacy-bank-2','ACTIVE',1)"
        )
        connection.exec_driver_sql("CREATE TABLE template_scope_audit (template_id TEXT NOT NULL)")
        connection.exec_driver_sql("DROP TABLE company_table_template")
        connection.exec_driver_sql(
            "CREATE TABLE company_table_template ("
            "template_id VARCHAR(200) NOT NULL PRIMARY KEY, "
            "company_id INTEGER NOT NULL, report_type_id VARCHAR(40) NOT NULL, "
            "created_at DATETIME NOT NULL, created_by VARCHAR(200) NOT NULL, "
            "CONSTRAINT uq_company_template_report_type UNIQUE(company_id,report_type_id), "
            "CONSTRAINT chk_template_id_nonempty CHECK(length(trim(template_id))>0), "
            "FOREIGN KEY(company_id) REFERENCES companies(company_id) ON DELETE RESTRICT, "
            "FOREIGN KEY(report_type_id) REFERENCES canonical_report_types(report_type_id) ON DELETE RESTRICT)"
        )
        connection.exec_driver_sql(
            "INSERT INTO company_table_template VALUES "
            "('legacy-company-template',1,'PERIODIC_FINANCIAL','2026-01-01 00:00:00','legacy-test')"
        )
        connection.exec_driver_sql(
            "CREATE INDEX ix_custom_template_created_by "
            "ON company_table_template(created_by)"
        )
        connection.exec_driver_sql(
            "CREATE TRIGGER trg_custom_template_audit AFTER INSERT ON company_table_template "
            "BEGIN INSERT INTO template_scope_audit(template_id) VALUES (NEW.template_id); END"
        )
        connection.exec_driver_sql(
            "INSERT INTO company_table_template_version "
            "(template_id,version_number,version_label,status,source_workbook_sha256,template_sha256,"
            "template_schema_version,created_at,created_by) "
            "VALUES ('legacy-company-template',1,'1','DRAFT',:source,:template,1,"
            "'2026-01-01 00:00:00','legacy-test')",
            {"source": "a" * 64, "template": "b" * 64},
        )
        connection.commit()
        connection.exec_driver_sql("PRAGMA foreign_keys=ON")
        connection.commit()

    migration_runner._apply_shared_bank_template_scope(engine)
    with engine.connect() as connection:
        legacy = connection.execute(text(
            "SELECT scope_type,company_id,industry_code,report_type_id "
            "FROM company_table_template WHERE template_id='legacy-company-template'"
        )).one()
        version_count = connection.execute(text(
            "SELECT COUNT(*) FROM company_table_template_version "
            "WHERE template_id='legacy-company-template' AND version_number=1"
        )).scalar_one()
        violations = connection.exec_driver_sql("PRAGMA foreign_key_check").all()
        index_names = {item["name"] for item in inspect(connection).get_indexes("company_table_template")}
        trigger_names = {
            row[0] for row in connection.exec_driver_sql(
                "SELECT name FROM sqlite_master WHERE type='trigger'"
            ).all()
        }
        connection.exec_driver_sql(
            "INSERT INTO company_table_template "
            "(template_id,scope_type,company_id,industry_code,report_type_id,created_at,created_by) "
            "VALUES ('post-rebuild-template','COMPANY',2,NULL,'PERIODIC_FINANCIAL',"
            "'2026-01-02 00:00:00','post-rebuild')"
        )
        audit_rows = connection.execute(
            text("SELECT template_id FROM template_scope_audit")
        ).scalars().all()
    assert tuple(legacy) == ("COMPANY", 1, None, "PERIODIC_FINANCIAL")
    assert version_count == 1
    assert "ix_custom_template_created_by" in index_names
    assert "trg_custom_template_audit" in trigger_names
    assert audit_rows == ["post-rebuild-template"]
    assert violations == []
    engine.dispose()


def test_shared_bank_scope_migration_rolls_back_when_custom_trigger_restore_fails(tmp_path):
    engine = create_engine(f"sqlite:///{tmp_path / 'legacy_template_scope_rollback.sqlite'}")
    assert MigrationRunner(engine).upgrade() == 26
    with engine.connect() as connection:
        connection.exec_driver_sql("PRAGMA foreign_keys=OFF")
        connection.commit()
        connection.exec_driver_sql("BEGIN IMMEDIATE")
        connection.exec_driver_sql(
            "INSERT INTO industries(industry_code,industry_name) VALUES ('BANK','Bank')"
        )
        connection.exec_driver_sql(
            "INSERT INTO companies(ticker,company_name,industry_id,codal_symbol,status,is_active) "
            "VALUES ('ROLLBACK','Rollback Bank',1,'rollback-bank','ACTIVE',1)"
        )
        connection.exec_driver_sql("DROP TABLE company_table_template")
        connection.exec_driver_sql(
            "CREATE TABLE company_table_template ("
            "template_id VARCHAR(200) NOT NULL PRIMARY KEY, "
            "company_id INTEGER NOT NULL, report_type_id VARCHAR(40) NOT NULL, "
            "created_at DATETIME NOT NULL, created_by VARCHAR(200) NOT NULL, "
            "CONSTRAINT uq_company_template_report_type UNIQUE(company_id,report_type_id), "
            "CONSTRAINT chk_template_id_nonempty CHECK(length(trim(template_id))>0), "
            "FOREIGN KEY(company_id) REFERENCES companies(company_id) ON DELETE RESTRICT, "
            "FOREIGN KEY(report_type_id) REFERENCES canonical_report_types(report_type_id) ON DELETE RESTRICT)"
        )
        connection.exec_driver_sql(
            "INSERT INTO company_table_template VALUES "
            "('rollback-template',1,'PERIODIC_FINANCIAL','2026-01-01 00:00:00','rollback-test')"
        )
        connection.exec_driver_sql(
            "CREATE TABLE template_scope_audit (template_id TEXT NOT NULL)"
        )
        connection.exec_driver_sql(
            "CREATE TRIGGER trg_custom_template_restore_failure AFTER INSERT ON company_table_template "
            "BEGIN INSERT INTO template_scope_audit(template_id) VALUES (NEW.template_id); END"
        )
        connection.commit()
        connection.exec_driver_sql("PRAGMA foreign_keys=ON")
        connection.commit()
        # Inject a deterministic failure precisely when the migration replays
        # this preserved custom trigger, after the legacy root has been replaced.
        connection.connection.driver_connection.set_authorizer(
            lambda action, arg1, _arg2, _database, _source: (
                sqlite3.SQLITE_DENY
                if action == sqlite3.SQLITE_CREATE_TRIGGER
                and arg1 == "trg_custom_template_restore_failure"
                else sqlite3.SQLITE_OK
            )
        )

    with pytest.raises(RuntimeError, match="TEMPLATE_SCOPE_CUSTOM_SCHEMA_OBJECT_RESTORE_FAILED"):
        migration_runner._apply_shared_bank_template_scope(engine)

    with engine.connect() as connection:
        columns = {row[1] for row in connection.exec_driver_sql(
            "PRAGMA table_info(company_table_template)"
        ).all()}
        rows = connection.execute(text(
            "SELECT template_id,company_id,report_type_id,created_at,created_by "
            "FROM company_table_template"
        )).all()
        trigger_names = {
            row[0] for row in connection.exec_driver_sql(
                "SELECT name FROM sqlite_master WHERE type='trigger'"
            ).all()
        }
        fk_setting = connection.exec_driver_sql("PRAGMA foreign_keys").scalar_one()
        temp_table_exists = connection.exec_driver_sql(
            "SELECT 1 FROM sqlite_master WHERE type='table' "
            "AND name='company_table_template__scope_new'"
        ).first()
        connection.connection.driver_connection.set_authorizer(None)
    assert columns == {
        "template_id", "company_id", "report_type_id", "created_at", "created_by"
    }
    assert rows == [(
        "rollback-template", 1, "PERIODIC_FINANCIAL",
        "2026-01-01 00:00:00", "rollback-test"
    )]
    assert "trg_custom_template_restore_failure" in trigger_names
    assert fk_setting == 1
    assert temp_table_exists is None
    engine.dispose()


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



def test_all_bank_companies_resolve_the_same_industry_template_version(catalog_session):
    session, company_id = catalog_session
    with session.begin_nested():
        version_id = _create_approved(session, company_id, "1")
        industry_id = session.get(Company, company_id).industry_id
        second = Company(ticker="TEST2", company_name="Second Test Bank",
                         codal_symbol="company-test-2", industry_id=industry_id)
        session.add(second)
        session.flush()
        session.add(CanonicalIdentityBinding(
            identity_kind="company", external_identity="company-test-2",
            internal_id=second.company_id, approval_ref="company-test-2-binding",
            is_active=True))
        session.add(CanonicalApproval(
            approval_ref="company-test-2-binding", approval_kind="company",
            external_identity="company-test-2",
            scope_json='{"industry_code":"BANK"}', is_active=True))
        session.flush()

        repository = TemplateCatalogRepository(session)
        first, _ = repository.resolve(
            company_external_id="company-test",
            report_type_id="PERIODIC_FINANCIAL")
        second_version, _ = repository.resolve(
            company_external_id="company-test-2",
            report_type_id="PERIODIC_FINANCIAL")

        assert first.template_version_id == version_id
        assert second_version.template_version_id == version_id
        assert first.template_id == second_version.template_id


def test_bank_resolution_never_falls_back_to_legacy_company_template(catalog_session):
    session, company_id = catalog_session
    with session.begin_nested():
        session.add(CompanyTableTemplate(
            template_id="legacy-company-only", company_id=company_id,
            report_type_id="PERIODIC_FINANCIAL", created_by="legacy-fixture",
        ))
        session.flush()
        with pytest.raises(TemplateResolutionError, match="TEMPLATE_NOT_FOUND"):
            TemplateCatalogRepository(session).resolve(
                company_external_id="company-test", report_type_id="PERIODIC_FINANCIAL",
            )


def test_bank_resolution_rejects_company_binding_with_missing_approval(catalog_session):
    session, _company_id = catalog_session
    with session.begin_nested():
        binding = session.scalar(select(CanonicalIdentityBinding).where(
            CanonicalIdentityBinding.identity_kind == "company",
            CanonicalIdentityBinding.external_identity == "company-test",
        ))
        binding.approval_ref = "missing-company-approval"
        session.flush()

        with pytest.raises(TemplateResolutionError, match="APPROVAL_MISSING"):
            TemplateCatalogRepository(session).resolve(
                company_external_id="company-test",
                report_type_id="PERIODIC_FINANCIAL",
            )


def test_non_bank_industry_cannot_create_a_shared_template(catalog_session):
    session, _company_id = catalog_session
    with session.begin_nested():
        definition = _definition("1")
        with pytest.raises(ValueError, match="TEMPLATE_SCOPE_INVALID"):
            TemplateCatalogRepository(session).create_draft(
                template_id="template-test", industry_code="INSURANCE",
                report_type_id="PERIODIC_FINANCIAL", version_label="1",
                source_workbook_sha256=definition.source_workbook_sha256,
                actor="test-operator", definition=definition,
            )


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


def test_create_draft_rejects_definition_without_table_rules(catalog_session):
    session, _company_id = catalog_session
    definition = TemplateVersion("invalid-template", "1", False, "a" * 64,
        "Annual", 1, ())
    with session.begin_nested():
        with pytest.raises(ValueError, match="TEMPLATE_DEFINITION_INVALID"):
            TemplateCatalogRepository(session).create_draft(
                template_id="invalid-template", industry_code="BANK",
                report_type_id="PERIODIC_FINANCIAL", version_label="1",
                source_workbook_sha256=definition.source_workbook_sha256,
                actor="test-operator", definition=definition,
            )
        assert session.get(CompanyTableTemplate, "invalid-template") is None


def test_approval_rejects_invalid_stored_definition(catalog_session, monkeypatch):
    session, company_id = catalog_session
    with session.begin_nested():
        definition = _definition("1")
        version = TemplateCatalogRepository(session).create_draft(
            template_id="template-test", company_id=company_id,
            report_type_id="PERIODIC_FINANCIAL", version_label="1",
            source_workbook_sha256=definition.source_workbook_sha256,
            actor="test-operator", definition=definition,
        )
        invalid = TemplateVersion("template-test", "1", False, "a" * 64,
            "Annual", 1, ())
        monkeypatch.setattr(TemplateCatalogRepository, "_load_definition",
            lambda self, row: invalid)

        with pytest.raises(ValueError, match="TEMPLATE_DEFINITION_INVALID"):
            TemplateLifecycleService(session).approve(
                version.template_version_id, actor="test-operator",
                approval_ref="unused-approval", company_external_id="company-test",
            )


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
            header_cells=(("B1", "Amount"),),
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



def test_inherited_child_columns_create_parent_slots_when_parent_owns_no_cells(catalog_session):
    session, company_id = catalog_session
    definition = TemplateVersion(
        "template-test", "1", False, "a" * 64, "Annual", 1,
        (TableRule(
            "income", "A1", "Income", "A1:C5",
            header_cells=(("B1", "Amount"), ("C1", "Other")),
            partitions=(PartitionRule(
                code="income-detail", marker_cell="A2", marker_text="Detail",
                bounds="A2:C5", header_inheritance="PARENT",
                owned_ranges=("C3:C5",),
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
        parent, child = nodes
        parent_slots = list(session.scalars(select(TemplateColumnSlot).where(
            TemplateColumnSlot.node_id == parent.node_id
        )))
        child_slots = list(session.scalars(select(TemplateColumnSlot).where(
            TemplateColumnSlot.node_id == child.node_id
        )))
        assert [slot.source_column_index for slot in parent_slots] == [3]
        assert child_slots == []

        repository = TemplateCatalogRepository(session)
        span = repository.add_extraction_span(
            node_id=child.node_id, source_column_index=3,
            start_row=3, end_row=5, span_order=1,
        )
        assert span.source_column_index == 3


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
            header_cells=(("B1", "Amount"),),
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
        with pytest.raises(TemplateResolutionError, match="TEMPLATE_SPAN_SLOT_INVALID"):
            repository.update_header_binding(child.node_id, binding_mode="OWN", source_node_id=None)
        with pytest.raises(IntegrityError):
            with session.begin_nested():
                session.execute(text(
                    "UPDATE template_header_binding SET binding_mode='OWN',source_node_id=NULL WHERE node_id=:id"),
                    {"id": child.node_id})


def test_cross_node_span_ownership_is_scoped_and_mutation_safe(catalog_session):
    session, company_id = catalog_session
    definition = _wide_definition("1")
    with session.begin_nested():
        version = TemplateCatalogRepository(session).create_draft(
            template_id="template-test", company_id=company_id,
            report_type_id="PERIODIC_FINANCIAL", version_label="1",
            source_workbook_sha256=definition.source_workbook_sha256,
            actor="test-operator", definition=definition)
        worksheet = session.scalar(select(TemplateWorksheet).where(
            TemplateWorksheet.template_version_id == version.template_version_id))
        first = session.scalar(select(TemplateLayoutNode).where(
            TemplateLayoutNode.template_version_id == version.template_version_id))
        second = _add_table_node(session, version.template_version_id, worksheet.worksheet_id,
            "second-table", 2000)
        third = _add_table_node(session, version.template_version_id, worksheet.worksheet_id,
            "third-table", 3000)
        repository = TemplateCatalogRepository(session)
        repository.add_extraction_span(node_id=first.node_id, source_column_index=2,
            start_row=2, end_row=3, span_order=1)
        repository.add_extraction_span(node_id=second.node_id, source_column_index=2,
            start_row=4, end_row=4, span_order=1)
        with pytest.raises(TemplateResolutionError, match="TEMPLATE_SPAN_OWNERSHIP_OVERLAP"):
            repository.update_extraction_span(
                session.scalar(select(TemplateExtractionSpan.span_id).where(
                    TemplateExtractionSpan.node_id == second.node_id)),
                node_id=second.node_id, source_column_index=2, start_row=3, end_row=4)
        with pytest.raises(IntegrityError):
            with session.begin_nested():
                session.execute(text(
                    "UPDATE template_extraction_span SET start_row=3 WHERE node_id=:node"),
                    {"node": second.node_id})
        with pytest.raises(IntegrityError):
            with session.begin_nested():
                session.execute(text(
                    "INSERT INTO template_extraction_span "
                    "(node_id,source_column_index,start_row,end_row,value_state_policy,span_order) "
                    "VALUES (:node,2,3,4,'BLANK_GRAY_AS_ZERO',1)"), {"node": third.node_id})
        other_sheet = TemplateWorksheet(template_version_id=version.template_version_id,
            sample_ordinal=2, sample_name="Other sheet")
        session.add(other_sheet)
        session.flush()
        other_sheet_node = _add_table_node(session, version.template_version_id,
            other_sheet.worksheet_id, "other-sheet-table", 1000)
        repository.add_extraction_span(node_id=other_sheet_node.node_id,
            source_column_index=2, start_row=2, end_row=3, span_order=1)


def test_cross_node_spans_from_different_template_versions_do_not_conflict(catalog_session):
    session, company_id = catalog_session
    definition = _wide_definition("1")
    with session.begin_nested():
        first = TemplateCatalogRepository(session).create_draft(
            template_id="template-test", company_id=company_id,
            report_type_id="PERIODIC_FINANCIAL", version_label="1",
            source_workbook_sha256=definition.source_workbook_sha256,
            actor="test-operator", definition=definition)
        first_node = session.scalar(select(TemplateLayoutNode).where(
            TemplateLayoutNode.template_version_id == first.template_version_id))
        TemplateCatalogRepository(session).add_extraction_span(node_id=first_node.node_id,
            source_column_index=2, start_row=2, end_row=3, span_order=1)
        first_id = first.template_version_id
        reference = "approval-v1-cross-node"
        identity = f"template-test:1:{definition.template_sha256}"
        scope = {"industry_code": "BANK", "report_type_id": "PERIODIC_FINANCIAL",
            "template_id": "template-test", "template_version": "1",
            "template_sha256": definition.template_sha256.lower()}
        session.add(CanonicalApproval(approval_ref=reference, approval_kind="template",
            external_identity=identity, scope_json=json.dumps(scope, sort_keys=True, separators=(",", ":")),
            is_active=True))
        session.flush()
        TemplateLifecycleService(session).approve(first_id, actor="test-operator",
            approval_ref=reference, industry_code="BANK")
        second = TemplateCatalogRepository(session).create_draft(
            template_id="template-test", company_id=company_id,
            report_type_id="PERIODIC_FINANCIAL", version_label="2",
            source_workbook_sha256=definition.source_workbook_sha256,
            actor="test-operator", definition=_wide_definition("2"), supersedes_version_id=first_id)
        second_node = session.scalar(select(TemplateLayoutNode).where(
            TemplateLayoutNode.template_version_id == second.template_version_id))
        TemplateCatalogRepository(session).add_extraction_span(node_id=second_node.node_id,
            source_column_index=2, start_row=2, end_row=3, span_order=1)


def test_body_slot_and_binding_mutations_preserve_existing_spans(catalog_session):
    session, company_id = catalog_session
    definition = _wide_definition("1")
    with session.begin_nested():
        version = TemplateCatalogRepository(session).create_draft(
            template_id="template-test", company_id=company_id,
            report_type_id="PERIODIC_FINANCIAL", version_label="1",
            source_workbook_sha256=definition.source_workbook_sha256,
            actor="test-operator", definition=definition)
        node = session.scalar(select(TemplateLayoutNode).where(
            TemplateLayoutNode.template_version_id == version.template_version_id))
        repository = TemplateCatalogRepository(session)
        span = repository.add_extraction_span(node_id=node.node_id, source_column_index=2,
            start_row=2, end_row=3, span_order=1)
        body = session.scalar(select(TemplateNodeRange).where(
            TemplateNodeRange.node_id == node.node_id, TemplateNodeRange.range_role == "BODY"))
        with pytest.raises(TemplateResolutionError, match="TEMPLATE_SPAN_BODY_INVALID"):
            repository.update_body_range(body.range_id, range_role="BODY", min_row=3,
                max_row=4, min_column=2, max_column=2)
        with pytest.raises(IntegrityError):
            with session.begin_nested():
                session.execute(text(
                    "UPDATE template_node_range SET min_row=3 WHERE range_id=:id"), {"id": body.range_id})
        with pytest.raises(IntegrityError):
            with session.begin_nested():
                session.execute(text("DELETE FROM template_node_range WHERE range_id=:id"), {"id": body.range_id})
        repository.update_body_range(body.range_id, range_role="BODY", min_row=1,
            max_row=4, min_column=1, max_column=3)
        extra_body = TemplateNodeRange(node_id=node.node_id, range_role="BODY", range_order=2,
            min_row=2, max_row=3, min_column=2, max_column=2, source_a1_range="B2:B3")
        session.add(extra_body)
        session.flush()
        repository.delete_body_range(body.range_id)
        slot = session.scalar(select(TemplateColumnSlot).where(
            TemplateColumnSlot.node_id == node.node_id, TemplateColumnSlot.source_column_index == 2))
        with pytest.raises(TemplateResolutionError, match="TEMPLATE_SPAN_SLOT_INVALID"):
            repository.delete_column_slot(slot.column_slot_id)
        with pytest.raises(TemplateResolutionError, match="TEMPLATE_SPAN_SLOT_INVALID"):
            repository.update_column_slot_source(slot.column_slot_id, 3)
        with pytest.raises(IntegrityError):
            with session.begin_nested():
                session.execute(text("DELETE FROM template_column_slot WHERE column_slot_id=:id"),
                    {"id": slot.column_slot_id})
        with pytest.raises(IntegrityError):
            with session.begin_nested():
                session.execute(text(
                    "UPDATE template_column_slot SET source_column_index=3 WHERE column_slot_id=:id"),
                    {"id": slot.column_slot_id})
        session.execute(text(
            "UPDATE template_column_slot SET column_role='CONTEXT' WHERE column_slot_id=:id"),
            {"id": slot.column_slot_id})
        unused = TemplateColumnSlot(node_id=node.node_id, slot_code="UNUSED", ordinal=2,
            source_column_index=3, column_role="CONTEXT")
        session.add(unused)
        session.flush()
        repository.update_column_slot_source(unused.column_slot_id, 1)
        repository.delete_column_slot(unused.column_slot_id)
        binding = session.get(TemplateHeaderBinding, node.node_id)
        with pytest.raises(TemplateResolutionError, match="TEMPLATE_SPAN_SLOT_INVALID"):
            repository.update_header_binding(node.node_id, binding_mode="INHERIT", source_node_id=node.node_id)
        with pytest.raises(TemplateResolutionError, match="TEMPLATE_SPAN_SLOT_INVALID"):
            repository.delete_header_binding(node.node_id)
        with pytest.raises(IntegrityError):
            with session.begin_nested():
                session.execute(text(
                    "UPDATE template_header_binding SET binding_mode='INHERIT',source_node_id=node_id WHERE node_id=:id"),
                    {"id": node.node_id})
        with pytest.raises(IntegrityError):
            with session.begin_nested():
                session.execute(text("DELETE FROM template_header_binding WHERE node_id=:id"),
                    {"id": node.node_id})
        assert session.get(TemplateExtractionSpan, span.span_id) is not None


def test_historical_v9_lineage_enforces_span_mutation_guards(historical_catalog_session):
    session, company_id = historical_catalog_session
    definition = TemplateVersion("template-test", "1", False, "a" * 64, "Annual", 1,
        (TableRule("income", "A1", "Income", "A1:B4",
            header_cells=(("B1", "Amount"),), owned_ranges=("B2:B3",),
            partitions=(PartitionRule("detail", "A2", "Detail", "A2:B4",
                header_inheritance="PARENT", owned_ranges=("B4:B4",)),)),))
    with session.begin_nested():
        version = TemplateCatalogRepository(session).create_draft(
            template_id="template-test", company_id=company_id,
            report_type_id="PERIODIC_FINANCIAL", version_label="1",
            source_workbook_sha256=definition.source_workbook_sha256,
            actor="test-operator", definition=definition)
        nodes = list(session.scalars(select(TemplateLayoutNode).where(
            TemplateLayoutNode.template_version_id == version.template_version_id
        ).order_by(TemplateLayoutNode.order_index)))
        parent, child = nodes
        repository = TemplateCatalogRepository(session)
        repository.add_extraction_span(node_id=parent.node_id, source_column_index=2,
            start_row=2, end_row=3, span_order=1)
        child_span = repository.add_extraction_span(node_id=child.node_id,
            source_column_index=2, start_row=4, end_row=4, span_order=1)
        # The attempted row is outside the child's BODY, so containment rejects it
        # before the cross-node ownership check; overlap is covered in the dedicated test.
        with pytest.raises(TemplateResolutionError, match="TEMPLATE_SPAN_BODY_INVALID"):
            repository.add_extraction_span(node_id=child.node_id, source_column_index=2,
                start_row=3, end_row=3, span_order=2)
        with pytest.raises(IntegrityError):
            with session.begin_nested():
                session.execute(text("UPDATE template_layout_node SET min_row=3 WHERE node_id=:id"),
                    {"id": parent.node_id})
        parent_body = session.scalar(select(TemplateNodeRange).where(
            TemplateNodeRange.node_id == parent.node_id, TemplateNodeRange.range_role == "BODY"))
        session.execute(text("UPDATE template_node_range SET min_row=1 WHERE range_id=:id"),
            {"id": parent_body.range_id})
        child_body = session.scalar(select(TemplateNodeRange).where(
            TemplateNodeRange.node_id == child.node_id, TemplateNodeRange.range_role == "BODY"))
        with pytest.raises(IntegrityError):
            with session.begin_nested():
                session.execute(text("UPDATE template_node_range SET max_row=3 WHERE range_id=:id"),
                    {"id": child_body.range_id})
        parent_slot = session.scalar(select(TemplateColumnSlot).where(
            TemplateColumnSlot.node_id == parent.node_id,
            TemplateColumnSlot.source_column_index == 2))
        with pytest.raises(TemplateResolutionError, match="TEMPLATE_SPAN_SLOT_INVALID"):
            repository.delete_column_slot(parent_slot.column_slot_id)
        with pytest.raises(IntegrityError):
            with session.begin_nested():
                session.execute(text("DELETE FROM template_column_slot WHERE column_slot_id=:id"),
                    {"id": parent_slot.column_slot_id})
        with pytest.raises(IntegrityError):
            with session.begin_nested():
                session.execute(text(
                    "UPDATE template_column_slot SET source_column_index=3 WHERE column_slot_id=:id"),
                    {"id": parent_slot.column_slot_id})
        session.execute(text("UPDATE template_column_slot SET column_role='CONTEXT' WHERE column_slot_id=:id"),
            {"id": parent_slot.column_slot_id})
        assert session.get(TemplateExtractionSpan, child_span.span_id) is not None


def test_candidate_registers_exact_60_extraction_spans_on_draft(catalog_session):
    session, _company_id = catalog_session
    candidate_path = (Path(__file__).resolve().parents[2] / "database" / "reports"
                      / "parsian_bank_periodic_template_definition_candidate.json")
    candidate = json.loads(candidate_path.read_text(encoding="utf-8-sig"))
    matcher = candidate["matcher_definition"]
    assert len(candidate["extraction_spans"]) == candidate["evidence_summary"]["extraction_span_count"] == 60
    assert sum(item["end_row"] - item["start_row"] + 1
               for item in candidate["extraction_spans"]) == candidate["evidence_summary"]["owned_cell_count"] == 459
    definition = TemplateVersion(
        template_id=matcher["template_id"], version=matcher["version"],
        approved=False, source_workbook_sha256=matcher["source_workbook_sha256"],
        worksheet_name=matcher["worksheet_name"],
        worksheet_ordinal=matcher["worksheet_ordinal"],
        tables=tuple(TableRule(
            code=table["code"], title_cell=table["title_cell"],
            title_text=table["title_text"], bounds=table["bounds"],
            title_search_range=table.get("title_search_range"),
            header_cells=tuple(tuple(cell) for cell in table["header_cells"]),
            partitions=tuple(PartitionRule(
                code=part["code"], marker_cell=part["marker_cell"],
                marker_text=part["marker_text"], bounds=part["bounds"],
                header_inheritance=part["header_inheritance"],
                owned_ranges=tuple(part["owned_ranges"]),
                excluded_ranges=tuple(part["excluded_ranges"]),
            ) for part in table["partitions"]),
            owned_ranges=tuple(table["owned_ranges"]),
            excluded_ranges=tuple(table["excluded_ranges"]),
            merged_range_fingerprint=table.get("merged_range_fingerprint"),
        ) for table in matcher["tables"]),
    )

    with session.begin_nested():
        repository = TemplateCatalogRepository(session)
        draft = repository.create_draft(
            template_id=matcher["template_id"], industry_code="BANK",
            report_type_id="PERIODIC_FINANCIAL", version_label=matcher["version"],
            source_workbook_sha256=matcher["source_workbook_sha256"],
            actor="test-operator", definition=definition,
        )
        with pytest.raises(TemplateResolutionError, match="TEMPLATE_SPAN_OWNERSHIP_INCOMPLETE"):
            repository.add_extraction_spans_for_version(
                template_version_id=draft.template_version_id,
                definitions=tuple(candidate["extraction_spans"][:-1]), expected_count=59,
            )
        assert session.scalar(select(TemplateExtractionSpan.span_id).join(
            TemplateLayoutNode, TemplateLayoutNode.node_id == TemplateExtractionSpan.node_id
        ).where(TemplateLayoutNode.template_version_id == draft.template_version_id)) is None

        registered = repository.add_extraction_spans_for_version(
            template_version_id=draft.template_version_id,
            definitions=tuple(candidate["extraction_spans"]), expected_count=60,
        )
        assert len(registered) == 60
        persisted = list(session.scalars(select(TemplateExtractionSpan).join(
            TemplateLayoutNode, TemplateLayoutNode.node_id == TemplateExtractionSpan.node_id
        ).where(TemplateLayoutNode.template_version_id == draft.template_version_id)))
        assert len(persisted) == 60
        node_codes = {node.node_id: node.node_code for node in session.scalars(
            select(TemplateLayoutNode).where(
                TemplateLayoutNode.template_version_id == draft.template_version_id
            )
        )}
        actual = {
            (node_codes[row.node_id], row.source_column_index, row.start_row,
             row.end_row, row.span_order, row.value_state_policy)
            for row in persisted
        }
        expected = {
            (item["node_code"], item["source_column_index"], item["start_row"],
             item["end_row"], item["span_order"], item["value_state_policy"])
            for item in candidate["extraction_spans"]
        }
        assert actual == expected
        assert draft.status == "DRAFT"
        assert draft.approval_ref is None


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

def test_historical_v9_direct_sql_cross_node_span_guards_are_behavioral(historical_catalog_session):
    session, company_id = historical_catalog_session
    definition = _wide_definition("1")
    with session.begin_nested():
        version = TemplateCatalogRepository(session).create_draft(
            template_id="template-test", company_id=company_id,
            report_type_id="PERIODIC_FINANCIAL", version_label="1",
            source_workbook_sha256=definition.source_workbook_sha256,
            actor="test-operator", definition=definition)
        worksheet = session.scalar(select(TemplateWorksheet).where(
            TemplateWorksheet.template_version_id == version.template_version_id))
        first = session.scalar(select(TemplateLayoutNode).where(
            TemplateLayoutNode.template_version_id == version.template_version_id))
        second = _add_table_node(session, version.template_version_id, worksheet.worksheet_id,
            "historical-second-table", 2000)
        third = _add_table_node(session, version.template_version_id, worksheet.worksheet_id,
            "historical-third-table", 3000)
        repository = TemplateCatalogRepository(session)

        repository.add_extraction_span(node_id=first.node_id, source_column_index=2,
            start_row=2, end_row=3, span_order=1)
        adjacent = repository.add_extraction_span(node_id=second.node_id,
            source_column_index=2, start_row=4, end_row=4, span_order=1)

        before_count = session.execute(text(
            "SELECT COUNT(*) FROM template_extraction_span WHERE node_id IN (:first,:second,:third)"),
            {"first": first.node_id, "second": second.node_id, "third": third.node_id},
        ).scalar_one()
        assert before_count == 2

        with pytest.raises(IntegrityError):
            with session.begin_nested():
                session.execute(text(
                    "INSERT INTO template_extraction_span "
                    "(node_id,source_column_index,start_row,end_row,value_state_policy,span_order) "
                    "VALUES (:node,2,3,4,'BLANK_GRAY_AS_ZERO',1)"),
                    {"node": third.node_id})

        assert session.scalar(select(TemplateExtractionSpan.span_id).where(
            TemplateExtractionSpan.node_id == third.node_id)) is None
        assert session.scalar(select(TemplateExtractionSpan.span_id).where(
            TemplateExtractionSpan.node_id == second.node_id)) == adjacent.span_id

        with pytest.raises(IntegrityError):
            with session.begin_nested():
                session.execute(text(
                    "UPDATE template_extraction_span SET start_row=3,end_row=4 "
                    "WHERE span_id=:span"), {"span": adjacent.span_id})

        unchanged = session.get(TemplateExtractionSpan, adjacent.span_id)
        assert (unchanged.start_row, unchanged.end_row) == (4, 4)

        # A self-update and an adjacent interval remain valid.
        session.execute(text(
            "UPDATE template_extraction_span SET start_row=4,end_row=4 "
            "WHERE span_id=:span"), {"span": adjacent.span_id})
        other_sheet = TemplateWorksheet(template_version_id=version.template_version_id,
            sample_ordinal=2, sample_name="Historical independent sheet")
        session.add(other_sheet)
        session.flush()
        independent_node = _add_table_node(session, version.template_version_id,
            other_sheet.worksheet_id, "historical-independent-sheet-table", 1000)
        repository.add_extraction_span(node_id=independent_node.node_id,
            source_column_index=2, start_row=2, end_row=3, span_order=1)

        # These helper nodes were added after the definition hash was
        # calculated, so this fixture tests draft-time guards only. Approval
        # uses a separate fixture containing the complete persisted layout.


def test_historical_v9_approved_definition_round_trip_preserves_partition_binding(
    historical_catalog_session,
):
    session, company_id = historical_catalog_session
    definition = TemplateVersion("template-test", "1", False, "a" * 64, "Annual", 1,
        (TableRule("income", "A1", "Income", "A1:B4",
            header_cells=(("B1", "Amount"),), owned_ranges=("B2:B3",),
            partitions=(PartitionRule("detail", "A2", "Detail", "A2:B4",
                header_inheritance="PARENT", owned_ranges=("B4:B4",)),)),))
    with session.begin_nested():
        repository = TemplateCatalogRepository(session)
        version = repository.create_draft(template_id="template-test", company_id=company_id,
            report_type_id="PERIODIC_FINANCIAL", version_label="1",
            source_workbook_sha256=definition.source_workbook_sha256,
            actor="test-operator", definition=definition)
        nodes = list(session.scalars(select(TemplateLayoutNode).where(
            TemplateLayoutNode.template_version_id == version.template_version_id
        ).order_by(TemplateLayoutNode.order_index)))
        repository.add_extraction_span(node_id=nodes[0].node_id, source_column_index=2,
            start_row=2, end_row=3, span_order=1)
        repository.add_extraction_span(node_id=nodes[1].node_id, source_column_index=2,
            start_row=4, end_row=4, span_order=1)
        approval_ref = "approval-historical-round-trip-v1"
        identity = f"template-test:1:{definition.template_sha256}"
        scope = {"industry_code": "BANK", "report_type_id": "PERIODIC_FINANCIAL",
            "template_id": "template-test", "template_version": "1",
            "template_sha256": definition.template_sha256.lower()}
        session.add(CanonicalApproval(approval_ref=approval_ref, approval_kind="template",
            external_identity=identity,
            scope_json=json.dumps(scope, sort_keys=True, separators=(",", ":")), is_active=True))
        session.flush()
        TemplateLifecycleService(session).approve(version.template_version_id,
            actor="test-operator", approval_ref=approval_ref,
            company_external_id="company-test-historical")

        reconstructed = repository._load_definition(version)
        assert reconstructed.template_sha256 == definition.template_sha256
        assert reconstructed.tables[0].partitions[0].header_inheritance == "PARENT"
        assert reconstructed.tables[0].partitions[0].owned_ranges == ("B4:B4",)

        # Identical coordinates remain independent across template versions.
        next_definition = _wide_definition("2")
        next_version = repository.create_draft(template_id="template-test", company_id=company_id,
            report_type_id="PERIODIC_FINANCIAL", version_label="2",
            source_workbook_sha256=next_definition.source_workbook_sha256,
            actor="test-operator", definition=next_definition,
            supersedes_version_id=version.template_version_id)
        next_node = session.scalar(select(TemplateLayoutNode).where(
            TemplateLayoutNode.template_version_id == next_version.template_version_id))
        repository.add_extraction_span(node_id=next_node.node_id, source_column_index=2,
            start_row=2, end_row=3, span_order=1)


def test_historical_v9_combined_slot_identity_mutation_is_rejected_with_inherited_span(
    historical_catalog_session,
):
    session, company_id = historical_catalog_session
    definition = TemplateVersion("template-test", "1", False, "a" * 64, "Annual", 1,
        (TableRule("income", "A1", "Income", "A1:B4",
            header_cells=(("B1", "Amount"),), owned_ranges=("B2:B3",),
            partitions=(PartitionRule("detail", "A2", "Detail", "A2:B4",
                header_inheritance="PARENT", owned_ranges=("B4:B4",)),)),))
    with session.begin_nested():
        version = TemplateCatalogRepository(session).create_draft(
            template_id="template-test", company_id=company_id,
            report_type_id="PERIODIC_FINANCIAL", version_label="1",
            source_workbook_sha256=definition.source_workbook_sha256,
            actor="test-operator", definition=definition)
        nodes = list(session.scalars(select(TemplateLayoutNode).where(
            TemplateLayoutNode.template_version_id == version.template_version_id
        ).order_by(TemplateLayoutNode.order_index)))
        parent, child = nodes
        repository = TemplateCatalogRepository(session)
        repository.add_extraction_span(node_id=parent.node_id, source_column_index=2,
            start_row=2, end_row=3, span_order=1)
        inherited_span = repository.add_extraction_span(node_id=child.node_id,
            source_column_index=2, start_row=4, end_row=4, span_order=1)

        original = session.scalar(select(TemplateColumnSlot).where(
            TemplateColumnSlot.node_id == parent.node_id,
            TemplateColumnSlot.source_column_index == 2))
        worksheet = session.get(TemplateWorksheet, parent.worksheet_id)
        target = _add_table_node(session, version.template_version_id,
            worksheet.worksheet_id, "slot-mutation-target", 3000)

        # A combined identity change must not bypass the guard protecting
        # spans that depend on this slot directly or through inheritance.
        with pytest.raises(IntegrityError):
            with session.begin_nested():
                session.execute(text(
                    "UPDATE template_column_slot SET node_id=:target,source_column_index=3,"
                    "slot_code='MOVED_SLOT',ordinal=2 WHERE column_slot_id=:slot"),
                    {"target": target.node_id, "slot": original.column_slot_id})

        session.refresh(original)
        assert (original.node_id, original.source_column_index) == (parent.node_id, 2)
        binding = session.get(TemplateHeaderBinding, child.node_id)
        assert (binding.binding_mode, binding.source_node_id) == ("INHERIT", parent.node_id)
        assert session.get(TemplateExtractionSpan, inherited_span.span_id) is not None

def test_table_merged_range_fingerprint_round_trips_via_existing_structural_fingerprint(catalog_session):
    session, _company_id = catalog_session
    base = _definition("1")
    original = base.tables[0]
    fingerprint = "b" * 64
    rule = TableRule(
        code=original.code,
        title_cell=original.title_cell,
        title_text=original.title_text,
        bounds=original.bounds,
        title_search_range=original.title_search_range,
        header_cells=original.header_cells,
        partitions=original.partitions,
        owned_ranges=original.owned_ranges,
        excluded_ranges=original.excluded_ranges,
        merged_range_fingerprint=fingerprint,
    )
    definition = TemplateVersion(
        template_id=base.template_id,
        version=base.version,
        approved=base.approved,
        source_workbook_sha256=base.source_workbook_sha256,
        worksheet_name=base.worksheet_name,
        worksheet_ordinal=base.worksheet_ordinal,
        tables=(rule,),
    )

    with session.begin_nested():
        repository = TemplateCatalogRepository(session)
        version = repository.create_draft(
            template_id="template-test",
            industry_code="BANK",
            report_type_id="PERIODIC_FINANCIAL",
            version_label="1",
            source_workbook_sha256=definition.source_workbook_sha256,
            actor="test-operator",
            definition=definition,
        )
        node = session.scalar(select(TemplateLayoutNode).where(
            TemplateLayoutNode.template_version_id == version.template_version_id,
            TemplateLayoutNode.node_code == "income",
        ))

        assert node is not None
        assert node.structural_fingerprint == fingerprint
        loaded = repository._load_definition(version)
        assert loaded.tables[0].merged_range_fingerprint == fingerprint
        assert loaded.template_sha256 == definition.template_sha256

def test_clean_lineage_runs_scope_rebuild_with_data_and_custom_schema_objects(tmp_path, monkeypatch):
    """Exercise clean v16->v19 as one forward path across the v17 root rebuild."""
    engine = create_engine(f"sqlite:///{tmp_path / 'clean_scope_lineage.sqlite'}")
    migrations = tuple(migration_runner._migration_list())
    monkeypatch.setattr(migration_runner, "_migration_list", lambda: migrations[:16])
    assert MigrationRunner(engine).upgrade() == 16

    with Session(engine) as session:
        with session.begin():
            industry = Industry(industry_code="BANK", industry_name="Bank")
            session.add(industry)
            session.flush()
            company = Company(
                ticker="CLEAN-LINEAGE", company_name="Clean Lineage Bank",
                codal_symbol="clean-lineage-bank", industry_id=industry.industry_id,
            )
            session.add(company)
            session.flush()
            company_id = company.company_id
            second_company = Company(
                ticker="CLEAN-LINEAGE-2", company_name="Second Clean Lineage Bank",
                codal_symbol="clean-lineage-bank-2", industry_id=industry.industry_id,
            )
            session.add(second_company)
            session.flush()
            second_company_id = second_company.company_id

    with engine.begin() as connection:
        connection.execute(text(
            "INSERT INTO company_table_template "
            "(template_id,company_id,report_type_id,created_at,created_by) "
            "VALUES ('clean-lineage-template',:company_id,'PERIODIC_FINANCIAL',"
            "'2026-01-01 00:00:00','before-v17')"
        ), {"company_id": company_id})
        connection.execute(text(
            "INSERT INTO company_table_template_version "
            "(template_id,version_number,version_label,status,source_workbook_sha256,"
            "template_sha256,template_schema_version,created_at,created_by) "
            "VALUES ('clean-lineage-template',1,'1','DRAFT',:source,:template,1,"
            "'2026-01-01 00:00:00','lineage-test')"
        ), {"source": "a" * 64, "template": "b" * 64})
        connection.exec_driver_sql(
            "CREATE INDEX ix_clean_lineage_template_created_by "
            "ON company_table_template(created_by)"
        )
        connection.exec_driver_sql(
            "CREATE TABLE clean_lineage_template_audit (template_id TEXT NOT NULL)"
        )
        connection.exec_driver_sql(
            "CREATE TRIGGER trg_clean_lineage_template_audit "
            "AFTER INSERT ON company_table_template "
            "BEGIN INSERT INTO clean_lineage_template_audit(template_id) "
            "VALUES (NEW.template_id); END"
        )

    monkeypatch.setattr(migration_runner, "_migration_list", lambda: migrations)
    runner = MigrationRunner(engine)
    assert runner.upgrade() == 26
    assert runner.upgrade() == 26

    with engine.begin() as connection:
        connection.execute(text(
            "INSERT INTO company_table_template "
            "(template_id,scope_type,company_id,industry_code,report_type_id,created_at,created_by) "
            "VALUES ('clean-lineage-template-2','COMPANY',:company_id,NULL,'PERIODIC_FINANCIAL',"
            "'2026-01-02 00:00:00','after-v17')"
        ), {"company_id": second_company_id})
        root = connection.execute(text(
            "SELECT scope_type,company_id,industry_code,report_type_id,created_by "
            "FROM company_table_template WHERE template_id='clean-lineage-template'"
        )).one()
        version_count = connection.execute(text(
            "SELECT COUNT(*) FROM company_table_template_version "
            "WHERE template_id='clean-lineage-template' AND version_number=1"
        )).scalar_one()
        audit = connection.execute(text(
            "SELECT template_id FROM clean_lineage_template_audit"
        )).scalars().all()
        index_names = {
            item["name"] for item in inspect(connection).get_indexes("company_table_template")
        }
        ledger = connection.execute(text(
            "SELECT version,name FROM schema_migrations ORDER BY version"
        )).all()
        fk_violations = connection.exec_driver_sql("PRAGMA foreign_key_check").all()
        tables = set(inspect(connection).get_table_names())

    assert tuple(root) == (
        "COMPANY", company_id, None, "PERIODIC_FINANCIAL", "before-v17"
    )
    assert version_count == 1
    assert audit == ["clean-lineage-template-2"]
    assert "ix_clean_lineage_template_created_by" in index_names
    assert ledger == [(m.version, m.name) for m in migrations]
    assert not ({"forecast_versions", "forecast_input_refs"} & tables)
    assert fk_violations == []
    engine.dispose()

