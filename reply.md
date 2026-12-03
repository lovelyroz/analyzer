(analyzer) PS D:\winprojects\analyzer> .\.venv\Scripts\python.exe -m pytest src\tests\test_template_catalog_repository.py src\tests\test_historical_v9_recovery_lineage.py -q
...............F....                                                                                             [100%]
====================================================== FAILURES =======================================================
_____________________ test_historical_v9_combined_slot_identity_mutation_preserves_inherited_span _____________________

self = <sqlalchemy.engine.base.Connection object at 0x00000215D6D37C80>
dialect = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x00000215D6CA55B0>
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x00000215D6DB2E10>
statement = <sqlalchemy.dialects.sqlite.base.SQLiteCompiler object at 0x00000215D6DB1160>
parameters = [(1, 'B_REPLACEMENT', 2, 2, 'DATA', None)]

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

.venv\Lib\site-packages\sqlalchemy\engine\base.py:1969:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x00000215D6CA55B0>
cursor = <sqlite3.Cursor object at 0x00000215D6D146C0>
statement = 'INSERT INTO template_column_slot (node_id, slot_code, ordinal, source_column_index, column_role, header_path_key) VALUES (?, ?, ?, ?, ?, ?)'
parameters = (1, 'B_REPLACEMENT', 2, 2, 'DATA', None)
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x00000215D6DB2E10>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlite3.IntegrityError: UNIQUE constraint failed: template_column_slot.node_id, template_column_slot.source_column_index

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError

The above exception was the direct cause of the following exception:

historical_catalog_session = (<sqlalchemy.orm.session.Session object at 0x00000215D6B8EAE0>, 1)

    def test_historical_v9_combined_slot_identity_mutation_preserves_inherited_span(
        historical_catalog_session,
    ):
        session, company_id = historical_catalog_session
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
            nodes = list(session.scalars(select(TemplateLayoutNode).where(
                TemplateLayoutNode.template_version_id == version.template_version_id
            ).order_by(TemplateLayoutNode.order_index)))
            parent, child = nodes
            repository = TemplateCatalogRepository(session)
            repository.add_extraction_span(node_id=parent.node_id, source_column_index=2,
                start_row=2, end_row=3, span_order=1)
            inherited_span = repository.add_extraction_span(node_id=child.node_id,
                source_column_index=2, start_row=4, end_row=4, span_order=1)

            original = session.scalar(select(TemplateColumnSlot).where(
                TemplateColumnSlot.node_id == parent.node_id,
                TemplateColumnSlot.source_column_index == 2))
            replacement = TemplateColumnSlot(node_id=parent.node_id,
                slot_code="B_REPLACEMENT", ordinal=2, source_column_index=2,
                column_role="DATA")
            session.add(replacement)
>           session.flush()

src\tests\test_template_catalog_repository.py:746:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
.venv\Lib\site-packages\sqlalchemy\orm\session.py:4353: in flush
    self._flush(objects)
.venv\Lib\site-packages\sqlalchemy\orm\session.py:4488: in _flush
    with util.safe_reraise():
         ^^^^^^^^^^^^^^^^^^^
.venv\Lib\site-packages\sqlalchemy\util\langhelpers.py:122: in __exit__
    raise exc_value.with_traceback(exc_tb)
.venv\Lib\site-packages\sqlalchemy\orm\session.py:4449: in _flush
    flush_context.execute()
.venv\Lib\site-packages\sqlalchemy\orm\unitofwork.py:465: in execute
    rec.execute(self)
.venv\Lib\site-packages\sqlalchemy\orm\unitofwork.py:641: in execute
    util.preloaded.orm_persistence.save_obj(
.venv\Lib\site-packages\sqlalchemy\orm\persistence.py:94: in save_obj
    _emit_insert_statements(
.venv\Lib\site-packages\sqlalchemy\orm\persistence.py:1234: in _emit_insert_statements
    result = connection.execute(
.venv\Lib\site-packages\sqlalchemy\engine\base.py:1421: in execute
    return meth(
.venv\Lib\site-packages\sqlalchemy\sql\elements.py:526: in _execute_on_connection
    return connection._execute_clauseelement(
.venv\Lib\site-packages\sqlalchemy\engine\base.py:1643: in _execute_clauseelement
    ret = self._execute_context(
.venv\Lib\site-packages\sqlalchemy\engine\base.py:1848: in _execute_context
    return self._exec_single_context(
.venv\Lib\site-packages\sqlalchemy\engine\base.py:1988: in _exec_single_context
    self._handle_dbapi_exception(
.venv\Lib\site-packages\sqlalchemy\engine\base.py:2365: in _handle_dbapi_exception
    raise sqlalchemy_exception.with_traceback(exc_info[2]) from e
.venv\Lib\site-packages\sqlalchemy\engine\base.py:1969: in _exec_single_context
    self.dialect.do_execute(
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x00000215D6CA55B0>
cursor = <sqlite3.Cursor object at 0x00000215D6D146C0>
statement = 'INSERT INTO template_column_slot (node_id, slot_code, ordinal, source_column_index, column_role, header_path_key) VALUES (?, ?, ?, ?, ?, ?)'
parameters = (1, 'B_REPLACEMENT', 2, 2, 'DATA', None)
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x00000215D6DB2E10>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) UNIQUE constraint failed: template_column_slot.node_id, template_column_slot.source_column_index
E       [SQL: INSERT INTO template_column_slot (node_id, slot_code, ordinal, source_column_index, column_role, header_path_key) VALUES (?, ?, ?, ?, ?, ?)]
E       [parameters: (1, 'B_REPLACEMENT', 2, 2, 'DATA', None)]
E       (Background on this error at: https://sqlalche.me/e/20/gkpj)

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError
=============================================== short test summary info ===============================================
FAILED src/tests/test_template_catalog_repository.py::test_historical_v9_combined_slot_identity_mutation_preserves_inherited_span - sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) UNIQUE constraint failed: template_column_slot.node_id, tem...
1 failed, 19 passed in 9.58s