# تحویل N1 — 2026-12-24

هر هفت Task موج N1 بررسی و در گزارش با source، قرارداد، شواهد موجود و مانع باقی‌مانده crosswalk شدند. یک نقص اجرایی در lineage map ابزار موجودی read-only اصلاح شد. یک regression test اضافه و دو fixture lineage به‌روز شدند. ۰ تست اجرا شد، مطابق درخواست مالک. Taskها PARTIAL و Wave برابر NOT BASELINED باقی ماندند؛ هیچ AC یا وضعیت رسمی ارتقا داده نشد.

منابع تغییرکرده در این کار:

- [گزارش N1](database/reports/waves/WAVE_N1_REPORT.md)
- [Master Packet](database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md)، بخش §9.372
- [reply.md](reply.md)

تغییر source: بله. `src/scripts/inspect_database_migration_state.py` برای شناسایی clean v1–v28 و historical-v9 v1–v29 و بررسی prefix تأییدشده اصلاح شد؛ یک regression test اضافه شد، دو fixture lineage به‌روز شدند و comment قدیمی در `src/scripts/rehearse_sqlite_migration_candidate.py` اصلاح شد. Schema/migration source تغییر نکرد. دیتابیس عملیاتی باز شد: **NO**. Migration روی دیتابیس واقعی اجرا شد: **NO**. تغییرها commit نشده‌اند. `prompt.md` پیش از این کار تغییر محلی داشت و دست‌نخورده باقی ماند.

Revision پایهٔ source review: `4fb80edbe725a2fd1fef02ccfb66e4ab16ee179a`; نسخهٔ جاری شامل تغییرهای uncommitted در ابزار و تست آن است. هیچ تستی روی این working tree اجرا نشده است.

موانع مالک: شواهد واقعی چنددوره‌ای برای 002/008؛ هویت و تاریخ انتشار/اصلاح/replay نسخه‌های واقعی برای 004؛ هر محیط تازه یا اثبات هویت اتصال زنده برای 005 (موجودی همان هدف ثبت‌شده دوباره درخواست نشده)؛ تعیین caller/مرز تراکنش CorporateAction یا تأیید نبود مسیر فعال برای 010؛ preservation disposition هدف و گیت‌های آمادگی/مجوز مستقل migration برای 011؛ و تمرین disposable هر دو lineage روی source دقیق برای 012. منبع تاریخی v1–v8 قبلاً پیدا و تأیید شده و دوباره درخواست نمی‌شود.

منبع فعلی migration: clean v1–v28 و historical-v9 v10–v29. شواهد مالک از نصب تاریخی-v9 v28 است؛ این شواهد v29 یا مجوز اجرای migration را ثابت نمی‌کند. Architecture §15 و بخش‌های قدیمی plan، snapshotهای تاریخ‌دارند و عددهای فعلی source را نشان نمی‌دهند.

فرمان واحد برای اجرای تست‌های owner-run (اجرا نشده):

```powershell
.\.venv\Scripts\python.exe -m pytest -q `
  src\tests\test_period_assignment.py `
  src\tests\test_stage5_forecast.py `
  src\tests\test_canonical_queries.py `

  src\tests\test_canonical_writer.py `
  src\tests\test_canonical_stage5_adapter.py `
  src\tests\test_stage6_evaluation.py `
.\.venv\Scripts\python.exe -m pytest -q `
  src\tests\test_excel_canonical_ingestion_integration.py `
  src\tests\test_codal_extraction.py `
  src\tests\test_market_fx_atomic_ingestion.py `
.\.venv\Scripts\python.exe -m pytest -q `
  src\tests\test_ingestion_ohlc.py `
  src\tests\test_ingestion_fx.py `
  src\tests\test_canonical_share_history.py `
.\.venv\Scripts\python.exe -m pytest -q `
  src\tests\test_inspect_database_migration_state.py `
  src\tests\test_migration_connection_transactions.py `
  src\tests\test_migration_2_foreign_key_retrofit.py `
.\.venv\Scripts\python.exe -m pytest -q `
  src\tests\test_migration_12_constraints.py `
  src\tests\test_stage1_database_integrity.py `
  src\tests\test_template_catalog_repository.py `
.\.venv\Scripts\python.exe -m pytest -q `
  src\tests\test_historical_v9_recovery_lineage.py `
  src\tests\test_rehearse_sqlite_migration_candidate.py `
  src\tests\test_sqlite_migration_safety.py
```


(analyzer) PS D:\winprojects\analyzer> .\.venv\Scripts\python.exe -m pytest -q `
>>   src\tests\test_period_assignment.py `
>>   src\tests\test_stage5_forecast.py `
>>   src\tests\test_canonical_queries.py
................................................................................................................ [ 33%]
................................................................................................................ [ 67%]
...........................................................................................................      [100%]
331 passed in 4.90s
(analyzer) PS D:\winprojects\analyzer> .\.venv\Scripts\python.exe -m pytest -q `   src\tests\test_canonical_writer.py `
>>   src\tests\test_canonical_stage5_adapter.py `
>>   src\tests\test_stage6_evaluation.py
.......................................................................................                          [100%]
87 passed in 17.43s
(analyzer) PS D:\winprojects\analyzer> .\.venv\Scripts\python.exe -m pytest -q `
>>   src\tests\test_excel_canonical_ingestion_integration.py `
>>   src\tests\test_codal_extraction.py `
>>   src\tests\test_market_fx_atomic_ingestion.py
.................................................                                                                [100%]
49 passed in 17.45s
(analyzer) PS D:\winprojects\analyzer> .\.venv\Scripts\python.exe -m pytest -q `
>>   src\tests\test_ingestion_ohlc.py `
>>   src\tests\test_ingestion_fx.py `
>>   src\tests\test_canonical_share_history.py
....................................................                                                             [100%]
52 passed in 4.75s
(analyzer) PS D:\winprojects\analyzer> .\.venv\Scripts\python.exe -m pytest -q `
>>   src\tests\test_migration_12_constraints.py `
>>   src\tests\test_stage1_database_integrity.py `
>>   src\tests\test_template_catalog_repository.py
...............................................................................                                  [100%]
79 passed in 14.89s
(analyzer) PS D:\winprojects\analyzer> .\.venv\Scripts\python.exe -m pytest -q `
>>   src\tests\test_historical_v9_recovery_lineage.py `
>>   src\tests\test_rehearse_sqlite_migration_candidate.py `
>>   src\tests\test_sqlite_migration_safety.py
....................                                                                                             [100%]
20 passed in 2.86s
(analyzer) PS D:\winprojects\analyzer> .\.venv\Scripts\python.exe -m pytest -q src\tests\test_inspect_database_migration_state.py src\tests\test_migration_connection_transactions.py src\tests\test_migration_2_foreign_key_retrofit.py
>>
..................                                                                                               [100%]
18 passed in 1.21s