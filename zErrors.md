(analyzer) PS D:\winprojects\analyzer> .\.venv\Scripts\python.exe -m pytest -x -vv --tb=short --basetemp .pytest_wave_w1_diag src\tests\test_schema_integrity_parity.py src\tests\test_migration_12_constraints.py src\tests\test_historical_v9_recovery_lineage.py src\tests\test_stage1_database_integrity.py src\tests\test_task017_model_constraints.py src\tests\test_canonical_writer.py src\tests\test_template_catalog_repository.py
=============================================== test session starts ================================================
platform win32 -- Python 3.12.9, pytest-9.1.1, pluggy-1.6.0 -- D:\winprojects\analyzer\.venv\Scripts\python.exe
cachedir: .pytest_cache
rootdir: D:\winprojects\analyzer
configfile: pytest.ini
collected 179 items

src/tests/test_schema_integrity_parity.py::test_nullable_integrity_guards_reject_direct_sql_insert_and_update[instant-months] ERROR [  0%]

====================================================== ERRORS ======================================================
_______ ERROR at setup of test_nullable_integrity_guards_reject_direct_sql_insert_and_update[instant-months] _______
.venv\Lib\site-packages\sqlalchemy\engine\base.py:1969: in _exec_single_context
    self.dialect.do_execute(
.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: in do_execute
    cursor.execute(statement, parameters)
E   sqlite3.OperationalError: no such table: financial_metrics

The above exception was the direct cause of the following exception:
src\tests\test_schema_integrity_parity.py:41: in nullable_guard_db
    connection.execute(text(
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
.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: in do_execute
    cursor.execute(statement, parameters)
E   sqlalchemy.exc.OperationalError: (sqlite3.OperationalError) no such table: financial_metrics
E   [SQL: INSERT INTO financial_metrics (metric_id,metric_code,metric_name,category,value_type,flow_or_stock) VALUES (?,?,?,'TEST','CURRENCY_IRR','FLOW')]
E   [parameters: (1, 'F02_TEST_1', 'F02 test 1')]
E   (Background on this error at: https://sqlalche.me/e/20/e3q8)
============================================= short test summary info ==============================================
ERROR src/tests/test_schema_integrity_parity.py::test_nullable_integrity_guards_reject_direct_sql_insert_and_update[instant-months] - sqlalchemy.exc.OperationalError: (sqlite3.OperationalError) no such table: financial_metrics
[SQL: INSERT INTO financial_metrics (metric_id,metric_code,metric_name,category,value_type,flow_or_stock) VALUES (?,?,?,'TEST','CURRENCY_IRR','FLOW')]
[parameters: (1, 'F02_TEST_1', 'F02 test 1')]
(Background on this error at: https://sqlalche.me/e/20/e3q8)
!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!! stopping after 1 failures !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
================================================= 1 error in 2.09s ===