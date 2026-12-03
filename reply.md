پرامپت ۵ تا سطح پیاده‌سازی منبع انجام شد: کاتالوگ پایدار قالب‌های BANK، مخزن و سرویس چرخه‌عمر اضافه شدند و adapter/writer به آن‌ها وصل شدند. نسخهٔ دقیق قالب در `CanonicalReportVersion` ذخیره می‌شود. قالب Parsian ثبت یا تأیید نشده و همچنان `CANDIDATE_ONLY_NOT_APPROVED` است.

**فایل‌های تغییرکرده**

- مدل و کد: [template_catalog.py](D:/winprojects/analyzer/src/models/template_catalog.py)، [canonical.py](D:/winprojects/analyzer/src/models/canonical.py)، [deterministic_matcher.py](D:/winprojects/analyzer/src/ingestion/excel/deterministic_matcher.py)، [template_catalog.py](D:/winprojects/analyzer/src/ingestion/excel/template_catalog.py)، [template_repository.py](D:/winprojects/analyzer/src/ingestion/excel/template_repository.py)، [template_lifecycle.py](D:/winprojects/analyzer/src/ingestion/excel/template_lifecycle.py)، [adapter.py](D:/winprojects/analyzer/src/ingestion/excel/adapter.py)، [canonical_writer.py](D:/winprojects/analyzer/src/ingestion/canonical_writer.py)، [runner.py](D:/winprojects/analyzer/src/migrations/runner.py)
- تست‌هایی که نوشته یا به‌روزرسانی شدند: [test_excel_template_catalog.py](D:/winprojects/analyzer/src/tests/test_excel_template_catalog.py)، [test_excel_adapter.py](D:/winprojects/analyzer/src/tests/test_excel_adapter.py)، [test_canonical_writer.py](D:/winprojects/analyzer/src/tests/test_canonical_writer.py)، [test_template_catalog_repository.py](D:/winprojects/analyzer/src/tests/test_template_catalog_repository.py)، [test_historical_v9_recovery_lineage.py](D:/winprojects/analyzer/src/tests/test_historical_v9_recovery_lineage.py)، [test_migration_12_constraints.py](D:/winprojects/analyzer/src/tests/test_migration_12_constraints.py)، [test_task017_model_constraints.py](D:/winprojects/analyzer/src/tests/test_task017_model_constraints.py)، [test_canonical_share_history.py](D:/winprojects/analyzer/src/tests/test_canonical_share_history.py)، [test_stage1_database_integrity.py](D:/winprojects/analyzer/src/tests/test_stage1_database_integrity.py)، [test_stage1_rules.py](D:/winprojects/analyzer/src/tests/test_stage1_rules.py)
- گزارش‌ها: [DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md](D:/winprojects/analyzer/database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md)، [DB-DES-008](D:/winprojects/analyzer/database/reports/DB_DES_008_COMPANY_TABLE_TEMPLATE_RELATIONAL_SCHEMA_PROPOSAL.md)، [DB-ING-003](D:/winprojects/analyzer/database/reports/DB_ING_003_EXCEL_ADAPTER_READINESS.md)، [DB-ING-006](D:/winprojects/analyzer/database/reports/DB_ING_006_VISUAL_TABLE_REGION_DETECTION.md)، [DB-MIG-001](D:/winprojects/analyzer/database/reports/DB_MIG_001_FORWARD_MIGRATION_AND_DATA_COMPATIBILITY_PLAN.md)، [DB-MIG-003](D:/winprojects/analyzer/database/reports/DB_MIG_003_ORM_MIGRATION_SCHEMA_ALIGNMENT_AUDIT.md)، [DB-TEST-001](D:/winprojects/analyzer/database/reports/DB_TEST_001_MODEL_MIGRATION_TESTS.md)

تصمیم‌های فیزیکی اصلی: فقط دو نوع گزارش `MONTHLY_ACTIVITY` و `PERIODIC_FINANCIAL` مجازند؛ هر شرکت و نوع گزارش یک قالب دارد؛ نسخه‌ها چرخهٔ `DRAFT/APPROVED/RETIRED` و زنجیرهٔ `supersedes` دارند؛ نسخهٔ قدیمی گزارش canonical بدون حدس‌زدن قالب به‌صورت `NULL` باقی می‌ماند. مهاجرت clean-install نسخهٔ ۱۳ و ادامهٔ lineage تاریخی v9 نسخهٔ ۱۴ است. مهاجرت برای مقدارهای نوع گزارش پشتیبانی‌نشده fail-closed است و داده را بازطبقه‌بندی نمی‌کند.

