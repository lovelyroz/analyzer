

(analyzer) PS D:\winprojects\analyzer> pytest -q --basetemp .pytest_wave_w2  src/tests/test_migration_2_foreign_key_retrofit.py
>>
....F..                                                                                                          [100%]
====================================================== FAILURES =======================================================
______________________ test_clean_and_historical_v9_lineages_include_distinct_retrofit_versions _______________________

tmp_path = WindowsPath('D:/winprojects/analyzer/.pytest_wave_w2/test_clean_and_historical_v9_l0')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x00000210B998B140>

    def test_clean_and_historical_v9_lineages_include_distinct_retrofit_versions(tmp_path, monkeypatch):
        clean_migrations = tuple(migration_runner._migration_list())
        legacy_migrations = tuple(migration_runner._legacy_v9_recovery_migration_list())
        clean_engine = create_engine(f"sqlite:///{tmp_path / 'clean.sqlite'}")
        monkeypatch.setattr(migration_runner, "_migration_list", lambda: clean_migrations[:20])
        assert MigrationRunner(clean_engine).upgrade() == 20
        with clean_engine.connect() as connection:
>           assert "industry_catalog_seed_history" not in inspect(connection).get_table_names()
E           AssertionError: assert 'industry_catalog_seed_history' not in ['canonical_approvals', 'canonical_company_fiscal_calendars', 'canonical_dimension_members', 'canonical_dimension_sets', 'canonical_fact_provenance', 'canonical_financial_facts', ...]
E            +  where ['canonical_approvals', 'canonical_company_fiscal_calendars', 'canonical_dimension_members', 'canonical_dimension_sets', 'canonical_fact_provenance', 'canonical_financial_facts', ...] = get_table_names()
E            +    where get_table_names = <sqlalchemy.engine.reflection.Inspector object at 0x00000210B998A9F0>.get_table_names
E            +      where <sqlalchemy.engine.reflection.Inspector object at 0x00000210B998A9F0> = inspect(<sqlalchemy.engine.base.Connection object at 0x00000210B73E4530>)

