"""Pure company/report template catalog resolution regression coverage."""
from dataclasses import replace

import pytest

from src.ingestion.excel.deterministic_matcher import TemplateVersion
from src.ingestion.excel.template_catalog import (
    TemplateCatalogVersion,
    TemplateLifecycle,
    TemplateResolutionError,
    resolve_active_template,
)


def _template(version: str, *, approved: bool = True) -> TemplateVersion:
    return TemplateVersion(
        template_id="bank-periodic",
        version=version,
        approved=approved,
        source_workbook_sha256="a" * 64,
        worksheet_name="Annual",
        worksheet_ordinal=1,
        tables=(),
    )


def _entry(
    version: str,
    *,
    state: TemplateLifecycle = TemplateLifecycle.APPROVED,
    supersedes: str | None = None,
    approved: bool | None = None,
    scope_company: str = "company-1",
    scope_report: str = "PERIODIC_FINANCIAL",
) -> TemplateCatalogVersion:
    matcher_approved = state is TemplateLifecycle.APPROVED if approved is None else approved
    return TemplateCatalogVersion(
        company_id=scope_company,
        report_type_id=scope_report,
        template=_template(version, approved=matcher_approved),
        state=state,
        approval_ref=f"approval-{version}" if state is TemplateLifecycle.APPROVED else None,
        supersedes_version=supersedes,
    )


def _resolve(entries):
    return resolve_active_template(
        entries, company_id="company-1", report_type_id="PERIODIC_FINANCIAL"
    )


def test_resolves_only_the_approved_version_in_exact_company_report_scope():
    draft = _entry("4", state=TemplateLifecycle.DRAFT, supersedes="3")
    prior = _entry("1", state=TemplateLifecycle.RETIRED)
    active = _entry("3", supersedes="1")

    assert _resolve((draft, prior, active)) is active
    assert _resolve((prior, active, _entry("other", scope_company="company-2"))) is active


@pytest.mark.parametrize(
    ("entries", "code"),
    [
        ((), "TEMPLATE_NOT_FOUND"),
        ((_entry("1", state=TemplateLifecycle.DRAFT),), "TEMPLATE_INACTIVE"),
        ((_entry("1"), _entry("2", supersedes="1")), "TEMPLATE_AMBIGUOUS"),
        ((_entry("1", approved=False),), "TEMPLATE_CATALOG_INCOMPATIBLE"),
        ((_entry("1"), _entry("1")), "TEMPLATE_CATALOG_INCOMPATIBLE"),
        ((_entry("2", supersedes="missing"), _entry("1")), "TEMPLATE_CATALOG_INCOMPATIBLE"),
    ],
)
def test_rejects_missing_inactive_ambiguous_or_incompatible_catalog(entries, code):
    with pytest.raises(TemplateResolutionError) as exc:
        _resolve(entries)
    assert exc.value.code == code


def test_rejects_missing_scope_and_invalid_catalog_input():
    with pytest.raises(TemplateResolutionError) as scope_exc:
        resolve_active_template((_entry("1"),), company_id=" ", report_type_id="PERIODIC_FINANCIAL")
    assert scope_exc.value.code == "TEMPLATE_SCOPE_MISSING"

    with pytest.raises(TemplateResolutionError) as input_exc:
        _resolve((object(),))
    assert input_exc.value.code == "TEMPLATE_CATALOG_INVALID"


def test_template_catalog_entries_are_immutable():
    entry = _entry("1")
    with pytest.raises((AttributeError, TypeError)):
        entry.state = TemplateLifecycle.RETIRED

    # Frozen structural definitions make a new version, rather than mutation,
    # the only way to change an approved template.
    assert replace(entry.template, version="2") != entry.template


def test_structural_hash_does_not_change_when_lifecycle_approval_changes():
    approved = _template("1", approved=True)
    draft = _template("1", approved=False)
    assert approved.template_sha256 == draft.template_sha256
