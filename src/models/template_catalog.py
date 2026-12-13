"""Persistent BANK company/report Excel template catalog."""
from datetime import datetime, timezone

from sqlalchemy import (
    Boolean,
    CheckConstraint,
    Column,
    DateTime,
    ForeignKey,
    ForeignKeyConstraint,
    Index,
    Integer,
    String,
    Text,
    UniqueConstraint,
    text,
)

from src.core.database import Base


def _utc_now_naive() -> datetime:
    return datetime.now(timezone.utc).replace(tzinfo=None)


class CanonicalReportType(Base):
    __tablename__ = "canonical_report_types"

    report_type_id = Column(String(40), primary_key=True)
    display_name = Column(String(120), nullable=False)
    __table_args__ = (
        CheckConstraint(
            "report_type_id IN ('MONTHLY_ACTIVITY','PERIODIC_FINANCIAL')",
            name="chk_canonical_report_type_code",
        ),
    )


class CompanyTableTemplate(Base):
    __tablename__ = "company_table_template"

    template_id = Column(String(200), primary_key=True)
    scope_type = Column(String(12), nullable=False, default="COMPANY", server_default=text("'COMPANY'"))
    company_id = Column(Integer, ForeignKey("companies.company_id", ondelete="RESTRICT"), nullable=True)
    industry_code = Column(String(50), ForeignKey("industries.industry_code", ondelete="RESTRICT"), nullable=True)
    report_type_id = Column(
        String(40), ForeignKey("canonical_report_types.report_type_id", ondelete="RESTRICT"), nullable=False
    )
    created_at = Column(DateTime, nullable=False, default=_utc_now_naive)
    created_by = Column(String(200), nullable=False)
    __table_args__ = (
        Index("uq_company_template_report_type", "company_id", "report_type_id", unique=True,
              sqlite_where=text("scope_type = 'COMPANY'")),
        Index("uq_industry_template_report_type", "industry_code", "report_type_id", unique=True,
              sqlite_where=text("scope_type = 'INDUSTRY'")),
        CheckConstraint(
            "(scope_type = 'COMPANY' AND company_id IS NOT NULL AND industry_code IS NULL) OR "
            "(scope_type = 'INDUSTRY' AND company_id IS NULL AND industry_code IS NOT NULL AND industry_code = 'BANK')",
            name="chk_company_template_scope",
        ),
        CheckConstraint("length(trim(template_id)) > 0", name="chk_template_id_nonempty"),
    )


