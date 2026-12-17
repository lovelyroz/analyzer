(analyzer) PS D:\winprojects\analyzer> pytest src/tests/test_migration_connection_transactions.py src/tests/test_historical_v9_recovery_lineage.py src/tests/test_template_catalog_repository.py src/tests/test_schema_integrity_parity.py src/tests/test_stage1_database_integrity.py -q
.........FF.............................................................................................         [100%]
====================================================== FAILURES =======================================================
___________________ test_shared_bank_scope_migration_rebuilds_legacy_root_and_preserves_version_fk ____________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-242/test_shared_bank_scope_migrati0')

    def test_shared_bank_scope_migration_rebuilds_legacy_root_and_preserves_version_fk(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'legacy_template_scope.sqlite'}")
        assert MigrationRunner(engine).upgrade() == 19
        with engine.connect() as connection:
            connection.exec_driver_sql("PRAGMA foreign_keys=OFF")
            connection.commit()
            connection.exec_driver_sql("BEGIN IMMEDIATE")
            connection.exec_driver_sql(
                "INSERT INTO industries(industry_code,industry_name) VALUES ('BANK','Bank')"
            )
            connection.exec_driver_sql(
                "INSERT INTO companies(ticker,company_name,industry_id,codal_symbol,status,is_active) "
                "VALUES ('LEGACY','Legacy Bank',1,'legacy-bank','ACTIVE',1)"
            )
            connection.exec_driver_sql(
                "INSERT INTO companies(ticker,company_name,industry_id,codal_symbol,status,is_active) "
                "VALUES ('LEGACY2','Second Legacy Bank',1,'legacy-bank-2','ACTIVE',1)"
            )
            connection.exec_driver_sql("CREATE TABLE template_scope_audit (template_id TEXT NOT NULL)")
            connection.exec_driver_sql("DROP TABLE company_table_template")
            connection.exec_driver_sql(
                "CREATE TABLE company_table_template ("
                "template_id VARCHAR(200) NOT NULL PRIMARY KEY, "
                "company_id INTEGER NOT NULL, report_type_id VARCHAR(40) NOT NULL, "
                "created_at DATETIME NOT NULL, created_by VARCHAR(200) NOT NULL, "
                "CONSTRAINT uq_company_template_report_type UNIQUE(company_id,report_type_id), "
                "CONSTRAINT chk_template_id_nonempty CHECK(length(trim(template_id))>0), "
                "FOREIGN KEY(company_id) REFERENCES companies(company_id) ON DELETE RESTRICT, "
                "FOREIGN KEY(report_type_id) REFERENCES canonical_report_types(report_type_id) ON DELETE RESTRICT)"
            )
            connection.exec_driver_sql(
                "INSERT INTO company_table_template VALUES "
                "('legacy-company-template',1,'PERIODIC_FINANCIAL','2026-01-01 00:00:00','legacy-test')"
            )
            connection.exec_driver_sql(
                "CREATE INDEX ix_custom_template_created_by "
                "ON company_table_template(created_by)"
            )
            connection.exec_driver_sql(
                "CREATE TRIGGER trg_custom_template_audit AFTER INSERT ON company_table_template "
                "BEGIN INSERT INTO template_scope_audit(template_id) VALUES (NEW.template_id); END"
            )
            connection.exec_driver_sql(
                "INSERT INTO company_table_template_version "
                "(template_id,version_number,version_label,status,source_workbook_sha256,template_sha256,"
                "template_schema_version,created_at,created_by) "
                "VALUES ('legacy-company-template',1,'1','DRAFT',:source,:template,1,"
                "'2026-01-01 00:00:00','legacy-test')",
                {"source": "a" * 64, "template": "b" * 64},
            )
            connection.commit()
            connection.exec_driver_sql("PRAGMA foreign_keys=ON")
            connection.commit()

>       migration_runner._apply_shared_bank_template_scope(engine)
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E       AttributeError: module 'src.migrations.runner' has no attribute '_apply_shared_bank_template_scope'. Did you mean: '_apply_shared_bank_template_scope_connection'?

