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

# N1 final delivery handoff - 2026-12-24

# N1 delivery handoff - 2026-12-24

Current source revision inspected: `f16773ce27ef191fcc58370a3497184cd82b084c` (`master`). No source or test code changed in this delivery pass. The requested migration plan was absent from current files and Git history showed it was removed on 2026-12-21 (`ca35812525f6784ee349ebadd5702cd7fb096f33`) because it had been absorbed into W4. It has been restored at the requested canonical path and reconciled to current runner/test source.

## Files changed

- `database/WAVE_EXECUTION_PLAN_V1.md`: defines delivery closure separately from formal Wave acceptance in ?10-11 and the consolidated closure rule at ?296; clarifies missing AC denominator vs unresolved actionable design work.
- `database/reports/DB_MIG_001_FORWARD_MIGRATION_AND_DATA_COMPATIBILITY_PLAN.md`: restored and fully reconciled current clean and historical-v9 migration plan.
- `database/reports/waves/WAVE_N1_REPORT.md`: current source crosswalk, owner evidence, dependency and owner-gate disposition.
- `database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md`: updated the seven Task summary rows and N1 dashboard disposition; appended ?9.375 as current N1 reconciliation. Formal statuses and AC denominators remain unchanged.
- `database/DB_WORK_LOG.md`: added DB-WL-281.
- `reply.md`: this handoff.

Pre-existing worktree changes in `prompt.md` and `zErrors.md` were left untouched.

## Source and migration findings

- Legacy Report keeps one required `financial_period_id`; per-Fact legacy inputs can carry explicit period IDs and are company-validated. Canonical Facts retain evidence-backed Jalali period identity. Legacy chronological selection uses actual period end date and ID only as a tie-breaker.
- PIT readers apply publication cutoff before selection and fail closed on relevant ambiguity. Stage 6 first-known actual selection remains a separate evaluation contract. Canonical supersession and correction validation are checked in writer and reader paths.
- Read-only migration inspector matches current runner lineage names and will not create/open a missing SQLite target for write. Runtime connection identity remains distinct from static source configuration.
- CODAL and canonical Excel use durable STARTED runs and transactional business writes; Market/FX use the shared STARTED/failure helpers and batch transaction. Manual ShareHistory keeps its settled caller-owned transaction policy. No active in-repository CorporateAction writer, repository, service or API caller was found; the forecast path is read-only.
- No new agent-actionable code/test defect was found. Migration 12 already enforces Jalali validity/order at SQLite level. No schema or migration code was changed.

## Test evidence

The owner supplied **636 passed, zero failures reported** after fixing the migration-inspector fixture (`row_factory = sqlite3.Row`). The post-fix output supersedes the earlier 17-pass/1-fail result. Its tested working-tree SHA was not supplied and remains unknown. The unchanged suite was not rerun.

No test was added or modified in this pass, so no owner test command is required for these documentation-only edits. Tests were not run by the assistant. Existing owner-run migration groups include clean v1-v28 initialization, historical-v9 v1-v8/v9/v10-v29, candidate-only rehearsal and source immutability, the template rebuild and Forecast-drop boundaries, migration transaction safety and SQLite recovery fixtures. Their assertions are described in the N1 report and migration plan; no operational database state is claimed.

## Task-by-Task disposition

| Task | Formal status | Delivery finding | Remaining owner evidence |
|---|---|---|---|
| 002 / DB-AUD-002 | PARTIAL / NOT BASELINED | Period caller/ordering and legacy/canonical behavior reconciled; no invented primary period. | Owner-approved redacted multi-period source and explicit temporal groups. |
| 004 / DB-AUD-004 | PARTIAL / NOT BASELINED | PIT caller paths and Stage 6 selector distinction reconciled. | Sanitized real Report/ReportVersion identity, publication, audit/restatement, correction/replay and supersession evidence. |
| 005 / DB-AUD-005 | PARTIAL / NOT BASELINED | Static URL, inspector read-only behavior and exact current lineage maps reconciled. | Only changed/additional environment inventory or live process identity output; same-target inventory is not requested again. |
| 008 / DB-DES-003 | PARTIAL / NOT BASELINED | Logical/physical contract and application-vs-DB enforcement reconciled; Migration 12 direct-SQL Jalali guards already exist. | Approved company-calendar/source mapping and same multi-period evidence as Task 002. |
| 010 / DB-DES-005 | PARTIAL / NOT BASELINED | Active ingestion transactions and caller inventory reconciled; no CorporateAction writer found in source. | Only identify transaction boundary if an external/deployed writer exists. |
| 011 / DB-MIG-001 | PARTIAL / NOT BASELINED | Current complete forward plan now covers exact clean v1-v28 and historical-v9 v1-v8 + v9 + v10-v29. | Target-specific preservation/disposition, capability/recovery evidence and explicit migration authorization. |
| 012 / DB-MIG-002 | PARTIAL / NOT BASELINED | Disposable test-source coverage reconciled for both heads and preservation boundaries; owner results accepted with SHA unknown. | No repeated unchanged test run. Any later code/test change requires only affected focused owner tests. |

## Cross-task and migration disposition

002/008 preserve Report compatibility metadata vs per-Fact canonical period identity. 002/004 separate financial period from publication visibility. 004/010 separate ReportVersion lifecycle from IngestionRun lifecycle. 008/010 assign/validate periods before persistence within the owning transaction. 005/011 separate installed target evidence from source lineage. 011/012 connect plan boundaries to disposable tests without inferring target state. The historical v1-v8 provenance gate is closed.

Clean source head is v28. Historical-v9 source head is v29; the reported installed local target is v28 and is not proof of v29. Clean v17 / historical v18 rebuilds shared template scope. Clean v18 / historical v19 drops `forecast_input_refs` and `forecast_versions`. The source checks dependencies for the final drop, but no populated table is presumed safe to delete. Any real migration still requires target-specific evidence and explicit owner authorization.

## Final disposition and safety

**N1 DELIVERY CLOSED - OWNER GATES REMAIN.** Formal Wave acceptance stays **NOT BASELINED / OPEN** because the complete authoritative numbered AC denominator is unavailable and owner gates remain. All seven Tasks stay PARTIAL. No acceptance percentage is invented. No operational/application database, backup, recovery artifact, WAL or SHM was accessed, and no real migration ran.

All changes remain uncommitted. No commit was created.
