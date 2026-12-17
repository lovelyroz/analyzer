(analyzer) PS D:\winprojects\analyzer> pytest src/tests/test_task017_model_constraints.py -q
................F..                                                                                              [100%]
====================================================== FAILURES =======================================================
________________________ test_migration_four_rejects_multiple_current_versions_without_repair _________________________

db = Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-245\test_migration_four_rejects_mu0\constraints.sqlite)

    def test_migration_four_rejects_multiple_current_versions_without_repair(db):
        Base.metadata.create_all(db)
        with db.begin() as c:
            c.execute(text("INSERT INTO industries (industry_code, industry_name) VALUES ('I','Industry')"))
            c.execute(text("INSERT INTO companies (ticker, company_name, industry_id, status, is_active) VALUES ('T','Test',1,'ACTIVE',1)"))
            c.execute(text("INSERT INTO financial_periods (company_id,period_type,start_date,end_date,fiscal_year,months_length,is_ytd) VALUES (1,'QUARTER','2024-01-01','2024-03-31',1403,3,0)"))
            c.execute(text("INSERT INTO reports (company_id,report_type,title,financial_period_id,is_correction) VALUES (1,'Q','Q',1,0)"))
            c.execute(text("DROP INDEX uq_report_current_version"))
            c.execute(text("INSERT INTO report_versions (report_id,version_number,publication_datetime,is_current_version,is_restated) VALUES (1,1,'2024-04-01',1,0),(1,2,'2024-05-01',1,0)"))
            c.execute(text("CREATE TABLE schema_migrations (version INTEGER PRIMARY KEY, name VARCHAR(200) NOT NULL, applied_at DATETIME NOT NULL)"))
            for n in range(1, 4):
                c.execute(text("INSERT INTO schema_migrations VALUES (:n,:name,'2024-01-01')"), {"n": n, "name": f"v{n}"})
>       with pytest.raises(RuntimeError, match="multiple current"):
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E       AssertionError: Regex pattern did not match.
E         Expected regex: 'multiple current'
E         Actual message: 'MIGRATION_HISTORY_NOT_EXACT_PREFIX: unexpected migration identity at version 1; refusing to apply any migration.'

src\tests\test_task017_model_constraints.py:278: AssertionError
=============================================== short test summary info ===============================================
FAILED src/tests/test_task017_model_constraints.py::test_migration_four_rejects_multiple_current_versions_without_repair - AssertionError: Regex pattern did not match.
1 failed, 18 passed in 3.95s