src\tests\test_template_catalog_repository.py:191: AttributeError
____________________ test_shared_bank_scope_migration_rolls_back_when_custom_trigger_restore_fails ____________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-242/test_shared_bank_scope_migrati1')

    def test_shared_bank_scope_migration_rolls_back_when_custom_trigger_restore_fails(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'legacy_template_scope_rollback.sqlite'}")
        assert MigrationRunner(engine).upgrade() == 19
        with engine.connect() as connection:
            connection.exec_driver_sql("PRAGMA foreign_keys=OFF")
            connection.commit()
            connection.exec_driver_sql("BEGIN IMMEDIATE")
            connection.exec_driver_sql(
                "INSERT INTO industries(industry_code,industry_name) VALUES ('BANK','Bank')"
            )
            connection.exec_driver_sql(
                "INSERT INTO companies(ticker,company_name,industry_id,codal_symbol,status,is_active) "
                "VALUES ('ROLLBACK','Rollback Bank',1,'rollback-bank','ACTIVE',1)"
            )
            connection.exec_driver_sql("DROP TABLE company_table_template")
            connection.exec_driver_sql(
                "CREATE TABLE company_table_template ("
                "template_id VARCHAR(200) NOT NULL PRIMARY KEY, "
                "company_id INTEGER NOT NULL, report_type_id VARCHAR(40) NOT NULL, "
                "created_at DATETIME NOT NULL, created_by VARCHAR(200) NOT NULL, "
                "CONSTRAINT uq_company_template_report_type UNIQUE(company_id,report_type_id), "
                "CONSTRAINT chk_template_id_nonempty CHECK(length(trim(template_id))>0), "
                "FOREIGN KEY(company_id) REFERENCES companies(company_id) ON DELETE RESTRICT, "
                "FOREIGN KEY(report_type_id) REFERENCES canonical_report_types(report_type_id) ON DELETE RESTRICT)"
            )
            connection.exec_driver_sql(
                "INSERT INTO company_table_template VALUES "
                "('rollback-template',1,'PERIODIC_FINANCIAL','2026-01-01 00:00:00','rollback-test')"
            )
            connection.exec_driver_sql(
                "CREATE TABLE template_scope_audit (template_id TEXT NOT NULL)"
            )
            connection.exec_driver_sql(
                "CREATE TRIGGER trg_custom_template_restore_failure AFTER INSERT ON company_table_template "
                "BEGIN INSERT INTO template_scope_audit(template_id) VALUES (NEW.template_id); END"
            )
            connection.commit()
            connection.exec_driver_sql("PRAGMA foreign_keys=ON")
            connection.commit()
            # Inject a deterministic failure precisely when the migration replays
            # this preserved custom trigger, after the legacy root has been replaced.
            connection.connection.driver_connection.set_authorizer(
                lambda action, arg1, _arg2, _database, _source: (
                    sqlite3.SQLITE_DENY
                    if action == sqlite3.SQLITE_CREATE_TRIGGER
                    and arg1 == "trg_custom_template_restore_failure"
                    else sqlite3.SQLITE_OK
                )
            )

        with pytest.raises(RuntimeError, match="TEMPLATE_SCOPE_CUSTOM_SCHEMA_OBJECT_RESTORE_FAILED"):
>           migration_runner._apply_shared_bank_template_scope(engine)
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E           AttributeError: module 'src.migrations.runner' has no attribute '_apply_shared_bank_template_scope'. Did you mean: '_apply_shared_bank_template_scope_connection'?

src\tests\test_template_catalog_repository.py:277: AttributeError
=============================================== short test summary info ===============================================
FAILED src/tests/test_template_catalog_repository.py::test_shared_bank_scope_migration_rebuilds_legacy_root_and_preserves_version_fk - AttributeError: module 'src.migrations.runner' has no attribute '_apply_shared_bank_template_scope'. Did you mean: ...
FAILED src/tests/test_template_catalog_repository.py::test_shared_bank_scope_migration_rolls_back_when_custom_trigger_restore_fails - AttributeError: module 'src.migrations.runner' has no attribute '_apply_shared_bank_template_scope'. Did you mean: ...
2 failed, 102 passed in 15.13s

