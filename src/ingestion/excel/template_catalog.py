"""Pure, fail-closed company/report-type template catalog resolution.

This is a runtime contract only. It does not persist template definitions or
approve them; persistent catalog storage remains governed by DB-DES-008.
"""
from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum
from typing import Iterable

from src.ingestion.excel.deterministic_matcher import TemplateVersion
from src.ingestion.excel.report_types import CONTROLLED_REPORT_TYPES

__all__ = [
    "CONTROLLED_REPORT_TYPES",
    "TemplateCatalogVersion",
    "TemplateLifecycle",
    "TemplateResolutionError",
    "resolve_active_template",
]


class TemplateLifecycle(StrEnum):
    DRAFT = "DRAFT"
    APPROVED = "APPROVED"
    RETIRED = "RETIRED"


@dataclass(frozen=True, slots=True)
class TemplateCatalogVersion:
    """One immutable layout version bound to a company and report type.

    Lifecycle state belongs to the catalog entry rather than TemplateVersion's
    structural definition. A DRAFT must not be marked approved in the matcher;
    an APPROVED entry must have both matcher approval and an approval reference.
    Retired approved definitions retain their immutable matcher definition.
    """

    company_id: str
    report_type_id: str
    template: TemplateVersion
    state: TemplateLifecycle
    approval_ref: str | None = None
    supersedes_version: str | None = None

    @property
    def identity(self) -> tuple[str, str, str, str]:
        return (
            self.company_id,
            self.report_type_id,
            self.template.template_id,
            self.template.version,
        )


class TemplateResolutionError(ValueError):
    """Stable, payload-free error from template catalog validation."""

    def __init__(self, code: str) -> None:
        self.code = code
        super().__init__(code)


def resolve_active_template(
    catalog: Iterable[TemplateCatalogVersion],
    *,
    company_id: str,
    report_type_id: str,
) -> TemplateCatalogVersion:
    """Resolve exactly one approved template version for the requested scope.

    The catalog is a snapshot supplied by the caller. No ordering convention,
    latest-version guess, fallback, or cross-company/report-type match is used.
    """
    if not _nonempty(company_id) or not _nonempty(report_type_id):
        raise TemplateResolutionError("TEMPLATE_SCOPE_MISSING")
    if report_type_id not in CONTROLLED_REPORT_TYPES:
        raise TemplateResolutionError("TEMPLATE_SCOPE_INVALID")
    if isinstance(catalog, (str, bytes)):
        raise TemplateResolutionError("TEMPLATE_CATALOG_INVALID")
    try:
        entries = tuple(catalog)
    except (TypeError, ValueError):
        raise TemplateResolutionError("TEMPLATE_CATALOG_INVALID") from None
    if any(not isinstance(entry, TemplateCatalogVersion) for entry in entries):
        raise TemplateResolutionError("TEMPLATE_CATALOG_INVALID")

    scoped = tuple(
        entry for entry in entries
        if entry.company_id == company_id and entry.report_type_id == report_type_id
    )
    if not scoped:
        raise TemplateResolutionError("TEMPLATE_NOT_FOUND")

    _validate_scoped_history(scoped)
    approved = tuple(entry for entry in scoped if entry.state is TemplateLifecycle.APPROVED)
    if len(approved) > 1:
        raise TemplateResolutionError("TEMPLATE_AMBIGUOUS")
    if not approved:
        raise TemplateResolutionError("TEMPLATE_INACTIVE")
    return approved[0]


def _validate_scoped_history(entries: tuple[TemplateCatalogVersion, ...]) -> None:
    if any(
        not _nonempty(entry.company_id)
        or not _nonempty(entry.report_type_id)
        or not isinstance(entry.template, TemplateVersion)
        or not isinstance(entry.state, TemplateLifecycle)
        or not _nonempty(entry.template.template_id)
        or not _nonempty(entry.template.version)
        for entry in entries
    ):
        raise TemplateResolutionError("TEMPLATE_CATALOG_INCOMPATIBLE")

    template_ids = {entry.template.template_id for entry in entries}
    if len(template_ids) != 1:
        # DB-DES-008 defines one logical template identity per scope.
        raise TemplateResolutionError("TEMPLATE_CATALOG_INCOMPATIBLE")

    by_version: dict[str, TemplateCatalogVersion] = {}
    for entry in entries:
        version = entry.template.version
        if version in by_version:
            raise TemplateResolutionError("TEMPLATE_CATALOG_INCOMPATIBLE")
        by_version[version] = entry
        if entry.state is TemplateLifecycle.APPROVED:
            if not entry.template.approved or not _nonempty(entry.approval_ref):
                raise TemplateResolutionError("TEMPLATE_CATALOG_INCOMPATIBLE")
        elif entry.state is TemplateLifecycle.DRAFT:
            if entry.template.approved or entry.approval_ref is not None:
                raise TemplateResolutionError("TEMPLATE_CATALOG_INCOMPATIBLE")

    if len(entries) == 1:
        if entries[0].supersedes_version is not None:
            raise TemplateResolutionError("TEMPLATE_CATALOG_INCOMPATIBLE")
        return

    roots = tuple(entry for entry in entries if entry.supersedes_version is None)
    if len(roots) != 1:
        raise TemplateResolutionError("TEMPLATE_CATALOG_INCOMPATIBLE")

    successors: dict[str, str] = {}
    for entry in entries:
        predecessor_version = entry.supersedes_version
        if predecessor_version is None:
            continue
        predecessor = by_version.get(predecessor_version)
        if (
            predecessor is None
            or predecessor is entry
            or predecessor.state is TemplateLifecycle.DRAFT
            or predecessor_version in successors
        ):
            raise TemplateResolutionError("TEMPLATE_CATALOG_INCOMPATIBLE")
        successors[predecessor_version] = entry.template.version

    # Require one connected, acyclic revision chain rooted at the first version.
    visited: set[str] = set()
    current = roots[0].template.version
    while current not in visited:
        visited.add(current)
        next_version = successors.get(current)
        if next_version is None:
            break
        current = next_version
    if len(visited) != len(entries):
        raise TemplateResolutionError("TEMPLATE_CATALOG_INCOMPATIBLE")


def _nonempty(value: object) -> bool:
    return isinstance(value, str) and bool(value.strip())
