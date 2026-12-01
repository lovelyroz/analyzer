(analyzer) PS D:\winprojects\analyzer> .\.venv\Scripts\python.exe -m pytest
================================================= test session starts =================================================
platform win32 -- Python 3.12.9, pytest-9.1.1, pluggy-1.6.0
rootdir: D:\winprojects\analyzer
collected 11394 items / 22 errors / 34 skipped

======================================================= ERRORS ========================================================
___________________________ ERROR collecting Lib/site-packages/colorama/tests/ansi_test.py ____________________________
import file mismatch:
imported module 'colorama.tests.ansi_test' has this __file__ attribute:
  D:\winprojects\analyzer\.venv\Lib\site-packages\colorama\tests\ansi_test.py
which is not the same as the test file we want to collect:
  D:\winprojects\analyzer\Lib\site-packages\colorama\tests\ansi_test.py
HINT: remove __pycache__ / .pyc files and/or use a unique basename for your test file modules
________________________ ERROR collecting Lib/site-packages/colorama/tests/ansitowin32_test.py ________________________
import file mismatch:
imported module 'colorama.tests.ansitowin32_test' has this __file__ attribute:
  D:\winprojects\analyzer\.venv\Lib\site-packages\colorama\tests\ansitowin32_test.py
which is not the same as the test file we want to collect:
  D:\winprojects\analyzer\Lib\site-packages\colorama\tests\ansitowin32_test.py
HINT: remove __pycache__ / .pyc files and/or use a unique basename for your test file modules
________________________ ERROR collecting Lib/site-packages/colorama/tests/initialise_test.py _________________________
import file mismatch:
imported module 'colorama.tests.initialise_test' has this __file__ attribute:
  D:\winprojects\analyzer\.venv\Lib\site-packages\colorama\tests\initialise_test.py
which is not the same as the test file we want to collect:
  D:\winprojects\analyzer\Lib\site-packages\colorama\tests\initialise_test.py
HINT: remove __pycache__ / .pyc files and/or use a unique basename for your test file modules
__________________________ ERROR collecting Lib/site-packages/colorama/tests/isatty_test.py ___________________________
import file mismatch:
imported module 'colorama.tests.isatty_test' has this __file__ attribute:
  D:\winprojects\analyzer\.venv\Lib\site-packages\colorama\tests\isatty_test.py
which is not the same as the test file we want to collect:
  D:\winprojects\analyzer\Lib\site-packages\colorama\tests\isatty_test.py
HINT: remove __pycache__ / .pyc files and/or use a unique basename for your test file modules
__________________________ ERROR collecting Lib/site-packages/colorama/tests/winterm_test.py __________________________
import file mismatch:
imported module 'colorama.tests.winterm_test' has this __file__ attribute:
  D:\winprojects\analyzer\.venv\Lib\site-packages\colorama\tests\winterm_test.py
which is not the same as the test file we want to collect:
  D:\winprojects\analyzer\Lib\site-packages\colorama\tests\winterm_test.py
HINT: remove __pycache__ / .pyc files and/or use a unique basename for your test file modules
________________________ ERROR collecting Lib/site-packages/greenlet/tests/test_contextvars.py ________________________
ImportError while importing test module 'D:\winprojects\analyzer\Lib\site-packages\greenlet\tests\test_contextvars.py'.
Hint: make sure your test modules/packages have valid Python names.
Traceback:
C:\Users\Papa\AppData\Local\Programs\Python\Python312\Lib\importlib\__init__.py:90: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
Lib\site-packages\greenlet\tests\__init__.py:25: in <module>
    from . import leakcheck
Lib\site-packages\greenlet\tests\leakcheck.py:32: in <module>
    import objgraph
E   ModuleNotFoundError: No module named 'objgraph'
____________________________ ERROR collecting Lib/site-packages/greenlet/tests/test_cpp.py ____________________________
ImportError while importing test module 'D:\winprojects\analyzer\Lib\site-packages\greenlet\tests\test_cpp.py'.
Hint: make sure your test modules/packages have valid Python names.
Traceback:
C:\Users\Papa\AppData\Local\Programs\Python\Python312\Lib\importlib\__init__.py:90: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
Lib\site-packages\greenlet\tests\__init__.py:25: in <module>
    from . import leakcheck
