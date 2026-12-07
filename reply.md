               raise RuntimeError("TEMPLATE_CATALOG_SCHEMA_INCOMPLETE")

            if not {"scope_type", "industry_code"}.issubset(columns):
                reserved = cursor.execute(
                    "SELECT 1 FROM sqlite_master WHERE name='company_table_template__scope_new' LIMIT 1"
                ).fetchone()
                if reserved:
                    raise RuntimeError("TEMPLATE_SCOPE_RESERVED_TEMPORARY_NAME")
                invalid = cursor.execute(
                    "SELECT 1 FROM company_table_template WHERE company_id IS NULL "
                    "OR report_type_id NOT IN ('MONTHLY_ACTIVITY','PERIODIC_FINANCIAL') LIMIT 1"
                ).fetchone()
                if invalid:
                    raise RuntimeError("TEMPLATE_SCOPE_LEGACY_ROW_INVALID")
                cursor.execute(
                    "CREATE TABLE company_table_template__scope_new ("
                    "template_id VARCHAR(200) NOT NULL PRIMARY KEY, "
                    "scope_type VARCHAR(12) NOT NULL DEFAULT 'COMPANY', "
                    "company_id INTEGER NULL, industry_code VARCHAR(50) NULL, "
                    "report_type_id VARCHAR(40) NOT NULL, created_at DATETIME NOT NULL, "
                    "created_by VARCHAR(200) NOT NULL, "
                    "CONSTRAINT chk_company_template_scope CHECK ("
                    "(scope_type='COMPANY' AND company_id IS NOT NULL AND industry_code IS NULL) OR "
                    "(scope_type='INDUSTRY' AND company_id IS NULL AND industry_code='BANK')), "
                    "CONSTRAINT chk_template_id_nonempty CHECK (length(trim(template_id)) > 0), "
                    "FOREIGN KEY(company_id) REFERENCES companies(company_id) ON DELETE RESTRICT, "
                    "FOREIGN KEY(industry_code) REFERENCES industries(industry_code) ON DELETE RESTRICT, "
                    "FOREIGN KEY(report_type_id) REFERENCES canonical_report_types(report_type_id) ON DELETE RESTRICT)"
                )
                cursor.execute(
                    "INSERT INTO company_table_template__scope_new "
                    "(template_id,scope_type,company_id,industry_code,report_type_id,created_at,created_by) "
                    "SELECT template_id,'COMPANY',company_id,NULL,report_type_id,created_at,created_by "
                    "FROM company_table_template"
                )
                cursor.execute("DROP TABLE company_table_template")
                cursor.execute(
                    "ALTER TABLE company_table_template__scope_new RENAME TO company_table_template"
                )

            invalid_scope = cursor.execute(
                "SELECT 1 FROM company_table_template WHERE NOT ("
                "(scope_type='COMPANY' AND company_id IS NOT NULL AND industry_code IS NULL) OR "
                "(scope_type='INDUSTRY' AND company_id IS NULL AND industry_code='BANK')) LIMIT 1"
            ).fetchone()
            if invalid_scope:
                raise RuntimeError("TEMPLATE_SCOPE_EXISTING_ROW_INVALID")

            cursor.execute(
                "CREATE UNIQUE INDEX IF NOT EXISTS uq_company_template_report_type "
                "ON company_table_template(company_id,report_type_id) WHERE scope_type='COMPANY'"
            )
            cursor.execute(
                "CREATE UNIQUE INDEX IF NOT EXISTS uq_industry_template_report_type "
                "ON company_table_template(industry_code,report_type_id) WHERE scope_type='INDUSTRY'"
            )
            cursor.execute("DROP TRIGGER IF EXISTS trg_template_identity_immutable")
            cursor.execute("DROP TRIGGER IF EXISTS trg_template_identity_delete_guard")
            cursor.execute("DROP TRIGGER IF EXISTS trg_template_version_approval_guard")
            cursor.execute(
                "CREATE TRIGGER trg_template_identity_immutable BEFORE UPDATE ON company_table_template "
                "BEGIN SELECT RAISE(ABORT,'TEMPLATE_IDENTITY_IMMUTABLE'); END"
            )
            cursor.execute(
                "CREATE TRIGGER trg_template_identity_delete_guard BEFORE DELETE ON company_table_template "
                "BEGIN SELECT RAISE(ABORT,'TEMPLATE_IDENTITY_IMMUTABLE'); END"
            )
>           cursor.execute(
                "CREATE TRIGGER trg_template_version_approval_guard "
                "BEFORE UPDATE ON company_table_template_version "
                "WHEN OLD.status='DRAFT' AND NEW.status='APPROVED' AND NOT EXISTS ("
                "SELECT 1 FROM canonical_approvals a "
                "JOIN company_table_template t ON t.template_id=NEW.template_id "
                "WHERE a.approval_ref=NEW.approval_ref AND a.approval_kind='template' AND a.is_active=1 "
                "AND a.external_identity=(NEW.template_id || ':' || NEW.version_label || ':' || NEW.template_sha256) "
                "AND json_extract(a.scope_json,'$.report_type_id')=t.report_type_id "
                "AND json_extract(a.scope_json,'$.template_id')=NEW.template_id "
                "AND json_extract(a.scope_json,'$.template_version')=NEW.version_label "
                "AND lower(json_extract(a.scope_json,'$.template_sha256'))=lower(NEW.template_sha256) "
                "AND ((t.scope_type='COMPANY' AND EXISTS ("
                "SELECT 1 FROM canonical_identity_bindings b "
                "WHERE b.internal_id=t.company_id AND b.identity_kind='company' AND b.is_active=1 "
                "AND json_extract(a.scope_json,'$.company_id')=b.external_identity)) "
                "OR (t.scope_type='INDUSTRY' AND "
                "json_extract(a.scope_json,'$.industry_code')=t.industry_code AND EXISTS ("
                "SELECT 1 FROM canonical_identity_bindings ib "
                "JOIN canonical_approvals ia ON ia.approval_ref=ib.approval_ref "
                "JOIN industries i ON i.industry_id=ib.internal_id "
                "WHERE ib.identity_kind='industry' AND ib.external_identity=t.industry_code "
                "AND i.industry_code=t.industry_code AND ib.is_active=1 "
                "AND ia.approval_kind='industry' AND ia.external_identity=t.industry_code "
                "AND ia.is_active=1 AND ia.scope_json='{}'))) "
                "BEGIN SELECT RAISE(ABORT,'TEMPLATE_APPROVAL_INVALID'); END"
            )
E           sqlite3.OperationalError: near "BEGIN": syntax error

src\migrations\runner.py:849: OperationalError
____________________ ERROR at setup of test_historical_v9_lineage_enforces_span_mutation_guards ____________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-186/test_historical_v9_lineage_enf0')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001D035C3CA40>

    @pytest.fixture
    def historical_catalog_session(tmp_path, monkeypatch):
        engine = create_engine(f"sqlite:///{tmp_path / 'historical_template_catalog.sqlite'}")
        migrations = tuple(migration_runner._migration_list())
        monkeypatch.setattr(migration_runner, "_migration_list", lambda: migrations[:8])
        assert MigrationRunner(engine).upgrade() == 8
        with engine.begin() as connection:
            connection.execute(text(
                "INSERT INTO schema_migrations(version,name,applied_at) "
                "VALUES (9,'codal_excel_source_metadata','2026-11-07 11:15:36')"))
        monkeypatch.setattr(migration_runner, "_migration_list", lambda: migrations)
>       assert MigrationRunner(engine).upgrade() == 18
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

src\tests\test_template_catalog_repository.py:110:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\migrations\runner.py:1187: in upgrade
    migration.apply(self.engine)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

engine = Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-186\test_historical_v9_lineage_enf0\historical_template_catalog.sqlite)

    def _apply_shared_bank_template_scope(engine: Engine) -> None:
        """CHANGE-017: allow one shared, industry-scoped template per BANK report type.

        Existing company-scoped roots are copied byte-for-byte in identity and remain
        attached to their historical versions. Child tables keep referencing the
        stable company_table_template table name.
        """
        if engine.dialect.name != "sqlite":
            raise RuntimeError("Shared BANK template scope migration supports SQLite only.")

        raw = engine.raw_connection()
        cursor = raw.cursor()
        try:
            cursor.execute("PRAGMA foreign_keys=OFF")
            cursor.execute("BEGIN IMMEDIATE")
            tables = {row[0] for row in cursor.execute(
                "SELECT name FROM sqlite_master WHERE type='table'").fetchall()}
            if "company_table_template" not in tables:
                raise RuntimeError("TEMPLATE_CATALOG_SCHEMA_INCOMPLETE")
            columns = {row[1] for row in cursor.execute(
                "PRAGMA table_info(company_table_template)").fetchall()}
            required = {"template_id", "company_id", "report_type_id", "created_at", "created_by"}
            if not required.issubset(columns):
                raise RuntimeError("TEMPLATE_CATALOG_SCHEMA_INCOMPLETE")

            if not {"scope_type", "industry_code"}.issubset(columns):
                reserved = cursor.execute(
                    "SELECT 1 FROM sqlite_master WHERE name='company_table_template__scope_new' LIMIT 1"
                ).fetchone()
                if reserved:
                    raise RuntimeError("TEMPLATE_SCOPE_RESERVED_TEMPORARY_NAME")
                invalid = cursor.execute(
                    "SELECT 1 FROM company_table_template WHERE company_id IS NULL "
                    "OR report_type_id NOT IN ('MONTHLY_ACTIVITY','PERIODIC_FINANCIAL') LIMIT 1"
                ).fetchone()
                if invalid:
                    raise RuntimeError("TEMPLATE_SCOPE_LEGACY_ROW_INVALID")
                cursor.execute(
                    "CREATE TABLE company_table_template__scope_new ("
                    "template_id VARCHAR(200) NOT NULL PRIMARY KEY, "
                    "scope_type VARCHAR(12) NOT NULL DEFAULT 'COMPANY', "
                    "company_id INTEGER NULL, industry_code VARCHAR(50) NULL, "
                    "report_type_id VARCHAR(40) NOT NULL, created_at DATETIME NOT NULL, "
                    "created_by VARCHAR(200) NOT NULL, "
                    "CONSTRAINT chk_company_template_scope CHECK ("
                    "(scope_type='COMPANY' AND company_id IS NOT NULL AND industry_code IS NULL) OR "
                    "(scope_type='INDUSTRY' AND company_id IS NULL AND industry_code='BANK')), "
                    "CONSTRAINT chk_template_id_nonempty CHECK (length(trim(template_id)) > 0), "
                    "FOREIGN KEY(company_id) REFERENCES companies(company_id) ON DELETE RESTRICT, "
                    "FOREIGN KEY(industry_code) REFERENCES industries(industry_code) ON DELETE RESTRICT, "
                    "FOREIGN KEY(report_type_id) REFERENCES canonical_report_types(report_type_id) ON DELETE RESTRICT)"
                )
                cursor.execute(
                    "INSERT INTO company_table_template__scope_new "
                    "(template_id,scope_type,company_id,industry_code,report_type_id,created_at,created_by) "
                    "SELECT template_id,'COMPANY',company_id,NULL,report_type_id,created_at,created_by "
                    "FROM company_table_template"
                )
                cursor.execute("DROP TABLE company_table_template")
                cursor.execute(
                    "ALTER TABLE company_table_template__scope_new RENAME TO company_table_template"
                )

            invalid_scope = cursor.execute(
                "SELECT 1 FROM company_table_template WHERE NOT ("
                "(scope_type='COMPANY' AND company_id IS NOT NULL AND industry_code IS NULL) OR "
                "(scope_type='INDUSTRY' AND company_id IS NULL AND industry_code='BANK')) LIMIT 1"
            ).fetchone()
            if invalid_scope:
                raise RuntimeError("TEMPLATE_SCOPE_EXISTING_ROW_INVALID")

            cursor.execute(
                "CREATE UNIQUE INDEX IF NOT EXISTS uq_company_template_report_type "
                "ON company_table_template(company_id,report_type_id) WHERE scope_type='COMPANY'"
            )
            cursor.execute(
                "CREATE UNIQUE INDEX IF NOT EXISTS uq_industry_template_report_type "
                "ON company_table_template(industry_code,report_type_id) WHERE scope_type='INDUSTRY'"
            )
            cursor.execute("DROP TRIGGER IF EXISTS trg_template_identity_immutable")
            cursor.execute("DROP TRIGGER IF EXISTS trg_template_identity_delete_guard")
            cursor.execute("DROP TRIGGER IF EXISTS trg_template_version_approval_guard")
            cursor.execute(
                "CREATE TRIGGER trg_template_identity_immutable BEFORE UPDATE ON company_table_template "
                "BEGIN SELECT RAISE(ABORT,'TEMPLATE_IDENTITY_IMMUTABLE'); END"
            )
            cursor.execute(
                "CREATE TRIGGER trg_template_identity_delete_guard BEFORE DELETE ON company_table_template "
                "BEGIN SELECT RAISE(ABORT,'TEMPLATE_IDENTITY_IMMUTABLE'); END"
            )
>           cursor.execute(
                "CREATE TRIGGER trg_template_version_approval_guard "
                "BEFORE UPDATE ON company_table_template_version "
                "WHEN OLD.status='DRAFT' AND NEW.status='APPROVED' AND NOT EXISTS ("
                "SELECT 1 FROM canonical_approvals a "
                "JOIN company_table_template t ON t.template_id=NEW.template_id "
                "WHERE a.approval_ref=NEW.approval_ref AND a.approval_kind='template' AND a.is_active=1 "
                "AND a.external_identity=(NEW.template_id || ':' || NEW.version_label || ':' || NEW.template_sha256) "
                "AND json_extract(a.scope_json,'$.report_type_id')=t.report_type_id "
                "AND json_extract(a.scope_json,'$.template_id')=NEW.template_id "
                "AND json_extract(a.scope_json,'$.template_version')=NEW.version_label "
                "AND lower(json_extract(a.scope_json,'$.template_sha256'))=lower(NEW.template_sha256) "
                "AND ((t.scope_type='COMPANY' AND EXISTS ("
                "SELECT 1 FROM canonical_identity_bindings b "
                "WHERE b.internal_id=t.company_id AND b.identity_kind='company' AND b.is_active=1 "
                "AND json_extract(a.scope_json,'$.company_id')=b.external_identity)) "
                "OR (t.scope_type='INDUSTRY' AND "
                "json_extract(a.scope_json,'$.industry_code')=t.industry_code AND EXISTS ("
                "SELECT 1 FROM canonical_identity_bindings ib "
                "JOIN canonical_approvals ia ON ia.approval_ref=ib.approval_ref "
                "JOIN industries i ON i.industry_id=ib.internal_id "
                "WHERE ib.identity_kind='industry' AND ib.external_identity=t.industry_code "
                "AND i.industry_code=t.industry_code AND ib.is_active=1 "
                "AND ia.approval_kind='industry' AND ia.external_identity=t.industry_code "
                "AND ia.is_active=1 AND ia.scope_json='{}'))) "
                "BEGIN SELECT RAISE(ABORT,'TEMPLATE_APPROVAL_INVALID'); END"
            )
E           sqlite3.OperationalError: near "BEGIN": syntax error

src\migrations\runner.py:849: OperationalError
__________________________ ERROR at setup of test_template_company_report_scope_is_unique __________________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-186/test_template_company_report_s0')

    @pytest.fixture
    def catalog_session(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'template_catalog.sqlite'}")
>       MigrationRunner(engine).upgrade()

src\tests\test_template_catalog_repository.py:40:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\migrations\runner.py:1187: in upgrade
    migration.apply(self.engine)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

engine = Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-186\test_template_company_report_s0\template_catalog.sqlite)

    def _apply_shared_bank_template_scope(engine: Engine) -> None:
        """CHANGE-017: allow one shared, industry-scoped template per BANK report type.

        Existing company-scoped roots are copied byte-for-byte in identity and remain
        attached to their historical versions. Child tables keep referencing the
        stable company_table_template table name.
        """
        if engine.dialect.name != "sqlite":
            raise RuntimeError("Shared BANK template scope migration supports SQLite only.")

        raw = engine.raw_connection()
        cursor = raw.cursor()
        try:
            cursor.execute("PRAGMA foreign_keys=OFF")
            cursor.execute("BEGIN IMMEDIATE")
            tables = {row[0] for row in cursor.execute(
                "SELECT name FROM sqlite_master WHERE type='table'").fetchall()}
            if "company_table_template" not in tables:
                raise RuntimeError("TEMPLATE_CATALOG_SCHEMA_INCOMPLETE")
            columns = {row[1] for row in cursor.execute(
                "PRAGMA table_info(company_table_template)").fetchall()}
            required = {"template_id", "company_id", "report_type_id", "created_at", "created_by"}
            if not required.issubset(columns):
                raise RuntimeError("TEMPLATE_CATALOG_SCHEMA_INCOMPLETE")

            if not {"scope_type", "industry_code"}.issubset(columns):
                reserved = cursor.execute(
                    "SELECT 1 FROM sqlite_master WHERE name='company_table_template__scope_new' LIMIT 1"
                ).fetchone()
                if reserved:
                    raise RuntimeError("TEMPLATE_SCOPE_RESERVED_TEMPORARY_NAME")
                invalid = cursor.execute(
                    "SELECT 1 FROM company_table_template WHERE company_id IS NULL "
                    "OR report_type_id NOT IN ('MONTHLY_ACTIVITY','PERIODIC_FINANCIAL') LIMIT 1"
                ).fetchone()
                if invalid:
                    raise RuntimeError("TEMPLATE_SCOPE_LEGACY_ROW_INVALID")
                cursor.execute(
                    "CREATE TABLE company_table_template__scope_new ("
                    "template_id VARCHAR(200) NOT NULL PRIMARY KEY, "
                    "scope_type VARCHAR(12) NOT NULL DEFAULT 'COMPANY', "
                    "company_id INTEGER NULL, industry_code VARCHAR(50) NULL, "
                    "report_type_id VARCHAR(40) NOT NULL, created_at DATETIME NOT NULL, "
                    "created_by VARCHAR(200) NOT NULL, "
                    "CONSTRAINT chk_company_template_scope CHECK ("
                    "(scope_type='COMPANY' AND company_id IS NOT NULL AND industry_code IS NULL) OR "
                    "(scope_type='INDUSTRY' AND company_id IS NULL AND industry_code='BANK')), "
                    "CONSTRAINT chk_template_id_nonempty CHECK (length(trim(template_id)) > 0), "
                    "FOREIGN KEY(company_id) REFERENCES companies(company_id) ON DELETE RESTRICT, "
                    "FOREIGN KEY(industry_code) REFERENCES industries(industry_code) ON DELETE RESTRICT, "
                    "FOREIGN KEY(report_type_id) REFERENCES canonical_report_types(report_type_id) ON DELETE RESTRICT)"
                )
                cursor.execute(
                    "INSERT INTO company_table_template__scope_new "
                    "(template_id,scope_type,company_id,industry_code,report_type_id,created_at,created_by) "
                    "SELECT template_id,'COMPANY',company_id,NULL,report_type_id,created_at,created_by "
                    "FROM company_table_template"
                )
                cursor.execute("DROP TABLE company_table_template")
                cursor.execute(
                    "ALTER TABLE company_table_template__scope_new RENAME TO company_table_template"
                )

            invalid_scope = cursor.execute(
                "SELECT 1 FROM company_table_template WHERE NOT ("
                "(scope_type='COMPANY' AND company_id IS NOT NULL AND industry_code IS NULL) OR "
                "(scope_type='INDUSTRY' AND company_id IS NULL AND industry_code='BANK')) LIMIT 1"
            ).fetchone()
            if invalid_scope:
                raise RuntimeError("TEMPLATE_SCOPE_EXISTING_ROW_INVALID")

            cursor.execute(
                "CREATE UNIQUE INDEX IF NOT EXISTS uq_company_template_report_type "
                "ON company_table_template(company_id,report_type_id) WHERE scope_type='COMPANY'"
            )
            cursor.execute(
                "CREATE UNIQUE INDEX IF NOT EXISTS uq_industry_template_report_type "
                "ON company_table_template(industry_code,report_type_id) WHERE scope_type='INDUSTRY'"
            )
            cursor.execute("DROP TRIGGER IF EXISTS trg_template_identity_immutable")
            cursor.execute("DROP TRIGGER IF EXISTS trg_template_identity_delete_guard")
            cursor.execute("DROP TRIGGER IF EXISTS trg_template_version_approval_guard")
            cursor.execute(
                "CREATE TRIGGER trg_template_identity_immutable BEFORE UPDATE ON company_table_template "
                "BEGIN SELECT RAISE(ABORT,'TEMPLATE_IDENTITY_IMMUTABLE'); END"
            )
            cursor.execute(
                "CREATE TRIGGER trg_template_identity_delete_guard BEFORE DELETE ON company_table_template "
                "BEGIN SELECT RAISE(ABORT,'TEMPLATE_IDENTITY_IMMUTABLE'); END"
            )