class CompanyTableTemplateVersion(Base):
    __tablename__ = "company_table_template_version"

    template_version_id = Column(Integer, primary_key=True, autoincrement=True)
    template_id = Column(
        String(200), ForeignKey("company_table_template.template_id", ondelete="RESTRICT"), nullable=False
    )
    version_number = Column(Integer, nullable=False)
    version_label = Column(String(100), nullable=False)
    status = Column(String(10), nullable=False, default="DRAFT")
    source_workbook_sha256 = Column(String(64), nullable=False)
    template_sha256 = Column(String(64), nullable=False)
    template_schema_version = Column(Integer, nullable=False, default=1)
    created_at = Column(DateTime, nullable=False, default=_utc_now_naive)
    created_by = Column(String(200), nullable=False)
    approved_at = Column(DateTime, nullable=True)
    approved_by = Column(String(200), nullable=True)
    approval_ref = Column(
        String(200), ForeignKey("canonical_approvals.approval_ref", ondelete="RESTRICT"), nullable=True
    )
    retired_at = Column(DateTime, nullable=True)
    retired_by = Column(String(200), nullable=True)
    supersedes_version_id = Column(Integer, nullable=True)
    __table_args__ = (
        ForeignKeyConstraint(
            ["supersedes_version_id", "template_id"],
            ["company_table_template_version.template_version_id", "company_table_template_version.template_id"],
            ondelete="RESTRICT",
            name="fk_template_version_supersedes_same_template",
            use_alter=True,
        ),
        UniqueConstraint("template_id", "version_number", name="uq_template_version_number"),
        UniqueConstraint("template_id", "version_label", name="uq_template_version_label"),
        UniqueConstraint(
            "template_version_id", "template_id", "version_label", "template_sha256",
            name="uq_template_version_exact_identity",
        ),
        UniqueConstraint("template_version_id", "template_id", name="uq_template_version_scope_identity"),
        UniqueConstraint("template_id", "supersedes_version_id", name="uq_template_version_successor"),
        CheckConstraint("version_number > 0", name="chk_template_version_positive"),
        CheckConstraint("length(trim(version_label)) > 0", name="chk_template_version_label_nonempty"),
        CheckConstraint("status IN ('DRAFT','APPROVED','RETIRED')", name="chk_template_version_status"),
        CheckConstraint("template_schema_version > 0", name="chk_template_schema_version_positive"),
        CheckConstraint(
            "length(source_workbook_sha256) = 64 AND source_workbook_sha256 NOT GLOB '*[^0-9a-fA-F]*'",
            name="chk_template_source_sha256",
        ),
        CheckConstraint(
            "length(template_sha256) = 64 AND template_sha256 NOT GLOB '*[^0-9a-fA-F]*'",
            name="chk_template_sha256",
        ),
        CheckConstraint(
            "(status = 'DRAFT' AND approved_at IS NULL AND approved_by IS NULL AND approval_ref IS NULL AND retired_at IS NULL AND retired_by IS NULL) OR "
            "(status = 'APPROVED' AND approved_at IS NOT NULL AND approved_by IS NOT NULL AND length(trim(approved_by)) > 0 AND approval_ref IS NOT NULL AND retired_at IS NULL AND retired_by IS NULL) OR "
            "(status = 'RETIRED' AND retired_at IS NOT NULL AND retired_by IS NOT NULL AND length(trim(retired_by)) > 0 AND ((approved_at IS NULL AND approved_by IS NULL AND approval_ref IS NULL) OR (approved_at IS NOT NULL AND approved_by IS NOT NULL AND length(trim(approved_by)) > 0 AND approval_ref IS NOT NULL)))",
            name="chk_template_version_lifecycle_fields",
        ),
        CheckConstraint(
            "supersedes_version_id IS NULL OR supersedes_version_id != template_version_id",
            name="chk_template_version_not_self_superseding",
        ),
        Index(
            "uq_company_template_one_approved",
            "template_id",
            unique=True,
            sqlite_where=text("status = 'APPROVED'"),
        ),
        Index("ix_company_template_version_status", "template_id", "status", "version_number"),
    )


class TemplateWorksheet(Base):
    __tablename__ = "template_worksheet"

    worksheet_id = Column(Integer, primary_key=True, autoincrement=True)
    template_version_id = Column(
        Integer, ForeignKey("company_table_template_version.template_version_id", ondelete="RESTRICT"), nullable=False
    )
    sample_ordinal = Column(Integer, nullable=False)
    sample_name = Column(String(200), nullable=False)
    identity_strategy = Column(String(40), nullable=False, default="NAME_AND_ORDINAL")
    is_required = Column(Boolean, nullable=False, default=True)
    __table_args__ = (
        UniqueConstraint("template_version_id", "sample_ordinal", name="uq_template_worksheet_ordinal"),
        UniqueConstraint("template_version_id", "sample_name", name="uq_template_worksheet_name"),
        UniqueConstraint("worksheet_id", "template_version_id", name="uq_template_worksheet_scope"),
        CheckConstraint("sample_ordinal > 0", name="chk_template_worksheet_ordinal_positive"),
        CheckConstraint("identity_strategy IN ('NAME_AND_ORDINAL')", name="chk_template_worksheet_identity_strategy"),
    )