Lib\site-packages\greenlet\tests\leakcheck.py:32: in <module>
    import objgraph
E   ModuleNotFoundError: No module named 'objgraph'
____________________ ERROR collecting Lib/site-packages/greenlet/tests/test_extension_interface.py ____________________
ImportError while importing test module 'D:\winprojects\analyzer\Lib\site-packages\greenlet\tests\test_extension_interface.py'.
Hint: make sure your test modules/packages have valid Python names.
Traceback:
C:\Users\Papa\AppData\Local\Programs\Python\Python312\Lib\importlib\__init__.py:90: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
Lib\site-packages\greenlet\tests\__init__.py:25: in <module>
    from . import leakcheck
Lib\site-packages\greenlet\tests\leakcheck.py:32: in <module>
    import objgraph
E   ModuleNotFoundError: No module named 'objgraph'
____________________________ ERROR collecting Lib/site-packages/greenlet/tests/test_gc.py _____________________________
ImportError while importing test module 'D:\winprojects\analyzer\Lib\site-packages\greenlet\tests\test_gc.py'.
Hint: make sure your test modules/packages have valid Python names.
Traceback:
C:\Users\Papa\AppData\Local\Programs\Python\Python312\Lib\importlib\__init__.py:90: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
Lib\site-packages\greenlet\tests\__init__.py:25: in <module>
    from . import leakcheck
Lib\site-packages\greenlet\tests\leakcheck.py:32: in <module>
    import objgraph
E   ModuleNotFoundError: No module named 'objgraph'
_________________________ ERROR collecting Lib/site-packages/greenlet/tests/test_generator.py _________________________
ImportError while importing test module 'D:\winprojects\analyzer\Lib\site-packages\greenlet\tests\test_generator.py'.
Hint: make sure your test modules/packages have valid Python names.
Traceback:
C:\Users\Papa\AppData\Local\Programs\Python\Python312\Lib\importlib\__init__.py:90: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
Lib\site-packages\greenlet\tests\__init__.py:25: in <module>
    from . import leakcheck
Lib\site-packages\greenlet\tests\leakcheck.py:32: in <module>
    import objgraph
E   ModuleNotFoundError: No module named 'objgraph'
_____________________ ERROR collecting Lib/site-packages/greenlet/tests/test_generator_nested.py ______________________
ImportError while importing test module 'D:\winprojects\analyzer\Lib\site-packages\greenlet\tests\test_generator_nested.py'.
Hint: make sure your test modules/packages have valid Python names.
Traceback:
C:\Users\Papa\AppData\Local\Programs\Python\Python312\Lib\importlib\__init__.py:90: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
Lib\site-packages\greenlet\tests\__init__.py:25: in <module>
    from . import leakcheck
Lib\site-packages\greenlet\tests\leakcheck.py:32: in <module>
    import objgraph
E   ModuleNotFoundError: No module named 'objgraph'
_________________________ ERROR collecting Lib/site-packages/greenlet/tests/test_greenlet.py __________________________
ImportError while importing test module 'D:\winprojects\analyzer\Lib\site-packages\greenlet\tests\test_greenlet.py'.
Hint: make sure your test modules/packages have valid Python names.
Traceback:
C:\Users\Papa\AppData\Local\Programs\Python\Python312\Lib\importlib\__init__.py:90: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
Lib\site-packages\greenlet\tests\__init__.py:25: in <module>
    from . import leakcheck
Lib\site-packages\greenlet\tests\leakcheck.py:32: in <module>
    import objgraph
E   ModuleNotFoundError: No module named 'objgraph'
______________________ ERROR collecting Lib/site-packages/greenlet/tests/test_greenlet_trash.py _______________________
ImportError while importing test module 'D:\winprojects\analyzer\Lib\site-packages\greenlet\tests\test_greenlet_trash.py'.
Hint: make sure your test modules/packages have valid Python names.
Traceback:
C:\Users\Papa\AppData\Local\Programs\Python\Python312\Lib\importlib\__init__.py:90: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
Lib\site-packages\greenlet\tests\__init__.py:25: in <module>
    from . import leakcheck
