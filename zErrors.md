(analyzer) PS D:\winprojects\analyzer> .\.venv\Scripts\python.exe -m pytest src\tests\test_historical_v9_recovery_lineage.py src\tests\test_template_catalog_repository.py src\tests\test_migration_12_constraints.py
================================================= test session starts =================================================
platform win32 -- Python 3.12.9, pytest-9.1.1, pluggy-1.6.0
rootdir: D:\winprojects\analyzer
configfile: pytest.ini
collected 46 items

src\tests\test_historical_v9_recovery_lineage.py ....                                                            [  8%]
src\tests\test_template_catalog_repository.py .......FF.                                                         [ 30%]
src\tests\test_migration_12_constraints.py ...............................F                                      [100%]

====================================================== FAILURES =======================================================
_____________________________ test_extraction_spans_validate_overlap_body_and_local_slot ______________________________

catalog_session = (<sqlalchemy.orm.session.Session object at 0x00000180CD5FE4B0>, 1)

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
>           with pytest.raises(TemplateResolutionError, match="TEMPLATE_SPAN_SLOT_INVALID"):
                 ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E           AssertionError: Regex pattern did not match.
E             Expected regex: 'TEMPLATE_SPAN_SLOT_INVALID'
E             Actual message: 'TEMPLATE_SPAN_BODY_INVALID'

src\tests\test_template_catalog_repository.py:271: AssertionError
_________________________________ test_extraction_spans_resolve_inherited_parent_slot _________________________________

catalog_session = (<sqlalchemy.orm.session.Session object at 0x00000180CD663560>, 1)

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
            repository = TemplateCatalogRepository(session)
            repository.add_extraction_span(node_id=child.node_id, source_column_index=2,
                start_row=2, end_row=4, span_order=1)
>           with pytest.raises(TemplateResolutionError, match="TEMPLATE_SPAN_SLOT_INVALID"):
                 ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E           AssertionError: Regex pattern did not match.
E             Expected regex: 'TEMPLATE_SPAN_SLOT_INVALID'
E             Actual message: 'TEMPLATE_SPAN_BODY_INVALID'

src\tests\test_template_catalog_repository.py:321: AssertionError
_________________________ test_migration12_is_idempotent_and_preserves_prior_rows_and_schema __________________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-169/test_migration12_is_idempotent0')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x00000180CD83D310>

    def test_migration12_is_idempotent_and_preserves_prior_rows_and_schema(tmp_path, monkeypatch):
        engine = create_engine(f"sqlite:///{tmp_path / 'preservation.sqlite'}")
        migrations = _migration_prefix(monkeypatch, 11)
        assert MigrationRunner(engine).upgrade() == 11
        with engine.begin() as connection:
            connection.execute(text(
                "INSERT INTO market_daily(company_id,jalali_year,jalali_month,jalali_day) VALUES (601,1404,1,1)"
            ))
            before_objects = dict(connection.execute(text(
                "SELECT type || ':' || name, sql FROM sqlite_master "
                "WHERE sql IS NOT NULL AND name NOT LIKE 'sqlite_%'"
            )).all())
        monkeypatch.setattr(migration_runner, "_migration_list", lambda: migrations)
        assert MigrationRunner(engine).upgrade() == 14
        assert MigrationRunner(engine).upgrade() == 14
        with engine.connect() as connection:
            assert connection.execute(text("SELECT COUNT(*) FROM market_daily WHERE company_id=601")).scalar_one() == 1
>           assert connection.execute(text("SELECT version FROM schema_migrations ORDER BY version")).scalars().all() == list(range(1, 14))
E           assert [1, 2, 3, 4, 5, 6, ...] == [1, 2, 3, 4, 5, 6, ...]
E
E             Left contains one more item: 14
E             Use -v to get more diff

src\tests\test_migration_12_constraints.py:234: AssertionError
=============================================== short test summary info ===============================================
FAILED src/tests/test_template_catalog_repository.py::test_extraction_spans_validate_overlap_body_and_local_slot - AssertionError: Regex pattern did not match.
FAILED src/tests/test_template_catalog_repository.py::test_extraction_spans_resolve_inherited_parent_slot - AssertionError: Regex pattern did not match.
FAILED src/tests/test_migration_12_constraints.py::test_migration12_is_idempotent_and_preserves_prior_rows_and_schema - assert [1, 2, 3, 4, 5, 6, ...] == [1, 2, 3, 4, 5, 6, ...]
============================================ 3 failed, 43 passed in 14.29s ==