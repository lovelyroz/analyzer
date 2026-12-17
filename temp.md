
(analyzer) PS D:\winprojects\analyzer> pytest -q --basetemp .pytest_wave_w2  src/tests/test_task001_compiled_metadata_parity.py

======================================================= ERRORS ========================================================
_________________________ ERROR collecting src/tests/test_task001_compiled_metadata_parity.py _________________________
Lib\site-packages\_pytest\python.py:508: in importtestmodule
    mod = import_path(
Lib\site-packages\_pytest\pathlib.py:596: in import_path
    importlib.import_module(module_name)
C:\Users\Papa\AppData\Local\Programs\Python\Python312\Lib\importlib\__init__.py:90: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
<frozen importlib._bootstrap>:1387: in _gcd_import
    ???
<frozen importlib._bootstrap>:1360: in _find_and_load
    ???
<frozen importlib._bootstrap>:1331: in _find_and_load_unlocked
    ???
<frozen importlib._bootstrap>:935: in _load_unlocked
    ???
Lib\site-packages\_pytest\assertion\rewrite.py:179: in exec_module
    source_stat, co = _rewrite_test(fn, self.config)
                      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
Lib\site-packages\_pytest\assertion\rewrite.py:348: in _rewrite_test
    tree = ast.parse(source, filename=strfn)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
C:\Users\Papa\AppData\Local\Programs\Python\Python312\Lib\ast.py:52: in parse
    return compile(source, filename, mode, flags,
E     File "D:\winprojects\analyzer\src\tests\test_task001_compiled_metadata_parity.py", line 213
E       historical = _sqlite_constraint_inventory(\n            historical_engine, allow_historical_v9_columns=True\n        )
E                                                  ^
E   SyntaxError: unexpected character after line continuation character
=============================================== short test summary info ===============================================
ERROR src/tests/test_task001_compiled_metadata_parity.py
!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!! Interrupted: 1 error during collection !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
1 error in 0.30s
(analyzer) PS D:\winprojects\analyzer> pytest -q --basetemp .pytest_wave_w2  src/tests/test_migration_2_foreign_key_retrofit.py
>>
.......                                                                                                          [100%]
7 passed in 22.40s
(analyzer) PS D:\winprojects\analyzer> pytest -q --basetemp .pytest_wave_w2  src/tests/test_canonical_writer.py
>>
...F.................................                                                                            [100%]
====================================================== FAILURES =======================================================
_____________________ test_failed_migration_nine_keeps_duplicate_legacy_rows_and_is_not_recorded ______________________

self = <sqlalchemy.engine.base.Connection object at 0x000001E919ECE210>
dialect = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000001E919ECFAA0>
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000001E919F2A570>
statement = <sqlalchemy.dialects.sqlite.base.SQLiteCompiler object at 0x000001E919F2A330>, parameters = [()]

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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000001E919ECFAA0>
cursor = <sqlite3.Cursor object at 0x000001E919EB9CC0>
statement = "INSERT INTO companies (ticker, company_name, industry_id, codal_symbol, status, is_active) VALUES ('DUP1','One',1,'DUP-CODAL','ACTIVE',1),('DUP2','Two',1,'DUP-CODAL','ACTIVE',1)"
parameters = (), context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000001E919F2A570>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlite3.IntegrityError: UNIQUE constraint failed: companies.codal_symbol

Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError

The above exception was the direct cause of the following exception:

monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001E919D13D70>
tmp_path = WindowsPath('D:/winprojects/analyzer/.pytest_wave_w2/test_failed_migration_nine_kee0')

    def test_failed_migration_nine_keeps_duplicate_legacy_rows_and_is_not_recorded(monkeypatch, tmp_path):
        engine = create_engine(f"sqlite:///{tmp_path / 'duplicate-symbols.sqlite'}")
        all_migrations = tuple(migration_runner._migration_list())
        monkeypatch.setattr(migration_runner, "_migration_list", lambda: all_migrations[:8])
        assert MigrationRunner(engine).upgrade() == 8
        with engine.begin() as connection:
            connection.execute(text("INSERT INTO industries (industry_code, industry_name) VALUES ('BANK','Bank')"))
            # ticker is already globally unique in the v1-v8 baseline. The
            # migration-9 preflight being exercised is the nullable CODAL symbol
            # uniqueness retrofit, so duplicate codal_symbol across distinct
            # tickers is the valid legacy fixture.
>           connection.execute(text("INSERT INTO companies (ticker, company_name, industry_id, codal_symbol, status, is_active) VALUES ('DUP1','One',1,'DUP-CODAL','ACTIVE',1),('DUP2','Two',1,'DUP-CODAL','ACTIVE',1)"))

src\tests\test_canonical_writer.py:364:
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

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x000001E919ECFAA0>
cursor = <sqlite3.Cursor object at 0x000001E919EB9CC0>
statement = "INSERT INTO companies (ticker, company_name, industry_id, codal_symbol, status, is_active) VALUES ('DUP1','One',1,'DUP-CODAL','ACTIVE',1),('DUP2','Two',1,'DUP-CODAL','ACTIVE',1)"
parameters = (), context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x000001E919F2A570>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) UNIQUE constraint failed: companies.codal_symbol
E       [SQL: INSERT INTO companies (ticker, company_name, industry_id, codal_symbol, status, is_active) VALUES ('DUP1','One',1,'DUP-CODAL','ACTIVE',1),('DUP2','Two',1,'DUP-CODAL','ACTIVE',1)]
E       (Background on this error at: https://sqlalche.me/e/20/gkpj)

Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError
=============================================== short test summary info ===============================================
FAILED src/tests/test_canonical_writer.py::test_failed_migration_nine_keeps_duplicate_legacy_rows_and_is_not_recorded - sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) UNIQUE constraint failed: companies.codal_symbol
1 failed, 36 passed in 192.74s (0:03:12)