Lib\site-packages\greenlet\tests\leakcheck.py:32: in <module>
    import objgraph
E   ModuleNotFoundError: No module named 'objgraph'
___________________ ERROR collecting Lib/site-packages/greenlet/tests/test_interpreter_shutdown.py ____________________
ImportError while importing test module 'D:\winprojects\analyzer\Lib\site-packages\greenlet\tests\test_interpreter_shutdown.py'.
Hint: make sure your test modules/packages have valid Python names.
Traceback:
C:\Users\Papa\AppData\Local\Programs\Python\Python312\Lib\importlib\__init__.py:90: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
Lib\site-packages\greenlet\tests\__init__.py:25: in <module>
    from . import leakcheck
Lib\site-packages\greenlet\tests\leakcheck.py:32: in <module>
    import objgraph
E   ModuleNotFoundError: No module named 'objgraph'
___________________________ ERROR collecting Lib/site-packages/greenlet/tests/test_leaks.py ___________________________
ImportError while importing test module 'D:\winprojects\analyzer\Lib\site-packages\greenlet\tests\test_leaks.py'.
Hint: make sure your test modules/packages have valid Python names.
Traceback:
C:\Users\Papa\AppData\Local\Programs\Python\Python312\Lib\importlib\__init__.py:90: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
Lib\site-packages\greenlet\tests\__init__.py:25: in <module>
    from . import leakcheck
Lib\site-packages\greenlet\tests\leakcheck.py:32: in <module>
    import objgraph
E   ModuleNotFoundError: No module named 'objgraph'
________________________ ERROR collecting Lib/site-packages/greenlet/tests/test_stack_saved.py ________________________
ImportError while importing test module 'D:\winprojects\analyzer\Lib\site-packages\greenlet\tests\test_stack_saved.py'.
Hint: make sure your test modules/packages have valid Python names.
Traceback:
C:\Users\Papa\AppData\Local\Programs\Python\Python312\Lib\importlib\__init__.py:90: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
Lib\site-packages\greenlet\tests\__init__.py:25: in <module>
    from . import leakcheck
Lib\site-packages\greenlet\tests\leakcheck.py:32: in <module>
    import objgraph
E   ModuleNotFoundError: No module named 'objgraph'
___________________________ ERROR collecting Lib/site-packages/greenlet/tests/test_throw.py ___________________________
ImportError while importing test module 'D:\winprojects\analyzer\Lib\site-packages\greenlet\tests\test_throw.py'.
Hint: make sure your test modules/packages have valid Python names.
Traceback:
C:\Users\Papa\AppData\Local\Programs\Python\Python312\Lib\importlib\__init__.py:90: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
Lib\site-packages\greenlet\tests\__init__.py:25: in <module>
    from . import leakcheck
Lib\site-packages\greenlet\tests\leakcheck.py:32: in <module>
    import objgraph
E   ModuleNotFoundError: No module named 'objgraph'
__________________________ ERROR collecting Lib/site-packages/greenlet/tests/test_tracing.py __________________________
ImportError while importing test module 'D:\winprojects\analyzer\Lib\site-packages\greenlet\tests\test_tracing.py'.
Hint: make sure your test modules/packages have valid Python names.
Traceback:
C:\Users\Papa\AppData\Local\Programs\Python\Python312\Lib\importlib\__init__.py:90: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
Lib\site-packages\greenlet\tests\__init__.py:25: in <module>
    from . import leakcheck
Lib\site-packages\greenlet\tests\leakcheck.py:32: in <module>
    import objgraph
E   ModuleNotFoundError: No module named 'objgraph'
__________________________ ERROR collecting Lib/site-packages/greenlet/tests/test_version.py __________________________
ImportError while importing test module 'D:\winprojects\analyzer\Lib\site-packages\greenlet\tests\test_version.py'.
Hint: make sure your test modules/packages have valid Python names.
Traceback:
C:\Users\Papa\AppData\Local\Programs\Python\Python312\Lib\importlib\__init__.py:90: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
Lib\site-packages\greenlet\tests\__init__.py:25: in <module>
    from . import leakcheck