وضعیت کارها جداگانه: **Task 013 / DB-MIG-003: PARTIAL** تا اجرای owner-run و مقایسهٔ schema؛ **Task 016 / DB-ING-003: PARTIAL** تا پذیرش جریان پایدار، نگاشت‌های معنایی تولیدی و اتصال UI؛ **Task 033 / DB-ING-006: PARTIAL** تا تأیید مرزها و partitionها و بررسی workbook دورهٔ مستقل. در مخزن چارچوب UI و احراز هویت پیدا نشد؛ سرویس/API و محدودیت actor در گزارش‌ها ثبت شده، اما UI یا احراز هویت اضافه نشده است.

تست‌ها، دیتابیس و migration اجرا نشدند؛ Git هم اجرا نشد. فقط parse ایستای AST برای ۱۹ فایل Python موفق بود. فایل‌های `reply.md`، `zErrors.md`، `temp.md` و `WORKFLOW_RULES.md` تغییر نکردند.

فرمان‌های پیشنهادی PowerShell برای اجرای خودتان:

```powershell
.\.venv\Scripts\python.exe -m pytest src/tests/test_template_catalog_repository.py src/tests/test_excel_template_catalog.py src/tests/test_excel_adapter.py src/tests/test_canonical_writer.py src/tests/test_historical_v9_recovery_lineage.py src/tests/test_migration_12_constraints.py src/tests/test_task017_model_constraints.py src/tests/test_canonical_share_history.py src/tests/test_stage1_database_integrity.py src/tests/test_stage1_rules.py --basetemp=Temp\pytest-prompt5-focused-20261203
```

```powershell
.\.venv\Scripts\python.exe -m pytest src/tests --basetemp=Temp\pytest-prompt5-full-20261203
```

(analyzer) PS D:\winprojects\analyzer> .\.venv\Scripts\python.exe -m pytest src/tests --basetemp=Temp\pytest-prompt5-full-20261203
================================================= test session starts =================================================
platform win32 -- Python 3.12.9, pytest-9.1.1, pluggy-1.6.0
rootdir: D:\winprojects\analyzer
configfile: pytest.ini
collected 2034 items