>           cursor.execute(
                "CREATE TRIGGER trg_template_version_approval_guard "
                "BEFORE UPDATE ON company_table_template_version "
                "WHEN OLD.status='DRAFT' AND NEW.status='APPROVED' AND NOT EXISTS ("
                "SELECT 1 FROM canonical_approvals a "
                "JOIN company_table_template t ON t.template_id=NEW.template_id "
                "WHERE a.approval_ref=NEW.approval_ref AND a.approval_kind='template' AND a.is_active=1 "
                "AND a.external_identity=(NEW.template_id || ':' || NEW.version_label || ':' || NEW.template_sha256) "
                "AND json_extract(a.scope_json,'$.report_type_id')=t.report_type_id "
                "AND json_extract(a.scope_json,'$.template_id')=NEW.template_id "
                "AND json_extract(a.scope_json,'$.template_version')=NEW.version_label "
                "AND lower(json_extract(a.scope_json,'$.template_sha256'))=lower(NEW.template_sha256) "
                "AND ((t.scope_type='COMPANY' AND EXISTS ("
                "SELECT 1 FROM canonical_identity_bindings b "
                "WHERE b.internal_id=t.company_id AND b.identity_kind='company' AND b.is_active=1 "
                "AND json_extract(a.scope_json,'$.company_id')=b.external_identity)) "
                "OR (t.scope_type='INDUSTRY' AND "
                "json_extract(a.scope_json,'$.industry_code')=t.industry_code AND EXISTS ("
                "SELECT 1 FROM canonical_identity_bindings ib "
                "JOIN canonical_approvals ia ON ia.approval_ref=ib.approval_ref "
                "JOIN industries i ON i.industry_id=ib.internal_id "
                "WHERE ib.identity_kind='industry' AND ib.external_identity=t.industry_code "
                "AND i.industry_code=t.industry_code AND ib.is_active=1 "
                "AND ia.approval_kind='industry' AND ia.external_identity=t.industry_code "
                "AND ia.is_active=1 AND ia.scope_json='{}'))) "
                "BEGIN SELECT RAISE(ABORT,'TEMPLATE_APPROVAL_INVALID'); END"
            )
E           sqlite3.OperationalError: near "BEGIN": syntax error

src\migrations\runner.py:849: OperationalError
______________ ERROR at setup of test_historical_v9_direct_sql_cross_node_span_guards_are_behavioral _______________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-186/test_historical_v9_direct_sql_0')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001D0343F2360>

    @pytest.fixture
    def historical_catalog_session(tmp_path, monkeypatch):
        engine = create_engine(f"sqlite:///{tmp_path / 'historical_template_catalog.sqlite'}")
        migrations = tuple(migration_runner._migration_list())
        monkeypatch.setattr(migration_runner, "_migration_list", lambda: migrations[:8])
        assert MigrationRunner(engine).upgrade() == 8
        with engine.begin() as connection:
            connection.execute(text(
                "INSERT INTO schema_migrations(version,name,applied_at) "
                "VALUES (9,'codal_excel_source_metadata','2026-11-07 11:15:36')"))
        monkeypatch.setattr(migration_runner, "_migration_list", lambda: migrations)
>       assert MigrationRunner(engine).upgrade() == 18
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

src\tests\test_template_catalog_repository.py:110:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\migrations\runner.py:1187: in upgrade
    migration.apply(self.engine)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

engine = Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-186\test_historical_v9_direct_sql_0\historical_template_catalog.sqlite)

    def _apply_shared_bank_template_scope(engine: Engine) -> None:
        """CHANGE-017: allow one shared, industry-scoped template per BANK report type.

        Existing company-scoped roots are copied byte-for-byte in identity and remain
        attached to their historical versions. Child tables keep referencing the
        stable company_table_template table name.
        """
        if engine.dialect.name != "sqlite":
            raise RuntimeError("Shared BANK template scope migration supports SQLite only.")

        raw = engine.raw_connection()
        cursor = raw.cursor()
        try:
            cursor.execute("PRAGMA foreign_keys=OFF")
            cursor.execute("BEGIN IMMEDIATE")
            tables = {row[0] for row in cursor.execute(
                "SELECT name FROM sqlite_master WHERE type='table'").fetchall()}
            if "company_table_template" not in tables:
                raise RuntimeError("TEMPLATE_CATALOG_SCHEMA_INCOMPLETE")
            columns = {row[1] for row in cursor.execute(
                "PRAGMA table_info(company_table_template)").fetchall()}
            required = {"template_id", "company_id", "report_type_id", "created_at", "created_by"}
            if not required.issubset(columns):
                raise RuntimeError("TEMPLATE_CATALOG_SCHEMA_INCOMPLETE")

            if not {"scope_type", "industry_code"}.issubset(columns):
                reserved = cursor.execute(
                    "SELECT 1 FROM sqlite_master WHERE name='company_table_template__scope_new' LIMIT 1"
                ).fetchone()
                if reserved:
                    raise RuntimeError("TEMPLATE_SCOPE_RESERVED_TEMPORARY_NAME")
                invalid = cursor.execute(
                    "SELECT 1 FROM company_table_template WHERE company_id IS NULL "
                    "OR report_type_id NOT IN ('MONTHLY_ACTIVITY','PERIODIC_FINANCIAL') LIMIT 1"
                ).fetchone()
                if invalid:
                    raise RuntimeError("TEMPLATE_SCOPE_LEGACY_ROW_INVALID")
                cursor.execute(
                    "CREATE TABLE company_table_template__scope_new ("
                    "template_id VARCHAR(200) NOT NULL PRIMARY KEY, "
                    "scope_type VARCHAR(12) NOT NULL DEFAULT 'COMPANY', "
                    "company_id INTEGER NULL, industry_code VARCHAR(50) NULL, "
                    "report_type_id VARCHAR(40) NOT NULL, created_at DATETIME NOT NULL, "
                    "created_by VARCHAR(200) NOT NULL, "
                    "CONSTRAINT chk_company_template_scope CHECK ("
                    "(scope_type='COMPANY' AND company_id IS NOT NULL AND industry_code IS NULL) OR "
                    "(scope_type='INDUSTRY' AND company_id IS NULL AND industry_code='BANK')), "
                    "CONSTRAINT chk_template_id_nonempty CHECK (length(trim(template_id)) > 0), "
                    "FOREIGN KEY(company_id) REFERENCES companies(company_id) ON DELETE RESTRICT, "
                    "FOREIGN KEY(industry_code) REFERENCES industries(industry_code) ON DELETE RESTRICT, "
                    "FOREIGN KEY(report_type_id) REFERENCES canonical_report_types(report_type_id) ON DELETE RESTRICT)"
                )
                cursor.execute(
                    "INSERT INTO company_table_template__scope_new "
                    "(template_id,scope_type,company_id,industry_code,report_type_id,created_at,created_by) "
                    "SELECT template_id,'COMPANY',company_id,NULL,report_type_id,created_at,created_by "
                    "FROM company_table_template"
                )
                cursor.execute("DROP TABLE company_table_template")
                cursor.execute(
                    "ALTER TABLE company_table_template__scope_new RENAME TO company_table_template"
                )

            invalid_scope = cursor.execute(
                "SELECT 1 FROM company_table_template WHERE NOT ("
                "(scope_type='COMPANY' AND company_id IS NOT NULL AND industry_code IS NULL) OR "
                "(scope_type='INDUSTRY' AND company_id IS NULL AND industry_code='BANK')) LIMIT 1"
            ).fetchone()
            if invalid_scope:
                raise RuntimeError("TEMPLATE_SCOPE_EXISTING_ROW_INVALID")

            cursor.execute(
                "CREATE UNIQUE INDEX IF NOT EXISTS uq_company_template_report_type "
                "ON company_table_template(company_id,report_type_id) WHERE scope_type='COMPANY'"
            )
            cursor.execute(
                "CREATE UNIQUE INDEX IF NOT EXISTS uq_industry_template_report_type "
                "ON company_table_template(industry_code,report_type_id) WHERE scope_type='INDUSTRY'"
            )
            cursor.execute("DROP TRIGGER IF EXISTS trg_template_identity_immutable")
            cursor.execute("DROP TRIGGER IF EXISTS trg_template_identity_delete_guard")
            cursor.execute("DROP TRIGGER IF EXISTS trg_template_version_approval_guard")
            cursor.execute(
                "CREATE TRIGGER trg_template_identity_immutable BEFORE UPDATE ON company_table_template "
                "BEGIN SELECT RAISE(ABORT,'TEMPLATE_IDENTITY_IMMUTABLE'); END"
            )
            cursor.execute(
                "CREATE TRIGGER trg_template_identity_delete_guard BEFORE DELETE ON company_table_template "
                "BEGIN SELECT RAISE(ABORT,'TEMPLATE_IDENTITY_IMMUTABLE'); END"
            )
>           cursor.execute(
                "CREATE TRIGGER trg_template_version_approval_guard "
                "BEFORE UPDATE ON company_table_template_version "
                "WHEN OLD.status='DRAFT' AND NEW.status='APPROVED' AND NOT EXISTS ("
                "SELECT 1 FROM canonical_approvals a "
                "JOIN company_table_template t ON t.template_id=NEW.template_id "
                "WHERE a.approval_ref=NEW.approval_ref AND a.approval_kind='template' AND a.is_active=1 "
                "AND a.external_identity=(NEW.template_id || ':' || NEW.version_label || ':' || NEW.template_sha256) "
                "AND json_extract(a.scope_json,'$.report_type_id')=t.report_type_id "
                "AND json_extract(a.scope_json,'$.template_id')=NEW.template_id "
                "AND json_extract(a.scope_json,'$.template_version')=NEW.version_label "
                "AND lower(json_extract(a.scope_json,'$.template_sha256'))=lower(NEW.template_sha256) "
                "AND ((t.scope_type='COMPANY' AND EXISTS ("
                "SELECT 1 FROM canonical_identity_bindings b "
                "WHERE b.internal_id=t.company_id AND b.identity_kind='company' AND b.is_active=1 "
                "AND json_extract(a.scope_json,'$.company_id')=b.external_identity)) "
                "OR (t.scope_type='INDUSTRY' AND "
                "json_extract(a.scope_json,'$.industry_code')=t.industry_code AND EXISTS ("
                "SELECT 1 FROM canonical_identity_bindings ib "
                "JOIN canonical_approvals ia ON ia.approval_ref=ib.approval_ref "
                "JOIN industries i ON i.industry_id=ib.internal_id "
                "WHERE ib.identity_kind='industry' AND ib.external_identity=t.industry_code "
                "AND i.industry_code=t.industry_code AND ib.is_active=1 "
                "AND ia.approval_kind='industry' AND ia.external_identity=t.industry_code "
                "AND ia.is_active=1 AND ia.scope_json='{}'))) "
                "BEGIN SELECT RAISE(ABORT,'TEMPLATE_APPROVAL_INVALID'); END"
            )
E           sqlite3.OperationalError: near "BEGIN": syntax error

src\migrations\runner.py:849: OperationalError
_______ ERROR at setup of test_historical_v9_combined_slot_identity_mutation_is_rejected_with_inherited_span _______

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-186/test_historical_v9_combined_sl0')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001D033F5E9C0>

    @pytest.fixture
    def historical_catalog_session(tmp_path, monkeypatch):
        engine = create_engine(f"sqlite:///{tmp_path / 'historical_template_catalog.sqlite'}")
        migrations = tuple(migration_runner._migration_list())
        monkeypatch.setattr(migration_runner, "_migration_list", lambda: migrations[:8])
        assert MigrationRunner(engine).upgrade() == 8
        with engine.begin() as connection:
            connection.execute(text(
                "INSERT INTO schema_migrations(version,name,applied_at) "
                "VALUES (9,'codal_excel_source_metadata','2026-11-07 11:15:36')"))
        monkeypatch.setattr(migration_runner, "_migration_list", lambda: migrations)
>       assert MigrationRunner(engine).upgrade() == 18
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

src\tests\test_template_catalog_repository.py:110:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\migrations\runner.py:1187: in upgrade
    migration.apply(self.engine)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

engine = Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-186\test_historical_v9_combined_sl0\historical_template_catalog.sqlite)

    def _apply_shared_bank_template_scope(engine: Engine) -> None:
        """CHANGE-017: allow one shared, industry-scoped template per BANK report type.

        Existing company-scoped roots are copied byte-for-byte in identity and remain
        attached to their historical versions. Child tables keep referencing the
        stable company_table_template table name.
        """
        if engine.dialect.name != "sqlite":
            raise RuntimeError("Shared BANK template scope migration supports SQLite only.")

        raw = engine.raw_connection()
        cursor = raw.cursor()
        try:
            cursor.execute("PRAGMA foreign_keys=OFF")
            cursor.execute("BEGIN IMMEDIATE")
            tables = {row[0] for row in cursor.execute(
                "SELECT name FROM sqlite_master WHERE type='table'").fetchall()}
            if "company_table_template" not in tables:
                raise RuntimeError("TEMPLATE_CATALOG_SCHEMA_INCOMPLETE")
            columns = {row[1] for row in cursor.execute(
                "PRAGMA table_info(company_table_template)").fetchall()}
            required = {"template_id", "company_id", "report_type_id", "created_at", "created_by"}
            if not required.issubset(columns):
                raise RuntimeError("TEMPLATE_CATALOG_SCHEMA_INCOMPLETE")

            if not {"scope_type", "industry_code"}.issubset(columns):
                reserved = cursor.execute(
                    "SELECT 1 FROM sqlite_master WHERE name='company_table_template__scope_new' LIMIT 1"
                ).fetchone()
                if reserved:
                    raise RuntimeError("TEMPLATE_SCOPE_RESERVED_TEMPORARY_NAME")
                invalid = cursor.execute(
                    "SELECT 1 FROM company_table_template WHERE company_id IS NULL "
                    "OR report_type_id NOT IN ('MONTHLY_ACTIVITY','PERIODIC_FINANCIAL') LIMIT 1"
                ).fetchone()
                if invalid:
                    raise RuntimeError("TEMPLATE_SCOPE_LEGACY_ROW_INVALID")
                cursor.execute(
                    "CREATE TABLE company_table_template__scope_new ("
                    "template_id VARCHAR(200) NOT NULL PRIMARY KEY, "
                    "scope_type VARCHAR(12) NOT NULL DEFAULT 'COMPANY', "
                    "company_id INTEGER NULL, industry_code VARCHAR(50) NULL, "
                    "report_type_id VARCHAR(40) NOT NULL, created_at DATETIME NOT NULL, "
                    "created_by VARCHAR(200) NOT NULL, "
                    "CONSTRAINT chk_company_template_scope CHECK ("
                    "(scope_type='COMPANY' AND company_id IS NOT NULL AND industry_code IS NULL) OR "
                    "(scope_type='INDUSTRY' AND company_id IS NULL AND industry_code='BANK')), "
                    "CONSTRAINT chk_template_id_nonempty CHECK (length(trim(template_id)) > 0), "
                    "FOREIGN KEY(company_id) REFERENCES companies(company_id) ON DELETE RESTRICT, "
                    "FOREIGN KEY(industry_code) REFERENCES industries(industry_code) ON DELETE RESTRICT, "
                    "FOREIGN KEY(report_type_id) REFERENCES canonical_report_types(report_type_id) ON DELETE RESTRICT)"
                )
                cursor.execute(
                    "INSERT INTO company_table_template__scope_new "
                    "(template_id,scope_type,company_id,industry_code,report_type_id,created_at,created_by) "
                    "SELECT template_id,'COMPANY',company_id,NULL,report_type_id,created_at,created_by "
                    "FROM company_table_template"
                )
                cursor.execute("DROP TABLE company_table_template")
                cursor.execute(
                    "ALTER TABLE company_table_template__scope_new RENAME TO company_table_template"
                )

            invalid_scope = cursor.execute(
                "SELECT 1 FROM company_table_template WHERE NOT ("
                "(scope_type='COMPANY' AND company_id IS NOT NULL AND industry_code IS NULL) OR "
                "(scope_type='INDUSTRY' AND company_id IS NULL AND industry_code='BANK')) LIMIT 1"
            ).fetchone()
            if invalid_scope:
                raise RuntimeError("TEMPLATE_SCOPE_EXISTING_ROW_INVALID")

            cursor.execute(
                "CREATE UNIQUE INDEX IF NOT EXISTS uq_company_template_report_type "
                "ON company_table_template(company_id,report_type_id) WHERE scope_type='COMPANY'"
            )
            cursor.execute(
                "CREATE UNIQUE INDEX IF NOT EXISTS uq_industry_template_report_type "
                "ON company_table_template(industry_code,report_type_id) WHERE scope_type='INDUSTRY'"
            )
            cursor.execute("DROP TRIGGER IF EXISTS trg_template_identity_immutable")
            cursor.execute("DROP TRIGGER IF EXISTS trg_template_identity_delete_guard")
            cursor.execute("DROP TRIGGER IF EXISTS trg_template_version_approval_guard")
            cursor.execute(
                "CREATE TRIGGER trg_template_identity_immutable BEFORE UPDATE ON company_table_template "
                "BEGIN SELECT RAISE(ABORT,'TEMPLATE_IDENTITY_IMMUTABLE'); END"
            )
            cursor.execute(
                "CREATE TRIGGER trg_template_identity_delete_guard BEFORE DELETE ON company_table_template "
                "BEGIN SELECT RAISE(ABORT,'TEMPLATE_IDENTITY_IMMUTABLE'); END"
            )
>           cursor.execute(
                "CREATE TRIGGER trg_template_version_approval_guard "
                "BEFORE UPDATE ON company_table_template_version "
                "WHEN OLD.status='DRAFT' AND NEW.status='APPROVED' AND NOT EXISTS ("
                "SELECT 1 FROM canonical_approvals a "
                "JOIN company_table_template t ON t.template_id=NEW.template_id "
                "WHERE a.approval_ref=NEW.approval_ref AND a.approval_kind='template' AND a.is_active=1 "
                "AND a.external_identity=(NEW.template_id || ':' || NEW.version_label || ':' || NEW.template_sha256) "
                "AND json_extract(a.scope_json,'$.report_type_id')=t.report_type_id "
                "AND json_extract(a.scope_json,'$.template_id')=NEW.template_id "
                "AND json_extract(a.scope_json,'$.template_version')=NEW.version_label "
                "AND lower(json_extract(a.scope_json,'$.template_sha256'))=lower(NEW.template_sha256) "
                "AND ((t.scope_type='COMPANY' AND EXISTS ("
                "SELECT 1 FROM canonical_identity_bindings b "
                "WHERE b.internal_id=t.company_id AND b.identity_kind='company' AND b.is_active=1 "
                "AND json_extract(a.scope_json,'$.company_id')=b.external_identity)) "
                "OR (t.scope_type='INDUSTRY' AND "
                "json_extract(a.scope_json,'$.industry_code')=t.industry_code AND EXISTS ("
                "SELECT 1 FROM canonical_identity_bindings ib "
                "JOIN canonical_approvals ia ON ia.approval_ref=ib.approval_ref "
                "JOIN industries i ON i.industry_id=ib.internal_id "
                "WHERE ib.identity_kind='industry' AND ib.external_identity=t.industry_code "
                "AND i.industry_code=t.industry_code AND ib.is_active=1 "
                "AND ia.approval_kind='industry' AND ia.external_identity=t.industry_code "
                "AND ia.is_active=1 AND ia.scope_json='{}'))) "
                "BEGIN SELECT RAISE(ABORT,'TEMPLATE_APPROVAL_INVALID'); END"
            )
E           sqlite3.OperationalError: near "BEGIN": syntax error

src\migrations\runner.py:849: OperationalError
===================================================== FAILURES =====================================================
___________________________ test_migration_eleven_adds_empty_append_only_canonical_store ___________________________

    def test_migration_eleven_adds_empty_append_only_canonical_store():
        engine = create_engine("sqlite:///:memory:")
        # Migration 11 creates the canonical share store; upgrade() continues to
        # the current schema head, which also includes migrations 12–15.
>       assert MigrationRunner(engine).upgrade() == 16
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

src\tests\test_canonical_share_history.py:158:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\migrations\runner.py:1187: in upgrade
    migration.apply(self.engine)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

