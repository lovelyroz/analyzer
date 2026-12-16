(analyzer) PS D:\winprojects\analyzer> .\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_w4_clean_lineage_rebuild src\tests\test_template_catalog_repository.py -k clean_lineage_runs_scope_rebuild_with_data_and_custom_schema_objects
F                                                                                                                [100%]
====================================================== FAILURES =======================================================
______________________ test_clean_lineage_runs_scope_rebuild_with_data_and_custom_schema_objects ______________________

tmp_path = WindowsPath('D:/winprojects/analyzer/.pytest_w4_clean_lineage_rebuild/test_clean_lineage_runs_scope_0')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x00000206E5C06FF0>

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
        assert runner.upgrade() == 19
        assert runner.upgrade() == 19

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

>       assert tuple(root) == (
            "COMPANY", company_id, None, "PERIODIC_FINANCIAL", "after-v17"
        )
E       AssertionError: assert ('COMPANY', 1... 'before-v17') == ('COMPANY', 1..., 'after-v17')
E
E         At index 4 diff: 'before-v17' != 'after-v17'
E         Use -v to get more diff

src\tests\test_template_catalog_repository.py:1350: AssertionError
=============================================== short test summary info ===============================================
FAILED src/tests/test_template_catalog_repository.py::test_clean_lineage_runs_scope_rebuild_with_data_and_custom_schema_objects - AssertionError: assert ('COMPANY', 1... 'before-v17') == ('COMPANY', 1..., 'after-v17')
1 failed, 28 deselected in 35.88s