Lib\site-packages\greenlet\tests\leakcheck.py:32: in <module>
    import objgraph
E   ModuleNotFoundError: No module named 'objgraph'
__________________________ ERROR collecting Lib/site-packages/greenlet/tests/test_weakref.py __________________________
ImportError while importing test module 'D:\winprojects\analyzer\Lib\site-packages\greenlet\tests\test_weakref.py'.
Hint: make sure your test modules/packages have valid Python names.
Traceback:
C:\Users\Papa\AppData\Local\Programs\Python\Python312\Lib\importlib\__init__.py:90: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
Lib\site-packages\greenlet\tests\__init__.py:25: in <module>
    from . import leakcheck
Lib\site-packages\greenlet\tests\leakcheck.py:32: in <module>
    import objgraph
E   ModuleNotFoundError: No module named 'objgraph'
______________________________________ ERROR collecting Lib/site-packages/numpy _______________________________________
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
.venv\Lib\site-packages\_pytest\assertion\rewrite.py:188: in exec_module
    exec(co, module.__dict__)
Lib\site-packages\numpy\conftest.py:11: in <module>
    import hypothesis
E   ModuleNotFoundError: No module named 'hypothesis'
____________________ ERROR collecting Lib/site-packages/onnxruntime/transformers/bert_perf_test.py ____________________
ImportError while importing test module 'D:\winprojects\analyzer\Lib\site-packages\onnxruntime\transformers\bert_perf_test.py'.
Hint: make sure your test modules/packages have valid Python names.
Traceback:
C:\Users\Papa\AppData\Local\Programs\Python\Python312\Lib\importlib\__init__.py:90: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
Lib\site-packages\onnxruntime\transformers\bert_perf_test.py:29: in <module>
    import torch
E   ModuleNotFoundError: No module named 'torch'
=============================================== short test summary info ===============================================
ERROR Lib/site-packages/colorama/tests/ansi_test.py
ERROR Lib/site-packages/colorama/tests/ansitowin32_test.py
ERROR Lib/site-packages/colorama/tests/initialise_test.py
ERROR Lib/site-packages/colorama/tests/isatty_test.py
ERROR Lib/site-packages/colorama/tests/winterm_test.py
ERROR Lib/site-packages/greenlet/tests/test_contextvars.py
ERROR Lib/site-packages/greenlet/tests/test_cpp.py
ERROR Lib/site-packages/greenlet/tests/test_extension_interface.py
ERROR Lib/site-packages/greenlet/tests/test_gc.py
ERROR Lib/site-packages/greenlet/tests/test_generator.py
ERROR Lib/site-packages/greenlet/tests/test_generator_nested.py
ERROR Lib/site-packages/greenlet/tests/test_greenlet.py
ERROR Lib/site-packages/greenlet/tests/test_greenlet_trash.py
ERROR Lib/site-packages/greenlet/tests/test_interpreter_shutdown.py
ERROR Lib/site-packages/greenlet/tests/test_leaks.py
ERROR Lib/site-packages/greenlet/tests/test_stack_saved.py
ERROR Lib/site-packages/greenlet/tests/test_throw.py
ERROR Lib/site-packages/greenlet/tests/test_tracing.py
ERROR Lib/site-packages/greenlet/tests/test_version.py
ERROR Lib/site-packages/greenlet/tests/test_weakref.py
ERROR Lib/site-packages/numpy - ModuleNotFoundError: No module named 'hypothesis'
ERROR Lib/site-packages/onnxruntime/transformers/bert_perf_test.py
!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!! Interrupted: 22 errors during collection !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
=========================================== 34 skipped, 22 errors in 30.41s =


.\.venv\Scripts\python.exe -m pytest src/tests/test_canonical_stage6_adapter.py -q

 
 

src/tests/test_jalali_contract.py 
src/tests/test_task017_model_constraints.py 
src/tests/test_canonical_share_history.py 
src/tests/test_share_history_ui.py 
src/tests/test_canonical_queries.py 
src/tests/test_canonical_writer.py 
src/tests/test_canonical_stage5_adapter.py 
src/tests/test_canonical_stage6_adapter.py -q