engine = Engine(sqlite:///:memory:)

    def _apply_shared_bank_template_scope(engine: Engine) -> None:
        """CHANGE-017: allow one shared, industry-scoped template per BANK report type.

        Existing company-scoped roots are copied byte-for-byte in identity and remain
        attached to their historical versions. Child tables keep referencing the
        stable company_table_template table name.
        """
        if engine.dialect.name != "sqlite":
            raise RuntimeError("Shared BANK template scope migration supports SQLite only.")

        raw = engine.raw_connection()
        cursor = raw.cursor()
        try:
            cursor.execute("PRAGMA foreign_keys=OFF")
            cursor.execute("BEGIN IMMEDIATE")
            tables = {row[0] for row in cursor.execute(
                "SELECT name FROM sqlite_master WHERE type='table'").fetchall()}
            if "company_table_template" not in tables:
                raise RuntimeError("TEMPLATE_CATALOG_SCHEMA_INCOMPLETE")
            columns = {row[1] for row in cursor.execute(
                "PRAGMA table_info(company_table_template)").fetchall()}
            required = {"template_id", "company_id", "report_type_id", "created_at", "created_by"}
            if not required.issubset(columns):
                raise RuntimeError("TEMPLATE_CATALOG_SCHEMA_INCOMPLETE")

            if not {"scope_type", "industry_code"}.issubset(columns):
                reserved = cursor.execute(
                    "SELECT 1 FROM sqlite_master WHERE name='company_table_template__scope_new' LIMIT 1"
                ).fetchone()
                if reserved:
                    raise RuntimeError("TEMPLATE_SCOPE_RESERVED_TEMPORARY_NAME")
                invalid = cursor.execute(
                    "SELECT 1 FROM company_table_template WHERE company_id IS NULL "
                    "OR report_type_id NOT IN ('MONTHLY_ACTIVITY','PERIODIC_FINANCIAL') LIMIT 1"
                ).fetchone()
                if invalid:
                    raise RuntimeError("TEMPLATE_SCOPE_LEGACY_ROW_INVALID")
                cursor.execute(
                    "CREATE TABLE company_table_template__scope_new ("
                    "template_id VARCHAR(200) NOT NULL PRIMARY KEY, "
                    "scope_type VARCHAR(12) NOT NULL DEFAULT 'COMPANY', "
                    "company_id INTEGER NULL, industry_code VARCHAR(50) NULL, "
                    "report_type_id VARCHAR(40) NOT NULL, created_at DATETIME NOT NULL, "
                    "created_by VARCHAR(200) NOT NULL, "
                    "CONSTRAINT chk_company_template_scope CHECK ("
                    "(scope_type='COMPANY' AND company_id IS NOT NULL AND industry_code IS NULL) OR "
                    "(scope_type='INDUSTRY' AND company_id IS NULL AND industry_code='BANK')), "
                    "CONSTRAINT chk_template_id_nonempty CHECK (length(trim(template_id)) > 0), "
                    "FOREIGN KEY(company_id) REFERENCES companies(company_id) ON DELETE RESTRICT, "
                    "FOREIGN KEY(industry_code) REFERENCES industries(industry_code) ON DELETE RESTRICT, "
                    "FOREIGN KEY(report_type_id) REFERENCES canonical_report_types(report_type_id) ON DELETE RESTRICT)"
                )
                cursor.execute(
                    "INSERT INTO company_table_template__scope_new "
                    "(template_id,scope_type,company_id,industry_code,report_type_id,created_at,created_by) "
                    "SELECT template_id,'COMPANY',company_id,NULL,report_type_id,created_at,created_by "
                    "FROM company_table_template"
                )
                cursor.execute("DROP TABLE company_table_template")
                cursor.execute(
                    "ALTER TABLE company_table_template__scope_new RENAME TO company_table_template"
                )

            invalid_scope = cursor.execute(
                "SELECT 1 FROM company_table_template WHERE NOT ("
                "(scope_type='COMPANY' AND company_id IS NOT NULL AND industry_code IS NULL) OR "
                "(scope_type='INDUSTRY' AND company_id IS NULL AND industry_code='BANK')) LIMIT 1"
            ).fetchone()
            if invalid_scope:
                raise RuntimeError("TEMPLATE_SCOPE_EXISTING_ROW_INVALID")

            cursor.execute(
                "CREATE UNIQUE INDEX IF NOT EXISTS uq_company_template_report_type "
                "ON company_table_template(company_id,report_type_id) WHERE scope_type='COMPANY'"
            )
            cursor.execute(
                "CREATE UNIQUE INDEX IF NOT EXISTS uq_industry_template_report_type "
                "ON company_table_template(industry_code,report_type_id) WHERE scope_type='INDUSTRY'"
            )
            cursor.execute("DROP TRIGGER IF EXISTS trg_template_identity_immutable")
            cursor.execute("DROP TRIGGER IF EXISTS trg_template_identity_delete_guard")
            cursor.execute("DROP TRIGGER IF EXISTS trg_template_version_approval_guard")
            cursor.execute(
                "CREATE TRIGGER trg_template_identity_immutable BEFORE UPDATE ON company_table_template "
                "BEGIN SELECT RAISE(ABORT,'TEMPLATE_IDENTITY_IMMUTABLE'); END"
            )
            cursor.execute(
                "CREATE TRIGGER trg_template_identity_delete_guard BEFORE DELETE ON company_table_template "
                "BEGIN SELECT RAISE(ABORT,'TEMPLATE_IDENTITY_IMMUTABLE'); END"
            )
>           cursor.execute(
                "CREATE TRIGGER trg_template_version_approval_guard "
                "BEFORE UPDATE ON company_table_template_version "
                "WHEN OLD.status='DRAFT' AND NEW.status='APPROVED' AND NOT EXISTS ("
                "SELECT 1 FROM canonical_approvals a "
                "JOIN company_table_template t ON t.template_id=NEW.template_id "
                "WHERE a.approval_ref=NEW.approval_ref AND a.approval_kind='template' AND a.is_active=1 "
                "AND a.external_identity=(NEW.template_id || ':' || NEW.version_label || ':' || NEW.template_sha256) "
                "AND json_extract(a.scope_json,'$.report_type_id')=t.report_type_id "
                "AND json_extract(a.scope_json,'$.template_id')=NEW.template_id "
                "AND json_extract(a.scope_json,'$.template_version')=NEW.version_label "
                "AND lower(json_extract(a.scope_json,'$.template_sha256'))=lower(NEW.template_sha256) "
                "AND ((t.scope_type='COMPANY' AND EXISTS ("
                "SELECT 1 FROM canonical_identity_bindings b "
                "WHERE b.internal_id=t.company_id AND b.identity_kind='company' AND b.is_active=1 "
                "AND json_extract(a.scope_json,'$.company_id')=b.external_identity)) "
                "OR (t.scope_type='INDUSTRY' AND "
                "json_extract(a.scope_json,'$.industry_code')=t.industry_code AND EXISTS ("
                "SELECT 1 FROM canonical_identity_bindings ib "
                "JOIN canonical_approvals ia ON ia.approval_ref=ib.approval_ref "
                "JOIN industries i ON i.industry_id=ib.internal_id "
                "WHERE ib.identity_kind='industry' AND ib.external_identity=t.industry_code "
                "AND i.industry_code=t.industry_code AND ib.is_active=1 "
                "AND ia.approval_kind='industry' AND ia.external_identity=t.industry_code "
                "AND ia.is_active=1 AND ia.scope_json='{}'))) "
                "BEGIN SELECT RAISE(ABORT,'TEMPLATE_APPROVAL_INVALID'); END"
            )
E           sqlite3.OperationalError: near "BEGIN": syntax error

src\migrations\runner.py:849: OperationalError
___________________________ test_supported_v8_database_receives_additive_migration_nine ____________________________

monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001D0323831A0>
tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-186/test_supported_v8_database_rec0')

    def test_supported_v8_database_receives_additive_migration_nine(monkeypatch, tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'supported-v8.sqlite'}")
        migrations = tuple(migration_runner._migration_list())
        monkeypatch.setattr(migration_runner, "_migration_list", lambda: migrations[:8])
        assert MigrationRunner(engine).upgrade() == 8
        with engine.begin() as connection:
            connection.execute(text("CREATE TABLE legacy_sentinel (id INTEGER PRIMARY KEY, payload TEXT NOT NULL)"))
            connection.execute(text("INSERT INTO legacy_sentinel VALUES (1, 'preserve')"))
        monkeypatch.setattr(migration_runner, "_migration_list", lambda: migrations)
>       assert MigrationRunner(engine).upgrade() == 17
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

src\tests\test_canonical_writer.py:343:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\migrations\runner.py:1187: in upgrade
    migration.apply(self.engine)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

engine = Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-186\test_supported_v8_database_rec0\supported-v8.sqlite)

    def _apply_shared_bank_template_scope(engine: Engine) -> None:
        """CHANGE-017: allow one shared, industry-scoped template per BANK report type.

        Existing company-scoped roots are copied byte-for-byte in identity and remain
        attached to their historical versions. Child tables keep referencing the
        stable company_table_template table name.
        """
        if engine.dialect.name != "sqlite":
            raise RuntimeError("Shared BANK template scope migration supports SQLite only.")

        raw = engine.raw_connection()
        cursor = raw.cursor()
        try:
            cursor.execute("PRAGMA foreign_keys=OFF")
            cursor.execute("BEGIN IMMEDIATE")
            tables = {row[0] for row in cursor.execute(
                "SELECT name FROM sqlite_master WHERE type='table'").fetchall()}
            if "company_table_template" not in tables:
                raise RuntimeError("TEMPLATE_CATALOG_SCHEMA_INCOMPLETE")
            columns = {row[1] for row in cursor.execute(
                "PRAGMA table_info(company_table_template)").fetchall()}
            required = {"template_id", "company_id", "report_type_id", "created_at", "created_by"}
            if not required.issubset(columns):
                raise RuntimeError("TEMPLATE_CATALOG_SCHEMA_INCOMPLETE")

            if not {"scope_type", "industry_code"}.issubset(columns):
                reserved = cursor.execute(
                    "SELECT 1 FROM sqlite_master WHERE name='company_table_template__scope_new' LIMIT 1"
                ).fetchone()
                if reserved:
                    raise RuntimeError("TEMPLATE_SCOPE_RESERVED_TEMPORARY_NAME")
                invalid = cursor.execute(
                    "SELECT 1 FROM company_table_template WHERE company_id IS NULL "
                    "OR report_type_id NOT IN ('MONTHLY_ACTIVITY','PERIODIC_FINANCIAL') LIMIT 1"
                ).fetchone()
                if invalid:
                    raise RuntimeError("TEMPLATE_SCOPE_LEGACY_ROW_INVALID")
                cursor.execute(
                    "CREATE TABLE company_table_template__scope_new ("
                    "template_id VARCHAR(200) NOT NULL PRIMARY KEY, "
                    "scope_type VARCHAR(12) NOT NULL DEFAULT 'COMPANY', "
                    "company_id INTEGER NULL, industry_code VARCHAR(50) NULL, "
                    "report_type_id VARCHAR(40) NOT NULL, created_at DATETIME NOT NULL, "
                    "created_by VARCHAR(200) NOT NULL, "
                    "CONSTRAINT chk_company_template_scope CHECK ("
                    "(scope_type='COMPANY' AND company_id IS NOT NULL AND industry_code IS NULL) OR "
                    "(scope_type='INDUSTRY' AND company_id IS NULL AND industry_code='BANK')), "
                    "CONSTRAINT chk_template_id_nonempty CHECK (length(trim(template_id)) > 0), "
                    "FOREIGN KEY(company_id) REFERENCES companies(company_id) ON DELETE RESTRICT, "
                    "FOREIGN KEY(industry_code) REFERENCES industries(industry_code) ON DELETE RESTRICT, "
                    "FOREIGN KEY(report_type_id) REFERENCES canonical_report_types(report_type_id) ON DELETE RESTRICT)"
                )
                cursor.execute(
                    "INSERT INTO company_table_template__scope_new "
                    "(template_id,scope_type,company_id,industry_code,report_type_id,created_at,created_by) "
                    "SELECT template_id,'COMPANY',company_id,NULL,report_type_id,created_at,created_by "
                    "FROM company_table_template"
                )
                cursor.execute("DROP TABLE company_table_template")
                cursor.execute(
                    "ALTER TABLE company_table_template__scope_new RENAME TO company_table_template"
                )

            invalid_scope = cursor.execute(
                "SELECT 1 FROM company_table_template WHERE NOT ("
                "(scope_type='COMPANY' AND company_id IS NOT NULL AND industry_code IS NULL) OR "
                "(scope_type='INDUSTRY' AND company_id IS NULL AND industry_code='BANK')) LIMIT 1"
            ).fetchone()
            if invalid_scope:
                raise RuntimeError("TEMPLATE_SCOPE_EXISTING_ROW_INVALID")

            cursor.execute(
                "CREATE UNIQUE INDEX IF NOT EXISTS uq_company_template_report_type "
                "ON company_table_template(company_id,report_type_id) WHERE scope_type='COMPANY'"
            )
            cursor.execute(
                "CREATE UNIQUE INDEX IF NOT EXISTS uq_industry_template_report_type "
                "ON company_table_template(industry_code,report_type_id) WHERE scope_type='INDUSTRY'"
            )
            cursor.execute("DROP TRIGGER IF EXISTS trg_template_identity_immutable")
            cursor.execute("DROP TRIGGER IF EXISTS trg_template_identity_delete_guard")
            cursor.execute("DROP TRIGGER IF EXISTS trg_template_version_approval_guard")
            cursor.execute(
                "CREATE TRIGGER trg_template_identity_immutable BEFORE UPDATE ON company_table_template "
                "BEGIN SELECT RAISE(ABORT,'TEMPLATE_IDENTITY_IMMUTABLE'); END"
            )
            cursor.execute(
                "CREATE TRIGGER trg_template_identity_delete_guard BEFORE DELETE ON company_table_template "
                "BEGIN SELECT RAISE(ABORT,'TEMPLATE_IDENTITY_IMMUTABLE'); END"
            )
>           cursor.execute(
                "CREATE TRIGGER trg_template_version_approval_guard "
                "BEFORE UPDATE ON company_table_template_version "
                "WHEN OLD.status='DRAFT' AND NEW.status='APPROVED' AND NOT EXISTS ("
                "SELECT 1 FROM canonical_approvals a "
                "JOIN company_table_template t ON t.template_id=NEW.template_id "
                "WHERE a.approval_ref=NEW.approval_ref AND a.approval_kind='template' AND a.is_active=1 "
                "AND a.external_identity=(NEW.template_id || ':' || NEW.version_label || ':' || NEW.template_sha256) "
                "AND json_extract(a.scope_json,'$.report_type_id')=t.report_type_id "
                "AND json_extract(a.scope_json,'$.template_id')=NEW.template_id "
                "AND json_extract(a.scope_json,'$.template_version')=NEW.version_label "
                "AND lower(json_extract(a.scope_json,'$.template_sha256'))=lower(NEW.template_sha256) "
                "AND ((t.scope_type='COMPANY' AND EXISTS ("
                "SELECT 1 FROM canonical_identity_bindings b "
                "WHERE b.internal_id=t.company_id AND b.identity_kind='company' AND b.is_active=1 "
                "AND json_extract(a.scope_json,'$.company_id')=b.external_identity)) "
                "OR (t.scope_type='INDUSTRY' AND "
                "json_extract(a.scope_json,'$.industry_code')=t.industry_code AND EXISTS ("
                "SELECT 1 FROM canonical_identity_bindings ib "
                "JOIN canonical_approvals ia ON ia.approval_ref=ib.approval_ref "
                "JOIN industries i ON i.industry_id=ib.internal_id "
                "WHERE ib.identity_kind='industry' AND ib.external_identity=t.industry_code "
                "AND i.industry_code=t.industry_code AND ib.is_active=1 "
                "AND ia.approval_kind='industry' AND ia.external_identity=t.industry_code "
                "AND ia.is_active=1 AND ia.scope_json='{}'))) "
                "BEGIN SELECT RAISE(ABORT,'TEMPLATE_APPROVAL_INVALID'); END"
            )
E           sqlite3.OperationalError: near "BEGIN": syntax error

src\migrations\runner.py:849: OperationalError
___________________ test_historical_v9_metadata_lineage_continues_forward_without_losing_columns ___________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-186/test_historical_v9_metadata_li0')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001D0323A79B0>

    def test_historical_v9_metadata_lineage_continues_forward_without_losing_columns(
        tmp_path, monkeypatch,
    ):
        engine = create_engine(f"sqlite:///{tmp_path / 'legacy_v9.sqlite'}")
        current = tuple(migration_runner._migration_list())
        monkeypatch.setattr(migration_runner, "_migration_list", lambda: current[:8])

        assert MigrationRunner(engine).upgrade() == 8
        with engine.begin() as connection:
            connection.exec_driver_sql(
                "ALTER TABLE raw_financial_facts ADD COLUMN source_sheet VARCHAR(200)"
            )
            connection.exec_driver_sql(
                "ALTER TABLE raw_financial_facts ADD COLUMN source_column_header VARCHAR(200)"
            )
            connection.execute(text(
                "INSERT INTO schema_migrations(version,name,applied_at) "
                "VALUES (9,'codal_excel_source_metadata','2026-11-07 11:15:36')"
            ))

        monkeypatch.setattr(migration_runner, "_migration_list", lambda: current)
>       assert MigrationRunner(engine).upgrade() == 17
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

src\tests\test_historical_v9_recovery_lineage.py:34:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\migrations\runner.py:1187: in upgrade
    migration.apply(self.engine)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

engine = Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-186\test_historical_v9_metadata_li0\legacy_v9.sqlite)

    def _apply_shared_bank_template_scope(engine: Engine) -> None:
        """CHANGE-017: allow one shared, industry-scoped template per BANK report type.

        Existing company-scoped roots are copied byte-for-byte in identity and remain
        attached to their historical versions. Child tables keep referencing the
        stable company_table_template table name.
        """
        if engine.dialect.name != "sqlite":
            raise RuntimeError("Shared BANK template scope migration supports SQLite only.")

        raw = engine.raw_connection()
        cursor = raw.cursor()
        try:
            cursor.execute("PRAGMA foreign_keys=OFF")
            cursor.execute("BEGIN IMMEDIATE")
            tables = {row[0] for row in cursor.execute(
                "SELECT name FROM sqlite_master WHERE type='table'").fetchall()}
            if "company_table_template" not in tables:
                raise RuntimeError("TEMPLATE_CATALOG_SCHEMA_INCOMPLETE")
            columns = {row[1] for row in cursor.execute(
                "PRAGMA table_info(company_table_template)").fetchall()}
            required = {"template_id", "company_id", "report_type_id", "created_at", "created_by"}
            if not required.issubset(columns):
                raise RuntimeError("TEMPLATE_CATALOG_SCHEMA_INCOMPLETE")

            if not {"scope_type", "industry_code"}.issubset(columns):
                reserved = cursor.execute(
                    "SELECT 1 FROM sqlite_master WHERE name='company_table_template__scope_new' LIMIT 1"
                ).fetchone()
                if reserved:
                    raise RuntimeError("TEMPLATE_SCOPE_RESERVED_TEMPORARY_NAME")
                invalid = cursor.execute(
                    "SELECT 1 FROM company_table_template WHERE company_id IS NULL "
                    "OR report_type_id NOT IN ('MONTHLY_ACTIVITY','PERIODIC_FINANCIAL') LIMIT 1"
                ).fetchone()
                if invalid:
                    raise RuntimeError("TEMPLATE_SCOPE_LEGACY_ROW_INVALID")
                cursor.execute(
                    "CREATE TABLE company_table_template__scope_new ("
                    "template_id VARCHAR(200) NOT NULL PRIMARY KEY, "
                    "scope_type VARCHAR(12) NOT NULL DEFAULT 'COMPANY', "
                    "company_id INTEGER NULL, industry_code VARCHAR(50) NULL, "
                    "report_type_id VARCHAR(40) NOT NULL, created_at DATETIME NOT NULL, "
                    "created_by VARCHAR(200) NOT NULL, "
                    "CONSTRAINT chk_company_template_scope CHECK ("
                    "(scope_type='COMPANY' AND company_id IS NOT NULL AND industry_code IS NULL) OR "
                    "(scope_type='INDUSTRY' AND company_id IS NULL AND industry_code='BANK')), "
                    "CONSTRAINT chk_template_id_nonempty CHECK (length(trim(template_id)) > 0), "
                    "FOREIGN KEY(company_id) REFERENCES companies(company_id) ON DELETE RESTRICT, "
                    "FOREIGN KEY(industry_code) REFERENCES industries(industry_code) ON DELETE RESTRICT, "
                    "FOREIGN KEY(report_type_id) REFERENCES canonical_report_types(report_type_id) ON DELETE RESTRICT)"
                )
                cursor.execute(
                    "INSERT INTO company_table_template__scope_new "
                    "(template_id,scope_type,company_id,industry_code,report_type_id,created_at,created_by) "
                    "SELECT template_id,'COMPANY',company_id,NULL,report_type_id,created_at,created_by "
                    "FROM company_table_template"
                )
                cursor.execute("DROP TABLE company_table_template")
                cursor.execute(
                    "ALTER TABLE company_table_template__scope_new RENAME TO company_table_template"
                )

            invalid_scope = cursor.execute(
                "SELECT 1 FROM company_table_template WHERE NOT ("
                "(scope_type='COMPANY' AND company_id IS NOT NULL AND industry_code IS NULL) OR "
                "(scope_type='INDUSTRY' AND company_id IS NULL AND industry_code='BANK')) LIMIT 1"
            ).fetchone()
            if invalid_scope:
                raise RuntimeError("TEMPLATE_SCOPE_EXISTING_ROW_INVALID")

            cursor.execute(
                "CREATE UNIQUE INDEX IF NOT EXISTS uq_company_template_report_type "
                "ON company_table_template(company_id,report_type_id) WHERE scope_type='COMPANY'"
            )
            cursor.execute(
                "CREATE UNIQUE INDEX IF NOT EXISTS uq_industry_template_report_type "
                "ON company_table_template(industry_code,report_type_id) WHERE scope_type='INDUSTRY'"
            )
            cursor.execute("DROP TRIGGER IF EXISTS trg_template_identity_immutable")
            cursor.execute("DROP TRIGGER IF EXISTS trg_template_identity_delete_guard")
            cursor.execute("DROP TRIGGER IF EXISTS trg_template_version_approval_guard")
            cursor.execute(
                "CREATE TRIGGER trg_template_identity_immutable BEFORE UPDATE ON company_table_template "
                "BEGIN SELECT RAISE(ABORT,'TEMPLATE_IDENTITY_IMMUTABLE'); END"
            )
            cursor.execute(
                "CREATE TRIGGER trg_template_identity_delete_guard BEFORE DELETE ON company_table_template "
                "BEGIN SELECT RAISE(ABORT,'TEMPLATE_IDENTITY_IMMUTABLE'); END"
            )