(analyzer) PS D:\winprojects\analyzer> pytest src/tests/test_migration_connection_transactions.py src/tests/test_template_catalog_repository.py src/tests/test_historical_v9_recovery_lineage.py src/tests/test_stage1_database_integrity.py src/tests/test_schema_integrity_parity.py -q
..FF....................................................................................................         [100%]
====================================================== FAILURES =======================================================
___________________ test_shared_bank_scope_migration_rebuilds_legacy_root_and_preserves_version_fk ____________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-243/test_shared_bank_scope_migrati0')

    def test_shared_bank_scope_migration_rebuilds_legacy_root_and_preserves_version_fk(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'legacy_template_scope.sqlite'}")
        assert MigrationRunner(engine).upgrade() == 19
        with engine.connect() as connection:
            connection.exec_driver_sql("PRAGMA foreign_keys=OFF")
            connection.commit()
            connection.exec_driver_sql("BEGIN IMMEDIATE")
            connection.exec_driver_sql(
                "INSERT INTO industries(industry_code,industry_name) VALUES ('BANK','Bank')"
            )
            connection.exec_driver_sql(
                "INSERT INTO companies(ticker,company_name,industry_id,codal_symbol,status,is_active) "
                "VALUES ('LEGACY','Legacy Bank',1,'legacy-bank','ACTIVE',1)"
            )
            connection.exec_driver_sql(
                "INSERT INTO companies(ticker,company_name,industry_id,codal_symbol,status,is_active) "
                "VALUES ('LEGACY2','Second Legacy Bank',1,'legacy-bank-2','ACTIVE',1)"
            )
            connection.exec_driver_sql("CREATE TABLE template_scope_audit (template_id TEXT NOT NULL)")
            connection.exec_driver_sql("DROP TABLE company_table_template")
            connection.exec_driver_sql(
                "CREATE TABLE company_table_template ("
                "template_id VARCHAR(200) NOT NULL PRIMARY KEY, "
                "company_id INTEGER NOT NULL, report_type_id VARCHAR(40) NOT NULL, "
                "created_at DATETIME NOT NULL, created_by VARCHAR(200) NOT NULL, "
                "CONSTRAINT uq_company_template_report_type UNIQUE(company_id,report_type_id), "
                "CONSTRAINT chk_template_id_nonempty CHECK(length(trim(template_id))>0), "
                "FOREIGN KEY(company_id) REFERENCES companies(company_id) ON DELETE RESTRICT, "
                "FOREIGN KEY(report_type_id) REFERENCES canonical_report_types(report_type_id) ON DELETE RESTRICT)"
            )
            connection.exec_driver_sql(
                "INSERT INTO company_table_template VALUES "
                "('legacy-company-template',1,'PERIODIC_FINANCIAL','2026-01-01 00:00:00','legacy-test')"
            )
            connection.exec_driver_sql(
                "CREATE INDEX ix_custom_template_created_by "
                "ON company_table_template(created_by)"
            )
            connection.exec_driver_sql(
                "CREATE TRIGGER trg_custom_template_audit AFTER INSERT ON company_table_template "
                "BEGIN INSERT INTO template_scope_audit(template_id) VALUES (NEW.template_id); END"
            )
            connection.exec_driver_sql(
                "INSERT INTO company_table_template_version "
                "(template_id,version_number,version_label,status,source_workbook_sha256,template_sha256,"
                "template_schema_version,created_at,created_by) "
                "VALUES ('legacy-company-template',1,'1','DRAFT',:source,:template,1,"
                "'2026-01-01 00:00:00','legacy-test')",
                {"source": "a" * 64, "template": "b" * 64},
            )
            connection.commit()
            connection.exec_driver_sql("PRAGMA foreign_keys=ON")
            connection.commit()

>       migration_runner._apply_shared_bank_template_scope(engine)
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E       AttributeError: module 'src.migrations.runner' has no attribute '_apply_shared_bank_template_scope'. Did you mean: '_apply_shared_bank_template_scope_connection'?

