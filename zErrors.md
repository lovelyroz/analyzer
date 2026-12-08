(analyzer) PS D:\winprojects\analyzer> .\.venv\Scripts\python.exe -m pytest -q src\tests\test_excel_template_matching.py src\tests\test_template_catalog_repository.py src\tests\test_excel_adapter.py src\tests\test_excel_canonical_ingestion_integration.py
..........F................................................                                                   [100%]
===================================================== FAILURES =====================================================
______________________________ test_merged_range_crossing_table_boundary_is_rejected _______________________________

    def test_merged_range_crossing_table_boundary_is_rejected():
        expected = merged_range_fingerprint(("A1:D1",))

>       result = match_template(_merged_template(expected), _merged_observation("A1:D1"))
                                                            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^

src\tests\test_excel_template_matching.py:204:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\tests\test_excel_template_matching.py:155: in _merged_observation
    sheet["B1"] = "Amount"
    ^^^^^^^^^^^
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <Worksheet "Annual">, key = 'B1', value = 'Amount'

    def __setitem__(self, key, value):
>       self[key].value = value
        ^^^^^^^^^^^^^^^
E       AttributeError: 'MergedCell' object attribute 'value' is read-only

.venv\Lib\site-packages\openpyxl\worksheet\worksheet.py:317: AttributeError
============================================= short test summary info ==============================================
FAILED src/tests/test_excel_template_matching.py::test_merged_range_crossing_table_boundary_is_rejected - AttributeError: 'MergedCell' object attribute 'value' is read-only
1 failed, 58 passed in 11.16s