>           cursor.execute(
                "CREATE TRIGGER trg_template_version_approval_guard "
                "BEFORE UPDATE ON company_table_template_version "
                "WHEN OLD.status='DRAFT' AND NEW.status='APPROVED' AND NOT EXISTS ("
                "SELECT 1 FROM canonical_approvals a "
                "JOIN company_table_template t ON t.template_id=NEW.template_id "
                "WHERE a.approval_ref=NEW.approval_ref AND a.approval_kind='template' AND a.is_active=1 "
                "AND a.external_identity=(NEW.template_id || ':' || NEW.version_label || ':' || NEW.template_sha256) "
                "AND json_extract(a.scope_json,'$.report_type_id')=t.report_type_id "
                "AND json_extract(a.scope_json,'$.template_id')=NEW.template_id "
                "AND json_extract(a.scope_json,'$.template_version')=NEW.version_label "
                "AND lower(json_extract(a.scope_json,'$.template_sha256'))=lower(NEW.template_sha256) "
                "AND ((t.scope_type='COMPANY' AND EXISTS ("
                "SELECT 1 FROM canonical_identity_bindings b "
                "WHERE b.internal_id=t.company_id AND b.identity_kind='company' AND b.is_active=1 "
                "AND json_extract(a.scope_json,'$.company_id')=b.external_identity)) "
                "OR (t.scope_type='INDUSTRY' AND "
                "json_extract(a.scope_json,'$.industry_code')=t.industry_code AND EXISTS ("
                "SELECT 1 FROM canonical_identity_bindings ib "
                "JOIN canonical_approvals ia ON ia.approval_ref=ib.approval_ref "
                "JOIN industries i ON i.industry_id=ib.internal_id "
                "WHERE ib.identity_kind='industry' AND ib.external_identity=t.industry_code "
                "AND i.industry_code=t.industry_code AND ib.is_active=1 "
                "AND ia.approval_kind='industry' AND ia.external_identity=t.industry_code "
                "AND ia.is_active=1 AND ia.scope_json='{}'))) "
                "BEGIN SELECT RAISE(ABORT,'TEMPLATE_APPROVAL_INVALID'); END"
            )
E           sqlite3.OperationalError: near "BEGIN": syntax error

src\migrations\runner.py:849: OperationalError
___________________________ test_clean_install_lineage_includes_company_template_catalog ___________________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-186/test_clean_install_lineage_inc0')

    def test_clean_install_lineage_includes_company_template_catalog(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'clean.sqlite'}")
>       assert MigrationRunner(engine).upgrade() == 16
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

src\tests\test_historical_v9_recovery_lineage.py:122:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\migrations\runner.py:1187: in upgrade
    migration.apply(self.engine)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

engine = Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-186\test_clean_install_lineage_inc0\clean.sqlite)

    def _apply_shared_bank_template_scope(engine: Engine) -> None:
        """CHANGE-017: allow one shared, industry-scoped template per BANK report type.

        Existing company-scoped roots are copied byte-for-byte in identity and remain
        attached to their historical versions. Child tables keep referencing the
        stable company_table_template table name.
        """
        if engine.dialect.name != "sqlite":
            raise RuntimeError("Shared BANK template scope migration supports SQLite only.")

        raw = engine.raw_connection()
        cursor = raw.cursor()
        try:
            cursor.execute("PRAGMA foreign_keys=OFF")
            cursor.execute("BEGIN IMMEDIATE")
            tables = {row[0] for row in cursor.execute(
                "SELECT name FROM sqlite_master WHERE type='table'").fetchall()}
            if "company_table_template" not in tables:
                raise RuntimeError("TEMPLATE_CATALOG_SCHEMA_INCOMPLETE")
            columns = {row[1] for row in cursor.execute(
                "PRAGMA table_info(company_table_template)").fetchall()}
            required = {"template_id", "company_id", "report_type_id", "created_at", "created_by"}
            if not required.issubset(columns):
                raise RuntimeError("TEMPLATE_CATALOG_SCHEMA_INCOMPLETE")

            if not {"scope_type", "industry_code"}.issubset(columns):
                reserved = cursor.execute(
                    "SELECT 1 FROM sqlite_master WHERE name='company_table_template__scope_new' LIMIT 1"
                ).fetchone()
                if reserved:
                    raise RuntimeError("TEMPLATE_SCOPE_RESERVED_TEMPORARY_NAME")
                invalid = cursor.execute(
                    "SELECT 1 FROM company_table_template WHERE company_id IS NULL "
                    "OR report_type_id NOT IN ('MONTHLY_ACTIVITY','PERIODIC_FINANCIAL') LIMIT 1"
                ).fetchone()
                if invalid:
                    raise RuntimeError("TEMPLATE_SCOPE_LEGACY_ROW_INVALID")
                cursor.execute(
                    "CREATE TABLE company_table_template__scope_new ("
                    "template_id VARCHAR(200) NOT NULL PRIMARY KEY, "
                    "scope_type VARCHAR(12) NOT NULL DEFAULT 'COMPANY', "
                    "company_id INTEGER NULL, industry_code VARCHAR(50) NULL, "
                    "report_type_id VARCHAR(40) NOT NULL, created_at DATETIME NOT NULL, "
                    "created_by VARCHAR(200) NOT NULL, "
                    "CONSTRAINT chk_company_template_scope CHECK ("
                    "(scope_type='COMPANY' AND company_id IS NOT NULL AND industry_code IS NULL) OR "
                    "(scope_type='INDUSTRY' AND company_id IS NULL AND industry_code='BANK')), "
                    "CONSTRAINT chk_template_id_nonempty CHECK (length(trim(template_id)) > 0), "
                    "FOREIGN KEY(company_id) REFERENCES companies(company_id) ON DELETE RESTRICT, "
                    "FOREIGN KEY(industry_code) REFERENCES industries(industry_code) ON DELETE RESTRICT, "
                    "FOREIGN KEY(report_type_id) REFERENCES canonical_report_types(report_type_id) ON DELETE RESTRICT)"
                )
                cursor.execute(
                    "INSERT INTO company_table_template__scope_new "
                    "(template_id,scope_type,company_id,industry_code,report_type_id,created_at,created_by) "
                    "SELECT template_id,'COMPANY',company_id,NULL,report_type_id,created_at,created_by "
                    "FROM company_table_template"
                )
                cursor.execute("DROP TABLE company_table_template")
                cursor.execute(
                    "ALTER TABLE company_table_template__scope_new RENAME TO company_table_template"
                )

            invalid_scope = cursor.execute(
                "SELECT 1 FROM company_table_template WHERE NOT ("
                "(scope_type='COMPANY' AND company_id IS NOT NULL AND industry_code IS NULL) OR "
                "(scope_type='INDUSTRY' AND company_id IS NULL AND industry_code='BANK')) LIMIT 1"
            ).fetchone()
            if invalid_scope:
                raise RuntimeError("TEMPLATE_SCOPE_EXISTING_ROW_INVALID")

            cursor.execute(
                "CREATE UNIQUE INDEX IF NOT EXISTS uq_company_template_report_type "
                "ON company_table_template(company_id,report_type_id) WHERE scope_type='COMPANY'"
            )
            cursor.execute(
                "CREATE UNIQUE INDEX IF NOT EXISTS uq_industry_template_report_type "
                "ON company_table_template(industry_code,report_type_id) WHERE scope_type='INDUSTRY'"
            )
            cursor.execute("DROP TRIGGER IF EXISTS trg_template_identity_immutable")
            cursor.execute("DROP TRIGGER IF EXISTS trg_template_identity_delete_guard")
            cursor.execute("DROP TRIGGER IF EXISTS trg_template_version_approval_guard")
            cursor.execute(
                "CREATE TRIGGER trg_template_identity_immutable BEFORE UPDATE ON company_table_template "
                "BEGIN SELECT RAISE(ABORT,'TEMPLATE_IDENTITY_IMMUTABLE'); END"
            )
            cursor.execute(
                "CREATE TRIGGER trg_template_identity_delete_guard BEFORE DELETE ON company_table_template "
                "BEGIN SELECT RAISE(ABORT,'TEMPLATE_IDENTITY_IMMUTABLE'); END"
            )
>           cursor.execute(
                "CREATE TRIGGER trg_template_version_approval_guard "
                "BEFORE UPDATE ON company_table_template_version "
                "WHEN OLD.status='DRAFT' AND NEW.status='APPROVED' AND NOT EXISTS ("
                "SELECT 1 FROM canonical_approvals a "
                "JOIN company_table_template t ON t.template_id=NEW.template_id "
                "WHERE a.approval_ref=NEW.approval_ref AND a.approval_kind='template' AND a.is_active=1 "
                "AND a.external_identity=(NEW.template_id || ':' || NEW.version_label || ':' || NEW.template_sha256) "
                "AND json_extract(a.scope_json,'$.report_type_id')=t.report_type_id "
                "AND json_extract(a.scope_json,'$.template_id')=NEW.template_id "
                "AND json_extract(a.scope_json,'$.template_version')=NEW.version_label "
                "AND lower(json_extract(a.scope_json,'$.template_sha256'))=lower(NEW.template_sha256) "
                "AND ((t.scope_type='COMPANY' AND EXISTS ("
                "SELECT 1 FROM canonical_identity_bindings b "
                "WHERE b.internal_id=t.company_id AND b.identity_kind='company' AND b.is_active=1 "
                "AND json_extract(a.scope_json,'$.company_id')=b.external_identity)) "
                "OR (t.scope_type='INDUSTRY' AND "
                "json_extract(a.scope_json,'$.industry_code')=t.industry_code AND EXISTS ("
                "SELECT 1 FROM canonical_identity_bindings ib "
                "JOIN canonical_approvals ia ON ia.approval_ref=ib.approval_ref "
                "JOIN industries i ON i.industry_id=ib.internal_id "
                "WHERE ib.identity_kind='industry' AND ib.external_identity=t.industry_code "
                "AND i.industry_code=t.industry_code AND ib.is_active=1 "
                "AND ia.approval_kind='industry' AND ia.external_identity=t.industry_code "
                "AND ia.is_active=1 AND ia.scope_json='{}'))) "
                "BEGIN SELECT RAISE(ABORT,'TEMPLATE_APPROVAL_INVALID'); END"
            )
E           sqlite3.OperationalError: near "BEGIN": syntax error

src\migrations\runner.py:849: OperationalError
_____________________________________ test_migration_6_adds_fx_jalali_columns ______________________________________

    def test_migration_6_adds_fx_jalali_columns():
        engine = create_engine("sqlite:///:memory:")
        runner = MigrationRunner(engine)
>       version = runner.upgrade()
                  ^^^^^^^^^^^^^^^^

src\tests\test_ingestion_fx.py:235:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\migrations\runner.py:1187: in upgrade
    migration.apply(self.engine)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