src\tests\test_template_catalog_repository.py:191: AttributeError
____________________ test_shared_bank_scope_migration_rolls_back_when_custom_trigger_restore_fails ____________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-243/test_shared_bank_scope_migrati1')

    def test_shared_bank_scope_migration_rolls_back_when_custom_trigger_restore_fails(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'legacy_template_scope_rollback.sqlite'}")
        assert MigrationRunner(engine).upgrade() == 19
        with engine.connect() as connection:
            connection.exec_driver_sql("PRAGMA foreign_keys=OFF")
            connection.commit()
            connection.exec_driver_sql("BEGIN IMMEDIATE")
            connection.exec_driver_sql(
                "INSERT INTO industries(industry_code,industry_name) VALUES ('BANK','Bank')"
            )
            connection.exec_driver_sql(
                "INSERT INTO companies(ticker,company_name,industry_id,codal_symbol,status,is_active) "
                "VALUES ('ROLLBACK','Rollback Bank',1,'rollback-bank','ACTIVE',1)"
            )
            connection.exec_driver_sql("DROP TABLE company_table_template")
            connection.exec_driver_sql(
                "CREATE TABLE company_table_template ("
                "template_id VARCHAR(200) NOT NULL PRIMARY KEY, "
                "company_id INTEGER NOT NULL, report_type_id VARCHAR(40) NOT NULL, "
                "created_at DATETIME NOT NULL, created_by VARCHAR(200) NOT NULL, "
                "CONSTRAINT uq_company_template_report_type UNIQUE(company_id,report_type_id), "
                "CONSTRAINT chk_template_id_nonempty CHECK(length(trim(template_id))>0), "
                "FOREIGN KEY(company_id) REFERENCES companies(company_id) ON DELETE RESTRICT, "
                "FOREIGN KEY(report_type_id) REFERENCES canonical_report_types(report_type_id) ON DELETE RESTRICT)"
            )
            connection.exec_driver_sql(
                "INSERT INTO company_table_template VALUES "
                "('rollback-template',1,'PERIODIC_FINANCIAL','2026-01-01 00:00:00','rollback-test')"
            )
            connection.exec_driver_sql(
                "CREATE TABLE template_scope_audit (template_id TEXT NOT NULL)"
            )
            connection.exec_driver_sql(
                "CREATE TRIGGER trg_custom_template_restore_failure AFTER INSERT ON company_table_template "
                "BEGIN INSERT INTO template_scope_audit(template_id) VALUES (NEW.template_id); END"
            )
            connection.commit()
            connection.exec_driver_sql("PRAGMA foreign_keys=ON")
            connection.commit()
            # Inject a deterministic failure precisely when the migration replays
            # this preserved custom trigger, after the legacy root has been replaced.
            connection.connection.driver_connection.set_authorizer(
                lambda action, arg1, _arg2, _database, _source: (
                    sqlite3.SQLITE_DENY
                    if action == sqlite3.SQLITE_CREATE_TRIGGER
                    and arg1 == "trg_custom_template_restore_failure"
                    else sqlite3.SQLITE_OK
                )
            )

        with pytest.raises(RuntimeError, match="TEMPLATE_SCOPE_CUSTOM_SCHEMA_OBJECT_RESTORE_FAILED"):
>           migration_runner._apply_shared_bank_template_scope(engine)
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E           AttributeError: module 'src.migrations.runner' has no attribute '_apply_shared_bank_template_scope'. Did you mean: '_apply_shared_bank_template_scope_connection'?

src\tests\test_template_catalog_repository.py:277: AttributeError
=============================================== short test summary info ===============================================
FAILED src/tests/test_template_catalog_repository.py::test_shared_bank_scope_migration_rebuilds_legacy_root_and_preserves_version_fk - AttributeError: module 'src.migrations.runner' has no attribute '_apply_shared_bank_template_scope'. Did you mean: ...
FAILED src/tests/test_template_catalog_repository.py::test_shared_bank_scope_migration_rolls_back_when_custom_trigger_restore_fails - AttributeError: module 'src.migrations.runner' has no attribute '_apply_shared_bank_template_scope'. Did you mean: ...
2 failed, 102 passed in 14.21s