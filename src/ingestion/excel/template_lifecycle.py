"""Explicit, caller-transaction-owned template lifecycle operations."""
from datetime import datetime, timezone

from sqlalchemy import select
from sqlalchemy.orm import Session

from src.core.service_operation_logging import service_operation

from src.ingestion.approval_catalog import ApprovalResolutionError, resolve_approval
from src.ingestion.excel.deterministic_matcher import template_definition_diagnostics
from src.ingestion.excel.template_repository import TemplateCatalogRepository
from src.models.template_catalog import CompanyTableTemplateVersion


class TemplateLifecycleService:
    def __init__(self, session: Session):
        self.session = session
        self.repository = TemplateCatalogRepository(session)

    @service_operation("template.approve_version")
    def approve(self, template_version_id: int, *, actor: str, approval_ref: str,
                company_external_id: str | None = None,
                industry_code: str | None = None) -> None:
        row = self.session.get(CompanyTableTemplateVersion, template_version_id)
        if row is None or row.status != "DRAFT" or not actor.strip():
            raise ValueError("TEMPLATE_APPROVAL_STATE_INVALID")
        from src.models.template_catalog import CompanyTableTemplate
        from src.models.canonical import CanonicalIdentityBinding
        from src.models.entity import Company, Industry
        scope_template = self.session.get(CompanyTableTemplate, row.template_id)
        if scope_template is None:
            raise ValueError("TEMPLATE_SCOPE_INVALID")
        if template_definition_diagnostics(self.repository._load_definition(row)):
            raise ValueError("TEMPLATE_DEFINITION_INVALID")

        if scope_template.scope_type == "INDUSTRY":
            resolved_industry = scope_template.industry_code
            if industry_code is not None and industry_code != resolved_industry:
                raise ValueError("TEMPLATE_SCOPE_MISMATCH")
            if company_external_id is not None:
                binding = self.session.scalar(select(CanonicalIdentityBinding).where(
                    CanonicalIdentityBinding.identity_kind == "company",
                    CanonicalIdentityBinding.external_identity == company_external_id,
                    CanonicalIdentityBinding.is_active.is_(True)))
                company = self.session.get(Company, binding.internal_id) if binding else None
                industry = self.session.get(Industry, company.industry_id) if company else None
                if industry is None or industry.industry_code != resolved_industry:
                    raise ValueError("TEMPLATE_COMPANY_BINDING_MISSING")
            if resolved_industry != "BANK":
                raise ValueError("TEMPLATE_SCOPE_INVALID")
            industry_row = self.session.scalar(select(Industry).where(
                Industry.industry_code == resolved_industry))
            if industry_row is None:
                raise ValueError("TEMPLATE_INDUSTRY_BINDING_MISSING")
            industry_binding = self.session.scalar(select(CanonicalIdentityBinding).where(
                CanonicalIdentityBinding.identity_kind == "industry",
                CanonicalIdentityBinding.external_identity == resolved_industry,
                CanonicalIdentityBinding.internal_id == industry_row.industry_id,
                CanonicalIdentityBinding.is_active.is_(True)))
            if industry_binding is None:
                raise ValueError("TEMPLATE_INDUSTRY_BINDING_MISSING")
            try:
                resolve_approval(self.session, approval_kind="industry",
                    external_identity=resolved_industry,
                    approval_ref=industry_binding.approval_ref, expected_scope={})
            except ApprovalResolutionError as exc:
                raise ValueError(exc.code) from exc
            scope = {"industry_code": resolved_industry,
                     "report_type_id": scope_template.report_type_id,
                     "template_id": row.template_id, "template_version": row.version_label,
                     "template_sha256": row.template_sha256.lower()}
        elif scope_template.scope_type == "COMPANY":
            binding = self.session.scalar(select(CanonicalIdentityBinding).where(
                CanonicalIdentityBinding.identity_kind == "company",
                CanonicalIdentityBinding.internal_id == scope_template.company_id,
                CanonicalIdentityBinding.external_identity == company_external_id,
                CanonicalIdentityBinding.is_active.is_(True))) if company_external_id else None
            if binding is None or industry_code is not None:
                raise ValueError("TEMPLATE_COMPANY_BINDING_MISSING")
            scope = {"company_id": company_external_id,
                     "report_type_id": scope_template.report_type_id,
                     "template_id": row.template_id, "template_version": row.version_label,
                     "template_sha256": row.template_sha256.lower()}
        else:
            raise ValueError("TEMPLATE_SCOPE_INVALID")

        identity = f"{row.template_id}:{row.version_label}:{row.template_sha256}"
        try:
            resolve_approval(self.session, approval_kind="template", external_identity=identity,
                             approval_ref=approval_ref, expected_scope=scope)
        except ApprovalResolutionError as exc:
            raise ValueError(exc.code) from exc
        now = datetime.now(timezone.utc).replace(tzinfo=None)
        active = list(self.session.scalars(select(CompanyTableTemplateVersion).where(
            CompanyTableTemplateVersion.template_id == row.template_id,
            CompanyTableTemplateVersion.status == "APPROVED")))
        for previous in active:
            previous.status, previous.retired_at, previous.retired_by = "RETIRED", now, actor
        self.session.flush()
        row.status, row.approved_at, row.approved_by, row.approval_ref = "APPROVED", now, actor, approval_ref
        self.session.flush()

    @service_operation("template.retire_version")
    def retire(self, template_version_id: int, *, actor: str) -> None:
        row = self.session.get(CompanyTableTemplateVersion, template_version_id)
        if row is None or row.status == "RETIRED" or not actor.strip():
            raise ValueError("TEMPLATE_RETIRE_STATE_INVALID")
        row.status, row.retired_at, row.retired_by = "RETIRED", datetime.now(timezone.utc).replace(tzinfo=None), actor
        self.session.flush()