engine = Engine(sqlite:///:memory:)

    def _apply_shared_bank_template_scope(engine: Engine) -> None:
        """CHANGE-017: allow one shared, industry-scoped template per BANK report type.

        Existing company-scoped roots are copied byte-for-byte in identity and remain
        attached to their historical versions. Child tables keep referencing the
        stable company_table_template table name.
        """
        if engine.dialect.name != "sqlite":
            raise RuntimeError("Shared BANK template scope migration supports SQLite only.")

        raw = engine.raw_connection()
        cursor = raw.cursor()
        try:
            cursor.execute("PRAGMA foreign_keys=OFF")
            cursor.execute("BEGIN IMMEDIATE")
            tables = {row[0] for row in cursor.execute(
                "SELECT name FROM sqlite_master WHERE type='table'").fetchall()}
            if "company_table_template" not in tables:
                raise RuntimeError("TEMPLATE_CATALOG_SCHEMA_INCOMPLETE")
            columns = {row[1] for row in cursor.execute(
                "PRAGMA table_info(company_table_template)").fetchall()}
            required = {"template_id", "company_id", "report_type_id", "created_at", "created_by"}
            if not required.issubset(columns):
                raise RuntimeError("TEMPLATE_CATALOG_SCHEMA_INCOMPLETE")

            if not {"scope_type", "industry_code"}.issubset(columns):
                reserved = cursor.execute(
                    "SELECT 1 FROM sqlite_master WHERE name='company_table_template__scope_new' LIMIT 1"
                ).fetchone()
                if reserved:
                    raise RuntimeError("TEMPLATE_SCOPE_RESERVED_TEMPORARY_NAME")
                invalid = cursor.execute(
                    "SELECT 1 FROM company_table_template WHERE company_id IS NULL "
                    "OR report_type_id NOT IN ('MONTHLY_ACTIVITY','PERIODIC_FINANCIAL') LIMIT 1"
                ).fetchone()
                if invalid:
                    raise RuntimeError("TEMPLATE_SCOPE_LEGACY_ROW_INVALID")
                cursor.execute(
                    "CREATE TABLE company_table_template__scope_new ("
                    "template_id VARCHAR(200) NOT NULL PRIMARY KEY, "
                    "scope_type VARCHAR(12) NOT NULL DEFAULT 'COMPANY', "
                    "company_id INTEGER NULL, industry_code VARCHAR(50) NULL, "
                    "report_type_id VARCHAR(40) NOT NULL, created_at DATETIME NOT NULL, "
                    "created_by VARCHAR(200) NOT NULL, "
                    "CONSTRAINT chk_company_template_scope CHECK ("
                    "(scope_type='COMPANY' AND company_id IS NOT NULL AND industry_code IS NULL) OR "
                    "(scope_type='INDUSTRY' AND company_id IS NULL AND industry_code='BANK')), "
                    "CONSTRAINT chk_template_id_nonempty CHECK (length(trim(template_id)) > 0), "
                    "FOREIGN KEY(company_id) REFERENCES companies(company_id) ON DELETE RESTRICT, "
                    "FOREIGN KEY(industry_code) REFERENCES industries(industry_code) ON DELETE RESTRICT, "
                    "FOREIGN KEY(report_type_id) REFERENCES canonical_report_types(report_type_id) ON DELETE RESTRICT)"
                )
                cursor.execute(
                    "INSERT INTO company_table_template__scope_new "
                    "(template_id,scope_type,company_id,industry_code,report_type_id,created_at,created_by) "
                    "SELECT template_id,'COMPANY',company_id,NULL,report_type_id,created_at,created_by "
                    "FROM company_table_template"
                )
                cursor.execute("DROP TABLE company_table_template")
                cursor.execute(
                    "ALTER TABLE company_table_template__scope_new RENAME TO company_table_template"
                )

            invalid_scope = cursor.execute(
                "SELECT 1 FROM company_table_template WHERE NOT ("
                "(scope_type='COMPANY' AND company_id IS NOT NULL AND industry_code IS NULL) OR "
                "(scope_type='INDUSTRY' AND company_id IS NULL AND industry_code='BANK')) LIMIT 1"
            ).fetchone()
            if invalid_scope:
                raise RuntimeError("TEMPLATE_SCOPE_EXISTING_ROW_INVALID")

            cursor.execute(
                "CREATE UNIQUE INDEX IF NOT EXISTS uq_company_template_report_type "
                "ON company_table_template(company_id,report_type_id) WHERE scope_type='COMPANY'"
            )
            cursor.execute(
                "CREATE UNIQUE INDEX IF NOT EXISTS uq_industry_template_report_type "
                "ON company_table_template(industry_code,report_type_id) WHERE scope_type='INDUSTRY'"
            )
            cursor.execute("DROP TRIGGER IF EXISTS trg_template_identity_immutable")
            cursor.execute("DROP TRIGGER IF EXISTS trg_template_identity_delete_guard")
            cursor.execute("DROP TRIGGER IF EXISTS trg_template_version_approval_guard")
            cursor.execute(
                "CREATE TRIGGER trg_template_identity_immutable BEFORE UPDATE ON company_table_template "
                "BEGIN SELECT RAISE(ABORT,'TEMPLATE_IDENTITY_IMMUTABLE'); END"
            )
            cursor.execute(
                "CREATE TRIGGER trg_template_identity_delete_guard BEFORE DELETE ON company_table_template "
                "BEGIN SELECT RAISE(ABORT,'TEMPLATE_IDENTITY_IMMUTABLE'); END"
            )
>           cursor.execute(
                "CREATE TRIGGER trg_template_version_approval_guard "
                "BEFORE UPDATE ON company_table_template_version "
                "WHEN OLD.status='DRAFT' AND NEW.status='APPROVED' AND NOT EXISTS ("
                "SELECT 1 FROM canonical_approvals a "
                "JOIN company_table_template t ON t.template_id=NEW.template_id "
                "WHERE a.approval_ref=NEW.approval_ref AND a.approval_kind='template' AND a.is_active=1 "
                "AND a.external_identity=(NEW.template_id || ':' || NEW.version_label || ':' || NEW.template_sha256) "
                "AND json_extract(a.scope_json,'$.report_type_id')=t.report_type_id "
                "AND json_extract(a.scope_json,'$.template_id')=NEW.template_id "
                "AND json_extract(a.scope_json,'$.template_version')=NEW.version_label "
                "AND lower(json_extract(a.scope_json,'$.template_sha256'))=lower(NEW.template_sha256) "
                "AND ((t.scope_type='COMPANY' AND EXISTS ("
                "SELECT 1 FROM canonical_identity_bindings b "
                "WHERE b.internal_id=t.company_id AND b.identity_kind='company' AND b.is_active=1 "
                "AND json_extract(a.scope_json,'$.company_id')=b.external_identity)) "
                "OR (t.scope_type='INDUSTRY' AND "
                "json_extract(a.scope_json,'$.industry_code')=t.industry_code AND EXISTS ("
                "SELECT 1 FROM canonical_identity_bindings ib "
                "JOIN canonical_approvals ia ON ia.approval_ref=ib.approval_ref "
                "JOIN industries i ON i.industry_id=ib.internal_id "
                "WHERE ib.identity_kind='industry' AND ib.external_identity=t.industry_code "
                "AND i.industry_code=t.industry_code AND ib.is_active=1 "
                "AND ia.approval_kind='industry' AND ia.external_identity=t.industry_code "
                "AND ia.is_active=1 AND ia.scope_json='{}'))) "
                "BEGIN SELECT RAISE(ABORT,'TEMPLATE_APPROVAL_INVALID'); END"
            )
E           sqlite3.OperationalError: near "BEGIN": syntax error

src\migrations\runner.py:849: OperationalError
_______________________________________ test_migration_5_adds_jalali_columns _______________________________________

    def test_migration_5_adds_jalali_columns():
        engine = create_engine("sqlite:///:memory:")
        # Simulate pre-v5 schema: create without jalali columns via raw SQL path
        Base.metadata.create_all(engine)
        runner = MigrationRunner(engine)
>       version = runner.upgrade()
                  ^^^^^^^^^^^^^^^^

src\tests\test_ingestion_ohlc.py:318:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\migrations\runner.py:1187: in upgrade
    migration.apply(self.engine)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

engine = Engine(sqlite:///:memory:)

    def _apply_shared_bank_template_scope(engine: Engine) -> None:
        """CHANGE-017: allow one shared, industry-scoped template per BANK report type.

        Existing company-scoped roots are copied byte-for-byte in identity and remain
        attached to their historical versions. Child tables keep referencing the
        stable company_table_template table name.
        """
        if engine.dialect.name != "sqlite":
            raise RuntimeError("Shared BANK template scope migration supports SQLite only.")

        raw = engine.raw_connection()
        cursor = raw.cursor()
        try:
            cursor.execute("PRAGMA foreign_keys=OFF")
            cursor.execute("BEGIN IMMEDIATE")
            tables = {row[0] for row in cursor.execute(
                "SELECT name FROM sqlite_master WHERE type='table'").fetchall()}
            if "company_table_template" not in tables:
                raise RuntimeError("TEMPLATE_CATALOG_SCHEMA_INCOMPLETE")
            columns = {row[1] for row in cursor.execute(
                "PRAGMA table_info(company_table_template)").fetchall()}
            required = {"template_id", "company_id", "report_type_id", "created_at", "created_by"}
            if not required.issubset(columns):
                raise RuntimeError("TEMPLATE_CATALOG_SCHEMA_INCOMPLETE")

            if not {"scope_type", "industry_code"}.issubset(columns):
                reserved = cursor.execute(
                    "SELECT 1 FROM sqlite_master WHERE name='company_table_template__scope_new' LIMIT 1"
                ).fetchone()
                if reserved:
                    raise RuntimeError("TEMPLATE_SCOPE_RESERVED_TEMPORARY_NAME")
                invalid = cursor.execute(
                    "SELECT 1 FROM company_table_template WHERE company_id IS NULL "
                    "OR report_type_id NOT IN ('MONTHLY_ACTIVITY','PERIODIC_FINANCIAL') LIMIT 1"
                ).fetchone()
                if invalid:
                    raise RuntimeError("TEMPLATE_SCOPE_LEGACY_ROW_INVALID")
                cursor.execute(
                    "CREATE TABLE company_table_template__scope_new ("
                    "template_id VARCHAR(200) NOT NULL PRIMARY KEY, "
                    "scope_type VARCHAR(12) NOT NULL DEFAULT 'COMPANY', "
                    "company_id INTEGER NULL, industry_code VARCHAR(50) NULL, "
                    "report_type_id VARCHAR(40) NOT NULL, created_at DATETIME NOT NULL, "
                    "created_by VARCHAR(200) NOT NULL, "
                    "CONSTRAINT chk_company_template_scope CHECK ("
                    "(scope_type='COMPANY' AND company_id IS NOT NULL AND industry_code IS NULL) OR "
                    "(scope_type='INDUSTRY' AND company_id IS NULL AND industry_code='BANK')), "
                    "CONSTRAINT chk_template_id_nonempty CHECK (length(trim(template_id)) > 0), "
                    "FOREIGN KEY(company_id) REFERENCES companies(company_id) ON DELETE RESTRICT, "
                    "FOREIGN KEY(industry_code) REFERENCES industries(industry_code) ON DELETE RESTRICT, "
                    "FOREIGN KEY(report_type_id) REFERENCES canonical_report_types(report_type_id) ON DELETE RESTRICT)"
                )
                cursor.execute(
                    "INSERT INTO company_table_template__scope_new "
                    "(template_id,scope_type,company_id,industry_code,report_type_id,created_at,created_by) "
                    "SELECT template_id,'COMPANY',company_id,NULL,report_type_id,created_at,created_by "
                    "FROM company_table_template"
                )
                cursor.execute("DROP TABLE company_table_template")
                cursor.execute(
                    "ALTER TABLE company_table_template__scope_new RENAME TO company_table_template"
                )

            invalid_scope = cursor.execute(
                "SELECT 1 FROM company_table_template WHERE NOT ("
                "(scope_type='COMPANY' AND company_id IS NOT NULL AND industry_code IS NULL) OR "
                "(scope_type='INDUSTRY' AND company_id IS NULL AND industry_code='BANK')) LIMIT 1"
            ).fetchone()
            if invalid_scope:
                raise RuntimeError("TEMPLATE_SCOPE_EXISTING_ROW_INVALID")

            cursor.execute(
                "CREATE UNIQUE INDEX IF NOT EXISTS uq_company_template_report_type "
                "ON company_table_template(company_id,report_type_id) WHERE scope_type='COMPANY'"
            )
            cursor.execute(
                "CREATE UNIQUE INDEX IF NOT EXISTS uq_industry_template_report_type "
                "ON company_table_template(industry_code,report_type_id) WHERE scope_type='INDUSTRY'"
            )
            cursor.execute("DROP TRIGGER IF EXISTS trg_template_identity_immutable")
            cursor.execute("DROP TRIGGER IF EXISTS trg_template_identity_delete_guard")
            cursor.execute("DROP TRIGGER IF EXISTS trg_template_version_approval_guard")
            cursor.execute(
                "CREATE TRIGGER trg_template_identity_immutable BEFORE UPDATE ON company_table_template "
                "BEGIN SELECT RAISE(ABORT,'TEMPLATE_IDENTITY_IMMUTABLE'); END"
            )
            cursor.execute(
                "CREATE TRIGGER trg_template_identity_delete_guard BEFORE DELETE ON company_table_template "
                "BEGIN SELECT RAISE(ABORT,'TEMPLATE_IDENTITY_IMMUTABLE'); END"
            )
>           cursor.execute(
                "CREATE TRIGGER trg_template_version_approval_guard "
                "BEFORE UPDATE ON company_table_template_version "
                "WHEN OLD.status='DRAFT' AND NEW.status='APPROVED' AND NOT EXISTS ("
                "SELECT 1 FROM canonical_approvals a "
                "JOIN company_table_template t ON t.template_id=NEW.template_id "
                "WHERE a.approval_ref=NEW.approval_ref AND a.approval_kind='template' AND a.is_active=1 "
                "AND a.external_identity=(NEW.template_id || ':' || NEW.version_label || ':' || NEW.template_sha256) "
                "AND json_extract(a.scope_json,'$.report_type_id')=t.report_type_id "
                "AND json_extract(a.scope_json,'$.template_id')=NEW.template_id "
                "AND json_extract(a.scope_json,'$.template_version')=NEW.version_label "
                "AND lower(json_extract(a.scope_json,'$.template_sha256'))=lower(NEW.template_sha256) "
                "AND ((t.scope_type='COMPANY' AND EXISTS ("
                "SELECT 1 FROM canonical_identity_bindings b "
                "WHERE b.internal_id=t.company_id AND b.identity_kind='company' AND b.is_active=1 "
                "AND json_extract(a.scope_json,'$.company_id')=b.external_identity)) "
                "OR (t.scope_type='INDUSTRY' AND "
                "json_extract(a.scope_json,'$.industry_code')=t.industry_code AND EXISTS ("
                "SELECT 1 FROM canonical_identity_bindings ib "
                "JOIN canonical_approvals ia ON ia.approval_ref=ib.approval_ref "
                "JOIN industries i ON i.industry_id=ib.internal_id "
                "WHERE ib.identity_kind='industry' AND ib.external_identity=t.industry_code "
                "AND i.industry_code=t.industry_code AND ib.is_active=1 "
                "AND ia.approval_kind='industry' AND ia.external_identity=t.industry_code "
                "AND ia.is_active=1 AND ia.scope_json='{}'))) "
                "BEGIN SELECT RAISE(ABORT,'TEMPLATE_APPROVAL_INVALID'); END"
            )
E           sqlite3.OperationalError: near "BEGIN": syntax error

src\migrations\runner.py:849: OperationalError
________________________ test_migration12_is_idempotent_and_preserves_prior_rows_and_schema ________________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-186/test_migration12_is_idempotent0')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001D033FAC4D0>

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
>       assert MigrationRunner(engine).upgrade() == 17
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

src\tests\test_migration_12_constraints.py:230:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\migrations\runner.py:1187: in upgrade
    migration.apply(self.engine)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

engine = Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-186\test_migration12_is_idempotent0\preservation.sqlite)

    def _apply_shared_bank_template_scope(engine: Engine) -> None:
        """CHANGE-017: allow one shared, industry-scoped template per BANK report type.

        Existing company-scoped roots are copied byte-for-byte in identity and remain
        attached to their historical versions. Child tables keep referencing the
        stable company_table_template table name.
        """
        if engine.dialect.name != "sqlite":
            raise RuntimeError("Shared BANK template scope migration supports SQLite only.")

        raw = engine.raw_connection()
        cursor = raw.cursor()
        try:
            cursor.execute("PRAGMA foreign_keys=OFF")
            cursor.execute("BEGIN IMMEDIATE")
            tables = {row[0] for row in cursor.execute(
                "SELECT name FROM sqlite_master WHERE type='table'").fetchall()}
            if "company_table_template" not in tables:
                raise RuntimeError("TEMPLATE_CATALOG_SCHEMA_INCOMPLETE")
            columns = {row[1] for row in cursor.execute(
                "PRAGMA table_info(company_table_template)").fetchall()}
            required = {"template_id", "company_id", "report_type_id", "created_at", "created_by"}
            if not required.issubset(columns):
                raise RuntimeError("TEMPLATE_CATALOG_SCHEMA_INCOMPLETE")

            if not {"scope_type", "industry_code"}.issubset(columns):
                reserved = cursor.execute(
                    "SELECT 1 FROM sqlite_master WHERE name='company_table_template__scope_new' LIMIT 1"
                ).fetchone()
                if reserved:
                    raise RuntimeError("TEMPLATE_SCOPE_RESERVED_TEMPORARY_NAME")
                invalid = cursor.execute(
                    "SELECT 1 FROM company_table_template WHERE company_id IS NULL "
                    "OR report_type_id NOT IN ('MONTHLY_ACTIVITY','PERIODIC_FINANCIAL') LIMIT 1"
                ).fetchone()
                if invalid:
                    raise RuntimeError("TEMPLATE_SCOPE_LEGACY_ROW_INVALID")
                cursor.execute(
                    "CREATE TABLE company_table_template__scope_new ("
                    "template_id VARCHAR(200) NOT NULL PRIMARY KEY, "
                    "scope_type VARCHAR(12) NOT NULL DEFAULT 'COMPANY', "
                    "company_id INTEGER NULL, industry_code VARCHAR(50) NULL, "
                    "report_type_id VARCHAR(40) NOT NULL, created_at DATETIME NOT NULL, "
                    "created_by VARCHAR(200) NOT NULL, "
                    "CONSTRAINT chk_company_template_scope CHECK ("
                    "(scope_type='COMPANY' AND company_id IS NOT NULL AND industry_code IS NULL) OR "
                    "(scope_type='INDUSTRY' AND company_id IS NULL AND industry_code='BANK')), "
                    "CONSTRAINT chk_template_id_nonempty CHECK (length(trim(template_id)) > 0), "
                    "FOREIGN KEY(company_id) REFERENCES companies(company_id) ON DELETE RESTRICT, "
                    "FOREIGN KEY(industry_code) REFERENCES industries(industry_code) ON DELETE RESTRICT, "
                    "FOREIGN KEY(report_type_id) REFERENCES canonical_report_types(report_type_id) ON DELETE RESTRICT)"
                )
                cursor.execute(
                    "INSERT INTO company_table_template__scope_new "
                    "(template_id,scope_type,company_id,industry_code,report_type_id,created_at,created_by) "
                    "SELECT template_id,'COMPANY',company_id,NULL,report_type_id,created_at,created_by "
                    "FROM company_table_template"
                )
                cursor.execute("DROP TABLE company_table_template")
                cursor.execute(
                    "ALTER TABLE company_table_template__scope_new RENAME TO company_table_template"
                )

            invalid_scope = cursor.execute(
                "SELECT 1 FROM company_table_template WHERE NOT ("
                "(scope_type='COMPANY' AND company_id IS NOT NULL AND industry_code IS NULL) OR "
                "(scope_type='INDUSTRY' AND company_id IS NULL AND industry_code='BANK')) LIMIT 1"
            ).fetchone()
            if invalid_scope:
                raise RuntimeError("TEMPLATE_SCOPE_EXISTING_ROW_INVALID")

            cursor.execute(
                "CREATE UNIQUE INDEX IF NOT EXISTS uq_company_template_report_type "
                "ON company_table_template(company_id,report_type_id) WHERE scope_type='COMPANY'"
            )
            cursor.execute(
                "CREATE UNIQUE INDEX IF NOT EXISTS uq_industry_template_report_type "
                "ON company_table_template(industry_code,report_type_id) WHERE scope_type='INDUSTRY'"
            )
            cursor.execute("DROP TRIGGER IF EXISTS trg_template_identity_immutable")
            cursor.execute("DROP TRIGGER IF EXISTS trg_template_identity_delete_guard")
            cursor.execute("DROP TRIGGER IF EXISTS trg_template_version_approval_guard")
            cursor.execute(
                "CREATE TRIGGER trg_template_identity_immutable BEFORE UPDATE ON company_table_template "
                "BEGIN SELECT RAISE(ABORT,'TEMPLATE_IDENTITY_IMMUTABLE'); END"
            )
            cursor.execute(
                "CREATE TRIGGER trg_template_identity_delete_guard BEFORE DELETE ON company_table_template "
                "BEGIN SELECT RAISE(ABORT,'TEMPLATE_IDENTITY_IMMUTABLE'); END"
            )
>           cursor.execute(
                "CREATE TRIGGER trg_template_version_approval_guard "
                "BEFORE UPDATE ON company_table_template_version "
                "WHEN OLD.status='DRAFT' AND NEW.status='APPROVED' AND NOT EXISTS ("
                "SELECT 1 FROM canonical_approvals a "
                "JOIN company_table_template t ON t.template_id=NEW.template_id "
                "WHERE a.approval_ref=NEW.approval_ref AND a.approval_kind='template' AND a.is_active=1 "
                "AND a.external_identity=(NEW.template_id || ':' || NEW.version_label || ':' || NEW.template_sha256) "
                "AND json_extract(a.scope_json,'$.report_type_id')=t.report_type_id "
                "AND json_extract(a.scope_json,'$.template_id')=NEW.template_id "
                "AND json_extract(a.scope_json,'$.template_version')=NEW.version_label "
                "AND lower(json_extract(a.scope_json,'$.template_sha256'))=lower(NEW.template_sha256) "
                "AND ((t.scope_type='COMPANY' AND EXISTS ("
                "SELECT 1 FROM canonical_identity_bindings b "
                "WHERE b.internal_id=t.company_id AND b.identity_kind='company' AND b.is_active=1 "
                "AND json_extract(a.scope_json,'$.company_id')=b.external_identity)) "
                "OR (t.scope_type='INDUSTRY' AND "
                "json_extract(a.scope_json,'$.industry_code')=t.industry_code AND EXISTS ("
                "SELECT 1 FROM canonical_identity_bindings ib "
                "JOIN canonical_approvals ia ON ia.approval_ref=ib.approval_ref "
                "JOIN industries i ON i.industry_id=ib.internal_id "
                "WHERE ib.identity_kind='industry' AND ib.external_identity=t.industry_code "
                "AND i.industry_code=t.industry_code AND ib.is_active=1 "
                "AND ia.approval_kind='industry' AND ia.external_identity=t.industry_code "
                "AND ia.is_active=1 AND ia.scope_json='{}'))) "
                "BEGIN SELECT RAISE(ABORT,'TEMPLATE_APPROVAL_INVALID'); END"
            )
E           sqlite3.OperationalError: near "BEGIN": syntax error

src\migrations\runner.py:849: OperationalError
___________________ test_migration_reaches_version_ten_without_forecast_tables_and_is_idempotent ___________________

    def test_migration_reaches_version_ten_without_forecast_tables_and_is_idempotent():
        engine = create_engine("sqlite:///:memory:")
        runner = MigrationRunner(engine)

>       assert runner.upgrade() == 13
               ^^^^^^^^^^^^^^^^

src\tests\test_stage1_database_integrity.py:34:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\migrations\runner.py:1187: in upgrade
    migration.apply(self.engine)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

engine = Engine(sqlite:///:memory:)

    def _apply_shared_bank_template_scope(engine: Engine) -> None:
        """CHANGE-017: allow one shared, industry-scoped template per BANK report type.

        Existing company-scoped roots are copied byte-for-byte in identity and remain
        attached to their historical versions. Child tables keep referencing the
        stable company_table_template table name.
        """
        if engine.dialect.name != "sqlite":
            raise RuntimeError("Shared BANK template scope migration supports SQLite only.")

        raw = engine.raw_connection()
        cursor = raw.cursor()
        try:
            cursor.execute("PRAGMA foreign_keys=OFF")
            cursor.execute("BEGIN IMMEDIATE")
            tables = {row[0] for row in cursor.execute(
                "SELECT name FROM sqlite_master WHERE type='table'").fetchall()}
            if "company_table_template" not in tables:
                raise RuntimeError("TEMPLATE_CATALOG_SCHEMA_INCOMPLETE")
            columns = {row[1] for row in cursor.execute(
                "PRAGMA table_info(company_table_template)").fetchall()}
            required = {"template_id", "company_id", "report_type_id", "created_at", "created_by"}
            if not required.issubset(columns):
                raise RuntimeError("TEMPLATE_CATALOG_SCHEMA_INCOMPLETE")

            if not {"scope_type", "industry_code"}.issubset(columns):
                reserved = cursor.execute(
                    "SELECT 1 FROM sqlite_master WHERE name='company_table_template__scope_new' LIMIT 1"
                ).fetchone()
                if reserved:
                    raise RuntimeError("TEMPLATE_SCOPE_RESERVED_TEMPORARY_NAME")
                invalid = cursor.execute(
                    "SELECT 1 FROM company_table_template WHERE company_id IS NULL "
                    "OR report_type_id NOT IN ('MONTHLY_ACTIVITY','PERIODIC_FINANCIAL') LIMIT 1"
                ).fetchone()
                if invalid:
                    raise RuntimeError("TEMPLATE_SCOPE_LEGACY_ROW_INVALID")
                cursor.execute(
                    "CREATE TABLE company_table_template__scope_new ("
                    "template_id VARCHAR(200) NOT NULL PRIMARY KEY, "
                    "scope_type VARCHAR(12) NOT NULL DEFAULT 'COMPANY', "
                    "company_id INTEGER NULL, industry_code VARCHAR(50) NULL, "
                    "report_type_id VARCHAR(40) NOT NULL, created_at DATETIME NOT NULL, "
                    "created_by VARCHAR(200) NOT NULL, "
                    "CONSTRAINT chk_company_template_scope CHECK ("
                    "(scope_type='COMPANY' AND company_id IS NOT NULL AND industry_code IS NULL) OR "
                    "(scope_type='INDUSTRY' AND company_id IS NULL AND industry_code='BANK')), "
                    "CONSTRAINT chk_template_id_nonempty CHECK (length(trim(template_id)) > 0), "
                    "FOREIGN KEY(company_id) REFERENCES companies(company_id) ON DELETE RESTRICT, "
                    "FOREIGN KEY(industry_code) REFERENCES industries(industry_code) ON DELETE RESTRICT, "
                    "FOREIGN KEY(report_type_id) REFERENCES canonical_report_types(report_type_id) ON DELETE RESTRICT)"
                )
                cursor.execute(
                    "INSERT INTO company_table_template__scope_new "
                    "(template_id,scope_type,company_id,industry_code,report_type_id,created_at,created_by) "
                    "SELECT template_id,'COMPANY',company_id,NULL,report_type_id,created_at,created_by "
                    "FROM company_table_template"
                )
                cursor.execute("DROP TABLE company_table_template")
                cursor.execute(
                    "ALTER TABLE company_table_template__scope_new RENAME TO company_table_template"
                )

            invalid_scope = cursor.execute(
                "SELECT 1 FROM company_table_template WHERE NOT ("
                "(scope_type='COMPANY' AND company_id IS NOT NULL AND industry_code IS NULL) OR "
                "(scope_type='INDUSTRY' AND company_id IS NULL AND industry_code='BANK')) LIMIT 1"
            ).fetchone()
            if invalid_scope:
                raise RuntimeError("TEMPLATE_SCOPE_EXISTING_ROW_INVALID")

            cursor.execute(
                "CREATE UNIQUE INDEX IF NOT EXISTS uq_company_template_report_type "
                "ON company_table_template(company_id,report_type_id) WHERE scope_type='COMPANY'"
            )
            cursor.execute(
                "CREATE UNIQUE INDEX IF NOT EXISTS uq_industry_template_report_type "
                "ON company_table_template(industry_code,report_type_id) WHERE scope_type='INDUSTRY'"
            )
            cursor.execute("DROP TRIGGER IF EXISTS trg_template_identity_immutable")
            cursor.execute("DROP TRIGGER IF EXISTS trg_template_identity_delete_guard")
            cursor.execute("DROP TRIGGER IF EXISTS trg_template_version_approval_guard")
            cursor.execute(
                "CREATE TRIGGER trg_template_identity_immutable BEFORE UPDATE ON company_table_template "
                "BEGIN SELECT RAISE(ABORT,'TEMPLATE_IDENTITY_IMMUTABLE'); END"
            )
            cursor.execute(
                "CREATE TRIGGER trg_template_identity_delete_guard BEFORE DELETE ON company_table_template "
                "BEGIN SELECT RAISE(ABORT,'TEMPLATE_IDENTITY_IMMUTABLE'); END"
            )
>           cursor.execute(
                "CREATE TRIGGER trg_template_version_approval_guard "
                "BEFORE UPDATE ON company_table_template_version "
                "WHEN OLD.status='DRAFT' AND NEW.status='APPROVED' AND NOT EXISTS ("
                "SELECT 1 FROM canonical_approvals a "
                "JOIN company_table_template t ON t.template_id=NEW.template_id "
                "WHERE a.approval_ref=NEW.approval_ref AND a.approval_kind='template' AND a.is_active=1 "
                "AND a.external_identity=(NEW.template_id || ':' || NEW.version_label || ':' || NEW.template_sha256) "
                "AND json_extract(a.scope_json,'$.report_type_id')=t.report_type_id "
                "AND json_extract(a.scope_json,'$.template_id')=NEW.template_id "
                "AND json_extract(a.scope_json,'$.template_version')=NEW.version_label "
                "AND lower(json_extract(a.scope_json,'$.template_sha256'))=lower(NEW.template_sha256) "
                "AND ((t.scope_type='COMPANY' AND EXISTS ("
                "SELECT 1 FROM canonical_identity_bindings b "
                "WHERE b.internal_id=t.company_id AND b.identity_kind='company' AND b.is_active=1 "
                "AND json_extract(a.scope_json,'$.company_id')=b.external_identity)) "
                "OR (t.scope_type='INDUSTRY' AND "
                "json_extract(a.scope_json,'$.industry_code')=t.industry_code AND EXISTS ("
                "SELECT 1 FROM canonical_identity_bindings ib "
                "JOIN canonical_approvals ia ON ia.approval_ref=ib.approval_ref "
                "JOIN industries i ON i.industry_id=ib.internal_id "
                "WHERE ib.identity_kind='industry' AND ib.external_identity=t.industry_code "
                "AND i.industry_code=t.industry_code AND ib.is_active=1 "
                "AND ia.approval_kind='industry' AND ia.external_identity=t.industry_code "
                "AND ia.is_active=1 AND ia.scope_json='{}'))) "
                "BEGIN SELECT RAISE(ABORT,'TEMPLATE_APPROVAL_INVALID'); END"
            )
E           sqlite3.OperationalError: near "BEGIN": syntax error

src\migrations\runner.py:849: OperationalError
_____________________ test_version_seven_upgrade_removes_only_legacy_forecast_tables_and_rows ______________________

    def test_version_seven_upgrade_removes_only_legacy_forecast_tables_and_rows():
        engine = create_engine("sqlite:///:memory:")
        Base.metadata.create_all(bind=engine)
        LegacyForecastBase.metadata.create_all(bind=engine)
        with engine.begin() as connection:
            connection.execute(text("CREATE TABLE schema_migrations (version INTEGER PRIMARY KEY, name VARCHAR(200) NOT NULL, applied_at DATETIME NOT NULL)"))
            for version in range(1, 8):
                connection.execute(text("INSERT INTO schema_migrations (version, name, applied_at) VALUES (:v, :n, '2024-01-01')"), {"v": version, "n": f"migration_{version}"})
            connection.execute(text("INSERT INTO raw_financial_facts (company_id, report_version_id, period_id, raw_item_name) VALUES (1, 1, 1, 'preserve-me')"))
            connection.execute(text("INSERT INTO normalized_financial_facts (company_id, period_id, metric_id, raw_fact_id, value_irr, source_report_version_id, quality_status) VALUES (1, 1, 1, 1, 123, 1, 'VALID')"))
            connection.execute(text("INSERT INTO reports (company_id, report_type, title, financial_period_id, is_correction) VALUES (1, 'QUARTERLY', 'preserve-report', 1, 0)"))
            connection.execute(text("INSERT INTO report_versions (report_id, version_number, publication_datetime, is_current_version, is_restated) VALUES (1, 1, '2024-01-01', 1, 0)"))
            connection.execute(text("INSERT INTO share_count_history (company_id, effective_date, shares_outstanding, capital, source) VALUES (1, '2024-01-01', 1000, 1000, 'preserve-share')"))
            connection.execute(text("INSERT INTO corporate_actions (company_id, effective_date, action_type, source) VALUES (1, '2024-02-01', 'SPLIT', 'preserve-action')"))
            connection.execute(text("INSERT INTO forecast_versions (company_id, forecast_period_id, forecast_horizon, scenario, version_number, forecast_timestamp, data_cutoff_datetime, model_version, forecast_method, data_quality, baseline_method, industry_code) VALUES (1, 1, '12M', 'BASE', 1, '2024-01-01', '2023-12-31', 'V1', 'test', 'OK', 'test', 'T')"))
            forecast_id = connection.execute(text("SELECT forecast_version_id FROM forecast_versions")).scalar_one()
            connection.execute(text("INSERT INTO forecast_input_refs (forecast_version_id, fact_key) VALUES (:id, 'REV')"), {"id": forecast_id})

        runner = MigrationRunner(engine)
>       assert runner.upgrade() == 13
               ^^^^^^^^^^^^^^^^

src\tests\test_stage1_database_integrity.py:78:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\migrations\runner.py:1187: in upgrade
    migration.apply(self.engine)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

engine = Engine(sqlite:///:memory:)

    def _apply_shared_bank_template_scope(engine: Engine) -> None:
        """CHANGE-017: allow one shared, industry-scoped template per BANK report type.

        Existing company-scoped roots are copied byte-for-byte in identity and remain
        attached to their historical versions. Child tables keep referencing the
        stable company_table_template table name.
        """
        if engine.dialect.name != "sqlite":
            raise RuntimeError("Shared BANK template scope migration supports SQLite only.")

        raw = engine.raw_connection()
        cursor = raw.cursor()
        try:
            cursor.execute("PRAGMA foreign_keys=OFF")
            cursor.execute("BEGIN IMMEDIATE")
            tables = {row[0] for row in cursor.execute(
                "SELECT name FROM sqlite_master WHERE type='table'").fetchall()}
            if "company_table_template" not in tables:
                raise RuntimeError("TEMPLATE_CATALOG_SCHEMA_INCOMPLETE")
            columns = {row[1] for row in cursor.execute(
                "PRAGMA table_info(company_table_template)").fetchall()}
            required = {"template_id", "company_id", "report_type_id", "created_at", "created_by"}
            if not required.issubset(columns):
                raise RuntimeError("TEMPLATE_CATALOG_SCHEMA_INCOMPLETE")

            if not {"scope_type", "industry_code"}.issubset(columns):
                reserved = cursor.execute(
                    "SELECT 1 FROM sqlite_master WHERE name='company_table_template__scope_new' LIMIT 1"
                ).fetchone()
                if reserved:
                    raise RuntimeError("TEMPLATE_SCOPE_RESERVED_TEMPORARY_NAME")
                invalid = cursor.execute(
                    "SELECT 1 FROM company_table_template WHERE company_id IS NULL "
                    "OR report_type_id NOT IN ('MONTHLY_ACTIVITY','PERIODIC_FINANCIAL') LIMIT 1"
                ).fetchone()
                if invalid:
                    raise RuntimeError("TEMPLATE_SCOPE_LEGACY_ROW_INVALID")
                cursor.execute(
                    "CREATE TABLE company_table_template__scope_new ("
                    "template_id VARCHAR(200) NOT NULL PRIMARY KEY, "
                    "scope_type VARCHAR(12) NOT NULL DEFAULT 'COMPANY', "
                    "company_id INTEGER NULL, industry_code VARCHAR(50) NULL, "
                    "report_type_id VARCHAR(40) NOT NULL, created_at DATETIME NOT NULL, "
                    "created_by VARCHAR(200) NOT NULL, "
                    "CONSTRAINT chk_company_template_scope CHECK ("
                    "(scope_type='COMPANY' AND company_id IS NOT NULL AND industry_code IS NULL) OR "
                    "(scope_type='INDUSTRY' AND company_id IS NULL AND industry_code='BANK')), "
                    "CONSTRAINT chk_template_id_nonempty CHECK (length(trim(template_id)) > 0), "
                    "FOREIGN KEY(company_id) REFERENCES companies(company_id) ON DELETE RESTRICT, "
                    "FOREIGN KEY(industry_code) REFERENCES industries(industry_code) ON DELETE RESTRICT, "
                    "FOREIGN KEY(report_type_id) REFERENCES canonical_report_types(report_type_id) ON DELETE RESTRICT)"
                )
                cursor.execute(
                    "INSERT INTO company_table_template__scope_new "
                    "(template_id,scope_type,company_id,industry_code,report_type_id,created_at,created_by) "
                    "SELECT template_id,'COMPANY',company_id,NULL,report_type_id,created_at,created_by "
                    "FROM company_table_template"
                )
                cursor.execute("DROP TABLE company_table_template")
                cursor.execute(
                    "ALTER TABLE company_table_template__scope_new RENAME TO company_table_template"
                )

            invalid_scope = cursor.execute(
                "SELECT 1 FROM company_table_template WHERE NOT ("
                "(scope_type='COMPANY' AND company_id IS NOT NULL AND industry_code IS NULL) OR "
                "(scope_type='INDUSTRY' AND company_id IS NULL AND industry_code='BANK')) LIMIT 1"
            ).fetchone()
            if invalid_scope:
                raise RuntimeError("TEMPLATE_SCOPE_EXISTING_ROW_INVALID")

            cursor.execute(
                "CREATE UNIQUE INDEX IF NOT EXISTS uq_company_template_report_type "
                "ON company_table_template(company_id,report_type_id) WHERE scope_type='COMPANY'"
            )
            cursor.execute(
                "CREATE UNIQUE INDEX IF NOT EXISTS uq_industry_template_report_type "
                "ON company_table_template(industry_code,report_type_id) WHERE scope_type='INDUSTRY'"
            )
            cursor.execute("DROP TRIGGER IF EXISTS trg_template_identity_immutable")
            cursor.execute("DROP TRIGGER IF EXISTS trg_template_identity_delete_guard")
            cursor.execute("DROP TRIGGER IF EXISTS trg_template_version_approval_guard")
            cursor.execute(
                "CREATE TRIGGER trg_template_identity_immutable BEFORE UPDATE ON company_table_template "
                "BEGIN SELECT RAISE(ABORT,'TEMPLATE_IDENTITY_IMMUTABLE'); END"
            )
            cursor.execute(
                "CREATE TRIGGER trg_template_identity_delete_guard BEFORE DELETE ON company_table_template "
                "BEGIN SELECT RAISE(ABORT,'TEMPLATE_IDENTITY_IMMUTABLE'); END"
            )
>           cursor.execute(
                "CREATE TRIGGER trg_template_version_approval_guard "
                "BEFORE UPDATE ON company_table_template_version "
                "WHEN OLD.status='DRAFT' AND NEW.status='APPROVED' AND NOT EXISTS ("
                "SELECT 1 FROM canonical_approvals a "
                "JOIN company_table_template t ON t.template_id=NEW.template_id "
                "WHERE a.approval_ref=NEW.approval_ref AND a.approval_kind='template' AND a.is_active=1 "
                "AND a.external_identity=(NEW.template_id || ':' || NEW.version_label || ':' || NEW.template_sha256) "
                "AND json_extract(a.scope_json,'$.report_type_id')=t.report_type_id "
                "AND json_extract(a.scope_json,'$.template_id')=NEW.template_id "
                "AND json_extract(a.scope_json,'$.template_version')=NEW.version_label "
                "AND lower(json_extract(a.scope_json,'$.template_sha256'))=lower(NEW.template_sha256) "
                "AND ((t.scope_type='COMPANY' AND EXISTS ("
                "SELECT 1 FROM canonical_identity_bindings b "
                "WHERE b.internal_id=t.company_id AND b.identity_kind='company' AND b.is_active=1 "
                "AND json_extract(a.scope_json,'$.company_id')=b.external_identity)) "
                "OR (t.scope_type='INDUSTRY' AND "
                "json_extract(a.scope_json,'$.industry_code')=t.industry_code AND EXISTS ("
                "SELECT 1 FROM canonical_identity_bindings ib "
                "JOIN canonical_approvals ia ON ia.approval_ref=ib.approval_ref "
                "JOIN industries i ON i.industry_id=ib.internal_id "
                "WHERE ib.identity_kind='industry' AND ib.external_identity=t.industry_code "
                "AND i.industry_code=t.industry_code AND ib.is_active=1 "
                "AND ia.approval_kind='industry' AND ia.external_identity=t.industry_code "
                "AND ia.is_active=1 AND ia.scope_json='{}'))) "
                "BEGIN SELECT RAISE(ABORT,'TEMPLATE_APPROVAL_INVALID'); END"
            )
E           sqlite3.OperationalError: near "BEGIN": syntax error

src\migrations\runner.py:849: OperationalError
_________________________ test_migration_runner_upgrades_empty_database_and_is_idempotent __________________________

    def test_migration_runner_upgrades_empty_database_and_is_idempotent():
        migration_engine = create_engine("sqlite:///:memory:")
        runner = MigrationRunner(migration_engine)
        assert runner.current_version() == 0
>       assert runner.upgrade() == 13
               ^^^^^^^^^^^^^^^^

src\tests\test_stage1_rules.py:262:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\migrations\runner.py:1187: in upgrade
    migration.apply(self.engine)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

engine = Engine(sqlite:///:memory:)

    def _apply_shared_bank_template_scope(engine: Engine) -> None:
        """CHANGE-017: allow one shared, industry-scoped template per BANK report type.

        Existing company-scoped roots are copied byte-for-byte in identity and remain
        attached to their historical versions. Child tables keep referencing the
        stable company_table_template table name.
        """
        if engine.dialect.name != "sqlite":
            raise RuntimeError("Shared BANK template scope migration supports SQLite only.")

        raw = engine.raw_connection()
        cursor = raw.cursor()
        try:
            cursor.execute("PRAGMA foreign_keys=OFF")
            cursor.execute("BEGIN IMMEDIATE")
            tables = {row[0] for row in cursor.execute(
                "SELECT name FROM sqlite_master WHERE type='table'").fetchall()}
            if "company_table_template" not in tables:
                raise RuntimeError("TEMPLATE_CATALOG_SCHEMA_INCOMPLETE")
            columns = {row[1] for row in cursor.execute(
                "PRAGMA table_info(company_table_template)").fetchall()}
            required = {"template_id", "company_id", "report_type_id", "created_at", "created_by"}
            if not required.issubset(columns):
                raise RuntimeError("TEMPLATE_CATALOG_SCHEMA_INCOMPLETE")

            if not {"scope_type", "industry_code"}.issubset(columns):
                reserved = cursor.execute(
                    "SELECT 1 FROM sqlite_master WHERE name='company_table_template__scope_new' LIMIT 1"
                ).fetchone()
                if reserved:
                    raise RuntimeError("TEMPLATE_SCOPE_RESERVED_TEMPORARY_NAME")
                invalid = cursor.execute(
                    "SELECT 1 FROM company_table_template WHERE company_id IS NULL "
                    "OR report_type_id NOT IN ('MONTHLY_ACTIVITY','PERIODIC_FINANCIAL') LIMIT 1"
                ).fetchone()
                if invalid:
                    raise RuntimeError("TEMPLATE_SCOPE_LEGACY_ROW_INVALID")
                cursor.execute(
                    "CREATE TABLE company_table_template__scope_new ("
                    "template_id VARCHAR(200) NOT NULL PRIMARY KEY, "
                    "scope_type VARCHAR(12) NOT NULL DEFAULT 'COMPANY', "
                    "company_id INTEGER NULL, industry_code VARCHAR(50) NULL, "
                    "report_type_id VARCHAR(40) NOT NULL, created_at DATETIME NOT NULL, "
                    "created_by VARCHAR(200) NOT NULL, "
                    "CONSTRAINT chk_company_template_scope CHECK ("
                    "(scope_type='COMPANY' AND company_id IS NOT NULL AND industry_code IS NULL) OR "
                    "(scope_type='INDUSTRY' AND company_id IS NULL AND industry_code='BANK')), "
                    "CONSTRAINT chk_template_id_nonempty CHECK (length(trim(template_id)) > 0), "
                    "FOREIGN KEY(company_id) REFERENCES companies(company_id) ON DELETE RESTRICT, "
                    "FOREIGN KEY(industry_code) REFERENCES industries(industry_code) ON DELETE RESTRICT, "
                    "FOREIGN KEY(report_type_id) REFERENCES canonical_report_types(report_type_id) ON DELETE RESTRICT)"
                )
                cursor.execute(
                    "INSERT INTO company_table_template__scope_new "
                    "(template_id,scope_type,company_id,industry_code,report_type_id,created_at,created_by) "
                    "SELECT template_id,'COMPANY',company_id,NULL,report_type_id,created_at,created_by "
                    "FROM company_table_template"
                )
                cursor.execute("DROP TABLE company_table_template")
                cursor.execute(
                    "ALTER TABLE company_table_template__scope_new RENAME TO company_table_template"
                )

            invalid_scope = cursor.execute(
                "SELECT 1 FROM company_table_template WHERE NOT ("
                "(scope_type='COMPANY' AND company_id IS NOT NULL AND industry_code IS NULL) OR "
                "(scope_type='INDUSTRY' AND company_id IS NULL AND industry_code='BANK')) LIMIT 1"
            ).fetchone()
            if invalid_scope:
                raise RuntimeError("TEMPLATE_SCOPE_EXISTING_ROW_INVALID")

            cursor.execute(
                "CREATE UNIQUE INDEX IF NOT EXISTS uq_company_template_report_type "
                "ON company_table_template(company_id,report_type_id) WHERE scope_type='COMPANY'"
            )
            cursor.execute(
                "CREATE UNIQUE INDEX IF NOT EXISTS uq_industry_template_report_type "
                "ON company_table_template(industry_code,report_type_id) WHERE scope_type='INDUSTRY'"
            )
            cursor.execute("DROP TRIGGER IF EXISTS trg_template_identity_immutable")
            cursor.execute("DROP TRIGGER IF EXISTS trg_template_identity_delete_guard")
            cursor.execute("DROP TRIGGER IF EXISTS trg_template_version_approval_guard")
            cursor.execute(
                "CREATE TRIGGER trg_template_identity_immutable BEFORE UPDATE ON company_table_template "
                "BEGIN SELECT RAISE(ABORT,'TEMPLATE_IDENTITY_IMMUTABLE'); END"
            )
            cursor.execute(
                "CREATE TRIGGER trg_template_identity_delete_guard BEFORE DELETE ON company_table_template "
                "BEGIN SELECT RAISE(ABORT,'TEMPLATE_IDENTITY_IMMUTABLE'); END"
            )
>           cursor.execute(
                "CREATE TRIGGER trg_template_version_approval_guard "
                "BEFORE UPDATE ON company_table_template_version "
                "WHEN OLD.status='DRAFT' AND NEW.status='APPROVED' AND NOT EXISTS ("
                "SELECT 1 FROM canonical_approvals a "
                "JOIN company_table_template t ON t.template_id=NEW.template_id "
                "WHERE a.approval_ref=NEW.approval_ref AND a.approval_kind='template' AND a.is_active=1 "
                "AND a.external_identity=(NEW.template_id || ':' || NEW.version_label || ':' || NEW.template_sha256) "
                "AND json_extract(a.scope_json,'$.report_type_id')=t.report_type_id "
                "AND json_extract(a.scope_json,'$.template_id')=NEW.template_id "
                "AND json_extract(a.scope_json,'$.template_version')=NEW.version_label "
                "AND lower(json_extract(a.scope_json,'$.template_sha256'))=lower(NEW.template_sha256) "
                "AND ((t.scope_type='COMPANY' AND EXISTS ("
                "SELECT 1 FROM canonical_identity_bindings b "
                "WHERE b.internal_id=t.company_id AND b.identity_kind='company' AND b.is_active=1 "
                "AND json_extract(a.scope_json,'$.company_id')=b.external_identity)) "
                "OR (t.scope_type='INDUSTRY' AND "
                "json_extract(a.scope_json,'$.industry_code')=t.industry_code AND EXISTS ("
                "SELECT 1 FROM canonical_identity_bindings ib "
                "JOIN canonical_approvals ia ON ia.approval_ref=ib.approval_ref "
                "JOIN industries i ON i.industry_id=ib.internal_id "
                "WHERE ib.identity_kind='industry' AND ib.external_identity=t.industry_code "
                "AND i.industry_code=t.industry_code AND ib.is_active=1 "
                "AND ia.approval_kind='industry' AND ia.external_identity=t.industry_code "
                "AND ia.is_active=1 AND ia.scope_json='{}'))) "
                "BEGIN SELECT RAISE(ABORT,'TEMPLATE_APPROVAL_INVALID'); END"
            )
E           sqlite3.OperationalError: near "BEGIN": syntax error

src\migrations\runner.py:849: OperationalError
______________________________ test_production_path_is_deterministic_without_storage _______________________________

    def test_production_path_is_deterministic_without_storage():
        def _run():
            engine = create_engine("sqlite:///:memory:")
            MigrationRunner(engine).upgrade()
            session = sessionmaker(bind=engine)()
            try:
                _seed_stage1(session)
                return generate_forecast(
                    session, COMPANY_ID, PERIOD_ID, **_production_kwargs())
            finally:
                session.close()

>       first = _run()
                ^^^^^^

src\tests\test_stage5_forecast.py:1347:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\tests\test_stage5_forecast.py:1338: in _run
    MigrationRunner(engine).upgrade()
src\migrations\runner.py:1187: in upgrade
    migration.apply(self.engine)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

engine = Engine(sqlite:///:memory:)

    def _apply_shared_bank_template_scope(engine: Engine) -> None:
        """CHANGE-017: allow one shared, industry-scoped template per BANK report type.

        Existing company-scoped roots are copied byte-for-byte in identity and remain
        attached to their historical versions. Child tables keep referencing the
        stable company_table_template table name.
        """
        if engine.dialect.name != "sqlite":
            raise RuntimeError("Shared BANK template scope migration supports SQLite only.")

        raw = engine.raw_connection()
        cursor = raw.cursor()
        try:
            cursor.execute("PRAGMA foreign_keys=OFF")
            cursor.execute("BEGIN IMMEDIATE")
            tables = {row[0] for row in cursor.execute(
                "SELECT name FROM sqlite_master WHERE type='table'").fetchall()}
            if "company_table_template" not in tables:
                raise RuntimeError("TEMPLATE_CATALOG_SCHEMA_INCOMPLETE")
            columns = {row[1] for row in cursor.execute(
                "PRAGMA table_info(company_table_template)").fetchall()}
            required = {"template_id", "company_id", "report_type_id", "created_at", "created_by"}
            if not required.issubset(columns):
                raise RuntimeError("TEMPLATE_CATALOG_SCHEMA_INCOMPLETE")

            if not {"scope_type", "industry_code"}.issubset(columns):
                reserved = cursor.execute(
                    "SELECT 1 FROM sqlite_master WHERE name='company_table_template__scope_new' LIMIT 1"
                ).fetchone()
                if reserved:
                    raise RuntimeError("TEMPLATE_SCOPE_RESERVED_TEMPORARY_NAME")
                invalid = cursor.execute(
                    "SELECT 1 FROM company_table_template WHERE company_id IS NULL "
                    "OR report_type_id NOT IN ('MONTHLY_ACTIVITY','PERIODIC_FINANCIAL') LIMIT 1"
                ).fetchone()
                if invalid:
                    raise RuntimeError("TEMPLATE_SCOPE_LEGACY_ROW_INVALID")
                cursor.execute(
                    "CREATE TABLE company_table_template__scope_new ("
                    "template_id VARCHAR(200) NOT NULL PRIMARY KEY, "
                    "scope_type VARCHAR(12) NOT NULL DEFAULT 'COMPANY', "
                    "company_id INTEGER NULL, industry_code VARCHAR(50) NULL, "
                    "report_type_id VARCHAR(40) NOT NULL, created_at DATETIME NOT NULL, "
                    "created_by VARCHAR(200) NOT NULL, "
                    "CONSTRAINT chk_company_template_scope CHECK ("
                    "(scope_type='COMPANY' AND company_id IS NOT NULL AND industry_code IS NULL) OR "
                    "(scope_type='INDUSTRY' AND company_id IS NULL AND industry_code='BANK')), "
                    "CONSTRAINT chk_template_id_nonempty CHECK (length(trim(template_id)) > 0), "
                    "FOREIGN KEY(company_id) REFERENCES companies(company_id) ON DELETE RESTRICT, "
                    "FOREIGN KEY(industry_code) REFERENCES industries(industry_code) ON DELETE RESTRICT, "
                    "FOREIGN KEY(report_type_id) REFERENCES canonical_report_types(report_type_id) ON DELETE RESTRICT)"
                )
                cursor.execute(
                    "INSERT INTO company_table_template__scope_new "
                    "(template_id,scope_type,company_id,industry_code,report_type_id,created_at,created_by) "
                    "SELECT template_id,'COMPANY',company_id,NULL,report_type_id,created_at,created_by "
                    "FROM company_table_template"
                )
                cursor.execute("DROP TABLE company_table_template")
                cursor.execute(
                    "ALTER TABLE company_table_template__scope_new RENAME TO company_table_template"
                )

            invalid_scope = cursor.execute(
                "SELECT 1 FROM company_table_template WHERE NOT ("
                "(scope_type='COMPANY' AND company_id IS NOT NULL AND industry_code IS NULL) OR "
                "(scope_type='INDUSTRY' AND company_id IS NULL AND industry_code='BANK')) LIMIT 1"
            ).fetchone()
            if invalid_scope:
                raise RuntimeError("TEMPLATE_SCOPE_EXISTING_ROW_INVALID")

            cursor.execute(
                "CREATE UNIQUE INDEX IF NOT EXISTS uq_company_template_report_type "
                "ON company_table_template(company_id,report_type_id) WHERE scope_type='COMPANY'"
            )
            cursor.execute(
                "CREATE UNIQUE INDEX IF NOT EXISTS uq_industry_template_report_type "
                "ON company_table_template(industry_code,report_type_id) WHERE scope_type='INDUSTRY'"
            )
            cursor.execute("DROP TRIGGER IF EXISTS trg_template_identity_immutable")
            cursor.execute("DROP TRIGGER IF EXISTS trg_template_identity_delete_guard")
            cursor.execute("DROP TRIGGER IF EXISTS trg_template_version_approval_guard")
            cursor.execute(
                "CREATE TRIGGER trg_template_identity_immutable BEFORE UPDATE ON company_table_template "
                "BEGIN SELECT RAISE(ABORT,'TEMPLATE_IDENTITY_IMMUTABLE'); END"
            )
            cursor.execute(
                "CREATE TRIGGER trg_template_identity_delete_guard BEFORE DELETE ON company_table_template "
                "BEGIN SELECT RAISE(ABORT,'TEMPLATE_IDENTITY_IMMUTABLE'); END"
            )
>           cursor.execute(
                "CREATE TRIGGER trg_template_version_approval_guard "
                "BEFORE UPDATE ON company_table_template_version "
                "WHEN OLD.status='DRAFT' AND NEW.status='APPROVED' AND NOT EXISTS ("
                "SELECT 1 FROM canonical_approvals a "
                "JOIN company_table_template t ON t.template_id=NEW.template_id "
                "WHERE a.approval_ref=NEW.approval_ref AND a.approval_kind='template' AND a.is_active=1 "
                "AND a.external_identity=(NEW.template_id || ':' || NEW.version_label || ':' || NEW.template_sha256) "
                "AND json_extract(a.scope_json,'$.report_type_id')=t.report_type_id "
                "AND json_extract(a.scope_json,'$.template_id')=NEW.template_id "
                "AND json_extract(a.scope_json,'$.template_version')=NEW.version_label "
                "AND lower(json_extract(a.scope_json,'$.template_sha256'))=lower(NEW.template_sha256) "
                "AND ((t.scope_type='COMPANY' AND EXISTS ("
                "SELECT 1 FROM canonical_identity_bindings b "
                "WHERE b.internal_id=t.company_id AND b.identity_kind='company' AND b.is_active=1 "
                "AND json_extract(a.scope_json,'$.company_id')=b.external_identity)) "
                "OR (t.scope_type='INDUSTRY' AND "
                "json_extract(a.scope_json,'$.industry_code')=t.industry_code AND EXISTS ("
                "SELECT 1 FROM canonical_identity_bindings ib "
                "JOIN canonical_approvals ia ON ia.approval_ref=ib.approval_ref "
                "JOIN industries i ON i.industry_id=ib.internal_id "
                "WHERE ib.identity_kind='industry' AND ib.external_identity=t.industry_code "
                "AND i.industry_code=t.industry_code AND ib.is_active=1 "
                "AND ia.approval_kind='industry' AND ia.external_identity=t.industry_code "
                "AND ia.is_active=1 AND ia.scope_json='{}'))) "
                "BEGIN SELECT RAISE(ABORT,'TEMPLATE_APPROVAL_INVALID'); END"
            )
E           sqlite3.OperationalError: near "BEGIN": syntax error

src\migrations\runner.py:849: OperationalError
______________________ test_runner_empty_upgrade_repeated_upgrade_and_single_history_entries _______________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-186/test_runner_empty_upgrade_repe0')

    def test_runner_empty_upgrade_repeated_upgrade_and_single_history_entries(tmp_path):
        empty_engine = create_engine(f"sqlite:///{tmp_path / 'empty.sqlite'}")
        runner = MigrationRunner(empty_engine)
>       assert runner.upgrade() == runner.upgrade() == 13
               ^^^^^^^^^^^^^^^^

src\tests\test_task017_model_constraints.py:213:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\migrations\runner.py:1187: in upgrade
    migration.apply(self.engine)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

engine = Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-186\test_runner_empty_upgrade_repe0\empty.sqlite)

    def _apply_shared_bank_template_scope(engine: Engine) -> None:
        """CHANGE-017: allow one shared, industry-scoped template per BANK report type.

        Existing company-scoped roots are copied byte-for-byte in identity and remain
        attached to their historical versions. Child tables keep referencing the
        stable company_table_template table name.
        """
        if engine.dialect.name != "sqlite":
            raise RuntimeError("Shared BANK template scope migration supports SQLite only.")

        raw = engine.raw_connection()
        cursor = raw.cursor()
        try:
            cursor.execute("PRAGMA foreign_keys=OFF")
            cursor.execute("BEGIN IMMEDIATE")
            tables = {row[0] for row in cursor.execute(
                "SELECT name FROM sqlite_master WHERE type='table'").fetchall()}
            if "company_table_template" not in tables:
                raise RuntimeError("TEMPLATE_CATALOG_SCHEMA_INCOMPLETE")
            columns = {row[1] for row in cursor.execute(
                "PRAGMA table_info(company_table_template)").fetchall()}
            required = {"template_id", "company_id", "report_type_id", "created_at", "created_by"}
            if not required.issubset(columns):
                raise RuntimeError("TEMPLATE_CATALOG_SCHEMA_INCOMPLETE")

            if not {"scope_type", "industry_code"}.issubset(columns):
                reserved = cursor.execute(
                    "SELECT 1 FROM sqlite_master WHERE name='company_table_template__scope_new' LIMIT 1"
                ).fetchone()
                if reserved:
                    raise RuntimeError("TEMPLATE_SCOPE_RESERVED_TEMPORARY_NAME")
                invalid = cursor.execute(
                    "SELECT 1 FROM company_table_template WHERE company_id IS NULL "
                    "OR report_type_id NOT IN ('MONTHLY_ACTIVITY','PERIODIC_FINANCIAL') LIMIT 1"
                ).fetchone()
                if invalid:
                    raise RuntimeError("TEMPLATE_SCOPE_LEGACY_ROW_INVALID")
                cursor.execute(
                    "CREATE TABLE company_table_template__scope_new ("
                    "template_id VARCHAR(200) NOT NULL PRIMARY KEY, "
                    "scope_type VARCHAR(12) NOT NULL DEFAULT 'COMPANY', "
                    "company_id INTEGER NULL, industry_code VARCHAR(50) NULL, "
                    "report_type_id VARCHAR(40) NOT NULL, created_at DATETIME NOT NULL, "
                    "created_by VARCHAR(200) NOT NULL, "
                    "CONSTRAINT chk_company_template_scope CHECK ("
                    "(scope_type='COMPANY' AND company_id IS NOT NULL AND industry_code IS NULL) OR "
                    "(scope_type='INDUSTRY' AND company_id IS NULL AND industry_code='BANK')), "
                    "CONSTRAINT chk_template_id_nonempty CHECK (length(trim(template_id)) > 0), "
                    "FOREIGN KEY(company_id) REFERENCES companies(company_id) ON DELETE RESTRICT, "
                    "FOREIGN KEY(industry_code) REFERENCES industries(industry_code) ON DELETE RESTRICT, "
                    "FOREIGN KEY(report_type_id) REFERENCES canonical_report_types(report_type_id) ON DELETE RESTRICT)"
                )
                cursor.execute(
                    "INSERT INTO company_table_template__scope_new "
                    "(template_id,scope_type,company_id,industry_code,report_type_id,created_at,created_by) "
                    "SELECT template_id,'COMPANY',company_id,NULL,report_type_id,created_at,created_by "
                    "FROM company_table_template"
                )
                cursor.execute("DROP TABLE company_table_template")
                cursor.execute(
                    "ALTER TABLE company_table_template__scope_new RENAME TO company_table_template"
                )

            invalid_scope = cursor.execute(
                "SELECT 1 FROM company_table_template WHERE NOT ("
                "(scope_type='COMPANY' AND company_id IS NOT NULL AND industry_code IS NULL) OR "
                "(scope_type='INDUSTRY' AND company_id IS NULL AND industry_code='BANK')) LIMIT 1"
            ).fetchone()
            if invalid_scope:
                raise RuntimeError("TEMPLATE_SCOPE_EXISTING_ROW_INVALID")

            cursor.execute(
                "CREATE UNIQUE INDEX IF NOT EXISTS uq_company_template_report_type "
                "ON company_table_template(company_id,report_type_id) WHERE scope_type='COMPANY'"
            )
            cursor.execute(
                "CREATE UNIQUE INDEX IF NOT EXISTS uq_industry_template_report_type "
                "ON company_table_template(industry_code,report_type_id) WHERE scope_type='INDUSTRY'"
            )
            cursor.execute("DROP TRIGGER IF EXISTS trg_template_identity_immutable")
            cursor.execute("DROP TRIGGER IF EXISTS trg_template_identity_delete_guard")
            cursor.execute("DROP TRIGGER IF EXISTS trg_template_version_approval_guard")
            cursor.execute(
                "CREATE TRIGGER trg_template_identity_immutable BEFORE UPDATE ON company_table_template "
                "BEGIN SELECT RAISE(ABORT,'TEMPLATE_IDENTITY_IMMUTABLE'); END"
            )
            cursor.execute(
                "CREATE TRIGGER trg_template_identity_delete_guard BEFORE DELETE ON company_table_template "
                "BEGIN SELECT RAISE(ABORT,'TEMPLATE_IDENTITY_IMMUTABLE'); END"
            )
>           cursor.execute(
                "CREATE TRIGGER trg_template_version_approval_guard "
                "BEFORE UPDATE ON company_table_template_version "
                "WHEN OLD.status='DRAFT' AND NEW.status='APPROVED' AND NOT EXISTS ("
                "SELECT 1 FROM canonical_approvals a "
                "JOIN company_table_template t ON t.template_id=NEW.template_id "
                "WHERE a.approval_ref=NEW.approval_ref AND a.approval_kind='template' AND a.is_active=1 "
                "AND a.external_identity=(NEW.template_id || ':' || NEW.version_label || ':' || NEW.template_sha256) "
                "AND json_extract(a.scope_json,'$.report_type_id')=t.report_type_id "
                "AND json_extract(a.scope_json,'$.template_id')=NEW.template_id "
                "AND json_extract(a.scope_json,'$.template_version')=NEW.version_label "
                "AND lower(json_extract(a.scope_json,'$.template_sha256'))=lower(NEW.template_sha256) "
                "AND ((t.scope_type='COMPANY' AND EXISTS ("
                "SELECT 1 FROM canonical_identity_bindings b "
                "WHERE b.internal_id=t.company_id AND b.identity_kind='company' AND b.is_active=1 "
                "AND json_extract(a.scope_json,'$.company_id')=b.external_identity)) "
                "OR (t.scope_type='INDUSTRY' AND "
                "json_extract(a.scope_json,'$.industry_code')=t.industry_code AND EXISTS ("
                "SELECT 1 FROM canonical_identity_bindings ib "
                "JOIN canonical_approvals ia ON ia.approval_ref=ib.approval_ref "
                "JOIN industries i ON i.industry_id=ib.internal_id "
                "WHERE ib.identity_kind='industry' AND ib.external_identity=t.industry_code "
                "AND i.industry_code=t.industry_code AND ib.is_active=1 "
                "AND ia.approval_kind='industry' AND ia.external_identity=t.industry_code "
                "AND ia.is_active=1 AND ia.scope_json='{}'))) "
                "BEGIN SELECT RAISE(ABORT,'TEMPLATE_APPROVAL_INVALID'); END"
            )
E           sqlite3.OperationalError: near "BEGIN": syntax error

src\migrations\runner.py:849: OperationalError
________________________ test_runner_recognizes_legacy_baseline_without_losing_business_row ________________________

db = Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-186\test_runner_recognizes_legacy_0\constraints.sqlite)

    def test_runner_recognizes_legacy_baseline_without_losing_business_row(db):
        with db.begin() as c:
            c.execute(text("CREATE TABLE legacy_business (id INTEGER PRIMARY KEY, payload TEXT NOT NULL)"))
            c.execute(text("INSERT INTO legacy_business VALUES (1, 'keep')"))
>       assert MigrationRunner(db).upgrade() == 13
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

src\tests\test_task017_model_constraints.py:224:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\migrations\runner.py:1187: in upgrade
    migration.apply(self.engine)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

engine = Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-186\test_runner_recognizes_legacy_0\constraints.sqlite)

    def _apply_shared_bank_template_scope(engine: Engine) -> None:
        """CHANGE-017: allow one shared, industry-scoped template per BANK report type.

        Existing company-scoped roots are copied byte-for-byte in identity and remain
        attached to their historical versions. Child tables keep referencing the
        stable company_table_template table name.
        """
        if engine.dialect.name != "sqlite":
            raise RuntimeError("Shared BANK template scope migration supports SQLite only.")

        raw = engine.raw_connection()
        cursor = raw.cursor()
        try:
            cursor.execute("PRAGMA foreign_keys=OFF")
            cursor.execute("BEGIN IMMEDIATE")
            tables = {row[0] for row in cursor.execute(
                "SELECT name FROM sqlite_master WHERE type='table'").fetchall()}
            if "company_table_template" not in tables:
                raise RuntimeError("TEMPLATE_CATALOG_SCHEMA_INCOMPLETE")
            columns = {row[1] for row in cursor.execute(
                "PRAGMA table_info(company_table_template)").fetchall()}
            required = {"template_id", "company_id", "report_type_id", "created_at", "created_by"}
            if not required.issubset(columns):
                raise RuntimeError("TEMPLATE_CATALOG_SCHEMA_INCOMPLETE")

            if not {"scope_type", "industry_code"}.issubset(columns):
                reserved = cursor.execute(
                    "SELECT 1 FROM sqlite_master WHERE name='company_table_template__scope_new' LIMIT 1"
                ).fetchone()
                if reserved:
                    raise RuntimeError("TEMPLATE_SCOPE_RESERVED_TEMPORARY_NAME")
                invalid = cursor.execute(
                    "SELECT 1 FROM company_table_template WHERE company_id IS NULL "
                    "OR report_type_id NOT IN ('MONTHLY_ACTIVITY','PERIODIC_FINANCIAL') LIMIT 1"
                ).fetchone()
                if invalid:
                    raise RuntimeError("TEMPLATE_SCOPE_LEGACY_ROW_INVALID")
                cursor.execute(
                    "CREATE TABLE company_table_template__scope_new ("
                    "template_id VARCHAR(200) NOT NULL PRIMARY KEY, "
                    "scope_type VARCHAR(12) NOT NULL DEFAULT 'COMPANY', "
                    "company_id INTEGER NULL, industry_code VARCHAR(50) NULL, "
                    "report_type_id VARCHAR(40) NOT NULL, created_at DATETIME NOT NULL, "
                    "created_by VARCHAR(200) NOT NULL, "
                    "CONSTRAINT chk_company_template_scope CHECK ("
                    "(scope_type='COMPANY' AND company_id IS NOT NULL AND industry_code IS NULL) OR "
                    "(scope_type='INDUSTRY' AND company_id IS NULL AND industry_code='BANK')), "
                    "CONSTRAINT chk_template_id_nonempty CHECK (length(trim(template_id)) > 0), "
                    "FOREIGN KEY(company_id) REFERENCES companies(company_id) ON DELETE RESTRICT, "
                    "FOREIGN KEY(industry_code) REFERENCES industries(industry_code) ON DELETE RESTRICT, "
                    "FOREIGN KEY(report_type_id) REFERENCES canonical_report_types(report_type_id) ON DELETE RESTRICT)"
                )
                cursor.execute(
                    "INSERT INTO company_table_template__scope_new "
                    "(template_id,scope_type,company_id,industry_code,report_type_id,created_at,created_by) "
                    "SELECT template_id,'COMPANY',company_id,NULL,report_type_id,created_at,created_by "
                    "FROM company_table_template"
                )
                cursor.execute("DROP TABLE company_table_template")
                cursor.execute(
                    "ALTER TABLE company_table_template__scope_new RENAME TO company_table_template"
                )

            invalid_scope = cursor.execute(
                "SELECT 1 FROM company_table_template WHERE NOT ("
                "(scope_type='COMPANY' AND company_id IS NOT NULL AND industry_code IS NULL) OR "
                "(scope_type='INDUSTRY' AND company_id IS NULL AND industry_code='BANK')) LIMIT 1"
            ).fetchone()
            if invalid_scope:
                raise RuntimeError("TEMPLATE_SCOPE_EXISTING_ROW_INVALID")

            cursor.execute(
                "CREATE UNIQUE INDEX IF NOT EXISTS uq_company_template_report_type "
                "ON company_table_template(company_id,report_type_id) WHERE scope_type='COMPANY'"
            )
            cursor.execute(
                "CREATE UNIQUE INDEX IF NOT EXISTS uq_industry_template_report_type "
                "ON company_table_template(industry_code,report_type_id) WHERE scope_type='INDUSTRY'"
            )
            cursor.execute("DROP TRIGGER IF EXISTS trg_template_identity_immutable")
            cursor.execute("DROP TRIGGER IF EXISTS trg_template_identity_delete_guard")
            cursor.execute("DROP TRIGGER IF EXISTS trg_template_version_approval_guard")
            cursor.execute(
                "CREATE TRIGGER trg_template_identity_immutable BEFORE UPDATE ON company_table_template "
                "BEGIN SELECT RAISE(ABORT,'TEMPLATE_IDENTITY_IMMUTABLE'); END"
            )
            cursor.execute(
                "CREATE TRIGGER trg_template_identity_delete_guard BEFORE DELETE ON company_table_template "
                "BEGIN SELECT RAISE(ABORT,'TEMPLATE_IDENTITY_IMMUTABLE'); END"
            )
>           cursor.execute(
                "CREATE TRIGGER trg_template_version_approval_guard "
                "BEFORE UPDATE ON company_table_template_version "
                "WHEN OLD.status='DRAFT' AND NEW.status='APPROVED' AND NOT EXISTS ("
                "SELECT 1 FROM canonical_approvals a "
                "JOIN company_table_template t ON t.template_id=NEW.template_id "
                "WHERE a.approval_ref=NEW.approval_ref AND a.approval_kind='template' AND a.is_active=1 "
                "AND a.external_identity=(NEW.template_id || ':' || NEW.version_label || ':' || NEW.template_sha256) "
                "AND json_extract(a.scope_json,'$.report_type_id')=t.report_type_id "
                "AND json_extract(a.scope_json,'$.template_id')=NEW.template_id "
                "AND json_extract(a.scope_json,'$.template_version')=NEW.version_label "
                "AND lower(json_extract(a.scope_json,'$.template_sha256'))=lower(NEW.template_sha256) "
                "AND ((t.scope_type='COMPANY' AND EXISTS ("
                "SELECT 1 FROM canonical_identity_bindings b "
                "WHERE b.internal_id=t.company_id AND b.identity_kind='company' AND b.is_active=1 "
                "AND json_extract(a.scope_json,'$.company_id')=b.external_identity)) "
                "OR (t.scope_type='INDUSTRY' AND "
                "json_extract(a.scope_json,'$.industry_code')=t.industry_code AND EXISTS ("
                "SELECT 1 FROM canonical_identity_bindings ib "
                "JOIN canonical_approvals ia ON ia.approval_ref=ib.approval_ref "
                "JOIN industries i ON i.industry_id=ib.internal_id "
                "WHERE ib.identity_kind='industry' AND ib.external_identity=t.industry_code "
                "AND i.industry_code=t.industry_code AND ib.is_active=1 "
                "AND ia.approval_kind='industry' AND ia.external_identity=t.industry_code "
                "AND ia.is_active=1 AND ia.scope_json='{}'))) "
                "BEGIN SELECT RAISE(ABORT,'TEMPLATE_APPROVAL_INVALID'); END"
            )
E           sqlite3.OperationalError: near "BEGIN": syntax error

src\migrations\runner.py:849: OperationalError
__________________ test_shared_bank_scope_migration_rebuilds_legacy_root_and_preserves_version_fk __________________

tmp_path = WindowsPath('C:/Users/Papa/AppData/Local/Temp/pytest-of-Papa/pytest-186/test_shared_bank_scope_migrati0')

    def test_shared_bank_scope_migration_rebuilds_legacy_root_and_preserves_version_fk(tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'legacy_template_scope.sqlite'}")
>       assert MigrationRunner(engine).upgrade() == 17
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

src\tests\test_template_catalog_repository.py:137:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\migrations\runner.py:1187: in upgrade
    migration.apply(self.engine)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

engine = Engine(sqlite:///C:\Users\Papa\AppData\Local\Temp\pytest-of-Papa\pytest-186\test_shared_bank_scope_migrati0\legacy_template_scope.sqlite)

    def _apply_shared_bank_template_scope(engine: Engine) -> None:
        """CHANGE-017: allow one shared, industry-scoped template per BANK report type.

        Existing company-scoped roots are copied byte-for-byte in identity and remain
        attached to their historical versions. Child tables keep referencing the
        stable company_table_template table name.
        """
        if engine.dialect.name != "sqlite":
            raise RuntimeError("Shared BANK template scope migration supports SQLite only.")

        raw = engine.raw_connection()
        cursor = raw.cursor()
        try:
            cursor.execute("PRAGMA foreign_keys=OFF")
            cursor.execute("BEGIN IMMEDIATE")
            tables = {row[0] for row in cursor.execute(
                "SELECT name FROM sqlite_master WHERE type='table'").fetchall()}
            if "company_table_template" not in tables:
                raise RuntimeError("TEMPLATE_CATALOG_SCHEMA_INCOMPLETE")
            columns = {row[1] for row in cursor.execute(
                "PRAGMA table_info(company_table_template)").fetchall()}
            required = {"template_id", "company_id", "report_type_id", "created_at", "created_by"}
            if not required.issubset(columns):
                raise RuntimeError("TEMPLATE_CATALOG_SCHEMA_INCOMPLETE")

            if not {"scope_type", "industry_code"}.issubset(columns):
                reserved = cursor.execute(
                    "SELECT 1 FROM sqlite_master WHERE name='company_table_template__scope_new' LIMIT 1"
                ).fetchone()
                if reserved:
                    raise RuntimeError("TEMPLATE_SCOPE_RESERVED_TEMPORARY_NAME")
                invalid = cursor.execute(
                    "SELECT 1 FROM company_table_template WHERE company_id IS NULL "
                    "OR report_type_id NOT IN ('MONTHLY_ACTIVITY','PERIODIC_FINANCIAL') LIMIT 1"
                ).fetchone()
                if invalid:
                    raise RuntimeError("TEMPLATE_SCOPE_LEGACY_ROW_INVALID")
                cursor.execute(
                    "CREATE TABLE company_table_template__scope_new ("
                    "template_id VARCHAR(200) NOT NULL PRIMARY KEY, "
                    "scope_type VARCHAR(12) NOT NULL DEFAULT 'COMPANY', "
                    "company_id INTEGER NULL, industry_code VARCHAR(50) NULL, "
                    "report_type_id VARCHAR(40) NOT NULL, created_at DATETIME NOT NULL, "
                    "created_by VARCHAR(200) NOT NULL, "
                    "CONSTRAINT chk_company_template_scope CHECK ("
                    "(scope_type='COMPANY' AND company_id IS NOT NULL AND industry_code IS NULL) OR "
                    "(scope_type='INDUSTRY' AND company_id IS NULL AND industry_code='BANK')), "
                    "CONSTRAINT chk_template_id_nonempty CHECK (length(trim(template_id)) > 0), "
                    "FOREIGN KEY(company_id) REFERENCES companies(company_id) ON DELETE RESTRICT, "
                    "FOREIGN KEY(industry_code) REFERENCES industries(industry_code) ON DELETE RESTRICT, "
                    "FOREIGN KEY(report_type_id) REFERENCES canonical_report_types(report_type_id) ON DELETE RESTRICT)"
                )
                cursor.execute(
                    "INSERT INTO company_table_template__scope_new "
                    "(template_id,scope_type,company_id,industry_code,report_type_id,created_at,created_by) "
                    "SELECT template_id,'COMPANY',company_id,NULL,report_type_id,created_at,created_by "
                    "FROM company_table_template"
                )
                cursor.execute("DROP TABLE company_table_template")
                cursor.execute(
                    "ALTER TABLE company_table_template__scope_new RENAME TO company_table_template"
                )

            invalid_scope = cursor.execute(
                "SELECT 1 FROM company_table_template WHERE NOT ("
                "(scope_type='COMPANY' AND company_id IS NOT NULL AND industry_code IS NULL) OR "
                "(scope_type='INDUSTRY' AND company_id IS NULL AND industry_code='BANK')) LIMIT 1"
            ).fetchone()
            if invalid_scope:
                raise RuntimeError("TEMPLATE_SCOPE_EXISTING_ROW_INVALID")

            cursor.execute(
                "CREATE UNIQUE INDEX IF NOT EXISTS uq_company_template_report_type "
                "ON company_table_template(company_id,report_type_id) WHERE scope_type='COMPANY'"
            )
            cursor.execute(
                "CREATE UNIQUE INDEX IF NOT EXISTS uq_industry_template_report_type "
                "ON company_table_template(industry_code,report_type_id) WHERE scope_type='INDUSTRY'"
            )
            cursor.execute("DROP TRIGGER IF EXISTS trg_template_identity_immutable")
            cursor.execute("DROP TRIGGER IF EXISTS trg_template_identity_delete_guard")
            cursor.execute("DROP TRIGGER IF EXISTS trg_template_version_approval_guard")
            cursor.execute(
                "CREATE TRIGGER trg_template_identity_immutable BEFORE UPDATE ON company_table_template "
                "BEGIN SELECT RAISE(ABORT,'TEMPLATE_IDENTITY_IMMUTABLE'); END"
            )
            cursor.execute(
                "CREATE TRIGGER trg_template_identity_delete_guard BEFORE DELETE ON company_table_template "
                "BEGIN SELECT RAISE(ABORT,'TEMPLATE_IDENTITY_IMMUTABLE'); END"
            )
>           cursor.execute(
                "CREATE TRIGGER trg_template_version_approval_guard "
                "BEFORE UPDATE ON company_table_template_version "
                "WHEN OLD.status='DRAFT' AND NEW.status='APPROVED' AND NOT EXISTS ("
                "SELECT 1 FROM canonical_approvals a "
                "JOIN company_table_template t ON t.template_id=NEW.template_id "
                "WHERE a.approval_ref=NEW.approval_ref AND a.approval_kind='template' AND a.is_active=1 "
                "AND a.external_identity=(NEW.template_id || ':' || NEW.version_label || ':' || NEW.template_sha256) "
                "AND json_extract(a.scope_json,'$.report_type_id')=t.report_type_id "
                "AND json_extract(a.scope_json,'$.template_id')=NEW.template_id "
                "AND json_extract(a.scope_json,'$.template_version')=NEW.version_label "
                "AND lower(json_extract(a.scope_json,'$.template_sha256'))=lower(NEW.template_sha256) "
                "AND ((t.scope_type='COMPANY' AND EXISTS ("
                "SELECT 1 FROM canonical_identity_bindings b "
                "WHERE b.internal_id=t.company_id AND b.identity_kind='company' AND b.is_active=1 "
                "AND json_extract(a.scope_json,'$.company_id')=b.external_identity)) "
                "OR (t.scope_type='INDUSTRY' AND "
                "json_extract(a.scope_json,'$.industry_code')=t.industry_code AND EXISTS ("
                "SELECT 1 FROM canonical_identity_bindings ib "
                "JOIN canonical_approvals ia ON ia.approval_ref=ib.approval_ref "
                "JOIN industries i ON i.industry_id=ib.internal_id "
                "WHERE ib.identity_kind='industry' AND ib.external_identity=t.industry_code "
                "AND i.industry_code=t.industry_code AND ib.is_active=1 "
                "AND ia.approval_kind='industry' AND ia.external_identity=t.industry_code "
                "AND ia.is_active=1 AND ia.scope_json='{}'))) "
                "BEGIN SELECT RAISE(ABORT,'TEMPLATE_APPROVAL_INVALID'); END"
            )
E           sqlite3.OperationalError: near "BEGIN": syntax error

src\migrations\runner.py:849: OperationalError
============================================= short test summary info ==============================================
FAILED src/tests/test_canonical_share_history.py::test_migration_eleven_adds_empty_append_only_canonical_store - sqlite3.OperationalError: near "BEGIN": syntax error
FAILED src/tests/test_canonical_writer.py::test_supported_v8_database_receives_additive_migration_nine - sqlite3.OperationalError: near "BEGIN": syntax error
FAILED src/tests/test_historical_v9_recovery_lineage.py::test_historical_v9_metadata_lineage_continues_forward_without_losing_columns - sqlite3.OperationalError: near "BEGIN": syntax error
FAILED src/tests/test_historical_v9_recovery_lineage.py::test_clean_install_lineage_includes_company_template_catalog - sqlite3.OperationalError: near "BEGIN": syntax error
FAILED src/tests/test_ingestion_fx.py::test_migration_6_adds_fx_jalali_columns - sqlite3.OperationalError: near "BEGIN": syntax error
FAILED src/tests/test_ingestion_ohlc.py::test_migration_5_adds_jalali_columns - sqlite3.OperationalError: near "BEGIN": syntax error
FAILED src/tests/test_migration_12_constraints.py::test_migration12_is_idempotent_and_preserves_prior_rows_and_schema - sqlite3.OperationalError: near "BEGIN": syntax error
FAILED src/tests/test_stage1_database_integrity.py::test_migration_reaches_version_ten_without_forecast_tables_and_is_idempotent - sqlite3.OperationalError: near "BEGIN": syntax error
FAILED src/tests/test_stage1_database_integrity.py::test_version_seven_upgrade_removes_only_legacy_forecast_tables_and_rows - sqlite3.OperationalError: near "BEGIN": syntax error
FAILED src/tests/test_stage1_rules.py::test_migration_runner_upgrades_empty_database_and_is_idempotent - sqlite3.OperationalError: near "BEGIN": syntax error
FAILED src/tests/test_stage5_forecast.py::test_production_path_is_deterministic_without_storage - sqlite3.OperationalError: near "BEGIN": syntax error
FAILED src/tests/test_task017_model_constraints.py::test_runner_empty_upgrade_repeated_upgrade_and_single_history_entries - sqlite3.OperationalError: near "BEGIN": syntax error
FAILED src/tests/test_task017_model_constraints.py::test_runner_recognizes_legacy_baseline_without_losing_business_row - sqlite3.OperationalError: near "BEGIN": syntax error
FAILED src/tests/test_template_catalog_repository.py::test_shared_bank_scope_migration_rebuilds_legacy_root_and_preserves_version_fk - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_canonical_share_history.py::test_manual_observation_accepts_zero_and_uses_server_utc_timestamp - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_canonical_share_history.py::test_service_recording_precision_preserves_pit_correction_visibility - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_canonical_share_history.py::test_correction_appends_and_requires_the_latest_same_company_date - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_canonical_share_history.py::test_manual_share_count_rejects_non_whole_nonnegative_values[-1] - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_canonical_share_history.py::test_manual_share_count_rejects_non_whole_nonnegative_values[1.5] - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_canonical_share_history.py::test_manual_share_count_rejects_non_whole_nonnegative_values[True] - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_canonical_share_history.py::test_manual_share_count_rejects_non_whole_nonnegative_values[10] - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_canonical_share_history.py::test_manual_share_date_must_be_valid_jalali_and_company_must_exist - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_canonical_share_history.py::test_manual_share_date_cannot_precede_explicit_software_start - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_canonical_share_history.py::test_migration_eleven_rejects_in_place_share_update - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_canonical_share_history.py::test_pit_reader_hides_correction_until_its_recording_time - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_canonical_share_history.py::test_pit_reader_excludes_future_effective_observations - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_canonical_share_history.py::test_canonical_weighted_average_uses_half_open_jalali_day_weights_and_provenance - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_canonical_share_history.py::test_canonical_weighted_average_does_not_back_project_first_observation - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_canonical_share_history.py::test_canonical_weighted_average_preserves_zero_and_missing - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_canonical_share_history.py::test_canonical_weighted_shares_ignore_mismatched_legacy_period - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_canonical_share_history.py::test_canonical_weighted_shares_fail_closed_when_target_dates_are_missing - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_canonical_share_history.py::test_canonical_weighted_shares_fail_closed_for_invalid_jalali_dates - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_canonical_share_history.py::test_canonical_weighted_shares_fail_closed_when_start_follows_end - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_canonical_writer.py::test_synthetic_xlsx_runs_reader_match_admission_writer_and_readback - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_canonical_writer.py::test_migration_ten_is_repeatable_and_preserves_supported_legacy_rows - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_canonical_writer.py::test_migration_ten_adds_jalali_keys_scope_and_source_token_and_is_idempotent - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_canonical_writer.py::test_migration_nine_enforces_unique_company_symbols_but_allows_missing_codal_symbol - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_canonical_writer.py::test_shared_bank_template_root_is_industry_scoped_and_unique_per_report_type - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_canonical_writer.py::test_shared_bank_template_approval_trigger_uses_industry_scope - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_canonical_writer.py::test_same_shared_bank_template_version_resolves_for_two_banks - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_canonical_writer.py::test_writer_keeps_company_identity_while_reusing_one_bank_template_version - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_canonical_writer.py::test_writer_persists_jalali_ytd_integer_fact_and_exact_provenance - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_canonical_writer.py::test_writer_rejects_impossible_jalali_date_without_partial_rows - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_canonical_writer.py::test_monthly_activity_ytd_is_not_subject_to_periodic_quarter_alignment - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_canonical_writer.py::test_periodic_financial_ytd_still_requires_three_six_nine_or_twelve_months - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_canonical_writer.py::test_writer_accepts_explicit_non_calendar_fiscal_start_and_ytd_period - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_canonical_writer.py::test_writer_persists_only_approved_blank_zero_fallback_as_fallback - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_canonical_writer.py::test_identical_version_replay_is_duplicate_and_changed_payload_conflicts - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_canonical_writer.py::test_correction_appends_a_report_version_and_pit_uses_publication_time - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_canonical_writer.py::test_pit_quality_order_prefers_audited_initial_over_later_unaudited_restatement - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_canonical_writer.py::test_canonical_query_fails_closed_on_unresolved_version_tie - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_canonical_writer.py::test_generate_forecast_runs_real_canonical_query_adapter_and_service - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_canonical_writer.py::test_canonical_read_query_supports_explicit_report_type_filter - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_canonical_writer.py::test_stage5_loader_requires_approved_company_calendar_and_metric_bindings - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_canonical_writer.py::test_invalid_fact_rolls_back_entire_report_version_batch - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_canonical_writer.py::test_database_fact_identity_and_value_state_constraints_reject_null_dimension_bypass - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_canonical_writer.py::test_writer_scales_only_monetary_metrics_and_records_policy - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_canonical_writer.py::test_writer_rejects_unknown_metric_value_type_and_scaled_int64_overflow - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_canonical_writer.py::test_database_rejects_conversion_policy_inconsistent_with_metric_type - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_canonical_writer.py::test_writer_rounds_after_million_rial_scaling_with_half_up - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_codal_extraction.py::test_raw_persistence_preserves_null_zero_digits_and_provenance - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_codal_extraction.py::test_same_tracking_id_and_publication_replays_existing_version - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_codal_extraction.py::test_later_publication_preserves_version_history_and_point_in_time_selection - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_codal_extraction.py::test_wrong_company_period_fails_without_partial_business_rows - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_codal_extraction.py::test_tracking_id_cannot_be_reused_for_another_company_or_period - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_codal_extraction.py::test_commit_failure_rolls_back_business_rows_and_records_failed_run - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_ingestion_fx.py::test_free_market_and_operational_are_stored_separately - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_ingestion_fx.py::test_fx_replay_conflict_does_not_overwrite_jalali - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_ingestion_fx.py::test_invalid_rate_type_and_non_positive_rate_fail_explicitly - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_ingestion_fx.py::test_operational_never_defaults_to_free_market - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_ingestion_fx.py::test_fx_ingestion_run_audit - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_ingestion_fx.py::test_same_month_across_years_fx - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_ingestion_fx.py::test_ingest_fx_xlsx_conversion_and_exchange_schema_blocker - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_migration_12_constraints.py::test_migration12_partial_indexes_enforce_both_source_branches[normalized_fact_id-derived_input_fact_id] - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_migration_12_constraints.py::test_migration12_partial_indexes_enforce_both_source_branches[derived_input_fact_id-normalized_fact_id] - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_migration_12_constraints.py::test_migration12_accepts_real_jalali_dates[1404-1-31] - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_migration_12_constraints.py::test_migration12_accepts_real_jalali_dates[1404-6-31] - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_migration_12_constraints.py::test_migration12_accepts_real_jalali_dates[1404-7-30] - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_migration_12_constraints.py::test_migration12_accepts_real_jalali_dates[1404-11-30] - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_migration_12_constraints.py::test_migration12_accepts_real_jalali_dates[1403-12-30] - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_migration_12_constraints.py::test_migration12_accepts_real_jalali_dates[1404-12-29] - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_migration_12_constraints.py::test_migration12_accepts_real_jalali_dates[1405-12-29] - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_migration_12_constraints.py::test_migration12_accepts_real_jalali_dates[1406-12-29] - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_migration_12_constraints.py::test_migration12_accepts_real_jalali_dates[1407-12-29] - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_migration_12_constraints.py::test_migration12_accepts_real_jalali_dates[9377-12-30] - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_migration_12_constraints.py::test_direct_sql_rejects_invalid_market_date[1404-7-31] - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_migration_12_constraints.py::test_direct_sql_rejects_invalid_market_date[1404-11-31] - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_migration_12_constraints.py::test_direct_sql_rejects_invalid_market_date[1405-12-30] - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_migration_12_constraints.py::test_direct_sql_rejects_invalid_market_date[0-1-1] - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_migration_12_constraints.py::test_direct_sql_rejects_invalid_market_date[9378-1-1] - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_migration_12_constraints.py::test_direct_sql_rejects_invalid_market_date[1404-0-1] - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_migration_12_constraints.py::test_direct_sql_rejects_invalid_market_date[1404-13-1] - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_migration_12_constraints.py::test_direct_sql_rejects_invalid_market_date[1404-1-0] - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_migration_12_constraints.py::test_direct_sql_rejects_invalid_market_date[1404-1-32] - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_migration_12_constraints.py::test_jdatetime_leap_year_rule_matches_sqlite_for_entire_supported_range - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_migration_12_constraints.py::test_direct_sql_insert_and_update_guards_cover_each_jalali_table[market_daily-INSERT INTO market_daily(company_id,jalali_year,jalali_month,jalali_day) VALUES (501,1404,1,1)-UPDATE market_daily SET jalali_month=7,jalali_day=31 WHERE company_id=501] - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_migration_12_constraints.py::test_direct_sql_insert_and_update_guards_cover_each_jalali_table[fx_rates-INSERT INTO fx_rates(jalali_year,jalali_month,jalali_day,currency_from,currency_to,rate,rate_type) VALUES (1404,1,1,'USD','IRR',1,'FREE_MARKET')-UPDATE fx_rates SET jalali_month=7,jalali_day=31 WHERE fx_rate_id=1] - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_migration_12_constraints.py::test_direct_sql_insert_and_update_guards_cover_each_jalali_table[canonical_financial_periods-INSERT INTO canonical_financial_periods(company_id,temporal_type,start_year,start_month,start_day,end_year,end_month,end_day,months_length) VALUES (502,'INSTANT',1404,1,1,1404,1,1,0)-UPDATE canonical_financial_periods SET start_month=7,start_day=31,end_month=7,end_day=31 WHERE period_id=1] - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_migration_12_constraints.py::test_direct_sql_insert_and_update_guards_cover_each_jalali_table[canonical_share_observations-INSERT INTO canonical_share_observations(company_id,shares_outstanding,effective_jalali_year,effective_jalali_month,effective_jalali_day) VALUES (503,10,1404,1,1)-UPDATE canonical_share_observations SET effective_jalali_month=7,effective_jalali_day=31 WHERE share_observation_id=1] - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_migration_12_constraints.py::test_direct_sql_insert_and_update_guards_cover_each_jalali_table[company_software_lifecycle-INSERT INTO company_software_lifecycle(company_id,software_use_start_jalali_year,software_use_start_jalali_month,software_use_start_jalali_day) VALUES (504,1404,1,1)-UPDATE company_software_lifecycle SET software_use_start_jalali_month=7,software_use_start_jalali_day=31 WHERE company_id=504] - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_migration_12_constraints.py::test_migration12_period_order_trigger_rejects_reversed_dates - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_stage5_forecast.py::test_production_path_builds_runtime_forecast_from_stage1_facts - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_stage5_forecast.py::test_production_path_preserves_stage4_and_input_provenance - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_stage5_forecast.py::test_production_path_weights_real_share_history - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_stage5_forecast.py::test_production_path_returns_three_runtime_scenario_records - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_stage5_forecast.py::test_production_path_performs_no_database_writes_or_output_persistence - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_stage5_forecast.py::test_production_path_preserves_input_rows - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_stage5_forecast.py::test_production_path_keeps_only_cutoff_eligible_runtime_provenance - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_stage5_forecast.py::test_production_path_missing_share_history_keeps_eps_none - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_stage5_forecast.py::test_null_announcement_action_is_treated_as_knowable_in_production_path - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_stage5_forecast.py::test_production_path_without_attribution_declaration_keeps_eps_none - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_stage5_forecast.py::test_production_path_with_single_period_fails_side_scenarios_closed - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_template_catalog_repository.py::test_repository_resolves_exact_approved_version_and_retires_predecessor - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_template_catalog_repository.py::test_bank_resolution_never_falls_back_to_legacy_company_template - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_template_catalog_repository.py::test_non_bank_industry_cannot_create_a_shared_template - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_template_catalog_repository.py::test_repository_fails_closed_for_an_unapproved_draft - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_template_catalog_repository.py::test_draft_revision_requires_valid_predecessor_and_exact_scope - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_template_catalog_repository.py::test_approved_template_structure_is_immutable - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_template_catalog_repository.py::test_retired_template_approval_audit_is_immutable - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_template_catalog_repository.py::test_layout_parent_bounds_and_inherited_header_are_database_guarded - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_template_catalog_repository.py::test_inherited_child_references_parent_slots_without_copying - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_template_catalog_repository.py::test_extraction_spans_validate_overlap_body_and_local_slot - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_template_catalog_repository.py::test_extraction_spans_resolve_inherited_parent_slot - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_template_catalog_repository.py::test_cross_node_span_ownership_is_scoped_and_mutation_safe - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_template_catalog_repository.py::test_cross_node_spans_from_different_template_versions_do_not_conflict - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_template_catalog_repository.py::test_body_slot_and_binding_mutations_preserve_existing_spans - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_template_catalog_repository.py::test_historical_v9_lineage_enforces_span_mutation_guards - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_template_catalog_repository.py::test_template_company_report_scope_is_unique - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_template_catalog_repository.py::test_historical_v9_direct_sql_cross_node_span_guards_are_behavioral - sqlite3.OperationalError: near "BEGIN": syntax error
ERROR src/tests/test_template_catalog_repository.py::test_historical_v9_combined_slot_identity_mutation_is_rejected_with_inherited_span - sqlite3.OperationalError: near "BEGIN": syntax error
14 failed, 2155 passed, 116 errors in 57.32s