"""SQLAlchemy repository for the BANK Excel template catalog.

All writes participate in the caller's transaction; this module never commits.
"""
from __future__ import annotations

from collections.abc import Mapping
from datetime import datetime, timezone

from openpyxl.utils.cell import coordinate_to_tuple, get_column_letter, range_boundaries
from sqlalchemy import select
from sqlalchemy.orm import Session, aliased

from src.ingestion.approval_catalog import ApprovalResolutionError, resolve_approval
from src.ingestion.common.sha256 import normalize_sha256
from src.ingestion.excel.deterministic_matcher import (
    PartitionRule, TableRule, TemplateVersion, template_definition_diagnostics,
)
from src.ingestion.excel.template_catalog import TemplateCatalogVersion, TemplateLifecycle, TemplateResolutionError, resolve_active_template
from src.ingestion.excel.report_types import CONTROLLED_REPORT_TYPES
from src.models.entity import Company, Industry
from src.models.canonical import CanonicalIdentityBinding
from src.models.template_catalog import (
    CanonicalReportType, CompanyTableTemplate, CompanyTableTemplateVersion,
    TemplateWorksheet, TemplateLayoutNode, TemplateNodeRange, TemplateHeaderBinding,
    TemplateHeaderCell,
    TemplateColumnSlot,
    TemplateExtractionSpan,
)

# Controlled report types live in one module; this alias keeps the guard
# fail-closed without a second literal set.
REPORT_TYPES = CONTROLLED_REPORT_TYPES


def _bounds(value: str) -> tuple[int, int, int, int]:
    left, top, right, bottom = range_boundaries(value)
    if None in (left, top, right, bottom):
        raise ValueError("TEMPLATE_RANGE_INVALID")
    return top, bottom, left, right