class TemplateLayoutNode(Base):
    __tablename__ = "template_layout_node"

    node_id = Column(Integer, primary_key=True, autoincrement=True)
    worksheet_id = Column(Integer, nullable=False)
    template_version_id = Column(Integer, nullable=False)
    parent_node_id = Column(Integer, nullable=True)
    node_kind = Column(String(10), nullable=False)
    node_code = Column(String(100), nullable=False)
    display_name = Column(String(200), nullable=False)
    order_index = Column(Integer, nullable=False)
    min_row = Column(Integer, nullable=False)
    max_row = Column(Integer, nullable=False)
    min_column = Column(Integer, nullable=False)
    max_column = Column(Integer, nullable=False)
    title_cell_coordinate = Column(String(30), nullable=True)
    title_text = Column(Text, nullable=True)
    title_search_range = Column(String(50), nullable=True)
    marker_cell_coordinate = Column(String(30), nullable=True)
    marker_text = Column(Text, nullable=True)
    structural_fingerprint = Column(String(64), nullable=True)
    __table_args__ = (
        ForeignKeyConstraint(
            ["worksheet_id", "template_version_id"],
            ["template_worksheet.worksheet_id", "template_worksheet.template_version_id"],
            ondelete="RESTRICT", name="fk_template_node_worksheet_version",
        ),
        ForeignKeyConstraint(
            ["parent_node_id", "worksheet_id"],
            ["template_layout_node.node_id", "template_layout_node.worksheet_id"],
            ondelete="RESTRICT", name="fk_template_node_parent_same_worksheet",
        ),
        UniqueConstraint("worksheet_id", "node_code", name="uq_template_node_code"),
        UniqueConstraint("worksheet_id", "order_index", name="uq_template_node_order"),
        UniqueConstraint("node_id", "worksheet_id", name="uq_template_node_worksheet_identity"),
        CheckConstraint("node_kind IN ('TABLE','SUBTABLE')", name="chk_template_node_kind"),
        CheckConstraint("order_index > 0", name="chk_template_node_order_positive"),
        CheckConstraint(
            "min_row > 0 AND max_row >= min_row AND min_column > 0 AND max_column >= min_column",
            name="chk_template_node_bounds",
        ),
        CheckConstraint(
            "(node_kind = 'TABLE' AND parent_node_id IS NULL AND title_cell_coordinate IS NOT NULL AND title_text IS NOT NULL) OR "
            "(node_kind = 'SUBTABLE' AND parent_node_id IS NOT NULL AND marker_cell_coordinate IS NOT NULL AND marker_text IS NOT NULL)",
            name="chk_template_node_parent_title_marker",
        ),
    )


class TemplateNodeRange(Base):
    __tablename__ = "template_node_range"

    range_id = Column(Integer, primary_key=True, autoincrement=True)
    node_id = Column(Integer, ForeignKey("template_layout_node.node_id", ondelete="RESTRICT"), nullable=False)
    range_role = Column(String(20), nullable=False)
    range_order = Column(Integer, nullable=False)
    header_level = Column(Integer, nullable=True)
    min_row = Column(Integer, nullable=False)
    max_row = Column(Integer, nullable=False)
    min_column = Column(Integer, nullable=False)
    max_column = Column(Integer, nullable=False)
    source_a1_range = Column(String(50), nullable=False)
    __table_args__ = (
        UniqueConstraint("node_id", "range_role", "range_order", name="uq_template_node_range_order"),
        CheckConstraint("range_role IN ('HEADER','BODY','FOOTER','EXCLUSION','TITLE_SEARCH')", name="chk_template_range_role"),
        CheckConstraint("range_order > 0", name="chk_template_range_order_positive"),
        CheckConstraint(
            "min_row > 0 AND max_row >= min_row AND min_column > 0 AND max_column >= min_column",
            name="chk_template_range_bounds",
        ),
        CheckConstraint("header_level IS NULL OR header_level > 0", name="chk_template_header_level"),
        CheckConstraint("(range_role = 'HEADER' AND header_level IS NOT NULL) OR (range_role != 'HEADER' AND header_level IS NULL)", name="chk_template_header_range_level"),
    )


