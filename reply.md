(analyzer) PS D:\winprojects\analyzer> .\.venv\Scripts\python.exe -m pytest -q src\tests\test_template_catalog_repository.py
.............F..F...F.FF                                                                                      [100%]
===================================================== FAILURES =====================================================
___________________________ test_inherited_child_references_parent_slots_without_copying ___________________________

catalog_session = (<sqlalchemy.orm.session.Session object at 0x000001CBAC903A10>, 1)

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
>           version = TemplateCatalogRepository(session).create_draft(
                template_id="template-test", company_id=company_id,
                report_type_id="PERIODIC_FINANCIAL", version_label="1",
                source_workbook_sha256=definition.source_workbook_sha256,
                actor="test-operator", definition=definition,
            )

src\tests\test_template_catalog_repository.py:467:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <src.ingestion.excel.template_repository.TemplateCatalogRepository object at 0x000001CBACD609E0>
template_id = 'template-test', report_type_id = 'PERIODIC_FINANCIAL', version_label = '1'
source_workbook_sha256 = 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', actor = 'test-operator'
definition = TemplateVersion(template_id='template-test', version='1', approved=False, source_workbook_sha256='aaaaaaaaaaaaaaaaaaaa...r_inheritance='PARENT', owned_ranges=('B2:B4',), excluded_ranges=()),), owned_ranges=('B2:B4',), excluded_ranges=()),))
industry_code = None, company_id = 1, supersedes_version_id = None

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
>           raise ValueError("TEMPLATE_DEFINITION_INVALID")
E           ValueError: TEMPLATE_DEFINITION_INVALID

src\ingestion\excel\template_repository.py:353: ValueError
_______________________________ test_extraction_spans_resolve_inherited_parent_slot ________________________________

catalog_session = (<sqlalchemy.orm.session.Session object at 0x000001CBACE3BC50>, 1)

    def test_extraction_spans_resolve_inherited_parent_slot(catalog_session):
        session, company_id = catalog_session
        definition = TemplateVersion("template-test", "1", False, "a" * 64, "Annual", 1,
            (TableRule("income", "A1", "Income", "A1:B4",
                header_cells=(("B1", "Amount"),), owned_ranges=("B2:B4",),
                partitions=(PartitionRule("detail", "A2", "Detail", "A2:B4",
                    header_inheritance="PARENT", owned_ranges=("B2:B4",)),)),))
        with session.begin_nested():
>           version = TemplateCatalogRepository(session).create_draft(
                template_id="template-test", company_id=company_id,
                report_type_id="PERIODIC_FINANCIAL", version_label="1",
                source_workbook_sha256=definition.source_workbook_sha256,
                actor="test-operator", definition=definition)

src\tests\test_template_catalog_repository.py:591:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <src.ingestion.excel.template_repository.TemplateCatalogRepository object at 0x000001CBACE65C10>
template_id = 'template-test', report_type_id = 'PERIODIC_FINANCIAL', version_label = '1'
source_workbook_sha256 = 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', actor = 'test-operator'
definition = TemplateVersion(template_id='template-test', version='1', approved=False, source_workbook_sha256='aaaaaaaaaaaaaaaaaaaa...r_inheritance='PARENT', owned_ranges=('B2:B4',), excluded_ranges=()),), owned_ranges=('B2:B4',), excluded_ranges=()),))
industry_code = None, company_id = 1, supersedes_version_id = None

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
>           raise ValueError("TEMPLATE_DEFINITION_INVALID")
E           ValueError: TEMPLATE_DEFINITION_INVALID

src\ingestion\excel\template_repository.py:353: ValueError
_____________________________ test_historical_v9_lineage_enforces_span_mutation_guards _____________________________

historical_catalog_session = (<sqlalchemy.orm.session.Session object at 0x000001CBAC5787A0>, 1)

    def test_historical_v9_lineage_enforces_span_mutation_guards(historical_catalog_session):
        session, company_id = historical_catalog_session
        definition = TemplateVersion("template-test", "1", False, "a" * 64, "Annual", 1,
            (TableRule("income", "A1", "Income", "A1:B4",
                header_cells=(("B1", "Amount"),), owned_ranges=("B2:B4",),
                partitions=(PartitionRule("detail", "A2", "Detail", "A2:B4",
                    header_inheritance="PARENT", owned_ranges=("B2:B4",)),)),))
        with session.begin_nested():
>           version = TemplateCatalogRepository(session).create_draft(
                template_id="template-test", company_id=company_id,
                report_type_id="PERIODIC_FINANCIAL", version_label="1",
                source_workbook_sha256=definition.source_workbook_sha256,
                actor="test-operator", definition=definition)

src\tests\test_template_catalog_repository.py:783:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <src.ingestion.excel.template_repository.TemplateCatalogRepository object at 0x000001CBAD11B3E0>
template_id = 'template-test', report_type_id = 'PERIODIC_FINANCIAL', version_label = '1'
source_workbook_sha256 = 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', actor = 'test-operator'
definition = TemplateVersion(template_id='template-test', version='1', approved=False, source_workbook_sha256='aaaaaaaaaaaaaaaaaaaa...r_inheritance='PARENT', owned_ranges=('B2:B4',), excluded_ranges=()),), owned_ranges=('B2:B4',), excluded_ranges=()),))
industry_code = None, company_id = 1, supersedes_version_id = None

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
>           raise ValueError("TEMPLATE_DEFINITION_INVALID")
E           ValueError: TEMPLATE_DEFINITION_INVALID

src\ingestion\excel\template_repository.py:353: ValueError
_______________________ test_historical_v9_direct_sql_cross_node_span_guards_are_behavioral ________________________

historical_catalog_session = (<sqlalchemy.orm.session.Session object at 0x000001CBAD1AFB30>, 1)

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

            # The same coordinates in a different template version are independent.
            approval_ref = "approval-historical-cross-node-v1"
            identity = f"template-test:1:{definition.template_sha256}"
            scope = {"industry_code": "BANK",
                "report_type_id": "PERIODIC_FINANCIAL", "template_id": "template-test",
                "template_version": "1", "template_sha256": definition.template_sha256.lower()}
            session.add(CanonicalApproval(approval_ref=approval_ref, approval_kind="template",
                external_identity=identity,
                scope_json=json.dumps(scope, sort_keys=True, separators=(",", ":")),
                is_active=True))
            session.flush()
>           TemplateLifecycleService(session).approve(version.template_version_id,
                actor="test-operator", approval_ref=approval_ref,
                company_external_id="company-test-historical")

src\tests\test_template_catalog_repository.py:922:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\ingestion\excel\template_lifecycle.py:30: in approve
    if template_definition_diagnostics(self.repository._load_definition(row)):
                                       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <src.ingestion.excel.template_repository.TemplateCatalogRepository object at 0x000001CBAD167FE0>
version = <src.models.template_catalog.CompanyTableTemplateVersion object at 0x000001CBAD0D97C0>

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
                    node.title_search_range, headers, partitions, role_ranges["BODY"], role_ranges["EXCLUSION"]))
        definition = TemplateVersion(version.template_id, version.version_label,
            version.status == "APPROVED" or version.approved_at is not None,
            version.source_workbook_sha256, worksheet.sample_name, worksheet.sample_ordinal, tuple(rules))
        if (not rules
                or normalize_sha256(definition.template_sha256) is None
                or normalize_sha256(definition.template_sha256) != normalize_sha256(version.template_sha256)):
>           raise TemplateResolutionError("TEMPLATE_CATALOG_INCOMPATIBLE")
E           src.ingestion.excel.template_catalog.TemplateResolutionError: TEMPLATE_CATALOG_INCOMPATIBLE

src\ingestion\excel\template_repository.py:338: TemplateResolutionError
________________ test_historical_v9_combined_slot_identity_mutation_is_rejected_with_inherited_span ________________

historical_catalog_session = (<sqlalchemy.orm.session.Session object at 0x000001CBAD1FEE40>, 1)

    def test_historical_v9_combined_slot_identity_mutation_is_rejected_with_inherited_span(
        historical_catalog_session,
    ):
        session, company_id = historical_catalog_session
        definition = TemplateVersion("template-test", "1", False, "a" * 64, "Annual", 1,
            (TableRule("income", "A1", "Income", "A1:B4",
                header_cells=(("B1", "Amount"),), owned_ranges=("B2:B4",),
                partitions=(PartitionRule("detail", "A2", "Detail", "A2:B4",
                    header_inheritance="PARENT", owned_ranges=("B2:B4",)),)),))
        with session.begin_nested():
>           version = TemplateCatalogRepository(session).create_draft(
                template_id="template-test", company_id=company_id,
                report_type_id="PERIODIC_FINANCIAL", version_label="1",
                source_workbook_sha256=definition.source_workbook_sha256,
                actor="test-operator", definition=definition)

src\tests\test_template_catalog_repository.py:948:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <src.ingestion.excel.template_repository.TemplateCatalogRepository object at 0x000001CBAD1666C0>
template_id = 'template-test', report_type_id = 'PERIODIC_FINANCIAL', version_label = '1'
source_workbook_sha256 = 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', actor = 'test-operator'
definition = TemplateVersion(template_id='template-test', version='1', approved=False, source_workbook_sha256='aaaaaaaaaaaaaaaaaaaa...r_inheritance='PARENT', owned_ranges=('B2:B4',), excluded_ranges=()),), owned_ranges=('B2:B4',), excluded_ranges=()),))
industry_code = None, company_id = 1, supersedes_version_id = None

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
>           raise ValueError("TEMPLATE_DEFINITION_INVALID")
E           ValueError: TEMPLATE_DEFINITION_INVALID

src\ingestion\excel\template_repository.py:353: ValueError
============================================= short test summary info ==============================================
FAILED src/tests/test_template_catalog_repository.py::test_inherited_child_references_parent_slots_without_copying - ValueError: TEMPLATE_DEFINITION_INVALID
FAILED src/tests/test_template_catalog_repository.py::test_extraction_spans_resolve_inherited_parent_slot - ValueError: TEMPLATE_DEFINITION_INVALID
FAILED src/tests/test_template_catalog_repository.py::test_historical_v9_lineage_enforces_span_mutation_guards - ValueError: TEMPLATE_DEFINITION_INVALID
FAILED src/tests/test_template_catalog_repository.py::test_historical_v9_direct_sql_cross_node_span_guards_are_behavioral - src.ingestion.excel.template_catalog.TemplateResolutionError: TEMPLATE_CATALOG_INCOMPATIBLE
FAILED src/tests/test_template_catalog_repository.py::test_historical_v9_combined_slot_identity_mutation_is_rejected_with_inherited_span - ValueError: TEMPLATE_DEFINITION_INVALID
5 failed, 19 passed in 9.73s




کار DB-ING-007 انجام شد. فایل اکسل فقط‌خواندنی بررسی شد و هش آن با مقدار مورد انتظار برابر بود.

- [گزارش Markdown](D:/winprojects/analyzer/database/reports/DB_ING_007_PARSIAN_CURRENT_WORKBOOK_ROW_AXIS_AND_UNIT_EXTRACTION.md)
- [استخراج کامل JSON](D:/winprojects/analyzer/database/reports/parsian_current_workbook_row_axis_and_unit_extraction.json)

استخراج شامل ۲۱۸ برچسب ردیف، ۴۹ سلول حاوی شواهد واحد یا سنجه، و هر ۴۵۹ سلول خاکستری است که به مسیر برچسب ردیف و هدر پیوند داده شدند. ۸۹ سلول خالی با مقدار خام خالی حفظ شدند؛ ۴ مورد unresolved ثبت شد. JSON معتبر است. نگاشت معنایی کامل نشده، وضعیت candidate حفظ شده و Tasks 016 و 033 همچنان PARTIAL هستند. `reply.md` و workbook تغییر نکردند؛ Git، تست، برنامهٔ پروژه، migration یا عملیات پایگاه‌داده اجرا نشد.