src\tests\test_approval_catalog.py .....                                                                         [  0%]
src\tests\test_canonical_ingestion_admission.py ..................                                               [  1%]
src\tests\test_canonical_queries.py ...                                                                          [  1%]
src\tests\test_canonical_share_history.py ................                                                       [  2%]
src\tests\test_canonical_stage5_adapter.py ............                                                          [  2%]
src\tests\test_canonical_stage6_adapter.py ........                                                              [  3%]
src\tests\test_canonical_writer.py .......................                                                       [  4%]
src\tests\test_codal_digit_normalization.py .                                                                    [  4%]
src\tests\test_codal_extraction.py ......                                                                        [  4%]
src\tests\test_excel_adapter.py ...........                                                                      [  5%]
src\tests\test_excel_canonical_input.py ....................                                                     [  6%]
src\tests\test_excel_observation_dto.py ................                                                         [  6%]
src\tests\test_excel_source_reader.py ..............                                                             [  7%]
src\tests\test_excel_template_catalog.py ..........                                                              [  8%]
src\tests\test_excel_template_matching.py ........                                                               [  8%]
src\tests\test_financial_numbers.py ..........................                                                   [  9%]
src\tests\test_historical_v9_recovery_lineage.py ....                                                            [  9%]
src\tests\test_ingestion_fx.py ........                                                                          [ 10%]
src\tests\test_ingestion_ohlc.py ..............                                                                  [ 10%]
src\tests\test_jalali_contract.py ........................                                                       [ 12%]
src\tests\test_market_fx_adapters.py ......                                                                      [ 12%]
src\tests\test_market_fx_atomic_ingestion.py ..............                                                      [ 13%]
src\tests\test_market_fx_preflight.py ....................                                                       [ 14%]
src\tests\test_market_history_query.py .................                                                         [ 14%]
src\tests\test_migration_12_constraints.py ................................                                      [ 16%]
src\tests\test_share_history_ui.py .                                                                             [ 16%]
src\tests\test_stage1_database_architecture.py .                                                                 [ 16%]
src\tests\test_stage1_database_integrity.py .....                                                                [ 16%]
src\tests\test_stage1_rules.py .............                                                                     [ 17%]
src\tests\test_stage2_kpis.py ..................                                                                 [ 18%]
src\tests\test_stage3_scoring.py .................                                                               [ 19%]
src\tests\test_stage4_trend.py ................................................................................. [ 23%]
.....................                                                                                            [ 24%]
src\tests\test_stage5_forecast.py .............................................................................. [ 28%]
................................................................................................................ [ 33%]
................................................................................................................ [ 39%]
....                                                                                                             [ 39%]
src\tests\test_stage6_artifact_boundary.py ........                                                              [ 39%]
src\tests\test_stage6_artifact_identity.py ......................................                                [ 41%]
src\tests\test_stage6_evaluation.py .......                                                                      [ 41%]
src\tests\test_stage6_evaluation_foundation.py .............................                                     [ 43%]
src\tests\test_stage6_evaluation_metrics.py .......................                                              [ 44%]
src\tests\test_stage6_p25_adversarial.py ..................                                                      [ 45%]
src\tests\test_stage6_p25_selection.py ..................                                                        [ 46%]
src\tests\test_stage6_p38_closure.py .................                                                           [ 47%]
src\tests\test_stage6_p39_cutoff.py ...................                                                          [ 47%]
src\tests\test_stage6_p40_duplicates.py ...................                                                      [ 48%]
src\tests\test_stage6_p41_cutoff_identity.py .................                                                   [ 49%]
src\tests\test_stage6_production_pipeline.py ........................................                            [ 51%]
src\tests\test_stage6_reliability_governance.py ................................                                 [ 53%]
src\tests\test_stage6_scenario_isolation.py ......................                                               [ 54%]
src\tests\test_stage789_service_interface.py ....                                                                [ 54%]
src\tests\test_stage7_valuation.py ............................................................................. [ 58%]
.................................                                                                                [ 59%]
src\tests\test_stage8_market.py ................................................................................ [ 63%]
................................................................................................................ [ 69%]
................................................................................................................ [ 74%]
................................................................................................................ [ 80%]
................................................................................................................ [ 85%]
................................................................................................................ [ 91%]
........................................................................                                         [ 94%]
src\tests\test_stage8_market_parameters.py ..                                                                    [ 95%]
src\tests\test_stage8_market_service.py ..........................................................               [ 97%]
src\tests\test_stage9_decision.py ...................                                                            [ 98%]
src\tests\test_task017_model_constraints.py ..................                                                   [ 99%]
src\tests\test_template_catalog_repository.py .....                                                              [100%]

========================================== 2034 passed in 3388.87s (0:56:28) =====


(analyzer) PS D:\winprojects\analyzer> .\.venv\Scripts\python.exe -m pytest src/tests/test_template_catalog_repository.py src/tests/test_excel_template_catalog.py src/tests/test_excel_adapter.py src/tests/test_canonical_writer.py src/tests/test_historical_v9_recovery_lineage.py src/tests/test_migration_12_constraints.py src/tests/test_task017_model_constraints.py src/tests/test_canonical_share_history.py src/tests/test_stage1_database_integrity.py src/tests/test_stage1_rules.py --basetemp=Temp\pytest-prompt5-focused-20261203
================================================= test session starts =================================================
platform win32 -- Python 3.12.9, pytest-9.1.1, pluggy-1.6.0
rootdir: D:\winprojects\analyzer
configfile: pytest.ini
collected 137 items

src\tests\test_template_catalog_repository.py .....                                                              [  3%]
src\tests\test_excel_template_catalog.py ..........                                                              [ 10%]
src\tests\test_excel_adapter.py ...........                                                                      [ 18%]
src\tests\test_canonical_writer.py .......................                                                       [ 35%]
src\tests\test_historical_v9_recovery_lineage.py ....                                                            [ 38%]
src\tests\test_migration_12_constraints.py ................................                                      [ 62%]
src\tests\test_task017_model_constraints.py ..................                                                   [ 75%]
src\tests\test_canonical_share_history.py ................                                                       [ 86%]
src\tests\test_stage1_database_integrity.py .....                                                                [ 90%]
src\tests\test_stage1_rules.py .............                                                                     [100%]

========================================== 137 passed in 3180.49s (0:53:00) ====