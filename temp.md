(analyzer) PS D:\winprojects\analyzer> .\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_w2_part1 src\tests\test_task017_model_constraints.py src\tests\test_stage1_database_integrity.py src\tests\test_historical_v9_recovery_lineage.py src\tests\test_migration_12_constraints.py src\tests\test_schema_integrity_parity.py src\tests\test_stage1_database_architecture.py
............................................................................................................. [ 93%]
.......                                                                                                       [100%]
116 passed in 6640.34s (1:50:40)

(analyzer) PS D:\winprojects\analyzer> .\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_w2_part2 src\tests\test_company_registration_ui.py src\tests\test_company_fiscal_calendar_service.py src\tests\test_company_fiscal_calendar.py src\tests\test_company_fiscal_year.py src\tests\test_canonical_writer.py
....................................................................................                             [100%]
84 passed in 4973.98s (1:22:53)

(analyzer) PS D:\winprojects\analyzer> .\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_w2_part3 src\tests\test_excel_adapter.py src\tests\test_excel_canonical_ingestion_integration.py src\tests\test_excel_canonical_input.py src\tests\test_excel_source_reader.py src\tests\test_excel_template_catalog.py src\tests\test_excel_template_matching.py src\tests\test_canonical_ingestion_admission.py src\tests\test_template_catalog_repository.py
................................................................................................................ [ 90%]
............                                                                                                     [100%]
124 passed in 2509.46s (0:41:49)