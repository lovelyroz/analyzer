"""Explicit, caller-transaction-owned template lifecycle operations."""
from datetime import datetime, timezone

from sqlalchemy import select
from sqlalchemy.orm import Session

from src.ingestion.approval_catalog import ApprovalResolutionError, resolve_approval
from src.ingestion.excel.template_repository import TemplateCatalogRepository
from src.models.template_catalog import CompanyTableTemplateVersion


class TemplateLifecycleService:
    def __init__(self, session: Session):
        self.session = session
        self.repository = TemplateCatalogRepository(session)

    def approve(self, template_version_id: int, *, actor: str, approval_ref: str,
                company_external_id: str) -> None:
        row = self.session.get(CompanyTableTemplateVersion, template_version_id)
        if row is None or row.status != "DRAFT" or not actor.strip():
            raise ValueError("TEMPLATE_APPROVAL_STATE_INVALID")
        template = row.template_id
        from src.models.template_catalog import CompanyTableTemplate
        scope_template = self.session.get(CompanyTableTemplate, template)
        from src.models.canonical import CanonicalIdentityBinding
        binding = self.session.scalar(select(CanonicalIdentityBinding).where(
            CanonicalIdentityBinding.identity_kind == "company",
            CanonicalIdentityBinding.internal_id == scope_template.company_id,
            CanonicalIdentityBinding.external_identity == company_external_id,
            CanonicalIdentityBinding.is_active.is_(True))) if scope_template else None
        if binding is None:
            raise ValueError("TEMPLATE_COMPANY_BINDING_MISSING")
        identity = f"{row.template_id}:{row.version_label}:{row.template_sha256}"
        scope = {"company_id": company_external_id, "report_type_id": scope_template.report_type_id,
                 "template_id": row.template_id, "template_version": row.version_label,
                 "template_sha256": row.template_sha256.lower()}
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

    def retire(self, template_version_id: int, *, actor: str) -> None:
        row = self.session.get(CompanyTableTemplateVersion, template_version_id)
        if row is None or row.status == "RETIRED" or not actor.strip():
            raise ValueError("TEMPLATE_RETIRE_STATE_INVALID")
        row.status, row.retired_at, row.retired_by = "RETIRED", datetime.now(timezone.utc).replace(tzinfo=None), actor
        self.session.flush()