class TemplateCatalogRepository:
    """Persistent, scope-exact repository for approved template resolution."""

    def __init__(self, session: Session):
        self.session = session

    def validate_extraction_span(self, *, node_id: int, source_column_index: int,
                                 start_row: int, end_row: int,
                                 exclude_span_id: int | None = None) -> None:
        """Validate inclusive row spans against BODY, effective slots and peers."""
        if min(node_id, source_column_index, start_row) < 1 or end_row < start_row:
            raise TemplateResolutionError("TEMPLATE_SPAN_BOUNDS_INVALID")
        node = self.session.get(TemplateLayoutNode, node_id)
        if node is None:
            raise TemplateResolutionError("TEMPLATE_SPAN_NODE_INVALID")
        body_ranges = list(self.session.scalars(select(TemplateNodeRange).where(
            TemplateNodeRange.node_id == node_id, TemplateNodeRange.range_role == "BODY")))
        if not any(r.min_row <= start_row and end_row <= r.max_row
                   and r.min_column <= source_column_index <= r.max_column for r in body_ranges):
            raise TemplateResolutionError("TEMPLATE_SPAN_BODY_INVALID")
        binding = self.session.get(TemplateHeaderBinding, node_id)
        if binding is None:
            raise TemplateResolutionError("TEMPLATE_SPAN_SLOT_INVALID")
        if binding.binding_mode == "INHERIT":
            parent = self.session.get(TemplateLayoutNode, binding.source_node_id)
            valid_parent = (node.node_kind == "SUBTABLE" and parent is not None
                            and node.parent_node_id == parent.node_id and parent.node_kind == "TABLE")
            slot_node_id = parent.node_id if valid_parent else None
        else:
            slot_node_id = node_id if binding.binding_mode == "OWN" and binding.source_node_id is None else None
        if slot_node_id is None or self.session.scalar(select(TemplateColumnSlot.column_slot_id).where(
                TemplateColumnSlot.node_id == slot_node_id,
                TemplateColumnSlot.source_column_index == source_column_index)) is None:
            raise TemplateResolutionError("TEMPLATE_SPAN_SLOT_INVALID")
        peers = select(TemplateExtractionSpan.span_id).where(
            TemplateExtractionSpan.node_id == node_id,
            TemplateExtractionSpan.source_column_index == source_column_index,
            TemplateExtractionSpan.start_row <= end_row,
            TemplateExtractionSpan.end_row >= start_row)
        if exclude_span_id is not None:
            peers = peers.where(TemplateExtractionSpan.span_id != exclude_span_id)
        if self.session.scalar(peers) is not None:
            raise TemplateResolutionError("TEMPLATE_SPAN_OVERLAP")
        existing_node = aliased(TemplateLayoutNode)
        new_node = aliased(TemplateLayoutNode)
        cross_node = select(TemplateExtractionSpan.span_id).join(
            existing_node, existing_node.node_id == TemplateExtractionSpan.node_id
        ).join(new_node, new_node.node_id == node_id).where(
            TemplateExtractionSpan.node_id != node_id,
            existing_node.worksheet_id == new_node.worksheet_id,
            existing_node.template_version_id == new_node.template_version_id,
            TemplateExtractionSpan.source_column_index == source_column_index,
            TemplateExtractionSpan.start_row <= end_row,
            TemplateExtractionSpan.end_row >= start_row,
        )
        if exclude_span_id is not None:
            cross_node = cross_node.where(TemplateExtractionSpan.span_id != exclude_span_id)
        if self.session.scalar(cross_node) is not None:
            raise TemplateResolutionError("TEMPLATE_SPAN_OWNERSHIP_OVERLAP")

    def validate_body_range_mutation(self, *, node_id: int, range_id: int,
                                     range_role: str, min_row: int, max_row: int,
                                     min_column: int, max_column: int,
                                     deleting: bool = False) -> None:
        spans = list(self.session.scalars(select(TemplateExtractionSpan).where(
            TemplateExtractionSpan.node_id == node_id)))
        if not spans:
            return
        other_ranges = list(self.session.scalars(select(TemplateNodeRange).where(
            TemplateNodeRange.node_id == node_id,
            TemplateNodeRange.range_role == "BODY",
            TemplateNodeRange.range_id != range_id)))
        for span in spans:
            retained = any(r.min_row <= span.start_row and r.max_row >= span.end_row
                           and r.min_column <= span.source_column_index <= r.max_column
                           for r in other_ranges)
            proposed = (not deleting and range_role == "BODY"
                and min_row <= span.start_row and max_row >= span.end_row
                and min_column <= span.source_column_index <= max_column)
            if not retained and not proposed:
                raise TemplateResolutionError("TEMPLATE_SPAN_BODY_INVALID")

    def update_body_range(self, range_id: int, *, range_role: str, min_row: int,
                          max_row: int, min_column: int, max_column: int) -> TemplateNodeRange:
        row = self.session.get(TemplateNodeRange, range_id)
        if row is None:
            raise TemplateResolutionError("TEMPLATE_RANGE_NOT_FOUND")
        if row.range_role != "BODY" or range_role != "BODY":
            raise TemplateResolutionError("TEMPLATE_RANGE_MUTATION_INVALID")
        self.validate_body_range_mutation(node_id=row.node_id, range_id=range_id,
            range_role=range_role, min_row=min_row, max_row=max_row,
            min_column=min_column, max_column=max_column)
        row.range_role, row.min_row, row.max_row = range_role, min_row, max_row
        row.min_column, row.max_column = min_column, max_column
        row.source_a1_range = (f"{get_column_letter(min_column)}{min_row}:"
                               f"{get_column_letter(max_column)}{max_row}")
        self.session.flush()
        return row

    def delete_body_range(self, range_id: int) -> None:
        row = self.session.get(TemplateNodeRange, range_id)
        if row is None:
            raise TemplateResolutionError("TEMPLATE_RANGE_NOT_FOUND")
        self.validate_body_range_mutation(node_id=row.node_id, range_id=range_id,
            range_role=row.range_role, min_row=row.min_row, max_row=row.max_row,
            min_column=row.min_column, max_column=row.max_column, deleting=True)
        self.session.delete(row)
        self.session.flush()

    def _validate_slot_removal(self, slot: TemplateColumnSlot) -> None:
        dependent_node_ids = {slot.node_id}
        dependent_node_ids.update(self.session.scalars(select(TemplateHeaderBinding.node_id).where(
            TemplateHeaderBinding.binding_mode == "INHERIT",
            TemplateHeaderBinding.source_node_id == slot.node_id)))
        affected = list(self.session.scalars(select(TemplateExtractionSpan).where(
            TemplateExtractionSpan.node_id.in_(dependent_node_ids),
            TemplateExtractionSpan.source_column_index == slot.source_column_index)))
        if not affected:
            return
        replacement = self.session.scalar(select(TemplateColumnSlot.column_slot_id).where(
            TemplateColumnSlot.node_id == slot.node_id,
            TemplateColumnSlot.source_column_index == slot.source_column_index,
            TemplateColumnSlot.column_slot_id != slot.column_slot_id))
        if replacement is None:
            raise TemplateResolutionError("TEMPLATE_SPAN_SLOT_INVALID")

    def update_column_slot_source(self, slot_id: int, source_column_index: int) -> TemplateColumnSlot:
        slot = self.session.get(TemplateColumnSlot, slot_id)
        if slot is None:
            raise TemplateResolutionError("TEMPLATE_SLOT_NOT_FOUND")
        if source_column_index != slot.source_column_index:
            self._validate_slot_removal(slot)
        slot.source_column_index = source_column_index
        self.session.flush()
        return slot

    def delete_column_slot(self, slot_id: int) -> None:
        slot = self.session.get(TemplateColumnSlot, slot_id)
        if slot is None:
            raise TemplateResolutionError("TEMPLATE_SLOT_NOT_FOUND")
        self._validate_slot_removal(slot)
        self.session.delete(slot)
        self.session.flush()

    def update_header_binding(self, node_id: int, *, binding_mode: str,
                              source_node_id: int | None) -> TemplateHeaderBinding:
        binding = self.session.get(TemplateHeaderBinding, node_id)
        if binding is None:
            raise TemplateResolutionError("TEMPLATE_HEADER_BINDING_INVALID")
        node = self.session.get(TemplateLayoutNode, node_id)
        parent = self.session.get(TemplateLayoutNode, source_node_id) if source_node_id else None
        spans = list(self.session.scalars(select(TemplateExtractionSpan).where(
            TemplateExtractionSpan.node_id == node_id)))
        for span in spans:
            if binding_mode == "OWN" and source_node_id is None:
                slot_node = node_id
            elif (binding_mode == "INHERIT" and node is not None and node.node_kind == "SUBTABLE"
                  and parent is not None and parent.node_kind == "TABLE"
                  and node.parent_node_id == parent.node_id):
                slot_node = parent.node_id
            else:
                slot_node = None
            if slot_node is None or self.session.scalar(select(TemplateColumnSlot.column_slot_id).where(
                    TemplateColumnSlot.node_id == slot_node,
                    TemplateColumnSlot.source_column_index == span.source_column_index)) is None:
                raise TemplateResolutionError("TEMPLATE_SPAN_SLOT_INVALID")
        binding.binding_mode, binding.source_node_id = binding_mode, source_node_id
        self.session.flush()
        return binding

    def delete_header_binding(self, node_id: int) -> None:
        binding = self.session.get(TemplateHeaderBinding, node_id)
        if binding is None:
            return
        if self.session.scalar(select(TemplateExtractionSpan.span_id).where(
                TemplateExtractionSpan.node_id == node_id)) is not None:
            raise TemplateResolutionError("TEMPLATE_SPAN_SLOT_INVALID")
        self.session.delete(binding)
        self.session.flush()

    def add_extraction_span(self, *, node_id: int, source_column_index: int,
                            start_row: int, end_row: int, span_order: int,
                            value_state_policy: str = "BLANK_GRAY_AS_ZERO") -> TemplateExtractionSpan:
        self.validate_extraction_span(node_id=node_id, source_column_index=source_column_index,
                                      start_row=start_row, end_row=end_row)
        span = TemplateExtractionSpan(node_id=node_id, source_column_index=source_column_index,
            start_row=start_row, end_row=end_row, span_order=span_order,
            value_state_policy=value_state_policy)
        self.session.add(span)
        self.session.flush()
        return span

    def update_extraction_span(self, span_id: int, *, node_id: int, source_column_index: int,
                               start_row: int, end_row: int) -> TemplateExtractionSpan:
        span = self.session.get(TemplateExtractionSpan, span_id)
        if span is None:
            raise TemplateResolutionError("TEMPLATE_SPAN_NOT_FOUND")
        self.validate_extraction_span(node_id=node_id, source_column_index=source_column_index,
            start_row=start_row, end_row=end_row, exclude_span_id=span_id)
        span.node_id, span.source_column_index = node_id, source_column_index
        span.start_row, span.end_row = start_row, end_row
        self.session.flush()
        return span

    def add_extraction_spans_for_version(
        self, *, template_version_id: int,
        definitions: tuple[Mapping[str, object], ...], expected_count: int,
    ) -> tuple[TemplateExtractionSpan, ...]:
        """Register a complete, prevalidated span batch on a DRAFT version.

        The caller owns the transaction. All candidate rows are validated before
        the first insert, including cross-node overlap and canonical A1 evidence.
        """
        if (type(template_version_id) is not int or template_version_id < 1
                or type(expected_count) is not int or expected_count < 1
                or not isinstance(definitions, tuple)
                or len(definitions) != expected_count):
            raise TemplateResolutionError("TEMPLATE_SPAN_BATCH_INVALID")
        version = self.session.get(CompanyTableTemplateVersion, template_version_id)
        if version is None or version.status != "DRAFT":
            raise TemplateResolutionError("TEMPLATE_SPAN_DRAFT_REQUIRED")
        nodes = list(self.session.scalars(select(TemplateLayoutNode).where(
            TemplateLayoutNode.template_version_id == template_version_id)))
        nodes_by_code = {node.node_code: node for node in nodes}
        if len(nodes_by_code) != len(nodes):
            raise TemplateResolutionError("TEMPLATE_SPAN_NODE_INVALID")

        normalized: list[tuple[int, int, int, int, int, str]] = []
        unique_ranges: set[tuple[int, int, int, int]] = set()
        unique_orders: set[tuple[int, int]] = set()
        for item in definitions:
            if not isinstance(item, Mapping):
                raise TemplateResolutionError("TEMPLATE_SPAN_BATCH_INVALID")
            node_code = item.get("node_code")
            column = item.get("source_column_index")
            start = item.get("start_row")
            end = item.get("end_row")
            order = item.get("span_order")
            policy = item.get("value_state_policy")
            a1_range = item.get("source_a1_range")
            node = nodes_by_code.get(node_code) if isinstance(node_code, str) else None
            if (node is None or any(type(value) is not int or value < 1
                    for value in (column, start, end, order))
                    or end < start or policy != "BLANK_GRAY_AS_ZERO"
                    or not isinstance(a1_range, str)):
                raise TemplateResolutionError("TEMPLATE_SPAN_BATCH_INVALID")
            canonical_a1 = f"{get_column_letter(column)}{start}"
            if end != start:
                canonical_a1 += f":{get_column_letter(column)}{end}"
            if a1_range != canonical_a1:
                raise TemplateResolutionError("TEMPLATE_SPAN_A1_MISMATCH")
            range_key = (node.node_id, column, start, end)
            order_key = (node.node_id, order)
            if range_key in unique_ranges or order_key in unique_orders:
                raise TemplateResolutionError("TEMPLATE_SPAN_BATCH_DUPLICATE")
            unique_ranges.add(range_key)
            unique_orders.add(order_key)
            normalized.append((node.node_id, column, start, end, order, policy))

        # Validate all rows against the persisted DRAFT before inserting any.
        for node_id, column, start, end, _order, _policy in normalized:
            self.validate_extraction_span(node_id=node_id, source_column_index=column,
                start_row=start, end_row=end)

        # Also reject overlaps among rows in this incoming batch, including
        # spans owned by different table/subtable nodes on the same worksheet.
        by_column: dict[tuple[int, int], list[tuple[int, int, int]]] = {}
        node_by_id = {node.node_id: node for node in nodes}
        for node_id, column, start, end, _order, _policy in normalized:
            node = node_by_id[node_id]
            key = (node.worksheet_id, column)
            for prior_start, prior_end, prior_node_id in by_column.setdefault(key, []):
                if start <= prior_end and end >= prior_start:
                    code = ("TEMPLATE_SPAN_OVERLAP" if prior_node_id == node_id
                            else "TEMPLATE_SPAN_OWNERSHIP_OVERLAP")
                    raise TemplateResolutionError(code)
            by_column[key].append((start, end, node_id))

        # A batch is complete only when it covers every owned BODY cell and
        # no excluded cell. This prevents a valid-looking partial batch.
        ranges = list(self.session.scalars(select(TemplateNodeRange).where(
            TemplateNodeRange.node_id.in_([n.node_id for n in nodes]),
            TemplateNodeRange.range_role.in_(("BODY", "EXCLUSION")),
        )))
        body_by_node: dict[int, list[TemplateNodeRange]] = {}
        excluded_by_node: dict[int, list[TemplateNodeRange]] = {}
        for item in ranges:
            target = body_by_node if item.range_role == "BODY" else excluded_by_node
            target.setdefault(item.node_id, []).append(item)
        expected_cells: set[tuple[int, int, int]] = set()
        for node_id, body_items in body_by_node.items():
            exclusions = excluded_by_node.get(node_id, [])
            for body in body_items:
                for row in range(body.min_row, body.max_row + 1):
                    for column in range(body.min_column, body.max_column + 1):
                        if not any(ex.min_row <= row <= ex.max_row
                                   and ex.min_column <= column <= ex.max_column
                                   for ex in exclusions):
                            expected_cells.add((node_id, column, row))
        actual_cells = {
            (node_id, column, row)
            for node_id, column, start, end, _order, _policy in normalized
            for row in range(start, end + 1)
        }
        if actual_cells != expected_cells:
            raise TemplateResolutionError("TEMPLATE_SPAN_OWNERSHIP_INCOMPLETE")

        return tuple(self.add_extraction_span(
            node_id=node_id, source_column_index=column, start_row=start,
            end_row=end, span_order=order, value_state_policy=policy,
        ) for node_id, column, start, end, order, policy in normalized)

    def resolve(self, *, company_external_id: str, report_type_id: str) -> tuple[CompanyTableTemplateVersion, TemplateVersion]:
        if report_type_id not in REPORT_TYPES:
            raise TemplateResolutionError("TEMPLATE_SCOPE_INVALID")
        company_binding = self.session.scalar(select(CanonicalIdentityBinding).where(
            CanonicalIdentityBinding.identity_kind == "company",
            CanonicalIdentityBinding.external_identity == company_external_id,
            CanonicalIdentityBinding.is_active.is_(True)))
        company = self.session.get(Company, company_binding.internal_id) if company_binding else None
        if company is None:
            raise TemplateResolutionError("TEMPLATE_NOT_FOUND")
        industry = self.session.get(Industry, company.industry_id)
        if industry is None or industry.industry_code != "BANK":
            raise TemplateResolutionError("TEMPLATE_SCOPE_INVALID")
        try:
            resolve_approval(
                self.session,
                approval_kind="company",
                external_identity=company_external_id,
                approval_ref=company_binding.approval_ref,
                expected_scope={"industry_code": industry.industry_code},
            )
        except ApprovalResolutionError as exc:
            raise TemplateResolutionError(exc.code) from exc
        # BANK uses one industry-owned catalog root for every bank.
        # Historical COMPANY-scoped roots remain readable as records but are
        # deliberately not selected as a fallback.
        template = self.session.scalar(select(CompanyTableTemplate).where(
            CompanyTableTemplate.scope_type == "INDUSTRY",
            CompanyTableTemplate.industry_code == industry.industry_code,
            CompanyTableTemplate.report_type_id == report_type_id,
        ))
        if template is None:
            raise TemplateResolutionError("TEMPLATE_NOT_FOUND")
        versions = list(self.session.scalars(select(CompanyTableTemplateVersion).where(
            CompanyTableTemplateVersion.template_id == template.template_id,
        ).order_by(CompanyTableTemplateVersion.version_number)))
        entries = []
        for row in versions:
            state = TemplateLifecycle(row.status)
            # Historical retired/draft rows are needed for validating the
            # supersession chain, but only the active approved layout needs
            # to be materialized. This also lets the repository read catalogs
            # whose retired version predates normalized layout persistence.
            definition = (self._load_definition(row) if state is TemplateLifecycle.APPROVED
                          else TemplateVersion(row.template_id, row.version_label, False,
                              row.source_workbook_sha256, "", 1, ()))
            entries.append(TemplateCatalogVersion(
                company_id=company_external_id, report_type_id=report_type_id,
                template=definition, state=state, approval_ref=row.approval_ref,
                supersedes_version=(self.session.get(CompanyTableTemplateVersion, row.supersedes_version_id).version_label
                                    if row.supersedes_version_id else None),
            ))
        selected = resolve_active_template(entries, company_id=company_external_id, report_type_id=report_type_id)
        record = next(row for row in versions if row.version_label == selected.template.version)
        return record, selected.template

    def _load_definition(self, version: CompanyTableTemplateVersion) -> TemplateVersion:
        worksheet = self.session.scalar(select(TemplateWorksheet).where(
            TemplateWorksheet.template_version_id == version.template_version_id))
        if worksheet is None:
            raise TemplateResolutionError("TEMPLATE_CATALOG_INCOMPATIBLE")
        nodes = list(self.session.scalars(select(TemplateLayoutNode).where(
            TemplateLayoutNode.worksheet_id == worksheet.worksheet_id).order_by(TemplateLayoutNode.order_index)))
        rules = []
        for node in nodes:
            ranges = list(self.session.scalars(select(TemplateNodeRange).where(
                TemplateNodeRange.node_id == node.node_id).order_by(TemplateNodeRange.range_order)))
            role_ranges = {role: tuple(item.source_a1_range for item in ranges if item.range_role == role)
                           for role in ("BODY", "EXCLUSION")}
            if node.node_kind == "TABLE":
                headers = tuple(tuple(item) for item in self.session.execute(select(TemplateHeaderCell.cell_coordinate,
                    TemplateHeaderCell.expected_text).where(TemplateHeaderCell.node_id == node.node_id)
                    .order_by(TemplateHeaderCell.ordinal)).all())
                children = [child for child in nodes if child.parent_node_id == node.node_id]
                partitions = tuple(PartitionRule(
                    code=child.node_code, marker_cell=child.marker_cell_coordinate,
                    marker_text=child.marker_text, bounds=f"{get_column_letter(child.min_column)}{child.min_row}:{get_column_letter(child.max_column)}{child.max_row}",
                    header_inheritance=("PARENT" if self.session.get(TemplateHeaderBinding, child.node_id)
                                        and self.session.get(TemplateHeaderBinding, child.node_id).binding_mode == "INHERIT"
                                        else "INDEPENDENT"),
                    owned_ranges=tuple(r.source_a1_range for r in self.session.scalars(select(TemplateNodeRange).where(TemplateNodeRange.node_id == child.node_id, TemplateNodeRange.range_role == "BODY").order_by(TemplateNodeRange.range_order))),
                    excluded_ranges=tuple(r.source_a1_range for r in self.session.scalars(select(TemplateNodeRange).where(TemplateNodeRange.node_id == child.node_id, TemplateNodeRange.range_role == "EXCLUSION").order_by(TemplateNodeRange.range_order))),
                ) for child in children)
                rules.append(TableRule(node.node_code, node.title_cell_coordinate, node.title_text,
                    f"{get_column_letter(node.min_column)}{node.min_row}:{get_column_letter(node.max_column)}{node.max_row}",
                    node.title_search_range, headers, partitions, role_ranges["BODY"], role_ranges["EXCLUSION"],
                    node.structural_fingerprint))
        definition = TemplateVersion(version.template_id, version.version_label,
            version.status == "APPROVED" or version.approved_at is not None,
            version.source_workbook_sha256, worksheet.sample_name, worksheet.sample_ordinal, tuple(rules))
        if (not rules
                or normalize_sha256(definition.template_sha256) is None
                or normalize_sha256(definition.template_sha256) != normalize_sha256(version.template_sha256)):
            raise TemplateResolutionError("TEMPLATE_CATALOG_INCOMPATIBLE")
        return definition

    def create_draft(self, *, template_id: str, report_type_id: str,
                     version_label: str, source_workbook_sha256: str, actor: str,
                     definition: TemplateVersion, industry_code: str | None = None,
                     company_id: int | None = None,
                     supersedes_version_id: int | None = None) -> CompanyTableTemplateVersion:
        if report_type_id not in REPORT_TYPES or not actor.strip():
            raise ValueError("TEMPLATE_DRAFT_INPUT_INVALID")
        if (definition.template_id != template_id or definition.version != version_label
                or normalize_sha256(definition.source_workbook_sha256) is None
                or normalize_sha256(definition.source_workbook_sha256) != normalize_sha256(source_workbook_sha256)):
            raise ValueError("TEMPLATE_DRAFT_DEFINITION_MISMATCH")
        if template_definition_diagnostics(definition):
            raise ValueError("TEMPLATE_DEFINITION_INVALID")
        # company_id is accepted only as a compatibility input for callers
        # already holding a company record; it never creates a company-owned
        # BANK template.
        if company_id is not None:
            company = self.session.get(Company, company_id)
            company_industry = self.session.get(Industry, company.industry_id) if company else None
            if company_industry is None or company_industry.industry_code != "BANK":
                raise ValueError("TEMPLATE_SCOPE_INVALID")
            if industry_code is not None and industry_code != company_industry.industry_code:
                raise ValueError("TEMPLATE_SCOPE_MISMATCH")
            industry_code = company_industry.industry_code
        if industry_code != "BANK":
            raise ValueError("TEMPLATE_SCOPE_INVALID")
        if self.session.scalar(select(Industry.industry_id).where(
                Industry.industry_code == industry_code)) is None:
            raise ValueError("TEMPLATE_SCOPE_INVALID")
        if not self.session.get(CanonicalReportType, report_type_id):
            raise ValueError("TEMPLATE_REPORT_TYPE_UNKNOWN")
        template = self.session.get(CompanyTableTemplate, template_id)
        if template is None:
            template = CompanyTableTemplate(
                template_id=template_id, scope_type="INDUSTRY",
                company_id=None, industry_code=industry_code,
                report_type_id=report_type_id, created_by=actor,
            )
            self.session.add(template)
            self.session.flush()
        if (template.scope_type, template.industry_code, template.report_type_id) != (
                "INDUSTRY", industry_code, report_type_id):
            raise ValueError("TEMPLATE_SCOPE_MISMATCH")
        existing = list(self.session.scalars(select(CompanyTableTemplateVersion).where(
            CompanyTableTemplateVersion.template_id == template_id)))
        if existing:
            if supersedes_version_id is None:
                raise ValueError("TEMPLATE_SUPERSESSION_REQUIRED")
            predecessor = self.session.get(CompanyTableTemplateVersion, supersedes_version_id)
            if (predecessor is None or predecessor.template_id != template_id
                    or predecessor.status == "DRAFT"
                    or predecessor.version_number != max(v.version_number for v in existing)):
                raise ValueError("TEMPLATE_SUPERSESSION_INVALID")
        elif supersedes_version_id is not None:
            raise ValueError("TEMPLATE_SUPERSESSION_INVALID")
        number = max((v.version_number for v in existing), default=0) + 1
        version = CompanyTableTemplateVersion(template_id=template_id, version_number=number,
            version_label=version_label, status="DRAFT", source_workbook_sha256=normalize_sha256(source_workbook_sha256),
            template_sha256=normalize_sha256(definition.template_sha256), created_by=actor,
            supersedes_version_id=supersedes_version_id)
        self.session.add(version)
        self.session.flush()
        worksheet = TemplateWorksheet(template_version_id=version.template_version_id,
            sample_ordinal=definition.worksheet_ordinal, sample_name=definition.worksheet_name)
        self.session.add(worksheet)
        self.session.flush()
        for order, rule in enumerate(definition.tables, 1):
            top, bottom, left, right = _bounds(rule.bounds)
            node = TemplateLayoutNode(worksheet_id=worksheet.worksheet_id,
                template_version_id=version.template_version_id, node_kind="TABLE", node_code=rule.code,
                display_name=rule.code, order_index=order * 1000, min_row=top, max_row=bottom,
                min_column=left, max_column=right, title_cell_coordinate=rule.title_cell,
                title_text=rule.title_text, title_search_range=rule.title_search_range,
                structural_fingerprint=rule.merged_range_fingerprint)
            self.session.add(node)
            self.session.flush()
            self.session.add(TemplateHeaderBinding(node_id=node.node_id, binding_mode="OWN"))
            for ordinal, (coordinate, expected) in enumerate(rule.header_cells, 1):
                self.session.add(TemplateHeaderCell(node_id=node.node_id, ordinal=ordinal,
                    cell_coordinate=coordinate, expected_text=expected))
                row, column = coordinate_to_tuple(coordinate)
                self.session.add(TemplateNodeRange(node_id=node.node_id, range_role="HEADER",
                    range_order=ordinal, header_level=1, min_row=row, max_row=row,
                    min_column=column, max_column=column, source_a1_range=coordinate))
            for role, values in (("BODY", rule.owned_ranges), ("EXCLUSION", rule.excluded_ranges)):
                for ordinal, value in enumerate(values, 1):
                    t, b, l, r = _bounds(value)
                    self.session.add(TemplateNodeRange(node_id=node.node_id, range_role=role,
                        range_order=ordinal, min_row=t, max_row=b, min_column=l, max_column=r,
                        source_a1_range=value))
            for child_order, partition in enumerate(rule.partitions, 1):
                ct, cb, cl, cr = _bounds(partition.bounds)
                child = TemplateLayoutNode(worksheet_id=worksheet.worksheet_id,
                    template_version_id=version.template_version_id, parent_node_id=node.node_id,
                    node_kind="SUBTABLE", node_code=partition.code, display_name=partition.code,
                    order_index=order * 1000 + child_order, min_row=ct, max_row=cb, min_column=cl, max_column=cr,
                    marker_cell_coordinate=partition.marker_cell, marker_text=partition.marker_text)
                self.session.add(child)
                self.session.flush()
                self.session.add(TemplateHeaderBinding(node_id=child.node_id,
                    binding_mode="INHERIT" if partition.header_inheritance == "PARENT" else "OWN",
                    source_node_id=node.node_id if partition.header_inheritance == "PARENT" else None))
                for role, values in (("BODY", partition.owned_ranges), ("EXCLUSION", partition.excluded_ranges)):
                    for range_order, value in enumerate(values, 1):
                        t, b, l, r = _bounds(value)
                        self.session.add(TemplateNodeRange(node_id=child.node_id, range_role=role,
                            range_order=range_order, min_row=t, max_row=b, min_column=l, max_column=r,
                            source_a1_range=value))
                if partition.header_inheritance != "PARENT":
                    child_columns = sorted({column for value in partition.owned_ranges
                                            for column in range(_bounds(value)[2], _bounds(value)[3] + 1)})
                    for slot_order, column in enumerate(child_columns, 1):
                        self.session.add(TemplateColumnSlot(node_id=child.node_id,
                            slot_code=f"UNCLASSIFIED_{column}", ordinal=slot_order,
                            source_column_index=column, column_role="UNCLASSIFIED"))
            # INHERIT children resolve extraction spans through the parent
            # node's slots. Include their owned columns even when the parent
            # has no directly-owned extraction cells of its own.
            parent_columns = {
                column
                for value in rule.owned_ranges
                for column in range(_bounds(value)[2], _bounds(value)[3] + 1)
            }
            for partition in rule.partitions:
                if partition.header_inheritance == "PARENT":
                    parent_columns.update(
                        column
                        for value in partition.owned_ranges
                        for column in range(_bounds(value)[2], _bounds(value)[3] + 1)
                    )
            columns = sorted(parent_columns)
            for slot_order, column in enumerate(columns, 1):
                self.session.add(TemplateColumnSlot(node_id=node.node_id,
                    slot_code=f"UNCLASSIFIED_{column}", ordinal=slot_order,
                    source_column_index=column, column_role="UNCLASSIFIED"))
        return version
