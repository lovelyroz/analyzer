(analyzer) PS D:\winprojects\analyzer> pytest -q --basetemp .pytest_wave_w2 src/tests/test_canonical_writer.py
.....................................                                                                            [100%]
37 passed in 189.77s (0:03:09)
(analyzer) PS D:\winprojects\analyzer> pytest -q --basetemp .pytest_wave_w2 src/tests/test_task001_compiled_metadata_parity.py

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
E     File "D:\winprojects\analyzer\src\tests\test_task001_compiled_metadata_parity.py", line 241
E       _assert_metadata_shape_matches(\n            engine, "historical_v9", allow_historical_v9_columns=True\n        )
E                                       ^
E   SyntaxError: unexpected character after line continuation character
=============================================== short test summary info ===============================================
ERROR src/tests/test_task001_compiled_metadata_parity.py
!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!! Interrupted: 1 error during collection !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
1 error in 0.31s