src\tests\test_migration_2_foreign_key_retrofit.py:229: AssertionError
=============================================== short test summary info ===============================================
FAILED src/tests/test_migration_2_foreign_key_retrofit.py::test_clean_and_historical_v9_lineages_include_distinct_retrofit_versions - AssertionError: assert 'industry_catalog_seed_history' not in ['canonical_approvals', 'canonical_company_fiscal_cal...
1 failed, 6 passed in 12.07s
(analyzer) PS D:\winprojects\analyzer> pytest -q --basetemp .pytest_wave_w2   src/tests/test_template_catalog_repository.py
>>
.............................                                                                                    [100%]
29 passed in 152.14s (0:02:32)
(analyzer) PS D:\winprojects\analyzer> pytest -q --basetemp .pytest_wave_w2 src/tests/test_task017_model_constraints.py
....................                                                                                             [100%]
20 passed in 185.66s (0:03:05)
(analyzer) PS D:\winprojects\analyzer> pytest -q --basetemp .pytest_wave_w2  src/tests/test_canonical_writer.py
...F.................................                                                                            [100%]
====================================================== FAILURES =======================================================
_____________________ test_failed_migration_nine_keeps_duplicate_legacy_rows_and_is_not_recorded ______________________

self = <sqlalchemy.engine.base.Connection object at 0x0000027BDC36EF60>
dialect = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x0000027BDC36FE30>
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x0000027BDC3CE3C0>
statement = <sqlalchemy.dialects.sqlite.base.SQLiteCompiler object at 0x0000027BDC3CC290>, parameters = [()]

    def _exec_single_context(
        self,
        dialect: Dialect,
        context: ExecutionContext,
        statement: Union[str, Compiled],
        parameters: Optional[_AnyMultiExecuteParams],
    ) -> CursorResult[Any]:
        """continue the _execute_context() method for a single DBAPI
        cursor.execute() or cursor.executemany() call.

        """
        if dialect.bind_typing is BindTyping.SETINPUTSIZES:
            generic_setinputsizes = context._prepare_set_input_sizes()

            if generic_setinputsizes:
                try:
                    dialect.do_set_input_sizes(
                        context.cursor, generic_setinputsizes, context
                    )
                except BaseException as e:
                    self._handle_dbapi_exception(
                        e, str(statement), parameters, None, context
                    )

        cursor, str_statement, parameters = (
            context.cursor,
            context.statement,
            context.parameters,
        )

        effective_parameters: Optional[_AnyExecuteParams]

        if not context.executemany:
            effective_parameters = parameters[0]
        else:
            effective_parameters = parameters

        if self._has_events or self.engine._has_events:
            for fn in self.dispatch.before_cursor_execute:
                str_statement, effective_parameters = fn(
                    self,
                    cursor,
                    str_statement,
                    effective_parameters,
                    context,
                    context.executemany,
                )

        if self._echo:
            self._log_info(str_statement)

            stats = context._get_cache_stats()

            if not self.engine.hide_parameters:
                self._log_info(
                    "[%s] %r",
                    stats,
                    sql_util._repr_params(
                        effective_parameters,
                        batches=10,
                        ismulti=context.executemany,
                    ),
                )
            else:
                self._log_info(
                    "[%s] [SQL parameters hidden due to hide_parameters=True]",
                    stats,
                )

        evt_handled: bool = False
        try:
            if context.execute_style is ExecuteStyle.EXECUTEMANY:
                effective_parameters = cast(
                    "_CoreMultiExecuteParams", effective_parameters
                )
                if self.dialect._has_events:
                    for fn in self.dialect.dispatch.do_executemany:
                        if fn(
                            cursor,
                            str_statement,
                            effective_parameters,
                            context,
                        ):
                            evt_handled = True
                            break
                if not evt_handled:
                    self.dialect.do_executemany(
                        cursor,
                        str_statement,
                        effective_parameters,
                        context,
                    )
            elif not effective_parameters and context.no_parameters:
                if self.dialect._has_events:
                    for fn in self.dialect.dispatch.do_execute_no_params:
                        if fn(cursor, str_statement, context):
                            evt_handled = True
                            break
                if not evt_handled:
                    self.dialect.do_execute_no_params(
                        cursor, str_statement, context
                    )
            else:
                effective_parameters = cast(
                    "_CoreSingleExecuteParams", effective_parameters
                )
                if self.dialect._has_events:
                    for fn in self.dialect.dispatch.do_execute:
                        if fn(
                            cursor,
                            str_statement,
                            effective_parameters,
                            context,
                        ):
                            evt_handled = True
                            break
                if not evt_handled:
>                   self.dialect.do_execute(
                        cursor, str_statement, effective_parameters, context
                    )

Lib\site-packages\sqlalchemy\engine\base.py:1969:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x0000027BDC36FE30>
cursor = <sqlite3.Cursor object at 0x0000027BDC3592C0>
statement = "INSERT INTO companies (ticker, company_name, industry_id, codal_symbol, status, is_active) VALUES ('DUP','One',1,'A','ACTIVE',1),('DUP','Two',1,'B','ACTIVE',1)"
parameters = (), context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x0000027BDC3CE3C0>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlite3.IntegrityError: UNIQUE constraint failed: companies.ticker

Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError

The above exception was the direct cause of the following exception:

monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x0000027BDBFE97C0>
tmp_path = WindowsPath('D:/winprojects/analyzer/.pytest_wave_w2/test_failed_migration_nine_kee0')

    def test_failed_migration_nine_keeps_duplicate_legacy_rows_and_is_not_recorded(monkeypatch, tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'duplicate-symbols.sqlite'}")
        all_migrations = tuple(migration_runner._migration_list())
        monkeypatch.setattr(migration_runner, "_migration_list", lambda: all_migrations[:8])
        assert MigrationRunner(engine).upgrade() == 8
        with engine.begin() as connection:
            connection.execute(text("INSERT INTO industries (industry_code, industry_name) VALUES ('BANK','Bank')"))
>           connection.execute(text("INSERT INTO companies (ticker, company_name, industry_id, codal_symbol, status, is_active) VALUES ('DUP','One',1,'A','ACTIVE',1),('DUP','Two',1,'B','ACTIVE',1)"))

src\tests\test_canonical_writer.py:360:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
Lib\site-packages\sqlalchemy\engine\base.py:1421: in execute
    return meth(
Lib\site-packages\sqlalchemy\sql\elements.py:526: in _execute_on_connection
    return connection._execute_clauseelement(
Lib\site-packages\sqlalchemy\engine\base.py:1643: in _execute_clauseelement
    ret = self._execute_context(
Lib\site-packages\sqlalchemy\engine\base.py:1848: in _execute_context
    return self._exec_single_context(
Lib\site-packages\sqlalchemy\engine\base.py:1988: in _exec_single_context
    self._handle_dbapi_exception(
Lib\site-packages\sqlalchemy\engine\base.py:2365: in _handle_dbapi_exception
    raise sqlalchemy_exception.with_traceback(exc_info[2]) from e
Lib\site-packages\sqlalchemy\engine\base.py:1969: in _exec_single_context
    self.dialect.do_execute(
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x0000027BDC36FE30>
cursor = <sqlite3.Cursor object at 0x0000027BDC3592C0>
statement = "INSERT INTO companies (ticker, company_name, industry_id, codal_symbol, status, is_active) VALUES ('DUP','One',1,'A','ACTIVE',1),('DUP','Two',1,'B','ACTIVE',1)"
parameters = (), context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x0000027BDC3CE3C0>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) UNIQUE constraint failed: companies.ticker
E       [SQL: INSERT INTO companies (ticker, company_name, industry_id, codal_symbol, status, is_active) VALUES ('DUP','One',1,'A','ACTIVE',1),('DUP','Two',1,'B','ACTIVE',1)]
E       (Background on this error at: https://sqlalche.me/e/20/gkpj)

Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError
=============================================== short test summary info ===============================================
FAILED src/tests/test_canonical_writer.py::test_failed_migration_nine_keeps_duplicate_legacy_rows_and_is_not_recorded - sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) UNIQUE constraint failed: companies.ticker
1 failed, 36 passed in 176.65s (0:02:56)
(analyzer) PS D:\winprojects\analyzer> pytest -q --basetemp .pytest_wave_w2  src/tests/test_stage1_database_integrity.py
>>
................                                                                                                 [100%]
16 passed in 1.23s

(analyzer) PS D:\winprojects\analyzer> pytest -q --basetemp .pytest_wave_w2   src/tests/test_schema_integrity_parity.py
>>
..................................................                                                               [100%]
50 passed in 373.54s (0:06:13)

(analyzer) PS D:\winprojects\analyzer> pytest -q --basetemp .pytest_wave_w2 src/tests/test_migration_12_constraints.py
................................                                                                                 [100%]
32 passed in 155.79s (0:02:35)

(analyzer) PS D:\winprojects\analyzer> pytest -q --basetemp .pytest_wave_w2 src/tests/test_task001_compiled_metadata_parity.py
>>
F.F.                                                                                                             [100%]
====================================================== FAILURES =======================================================
______________________ test_clean_and_historical_v9_lineages_have_matching_constraint_inventory _______________________

tmp_path = WindowsPath('D:/winprojects/analyzer/.pytest_wave_w2/test_clean_and_historical_v9_l0')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001D8052DDA00>

    def test_clean_and_historical_v9_lineages_have_matching_constraint_inventory(
        tmp_path, monkeypatch
    ):
        """Compare final SQLite constraints/indexes/defaults/triggers across lineages."""
        clean_engine = create_engine(
            f"sqlite:///{tmp_path / 'task001_constraints_clean.sqlite'}"
        )
        historical_engine = create_engine(
            f"sqlite:///{tmp_path / 'task001_constraints_historical_v9.sqlite'}"
        )
        try:
            assert MigrationRunner(clean_engine).upgrade() == 21
            _upgrade_historical_v9(historical_engine, monkeypatch)
            clean = _sqlite_constraint_inventory(clean_engine)
            historical = _sqlite_constraint_inventory(historical_engine)
>           assert clean == historical, (
                "clean v21 and historical-v9 v22 SQLite constraint inventories differ; "
                f"clean-only={sorted(set(clean.items()) - set(historical.items()), key=repr)}, "
                f"historical-only={sorted(set(historical.items()) - set(clean.items()), key=repr)}"
            )
E           AssertionError: clean v21 and historical-v9 v22 SQLite constraint inventories differ; clean-only=[(('raw_financial_facts', 'columns'), (('company_id', 'INTEGER', False, None), ('currency', 'VARCHAR(20)', True, None), ('period_id', 'INTEGER', False, None), ('raw_fact_id', 'INTEGER', False, None), ('raw_item_code', 'VARCHAR(100)', True, None), ('raw_item_name', 'VARCHAR(300)', False, None), ('report_version_id', 'INTEGER', False, None), ('source_column', 'VARCHAR(100)', True, None), ('source_row', 'INTEGER', True, None), ('source_section', 'VARCHAR(150)', True, None), ('unit', 'VARCHAR(50)', True, None), ('value', 'NUMERIC(30, 4)', True, None)))], historical-only=[(('raw_financial_facts', 'columns'), (('company_id', 'INTEGER', False, None), ('currency', 'VARCHAR(20)', True, None), ('period_id', 'INTEGER', False, None), ('raw_fact_id', 'INTEGER', False, None), ('raw_item_code', 'VARCHAR(100)', True, None), ('raw_item_name', 'VARCHAR(300)', False, None), ('report_version_id', 'INTEGER', False, None), ('source_column', 'VARCHAR(100)', True, None), ('source_column_header', 'VARCHAR(200)', True, None), ('source_row', 'INTEGER', True, None), ('source_section', 'VARCHAR(150)', True, None), ('source_sheet', 'VARCHAR(200)', True, None), ('unit', 'VARCHAR(50)', True, None), ('value', 'NUMERIC(30, 4)', True, None)))]
E           assert {('canonical_...es'): (), ...} == {('canonical_...es'): (), ...}
E
E             Omitting 258 identical items, use -vv to show
E             Differing items:
E             {('raw_financial_facts', 'columns'): (('company_id', 'INTEGER', False, None), ('currency', 'VARCHAR(20)', True, None),...ER', False, None)...
E
E             ...Full output truncated (2 lines hidden), use '-vv' to show

src\tests\test_task001_compiled_metadata_parity.py:200: AssertionError
___________________________ test_compiled_base_metadata_matches_historical_v9_continuation ____________________________

tmp_path = WindowsPath('D:/winprojects/analyzer/.pytest_wave_w2/test_compiled_base_metadata_ma1')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001D806453980>

    def test_compiled_base_metadata_matches_historical_v9_continuation(
        tmp_path, monkeypatch
    ):
        engine = create_engine(f"sqlite:///{tmp_path / 'task001_historical_v9.sqlite'}")
        try:
            _upgrade_historical_v9(engine, monkeypatch)
>           _assert_metadata_shape_matches(engine, "historical_v9")

src\tests\test_task001_compiled_metadata_parity.py:225:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

engine = Engine(sqlite:///D:\winprojects\analyzer\.pytest_wave_w2\test_compiled_base_metadata_ma1\task001_historical_v9.sqlite)
lineage = 'historical_v9'

    def _assert_metadata_shape_matches(engine, lineage):
        inspector = inspect(engine)
        physical_tables = set(inspector.get_table_names()) - {"schema_migrations"}
        metadata_tables = set(Base.metadata.tables)

        assert physical_tables == metadata_tables, (
            f"{lineage}: table inventory differs; "
            f"missing={sorted(metadata_tables - physical_tables)}, "
            f"unexpected={sorted(physical_tables - metadata_tables)}"
        )

        for table_name, table in Base.metadata.tables.items():
            physical_columns = {
                column["name"] for column in inspector.get_columns(table_name)
            }
            metadata_columns = {column.name for column in table.columns}
>           assert physical_columns == metadata_columns, (
                f"{lineage}.{table_name}: column inventory differs; "
                f"missing={sorted(metadata_columns - physical_columns)}, "
                f"unexpected={sorted(physical_columns - metadata_columns)}"
            )
E           AssertionError: historical_v9.raw_financial_facts: column inventory differs; missing=[], unexpected=['source_column_header', 'source_sheet']
E           assert {'company_id'...em_name', ...} == {'company_id'...em_name', ...}
E
E             Extra items in the left set:
E             'source_sheet'
E             'source_column_header'
E             Use -v to get more diff

src\tests\test_task001_compiled_metadata_parity.py:89: AssertionError
=============================================== short test summary info ===============================================
FAILED src/tests/test_task001_compiled_metadata_parity.py::test_clean_and_historical_v9_lineages_have_matching_constraint_inventory - AssertionError: clean v21 and historical-v9 v22 SQLite constraint inventories differ; clean-only=[(('raw_financial_...
FAILED src/tests/test_task001_compiled_metadata_parity.py::test_compiled_base_metadata_matches_historical_v9_continuation - AssertionError: historical_v9.raw_financial_facts: column inventory differs; missing=[], unexpected=['source_column...
2 failed, 2 passed in 35.76s

(analyzer) PS D:\winprojects\analyzer> pytest -q --basetemp .pytest_wave_w2 src/tests/test_historical_v9_recovery_lineage.py
>>
.......                                                                                                          [100%]
7 passed in 28.62s