class TemplateHeaderBinding(Base):
    __tablename__ = "template_header_binding"

    node_id = Column(Integer, ForeignKey("template_layout_node.node_id", ondelete="RESTRICT"), primary_key=True)
    binding_mode = Column(String(10), nullable=False)
    source_node_id = Column(Integer, ForeignKey("template_layout_node.node_id", ondelete="RESTRICT"), nullable=True)
    definition_version = Column(Integer, nullable=True)
    __table_args__ = (
        CheckConstraint("binding_mode IN ('OWN','INHERIT')", name="chk_template_header_binding_mode"),
        CheckConstraint(
            "(binding_mode = 'OWN' AND source_node_id IS NULL) OR (binding_mode = 'INHERIT' AND source_node_id IS NOT NULL)",
            name="chk_template_header_binding_source",
        ),
        CheckConstraint("definition_version IS NULL OR definition_version > 0", name="chk_template_header_definition_version"),
    )


class TemplateHeaderCell(Base):
    __tablename__ = "template_header_cell"

    header_cell_id = Column(Integer, primary_key=True, autoincrement=True)
    node_id = Column(Integer, ForeignKey("template_layout_node.node_id", ondelete="RESTRICT"), nullable=False)
    ordinal = Column(Integer, nullable=False)
    cell_coordinate = Column(String(30), nullable=False)
    expected_text = Column(Text, nullable=False)
    __table_args__ = (
        UniqueConstraint("node_id", "ordinal", name="uq_template_header_cell_order"),
        UniqueConstraint("node_id", "cell_coordinate", name="uq_template_header_cell_coordinate"),
        CheckConstraint("ordinal > 0", name="chk_template_header_cell_order_positive"),
    )


class TemplateColumnSlot(Base):
    __tablename__ = "template_column_slot"

    column_slot_id = Column(Integer, primary_key=True, autoincrement=True)
    node_id = Column(Integer, ForeignKey("template_layout_node.node_id", ondelete="RESTRICT"), nullable=False)
    slot_code = Column(String(100), nullable=False)
    ordinal = Column(Integer, nullable=False)
    source_column_index = Column(Integer, nullable=False)
    column_role = Column(String(20), nullable=False)
    header_path_key = Column(String(500), nullable=True)
    __table_args__ = (
        UniqueConstraint("node_id", "slot_code", name="uq_template_column_slot_code"),
        UniqueConstraint("node_id", "ordinal", name="uq_template_column_slot_order"),
        UniqueConstraint("node_id", "source_column_index", name="uq_template_column_slot_source"),
        CheckConstraint("ordinal > 0 AND source_column_index > 0", name="chk_template_column_slot_positive"),
        CheckConstraint("column_role IN ('DATA','LABEL','CONTEXT','UNCLASSIFIED')", name="chk_template_column_role"),
    )


class TemplateExtractionSpan(Base):
    __tablename__ = "template_extraction_span"

    span_id = Column(Integer, primary_key=True, autoincrement=True)
    node_id = Column(Integer, ForeignKey("template_layout_node.node_id", ondelete="RESTRICT"), nullable=False)
    source_column_index = Column(Integer, nullable=False)
    start_row = Column(Integer, nullable=False)
    end_row = Column(Integer, nullable=False)
    value_state_policy = Column(String(30), nullable=False, default="BLANK_GRAY_AS_ZERO")
    span_order = Column(Integer, nullable=False)
    __table_args__ = (
        UniqueConstraint("node_id", "source_column_index", "start_row", "end_row", name="uq_template_extraction_span"),
        UniqueConstraint("node_id", "span_order", name="uq_template_extraction_span_order"),
        CheckConstraint("source_column_index > 0 AND start_row > 0 AND end_row >= start_row", name="chk_template_extraction_span_bounds"),
        CheckConstraint("value_state_policy = 'BLANK_GRAY_AS_ZERO'", name="chk_template_extraction_span_policy"),
        CheckConstraint("span_order > 0", name="chk_template_extraction_span_order_positive"),
        Index("ix_template_extraction_span_column_row", "node_id", "source_column_index", "start_row"),
    )
