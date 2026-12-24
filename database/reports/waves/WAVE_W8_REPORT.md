# W8 — Canonical end-to-end and exit assessment

**State:** OPEN — DELIVERY CHECKLIST COMPLETE; FINAL EXIT / OWNER EVIDENCE PENDING  
**Member Tasks:** 026, 019, 020, 036  
**Purpose:** Prove canonical ingestion, downstream semantic preservation and final Database Configuration exit criteria.

## Progress dashboard

| Measure | Current |
|---|---:|
| Wave acceptance progress | **NOT BASELINED** |
| Discovery checklist | 7 / 7 |
| Delivery checklist | 6 / 6 |
| Reconcile checklist | 4 / 6 |
| Task AC inventory | Tasks 019/020/026/036: Task 019 has an 8-gap subscore, Task 020 has 10 DB_EXIT_001 criteria, Task 026 has logical acceptance clauses, Task 036 has the DB-IMPL-001 implementation contract; no shared formal numbered Task AC denominator |

**Calculation rule:** Do not publish a numeric Wave percentage until every member Task's authoritative AC inventory has been checked against the Master Packet and all Task percentages have a complete denominator. Once baselined, Wave % = pooled MET ACs ÷ pooled in-scope ACs × 100. The three stage checklists are reported separately.

## Task progress and checklist

| Task | Formal status at baseline | Task % | AC denominator | Current residual / control note |
|---|---|---:|---:|---|
| 026 | PARTIAL | NOT BASELINED | DB-DES-006 logical acceptance clauses; no numbered Master Packet AC set | Generic canonical Excel writer and DB→query→adapter→Forecast test exist; legacy CODAL caller still writes RawFinancialFact and is not proven wired to canonical Writer. Production workbook/Metric/Dimension/Template approvals remain open. |
| 019 | PARTIAL | NOT BASELINED | DB-TEST-003 tracked gap register: 8 items, not Task ACs | G1 code/test closed (owner 420-pass guard/conversion regression); G6 closed (owner 366-pass canonical share/Stage5 integration); G2 fail-closed guard tested but semantic BANK Stage5 mapping/approval remains open. 7/8 (87.5%) is only the code/test gap subscore. Migration 16/17 are not applied to installed DBs. |
| 020 | PARTIAL | NOT BASELINED | 10 exit criteria in DB_EXIT_001; Master Packet §6 separately lists 7 high-level project exit conditions | Assessment is complete, but all ten global exit criteria remain PARTIAL; final Database Configuration exit is not met. |
| 036 | PARTIAL | NOT BASELINED | DB-IMPL-001 implementation scope in Master Packet §9.45–§9.49 and `DB_IMPL_001_CANONICAL_DATABASE_AND_EXCEL_WRITER.md`; no numbered AC denominator | Canonical Jalali schema, atomic Excel Writer, replay/conflict and PIT query are implemented; historical Migration9 lineage, installed-target reconciliation, production workbook/Template/Metric approvals and real caller acceptance remain open. |

## DISCOVERY checklist — read-only
- [x] Verify Task IDs, titles and formal PARTIAL statuses against Master Packet and Task Checklist Register.
- [x] Reconcile Task 019's 8 tracked Canonical Forecast gaps separately from formal Task ACs; G1 code/test and G6 are closed, G2 remains semantically open.
- [x] Reconcile Task 020's ten global exit criteria; the assessment is complete but all ten criteria remain PARTIAL.
- [x] Reconcile Task 026 logical pipeline contract with current canonical Excel writer and legacy CODAL service; distinguish generic Excel path from CODAL-specific caller wiring.
- [x] Reconcile Task 036 / DB-IMPL-001 canonical database and Excel Writer implementation, including historical Migration9 and production approval gates.
- [x] Map upstream dependencies W0–W7: inventory, migration/installed schema, period/PIT, semantic catalog, Template approval and Feed provenance all gate final exit.
- [x] Freeze W8 Wave Contract and consolidated final Owner Request Package.

## DELIVERY checklist
- [x] Reconcile current Canonical Forecast G1/G2/G6 implementation and owner-run test evidence.
- [x] Crosswalk Task 036's canonical ORM, additive migration9 source, atomic Writer, replay/conflict behavior and PIT query against its existing implementation report.
- [x] Update DB_TEST_003 gap-closure summary to distinguish 7/8 code/test gap subscore from Task 019 status and installed DB acceptance.
- [x] Update DB_DES_006 to record the canonical Excel writer while retaining CODAL-specific integration gaps.
- [x] Refresh DB_EXIT_001 and Master Packet current-source descriptions; preserve Task 019/020/026 PARTIAL statuses and global exit criteria.
- [x] Prepare one consolidated owner verification package; do not run tests, migrations or database operations.

## RECONCILE checklist
- [x] Update each Task's checklist state and evidence in گزارش موج مربوط در `reports/waves/`.
- [x] Leave Task percentages unchanged; no complete formal numbered AC denominator exists for all three members.
- [ ] Recalculate Wave % only if/when authoritative Task AC denominators are reconciled.
- [ ] Record new owner-run output and verification date when supplied; existing 366/419/420 results are bounded to named modules.
- [x] Record all upstream owner gates and ten global exit criteria as still PARTIAL.
- [x] Update Master Packet current-source facts without changing formal statuses/dashboard; append one Work Log entry.

## Blockers and Owner Request Package

| ID | Required owner input / decision | Blocks | State |
|---|---|---|---|
| W0 | CLOSED: all 38 Task identities are reconciled (12 DONE / 26 PARTIAL / 0 OPEN); Task 036 = DB-IMPL-001 and Task 037 = DB-IMPL-003 are registered and assigned to W8/W7. | No remaining W0 inventory blocker. | CLOSED |
| W4 | Provide full read-only inventory per installed environment and explicit data disposition for forecast_versions/forecast_input_refs before Migration 18/19; target-specific Migration 17/18 rebuild evidence. | Physical schema/migration acceptance. | Owner evidence/decision pending |
| W5/W6 | Approve BANK Metric/Dimension semantics, common Template revision/geometry, independent later-period workbook and CSV scope; do not infer candidate approvals. | Canonical production ingestion and downstream integration. | Owner approval pending |
| W7 | Provide authenticated FREE_MARKET source, EXCHANGE_CENTER provenance/timestamps, MarketDaily revision/availability and Share/CorporateAction input contract; resolve generic FX V1 rate-type boundary. | Non-financial Feed acceptance. | Owner evidence/decision pending |
| 019 | Approve full BANK Stage5 input contract for NII/NIM/loan/deposit/NPL/attributable profit/equity and explicit mappings/approvals; retain fail-closed guard until then. | G2 and Canonical BANK Forecast. | Owner approval pending |
| 019/012 | Migration16 clean / 17 historical-v9 and all later source migrations need controlled owner deployment/reconciliation; no installed DB version is inferred from source. | Installed DB conversion-policy acceptance. | Owner deployment gate |
| 036 / DB-IMPL-001 | Reconcile the historical `codal_excel_source_metadata` Migration9 conflict against each installed target, obtain read-only schema/ledger evidence, and obtain approved production workbook/Template/Metric/temporal bindings. No migration or legacy data rewrite is authorized by this Wave. | Canonical Writer production acceptance and installed schema lineage. | Owner evidence/approval pending |
| 020 | Reassess all ten global exit criteria only after upstream evidence and owner-run integrated verification are complete. | Final exit. | Not met |

## Consolidated owner verification request

After syncing the current `master`, run once from the repository root in PowerShell:

```powershell
.\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_wave_w8 src\tests\test_canonical_writer.py src\tests\test_canonical_queries.py src\tests\test_canonical_stage5_adapter.py src\tests\test_canonical_stage6_adapter.py src\tests\test_canonical_share_history.py src\tests\test_stage5_forecast.py src\tests\test_stage2_kpis.py src\tests\test_excel_canonical_ingestion_integration.py src\tests\test_excel_adapter.py src\tests\test_excel_template_matching.py src\tests\test_excel_source_reader.py src\tests\test_migration_12_constraints.py src\tests\test_historical_v9_recovery_lineage.py src\tests\test_schema_integrity_parity.py src\tests\test_excel_template_catalog.py src\tests\test_canonical_ingestion_admission.py src\tests\test_market_fx_atomic_ingestion.py src\tests\test_ingestion_fx.py src\tests\test_ingestion_ohlc.py src\tests\test_share_history_ui.py
```

This single consolidated command covers canonical Writer/PIT/Stage5/Stage6/share, Excel adapter and template integration, migration lineage/integrity, and Market/FX/Share regressions. It is fixture regression only: it cannot approve production mappings/templates, prove a real workbook or establish any installed DB's migration lineage. Separate owner-run read-only inventory and owner decisions remain mandatory. The agent did not run this command.

## Evidence and changed files
- **Evidence:** Master Packet §§9.83–9.96; DB_TEST_003 gap plan and DB_DES_011 BANK Stage5 draft; DB_DES_006; DB_IMPL_001 canonical Writer report; DB_EXIT_001; W0–W7 reports and current source/owner-run evidence.
- **Changed files:** W8 report; DB_TEST_003_CANONICAL_FORECAST_GAP_CLOSURE_PLAN.md; DB_DES_006_CODAL_CANONICAL_INGESTION_PIPELINE.md; DB_EXIT_001_FINAL_ASSESSMENT.md; Master Packet Task026/Task019/Task020 descriptions; TASK_CHECKLIST_REGISTER; Work Log.
- **Verification boundary:** Static source/document reconciliation only. No tests, migrations, SQLite/PRAGMA or operational/staging/recovery database actions were run.

## Reconciliation history
| Date | Change | Evidence | Wave % after update |
|---|---|---|---|
| 2026-12-13 | Initial report skeleton created; progress intentionally left NOT BASELINED. | Current Master Packet inventory; Wave plan remains provisional pending W0. | NOT BASELINED |
| 2026-12-13 | Completed W8 Discovery and current-source crosswalk for Tasks 026/019/020. Reconciled canonical Excel writer and opt-in Stage5/6 bridges, corrected stale report statements, recorded 420/366 owner test evidence as fixture-only, reassessed all ten exit criteria as PARTIAL, and consolidated W5/W6/migration/caller/legacy owner gates. Documentation/source crosswalk Delivery was completed; production semantic/template approvals and installed-target evidence remain absent. | Current source and tests; DB_TEST_003, DB_DES_006, DB_IMPL_002, DB_EXIT_001; W4/W5/W6/W7 reports; Master Packet. | NOT BASELINED — compatible authoritative AC denominator unavailable |
| 2026-12-13 | Completed W8 current-source reconciliation: G1 code/test and G6 closed; G2 semantic BANK Stage5 mapping remains open behind fail-closed guard; tracked gap subscore updated to 7/8 code/test only. Canonical Excel writer is present but CODAL-specific caller integration remains unproven. All ten global exit criteria remain PARTIAL. | Master Packet §§9.89–9.96; DB_TEST_003/DB_DES_006/DB_EXIT_001 addenda. | NOT BASELINED — no formal numbered Task AC denominator |
| 2026-12-13 | Registered Task 036 / DB-IMPL-001 as the previously unnumbered canonical database and Excel Writer implementation already recorded in Master Packet §§9.45–9.49. Added it to W8 because the canonical Writer, downstream bridge and final exit are one shared acceptance domain. Preserved PARTIAL status and existing dashboard counts. | Master Packet §§9.45–9.49; DB_IMPL_001 report; W0 reconciliation; TASK_CHECKLIST_REGISTER. | NOT BASELINED — no numbered Task AC denominator |


## Absorbed source reports — canonical persistence and exit (historical evidence)

The following full reports are consolidated verbatim. They retain the original dated assessments and their limitations. Current Task/Wave status and later migration/lineage corrections are governed by the Master Packet and the current sections above; in particular, DB-EXIT-001's 2026-12-13 reassessment is not a current 2026-12-21 exit reassessment.


---

### Absorbed: DB_AUD_011_LEGACY_RAW_FACT_PROVENANCE_DECISION.md

> **HISTORICAL / SUPERSEDED — 2026-11-21:** PDF-path observations and plans in this document describe the retired implementation and do not define current support or acceptance. File inputs are Excel/CSV only. See database/reports/DB_CODAL_RETIRE_001_EXCEL_CSV_ONLY_RETIREMENT.md.

# DB-AUD-011 — Legacy RawFinancialFact Provenance Assessment

**Date:** 2026-11-18  
**Status:** AUDIT COMPLETE; MIGRATION / DELETION NOT AUTHORIZED  
**Scope:** Read-only review of the local SQLite provenance audit output and current GitHub ORM/application references.

## 1. Evidence reviewed

The owner ran `src/scripts/audit_legacy_raw_fact_provenance.py` against the local database `tehran_stock.db`. The report was returned in `reply.md`.

- `raw_financial_facts` contains 505 rows.
- All five audited provenance columns exist and contain non-NULL values in at least some rows.
- Three tables have foreign keys referencing `raw_financial_facts.raw_fact_id`.
- Current application source references were searched under `src`, excluding `src/scripts`.

This report records findings and architectural disposition only. It does not claim that the local database and current GitHub source are from the same revision; Migration 9 reconciliation remains unresolved.

## 2. Field-level findings

| Field | Non-NULL rows | Distinct non-NULL values | Current source-code references outside scripts | Finding |
|---|---:|---:|---|---|
| `source_sheet` | 505 | 1 | None found | Legacy worksheet provenance; current value is always `Recovered_Sheet1`. |
| `source_column_header` | 505 | 23 | None found | Legacy captured header/context text. Values combine temporal, measure, unit, and audit qualifiers in one string. |
| `source_section` | 245 | 9 | Yes | Still referenced by ingestion service, CODAL adapter, PDF extraction path, and tests. |
| `source_row` | 505 | 336 | Yes | Still referenced by service, adapter/parser, PDF extraction path, and tests. |
| `source_column` | 505 | 15 | Yes | Still referenced by service, adapter/parser, PDF extraction path, and tests. |

The ORM model in the current GitHub source defines `source_section`, `source_row`, and `source_column`, but does not define `source_sheet` or `source_column_header`. The latter two therefore remain a schema/model discrepancy requiring Migration 9 lineage reconciliation.

## 3. Referential dependencies

The local database reports these foreign-key references to `raw_financial_facts.raw_fact_id`:

- `mapping_decisions.raw_fact_id`
- `normalized_financial_fact_inputs.raw_fact_id`
- `normalized_financial_facts.raw_fact_id`

All are configured with `NO ACTION` on delete. These references make raw-fact deletion a data-integrity operation, not a harmless cleanup. This audit did not count linked/unlinked rows or inspect the semantic validity of the downstream records; no deletion or rewrite is authorized.

## 4. Architectural disposition for the new Excel ingestion design

The future Excel pipeline should not treat the legacy provenance columns as its canonical layout model.

| Legacy field | Target-design treatment | Reason |
|---|---|---|
| `source_sheet` | Represent worksheet identity through the versioned Template's worksheet record and matching rule. Retain the legacy column/data for historical compatibility until a separately approved migration. | A single sheet name is not a stable canonical identity; worksheet matching belongs to the Template version. |
| `source_column_header` | Do not use as a canonical fact key or as a replacement for structured Header definitions. Represent header ranges/levels, column slots, temporal axes, units/basis, and semantic mappings explicitly. Retain historical values unchanged. | The observed strings conflate multiple independent dimensions and are not normalized identifiers. |
| `source_section` | Treat as legacy source context for the existing ingestion/PDF path. Do not extend it as the Excel table/sub-table identity. New Excel ingestion should use stable Template table/sub-table IDs. | The field is actively referenced in current code, but its free-text section names are not stable structural IDs. |
| `source_row`, `source_column` | Keep for legacy records and compatibility. For new Excel ingestion, use exact worksheet + cell/range coordinates associated with the approved Template extraction definition and provenance contract; do not assume legacy row/column semantics are interchangeable with Excel A1 coordinates. | Existing values are heterogeneous source locators and the current code normalizes them in legacy adapters. |

### Important boundary

The Template's worksheet, layout node, header/range, column-slot, and extraction-span records describe the approved source layout. They do not automatically provide complete per-fact lineage for every persisted financial input. Before implementation, the design must specify how a selected canonical fact points back to its exact source cell(s), including cases where one fact is composed from multiple cells. Do not solve this by storing an opaque concatenated header string or by overloading `source_section`.

The existing `raw_financial_facts` table is a legacy persistence structure and has downstream references. The new architecture's policy against retaining raw financial-row archives must be implemented as a deliberate pipeline/schema transition, not by deleting this table or its columns during Template creation.

## 5. Decisions and prohibitions

1. Preserve all 505 existing raw facts and all five provenance columns unchanged for now.
2. Do not drop `source_sheet`, `source_column_header`, `source_section`, `source_row`, or `source_column` in the next migration.
3. Do not add the two missing ORM attributes merely to mirror the local database until Migration 9's exact DDL, code revision, and source lineage are reconciled.
4. Do not use free-text `source_column_header` as a metric, period, unit, or canonical column identifier.
5. Do not use `source_section` as the future Template table/sub-table ID.
6. Keep the legacy ingestion/PDF references isolated from the new Excel-only path; any removal of PDF-specific code must be a separate scoped change with its own dependency/test review.
7. Before any legacy-table retirement, inspect row-level linkage and determine whether mapping/normalized records can be retained with sufficient provenance after transition.

## 6. Next required audit

The next step is a focused **row-linkage and lineage-impact audit** of the 505 legacy raw facts:

- count how many raw facts are referenced by each of the three downstream tables;
- count raw facts with zero, one, or multiple downstream references;
- identify duplicate or orphaned reference patterns without changing data;
- determine whether normalized records can survive independently of raw facts and what provenance they would lose;
- inspect the current Excel ingestion/persistence call path to establish whether it still writes `RawFinancialFact` or has a separate canonical persistence path.

This is required before deciding whether the legacy raw-fact table is retained indefinitely, frozen as historical compatibility data, or retired through a controlled migration.

## 7. Completion status

- Provenance population and code-reference audit: **COMPLETE**.
- Field-level target-design disposition: **RECORDED, subject to implementation design**.
- Migration 9 source/revision reconciliation: **OPEN**.
- Downstream row-linkage audit: **NEXT**.
- ORM changes, migrations, data updates, and tests: **NONE**.

## 8. Confirmed current persistence path

The current GitHub source was inspected after the local audit:

- `src/ingestion/service.py` imports `RawFinancialFact`.
- `ingest_codal_report(...)` creates one `RawFinancialFact` object for each `RawLineInput` and calls `session.add_all(facts)`.
- The created records include `source_section`, `source_row`, and `source_column`.
- `src/ingestion/codal/adapter.py` is explicitly a PDF extraction boundary and produces `RawLineInput` values from PDF extraction.
- The current migration runner imports `RawFinancialFact` and has migrations only through version 8.

Therefore, the currently inspected CODAL persistence route writes to `raw_financial_facts`; it is the legacy PDF-oriented route, not evidence that the new Excel pipeline has been implemented. A separate production Excel-to-canonical persistence path was not established by this inspection.

## 9. Row-linkage audit script

A second read-only script was added:

`src/scripts/audit_legacy_raw_fact_links.py`

It counts downstream rows and distinct raw facts referenced by `mapping_decisions`, `normalized_financial_fact_inputs`, and `normalized_financial_facts`; computes per-raw-fact and combined linkage distributions; and checks dangling non-NULL references. It does not change the database and writes its report to `reply.md`.

Run from repository root:

`python src/scripts/audit_legacy_raw_fact_links.py`

The resulting counts are required before any legacy-table retirement decision. Zero references do not by themselves authorize deletion.


## 10. Row-linkage audit result and disposition

The owner ran `src/scripts/audit_legacy_raw_fact_links.py` against the local database and supplied the resulting `reply.md`.

| Referencing table | Total rows | Non-NULL raw_fact_id | Distinct raw facts referenced |
|---|---:|---:|---:|
| `mapping_decisions` | 0 | 0 | 0 |
| `normalized_financial_fact_inputs` | 0 | 0 | 0 |
| `normalized_financial_facts` | 0 | 0 | 0 |

All 505 raw facts have zero references in each table and zero combined references. No dangling non-NULL references were found. No rows were changed.

### Interpretation

- The three FK-bearing downstream tables exist in the inspected local database, but are empty.
- There are no current normalized facts or mapping decisions in these tables whose lineage would be lost by removing the 505 raw facts.
- This is a statement about the current database snapshot only. It does not prove that other databases, environments, exports, backups, or uninspected consumers have no dependency.
- The result does not authorize deletion: the current source still contains a PDF-oriented CODAL path that writes new `RawFinancialFact` rows.
- The Excel package currently exposes source observation DTOs and a reader; the inspected package does not establish a production Excel-to-canonical persistence route.

### Updated disposition

1. Keep all 505 legacy rows and all five provenance columns unchanged for now.
2. Do not add, alter, or drop ORM fields or migrations as part of this audit.
3. Treat the current three downstream tables as empty legacy schema in this local database; do not build new Excel ingestion on top of their raw-fact FK design without an explicit architecture decision.
4. Before retiring `raw_financial_facts`, separately decide and implement the already-planned retirement of the PDF extraction/ingestion path, including public facades, pipeline entry points, callers, tests, and migration-runner imports. A write-capable legacy path must not remain after its target table is retired.
5. Before any destructive migration, re-run the linkage audit against the exact database being migrated and verify all relevant environments/backups and any external consumers.
6. Preserve report/version metadata only if its role in the new Excel model is explicitly defined; zero downstream raw-fact links do not establish that Report/ReportVersion are unused.

### Completion status

- Current local row-linkage counts: **COMPLETE**.
- Current PDF-oriented write path confirmed in source: **PRESENT**.
- Production Excel-to-canonical persistence path: **NOT ESTABLISHED**.
- Legacy raw-fact retirement: **NOT AUTHORIZED**.
- Migration 9 source/revision reconciliation: **OPEN**.
- ORM changes, migrations, data updates, and tests: **NONE**.



---

### Absorbed: DB_AUD_013_EXCEL_CANONICAL_PERSISTENCE_READINESS.md

> **Historical reference/status as of 2026-11-21:** Any PDF extraction implementation, test command, corpus, or pre-retirement status described here is superseded. Excel/CSV are the supported file inputs, and CODAL PDF extraction is retired. See database/reports/DB_CODAL_RETIRE_001_EXCEL_CSV_ONLY_RETIREMENT.md.

# DB-AUD-013 — ممیزی آمادگی Persistence برای CODAL Excel

**تاریخ:** 2026-11-18  
**وضعیت:** COMPLETE — بررسی قرارداد منطقی هدف در برابر ORM فعلی  
**نوع تغییر:** Audit/design-readiness؛ بدون تغییر کد، ORM، Migration، داده یا تست.

## 1. هدف و مبنا

این ممیزی Phase 0 از DB-PLAN-013 را آغاز می‌کند: مشخص‌کردن اینکه آیا می‌توان مسیر Excel را با مدل‌های persistence فعلی پیاده کرد و Report/ReportVersion فعلی تا چه حد قابل استفاده مجدد است.

مبنای تصمیم:
- معماری اصلی 12_Database_Architecture_V1.1.md، نسخه فعلی محتوایی V1.3 و بخش‌های DB-DES-001 و DB-DES-006؛
- قرارداد DTO/Reader اکسل و Company Table Layout Template؛
- ORM فعلی در src/models/normalized.py، normalized_provenance.py، period.py و report.py؛
- نتایج DB-AUD-009 تا DB-AUD-012.

فایل XLSX در این ممیزی باز نشده است. این بررسی فقط معماری و source code مخزن را مقایسه می‌کند.

## 2. قرارداد منطقی هدف

طبق DB-DES-001، FinancialFact هدف یک ورودی مالی canonical است، نه یک ردیف خام workbook. هر رکورد باید به این مفاهیم قابل انتساب باشد:

- ReportVersion دقیق منتشرکننده؛
- FinancialPeriod واقعی همان مقدار؛
- FinancialMetric پایدار؛
- نسخه دقیق extraction/interpretation standard؛
- مقدار منبع با unit/currency/measurement basis؛
- ابعاد value-defining مصوب، در صورت وجود؛
- state/origin برای تمایز مقدار گزارش‌شده، NULL/blank و ZERO_FALLBACK مجاز؛
- IngestionRun اختیاری برای audit عملیاتی.

فایل workbook و raw rows نباید به‌صورت دائمی آرشیو شوند. exact cell locator الزام عمومی برای persistence نیست. ReportVersion باید source artifact reference و content fingerprint داشته باشد.

DB-DES-006 نیز مسیر هدف را به‌صورت Excel observations موقت → structural mapping → semantic mapping → temporal/value interpretation → whole-report validation → canonical persistence در یک transaction تعریف می‌کند. این قرارداد هدف، به معنی انطباق ORM یا pipeline فعلی نیست.

## 3. مقایسه با مدل‌های موجود

### 3.1 Report

مدل فعلی src/models/report.py::Report شامل:
- company_id
- report_type به‌صورت VARCHAR آزاد، نه FK به ReportType catalog
- codal_tracking_id
- title
- financial_period_id به‌عنوان primary report period
- source_url
- original_report_id و is_correction

**قابل استفاده مجدد:** هویت منطقی report، company link، title، source URL و tracking identity می‌توانند بخشی از زیرساخت report باشند.

**شکاف‌ها:**
- report_type هنوز catalog/FK مصوب دو نوع MONTHLY_ACTIVITY و PERIODIC_FINANCIAL نیست.
- financial_period_id در مدل فعلی روی Report اجباری است، در حالی که قرارداد هدف می‌گوید یک ReportVersion می‌تواند چند FinancialPeriod داشته باشد و هر fact دوره واقعی خودش را تعیین کند؛ report-level period نباید دوره همه facts را تحمیل کند.
- source URL به‌تنهایی source artifact fingerprint/revision identity را پوشش نمی‌دهد.

**نتیجه:** Report قابل reuse کامل بدون تطبیق نیست؛ report type و primary-period semantics باید در طراحی فیزیکی اصلاح/محدود شوند.

### 3.2 ReportVersion

مدل فعلی شامل:
- report_id
- version_number
- publication_datetime
- is_current_version
- is_restated
- supersedes_version_id
- created_at

**قابل استفاده مجدد:** publication time، version sequencing، restatement، current/supersedes و uniqueness فعلی، پایه مناسبی برای ReportVersion هستند.

**شکاف‌ها:**
- source artifact reference و SHA-256/fingerprint در ReportVersion فعلی وجود ندارد.
- template_version_id یا extraction-standard version binding وجود ندارد.
- source revision identity و replay/canonical payload identity هنوز در مدل کامل نیست.
- گزارش DB-AUD-009 پیشنهاد کرده بود template_version_id nullable برای provenance تاریخی در ReportVersion قرار گیرد؛ این هنوز proposal است و نباید بدون design review به migration تبدیل شود.

**نتیجه:** ReportVersion بهترین بخش قابل reuse است، اما برای source fingerprint و standard/template version باید طراحی و توسعه یابد. یک ReportVersion باید پیش از درج هر FinancialFact به نسخه استاندارد دقیق bind شود.

### 3.3 FinancialPeriod

مدل فعلی src/models/period.py از Gregorian SQL Date برای start_date/end_date استفاده می‌کند و period_typeهای MONTH، QUARTER، SEMI_ANNUAL، NINE_MONTH، ANNUAL و TTM دارد.

قرارداد معماری هدف:
- تاریخ‌های واقعی Jalali به‌عنوان authoritative components؛
- INSTANT در برابر DURATION؛
- months_length و fiscal_year/fiscal_quarter؛
- YTD فقط برای DURATION flow؛
- TTM و standalone مشتق‌شده runtime-only.

**شکاف:** مدل فعلی فیلدهای Jalali component و temporal shape/INSTANT را به‌صورت کامل پیاده نکرده و TTM را در catalog فعلی می‌پذیرد، در حالی که قرارداد هدف TTM را runtime-only می‌داند.

**نتیجه:** FinancialPeriod فعلی بدون اصلاح با قرارداد هدف Excel سازگار نیست. هیچ تاریخ Gregorian نباید به‌صورت حدسی از Jalali ساخته شود.

### 3.4 FinancialMetric

مدل فعلی دارای metric_code/name/category، industry_id، statement_type، value_type، flow_or_stock و sign_convention است.

**قابل استفاده مجدد:** هویت metric و بخشی از semantic constraints می‌توانند پایه catalog باشند.

**شکاف‌ها:** مدل فعلی value kind، unit/currency/basis expectation و تمام ابعاد مصوب را به‌صورت کافی/نسخه‌دار پوشش نمی‌دهد. نگاشت Source Header و Company Table Template نباید مستقیماً داخل FinancialMetric ادغام شوند.

**نتیجه:** catalog موجود قابل توسعه است، اما هنوز کل semantic contract را پیاده نمی‌کند.

### 3.5 NormalizedFinancialFact در برابر FinancialFact هدف

مدل فعلی NormalizedFinancialFact شامل:
- company_id، period_id، metric_id
- raw_fact_id و mapping_decision_id اختیاری
- value_irr از نوع Numeric(30,4)
- source_report_version_id
- normalization_rule_id
- quality_status
- unique(company_id, period_id, metric_id, source_report_version_id)

شکاف‌های اساسی:
1. مقدار ذخیره‌شده Numeric(30,4) است، در حالی که قرارداد هدف SQLite INTEGER با Decimal + ROUND_HALF_UP را مقرر کرده است.
2. کلید یکتا approved dimensions را شامل نمی‌شود؛ دو fact با یک metric/period ولی dimension متفاوت ممکن است به اشتباه با هم برخورد کنند.
3. نسخه دقیق extraction standard در fact یا رابطه اجباری قابل اثبات وجود ندارد.
4. source unit/currency/measurement basis و value state/origin به‌صورت کافی در خود مدل یا رابطه مشخص تعریف نشده‌اند.
5. raw_fact_id و mapping_decision_id به معماری قدیمی raw-row/mapping وابستگی ایجاد می‌کنند.
6. company_id تکراری باید با ReportVersion consistency کنترل شود؛ constraint فعلی این تطابق را به‌تنهایی اثبات نمی‌کند.
7. مدل فعلی value_irr فرض مقدار پولی Rial را دارد و برای quantity، rate، ratio یا سایر value kinds کافی نیست.

**نتیجه:** NormalizedFinancialFact می‌تواند موضوع بازطراحی به‌عنوان canonical fact table باشد، اما مدل فعلی را نمی‌توان بدون تغییر به‌عنوان مقصد آماده Excel انتخاب کرد. ساخت جدول دوم موازی نیز نباید بدون تصمیم فیزیکی و migration plan انجام شود.

### 3.6 Provenance bridge

NormalizedFinancialFactInput فعلی برای هر ورودی به raw_fact_id و mapping_decision_id غیرNULL نیاز دارد.

این الزام با هدف حذف دائمی raw rows و نگهداری حداقل provenance سازگار نیست. برای یک fact که از چند سلول/منبع مشاهده موقت ساخته می‌شود، provenance باید بتواند بدون ذخیره RawFinancialFact بیان شود؛ شکل دقیق آن هنوز طراحی نشده است.

**نتیجه:** این bridge در شکل فعلی نباید مقصد provenance مسیر Excel فرض شود. نیاز به بازطراحی جداگانه دارد؛ exact cell locator همچنان الزام عمومی ذخیره نیست.

### 3.7 Company Table Layout Template

پیشنهاد DB-DES-008 ساختار فیزیکی template، worksheet، layout node، range، header binding، column slot و extraction span را تعریف می‌کند؛ اما صراحتاً schema canonical FinancialFact و semantic mapping را خارج از دامنه می‌گذارد.

بنابراین template فقط مشخص می‌کند کدام محدوده/سلول‌ها از workbook مشاهده و استخراج شوند؛ به‌تنهایی مشخص نمی‌کند کدام metric، period، dimension، unit یا value state باید persist شود.

**نتیجه:** پیش از persistence باید template structural output به semantic/temporal/value interpretation استاندارد و نسخه‌دار متصل شود.

## 4. جمع‌بندی آمادگی

| موجودیت/لایه | وضعیت برای Excel target | اقدام لازم |
|---|---|---|
| Report | PARTIAL | ReportType catalog و semantics دوره اصلی |
| ReportVersion | PARTIAL / بهترین reuse | source artifact fingerprint و binding به standard/template version |
| FinancialPeriod | NOT READY | Jalali components و INSTANT/DURATION و قواعد fiscal |
| FinancialMetric | PARTIAL | تکمیل value kind/unit/basis و mapping boundary |
| NormalizedFinancialFact | NOT READY | INTEGER، dimensions، source value semantics، standard version و حذف وابستگی الزامی به RawFact |
| NormalizedFinancialFactInput | NOT READY | provenance بدون RawFinancialFact و MappingDecision اجباری |
| Company Table Layout Template | PROPOSED | approval، matcher و integration با semantic mapping |
| Excel Reader/DTO | IMPLEMENTED PARTIAL | observation reader موجود؛ persistence end-to-end احراز نشده |
| IngestionRun | PARTIAL | lifecycle اتمیک و metadata نسخه‌های adapter/standard بررسی شود |

## 5. تصمیم پیشنهادی

1. Report و ReportVersion را به‌عنوان پایه قابل reuse نگه داریم، نه اینکه از صفر مدل جایگزین بسازیم.
2. قبل از هر code/migration، مدل فیزیکی canonical FinancialFact را در یک DB-DES مستقل طراحی کنیم؛ انتخاب قطعی میان بازطراحی NormalizedFinancialFact و ساخت مدل جایگزین باید در همان design با مقایسه هزینه migration/compatibility انجام شود.
3. ReportVersion باید source artifact fingerprint و exact extraction/template standard version را حفظ کند.
4. FinancialPeriod فعلی باید با Jalali/INSTANT/DURATION contract تطبیق یابد.
5. provenance جدید نباید برای هر fact به RawFinancialFact یا cell archive وابسته باشد.
6. DB-DES-008 template ساختاری و semantic mapping نسخه‌دار باید جدا ولی با کلیدهای روشن به canonical fact متصل شوند.
7. هیچ داده، مدل، جدول، FK یا migration legacy در این مرحله حذف یا تغییر نکند.
8. تا زمانی که canonical target و end-to-end persistence طراحی و آزموده نشده، PDF production path قطع نشود.

## 6. موانع مستقل قبل از migration

- مغایرت Migration 9 دیتابیس محلی با runner مخزن همچنان باید حل شود.
- وضعیت واقعی schema و data تمام محیط‌های هدف باید پیش از migration معلوم باشد.
- DB-AUD-011/012 فقط وضعیت local snapshot و source مخزن را پوشش می‌دهند؛ نبود consumer بیرونی یا backup dependency اثبات نشده است.
- اجرای تست‌ها بر عهده مالک است؛ در این ممیزی هیچ تستی اجرا نشده است.

## 7. گام بعدی

تهیه DB-DES برای canonical FinancialFact physical model + provenance contract با پوشش:
- کلید یکتا شامل dimension identity؛
- ReportVersion/FinancialPeriod/Metric/standard-version links؛
- value kind و source unit/currency/basis/state؛
- provenance حداقلی بدون raw rows؛
- INTEGER storage و Decimal rounding؛
- atomic ingestion/idempotency/conflict;
- migration compatibility با مدل‌های موجود، بدون اجرای migration.

**وضعیت:** ممیزی آمادگی COMPLETE؛ مسیر Excel persistence هنوز NOT ESTABLISHED؛ هیچ کد، ORM، Migration، داده یا تست تغییر نکرده است.


## 8. Current-source revalidation addendum — 2026-12-13

This addendum supersedes the earlier statement in this report that no Excel-to-canonical writer existed. The report's original findings remain a historical assessment of the earlier source revision; the following current source was inspected for W2 Discovery.

### Current implemented path

- `src/ingestion/excel/reader.py` reads XLSX into literal-value observations and DTOs; it does not infer financial semantics or persist.
- `src/ingestion/excel/adapter.py::adapt_excel_source` performs template resolution/matching, candidate construction, period assignment and optional admission.
- `src/ingestion/canonical_writer.py::ingest_excel_source` now orchestrates the complete in-process path: durable `IngestionRun(STARTED)`, template repository, approval gate, Excel adapter/admission, then transactional persistence through `write_canonical_plan`.
- `write_canonical_plan` / `_write_in_transaction` persist canonical Report/ReportVersion, per-fact CanonicalFinancialPeriod, dimensions, INTEGER CanonicalFinancialFact, provenance, and completion/failure audit within the defined transaction boundaries.
- The synthetic integration test `src/tests/test_canonical_writer.py::test_synthetic_xlsx_runs_reader_match_admission_writer_and_readback` exercises reader → matcher → admission → writer → readback. The separate `test_excel_canonical_ingestion_integration.py` deliberately stops at `CANONICAL_PLAN_READY`; it is adapter-boundary coverage, not the only integration evidence.

### Remaining readiness boundary

- The desktop shell `src/ui/application.py` currently registers Company, fiscal-calendar and Share-history screens; no ingestion screen or UI caller of `ingest_excel_source` was found in the inspected shell.
- The presence of a callable orchestration function and synthetic integration test proves an implemented in-process path, but does not by itself prove deployment wiring, production caller reachability, operational catalog completeness, or acceptance against a real owner-approved workbook/revision.
- The legacy CODAL facade remains format-neutral parsed-row persistence to `RawFinancialFact`; it is distinct from the Excel canonical path and is not evidence that the new writer writes legacy NormalizedFinancialFact tables.
- `DB_AUD_014_NORMALIZED_DERIVED_FACT_CONSUMER_AUDIT.md` discusses legacy Normalized/Derived consumers and must not be interpreted as a statement that the separate `CanonicalFinancialFact` writer is absent.
- The earlier DB-AUD-006/DB-AUD-013 statements that there was no Excel canonical writer are superseded by the current source above. PDF remains retired; no PDF path is restored.

### Status and safety

Task 027 / DB-AUD-006 remains **PARTIAL**. Remaining evidence includes complete repository/dynamic caller inventory, owner-supplied installed schema/catalog/data state, representative approved Excel/CSV source and revision identity, and Task-specific owner-run acceptance. This addendum does not authorize schema changes, legacy-table removal, backfill, migration, or operational database access.

Static source/document review only. No tests, migrations, SQLite/PRAGMA or database operations were run for this addendum; no production code, ORM, schema, migration or data was changed.



---

### Absorbed: DB_AUD_014_NORMALIZED_DERIVED_FACT_CONSUMER_AUDIT.md

> **HISTORICAL / SUPERSEDED — 2026-11-21:** PDF-path observations and plans in this document describe the retired implementation and do not define current support or acceptance. File inputs are Excel/CSV only. See database/reports/DB_CODAL_RETIRE_001_EXCEL_CSV_ONLY_RETIREMENT.md.

# DB-AUD-014 — Normalized and Derived Financial Fact Consumer Audit

**Status:** SOURCE-CODE INVENTORY COMPLETE; LOCAL DATABASE LINKAGE REVIEW PARTIAL  
**Date:** 2026-11-18  
**Repository/ref reviewed:** `lovelyroz/analyzer` / `master`  
**Scope:** Read/write consumers of `NormalizedFinancialFact`, `NormalizedFinancialFactInput`, `DerivedFinancialFact`, and `DerivedFinancialFactInput`; compatibility implications for DB-DES-009  
**Method:** Read-only GitHub source-tree inventory and targeted inspection of all Python source, scripts, and tests in the current repository tree. No local SQLite database was opened.

## 1. Executive findings

1. **One production runtime reader of `NormalizedFinancialFact` was identified:** Stage 5 forecast query code in `src/forecast/queries.py`.
2. **No production writer of `NormalizedFinancialFact` was identified.** The current CODAL persistence function writes `RawFinancialFact`; the Excel Reader has no canonical persistence path.
3. **No production runtime reader or writer of `NormalizedFinancialFactInput` was identified.** It is a legacy provenance/schema model used by metadata registration, migrations and tests.
4. **No production runtime reader or writer of `DerivedFinancialFact` / `DerivedFinancialFactInput` was identified.** Their current repository role is persisted legacy schema/metadata and test coverage, not an active calculation path.
5. **Stage 5 is the critical consumer to migrate** from `normalized_financial_facts` to the proposed `financial_facts`.
6. The local DB-AUD-011 linkage audit found zero rows in `mapping_decisions`, `normalized_financial_fact_inputs`, and `normalized_financial_facts`; however, it did **not** establish row counts or linkage in `derived_financial_facts` and `derived_financial_fact_inputs`. The latter contains an FK to `normalized_financial_facts`. This remains a database-level migration gate.

## 2. Production source inventory

### 2.1 NormalizedFinancialFact — direct production consumer

**File:** `src/forecast/queries.py`

The Stage 5 read path:
- imports `FinancialMetric` and `NormalizedFinancialFact`;
- selects `NormalizedFinancialFact.value_irr` and `source_report_version_id`;
- joins to `FinancialMetric`, `ReportVersion`, and `FinancialPeriod`;
- filters by company, requested metric codes, and publication datetime <= forecast cutoff;
- groups/selects PIT-eligible facts and carries report-version/publication provenance into `ForecastInputRef`;
- skips NULL values and converts persisted numeric values to Python float for the existing forecast engine;
- declares `FACT_SOURCE = "normalized_financial_facts"`.

**Service caller:** `src/forecast/service.py::generate_forecast` invokes `load_financial_facts` and `load_financial_fact_periods`. It derives margins, opening equity, prior revenue, and dispersion context in memory, then returns a runtime `CompanyForecastResult`. It does not write derived financial facts.

**Migration impact:** this is the only identified production query that must be adapted to the new canonical table. It must preserve:
- PIT cutoff on ReportVersion publication datetime;
- correct selection across periods and report versions;
- exact ReportVersion provenance;
- metric-code filtering;
- NULL != zero semantics;
- all approved dimension filters/selection when the new fact identity is dimension-aware.

The current query does not select dimensions because the old table has no dimension-set identity. Stage 5's required dimension selection policy must be designed explicitly before replacing this query; it must not silently collapse multiple dimensioned facts into one metric value.

### 2.2 NormalizedFinancialFact — production writes

No production writer to `NormalizedFinancialFact` was found in the inspected `src/` production modules.

The current CODAL path in `src/ingestion/service.py::ingest_codal_report`:
- creates `Report` and `ReportVersion`;
- creates one `RawFinancialFact` for each `RawLineInput`;
- does not create `NormalizedFinancialFact`.

The Excel Reader currently provides DTO/observation reading only; no Excel-to-canonical writer was found. This is consistent with DB-AUD-013.

Therefore the current Stage 5 consumer depends on normalized rows that the inspected current production ingestion path does not create. The source audit does not identify the out-of-repository/manual process, if any, that may populate those rows.

### 2.3 NormalizedFinancialFactInput

**Model:** `src/models/normalized_provenance.py`

- Table `normalized_financial_fact_inputs`.
- Each row links one normalized fact to a raw fact and a mapping decision.
- Both `raw_fact_id` and `mapping_decision_id` are NOT NULL.
- The model has no identified production service reader or writer.
- The model is imported for SQLAlchemy metadata registration and created by Migration 3.
- `src/tests/test_stage1_database_architecture.py` explicitly tests one normalized fact composed from two raw inputs and verifies two provenance rows.
- `src/tests/test_stage1_database_integrity.py` checks that the table exists after migrations.

**Migration impact:** this model is not a suitable provenance bridge for the new Excel pipeline because it requires persistent RawFinancialFact and MappingDecision rows. Do not reuse it for the new writer. Keep it intact for legacy compatibility until a separately authorized retirement.

### 2.4 DerivedFinancialFact and DerivedFinancialFactInput

**Models:** `src/models/normalized.py`

- `derived_financial_facts` stores a persisted value, formula code/version, ReportVersion, quality status, cutoff and calculation timestamp.
- `derived_financial_fact_inputs` links a derived fact to either a normalized fact or another derived fact.
- `DerivedFinancialFactInput.normalized_fact_id` is an FK to `normalized_financial_facts.fact_id`; `derived_input_fact_id` is an FK to `derived_financial_facts.derived_fact_id`.
- No production calculation service, query, repository, or writer using these models was found in the inspected source.
- Both models are imported by `src/migrations/runner.py` and `src/scripts/init_db.py` for metadata registration; Migration 2 creates the tables.
- Stage 1 schema tests import these classes and assert table/migration presence, but the inspected tests do not establish an active production calculation path.

**Architecture conflict:** the owner-approved storage policy keeps analysis/calculation outputs runtime-only. These legacy derived tables represent persisted calculated outputs and should not be used by the new Excel canonical ingestion or new analytics pipeline. Their removal is not authorized by this audit; current rows and the FK from DerivedFinancialFactInput to NormalizedFinancialFact have not yet been audited in the local database.

## 3. Test and schema consumers

| File | Observed dependency | Required treatment |
|---|---|---|
| `src/tests/test_stage1_database_architecture.py` | Creates one NormalizedFinancialFact from two RawFinancialFact inputs; asserts two NormalizedFinancialFactInput rows | Preserve as legacy contract test until legacy schema retirement is authorized; add separate new-canonical provenance tests later |
| `src/tests/test_stage1_rules.py` | Tests NormalizedFinancialFact quality status and ReportVersion link; checks legacy table presence and migration compatibility | Preserve/retarget only in a dedicated legacy retirement task |
| `src/tests/test_stage1_database_integrity.py` | Asserts table presence and Migration 7/8 preservation of a normalized row with a raw fact | Preserve; this is data-preservation coverage, not a PDF extraction test |
| `src/tests/test_stage5_forecast.py` | Seeds normalized facts, exercises real Stage 5 database query/PIT path, records source rows before/after generation | Critical consumer integration suite; migrate fixtures and assertions to `financial_facts` only when the new writer/query contract is implemented; retain legacy preservation coverage separately |
| `src/migrations/runner.py` | Imports Normalized and Derived models for metadata; adds legacy columns and creates provenance/derived tables | Do not remove imports or table creation in this task; a future migration must explicitly preserve existing schema/data and separate new tables |
| `src/scripts/init_db.py` | Imports models before `Base.metadata.create_all` | Removing model imports changes fresh-database bootstrap; defer until an explicit retirement migration |
| `src/scripts/audit_legacy_raw_fact_links.py` | Inspects raw_fact_id linkage in normalized tables | Audit-only; not an application consumer |

No direct references to these four model classes/tables were found in the inspected KPI, scoring, trend, valuation, decision, market, Stage 6 evaluation, Excel Reader, FX, or market-ingestion production modules.

## 4. Current data-flow picture

```text
Legacy CODAL/PDF
    -> ingest_codal_report
    -> RawFinancialFact
    -> (no production NormalizedFinancialFact writer found)

NormalizedFinancialFact
    -> forecast/queries.py
    -> forecast/service.py
    -> runtime CompanyForecastResult
    -> Stage 7 / Stage 9 callers

NormalizedFinancialFactInput
    -> legacy schema/provenance only in inspected production source

DerivedFinancialFact / DerivedFinancialFactInput
    -> legacy schema only in inspected production source
    -> no active persisted derived-calculation caller found

New Excel Reader
    -> observations/DTO
    -> (canonical writer not yet established)
```

## 5. Implications for DB-DES-009

1. The proposed new `financial_facts` table is the appropriate target for the new Excel path; no production writer must be preserved for `normalized_financial_facts`.
2. Stage 5 `forecast/queries.py` is the primary production migration point. Its PIT behavior and source references must be preserved, and dimension-aware query semantics must be added.
3. Do not route new facts through `NormalizedFinancialFactInput`; its mandatory raw/mapping FKs conflict with the new minimal provenance model.
4. Do not build or persist new `DerivedFinancialFact` rows. Runtime calculations in Stage 5 already demonstrate the desired pattern for margins and historical context.
5. The legacy model imports in migration/bootstrap code must remain until the legacy tables can be retired safely.
6. Do not delete or weaken Stage 1/Stage 5 tests simply because the PDF path is being retired. Separate PDF extraction tests from database schema/preservation and Stage 5 query integration tests.
7. Stage 5 currently returns float values. New INTEGER storage can be read as integer, but any conversion to float must be assessed against the new canonical numeric contract and downstream forecast arithmetic; avoid unnecessary float conversion at the persistence/query boundary.
8. Existing Stage 5 source references use the literal `normalized_financial_facts`. When the new reader is introduced, update the runtime provenance label to the new source table/contract in the same change so audit output does not misidentify the source.

## 6. Local database evidence still required

DB-AUD-011 checked raw-fact references from:
- `mapping_decisions.raw_fact_id`
- `normalized_financial_fact_inputs.raw_fact_id`
- `normalized_financial_facts.raw_fact_id`

It did **not** check:
- total rows in `derived_financial_facts`;
- total rows in `derived_financial_fact_inputs`;
- count of `derived_financial_fact_inputs.normalized_fact_id` references;
- count of `derived_financial_fact_inputs.derived_input_fact_id` references;
- orphan/duplicate derived-input relationships;
- whether any normalized fact is referenced by a derived input;
- whether any derived fact is itself used as another derived fact's input.

These counts must be obtained from the exact local/target database before any table or FK retirement. Do not infer zero rows from the existing RawFinancialFact linkage audit.

## 7. Recommended next action

Create and run a separate read-only SQLite audit covering the two Derived tables and all their foreign-key/linkage distributions, plus the complete normalized/derived table counts on the target DB. This closes the remaining data-level gap without changing schema or rows.

After that, the next design task is a Stage 5 query migration contract: map old query behavior to dimension-aware `financial_facts`, define selection when more than one approved dimension set exists, and preserve PIT/report-version provenance. No production code should be changed before this query contract is explicit.

## 8. Scope and outcome

- Production source consumer inventory: COMPLETE for the inspected current repository tree.
- Stage 5 NormalizedFinancialFact reader: PRESENT.
- Production NormalizedFinancialFact writer: NOT FOUND.
- Production NormalizedFinancialFactInput reader/writer: NOT FOUND.
- Production DerivedFinancialFact / DerivedFinancialFactInput reader/writer: NOT FOUND.
- Legacy schema/bootstrap dependencies: PRESENT.
- Local Derived table/linkage evidence: PENDING.
- ORM, migration, runtime code, database rows, and tests: UNCHANGED.
- Tests run: NONE.


## 9. Read-only local database audit prepared

The follow-up script has now been added:

`src/scripts/audit_normalized_derived_fact_links.py`

Owner command from the repository root:

`python src/scripts/audit_normalized_derived_fact_links.py`

It opens `tehran_stock.db` in SQLite read-only mode and writes the results to `reply.md`. It reports counts for the four normalized/derived tables, all relevant references (including `derived_financial_fact_inputs.normalized_fact_id`), per-target linkage distributions, duplicate input-link groups and `PRAGMA foreign_key_check` output. Missing tables or columns are reported explicitly. It does not change schema or rows.

**Execution status:** script created and committed; owner execution and local database evidence are PENDING. No tests were run.



---

### Absorbed: DB_AUD_015_LOCAL_NORMALIZED_DERIVED_FACT_LINKAGE_RESULTS.md

# DB-AUD-015 — Local Normalized / Derived FinancialFact Linkage Results

**Status:** LOCAL DATABASE SNAPSHOT COMPLETE; RETIREMENT NOT AUTHORIZED  
**Date:** 2026-11-18  
**Database inspected:** `D:\\Winprojects\\analyzer\\tehran_stock.db`  
**Method:** Owner-executed `src/scripts/audit_normalized_derived_fact_links.py`; SQLite `mode=ro`; report received through `reply.md`.  
**Scope:** Table population, relevant FK/reference counts, per-target linkage distributions, duplicate input links and `PRAGMA foreign_key_check`.

## 1. Executive result

All four normalized/derived tables exist but are empty in the inspected local database:

| Table | Rows | Columns |
|---|---:|---:|
| `normalized_financial_facts` | 0 | 10 |
| `normalized_financial_fact_inputs` | 0 | 5 |
| `derived_financial_facts` | 0 | 11 |
| `derived_financial_fact_inputs` | 0 | 5 |

Additional facts:
- `raw_financial_facts` contains 505 rows.
- No row in `normalized_financial_facts` references any of those 505 raw facts.
- No row in `normalized_financial_fact_inputs` references any of those 505 raw facts.
- `mapping_decisions` has no linked rows from the two normalized tables in this snapshot.
- `derived_financial_facts` has 0 rows; the per-parent distribution reports 0 derived rows for each of the 2 `report_versions`.
- `derived_financial_fact_inputs` has 0 rows, so there are no observed normalized-fact or derived-fact input links.
- Both input tables have 0 duplicate composite-link groups.
- `PRAGMA foreign_key_check` returned 0 violations.

## 2. Interpretation

### 2.1 New canonical model compatibility

The local DB evidence is consistent with the source-code audit:
- The Stage 5 production query exists, but this database has no normalized facts for it to read.
- There is no local normalized/derived data that would need to be backfilled into the proposed `financial_facts` table.
- There is no local derived-fact input graph to migrate or preserve as populated data.
- The 505 legacy RawFinancialFact rows are currently unreferenced by the normalized fact/provenance tables inspected here.

This does **not** establish that the normalized/derived tables are empty in every deployment, backup, test fixture, or external database. It also does not prove that the 505 RawFinancialFact rows are disposable; their preservation decision remains governed by DB-AUD-011 and DB-PLAN-013.

### 2.2 FK integrity

No dangling references or SQLite FK violations were observed in this snapshot. This is a point-in-time integrity result only; it is not permission to drop tables, columns, models or migrations.

### 2.3 Derived output persistence policy

No populated persisted derived facts were found locally. The new architecture should continue to keep derived/calculated analysis outputs runtime-only. Do not introduce writers to `derived_financial_facts` or `derived_financial_fact_inputs`.

## 3. Consequences for retirement planning

1. No normalized/derived data backfill is required **for this exact local database snapshot**.
2. The old normalized/derived models and tables must nevertheless remain in the repository/schema until all environments, migration history, backups and external consumers are reconciled.
3. Do not remove the Stage 5 query just because the local table is empty. It is a production code path; migrate it only when the new canonical `financial_facts` schema and query contract are implemented.
4. Preserve all 505 `raw_financial_facts` rows and their five provenance columns as already decided in DB-AUD-011.
5. Do not change FKs or drop normalized/derived tables in this task.
6. Migration 9 discrepancy remains open and blocks destructive schema retirement.

## 4. Combined audit state

| Area | Result |
|---|---|
| Source production readers | One direct reader: Stage 5 `src/forecast/queries.py` |
| Production writers | No writer found for Normalized or Derived facts |
| Local normalized facts | 0 |
| Local normalized fact inputs | 0 |
| Local derived facts | 0 |
| Local derived fact inputs | 0 |
| Raw facts | 505; zero normalized/provenance links in this snapshot |
| Duplicate input-link groups | 0 in both input tables |
| SQLite FK check | 0 violations |
| Other environments/backups | Not audited |
| Migration 9 lineage | Still unresolved |
| Destructive retirement | Not authorized |

## 5. Next required design task

Proceed to **DB-DES-010 — Stage 5 canonical FinancialFact query migration contract**. It must map the current `forecast/queries.py` behavior to the proposed `financial_facts` model, explicitly defining:
- ReportVersion publication cutoff and point-in-time selection;
- FinancialPeriod identity, including Jalali period semantics;
- metric selection;
- dimension-set filtering and behavior when multiple dimension sets exist;
- NULL vs reported zero vs ZERO_FALLBACK;
- exact provenance carried into `ForecastInputRef`;
- integer/Decimal handling and where (if anywhere) conversion to floating-point is allowed;
- deterministic duplicate/version tie handling;
- no persisted derived outputs.

Do not change ORM, migration or runtime code until this contract and physical canonical schema are approved.

## 6. Scope and execution evidence

- The audit script was run by the owner against the local database.
- The database was opened in SQLite read-only mode.
- No schema or data rows were changed.
- No tests were run.
- This report is limited to the exact local database file identified above.



---

### Absorbed: DB_EXIT_001_FINAL_ASSESSMENT.md

# DB-EXIT-001 — Final Database Configuration Exit Assessment

> **Current-source limitation — 2026-12-21:** The latest full exit reassessment in this file is dated 2026-12-13. Its migration endpoints (clean v1–v19 / historical-v9 v10–v20), restore-through-v13 statement, and historical-v9 prefix-evidence limitation are superseded by the 2026-12-21 source/evidence reconciliation in `DB_DES_050_CURRENT_RUNNER_PHASE0_RECONCILIATION_2026-12-21.md` and `DB_DES_052_EXISTING_HISTORICAL_V9_DATABASE_CONTINUITY_AND_FORWARD_UPGRADE_HOLD_2026-12-21.md`. Current source endpoints are clean v1–v27 and historical-v9 v1–v28. The historical-v9 v1–v8 source prefix is now verified, but forward upgrade remains on HOLD for separate Preflight, schema-snapshot, data-invariant, runtime-capability and authorization gates. The ten exit criteria and Task 020 remain formally PARTIAL; this file has not yet received a complete 2026-12-21 reassessment. Consult the Master Packet for current Task status and the two dated reports for current lineage/hold evidence.

**Original assessment date:** 2026-11-21  
**Current reassessment:** 2026-12-13  
**Status:** PARTIAL — implementation advanced; owner validation, production approvals, and historical database reconciliation remain.
**Scope:** The ten global exit criteria in Section 6 of `database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md`, updated after DB-IMPL-001 code changes.

## Current executive result — 2026-12-13

The database configuration is **not ready for final exit**. Current source now defines clean migrations v1–v19 and historical-v9 continuation v10–v20; the owner-recorded restore reaches v13 only. The canonical Excel writer and cutoff-first canonical PIT path are implemented, Market/FX Migration10/11 now provide EXCHANGE_CENTER and Jalali unique indexes, and Task 019 G1/G6 have code/test evidence. However, legacy CODAL still writes RawFinancialFact, BANK Stage5 G2 semantic mapping remains open, the shared BANK Template and Metric/Dimension candidates are not approved, Market/FX Feed provenance and Share/CorporateAction intake remain incomplete, and installed-schema/owner verification is pending.

All ten global exit criteria remain PARTIAL. Migration 18 clean / 19 historical drops forecast tables without a populated-row preflight; Migration 17/18 rebuilds company_table_template and requires target-specific preservation evidence. No source-defined lineage is treated as proof of installed database version. The complete current reassessment table is in the 2026-12-13 section at the end of this report.

No tests or migrations were run by the agent. No operational, staging, backup or recovery database was opened or modified.

## Historical executive result — 2026-11-21

An additive Jalali-native canonical schema, migration 9, transactional Excel writer, and canonical PIT read API were implemented in source at the time. The historical findings and table below are retained for audit trail; current source facts are superseded by the 2026-12-13 reassessment.

## Owner clarifications recorded after this assessment — 2026-11-21

The owner has confirmed that the current financial-report standardization and ingestion scope is **BANK only**. Other industries must not be pre-modeled with hypothetical report patterns, metrics, or extraction schemas; the shared core remains extensible and each new industry's standard is added after reviewing its real reports.

The BANK periodic financial reports reviewed to date follow the cumulative pattern: 3-, 6-, 9-, and 12-month values are YTD from the company's actual fiscal-year start. Standalone-quarter values needed by the frontend are runtime calculations from compatible cumulative periods, not presumed independent source inputs and not persisted. This clarification supersedes any generic wording in this assessment that suggests standalone source values should be anticipated for current BANK reports.

The approved Jalali calendar contract remains authoritative: FinancialPeriod identity and endpoints are Jalali. The current Gregorian SQL Date implementation is a code/schema gap to fix, not a reason to weaken or reinterpret the contract. The technical implementation decisions are delegated to ChatGPT; the assessment's previous request for further owner authorization of technical design is superseded. Any migration must still be non-destructive and must not be applied to a real database without a separately controlled deployment step.

## Historical ten-exit-criteria snapshot — 2026-11-21

| # | Exit criterion | Status | Evidence and reason |
|---|---|---|---|
| 1 | Architecture matches owner decisions and all in-scope sections are audited | **PARTIAL** | The logical contracts and owner decisions are extensively recorded in the Architecture and Master Packet. However, several logical contracts are not implemented physically; DB-AUD inventory and reconciliation work remains open. |
| 2 | ORM models and actual migrated schema match the target contract | **PARTIAL** | New canonical ORM tables and migration 9 define Jalali periods, integer facts, dimensions, approvals, and provenance; legacy tables remain unchanged. Migration 9 has not been run against an installed DB, and historical v9 lineage remains unresolved. |
| 3 | Jalali periods, YTD/standalone, runtime-only TTM, and multi-column period assignment work without inference | **PARTIAL** | Writer validates actual Jalali components and BANK YTD alignment against an explicit company start month. Runtime quarter derivation remains outside persistence. Legacy consumers still use the Gregorian period model; production report coverage and owner test evidence are pending. |
| 4 | ReportVersion correction/PIT behavior is correct and does not leak future data | **PARTIAL** | A canonical PIT reader selects by publication time and preserves appended report versions. Its new tests are unrun, and Stage 5/6 still read legacy normalized facts. |
| 5 | Only selected canonical inputs and minimum provenance are stored; no raw-row archive or calculated financial persistence remains in production | **PARTIAL** | The new writer stores only accepted canonical facts and minimal provenance. Existing legacy raw/derived tables and the old ingestion service are retained for compatibility; their transition is not part of this migration. |
| 6 | Entity/Industry admission, metric mapping, OTHER_*, NULL and ZERO_FALLBACK follow the contract | **PARTIAL** | The pure admission boundary checks explicit identities, approval references, batch consistency, NULL/zero/fallback distinctions, and OTHER_* approval requirements. However, the supplied approval references are not authenticated against an authoritative production catalog/resolver; production industry/company and metric mappings are not fully approved. |
| 7 | Market/FX/share foundations use valid dates/units and approved policies | **PARTIAL** | Task 034 adapter owner acceptance and Task 035 atomic-ingestion owner acceptance are recorded. Task 035 remains limited: `EXCHANGE_CENTER` is rejected by the current FX schema constraint, Jalali-key uniqueness is not guaranteed under concurrent sessions, and ShareCountHistory/CorporateAction publication/PIT foundations remain incomplete. |
| 8 | Migrations are safe, repeatable, and non-destructive for supported existing schemas | **PARTIAL** | Migration 9 is additive, preserves legacy fact/period data, is idempotent on the supported v8 layout, and refuses a conflicting historical v9 ledger name. Temporary-database tests are written but unrun; every real database still needs read-only lineage/schema inventory before deployment. |
| 9 | Ingestion is atomic/auditable and Excel financial reports use the canonical boundary | **PARTIAL** | `ingest_excel_source()` writes only an executable admitted plan; STARTED is durable before workbook reading, accepted data and COMPLETED audit commit together, and failures roll back. Production approval catalogs/templates are absent and owner integration tests have not run. |
| 10 | Focused and integrated tests are owner-run and PASS; limitations are explicit | **PARTIAL** | Previous owner-run suites remain accepted (Task 017: 23 passed; Task 018: 167 passed; Task 019: 115 passed). DB-IMPL-001 adds migration/writer/PIT tests but intentionally leaves execution to the owner. |

## Consolidated blockers and next executable work

The remaining work should be treated as two coherent implementation tracks, not as repeated audit-only tasks:

1. **Owner validation and database reconciliation.** Run the exact temporary-database test command in the new implementation report. Separately recover and reconcile the historical `codal_excel_source_metadata` migration-9 source and inventory each installed database read-only. Do not apply this migration to any existing database until its ledger/schema lineage is confirmed.

2. **Production Excel approval track.** Complete owner review of the Parsian template bounds/partitions and independent-period drift evidence; establish the authoritative approval catalog/resolver and the locale-specific Persian/Arabic digit and separator parsing contract; then run one representative real-workbook end-to-end acceptance through the canonical writer. Synthetic templates and caller-supplied approval references are not production approvals.

Market/FX follow-up (EXCHANGE_CENTER schema support and Jalali concurrent uniqueness) must be included in the same physical-schema authorization/reconciliation rather than patched around in application code.

## Task status and dashboard reconciliation

- Task 019 / DB-TEST-003 is **PARTIAL**, not OPEN: the owner accepted its focused integration suite (**115 passed in 2.75s**), while production approvals and the physical writer remain open.
- Task 020 / DB-EXIT-001 is **PARTIAL**: this assessment is complete, but the exit criteria themselves are not satisfied.
- DB-IMPL-001 is **PARTIAL**: source implementation and temporary-database tests are added; owner execution, production approvals, and historical v9 reconciliation remain.
- The cross-cutting PDF-retirement work is recorded in Sections 8.46 and 9.41 for traceability but is one activity, not two separate tasks in the dashboard denominator.
- Reconciled 36-task dashboard: **8 DONE / 25 PARTIAL / 3 OPEN = 57%** (DONE=100, PARTIAL=50, OPEN=0).
- DB-TEST / DB-EXIT group: **0 DONE / 4 PARTIAL / 0 OPEN = 50%**.

## Guardrails retained

- ORM/schema code and a source migration 9 were added; no migration was applied to a real database and no existing data was changed.
- No production ingestion or PDF path was reintroduced.
- `WORKFLOW_RULES.md` was not modified.
- No tests were run as part of this assessment.

**Conclusion:** Database Configuration is not complete. The critical next step is one authorized canonical physical-schema + migration + writer implementation, coordinated with production Excel approval. Additional report-only audits do not resolve these blockers.


## Consolidation reassessment ? 2026-11-21

The implementation now includes Migration 10 for FX `EXCHANGE_CENTER`, Jalali physical uniqueness, complete Jalali identities and canonical approval/source-token columns; a shared exact-scope approval resolver; a strict Decimal parser integrated with Excel/CSV canonical input; and runtime-only standalone-quarter derivation for compatible BANK periodic YTD facts. Market CSV resolution now checks the approved `codal_symbol` identity and rejects conflicts. Details and tests are in `DB_CONSOLIDATION_002_IMPLEMENTATION.md`.

The owner-accepted DB-IMPL-001 evidence is 94 successful focused tests (93 in the full run, plus the corrected isolated case, 1 passed in 1.11s). This does not cover the newly added consolidation tests, which were not run. Exit remains PARTIAL: production approvals and verified workbook evidence are absent, historical Migration 9 lineage remains unrecovered, and Stage 5/6 are not integrated with Jalali canonical reads. `excel/parsian_periodic.xlsx` is absent from this checkout. Dashboard remains 36 tasks, 8 DONE / 25 PARTIAL / 3 OPEN = 57%; DB-TEST/DB-EXIT remains 0 DONE / 4 PARTIAL / 0 OPEN = 50%. No real database was opened or migrated.

## Current-source exit reassessment — 2026-12-13

This dated update supersedes stale implementation descriptions in the 2026-11-21 assessment where later source and owner evidence exists. It does not change the ten global exit criteria or imply that any installed database is current.

| # | Current disposition | Updated evidence / remaining gate |
|---|---|---|
| 1 | PARTIAL | Architecture and cross-wave contracts are current through v19/v20 lineage and W1–W7 crosswalks. W0 still has the 38-slot vs 36-identity owner blocker; BANK semantic and template approvals remain open. |
| 2 | PARTIAL | Canonical schema and clean v1–v19 / historical-v9 v10–v20 source lineages exist. Owner restore evidence reaches v13 only; full installed-schema inventory is missing. Migration 18 clean / 19 historical drops forecast tables without populated-row preflight; Migration 17/18 rebuilds company_table_template. |
| 3 | PARTIAL | Canonical per-Fact Jalali periods, explicit period assignment and writer validation exist. Legacy FinancialPeriod remains Gregorian; CanonicalFinancialPeriod direct-SQL CHECKs do not enforce month-specific Jalali day/leap validity. Production fiscal calendars and full consumer parity remain open. |
| 4 | PARTIAL | Canonical PIT cutoff/ranking/tie rejection and owner-run regressions exist. Legacy ReportVersion/Forecast readers still do not uniformly apply the approved audit/restatement rank; real source availability/unknown metadata and full production reader parity remain open. |
| 5 | PARTIAL | Canonical Excel writer stores accepted canonical facts and minimum provenance transactionally. Legacy CODAL still writes RawFinancialFact; no approved legacy retirement or installed-data disposition exists. |
| 6 | PARTIAL | Company/Industry admission and conversion-policy controls exist. BANK Stage5 G2 semantic inputs/approvals remain open; monthly 18/7 and periodic 459-cell Metric/Dimension candidates are not approved; template candidate remains unapproved. |
| 7 | PARTIAL | Migration 10/11 and current models support EXCHANGE_CENTER and unique partial Jalali keys; current Market/FX adapters match V1 allowlists. Generic FX service accepts extra non-V1 types; Market/FX source provenance/revision, FREE_MARKET sample and ShareCountHistory/CorporateAction remain incomplete. |
| 8 | PARTIAL | Current source paths are clean v1–v19 and historical-v9 v10–v20. Owner-run restore through v13 does not prove later versions on installed targets. Migration 18/19 destructive drop and Migration 17/18 rebuild require target row counts, preservation evidence and explicit owner disposition. |
| 9 | PARTIAL | Market/FX and canonical Excel paths use durable STARTED and whole-unit transactions. Legacy CODAL still has durable-STARTED/replay/chronology gaps; canonical Excel is not proof of CODAL-specific production caller wiring. |
| 10 | PARTIAL | Owner-run results include Task 019 G1/G2 regression (420 passed), G6 weighted-share suite (366 passed), W2/W3/W4/W5/W7 focused suites and Task 016/033 evidence. These are bounded module/fixture results; production workbook, installed DB, semantic approval and cross-environment acceptance remain open. No tests were run by the agent. |

### Current Task 019 note

Task 019 / DB-TEST-003 remains PARTIAL. G1 unit-conversion policy is implemented and owner-tested at code level (419/420-pass reports); clean Migration 16 / historical-v9 Migration 17 have not been applied to installed databases. G6 weighted-share target range is implemented and owner-tested. G2 BANK Stage5 semantic input mapping remains open; a fail-closed guard prevents incomplete BANK Forecast output. The tracked eight-gap code/test subscore is 7/8 (87.5%) only; it is not Task 019 overall completion or project progress.

### Current exit decision

All ten global exit criteria remain PARTIAL. The assessment document itself is complete, but Database Configuration is not ready for final exit. W8 cannot close until owner evidence/decisions for W0 inventory, installed database lineages, migration preservation, BANK Metric/Dimension and Template approval, Feed provenance, CODAL caller integration and final owner-run acceptance are reconciled. No migration, test, SQLite/PRAGMA or operational database operation was performed for this update.
## Current-source exit reassessment — 2026-12-13 (W8 Discovery)

This reassessment supersedes stale source descriptions in the earlier assessment where later migrations, canonical Stage 5/6 adapters, owner test results or W7 findings have advanced. It does not change any formal Task status and does not claim that the installed database matches repository source.

| # | Exit criterion | Current disposition | Current evidence and unresolved gate |
|---:|---|---|---|
| 1 | Architecture matches owner decisions and all in-scope sections are audited | **PARTIAL** | Architecture and task reports now include current Excel canonical persistence, Stage 5/6 opt-in read boundaries, and clean v1–v19 / historical-v9 v10–v20 source lineages. Full caller, environment, data and cross-task audit remains incomplete. |
| 2 | ORM models and actual migrated schema match the target contract | **PARTIAL** | Current ORM and migrations define canonical Jalali/integer facts, provenance, approvals, Market/FX uniqueness and later template/integrity guards. Installed targets remain unverified; historical Migration 9 conflict remains unresolved; owner restoration evidence reaches v13 only. |
| 3 | Jalali periods, YTD/standalone, runtime-only TTM and multi-column period assignment work without inference | **PARTIAL** | Canonical writer and Stage 5/6 adapters validate Jalali identities, explicit fiscal month and supported periodic YTD spans; standalone quarter differences are runtime-only. Production workbook/mapping acceptance and full consumer coverage remain open. |
| 4 | ReportVersion correction/PIT behavior is correct and does not leak future data | **PARTIAL** | Canonical query applies publication cutoff before version ranking, uses audited/restated/publication priority and fails closed on unresolved ties. Owner-run writer/adapter regressions exist, but complete production caller and installed-target end-to-end acceptance is not established; legacy readers remain separate. |
| 5 | Only selected canonical inputs and minimum provenance are stored; no raw-row archive or calculated financial persistence remains in production | **PARTIAL** | New canonical writer stores selected canonical facts and minimal provenance; canonical calculations remain runtime-only. Legacy CODAL raw-row path and legacy raw/normalized/derived models remain in source and have not been safely retired or reconciled. No removal is authorized. |
| 6 | Entity/Industry admission, metric mapping, OTHER_*, NULL and ZERO_FALLBACK follow the contract | **PARTIAL** | Admission and writer require explicit bindings/approvals and preserve NULL/zero/fallback distinctions; canonical Stage 5/6 rejects ZERO_FALLBACK. Production BANK Metric/Dimension identities and Stage 5/6 semantic bindings are still not approved; W5 reports zero persisted canonical Metric IDs. |
| 7 | Market/FX/share foundations use valid dates/units and approved policies | **PARTIAL** | Current Migration 10/11 and source adapters support EXCHANGE_CENTER and Jalali-key uniqueness, superseding the older assessment's claim that EXCHANGE_CENTER is rejected by schema. Task 035 still has generic FX service scope leakage, post-migration owner regression/concurrency and installed-schema evidence pending; Share/CorporateAction intake and PIT semantics remain open. |
| 8 | Migrations are safe, repeatable and non-destructive for supported existing schemas | **PARTIAL** | Source has two distinct lineages: clean v1–v19 and historical-v9 v10–v20. Owner restoration evidence reaches historical-v9 v13 only. Migration 17/18 rebuilds `company_table_template`; Migration 18/19 drops `forecast_input_refs` and `forecast_versions` without a populated-row preflight. Target inventory, row disposition, owner approval and rehearsal are mandatory before any future rollout. |
| 9 | Ingestion is atomic/auditable and Excel reports use the canonical boundary | **PARTIAL** | `ingest_excel_source()` provides durable STARTED, whole-report canonical transaction, COMPLETED audit and rollback/FAILED handling. Stage 5/6 canonical readers are opt-in and fail closed; no in-repository production caller/binding package or approved real workbook/template is established. |
| 10 | Focused/integrated tests are owner-run and PASS; limitations are explicit | **PARTIAL** | Owner-reported evidence includes 370 passed for the six-suite canonical Stage 5/6/query/writer run and 345 passed in 9.50s for writer + Stage 5 adapter + Stage 5 Forecast suites; W6 also records its earlier adapter and structural matcher/catalog suites. These fixture suites do not establish production semantic approval, current installed schema, or the full production workflow. Agent did not run tests. |

### Current exit disposition

All ten global exit criteria remain PARTIAL. The previous Task 035 criterion-7 wording is superseded by Migration 10/11 source support; this is not a formal Task closure because post-migration owner acceptance and complete environment evidence remain outstanding. The former statements that Stage 5/6 have no canonical read bridge are also superseded: opt-in adapters exist, but they have no approved production binding package or in-repository application caller. Task 020 remains PARTIAL; the assessment artifact is updated, not the exit state.

**Safety boundary:** This is static source and owner-record review only. No pytest, migration, SQLite/PRAGMA, operational/staging/recovery database, workbook or user data was accessed or changed.


## Absorbed source reports — canonical pipeline and forecast contracts

The complete design, implementation and test-contract reports below are consolidated verbatim. They describe code/contract state and bounded test evidence; they do not imply production caller integration, approved semantic bindings, installed-schema acceptance or final Task 020 exit.


---

### Absorbed: DB_DES_006_CODAL_CANONICAL_INGESTION_PIPELINE.md

> **Current format decision — 2026-11-21:** CODAL file input is Excel/CSV only. PDF is excluded and its acquisition/extraction implementation is retired. RawLineInput and shared Report/ReportVersion/RawFinancialFact persistence remain format-neutral legacy contracts for already parsed rows; no Excel ORM writer is added by this decision. Historical PDF descriptions below are not active requirements. See DB_CODAL_RETIRE_001_EXCEL_CSV_ONLY_RETIREMENT.md.
# DB-DES-006 — قرارداد منطقی مسیر CODAL تا FinancialFact canonical

**تاریخ:** 2026-11-15  
**وضعیت:** طراحی منطقی اولیه — PARTIAL  
**دامنه:** تعریف مسیر هدف CODAL Excel از دریافت فایل تا پذیرش ReportVersion و FinancialFactهای canonical؛ تفکیک صریح مسیر موجود از معماری هدف؛ تعیین مرز adapter، mapping، temporal interpretation، validation، persistence و audit.  
**نوع تغییر:** مستندسازی؛ بدون تغییر کد، ORM، schema، migration، داده یا تست.

## 1. مسئله و مبنای طراحی

ممیزی ایستای DB-AUD-001 بخش‌های 13 و 14 نشان داده است که مسیر تولیدی CODAL بررسی‌شده در `src/ingestion/service.py`، `ReportVersion` و `RawFinancialFact` می‌نویسد؛ در مقابل، مسیر Forecast/Stage 5 از `NormalizedFinancialFact` می‌خواند. در مسیرهای production بررسی‌شده، پل اجرایی متصل‌کنندهٔ استخراج به MappingRule/MappingDecision و سپس ساخت NormalizedFinancialFact و provenance متناظر پیدا نشد. این نتیجه محدود به مسیرها و literal references بررسی‌شده است و اثبات نبود هر مسیر پویا/غیرمستقیم در کل runtime نیست.

همچنین:
- replay فعلی CODAL بر اساس tracking identity/publication time تشخیص داده می‌شود، اما برابری payload canonical را اثبات نمی‌کند؛
- مسیر فعلی برای replay می‌تواند RawFinancialFactها را updated بشمارد، بدون آنکه سیاست conflict مبتنی بر payload را اجرا کند؛
- RawFinancialFact شامل داده‌هایی مانند raw label/unit/currency و locator ردیف/ستون است و با اصل عدم نگهداری دائمی raw financial-row archive تعارض دارد؛
- مدل NormalizedFinancialFact مشاهده‌شده Numeric(30,4) و کلید یکتای فاقد approved dimensions دارد و writer تولیدی آن در مسیر CODAL بررسی‌شده یافت نشد؛
- مدل‌های DerivedFinancialFact و DerivedFinancialFactInput با اصل runtime-only بودن محاسبات/خروجی‌ها ناسازگارند، مگر اینکه کاربرد معتبر دیگری جداگانه اثبات شود؛
- MappingRule/MappingDecision در مدل وجود دارند، اما اتصال production آن‌ها به مسیر CODAL در inventory محدود فعلی نشان داده نشده است.

این یافته‌ها بر بررسی کد و گزارش‌های Markdown متکی‌اند. فایل‌های XLSX منبع در این مرحله بازبینی نشده‌اند و هیچ ادعایی دربارهٔ مشاهدهٔ مستقیم محتوای workbook مطرح نیست.

## 2. اصول غیرقابل‌نقض

1. V1 ورودی صورت‌های مالی CODAL را از Excel می‌گیرد؛ PDF خارج از دامنهٔ این قرارداد است.
2. هر شرکت پیش از ingestion باید با company_id پایدار و دقیقاً یک industry_id معتبر resolve شده باشد؛ ticker به‌تنهایی هویت پایدار نیست.
3. هر گزارش به یکی از دو ReportType مصوب تعلق دارد: MONTHLY_ACTIVITY یا PERIODIC_FINANCIAL.
4. یک ReportVersion ممکن است چند دوره و چند مقدار را پوشش دهد؛ هر fact به دورهٔ واقعی خودش متصل می‌شود.
5. Header structural mapping، Metric mapping، Dimension resolution و temporal interpretation مراحل متمایزند؛ عنوان Header به‌تنهایی Metric را تعیین نمی‌کند.
6. هیچ fuzzy matching، حدس، catch-all، OTHER_* عمومی یا حذف مورد ناشناخته/مبهم مجاز نیست.
7. فقط موردی که استاندارد نسخه‌دار صریحاً out-of-scope اعلام کرده می‌تواند کنار گذاشته شود. هر unknown/ambiguous in-scope candidate کل Ingestion Unit را رد می‌کند.
8. فقط canonical financial inputs و حداقل provenance ذخیره می‌شوند؛ فایل Excel و raw source rows به‌صورت دائمی در DB آرشیو نمی‌شوند.
9. مقدار مالی با Decimal parse و یک‌بار ROUND_HALF_UP به SQLite INTEGER تبدیل می‌شود؛ signed 64-bit رعایت می‌شود. NULL، صفر واقعی و ZERO_FALLBACK متمایزند.
10. ReportVersion و تمام facts وابسته، provenance لازم و وضعیت COMPLETED همان Run یک واحد اتمیک‌اند.
11. ReportVersion، facts پذیرفته‌شده و استانداردهای تاریخی immutable هستند؛ اصلاح معنا با نسخهٔ جدید استاندارد انجام می‌شود، نه بازنویسی خاموش تاریخچه.
12. PIT cutoff پیش از ranking اعمال می‌شود؛ publication datetime معتبر برای eligibility تاریخی الزامی است.

## 3. مسیر هدف در سطح منطقی

```text
CODAL Excel artifact
    ↓
Acquisition / Excel adapter
    ↓
Temporary source observations (memory only)
    ↓
Source + Company + Industry + ReportType resolution
    ↓
Structural interpretation
    Raw Header / approved alias → Standard Database Header
    ↓
Semantic interpretation
    row/column/table context → FinancialMetric + approved dimensions
    ↓
Temporal interpretation
    source columns/labels → actual Jalali FinancialPeriod + temporal basis
    ↓
Value interpretation
    source text → Decimal → validated canonical INTEGER + unit/basis/state
    ↓
Whole-unit admission validation
    ↓
Canonical identity + duplicate/conflict/revision checks
    ↓
One transaction:
    Report / ReportVersion
    + all FinancialFacts
    + required provenance
    + IngestionRun = COMPLETED
```

هیچ مرحله‌ای در این زنجیره نباید به‌صورت مستقل بخشی از canonical unit را commit کند.

## 4. مرحله‌ها و مسئولیت‌ها

### 4.1 Acquisition و adapter

Adapter مسئول دریافت/خواندن Excel و تولید ساختار موقت source observations است. این ساختار می‌تواند در حافظه شامل sheet/table/header/row/column context و متن خام مقدار باشد، اما به‌خودی‌خود دادهٔ canonical یا مجوز persistence نیست.

Adapter:
- فایل را parse می‌کند و ساختار قابل‌تفسیر را به لایهٔ core می‌دهد؛
- نام و مقدار خام مشاهده‌شده را تا پایان interpretation در حافظه نگه می‌دارد؛
- هیچ DB commit، mapping تصمیم‌گیر، Metric assignment یا تغییر معنای عدد انجام نمی‌دهد؛
- فایل منبع را در DB ذخیره نمی‌کند؛ fingerprint و source artifact reference در حد provenance/audit مجازند؛
- خطاهای parse و ساختار ناقص را به‌صورت diagnostic کنترل‌شده گزارش می‌کند، بدون کپی payload مالی کامل در log.

### 4.2 Resolution هویت و نوع گزارش

پیش از interpretation مالی باید منبع CODAL، شرکت، صنعت و ReportType به‌طور قطعی resolve شوند. عدم تطبیق یا چندمعنایی هرکدام hard failure است. ReportType از روی شواهد و انتخاب/قرارداد ورودی تعیین می‌شود؛ سیستم نباید MONTHLY_ACTIVITY و PERIODIC_FINANCIAL را خودکار به‌جای یکدیگر تفسیر کند.

### 4.3 Structural interpretation

Raw Header یا alias تأییدشده، با توجه به industry، ReportType، report-family standard و context ساختاری، به Standard Database Header نگاشت می‌شود. این مرحله صرفاً هویت بخش/جدول/ساختار را تعیین می‌کند.

- یک Raw Header ممکن است با context متفاوت به Header استاندارد متفاوت برسد.
- چند Raw Header فقط در صورت هم‌معنایی ساختاری تأییدشده می‌توانند به یک Header برسند.
- یک Standard Header ممکن است چند Metric داشته باشد.
- Header ناشناخته یا مبهم که در دامنهٔ گزارش candidate است، گزارش را رد می‌کند؛ از نام نزدیک یا موقعیت صفحه‌ای حدس زده نمی‌شود.
- دیکشنری ۱۷ Header نمونهٔ PERIODIC_FINANCIAL بانک، فقط نمونهٔ ساختاری همان استاندارد است و به گزارش ماهانه یا صنایع دیگر تعمیم داده نمی‌شود.

### 4.4 Semantic interpretation و Dimensions

Metric از محتوای واقعی ردیف/ستون/جدول، نقش سطر، نوع مقدار و context اقتصادی تعیین می‌شود؛ نه از Header به‌تنهایی. خروجی هر candidate پذیرفته‌شده باید شامل این مفاهیم باشد:
- FinancialMetric با هویت پایدار و تعریف اقتصادی روشن؛
- value kind مانند amount، quantity، rate/ratio، stock یا flow؛
- unit/currency/basis منبع و canonical موردنیاز؛
- فقط dimensions مصوب و value-defining؛
- نقش presentation در صورت لزوم: detail، subtotal، total، summary، forecast یا plan.

Actual، Forecast و Plan باید از هم قابل‌تمایز باشند. Stock/Flow/Rate/Ratio/Quantity ویژگی معنایی مقدارند، نه نوع گزارش مستقل. ردیف‌های جزئیات و جمع/خلاصه نباید هم‌زمان به‌گونه‌ای پذیرفته شوند که یک مقدار اقتصادی دوباره‌شماری شود. اگر استاندارد روشن نکند کدام ردیف canonical است، کل گزارش رد می‌شود.

Dimensionهای فاقد استاندارد یا هویت پایدار، با رشتهٔ خام یا ترتیب ردیف ساخته نمی‌شوند. تا زمان تصویب Dimension، candidate وابسته به آن قابل‌پذیرش نیست.

### 4.5 Temporal interpretation

هر مقدار به FinancialPeriod واقعی خود متصل می‌شود:
- تقویم Jalali و fiscal calendar واقعی شرکت ملاک است؛
- INSTANT برای مانده‌های نقطه‌ای و DURATION برای جریان‌های بازه‌ای؛
- YTD فقط برای جریان‌های DURATION؛
- سال مالی، fiscal quarter، تاریخ شروع/پایان و months_length از شواهد معتبر تعیین می‌شوند؛
- comparative value به دوره‌ای متصل می‌شود که توصیف می‌کند، ولی ReportVersion منتشرکنندهٔ همان مقدار باقی می‌ماند؛
- source-reported standalone quarter یک fact مستقل است؛ standalone حاصل تفاضل YTD و TTM محاسبهٔ runtime هستند و در ingestion ساخته/ذخیره نمی‌شوند؛
- publication date یا ترتیب ستون‌ها به‌تنهایی دورهٔ اقتصادی را تعیین نمی‌کند.

اگر period، temporal basis یا fiscal calendar مبهم باشد، کل واحد رد می‌شود.

### 4.6 Value normalization و validation

مقدار خام فقط در حافظه parse می‌شود. مسیر canonical:
1. تشخیص وضعیت مقدار: reported numeric، explicit blank/NULL، genuine zero یا ZERO_FALLBACK مجاز؛
2. parse متن عددی با Decimal و قواعد locale/جداکنندهٔ مصوب؛
3. اعتبارسنجی sign، unit، currency، scale و basis؛
4. تبدیل مجاز فقط طبق قرارداد domain؛
5. یک‌بار ROUND_HALF_UP به INTEGER؛
6. بررسی signed 64-bit؛
7. نگهداری مقدار canonical و metadata لازم برای تفسیر آن.

ZERO_FALLBACK فقط برای product sales amount و تحت شروط مصوب مجاز است. مقدار خالی به صفر تبدیل نمی‌شود. تبدیل FX تومان به ریال استثنای دامنهٔ FX است و به FinancialFact تعمیم ندارد. هیچ rescale عمومی یا تبدیل خودکار واحد برای CODAL مجاز نیست.

### 4.7 Admission و duplicate/conflict resolution

قبل از شروع canonical write، کل واحد بررسی می‌شود:
- required identity و provenance؛
- mapping و Metric و dimensions؛
- period و temporal basis؛
- unit/value و numeric range؛
- uniqueness identity: ReportVersion + actual period + Metric + approved dimension identity؛
- تکرارهای درون فایل و برخورد با facts موجود؛
- source revision و supersession rule، در صورت وجود.

داخل batch:
- هویت یکسان + payload canonical یکسان = duplicate بی‌تغییر؛ فقط یک fact نهایی؛
- هویت یکسان + payload متفاوت = hard conflict و رد کل فایل؛
- عدد برابر به‌تنهایی duplicate identity نمی‌سازد.

در DB:
- replay همان source revision و همان canonical payload idempotent است؛
- هویت یکسان با payload متفاوت بدون revision صریح و قاعدهٔ supersession مصوب، conflict است؛
- last-write-wins، overwrite، جمع‌زدن یا انتخاب بر اساس ترتیب workbook ممنوع است؛
- uniqueness نهایی باید در DB نیز enforce شود تا concurrency را پوشش دهد.

## 5. Persistence و provenance

### 5.1 حداقل اطلاعات canonical

هر FinancialFact پذیرفته‌شده باید به‌طور قابل‌اثبات به موارد زیر متصل باشد:
- ReportVersion منتشرکننده؛
- FinancialPeriod واقعی؛
- FinancialMetric؛
- approved dimension identity، در صورت وجود؛
- canonical INTEGER value و state؛
- source unit/currency/basis و هر canonical unit/basis مجاز؛
- exact version of industry/report-family extraction and mapping standard used.

Company از ReportVersion قابل‌استنتاج است، مشروط بر آنکه consistency به‌طور پایدار enforce شود. ذخیرهٔ company_id تکراری در fact تصمیم فیزیکی جداگانه است و در این قرارداد الزامی نیست.

ReportVersion باید source artifact reference/fingerprint و publication metadata لازم را داشته باشد. fingerprint به‌تنهایی هویت revision اقتصادی نیست. IngestionRun باید adapter/profile/standard versions و source identity کافی برای audit و replay را ثبت کند.

### 5.2 عدم نگهداری raw archive

RawFinancialFact نباید به‌عنوان مخزن دائمی ردیف‌های Excel در معماری هدف باقی بماند. source observations فقط در حافظه تا پایان validation نگهداری می‌شوند. اگر نیاز موقت staging یا debugging مطرح شود، باید در تصمیمی مستقل با retention، access control و حذف تضمین‌شده بررسی شود؛ این قرارداد staging پایدار را مجاز نمی‌کند.

Locator دقیق workbook/sheet/cell برای هر fact الزام نیست. اگر adapter برای diagnostics شناسهٔ موقت ردیف/ستون تولید کند، این شناسه جایگزین provenance canonical نیست و الزام به ذخیرهٔ دائمی ندارد.

### 5.3 Derived data

DerivedFinancialFact و DerivedFinancialFactInput برای خروجی‌های محاسباتی تحلیلی در DB هدف استفاده نمی‌شوند. خروجی‌های KPI، standalone مشتق‌شده، TTM، forecast و سایر محاسبات downstream در runtime تولید می‌شوند. هر نیاز متفاوت باید با دامنه و مالکیت دادهٔ مستقل اثبات شود؛ وجود مدل legacy به‌تنهایی مجوز persistence نیست.

## 6. Atomicity و Run lifecycle

DB-DES-005 بر این مسیر حاکم است:
1. یک IngestionRun پایدار با STARTED ایجاد می‌شود.
2. parse، interpretation و validation کل فایل بدون canonical write انجام می‌شود.
3. اگر هر hard error وجود داشت، هیچ ReportVersion یا FinancialFact نوشته نمی‌شود؛ همان Run در transaction مستقل FAILED می‌شود.
4. در صورت پذیرش کامل، یک transaction واحد Report/ReportVersion، تمام FinancialFacts، provenanceهای وابسته و status=COMPLETED همان Run را commit می‌کند.
5. اگر هر write/constraint/commit شکست خورد، همهٔ canonical writes rollback می‌شوند؛ سپس همان Run در transaction مستقل FAILED می‌شود.
6. retry یک Run جدید است؛ Run قبلی immutable audit می‌ماند.

رفتار فعلی ثبت‌شده در ممیزی، که در rollback یک Run جدید FAILED می‌سازد، با این قرارداد هدف هم‌راستا نیست. این قرارداد رفتار هدف را مشخص می‌کند، نه اینکه ادعا کند implementation فعلی آن را انجام می‌دهد.

## 7. مرز مفهومی با مدل‌های legacy فعلی

| مفهوم فعلی مشاهده‌شده | تصمیم معماری هدف |
|---|---|
| RawFinancialFact | raw-row archive دائمی نباشد؛ دادهٔ موقت در حافظه تا پایان mapping/validation |
| NormalizedFinancialFact | فقط در صورت انطباق با FinancialFact canonical، INTEGER، dimensions، provenance و uniqueness قرارداد هدف قابل استفاده است؛ مدل فعلی به‌خودی‌خود تأیید نمی‌شود |
| MappingRule / MappingDecision | باید در مسیر interpretation نسخه‌دار و قابل‌ردیابی باشند؛ وجود مدل بدون writer/consumer متصل کافی نیست |
| NormalizedFinancialFactInput | فقط اگر provenance واقعی و ضروری را بدون ذخیرهٔ raw rows اضافه کند؛ شکل فیزیکی باز است |
| DerivedFinancialFact / DerivedFinancialFactInput | برای محاسبات تحلیلی persistence نشوند؛ runtime-only |
| ReportVersion | مرجع publication/revision و اتصال facts؛ immutable و دارای metadata لازم PIT |
| IngestionRun | audit یک واحد اتمیک و متصل به منبع/نسخه‌های پردازش |

این جدول دستور حذف فوری مدل/جدول یا migration نیست. پیش از هر حذف/تغییر باید usage کامل، schema و دادهٔ واقعی موجود، migration path و سازگاری consumerها بررسی شود.

## 8. مواردی که این قرارداد عمداً تعیین نمی‌کند

- نام فیزیکی جدول‌ها، ستون‌ها، foreign keyها و indexها؛
- اینکه ساختار canonical فعلی NormalizedFinancialFact با migration قابل تطبیق است یا باید جایگزین شود؛
- شکل فیزیکی mapping rules/decisions و استانداردهای versioned؛
- catalog کامل Metric و dimensionهای هر صنعت/گزارش؛
- mapping ردیف/ستون برای ۱۷ Header گزارش دوره‌ای بانک؛
- روش دقیق artifact fingerprint و source revision CODAL؛
- نحوهٔ migration یا نگهداری/انتقال داده‌های RawFinancialFact و NormalizedFinancialFact موجود؛
- retirement مدل‌های Derived* و NormalizedFinancialFactInput؛
- جزئیات error codeها و APIهای adapter/service.

این موارد نیازمند شواهد و Taskهای مستقل‌اند؛ این سند هیچ migration مخرب یا تغییر داده‌ای را مجاز نمی‌کند.

## 9. معیارهای پذیرش DB-DES-006

1. مسیر هدف از Excel adapter تا canonical FinancialFact، همهٔ مراحل interpretation و validation را بدون شکاف مفهومی پوشش دهد.
2. Source Header، Standard Header، Metric، Dimension، temporal meaning و value semantics از هم تفکیک باشند.
3. هیچ unknown/ambiguous in-scope candidate به‌صورت حدسی یا با fallback پذیرفته/حذف نشود.
4. هر fact پذیرفته‌شده exact ReportVersion، FinancialPeriod، Metric، approved dimensions و standard version را داشته باشد.
5. Raw Excel rows به‌صورت دائمی ذخیره نشوند و محاسبات derived در DB نوشته نشوند.
6. INTEGER/Decimal/ROUND_HALF_UP، NULL/zero/ZERO_FALLBACK و unit/basis fidelity رعایت شوند.
7. replay، duplicate و conflict مطابق DB-DES-001 و DB-DES-005 باشند.
8. ReportVersion، همهٔ facts و provenance و COMPLETED Run در یک transaction واحد commit شوند.
9. تفاوت مسیر فعلی و مسیر هدف و نیاز به تطبیق مدل‌ها/consumerها صریح باقی بماند.

## 10. موارد باقی‌مانده و گام بعدی

DB-DES-006 در سطح منطقی اولیه PARTIAL است؛ زیرا هنوز شواهد مستقیم workbook و mappingهای واقعی کامل در دسترس/بررسی نیست و طراحی فیزیکی خارج از دامنه است.

گام بعدی پیشنهادی، **DB-AUD-006 / implementation-readiness audit** است: inventory دقیق call-siteهای CODAL و مدل/readerهای مرتبط، تعیین منبع واقعی هر فیلد و transaction، بررسی schema و دادهٔ موجود (با دسترسی مجاز)، سپس ارائهٔ گزینهٔ migration غیرمخرب از Raw/Normalized legacy به canonical target. تا پیش از آن، هیچ مدل یا جدول legacy حذف و هیچ داده‌ای بازنویسی نشود.

**تست اجرا نشد.** این Task مستندسازی/طراحی است؛ تست‌ها را کاربر اجرا می‌کند و این سند به‌تنهایی شواهد انطباق اجرایی فراهم نمی‌کند.

## 11. Current-source implementation crosswalk — 2026-12-13

The 2026-11-21 format-decision banner and the historical sections above correctly record that the PDF retirement decision itself did not add an Excel ORM writer. A later implementation now exists in a separate additive canonical Excel path; the earlier statements that no canonical writer exists are historical and must not be used as a current-source description.

### Canonical Excel path now present

- src/ingestion/canonical_writer.py::ingest_excel_source orchestrates durable STARTED audit, Excel reader/adapter, shared template repository, approval/admission and write_canonical_plan.
- write_canonical_plan persists CanonicalReport/CanonicalReportVersion, per-Fact CanonicalFinancialPeriod, CanonicalFinancialFact and minimum provenance in one transaction; COMPLETED commits with the accepted facts and failure rolls back writes before a separate FAILED audit update.
- The synthetic test test_canonical_writer.py::test_synthetic_xlsx_runs_reader_match_admission_writer_and_readback exercises reader→matcher→admission→writer→readback. Task 026 also added a temporary-DB query→canonical adapter→Forecast service integration test; only the final ForecastEngine boundary is stubbed.
- Canonical PIT reads, value-state/origin, version tie rejection, unit-conversion marker, weighted-share Jalali target range and the BANK fail-closed Stage5 guard are now present in source; see DB_TEST_003 current reconciliation and Master Packet §§9.86–9.96.

### CODAL-specific integration remains incomplete

- The generic canonical Excel writer is not proof that the legacy CODAL acquisition/caller has been wired to it. src/ingestion/service.py::ingest_codal_report still writes legacy Report/ReportVersion/RawFinancialFact and retains stable tracking-ID, payload fingerprint, late-arrival chronology, single-period-per-report and durable-STARTED gaps.
- The current shell inspection did not find an ingestion screen/caller. This is a bounded static observation, not proof that no external/dynamic caller exists.
- The 18 Metric / 7 Dimension monthly register and periodic 459-cell matrix remain candidate-only; DB-ING-010/011 has zero approved Canonical Metric IDs and the JSON update is still blocked. The shared BANK Template remains CANDIDATE_ONLY_NOT_APPROVED pending owner source-hash and independent-period approval.
- The canonical writer is opt-in and requires explicit source/revision identity, template version, metric/dimension bindings and scoped approvals. It must not be represented as a fully approved production CODAL Feed.

**Status:** Task 026 / DB-DES-006 remains PARTIAL. The canonical Excel persistence path closes a major implementation gap, but CODAL-specific caller/acquisition, real workbook and template approval, semantic/temporal mappings, complete production call-site inventory, legacy data/schema reconciliation and owner-run end-to-end acceptance remain open. No legacy model/table is retired. Static source/document review only; no tests, migration or database operation was run.
## Current-source implementation crosswalk — 2026-12-13 (W8 Discovery)

This addendum records implementation that post-dates the original logical-only assessment above. It does not close the original Outcome or authorize legacy data removal.

| Pipeline boundary | Current source evidence | Acceptance still open |
|---|---|---|
| Excel observation / structural interpretation | `src/ingestion/excel/reader.py`, deterministic matcher, template repository/catalog and adapter produce candidate submissions from literal/native numeric workbook observations. | Authenticated owner-approved production workbook/template revision and independent later-period drift acceptance. |
| Semantic / temporal admission | Canonical admission, explicit selection, identity bindings and scoped approval resolution enforce fail-closed company, report type, metric, period, dimensions, unit/currency/scale and template requirements. | Final BANK Metric/Dimension identities and semantic/temporal mappings remain owner-controlled candidates; W5 has zero persisted Canonical Metric IDs and W6 template approval is pending. |
| Canonical persistence | `src/ingestion/canonical_writer.py::ingest_excel_source()` orchestrates STARTED audit, reader/matcher/admission, canonical writer and readback-capable persistence. The writer stores canonical ReportVersion, Jalali period, integer fact, provenance and completion audit atomically; failure rolls canonical writes back and records FAILED separately. | Owner-approved real workbook and active production catalog/approval records; owner-run current source regression; installed target lineage and migration acceptance. |
| Stage 5 downstream | Opt-in canonical adapter/query and explicit Jalali target period/share history exist; default legacy path remains unchanged. | Approved Stage 5 BANK metric bindings and production caller; G2 semantic contract; end-to-end installed-target acceptance. |
| Stage 6 downstream | Opt-in canonical KPI adapter accepts exactly five documented input keys and calls unchanged KPI formulas. | Approved metric/unit/period/dimension bindings and a real application caller/workflow. |
| Legacy compatibility | Canonical Writer does not dual-write to legacy `RawFinancialFact`, `NormalizedFinancialFact`, or legacy `FinancialPeriod`; existing Stage 5/6 default path remains legacy. | Complete call-site/dynamic-reference inventory, owner decision on safe disposition of legacy raw/normalized/derived models, and an approved compatibility/read transition. No delete, rewrite, or automatic projection is authorized. |

### Task 026 residuals

1. The implementation path now exists in source; the original report's earlier statement that a production mapping bridge was not found is a historical audit finding, not a description of the current Excel writer/opt-in downstream adapters.
2. A complete application entrypoint/caller inventory is still not established. Static source review in the current bridge report found no in-repository production caller supplying Stage 5 canonical bindings and no application-shell caller for the Stage 6 canonical adapter; external consumers cannot be ruled out.
3. The real approved workbook, template revision, Metric/Dimension mapping package and production approval catalog are not evidenced. Synthetic fixture success is not a production approval.
4. Historical migration-9 lineage remains a hard reconciliation gate. The current source defines clean v1–v19 and historical-v9 v10–v20, but owner restoration evidence reaches v13 only; no installed schema or data was inspected by the agent.
5. Legacy data/model disposition remains a separate non-destructive design and owner decision. Do not delete or rewrite legacy tables/models, and do not dual-write or project canonical values into legacy fields as a shortcut.

**Disposition:** Task 026 remains PARTIAL. This is a current-source implementation crosswalk, not proof of production readiness, full call-site coverage, installed-schema compatibility or owner acceptance. No test, migration or database action was performed.


---

### Absorbed: DB_DES_009_CANONICAL_FINANCIAL_FACT_PHYSICAL_MODEL.md

> **HISTORICAL / SUPERSEDED — 2026-11-21:** PDF-path observations and plans in this document describe the retired implementation and do not define current support or acceptance. File inputs are Excel/CSV only. See database/reports/DB_CODAL_RETIRE_001_EXCEL_CSV_ONLY_RETIREMENT.md.

# DB-DES-009 — Canonical FinancialFact Physical Model and Provenance Proposal

**Status:** PROPOSED — physical design recommendation; no ORM, migration, runtime code, data, or tests changed  
**Date:** 2026-11-18  
**Scope:** Canonical financial input persistence for CODAL Excel, including dimension identity, value semantics, provenance, and compatibility with legacy models  
**Authority:** Database Contract V1.3, DB-DES-001, DB-DES-003, DB-DES-005, DB-DES-006, DB-DES-008, DB-AUD-009 through DB-AUD-013, and owner decisions recorded in the Master Working Packet

## 1. Executive decision

### 1.1 Recommended direction

Create a new canonical table named **`financial_facts`** for the new Excel ingestion path. Do not repurpose or alter `normalized_financial_facts` in place in this phase.

This is an additive transition design, not a decision to keep two canonical stores permanently:

- `financial_facts` becomes the only write target for the new Excel-to-canonical pipeline.
- Existing `normalized_financial_facts`, `normalized_financial_fact_inputs`, `raw_financial_facts`, their columns, rows, foreign keys, and legacy callers remain untouched until a separate compatibility and retirement task.
- Do not backfill old normalized/raw rows into the new table automatically. Their semantic equivalence, source value fidelity, dimension identity, and standard-version provenance have not been established.
- Do not dual-write one incoming Excel fact into both old and new fact tables.
- After the new pipeline is proven, legacy model/table retirement can be evaluated independently using actual environment, linkage, backup, migration-9, and consumer evidence.

### 1.2 Why not redesign `normalized_financial_facts` in place?

The current table is not a neutral empty shell. It has an existing schema and legacy semantics:
- `value_irr NUMERIC(30,4)` assumes Rial monetary values and conflicts with the owner-approved SQLite INTEGER policy.
- Its unique key omits dimensions.
- Its provenance fields point to legacy raw facts/mapping decisions.
- Existing model and foreign-key relationships may be consumed by legacy code or tests, even though the local linkage audit found no rows in three downstream tables.
- Migration 9 lineage and deployed database state remain unresolved.

Changing this table in place would couple the new Excel design to legacy data conversion and migration uncertainty before the new contract is validated. A new table allows an additive migration and a clean writer boundary while preserving every legacy row and schema object.

### 1.3 Important limitation

The new table is a transition boundary, not permission to leave two competing canonical APIs indefinitely. A later task must define when legacy consumers are migrated and when the old table can be retired. Until then, old and new facts must not be silently merged or treated as interchangeable.

## 2. Physical model overview

Recommended logical entities:

1. `report_types` — controlled catalog for the two V1 report types.
2. Existing `reports` and `report_versions` — retained and extended for source/revision and standard provenance.
3. `financial_periods` — redesigned for authoritative Jalali dates and INSTANT/DURATION semantics.
4. Existing `financial_metrics` — retained as the stable metric catalog and extended only where the semantic contract requires it.
5. `financial_dimensions`, `financial_dimension_values`, `financial_dimension_sets`, `financial_dimension_set_members` — approved, queryable dimension identity.
6. `financial_facts` — new canonical source-reported fact table.
7. `financial_fact_provenance` — one-to-many, minimal lineage to the structural/semantic source that produced a fact, without raw workbook rows or mandatory cell coordinates.
8. Existing `ingestion_runs` — retained and extended only as needed for the DB-DES-005 operational audit contract.

The exact SQLAlchemy naming convention and integer PK strategy can follow the repository's current conventions. This proposal defines semantics and constraints, not migration code.

## 3. Report and ReportVersion

### 3.1 ReportType catalog

Create `report_types` with stable integer PK and unique controlled `report_type_code`.

V1 allowed codes:
- `MONTHLY_ACTIVITY`
- `PERIODIC_FINANCIAL`

No arbitrary free-text report type is accepted by the new pipeline. The existing `reports.report_type` column must not be converted or backfilled until all existing values (including `CODAL_XLSX_TEMP_TEST`) have been classified. The local value `CODAL_XLSX_TEMP_TEST` is not automatically promoted to a production catalog entry.

### 3.2 Reuse Report and ReportVersion

Retain Report as the logical report identity and ReportVersion as the immutable published revision. Extend ReportVersion (or an equivalent one-to-one source-version record if required by migration compatibility) with:

| Field | Meaning |
|---|---|
| `source_artifact_ref` | External/source-system reference or URL; not a stored workbook path/archive |
| `source_artifact_sha256` | SHA-256 of the exact source artifact used |
| `source_revision_key` | Source-issued revision identity when available; not inferred from the file hash |
| `template_version_id` | Exact approved Company Table Layout Template version used |
| `interpretation_standard_version_id` | Exact approved industry/report-family semantic + temporal + value interpretation bundle used |
| `ingestion_run_id` | Run responsible for creating this ReportVersion, if the existing run model does not already provide the reverse link |

The source artifact hash establishes byte identity/integrity; it does **not** alone establish economic revision identity or publication precedence. CODAL publication datetime and the approved ReportVersion ranking/PIT rules remain authoritative.

A ReportVersion must be bound to exactly one template version and one interpretation-standard version before its facts can be admitted. These references are immutable after successful ingestion. Historical ReportVersions may remain NULL during transition; new Excel ingestion may not.

### 3.3 Report primary period

The report-level period is descriptive metadata only. A ReportVersion can publish facts for several actual periods, and every fact links to its own FinancialPeriod. The current NOT NULL `reports.financial_period_id` must not be allowed to impose one period on every fact.

Physical options:
- make the report-level period nullable for new/legacy compatibility and treat it as optional primary-period metadata; or
- move primary-period metadata to a separate optional report/version association.

Choose the least disruptive option after checking all current readers and migrations. Do not synthesize a primary period when the source does not establish one.

## 4. FinancialPeriod physical contract

The new/updated `financial_periods` model must use Jalali components as authoritative values; no Gregorian conversion is required or permitted as a substitute.

Required logical fields:
- `period_id`
- `company_id`
- `temporal_kind`: `INSTANT` or `DURATION`
- `period_type`: controlled source interval class (for example MONTH, QUARTER, SEMI_ANNUAL, NINE_MONTH, ANNUAL); TTM is not a source period
- `start_year_jalali`, `start_month_jalali`, `start_day_jalali`
- `end_year_jalali`, `end_month_jalali`, `end_day_jalali`
- `fiscal_year`, optional `fiscal_quarter`
- `months_length`
- no YTD/standalone field; FinancialPeriod identifies only actual dates and temporal shape

Constraints:
- INSTANT: start = end, months_length = 0; no duration basis exists on the period or its INSTANT facts.
- DURATION: start <= end; the source-supported interval and months_length rules apply. Each applicable FinancialFact carries `duration_basis=YTD` or `STANDALONE`.
- fiscal quarter, if present, is 1–4.
- unique logical period identity: company + temporal_kind + exact Jalali start + exact Jalali end. Period type/fiscal labels are validated attributes, not substitutes for exact dates.
- no TTM source-period rows; TTM is runtime-only.
- do not migrate existing Gregorian Date values by guessing their Jalali meaning. Existing data requires a separate evidence-based migration plan.

FinancialPeriod is reusable by facts that describe the same company, temporal kind and exact Jalali dates. It never stores YTD/standalone. This is a resolved design decision: `duration_basis` belongs on each applicable FinancialFact, not on a shared period row.

## 5. Dimension identity

### 5.1 Why a dimension-set entity is required

A fact can have zero, one, or several approved value-defining dimensions. A unique key over only ReportVersion, period, and metric is insufficient. A relational many-to-many child table alone cannot enforce uniqueness of the complete dimension combination on the fact row.

Use a canonical `financial_dimension_sets` parent:
- `dimension_set_id` PK
- `canonical_key` TEXT NOT NULL UNIQUE
- optional schema/version metadata

Store the members in `financial_dimension_set_members`:
- `dimension_set_id`
- `dimension_id`
- `dimension_value_id`

Catalogs:
- `financial_dimensions`: stable `dimension_code`, name, data/industry scope and lifecycle.
- `financial_dimension_values`: approved stable value code/label belonging to one dimension.
- member constraints: one value per dimension per set; no duplicate member; every value must belong to the stated dimension.

Canonical key rules:
- build from approved dimension codes and approved value codes only;
- sort members deterministically by dimension code;
- use an unambiguous canonical encoding (for example compact canonical JSON with fixed key ordering and Unicode normalization);
- the empty dimension set is a real shared set (canonical key `[]`) and is used when a metric has no approved dimensions;
- application validation must verify that the stored members exactly reproduce canonical_key. Do not rely on a hash alone as the authoritative identity.

The dimension catalog and approved dimension values are semantic definitions; raw row labels or arbitrary strings must not create new dimensions at ingestion time.

## 6. Canonical FinancialFact table

### 6.1 Proposed fields

Table: `financial_facts`

| Field | Type / meaning | Required |
|---|---|---|
| `fact_id` | INTEGER PK | Yes |
| `report_version_id` | FK to publishing ReportVersion | Yes |
| `period_id` | FK to actual Jalali FinancialPeriod | Yes |
| `duration_basis` | `YTD` or `STANDALONE` for applicable DURATION values; NULL / NOT_APPLICABLE for INSTANT | Conditional
| `metric_id` | FK to stable FinancialMetric | Yes |
| `dimension_set_id` | FK to approved dimension set; empty set when no dimensions | Yes |
| `value_integer` | SQLite INTEGER canonical value; NULL only for explicit NULL state | Conditional |
| `value_state` | `REPORTED_VALUE`, `REPORTED_NULL`, `ZERO_FALLBACK` | Yes |
| `source_unit_code` | Unit as reported by source | As applicable |
| `source_currency_code` | Currency as reported by source | As applicable |
| `source_basis_code` | Source measurement basis (for example per-share, per-ton, period-total, closing-balance) | As applicable |
| `canonical_unit_code` | Unit of persisted canonical integer | As applicable |
| `canonical_currency_code` | Canonical currency, when monetary | As applicable |
| `canonical_basis_code` | Canonical measurement basis | As applicable |
| `scenario_code` | ACTUAL / FORECAST / PLAN when in-scope | Yes, default/explicit policy to be finalized |
| `created_at` | Operational creation timestamp | Yes |

Do not add a duplicated `company_id` unless a measured query or integrity requirement justifies it. Company is derivable through ReportVersion → Report → Company. If denormalized for query speed, enforce company consistency with composite foreign keys or equivalent database constraints, not only a Python check.

### 6.2 Value state rules

- `REPORTED_VALUE`: value_integer is NOT NULL. A genuine source zero is `REPORTED_VALUE` with integer 0.
- `REPORTED_NULL`: value_integer IS NULL; it means the source explicitly reported an applicable NULL/blank state under the approved extraction contract.
- `ZERO_FALLBACK`: value_integer = 0 and the applicable versioned standard explicitly authorizes fallback for that exact metric/context (currently only the narrow product-sales rule in the architecture contract).
- A missing observation, uncolored cell, excluded/black cell, unknown candidate, or absent fact is not a FinancialFact and must not be represented as NULL or ZERO_FALLBACK.
- Blank gray cells in the approved company template are interpreted as zero by the owner-approved extraction rule; the template/interpretation layer must explicitly convert that observation to the appropriate zero state. Do not make the structural Reader itself rewrite BLANK to numeric zero.
- DB CHECK constraints must enforce the allowed state/value combinations.

### 6.3 Integer and rounding policy

- Persist canonical values using SQLite signed 64-bit INTEGER.
- Parse and transform using Decimal, never binary float for financial normalization.
- Apply owner-approved ROUND_HALF_UP exactly once at the persistence boundary.
- Reject values outside signed 64-bit range; never wrap, truncate, or store approximate floats.
- The owner's approved policy intentionally stores numeric values as integers without decimal precision. Do not add a generic decimal-scale mechanism that silently reverses this decision.
- Unit/basis codes must make the integer's meaning explicit. No implicit conversion or rescaling is permitted; every allowed transformation must be part of the versioned interpretation standard and recorded through the source/canonical unit and basis fields.

### 6.4 Fact identity and uniqueness

Required unique logical identity:

`(report_version_id, period_id, metric_id, dimension_set_id)`

This is the database-level identity for a source fact within one published ReportVersion. A duplicate identity with the same canonical payload is an unchanged duplicate/replay. The same identity with a different payload is a hard conflict unless a separately approved source-revision rule creates a new ReportVersion. Never overwrite or last-write-wins.

Scenario and any other value-defining distinction must be represented as an approved dimension so it participates in dimension_set_id. A presentation distinction that is not an approved dimension must not create a second fact with the same identity; conflicting candidates must be resolved by the standard or reject the whole ingestion unit.

The database unique constraint is mandatory for concurrency safety.

## 7. Minimal multi-input provenance

### 7.1 Proposed `financial_fact_provenance`

One fact may derive from one source cell or several coordinated source observations. Preserve the source relationship without storing raw rows, cell payloads, or mandatory cell coordinates.

Proposed fields:
- `provenance_id` INTEGER PK
- `fact_id` FK to `financial_facts`
- `input_role`: DIRECT, COMPONENT, TOTAL, SUBTOTAL, or another explicitly approved role
- `template_node_id`: stable table/sub-table node in the exact template version
- `column_slot_id`: stable physical column slot, where relevant
- `semantic_mapping_id` or equivalent immutable mapping-version reference
- optional `source_locator` for short-lived diagnostics only; not required for canonical validity and not a raw value

One fact can have multiple provenance rows. Use a unique constraint over fact + source structural identity + input role to prevent accidental duplicate links. Enforce that referenced node/slot/mapping belongs to the same template/interpretation versions bound to the ReportVersion.

Do not store:
- raw cell value/text;
- entire source row;
- workbook binary/archive;
- a permanent cell-coordinate requirement;
- legacy `raw_fact_id` or `mapping_decision_id` as a required bridge.

If a fact cannot be traced to at least one valid structural/semantic source reference, reject it unless an explicitly approved non-workbook source type defines another provenance shape.

### 7.2 Version inheritance

The exact template and interpretation standard are fixed on ReportVersion. Provenance rows refer to nodes/slots/mapping definitions within those exact versions. This avoids copying version IDs to every fact while still making the version chain provable. If facts from one ReportVersion can legitimately use different standard versions, this assumption is invalid and the model must instead bind standard versions at fact level; no such mixed-version case is currently established.

## 8. IngestionRun, atomicity, and idempotency

Keep DB-DES-005 as the transaction authority:
- Run STARTED is durably created before parsing/validation.
- Parsing and interpretation stage facts in memory; no canonical rows are written before whole-unit admission.
- On any hard error, no ReportVersion, FinancialFact, or provenance row is committed; Run becomes FAILED in an independent transaction.
- On success, Report/ReportVersion, all FinancialFacts, all provenance rows, and Run COMPLETED commit in one transaction.
- A failure in any write/constraint rolls back all canonical writes.
- Retry creates a new Run; the prior Run remains terminal and immutable.
- Exact source revision + profile + interpretation/template versions + canonical payload determine idempotent replay. File hash alone is not revision identity.
- Same fact identity + same payload is unchanged; same identity + different payload is a hard conflict.
- No per-row commit, partial batch acceptance, or dual-write to legacy normalized facts.

Run should record the source identity/fingerprint and adapter/profile/standard versions needed for operational replay. It must not become a raw workbook archive.

## 9. Integrity and indexing requirements

Minimum constraints/indexes:
1. `financial_facts` UNIQUE(report_version_id, period_id, metric_id, dimension_set_id).
2. FK constraints from every fact to ReportVersion, FinancialPeriod, FinancialMetric and DimensionSet.
3. CHECK constraints for value_state/value_integer combinations and allowed scenario codes.
4. UNIQUE report type code, metric code, dimension code/value code, template version number and interpretation-standard version identity.
5. Jalali component range checks and period-kind/date-shape checks; full Jalali leap-year/day validation belongs in the domain validator unless a deterministic SQLite function is deliberately deployed.
6. UNIQUE dimension set canonical_key and UNIQUE dimension member per dimension.
7. FK/validation rules that ensure a provenance node, column slot and semantic mapping belong to the exact versions attached to the publishing ReportVersion.
8. Indexes for common reads beginning with ReportVersion, period, metric, dimension set; add company/industry indexes only where the query plan justifies them.
9. Enable and verify SQLite foreign keys on every connection, as current project infrastructure already intends.

Cross-entity company consistency must be enforced. Prefer composite FKs backed by matching UNIQUE keys where practical; otherwise use database triggers plus service validation. Python-only checks are not sufficient for relationships whose violation would produce a fact assigned to another company's period or metric scope.

## 10. Compatibility and migration strategy

This proposal authorizes no migration. The later migration plan should be additive and staged:

**Migration A — catalogs and new canonical structures**
- Add ReportType and interpretation-standard catalogs/records.
- Add/extend ReportVersion source artifact and exact standard/template bindings.
- Add Jalali FinancialPeriod representation with a non-destructive transition strategy.
- Add dimension catalogs/sets/members.
- Add `financial_facts` and `financial_fact_provenance`.
- Preserve every existing table, column, row, FK and index unless a separate approved compatibility task authorizes a specific change.

**Migration B — new Excel writer**
- Implement Excel interpretation and canonical write to `financial_facts` only.
- Keep the legacy PDF/RawFinancialFact writer isolated until PDF retirement gates are satisfied.
- No dual-write to `normalized_financial_facts`.
- Prove idempotency, atomicity, uniqueness, dimension identity, provenance, NULL/zero/fallback and signed 64-bit boundaries.

**Migration C — consumer transition**
- Inventory every reader of `normalized_financial_facts` and its provenance tables.
- Migrate consumers deliberately, with explicit compatibility adapters only where necessary.
- Do not union old and new rows without a proven equivalence and version policy.

**Migration D — legacy retirement (separate authorization)**
- Reconcile Migration 9 with source and all target environments.
- Re-run linkage and consumer/backup audits on the exact target DB.
- Retire PDF write paths first.
- Only then decide whether RawFinancialFact, NormalizedFinancialFact, their FKs, and legacy mapping/provenance models can be removed. This proposal does not authorize their removal.

## 11. Open decisions / implementation gates

The following must be resolved before ORM/migration implementation:

1. **Interpretation standard catalog:** confirm the exact logical bundle represented by `interpretation_standard_version_id` (industry + report type/family + semantic/temporal/value mapping version) and whether it can be singular for one ReportVersion.
2. **Dimension catalog scope:** define which dimensions are globally shared versus industry/report-family scoped, and how approved values are versioned/retired without changing historical meaning.
3. **Temporal basis constraints:** implement the resolved fact-level `duration_basis`; validate applicability against FinancialPeriod temporal_kind and the approved metric definition.
4. **Source revision key:** establish the CODAL source identifier/revision fields available in the actual acquisition contract; do not infer revision from SHA-256.
5. **Report primary period:** inspect consumers before making current `reports.financial_period_id` nullable or moving it.
6. **Company consistency constraints:** choose composite FK/trigger strategy after examining SQLite migration patterns and SQLAlchemy model support.
7. **Provenance granularity:** validate that table node + column slot + semantic mapping reference is enough for direct and multi-input facts; exact cell coordinates remain optional.
8. **ReportVersion standard binding:** verify that one template + one interpretation bundle is sufficient for all facts in one version.
9. **Existing model consumer inventory:** inspect all reads/writes of NormalizedFinancialFact, NormalizedFinancialFactInput and Derived* before planning transition.
10. **Migration 9:** reconcile the local DB migration 9 with repository runner before any migration sequence is drafted.

## 12. Decision table

| Question | Recommendation | Status |
|---|---|---|
| Reuse Report / ReportVersion? | Yes, extend; ReportVersion remains publication/revision anchor | PROPOSED |
| Reuse FinancialPeriod as-is? | No; redesign to authoritative Jalali + INSTANT/DURATION, without YTD field | PROPOSED |
| Reuse FinancialMetric? | Yes, retain stable identity; extend semantic constraints/catalog separately | PROPOSED |
| Redesign NormalizedFinancialFact in place? | No, not in this transition; preserve as legacy | PROPOSED |
| Create a new FinancialFact table? | Yes: `financial_facts` | PROPOSED |
| Store dimension members directly on fact? | No; use a canonical dimension-set parent and members | PROPOSED |
| Store raw Excel rows/cells? | No | ALREADY OWNER-APPROVED |
| Require permanent exact cell locator? | No | ALREADY OWNER-APPROVED |
| Store canonical values as INTEGER? | Yes, signed 64-bit; Decimal + ROUND_HALF_UP once | ALREADY OWNER-APPROVED |
| Remove legacy Raw/Normalized tables now? | No | NOT AUTHORIZED |

## 13. Acceptance criteria for DB-DES-009

- The comparison of in-place redesign vs additive new table is explicit.
- A physical canonical fact identity includes the complete approved dimension-set identity.
- NULL, genuine zero, and ZERO_FALLBACK are distinguishable and constrained.
- Source and canonical unit/currency/basis semantics are preserved.
- Exact ReportVersion, period, metric, template and interpretation-standard lineage is provable.
- Multi-input provenance does not require RawFinancialFact or permanent raw-cell storage.
- INTEGER/Decimal/ROUND_HALF_UP and signed 64-bit rules are preserved.
- Atomicity, replay, duplicate and conflict behavior align with DB-DES-005.
- Existing legacy schema/data/FKs are preserved; Migration 9 remains a gate.
- No ORM, migration, data or test change is performed by this proposal.

**Current result:** DB-DES-009 proposal drafted. Owner review and resolution of the listed implementation gates are required before physical implementation. No code, ORM, migration, data or tests changed.


## 14. بررسی فنی Gate 6 — Company Consistency با SQLite — 2026-11-18

### 14.1 وضعیت فعلی مدل و زیرساخت
- `FinancialPeriod` دارای `company_id` و FK ساده به `companies.company_id` است؛ کلید یکتای فعلی آن `(company_id, fiscal_year, period_type, end_date)` است و کلید یکتای `(period_id, company_id)` ندارد.
- `Report` نیز `company_id` و `financial_period_id` را جداگانه نگه می‌دارد؛ FKها به‌تنهایی تضمین نمی‌کنند که دورهٔ گزارش متعلق به همان شرکت باشد.
- `ReportVersion` از طریق `report_id` به Report و سپس Company می‌رسد.
- `RawFinancialFact` در مدل legacy هم `company_id`، `report_version_id` و `period_id` را جداگانه دارد و در سطح DB رابطهٔ برابری شرکت را enforce نمی‌کند. writer فعلی CODAL این سازگاری را در Python بررسی می‌کند؛ این کنترل برای direct SQL کافی نیست.
- `src/core/database.py` روی engine اصلی پروژه با SQLAlchemy connect event، `PRAGMA foreign_keys=ON` را اجرا می‌کند. Migration runner نیز از `engine.begin()` و SQL خام برای migrationها استفاده می‌کند. در تست‌ها engineهای مستقل با `create_engine("sqlite:///:memory:")` ساخته می‌شوند و listener مربوط به engine اصلی را خودکار به ارث نمی‌برند.
- در migrationهای فعلی نمونه‌ای از ایجاد trigger دیده نشد؛ اما runner اجرای SQL خام را پشتیبانی می‌کند. Triggerهای SQLite را می‌توان در migration با `CREATE TRIGGER` ساخت؛ SQLAlchemy ORM برای تعریف آن‌ها به‌تنهایی کافی نیست و باید DDL صریح migration و تست جداگانه داشته باشد.

### 14.2 ارزیابی دو راهکار
**Composite Foreign Key:** برای enforce کردن برابری شرکت، باید company identity در هر دو سمت کلید مرکب قابل ارجاع باشد. در مدل فعلی `ReportVersion` شرکت را مستقیم نگه نمی‌دارد و از Report به آن می‌رسد؛ `financial_facts` نیز طبق پیشنهاد فعلی company_id تکراری ندارد. بنابراین راهکار composite FK بدون denormalization اضافی یا تغییر چند parent table به‌سادگی قابل اعمال نیست. اضافه کردن company_id فقط برای ساخت FK، هزینهٔ تکرار داده و مسیرهای update/immutability را افزایش می‌دهد.

**SQLite Trigger + Service Validation:** چون شرکت از زنجیرهٔ `FinancialFact → ReportVersion → Report → Company` قابل استخراج است و FinancialPeriod نیز company_id مستقل دارد، trigger می‌تواند دو مسیر را join و برابری را در خود DB enforce کند؛ نیازی به ذخیرهٔ مجدد company_id روی FinancialFact نیست. Service validation نیز پیام خطای زودهنگام و قابل‌فهم‌تری می‌دهد، اما جای trigger را نمی‌گیرد.

### 14.3 توصیهٔ طراحی
برای جدول جدید `financial_facts`، **SQLite triggers به‌همراه service validation** توصیه می‌شود؛ company_id در FinancialFact تکرار نشود، مگر آنکه بعداً نیاز query/کارایی با benchmark واقعی ثابت شود.

حداقل پوشش triggerها:
1. پیش از INSERT در `financial_facts`، شرکت ReportVersion (از مسیر Report) با شرکت FinancialPeriod مقایسه شود؛ نبود هر یک از دو مسیر نیز باید رد شود و FKهای معمولی همچنان برقرار بمانند.
2. پیش از UPDATE ستون‌های `report_version_id` یا `period_id` در `financial_facts`، همان invariant دوباره کنترل شود.
3. پس از ایجاد Fact، تغییر هویت رابطه‌ای والدها نباید invariant را بی‌صدا خراب کند. سیاست پیشنهادی این است که تغییر `reports.company_id`، `report_versions.report_id` یا `financial_periods.company_id` تا وقتی Fact وابسته وجود دارد ممنوع باشد؛ اصلاح هویت با ساخت رکورد صحیح و مسیر اصلاح کنترل‌شده انجام شود، نه reassignment خام.
4. اگر `Report.financial_period_id` در مدل نهایی به‌صورت optional metadata باقی بماند، trigger جداگانه باید در صورت non-NULL بودن، تطابق شرکت Report و FinancialPeriod را enforce کند؛ NULL بودن این metadata نباید مانع ثبت Fact دارای period_id مستقل شود.
5. حذف parentها باید با FKهای معمولی و رفتار RESTRICT/NO ACTION محافظت شود؛ cascade ناخواسته برای دادهٔ مالی مجاز نیست.

### 14.4 شروط پیش از بستن کامل gate
- پیش از نصب trigger روی دیتابیس واقعی، audit read-only باید تمام ردیف‌های موجود را از نظر mismatch شرکت بررسی کند؛ trigger جدید دادهٔ ناسازگار موجود را خودبه‌خود اصلاح نمی‌کند.
- DDL باید idempotent باشد (`DROP/CREATE` کنترل‌شده یا `CREATE TRIGGER IF NOT EXISTS` با versioning دقیق) و در migration مستقل/additive قرار گیرد.
- تست باید INSERT ناسازگار، UPDATE ناسازگار، تغییر هویت والد پس از ایجاد Fact، و حالت معتبر را پوشش دهد.
- تست trigger باید با SQLite واقعی اجرا شود. تست FKهای معمولی باید روی هر connection تست نیز صریحاً `PRAGMA foreign_keys=ON` داشته باشد؛ در غیر این صورت تست ممکن است constraintهای FK را بی‌اثر اجرا کند.
- هیچ‌یک از این triggerها نباید قبل از ممیزی داده و طراحی migration به جداول legacy اعمال شود.

**نتیجه Gate 6:** انتخاب راهکار در سطح طراحی انجام شد: Trigger + Service Validation برای `financial_facts`، بدون denormalized company_id. Gate از نظر انتخاب معماری قابل بستن است، اما پیاده‌سازی، DDL، migration، audit دیتابیس مقصد و تست‌های پذیرش همچنان باز و غیرمجاز هستند تا مجوز مرحلهٔ اجرا صادر شود. هیچ کد، ORM، schema، migration، دیتابیس یا تستی تغییر نکرد/اجرا نشد.


## 15. بررسی Gate 7 — کفایت Provenance ساختاری و معنایی — 2026-11-18

### 15.1 شواهد بررسی‌شده
- `DB-DES-008` ساختار فیزیکی Template را با شناسه‌های پایدار `template_layout_node`، `template_column_slot`، Header binding و extraction span پیشنهاد می‌کند. مختصات A1 فقط locator است؛ هویت معنایی نیست.
- `DB-DES-014` قرارداد معنایی را تکمیل می‌کند: معنای Fact در تقاطع row-axis path و column Header path تعیین می‌شود. Mapping باید به TemplateVersion، layout node، Header definition/path، ColumnSlot، row-axis path، Metric، Dimension، دوره و temporal/value semantics مقید باشد. هیچ column به‌تنهایی Metric نیست و هیچ row label به‌تنهایی در همهٔ جدول‌ها معنای ثابت ندارد.
- Excel Reader DTO فعلی `CellRef`، `RowObservation`، `ColumnObservation`، `TableObservation` و Header fragmentهای چندسطری/ادغام‌شده را به‌صورت immutable observation نگه می‌دارد. این DTOها مختصات و روابط مشاهده‌شده را ثبت می‌کنند، اما stable template IDs یا semantic mapping IDs تولید نمی‌کنند؛ این جداسازی با نقش read-only Reader سازگار است.
- مدل legacy `normalized_financial_fact_inputs` فقط پل میان NormalizedFact و RawFact/MappingDecision است و برای قرارداد جدید نباید به‌عنوان طرح فیزیکی مرجع استفاده شود.

### 15.2 کفایت ساختار پیشنهادی DB-DES-009
فیلدهای پیشنهادی `financial_fact_provenance`:
- `fact_id`
- `input_role`
- `template_node_id`
- `column_slot_id` در موارد مرتبط
- `semantic_mapping_id` یا مرجع immutable معادل
- `source_locator` اختیاری و صرفاً تشخیصی

این ساختار **از نظر منطقی کفایت می‌کند، مشروط به اینکه** `semantic_mapping_id` به یک mapping نسخه‌دار و دقیق اشاره کند که row-axis path کامل، Header path کامل، context جدول/زیرجدول، معنای Metric/Dimension، period و temporal basis، واحد/مبنای اندازه‌گیری و value semantics را در scope همان TemplateVersion و interpretation standard مشخص کند. در این صورت نیازی به ذخیرهٔ دائمی row index یا cell coordinate روی هر Fact نیست؛ semantic mapping هویت معنایی را اثبات می‌کند و template node/column slot هویت ساختاری را.

برای Provenance:
- Fact مستقیم: یک ردیف provenance با `input_role=DIRECT`.
- Fact دارای چند observation ورودی: یک ردیف برای هر منبع مستقل، با نقش مصوب همان ورودی (مانند COMPONENT/TOTAL/SUBTOTAL)؛ تمام ردیف‌ها به یک Fact متصل می‌شوند.
- هر ردیف provenance باید به ساختار و mapping دقیق همان ReportVersion و نسخه‌های Template/Interpretation متصل باشد.
- مختصات سلول/محدوده می‌تواند برای عیب‌یابی موقت ثبت شود، اما نه شرط اعتبار Fact است و نه هویت پایدار آن.
- raw cell value، raw row، workbook archive و legacy raw_fact_id/mapping_decision_id در این رابطه وارد نمی‌شوند.

### 15.3 شکاف فیزیکی حل‌نشده
DB-DES-014 قرارداد منطقی row-axis path و SemanticMappingRule را تعریف کرده، اما physical schema کامل برای ذخیرهٔ سلسله‌مراتب row-axis و mappingهای نسخه‌دار هنوز طراحی/تصویب نشده است. DB-DES-008 نیز عمدتاً layout node، range، Header binding، ColumnSlot و extraction span را تعریف می‌کند و به‌تنهایی row-axis semantic identity را کامل نمی‌کند.

بنابراین `semantic_mapping_id` فقط زمانی یک مرجع کافی است که جدول/مدل SemanticMapping واقعاً کل row-axis path و Header path را به‌شکل immutable و قابل اعتبارسنجی نگه دارد؛ یک شناسه به جدول mapping ناقص یا mapping متکی بر متن آزاد، این شرط را برآورده نمی‌کند.

همچنین پیش از physical design باید اثبات شود که برای چند ورودی یک Fact، ترکیب `fact_id + structural source identity + input_role` جلوی duplicate link را می‌گیرد و هر منبع متمایز را بدون ابهام حفظ می‌کند. اگر دو ورودی متمایز بتوانند دقیقاً همین هویت را داشته باشند، باید identity تکمیلیِ نسخه‌دار تعریف شود؛ نه اینکه مختصات سلول به‌صورت پیش‌فرض به کلید دائمی تبدیل شود.

### 15.4 تصمیم و وضعیت Gate 7
1. الگوی یک ردیف provenance برای هر منبع ورودی مستقل و چند ردیف برای Fact چندمنبعی تأیید طراحی می‌شود.
2. `template_node_id` و `column_slot_id` هویت ساختاری را می‌دهند؛ `semantic_mapping_id` باید هویت کامل row/column semantic intersection را ثابت کند.
3. ذخیرهٔ دائمی مختصات دقیق سلول یا raw cell data الزامی نیست.
4. physical schema مربوط به row-axis و SemanticMapping باید پیش از ORM/Migration طراحی و با یک نمونهٔ واقعی direct و یک نمونهٔ multi-input اثبات شود.

**نتیجه:** Gate 7 در سطح قرارداد منطقی تا حد زیادی حل شده، اما از نظر physical provenance **PARTIAL / OPEN** می‌ماند تا مدل نسخه‌دار row-axis و semantic mapping و مثال‌های پذیرش مشخص شوند. هیچ کد، ORM، schema، migration، دیتابیس یا تستی تغییر نکرد/اجرا نشد.


## 16. بررسی Gate 8 — کفایت یک TemplateVersion و یک Interpretation Bundle برای هر ReportVersion — 2026-11-18

### 16.1 زنجیرهٔ هویت
- هر `ReportVersion` به دقیقاً یک `Report` متصل است.
- هر `Report` یک `company_id` و یک `report_type` دارد؛ بنابراین هر نسخه از یک شرکت و یک خانواده/نوع گزارش به ارث می‌برد.
- Template در DB-DES-008 در scope شرکت + report type تعریف می‌شود و TemplateVersion تمام ساختار workbook را پوشش می‌دهد: worksheetها، parent tableها، sub-tableها، Headerها، column slotها و extraction spanها. Template به یک جدول منفرد محدود نیست.
- شرکت در دامنهٔ فعلی به یک Industry تعلق دارد؛ بنابراین استاندارد تفسیر می‌تواند در scope شرکت/industry + report family بسته‌بندی شود.
- DB-DES-014 صریحاً می‌خواهد هر ReportVersion پذیرفته‌شده در Excel pipeline دقیقاً یک interpretation-standard version داشته باشد؛ آن bundle می‌تواند به semantic mapping versionهای متعدد و مرتبط با TemplateVersion ارجاع دهد.

### 16.2 آزمون مفهومی سناریوها
- وجود چند worksheet، چند table/sub-table، چند Metric، چند Dimension یا چند FinancialPeriod در یک workbook، به‌تنهایی نیاز به چند TemplateVersion یا چند Interpretation Bundle ایجاد نمی‌کند؛ یک TemplateVersion تمام layout همان workbook و یک bundle تمام mapping ruleهای مصوب آن report family را پوشش می‌دهد.
- مقادیر comparative و primary در دوره‌های مختلف همچنان زیر همان ReportVersion منتشرکننده قرار می‌گیرند؛ تفاوت دوره و نقش زمانی در mapping/fact است، نه در هویت TemplateVersion.
- یک Fact چندمنبعی می‌تواند چند provenance row داشته باشد؛ این امر نیز به معنی چند interpretation bundle نیست، مشروط بر اینکه تمام ورودی‌ها تحت همان نسخهٔ استاندارد و template تفسیر شوند.
- اگر یک workbook واقعاً دو report family مستقل یا دو ساختار ناسازگار را در یک واحد انتشار ترکیب کند، نباید برای یک ReportVersion چند template/standard را بی‌قاعده مخلوط کرد. ابتدا باید identity/report-family آن ورودی تعیین شود؛ در V1 چنین ورودی‌ای تا زمان تعریف قرارداد مشخص باید reject/quarantine شود یا به واحدهای گزارش مستقل تقسیم شود، نه اینکه یک ReportVersion چند bundle بگیرد.
- تغییر Template یا Interpretation Bundle در بازپردازش همان ReportVersion، نسخهٔ جدیدی از همان انتشار محسوب نمی‌شود و نباید بی‌صدا روی نسخهٔ پذیرفته‌شده overwrite شود؛ reprocessing/reclassification باید مسیر کنترل‌شده و audit trail مستقل داشته باشد.

### 16.3 تصمیم طراحی
برای V1، هر ReportVersion دقیقاً:
1. به یک Report و در نتیجه یک Company و یک ReportType تعلق دارد؛
2. به یک TemplateVersion که کل workbook را پوشش می‌دهد bind می‌شود؛
3. به یک InterpretationStandardVersion واحد bind می‌شود؛ این bundle می‌تواند مجموعه‌ای از semantic mapping versionهای متعدد را در خود ارجاع دهد؛
4. تمام FinancialFactها و provenanceهای آن نسخه باید با همین دو binding سازگار باشند.

یک workbook چندجدولی/چنددوره‌ای دلیل کافی برای چند binding نیست. چند binding فقط در صورتی قابل طرح است که بعداً شواهد واقعی از یک واحد انتشار با چند report family مستقل ارائه شود؛ چنین موردی در scope فعلی تثبیت نشده است.

**نتیجه Gate 8:** فرض یک TemplateVersion + یک Interpretation Bundle برای هر ReportVersion در scope فعلی پذیرفته می‌شود و gate در سطح logical design بسته است. Physical schema باید bindingهای NOT NULL/immutable و ارجاع bundle به mapping versionهای مربوط را enforce کند. ReportType catalog و جزئیات physical bundle هنوز باید در gateهای catalog/implementation طراحی شوند. هیچ کد، ORM، schema، migration، دیتابیس یا تستی تغییر نکرد/اجرا نشد.


## 17. بررسی Gate 1 — تعریف دقیق Interpretation Standard Bundle — 2026-11-18

### 17.1 مرزبندی نسخه‌ها
- `TemplateVersion` فقط ساختار فیزیکی workbook را مشخص می‌کند: worksheet، table/sub-table، Header ranges/bindings، ColumnSlot و extraction spans.
- `InterpretationStandardVersion` معنای مالی ساختار را مشخص می‌کند؛ یعنی قواعدی که مشاهدهٔ row/column را به Metric، Dimension، FinancialPeriod، temporal basis، unit/measurement basis و value state تبدیل می‌کنند.
- نسخهٔ Reader/adapter، profile اجرا، DTO schema و پردازش عملیاتی متعلق به `IngestionRun`/operational provenance هستند؛ نباید با نسخهٔ معنایی استاندارد یکی شوند.
- source fingerprint، CODAL source revision و publication metadata در ReportVersion/source identity قرار می‌گیرند؛ بخشی از Interpretation Standard نیستند.
- FinancialMetric identity کاتالوگ پایدار است؛ استاندارد به Metricهای مصوب ارجاع می‌دهد و نباید تعریف Metric را در خود کپی یا بی‌صدا بازنویسی کند.

### 17.2 اجزای الزامی Interpretation Standard Bundle
یک Bundle نسخه‌دار باید اجزای زیر را به‌صورت immutable یا با reference نسخه‌دار در بر بگیرد:
1. **Scope:** دامنهٔ report family/type و Industry شرکت، با اتصال به TemplateVersion دقیق؛ شرکت در V1 یک Industry دارد.
2. **Semantic mapping rules:** نگاشت کامل row-axis path + Header path + layout node/ColumnSlot به Metric و Dimensionهای مصوب؛ یک mapping باید دقیقاً یک معنا داشته باشد.
3. **Temporal interpretation:** قواعد تبدیل Header/context به FinancialPeriod واقعی جلالی، temporal kind، نقش PRIMARY/COMPARATIVE/UNKNOWN و duration_basis برای Factهای DURATION؛ قواعد باید با DB-DES-003/011 همسو باشند و از عنوان گزارش/ترتیب ستون/شماره فصل به‌تنهایی دوره یا YTD حدس نزنند.
4. **Dimension interpretation:** شناسه و نسخهٔ scope/allowed values و قواعد استخراج Dimensionهایی که واقعاً هویت اقتصادی مقدار را تغییر می‌دهند؛ dimension catalog می‌تواند مستقل version شود اما Bundle باید نسخهٔ دقیق مورد استفاده را pin کند.
5. **Unit and measurement semantics:** قواعد تشخیص/اعتبارسنجی source unit، currency، scale و measurement basis و هر تبدیل صریحاً مجاز؛ تبدیل ضمنی یا rescaling مجاز نیست.
6. **Value-state rules:** قواعد تشخیص REPORTED_VALUE، REPORTED_NULL و ZERO_FALLBACK و سیاست blank/zero مختص template/report family؛ ZERO_FALLBACK فقط در دامنهٔ استثنای مصوب قابل استفاده است.
7. **Controlled source-label/header aliases:** aliasها و نرمال‌سازی‌های معنایی مصوب، با scope و نسخه؛ تطبیق fuzzy یا انتقال خودکار دیکشنری یک صنعت به صنعت دیگر ممنوع است.
8. **Approval/immutability metadata:** شناسه، شماره نسخه، وضعیت DRAFT/APPROVED/RETIRED، زمان/مرجع تأیید و تاریخچهٔ نسخه‌ها؛ Bundle مورد استفادهٔ Factهای پذیرفته‌شده نباید ویرایش درجا شود.

Bundle باید مجموعه‌ای از rule/version referenceها باشد، نه یک سند متنی یا یک نسخهٔ واحد برای تمام mappingهای مستقل. چندین SemanticMappingRule و چند catalog version می‌توانند درون یک InterpretationStandardVersion بسته‌بندی شوند؛ ReportVersion همچنان فقط یک Bundle را reference می‌کند.

### 17.3 Scope و هویت فیزیکی پیشنهادی
با توجه به اینکه Template در DB-DES-008 در scope یک Company + ReportType تعریف می‌شود و هر TemplateVersion تمام layout همان workbook را پوشش می‌دهد، پیشنهاد می‌شود InterpretationStandardVersion به **یک TemplateVersion دقیق** مقید باشد:
- هویت نسخه: `interpretation_standard_version_id` به‌عنوان PK و `version_number` در scope همان `template_version_id`.
- قید یکتا: `(template_version_id, version_number)`.
- Bundle شامل mapping/rule versionهای سازگار با همان TemplateVersion است.
- ReportVersion هم `template_version_id` و هم `interpretation_standard_version_id` را نگه می‌دارد؛ composite FK یا trigger باید ثابت کند TemplateVersion ارجاع‌شده توسط Bundle دقیقاً همان TemplateVersion متصل به ReportVersion است.
- Company، Industry و ReportType از زنجیرهٔ TemplateVersion → Template → Company/ReportType قابل اعتبارسنجی‌اند؛ از تکرار بی‌دلیل این scope fields در هر Fact پرهیز شود.
- تغییر layout، TemplateVersion جدید می‌سازد و Bundle سازگار جدید لازم دارد. تغییر معنای mapping/temporal/unit/value/alias بدون تغییر layout نیز InterpretationStandardVersion جدید می‌سازد.

### 17.4 Scope خاص دیکشنری‌ها
سند معماری، Header dictionary فعلی را فقط برای periodic reports صنعت بانک تأیید کرده است. این دیکشنری به‌تنهایی جایگزین Metric-level semantic mapping نیست و نباید به شرکت‌ها/صنایع دیگر تعمیم یابد. Bundle هر Template فقط ruleها و aliasهایی را می‌تواند فعال کند که برای همان Industry + ReportType و شواهد همان Template تأیید شده‌اند.

### 17.5 نتیجه Gate 1
**تصمیم طراحی:** InterpretationStandardVersion یک immutable bundle متصل به یک TemplateVersion است که semantic mapping، temporal interpretation، dimension references، unit/value-state rules و alias/normalization references را با نسخهٔ دقیق pin می‌کند. Reader/adapter version و source revision از آن جدا می‌مانند.

این تعریف، محتوای منطقی Bundle و scope آن را مشخص می‌کند؛ طراحی relational جزئی جدول‌های component/reference، workflow تأیید و قیدهای سازگاری ReportVersion هنوز باید در physical schema نهایی شود.

**وضعیت Gate 1:** در سطح logical definition بسته شد؛ physical catalog/bundle schema و approval workflow باز هستند. هیچ کد، ORM، schema، migration، دیتابیس یا تستی تغییر نکرد/اجرا نشد.


## 18. بررسی Gate 2 — Scope و Versioning کاتالوگ Dimension — 2026-11-18

### 18.1 مرز مفهومی Dimension
- Dimension فقط وقتی ثبت می‌شود که یک محور مصوب، هویت اقتصادی یک observation را از observation دیگر جدا کند؛ مانند محصول/گروه محصول یا نوع مشتری/سپرده، در صورتی که در استاندارد همان گزارش تأیید شده باشد.
- عنوان ردیف، نام جدول، نام worksheet، ستون، واحد، ارز، دوره، temporal basis و report type به‌طور خودکار Dimension نیستند. این‌ها به‌ترتیب ممکن است ساختار، Metric، unit/currency، period یا metadata باشند.
- اگر دو ردیف به دو Metric مستقل تعلق دارند، نباید صرفاً برای جا دادن آن‌ها در یک Metric به Dimension تبدیل شوند. اگر یک Metric واحد برای چند گروه اقتصادی گزارش شده، Dimension فقط با mapping مصوب ایجاد می‌شود.
- Dimension نباید برای پنهان کردن تکرار مبهم یا حل collision ناشی از mapping ناقص ساخته شود.

### 18.2 تصمیم دربارهٔ Scope
**تعریف Dimension به‌صورت کاتالوگ مشترک و global نگهداری شود؛ کاربرد و دامنهٔ مجاز آن در InterpretationStandardVersion تعیین شود.**
- یک Dimension code جهانی و پایدار دارد، اما global بودن شناسه به معنی قابل‌استفاده بودن آن در همهٔ صنایع/گزارش‌ها نیست.
- هر Interpretation Bundle تعیین می‌کند کدام Dimension برای کدام report family، table/node، Metric و context قابل استفاده است و کدام memberها مجازند.
- Dimension concept فقط زمانی بین صنایع مشترک است که معنای اقتصادی آن واقعاً یکسان باشد. اصطلاحات کلی و مبهم مانند SEGMENT نباید بدون تعریف دقیق مشترک استفاده شوند؛ در صورت تفاوت معنا، Dimension codeهای مستقل تعریف شوند.
- Dimension value/member نیز شناسهٔ پایدار global دارد. Memberهای مشترک با معنای یکسان می‌توانند در چند Bundle reuse شوند؛ memberهای company/industry/report-family-specific با شناسهٔ مستقل ساخته می‌شوند و فقط از طریق Bundleهای مجاز قابل استفاده‌اند. از scope polymorphic و مبهم روی خود Fact پرهیز می‌شود.
- نیاز نیست از ابتدا Dimensionها یا valueهای همهٔ صنایع/شرکت‌ها ساخته شوند؛ کاتالوگ به‌صورت incremental و فقط بر اساس شواهد workbook و نیاز استاندارد توسعه می‌یابد.

### 18.3 هویت و Versioning
1. `dimension_code` و هویت معنایی Dimension پس از approval immutable هستند؛ تغییر واقعی مفهوم، Dimension جدید می‌خواهد.
2. هر member با `dimension_id + stable value_code` هویت می‌گیرد؛ تغییر معنای اقتصادی member، member جدید می‌خواهد، نه ویرایش درجا یا reuse کد قدیمی.
3. تغییر صرف display label یا alias می‌تواند در نسخهٔ جدید InterpretationStandard/alias mapping ثبت شود؛ label متنی به‌تنهایی هویت member نیست.
4. retired member حذف نمی‌شود و ID آن reuse نمی‌شود. Bundleهای تاریخی همچنان می‌توانند آن را reference کنند؛ Bundle جدید استفاده از آن را فقط در صورت مجاز بودن صریح ادامه می‌دهد.
5. تغییر allowed-value scope، alias، normalization یا ruleهای applicability باید در InterpretationStandardVersion جدید pin شود؛ این تغییر نباید معنی Facts پذیرفته‌شدهٔ قبلی را بازنویسی کند.
6. DimensionSet با ترکیب canonical و مرتب‌شدهٔ member identityها ساخته می‌شود؛ display text، ترتیب ورود یا worksheet coordinate در canonical key دخالت ندارند. برای Fact بدون Dimension یک empty set یکتا استفاده می‌شود.
7. در V1، هر Dimension در یک DimensionSet حداکثر یک member دارد، مگر اینکه یک استاندارد مشخص و مصوب خلاف آن را لازم بداند؛ member تکراری برای یک Dimension در یک set رد می‌شود.

### 18.4 قیدهای کاربرد و عدم‌تداخل
- Interpretation Bundle باید مشخص کند Dimension روی چه Metricها و contextهایی قابل استفاده است؛ صرف وجود Dimension در global catalog مجوز استفاده نیست.
- اگر یک مقدار بدون Dimension و با Dimensionهای مختلف گزارش شده، این دو observation فقط وقتی جداگانه پذیرفته می‌شوند که ساختار و استاندارد آن تمایز اقتصادی را اثبات کنند.
- Dimension برای تفکیک comparative/current period، YTD/standalone، source version، audit/restatement، unit/currency یا table position استفاده نمی‌شود؛ این‌ها هویت/ویژگی‌های مستقل خود را دارند.
- اگر یک Dimension یا member هنوز تعریف/تأیید نشده باشد، سیستم نباید آن را از متن مشابه حدس بزند یا به OTHER_* تبدیل کند؛ ورودی in-scope مبهم رد/قرنطینه می‌شود.

### 18.5 نتیجه Gate 2
**تصمیم طراحی:** Dimension definitions و member identities کاتالوگ global و پایدار دارند؛ scope کاربرد و allowed values در InterpretationStandardVersion محدود و نسخه‌دار می‌شود. Memberهای مختص شرکت/صنعت/خانوادهٔ گزارش شناسهٔ مستقل می‌گیرند و فقط از Bundleهای مجاز قابل دسترسی‌اند. بازنشستگی به معنی حذف نیست و تغییر معنا نیازمند identity جدید است.

Physical schema دقیق scope/allowed-value relations، approval workflow و canonical DimensionSet serialization هنوز باید طراحی شود. هیچ catalog یا Dimension واقعی از روی نمونه‌های ناقص فعلی به‌صورت production ساخته نمی‌شود.

**وضعیت Gate 2:** در سطح logical scope/versioning بسته شد؛ physical schema و approval workflow باز هستند. هیچ کد، ORM، schema، migration، دیتابیس یا تستی تغییر نکرد/اجرا نشد.


## 19. تطبیق Gate 3 با تصمیم پذیرفته‌شدهٔ DB-DES-011 — Temporal Basis در سطح Fact — 2026-11-18

بازخوانی DB-DES-011 و DB-AUD-016 نشان می‌دهد مالکیت temporal basis قبلاً به‌صورت هماهنگ در Architecture V1.3، DB-DES-003، DB-DES-009، DB-DES-010 و DB-DES-011 حل شده است؛ این gate نباید دوباره به‌عنوان تصمیم باز مطرح شود.

**قاعدهٔ قطعی طراحی:**
- FinancialPeriod فقط هویت بازه/لحظهٔ واقعی را نگه می‌دارد: شرکت، INSTANT/DURATION و تاریخ‌های دقیق جلالی.
- `duration_basis` متعلق به هر FinancialFact از نوع DURATION است و در موارد قابل‌اعمال باید صریحاً `YTD` یا `STANDALONE` باشد.
- برای INSTANT، duration_basis برابر NULL/NOT_APPLICABLE است؛ FALSE یا STANDALONE ساختگی ثبت نمی‌شود.
- YTD از ابتدای واقعی سال مالی شرکت تا پایان دوره است؛ سال مالی در دامنهٔ پروژه ۱۲ ماه متوالی دارد، اما ماه شروع آن نباید بدون مدرک به ماه ۱ فرض شود.
- Standalone فقط وقتی Fact منبع است که منبع آن را گزارش کرده باشد؛ تفاضل YTD برای ساخت standalone فقط محاسبهٔ runtime است و persist نمی‌شود.
- TTM دورهٔ منبع نیست و runtime-only باقی می‌ماند.
- Metric definition/binding باید temporal kindهای مجاز و basisهای مجاز/الزامی خود را مشخص کند. Stock با INSTANT و Flow با DURATION سازگار می‌شود؛ Rate/Ratio طبق معنای منبع تعیین می‌شود و default عمومی ندارد.
- دوره و basis نامشخص یا متعارض، پذیرش کل واحد ingestion را متوقف می‌کند؛ هیچ دوره یا YTD حدس زده نمی‌شود.

**باقی‌ماندهٔ فنی، نه ابهام مالکیت:**
1. physical schema باید قید کند duration_basis برای INSTANT فقط NULL و برای DURATIONهای نیازمند basis فقط YTD/STANDALONE باشد؛ applicability نهایی با Metric binding اعتبارسنجی شود.
2. `months_length` برای INSTANT صفر است؛ برای DURATION فقط طول دقیق ماه تقویمی ثبت می‌شود و در بازهٔ نامنظم می‌تواند NULL باشد، مشروط به شواهد V1 و پشتیبانی query.
3. منبع authoritative تاریخ شروع سال مالی هر شرکت و fiscal-calendar lifecycle باید از شواهد/تنظیمات مصوب تعیین شود. سال مالی ۱۲ ماهه است، اما start month ممکن است شرکت‌به‌شرکت متفاوت باشد.
4. نمونهٔ workbook دورهٔ بعد و adversarial tests در مرحلهٔ implementation لازم‌اند؛ این سند ادعای اجرای آن‌ها را ندارد.

**نتیجه Gate 3:** مالکیت fact-level `duration_basis` قبلاً ACCEPTED و اسناد هماهنگ شده‌اند؛ Gate 3 در سطح logical ownership بسته است. physical constraints، metric applicability، fiscal-calendar evidence و تست‌ها همچنان implementation gates هستند. هیچ کد، ORM، schema، migration، دیتابیس یا تستی تغییر نکرد/اجرا نشد.


## 20. بررسی Gate 4 — CODAL Source Revision Identity — 2026-11-18

### 20.1 شواهد واقعی کد فعلی
- `Report` فعلی `codal_tracking_id` و `source_url` دارد؛ اولی در سطح Report unique است.
- `ReportVersion` فعلی `publication_datetime`، `version_number`، `is_restated` و `supersedes_version_id` دارد، اما source-issued revision key و source content fingerprint ندارد.
- writer فعلی CODAL برای replay نسخه از `(codal_tracking_id, publication_datetime)` استفاده می‌کند. این قرارداد legacy است و تست موجود نسخه‌های دارای publication_datetime متفاوت را نشان می‌دهد؛ اما منبع metadata مستقل برای revision را اثبات نمی‌کند و payload متعارض با همان identity را نیز guard نمی‌کند.
- `AcquiredSource` در مسیر PDF دارای `source_url`، `codal_tracking_id`، `content_sha256` و `source_identity` است. در local acquisition، source_identity مسیر فایل است و در URL acquisition، URL؛ هیچ‌یک به‌تنهایی source-issued revision identity نیست. Hash فعلاً فقط در acquisition محاسبه می‌شود و به ReportVersion persist نمی‌شود.
- `CodalExtractionResult`، `codal_tracking_id` و `publication_datetime` را به‌عنوان پارامتر ورودی دریافت/منتقل می‌کند؛ در این مسیر استخراج‌شده از metadata رسمی CODAL به‌صورت مستقل اثبات نشده‌اند.
- Excel `SourceArtifactObservation` فعلی `source_ref`، `file_name`، `format`، `sha256` و `byte_length` را مشاهده می‌کند؛ اما CODAL letter/revision identity و source publication datetime در آن وجود ندارد. Reader فعلی read-only است و این داده‌ها را از API CODAL resolve نمی‌کند.

### 20.2 تفکیک سه هویت
1. **Report identity:** هویت پایدار جریان گزارش شرکت/ReportType؛ CODAL tracking identifier می‌تواند بخشی از آن باشد، مشروط بر تأیید معنای واقعی فیلد در منبع.
2. **ReportVersion/source revision identity:** شناسهٔ یک انتشار یا اصلاح مشخص از همان Report که باید از metadata رسمی منبع یا composite key اثبات‌شده به‌دست آید.
3. **Source artifact fingerprint:** SHA-256 و byte length برای تشخیص یکسان/متفاوت بودن bytes فایل؛ fingerprint ابزار integrity/replay conflict است، نه جایگزین source revision identity.

Filename، local path، download URL، ingestion timestamp یا SHA-256 به‌تنهایی source revision key نیستند. publication datetime نیز باید زمان انتشار منبع باشد، نه زمان دانلود/پردازش.

### 20.3 قرارداد پذیرش پیشنهادی
- اگر CODAL یک شناسهٔ رسمی و پایدار برای letter/revision منتشر می‌کند، همان شناسه با scope مناسب در ReportVersion ذخیره شود؛ نام فیلد منبع تا زمان مشاهدهٔ payload واقعی قطعی نشود.
- اگر منبع شناسهٔ revision مستقل ندارد، فقط پس از بررسی payload واقعی و اثبات یکتایی/معنای آن می‌توان composite key مانند `(codal_tracking_id, source_publication_datetime)` را پذیرفت. این fallback هنوز برای مسیر Excel تأیید نشده است.
- یک ReportVersion پذیرفته‌شده باید source revision key و artifact fingerprint را با هم نگه دارد.
- همان source revision key + همان fingerprint = replay بدون تغییر.
- همان source revision key + fingerprint متفاوت = hard conflict/quarantine؛ نه overwrite و نه ساخت نسخهٔ جدید بدون شواهد اینکه منبع واقعاً revision جدیدی منتشر کرده است.
- source revision key جدید و معتبر = ReportVersion جدید؛ نسخهٔ قبلی و facts/provenance آن حفظ می‌شوند.
- اگر source identity یا source publication datetime لازم ناموجود/مبهم باشد، ingestion باید fail closed کند؛ از hash یا زمان ingestion برای پر کردن آن استفاده نشود.

### 20.4 شکاف شواهد و اقدام لازم
در repository فعلی، CODAL API response/metadata contract برای Excel acquisition وجود ندارد؛ مسیر acquisition بررسی‌شده PDF-only است و Excel Reader فقط fingerprint فایل را می‌گیرد. بنابراین هنوز نمی‌توان نام فیلدهای واقعی CODAL، scope یکتایی آن‌ها یا رفتارشان در correction/restatement را تعیین کرد.

برای بستن این gate باید metadata واقعی یک یا چند گزارش Excel از CODAL (یا پاسخ رسمی endpoint/download manifest که فایل از آن دریافت می‌شود) بررسی شود؛ حداقل یک گزارش اصلی و یک نسخهٔ اصلاحی/بازانتشارشده لازم است تا تفاوت Report identity، revision identity، publication time و file fingerprint قابل مشاهده باشد. اگر نمونهٔ اصلاحی در دسترس نیست، gate تا دریافت شواهد باز می‌ماند.

**نتیجه Gate 4:** قرارداد منطقی تفکیک Report identity، source revision identity و artifact fingerprint تعیین شد؛ اما source-issued key و metadata واقعی مسیر Excel هنوز اثبات نشده است. Gate 4 **OPEN / EVIDENCE BLOCKED** است. هیچ کد، ORM، schema، migration، دیتابیس یا تستی تغییر نکرد/اجرا نشد.


## 21. تطبیق Gateهای 9 و 10 با ممیزی‌های تکمیل‌شده — 2026-11-18

### Gate 9 — Normalized/Derived consumer inventory
این gate قبلاً در DB-AUD-014 / Master §8.50 انجام شده است:
- تنها reader مستقیم runtime/production برای `NormalizedFinancialFact`، Stage 5 از طریق `src/forecast/queries.py` است.
- writer تولیدی برای `NormalizedFinancialFact` در branch بررسی‌شده پیدا نشد؛ CODAL فعلی فقط RawFinancialFact می‌نویسد و Excel canonical writer هنوز وجود ندارد.
- `NormalizedFinancialFactInput` و جدول‌های Derived reader/writer تولیدی ندارند؛ صرفاً مدل/metadata/migration و تست‌های legacy به آن‌ها ارجاع می‌دهند.
- Stage 5 consumer و تست‌های مربوط نباید به‌علت خالی بودن DB حذف شوند؛ در انتقال آینده باید PIT، ReportVersion selection، Dimension، provenance و رفتار عددی حفظ شود.
- DB-AUD-015 / Master §8.52 ممیزی دیتابیس محلی را تکمیل کرد: چهار جدول Normalized/Derived در snapshot محلی صفر ردیف داشتند؛ linkage/reference و duplicate groups بررسی‌شده صفر و foreign_key_check بدون violation بود؛ 505 RawFinancialFact حفظ شدند.

**نتیجه Gate 9:** source consumer inventory برای branch بررسی‌شده COMPLETE و local snapshot linkage COMPLETE است. وضعیت محیط‌های دیگر، backupها و consumerهای خارجی اثبات نشده است. این gate مانع طراحی additive مقصد جدید نیست، اما حذف legacy tables یا مهاجرت destructive را مجاز نمی‌کند.

### Gate 10 — Migration 9 lineage reconciliation
این gate با DB-AUD-010 و Master §8.64 فقط تا حد آثار قابل‌مشاهدهٔ دیتابیس محلی پیش رفته است:
- implementation اصلی Migration 9 در repository/runner پیدا نشد؛ runner فعلی تا Migration 8 است.
- آثار قابل‌مشاهدهٔ local DB cleanup شد: دو ستون اضافه و ledger row نسخه 9 حذف شدند، 505 RawFinancialFact حفظ شدند و audit پس از cleanup موفق بود.
- backup محلی قبل از cleanup در مسیر ثبت‌شدهٔ Master §8.64 نگهداری شده است.
- چون source implementation و provenance تاریخی Migration 9 در دسترس نیست، side effectهای تاریخی ناشناخته قابل نفی نیستند.

**نتیجه Gate 10:** local visible-state reconciliation COMPLETE؛ historical source/side-effect reconciliation و target-environment/backup verification همچنان PARTIAL / OPEN هستند. Migration 9 جایگزین ساخته نمی‌شود و برای ادامهٔ کار، دوباره‌سازی migration یا تکرار cleanup محلی لازم نیست.

**اثر بر DB-DES-009:** additive design و توسعهٔ جدول جدید `financial_facts` می‌تواند در سطح طراحی ادامه یابد؛ هیچ حذف/بازنویسی legacy، backfill خودکار یا migration مخرب تا زمان مجوز مستقل و audit محیط مقصد مجاز نیست. هیچ کد، ORM، schema، migration، دیتابیس یا تستی تغییر نکرد/اجرا نشد.


## 22. تکمیل پیشنهاد فیزیکی Row-Axis برای بستن Gate 7 — 2026-11-18

### 22.1 شکاف ساختاری
- DB-DES-008 ساختار Template را برای layout node، Header binding، ColumnSlot و extraction span تعریف می‌کند؛ اما entity فیزیکی متناظری برای سلسله‌مراتب row-axis ندارد.
- DB-DES-014 برای هر semantic mapping، row-axis path کامل و ordered Header path را لازم می‌داند؛ mapping در تقاطع این دو محور resolve می‌شود.
- DTO فعلی Excel، `RowObservation` را با `row_index`، `label_fragments`، `parent_row_index` و `outline_level` ثبت می‌کند. این داده برای ساخت observation موقت کافی است، ولی row-axis identity پایدار تولید نمی‌کند؛ Reader نباید مسئول mapping معنایی باشد.

### 22.2 پیشنهاد حداقلی مدل فیزیکی
**الف) `template_row_axis_node`**
- `row_axis_node_id` PK
- `template_version_id` و `layout_node_id` برای scope دقیق
- `parent_row_axis_node_id` self-FK برای حفظ سلسله‌مراتب
- `node_code` پایدار در همان layout node
- `node_kind`: SECTION / SUBSECTION / LEAF (controlled)
- `order_index`
- locatorهای اختیاری نمونه، مانند worksheet و source row range؛ فقط برای تطبیق Template، نه هویت Fact

قیدها:
- node باید به یک TemplateVersion و layout node تعلق داشته باشد.
- parent باید در همان TemplateVersion و همان layout node باشد؛ parent cycle ممنوع است.
- node_code در scope layout node یکتا باشد.
- leaf node هویت کامل row-axis path را از طریق زنجیرهٔ parentها نشان می‌دهد؛ تکرار leaf label زیر دو parent متفاوت، دو identity متفاوت خواهد داشت.
- متن خام تمام سلول‌های ردیف ذخیره نمی‌شود. تشخیص label و alias در لایهٔ versioned interpretation/row-label identity انجام می‌شود.

**ب) `semantic_mapping_rule`**
هر rule نسخه‌دار باید حداقل این references را داشته باشد:
- `interpretation_standard_version_id`
- `template_version_id`
- `layout_node_id`
- `row_axis_node_id` (leaf/path identity)
- `column_slot_id` یا slot group مصوب
- `metric_id`
- referenceهای دقیق temporal, dimension, unit/value-semantics rules

قید یکتایی منطقی: یک تقاطع مشخص از InterpretationStandardVersion + row-axis path + ColumnSlot در یک layout node باید حداکثر یک mapping مصوب داشته باشد. صفر mapping یا بیش از یک mapping، شرط reject است. composite FK/trigger باید ثابت کند row node و column slot هر دو متعلق به همان node و TemplateVersion هستند که استاندارد به آن مقید است.

**ج) `financial_fact_provenance`**
پس از تعریف SemanticMappingRule دقیق، `semantic_mapping_rule_id` باید به یک rule مشخص اشاره کند، نه صرفاً به یک نسخهٔ کلی از mapping catalog. در این صورت node/row path/column slot از همان rule قابل بازیابی‌اند و ذخیرهٔ تکراری آن‌ها روی هر provenance row ضروری نیست. ساختار حداقلی پیشنهادی:
- `provenance_id`
- `fact_id`
- `input_role`
- `semantic_mapping_rule_id`
- `source_locator` اختیاری و diagnostic-only

هر ورودی مستقل یک provenance row دارد؛ direct معمولاً یک row و multi-input چند row با roleهای مصوب. اگر در شواهد واقعی چند ورودی متمایز بتوانند به یک mapping rule و یک role یکسان برسند، قبل از implementation باید identity تکمیلی آن ورودی‌ها مشخص شود؛ مختصات سلول به‌صورت پیش‌فرض کلید دائمی نمی‌شود.

### 22.3 قواعد تغییر نسخه و تطبیق
- row-axis nodes بخشی از TemplateVersion immutable هستند. تغییر ساختار، ترتیب یا ancestry ردیف‌ها TemplateVersion جدید می‌خواهد.
- تغییر alias/معنای row label بدون تغییر layout، InterpretationStandardVersion جدید می‌خواهد.
- هر semantic mapping به دقیقاً یک row path و یک column slot/path کامل محدود می‌شود؛ matching صرفاً با متن leaf label کافی نیست.
- row_index/CellRef در WorkbookObservation locator موقت است. در Fact یا Provenance اجباری ذخیره نمی‌شود.
- Header inheritance و extraction-span ownership طبق DB-DES-008 بدون تغییر باقی می‌ماند؛ row-axis hierarchy نیز نباید extraction permission ایجاد کند.
- برای header/row path ناشناخته، duplicate مبهم یا mapping چندگانه، کل واحد ingestion رد می‌شود.

### 22.4 محدودیت شواهد و وضعیت
این مدل physical proposal است، نه ORM authorization. Parsian annotation map فعلی هنوز candidate/provisional است؛ تمام table bounds و row-axis paths production-approved نیستند و workbook مستقل دورهٔ بعد برای drift validation در دسترس این بررسی نبود. پیش از تصویب physical schema باید حداقل یک table با row-axis کامل از دو workbook مستقل، یک direct fact و یک multi-input fact، بدون تکیه بر cell coordinate دائمی، end-to-end مدل‌سازی شود.

**نتیجه Gate 7:** پیشنهاد physical row-axis و semantic intersection اکنون مشخص‌تر شده است؛ اما تا زمان evidence validation و تکمیل مثال‌های direct/multi-input، Gate 7 همچنان **PARTIAL / OPEN** است. هیچ کد، ORM، schema، migration، دیتابیس یا تستی تغییر نکرد/اجرا نشد.


## 23. تکمیل شواهد عمومی CODAL برای Gate 4 و ریسک هویت Report — 2026-11-18

### 23.1 شواهد فنی بیرونی (غیررسمی)
دو مرجع فنی عمومی که ساختار Search API کدال را reverse-engineer کرده‌اند، این فیلدها را در نتیجهٔ جست‌وجوی هر filing نشان می‌دهند:
- `TracingNo`: شناسهٔ عددی یکتای filing.
- `Url`: شامل `LetterSerial`.
- `LetterSerial`: شناسهٔ opaque یکتای هر letter و کلید دسترسی به صفحه و فایل Excel/PDF.
- `PublishDateTime` و `SentDateTime`: metadata زمانی منبع.
- `Title`، `LetterCode`، `HasExcel` و `ExcelUrl`: metadata و دسترسی به artifact.

منابع فنی (غیررسمی و نه قرارداد رسمی منتشرشده از CODAL):
- `https://github.com/amirziveh/codal-skill/blob/master/SKILL.md` — بخش‌های LetterSerial، TracingNo و Letter Response Schema.
- `https://mohsenebrahimyir.github.io/codal-tsetmc/codal.html` — نمونهٔ خروجی Search API و فیلدهای TracingNo/PublishDateTime/Url/ExcelUrl.

این شواهد برای شناسایی candidate fieldها کافی است، اما جایگزین دریافت payload واقعی از endpoint و بررسی یک زوج گزارش اصلی/اصلاحی نیست.

### 23.2 اصلاح و دقیق‌سازی تصمیم source identity
- `LetterSerial` candidate قوی برای `source_revision_key` است، چون هر filing/letter را مشخص می‌کند و مستقیماً برای دریافت Excel استفاده می‌شود.
- `TracingNo` باید به‌عنوان source filing identifier عددی و cross-reference حفظ شود؛ در صورت اثبات one-to-one بودن با LetterSerial، هر دو در ReportVersion نگهداری و متقابلاً validate شوند.
- `PublishDateTime` زمان انتشار منبع است؛ `SentDateTime` نیز در صورت نیاز به‌عنوان metadata جدا حفظ شود. این دو نباید با ingestion timestamp جایگزین شوند.
- SHA-256 همچنان فقط artifact fingerprint است؛ LetterSerial/TracingNo را جایگزین نمی‌کند.
- اصلاحیه/بازانتشار باید با filing identity جدید و رابطهٔ نسخه‌ای/اصلاحی مناسب ثبت شود، اما اینکه CODAL برای correction دقیقاً چه فیلد یا رابطه‌ای منتشر می‌کند هنوز با نمونهٔ واقعی اثبات نشده است.

### 23.3 ریسک مهم در مدل فعلی Report
در ORM فعلی، `Report.codal_tracking_id` unique است و در writer legacy به‌عنوان شناسهٔ پایدار Report برای grouping چند ReportVersion استفاده می‌شود. اما اگر این فیلد در ورودی واقعی همان `TracingNo` باشد، چون TracingNo طبق شواهد فنی برای هر filing یکتا است، دیگر نمی‌تواند شناسهٔ پایدار یک Report stream باشد؛ هر filing جدید ممکن است Report جدا بسازد و version grouping از دست برود.

بنابراین پیش از هر تغییر schema باید semantics دقیق `codal_tracking_id` فعلی روشن شود:
- آیا واقعاً TracingNo یک filing است؟
- آیا یک شناسهٔ دیگری برای Report stream وجود دارد؟
- CODAL چگونه filing اصلاحی را به filing قبلی مرتبط می‌کند؟
- اگر شناسهٔ stream رسمی وجود ندارد، تعریف Report identity باید جداگانه و بر اساس شواهد شرکت/ReportType/period/نوع صورت/تلفیقی-غیرتلفیقی و رابطهٔ اصلاحیه طراحی شود؛ هیچ composite key حدسی در این مرحله پذیرفته نیست.

**نتیجه به‌روزشده Gate 4:** فیلدهای source filing candidate شناسایی شدند و `LetterSerial` به‌عنوان candidate اصلی source revision key توصیه می‌شود؛ اما زوج واقعی original/correction و semantics فعلی `codal_tracking_id` هنوز بررسی نشده‌اند. Gate 4 از EVIDENCE BLOCKED به **PARTIAL / SOURCE-FIELD CANDIDATES IDENTIFIED; REPORT-GROUPING UNVERIFIED** تغییر می‌کند. هیچ کد، ORM، schema، migration، دیتابیس یا تستی تغییر نکرد/اجرا نشد.


## 21. بازبینی تجمیعی آمادگی پیاده‌سازی Gateهای 7 و 8 — 2026-11-19

برای جلوگیری از بررسی تکراری و پراکنده، Gate 7 (Provenance) و Gate 8 (binding نسخهٔ گزارش) به‌صورت یک بسته بازبینی شدند؛ چون هر دو به هویت ساختاری/معنایی واحد ReportVersion وابسته‌اند.

### 21.1 شواهد اجرایی فعلی
- `src/ingestion/excel/reader.py` صریحاً Reader را read-only معرفی می‌کند: ساختار workbook و literal values را مشاهده می‌کند، financial semantics را تفسیر نمی‌کند و persistence ندارد.
- `src/ingestion/excel/dto.py` observationهای immutable شامل CellRef/CellRange، worksheet، Header fragments/axes، RowObservation، ColumnObservation و TableObservation را تعریف می‌کند. این DTOها source locator و ساختار مشاهده‌شده را حمل می‌کنند؛ stable TemplateVersion، row-axis semantic identity، SemanticMapping ID یا InterpretationStandardVersion تولید نمی‌کنند.
- `src/migrations/runner.py` مدل‌های فعلی Report/ReportVersion، Company/Industry، FinancialPeriod، FinancialMetric و مدل‌های legacy را import می‌کند؛ در inventory مدل‌های importشده، مدل‌های TemplateVersion، InterpretationStandardVersion، SemanticMapping یا FinancialFact جدید دیده نشد.
- مسیرهای شناخته‌شدهٔ `src/ingestion/excel` شامل Reader/DTO هستند؛ در مسیرهای مورد بررسی، Excel-to-canonical persistence حاضر نیست. این با DB-AUD-013 هم‌راستاست.
- تلاش برای بازیابی فایل‌های طراحی مرجع DB-DES-008 و DB-DES-014 از مسیرهای حدس‌زده‌شده در `database/reports/` به 404 رسید؛ بنابراین در این گام محتوای کامل آن دو سند مستقلاً بازخوانی نشد و برای آن‌ها فقط به خلاصه/تصمیم‌های ثبت‌شده در این سند و Master Packet تکیه شده است.

### 21.2 نتیجهٔ تجمیعی Gate 7
تصمیم منطقی قبلی پابرجاست: یک provenance row برای هر منبع ورودی مستقل؛ چند provenance row برای Fact چندمنبعی؛ ترکیب هویت ساختاری Template node/ColumnSlot با semantic mapping نسخه‌دار؛ cell coordinate فقط locator تشخیصی و نه هویت دائمی. بااین‌حال physical row-axis hierarchy، semantic mapping identity/versioning و uniqueness واقعی چند ورودی هنوز طراحی و با نمونهٔ واقعی direct + multi-input اثبات نشده است.

**Gate 7: PARTIAL / OPEN.** این مرحله نباید با ساختن یک جدول provenance ساده و اتصال به شناسهٔ mapping ناقص بسته شود. تا وقتی semantic mapping تمام row path و header path و context را immutable pin نکند، provenance قابل‌ممیزی نیست.

### 21.3 نتیجهٔ تجمیعی Gate 8
تصمیم منطقی قبلی پابرجاست: هر ReportVersion پذیرفته‌شده دقیقاً یک TemplateVersion و یک InterpretationStandardVersion دارد؛ bundle می‌تواند چند semantic mapping/version reference را در خود نگه دارد. Workbook چند worksheet/table/period یا Fact چندمنبعی، به‌تنهایی مجوز چند binding نیست. ورودی با چند report family ناسازگار باید پیش از پذیرش تفکیک یا reject/quarantine شود.

**Gate 8: CLOSED در سطح logical design؛ OPEN در physical implementation.** باید schema، NOT NULL، immutability، FK/composite-FK یا trigger سازگاری TemplateVersion داخل Interpretation bundle و bindingهای ReportVersion را enforce کند. Reprocessing با Template/Bundle جدید نباید نسخهٔ پذیرفته‌شده را درجا overwrite کند.

### 21.4 جمع‌بندی مرز Reader و persistence
Reader فعلی درست در مرز مشاهده متوقف می‌شود؛ این کمبود نیست و نباید با افزودن منطق معنایی/DB به Reader برطرف شود. مرحلهٔ بعد باید لایه‌های مستقل را طراحی کند: (1) Template matching/version resolution، (2) interpretation bundle و semantic mapping، (3) period/dimension/value validation، (4) canonical writer و provenance persistence. تا آن زمان DTOهای فعلی صرفاً observation باقی می‌مانند.

این بازبینی static/read-only بود. هیچ کد، ORM، schema، migration، دیتابیس یا داده‌ای تغییر نکرد و هیچ تستی اجرا نشد.


## 22. طرح فیزیکی یکپارچه برای Template، Interpretation، Dimension و Provenance — 2026-11-19

### 22.1 اصل طراحی و مرز مسئولیت‌ها
این طرح، Gateهای 1، 2، 7 و 8 را به یک زنجیرهٔ قابل enforce تبدیل می‌کند:

`ReportVersion → TemplateVersion → InterpretationStandardVersion → SemanticMapping → FinancialFact → FinancialFactProvenance`

- TemplateVersion فقط ساختار فیزیکی workbook را نسخه‌بندی می‌کند؛ worksheet/table/sub-table، مسیر سلسله‌مراتبی ردیف‌ها، مسیر Headerها و ColumnSlotها.
- InterpretationStandardVersion معنای مالی را نسخه‌بندی می‌کند؛ mapping دقیق row/header intersection به Metric، Dimension، دوره، temporal basis، unit/basis و value-state rules.
- Dimension catalog هویت مفاهیم و memberها را نگه می‌دارد؛ Bundle فقط دامنهٔ مجاز کاربرد آن‌ها را pin می‌کند.
- FinancialFact مقدار canonical را نگه می‌دارد؛ Provenance اتصال Fact به source structure و semantic mapping دقیق را نگه می‌دارد.
- Reader/DTO همچنان observation موقت است و نباید Template، Interpretation، Dimension یا Fact را خودش ایجاد/تأیید کند.

### 22.2 ساختار فیزیکی TemplateVersion و Row Axis
پیشنهاد می‌شود ساختار موجود DB-DES-008 با این الزامات تطبیق داده شود؛ نام جدول‌های زیر نام منطقی پیشنهادی‌اند و پیش از migration باید با نام‌گذاری نهایی DB-DES-008 reconcile شوند:

1. `templates`: هویت پایدار Template در scope Company + ReportType؛ قید UNIQUE روی این scope مطابق تصمیم DB-DES-008.
2. `template_versions`: نسخهٔ immutable با `template_version_id`, `template_id`, `version_number`, lifecycle/approval metadata؛ UNIQUE(`template_id`, `version_number`). هر نسخه تمام workbook layout را پوشش می‌دهد.
3. `template_layout_nodes`: درخت worksheet/table/sub-table و سایر containerهای ساختاری؛ هر node به یک TemplateVersion تعلق دارد و parent آن نیز باید در همان نسخه باشد. node identity باید stable داخل همان TemplateVersion باشد؛ cell coordinates فقط attributes/locators همان نسخه‌اند.
4. `template_row_axis_nodes` یا معادل آن: مسیر سلسله‌مراتبی row-axis را به‌صورت parent-child ذخیره کند؛ هر node به layout node/table و TemplateVersion دقیق متصل باشد. هویت معنایی یک ردیف باید از مسیر کامل root-to-leaf حاصل شود، نه فقط label نهایی یا row index.
5. `template_column_slots`: ستون معنایی/فیزیکی پایدار در scope layout node و TemplateVersion؛ هر slot می‌تواند به Header path ساختاریافته متصل باشد. شماره ستون و A1 coordinate فقط locator نسخه‌ای‌اند، نه هویت دائمی بین TemplateVersionها.
6. Header path باید component/levelهای ordered و parent relationship را حفظ کند؛ flatten کردن چندسطحی Header به یک رشتهٔ آزاد، semantic identity کافی نیست.

هر FK میان child structure و parent structure باید علاوه بر ID، TemplateVersion scope را نیز ثابت کند؛ در SQLite این کار با UNIQUE composite parent keys و composite FKs انجام شود، یا در مواردی که طراحی موجود مانع آن است، triggerهای محدود و صریح به‌همراه service validation.

### 22.3 Interpretation Bundle و Semantic Mapping
پیشنهاد می‌شود:

1. `interpretation_standard_versions`: شامل `interpretation_standard_version_id`, `template_version_id`, `version_number`, status، approval metadata و lifecycle؛ UNIQUE(`template_version_id`, `version_number`). Bundle به یک TemplateVersion دقیق مقید است.
2. یک کلید یکتای مرکب روی (`interpretation_standard_version_id`, `template_version_id`) در جدول Bundle ایجاد شود تا ReportVersion بتواند با composite FK ثابت کند Template متصل به آن دقیقاً همان Template داخل Bundle است.
3. `semantic_mapping_rules`: هر rule متعلق به یک InterpretationStandardVersion و به یک layout node، row-axis path دقیق، Header path/ColumnSlot دقیق و یک FinancialMetric متصل باشد. mapping باید دقیقاً یک تفسیر داشته باشد؛ چندمعنایی یا match صرفاً fuzzy در پذیرش ممنوع است.
4. هر mapping علاوه بر Metric باید به ruleهای نسخه‌دار period/temporal، Dimension assignment، unit/measurement basis و value-state دسترسی مشخص داشته باشد؛ این اجزا می‌توانند child tables یا versioned rule references باشند، اما نباید در JSON آزاد و غیرقابل‌اعتبارسنجی پنهان شوند.
5. `report_versions` برای ورودی‌های Excel پذیرفته‌شده هر دو `template_version_id` و `interpretation_standard_version_id` را NOT NULL نگه دارد. FK مرکب ReportVersion به Bundle باید برابری TemplateVersion را enforce کند. رکوردهای تاریخی legacy می‌توانند طی دورهٔ گذار NULL بمانند؛ این استثنا برای ورودی جدید Excel مجاز نیست.
6. Bundle و mappingهای استفاده‌شده immutable باشند. تغییر layout، TemplateVersion جدید و Bundle سازگار می‌خواهد؛ تغییر صرف معنا/period/unit/value rule بدون تغییر layout، Bundle جدید می‌خواهد. بازپردازش نباید binding نسخهٔ پذیرفته‌شده را درجا عوض کند.

### 22.4 Dimension Catalog و مجازبودن در Bundle
ساختار relational پیشنهادی:

- `financial_dimensions`: Dimension identity global با `dimension_code` یکتا و تعریف معنایی immutable.
- `financial_dimension_values`: memberهای پایدار هر Dimension؛ علاوه بر PK، UNIQUE(`dimension_value_id`, `dimension_id`) برای enforce کردن تعلق value به Dimension.
- `interpretation_dimension_rules`: اتصال Bundle به Dimensionهای مجاز، با scope کاربرد مثل Metric و layout/mapping context در صورت نیاز واقعی؛ global بودن catalog به معنی مجازبودن عمومی نیست.
- `interpretation_dimension_allowed_values`: در صورت محدودیت memberها، allowed valueها را به rule/Bundle متصل کند و با composite FK ثابت کند value متعلق به همان Dimension است.
- `financial_dimension_sets`: یک parent canonical با `canonical_key` یکتا؛ empty set با کلید canonical `[]` برای Factهای بدون Dimension.
- `financial_dimension_set_members`: هر ردیف شامل dimension_set_id، dimension_id و dimension_value_id؛ UNIQUE(`dimension_set_id`, `dimension_id`) تا هر Dimension حداکثر یک member در هر set داشته باشد؛ composite FK به (`dimension_value_id`, `dimension_id`) برای جلوگیری از اتصال value به Dimension اشتباه.

Canonical key فقط از codeهای مصوب و به ترتیب قطعی ساخته شود؛ display label، ترتیب ورود و مختصات سلول در آن دخالت نکنند. اعتبارسنجی سرویس باید ثابت کند members دقیقاً canonical_key را بازتولید می‌کنند و هر member برای همان Bundle مجاز است. Dimension/member جدید هنگام ingestion و از روی متن خام ساخته نمی‌شود.

### 22.5 اتصال Fact و Provenance و کلیدهای یکتا
- Fact فقط به ReportVersion، FinancialPeriod، FinancialMetric و DimensionSet متصل می‌شود؛ company_id تکراری نمی‌شود.
- هویت Fact طبق تصمیم بخش 6.4 برابر (`report_version_id`, `period_id`, `metric_id`, `dimension_set_id`) باقی می‌ماند. Scenario یا هر تمایز value-defining دیگر باید به‌صورت Dimension مصوب وارد DimensionSet شود؛ افزودن ستون آزاد scenario به‌تنهایی مجاز نیست مگر کلید یکتا و قرارداد معنایی هم‌زمان بازطراحی شود.
- هر Provenance row به یک Fact، یک Template layout node، یک ColumnSlot در صورت کاربرد، و یک SemanticMapping دقیق وصل می‌شود. Composite FK/trigger باید ثابت کند همهٔ این ارجاع‌ها از همان TemplateVersion و InterpretationStandardVersion متصل به ReportVersion هستند.
- UNIQUE provenance پیشنهادی: (`fact_id`, `template_node_id`, `column_slot_id`, `semantic_mapping_id`, `input_role`)؛ nullable slot نباید uniqueness را در SQLite تضعیف کند. برای موارد بدون slot باید identity صریح/جایگزین یا partial unique indexهای مجزا طراحی شود؛ اتکا به UNIQUE مرکب شامل NULL کافی نیست.
- Fact مستقیم یک provenance با DIRECT دارد؛ Fact چندمنبعی چند provenance با roleهای مصوب دارد. اگر دو observation مستقل با همین structural identity و role ممکن باشند، مدل باید یک source-observation identity نسخه‌دار اضافه کند؛ مختصات سلول نباید بدون اثبات به کلید دائمی تبدیل شود.
- هر Fact پذیرفته‌شده حداقل یک provenance معتبر دارد. این قید cross-table با service validation و در صورت نیاز trigger/transaction-level validation enforce می‌شود؛ CHECK سادهٔ همان جدول برای آن کافی نیست.

### 22.6 قواعد پذیرش و سناریوهای لازم برای اثبات
پیش از migration، حداقل دو fixture واقعی از workbookهای تأییدشده لازم است:

A. Direct fact: یک مقدار از یک row-axis path و یک Header/ColumnSlot به یک Metric/Period/DimensionSet نگاشت شود؛ زنجیرهٔ کامل ReportVersion تا Provenance بدون ambiguity قابل query باشد.

B. Multi-input fact: چند observation ساختاری متمایز با roleهای مشخص به یک Fact واحد وصل شوند؛ duplicate link رد شود و هر input مستقل حفظ شود.

همچنین adversarial cases باید شامل این موارد باشند: row label تکراری در دو table؛ Header مشابه با parent path متفاوت؛ slot یا row node از TemplateVersion دیگر؛ mapping از Bundle دیگر؛ Dimension value متعلق به Dimension اشتباه؛ member مجازنشده در Bundle؛ duplicate fact با payload متفاوت؛ provenance با slot NULL و duplicate؛ تغییر Template/Bundle پس از پذیرش؛ و ReportVersion با دو report family ناسازگار.

### 22.7 وضعیت و محدودیت
این طرح، recommendation فیزیکی برای طراحی بعدی است و هنوز باید با متن کامل DB-DES-008 و DB-DES-014 تطبیق داده شود. نسخه‌های کامل این دو سند در مسیرهای حدس‌زده‌شدهٔ قبلی repository قابل بازیابی نبودند؛ بنابراین هیچ نام جدول موجود یا جزئیات پیاده‌سازی آن اسناد را قطعی فرض نمی‌کنیم. همچنین fixtureهای واقعی direct و multi-input هنوز در این مرحله اجرا/اثبات نشده‌اند.

**نتیجه:** Gate 1/2/7/8 از نظر رابطه‌ها و integrity requirements به یک طرح منسجم رسیده‌اند، اما physical design هنوز PROPOSED / NOT IMPLEMENTATION-READY است تا (الف) DB-DES-008 و DB-DES-014 با این طرح reconcile شوند، (ب) دو fixture واقعی direct/multi-input تأیید شوند، و (ج) جزئیات SQLite composite FK/trigger و NULL uniqueness نهایی شوند. هیچ کد، ORM، schema، migration، دیتابیس یا تستی تغییر نکرد/اجرا نشد.



## 23. بازبینی طرح فیزیکی با شواهد واقعی parsian_periodic_report_3 — 2026-11-19

### 23.1 منبع شواهد و اصلاح مسیر بررسی
فایل اصلی parsian_periodic.xlsx برای این مرحله لازم نیست؛ گزارش database/reports/parsian_periodic_report_3.md مبنای شواهد ساختاری است. گزارش، workbook با SHA-256 برابر 69186f1ad2b0e481a3588f2731b7027b0a9d9a543d1ca17fd24fc71d8c5aca06 را توصیف می‌کند: دو worksheet، 0 formula، 101 merged range در Recovered_Sheet1 و 2 در Sheet1، و جزئیات cell/style/header/row/border. عنوان داخلی فایل گزارش عبارت «Independent Re-Audit Report 2» و نام فایل report_3 است؛ این اختلاف نام‌گذاری ثبت می‌شود و در این مرحله فرض نمی‌کنیم محتوای گزارش با گزارش دیگری یکسان یا متفاوت است.

### 23.2 نمونهٔ واقعی Direct Mapping: T01
T01 در Recovered_Sheet1!A10:D42 یک نمونهٔ قابل اتکای direct mapping در سطح ساختار است:
- عنوان جدول در A8 و دو ردیف بالاتر از مرز جدول قرار دارد؛ A10:A11 یک Header ادغام‌شدهٔ «شرح» است.
- Headerهای B10:B11 و D10:D11 دو سطحی‌اند: تاریخ/وضعیت گزارش در سطح بالایی و audit status در سطح پایینی. C10:C42 کاملاً Black و طبق قرارداد استخراج خارج از دامنه است.
- ردیف‌های A13:A31، A33:A34 و A36:A42 labelهای Yellow هستند؛ B و D در همین ردیف‌ها Gray و دارای مقدارند.
- Green markerهای A12، A32 و A35 سه row group مستقل می‌سازند؛ گزارش برای هر سه، بازهٔ روشن و پیوسته ارائه می‌کند.
- یک source coordinate مفهومی برای mapping، صرفاً «ستون B» یا «ردیف 13» نیست؛ باید این مسیر را تعیین کند: worksheet → candidate/table T01 → row-group marker A12 → row label A13 → column header path B10:B11 → value cell B13. مسیر D13 مستقل است و Header path خودش را دارد.
- E10:E11 و مقادیر E13:E42 خارج از border هستند. تا زمان تصمیم مالک، نباید به mapping جدول T01 اضافه شوند؛ حتی اگر از نظر مکانی شبیه درصد تغییر باشند.

این مثال، وجود ساختار لازم برای RowAxisPath و HeaderPath را اثبات می‌کند. مختصات دقیق A1 برای نسخهٔ Template می‌تواند locator باشد، ولی هویت معنایی پایدار باید از node/pathهای نسخه‌دار به دست آید.

### 23.3 نمونهٔ واقعی Row Axis چندسطحی: T03
T03 در Recovered_Sheet1!A79:C119 سه marker سبز دارد: A81 «دارایی‌ها»، A96 «حقوق مالکانه» و A108 «بدهی‌ها». دو گروه آخر clear هستند؛ گروه اول به‌دلیل A95 که Blue است و در span سبز اول قرار می‌گیرد ambiguous است. در نتیجه:
- RowAxisPath باید parent group و leaf row label را جداگانه نگه دارد؛ صرف ذخیرهٔ متن A82 یا row number کافی نیست.
- Header path B79:B80 و C79:C80 مستقل است. A79:A80 Header شرحِ merged است.
- A95:C95 یک Header آبی دوم داخل محدودهٔ border است؛ نقش آن هنوز از گزارش قطعی نیست. نباید آن را خودکار leaf row یا آغاز sub-table فرض کرد.
- ستون‌های D و E خارج از border هستند و داده دارند؛ ورودشان به T03 نیازمند تصمیم مالک است.

این مثال نشان می‌دهد Row Axis همیشه یک گروه marker + label ساده و بدون استثنا نیست؛ مدل باید nodeهای ساختاری و وضعیت unresolved/ambiguous را پشتیبانی کند، اما هیچ mapping مبهمی قابل approval/ingestion نیست.

### 23.4 نمونهٔ واقعی چندستونی و استثناهای ارزش
T04 در Recovered_Sheet1!A130:L165 دارای 12 ستون Header، ردیف‌های Black کامل A131:L151، marker سبز A152 و labelهای A153:A165 است. 143 سلول Gray دارد که 85 موردشان blank هستند. طبق rule 7 مالک که در گزارش نقل شده، blank Gray برابر numeric zero است، نه NULL. این تبدیل باید در Interpretation rule صریح و versioned باشد؛ از رنگ/blank بودن به‌تنهایی نباید یک قاعدهٔ عمومی خارج از قرارداد مالک استخراج کرد.

T06 در Recovered_Sheet1!A238:I253 چهار ستون Gray یعنی C/E/G/I و چهار ستون Black بین آن‌ها دارد؛ C248:C251 چهار Gray blank هستند و گزارش آن‌ها را با rule 7 صفر می‌داند. با این حال، معنای Headerها و ردیف‌های A243:A244 و داده‌های uncolored داخل جدول، در گزارش ابهام دارند. بنابراین T06 برای اثبات ساختار interleaved column slots مفید است، اما هنوز نمونهٔ مناسب برای SemanticMapping پذیرفته‌شده نیست.

### 23.5 آیا گزارش Multi-input Fact را اثبات می‌کند؟
خیر. گزارش نمونه‌های متعدد از یک ردیف با چند ستون مقداری و چند دوره/وضعیت را نشان می‌دهد؛ این‌ها در مدل فعلی به‌طور طبیعی observationهای جداگانه و در صورت تفاوت دوره یا وضعیت، Factهای جداگانه‌اند. گزارش هیچ محاسبه یا canonical fact واحدی را نشان نمی‌دهد که از دو یا چند input مستقل ترکیب شده باشد. بنابراین مثال واقعی Multi-input Fact هنوز نداریم و نباید چند ستون B/D یا C/E/G/I را به‌اشتباه multi-input یک Fact بنامیم.

تا زمان یافتن یک rule مالی واقعی که چند ورودی را برای ساخت یک Fact واحد مصرف کند، Provenance چندردیفی همچنان یک قابلیت طراحی‌شده است، نه یک رفتار اثبات‌شده توسط این workbook. Direct mapping اثبات شده؛ multi-input mapping نیازمند مثال و قاعدهٔ مستقل است.

### 23.6 اثر بر physical model
1. RowAxis باید درختی و version-scoped باشد؛ markerها group node و yellow labels leaf/row-label node هستند، اما قابلیت nodeهای ساختاری دیگر و ambiguity را نیز لازم دارد.
2. HeaderPath باید چندسطحی و ordered باشد و mergeها را به‌صورت ساختار Header حفظ کند؛ merged cell نباید به‌عنوان چند Header مستقل تکرار شود.
3. ColumnSlotها در scope table/layout node تعریف شوند؛ یک جدول می‌تواند چند ColumnSlot مجاز داشته باشد و ستون‌های خارج از border فقط با rule/approval صریح وارد template می‌شوند.
4. SemanticMapping باید intersection دقیق RowAxisPath و HeaderPath را هدف بگیرد؛ رنگ و border برای کشف/تأیید Template مفیدند، اما به‌تنهایی semantic identity یا metric mapping نیستند.
5. Ruleهای مقدار باید وضعیت‌های numeric، blank، explicit zero، excluded/black و uncolored را از هم جدا کنند. فقط blank Gray طبق rule 7 مالک صفر می‌شود؛ blank در هر رنگ/موقعیت دیگر خودکار صفر نیست.
6. TemplateVersion باید worksheet direction (RTL/LTR)، merged ranges، layout nodeها، header rows، border bounds و column slotهای پذیرفته‌شده را به‌عنوان ویژگی‌های ساختاری نسخه نگه دارد. رنگ‌ها می‌توانند evidence/locator برای template recognition باشند، نه شرط لازم برای هر بار استخراج پس از تثبیت TemplateVersion.
7. نام‌های T01–T17/U01/S01 و مختصات سلول‌ها شناسه‌های audit report هستند، نه کلیدهای دائمی DB. TemplateNode IDها باید در نسخهٔ Template داخلی و stable باشند.

### 23.7 مرزهای حل‌نشده و نتیجه
گزارش 13 ابهام مالک را باز گذاشته است؛ از جمله ستون‌های بیرون border، نقش A95:D95 در T03، ردیف‌های black در T04، سلول‌های uncolored در T06، U01، T13 row 364، T17 بدون Yellow، و وضعیت Sheet1. این موارد نباید با heuristic یا رنگ‌خوانی خودکار حل شوند. گزارش همچنین بصری render نشده و RTL display فقط از metadata استنباط شده؛ پس ترتیب منطقی خواندن از روی RTL به‌تنهایی قطعی نیست.

**نتیجهٔ بازبینی:** نمونه‌های واقعی اکنون برای طراحی RowAxisPath، HeaderPath، ColumnSlot و direct SemanticMapping در دست است؛ نیازی به آپلود دوبارهٔ workbook برای این مرحله نیست. Gate 7 از نظر مدل مفهومی شواهد بهتری دارد، ولی تا تعیین تکلیف ambiguityهای لازم و اثبات mapping عملی، همچنان PARTIAL/OPEN می‌ماند. Multi-input همچنان UNPROVEN. طرح فیزیکی Gateهای 1/2/7/8 هنوز PROPOSED است. هیچ کد، ORM، schema، migration، دیتابیس یا تستی تغییر نکرد/اجرا نشد.


## 24. قرارداد شناسایی Template در V1 بر اساس Parsian — 2026-11-19

### 24.1 هدف و مرز قرارداد

این قرارداد مشخص می‌کند Excel Reader/Template Resolver چه زمانی می‌تواند یک ساختار را به‌عنوان Template شناخته‌شده بپذیرد، چه داده‌هایی را مجاز است وارد semantic interpretation کند و در چه شرایطی باید extraction را متوقف کند. این قرارداد به‌تنهایی به معنی تصویب Template تولیدی Parsian یا مجوز persistence نیست.

سه مرحله باید مستقل بمانند:
1. **Candidate discovery:** پیدا کردن محدوده‌ها و نشانه‌های ساختاری برای بررسی؛ خروجی آن صرفاً candidate است.
2. **Template resolution:** تطبیق قطعی workbook با یک TemplateVersion مصوب و فعال برای همان Company و ReportType.
3. **Semantic interpretation:** اعمال mappingهای مصوب روی تقاطع دقیق RowAxisPath و HeaderPath/ColumnSlot. کشف candidate یا شباهت ظاهری هرگز جای mapping مصوب را نمی‌گیرد.

### 24.2 قرارداد حداقلی ساختار

TemplateVersion پذیرفته‌شده باید دست‌کم این موارد را به‌صورت صریح و نسخه‌دار تعریف کند:

- worksheetهای مشمول و محدودهٔ هر layout/table؛ worksheet اضافی یا ناشناخته نباید بی‌صدا نادیده گرفته شود.
- مرز table و sub-table، با قواعد روشن برای شروع/پایان و تعلق هر ردیف/ستون.
- HeaderPath مرتب و چندسطحی برای هر ColumnSlot؛ سلول mergeشده باید در مسیر Header به‌درستی resolve شود، نه اینکه مقدار خالی سلول‌های غیر-anchor به‌عنوان header مستقل تلقی شود.
- RowAxisPath سلسله‌مراتبی برای هر ردیف معنایی؛ parent/group marker و leaf label باید قابل تمایز باشند. label یکسان زیر parentهای متفاوت، یک node معنایی واحد نیست.
- نقش صریح هر slot/region: description, value, excluded, auxiliary یا unresolved. رنگ، border، مختصات و متن سلول‌ها شواهد candidate هستند؛ به‌تنهایی معنای مالی ایجاد نمی‌کنند.
- جهت worksheet (RTL/LTR) فقط یک ویژگی layout است. ترتیب معنایی ستون‌ها باید در HeaderPath/ColumnSlot صریح باشد و از حدس بر مبنای نام ستون یا mirrored display ساخته نشود.
- هر semantic mapping باید به یک مسیر کامل و یکتا متصل شود: TemplateVersion + layout/table context + RowAxisPath + ColumnSlot/HeaderPath. سپس Metric، DimensionSet، period، duration_basis، unit/measurement basis و value-state rule تعیین شوند.

### 24.3 شواهد قابل‌استفاده از T01

T01 در `Recovered_Sheet1!A10:D42` یک **نمونهٔ مرجع ساختاری برای direct mapping** است، نه مجوز استخراج خودکار همهٔ جدول‌های مشابه:

- A10:A11 مسیر Header توضیحات را می‌سازد؛ B10:B11 و D10:D11 دو HeaderPath مستقل‌اند.
- RowAxis از group markerهای A12/A32/A35 و leaf labelهای زرد زیر هر marker ساخته می‌شود.
- B و D ستون‌های value candidate هستند؛ C به‌دلیل نقش Black طبق قرارداد مالک excluded است.
- مرز bordered candidate به A:D محدود است. ستون E بیرون مرز است و تا زمان تصمیم صریح مالک وارد این Template نمی‌شود.
- برای یک Fact در B و یک Fact در D، period/status و provenance مستقل حفظ می‌شود. وجود دو ستون به معنی دو input برای یک Fact نیست.
- گروه‌های RowAxis در T01 clear هستند؛ شروع و پایان هر span در گزارش ثبت شده است.

بنابراین T01 برای اثبات نیاز به RowAxisPath، HeaderPath چندسطحی و mapping مستقیم کافی است؛ اما هنوز نیازمند ثبت TemplateVersion و SemanticMapping مصوب در سازوکار واقعی برنامه است.

### 24.4 ساختارهای پذیرفتنی، مستثنا و مسدود

| ساختار / شاهد | تصمیم V1 |
|---|---|
| Header چندسطحی و mergeهای هم‌راستا با مسیر Header | قابل‌پذیرش، مشروط به تعریف صریح anchor/path در TemplateVersion |
| Group marker سبز + leaf label زرد با span روشن، مانند T01 و گروه‌های روشن T03 | قابل‌مدل‌سازی به‌صورت RowAxis hierarchy؛ mapping فقط پس از تصویب معنای هر node |
| ستون Black در نقش exclusion، مانند C در T01 | فقط وقتی در TemplateVersion صریحاً excluded تعریف شده باشد؛ رنگ detector عمومی معنای مستقل نمی‌سازد |
| Gray value cells | value candidate؛ فقط slotهای صریحاً تعریف‌شده قابل‌تفسیرند |
| Gray blank داخل value slot مصوب | طبق Rule 7 مالک، مقدار صفر؛ این قاعده به Gray blank محدود است و به blankهای uncolored/Blue/Black یا سلول غایب تعمیم ندارد |
| چند ColumnSlot با HeaderPath/period/status متفاوت | Factهای مستقل؛ multi-input محسوب نمی‌شوند مگر رابطهٔ چندمنبعی جداگانه و صریحاً تعریف و اثبات شود |
| سلول/ستون خارج از مرز table | خارج از Template مصوب، مگر اینکه مالک مرز را تغییر دهد و نسخهٔ جدید تأیید شود |
| ساختار ناشناخته، چندمعنا یا ناسازگار با نسخهٔ ثبت‌شده | BLOCK؛ نه fallback به fuzzy mapping و نه ingest جزئیِ بی‌اعلان |

### 24.5 تصمیم موردی بر شواهد Parsian

- **T01:** الگوی ساختاری مرجع direct mapping؛ محدودهٔ فعلی A10:D42. ستون C excluded و E بیرون محدوده است. گروه‌های A12، A32 و A35 روشن‌اند.
- **T03:** B79:B80 و C79:C80 دو HeaderPath مستقل‌اند. گروه‌های A96 و A108 روشن‌اند. طبق تصمیم قبلی مالک، B95 و C95 تکرار Headerهای B79 و C79 هستند و نادیده گرفته می‌شوند؛ D95 خارج محدوده و غیرضروری است.
- **T04:** بلوک Black در A131:L151 طبق قاعدهٔ عمومی مالک کاملاً excluded است؛ مقادیر عددی داخل آن نیز استخراج نمی‌شوند. این مورد ابهام باز نیست. 85 Gray blank در محدودهٔ استخراج طبق Rule 7 صفرند.
- **T06:** طبق تصمیم قبلی مالک، سلول‌های uncolored و Black در ردیف‌های 243–244 استخراج نمی‌شوند. چهار Gray blank در C248:C251 طبق Rule 7 صفرند.
- **T08/U01:** ناحیهٔ Blue در A297:D297 و مقادیر uncolored ردیف‌های 298–299 خارج از مرز T08 است و وارد extraction نمی‌شود. U01 به‌عنوان جدول استخراجی مستقل پذیرفته نیست.
- **T13:** طبق تصمیم قبلی مالک، سلول‌های uncolored و Black ردیف 364 استخراج نمی‌شوند و separator/data row جدید ایجاد نمی‌کنند.
- **T17:** استثنای بدون Yellow قبلاً توسط مالک تأیید شده است: A404:E404 Header آبی و A405:E405 سلول‌های Gray استخراجی‌اند؛ border نازک اما پیوسته است. این exception محدود و مختص این ساختار است.
- **T02:** طبق تصمیم قبلی مالک، عنوان/ناحیهٔ Red مرجع تعیین محدوده است؛ Borderهای امتدادی A58:A59 و E68 محدوده را گسترش نمی‌دهند.
- **Sheet1:** شیت آزمایشی حذف‌شده است و تمام شواهد آن از Template کنار گذاشته می‌شود.
- **ناحیه‌ها و ستون‌های Blue خارج از مرز candidateهای مصوب:** طبق قاعدهٔ فعلی وارد محدوده یا extraction نمی‌شوند؛ دادهٔ uncolored زیر آن‌ها نیز استخراج نمی‌شود. گسترش مرز نیازمند تصمیم صریح و نسخهٔ جدید است.

### 24.6 قواعد fail-closed برای Template Resolver و extractor

1. Template Resolver باید Company، ReportType و TemplateVersion را با یک تطبیق قطعی انتخاب کند؛ fuzzy score یا شباهت نام worksheet برای پذیرش کافی نیست.
2. fingerprint می‌تواند برای کشف تغییر ساختار استفاده شود، اما fingerprint جایگزین شناسهٔ نسخه و approval نیست. تغییر در ancestry ردیف، HeaderPath، table boundary، slot role یا merge مؤثر بر معنا باید TemplateVersion جدید ایجاد کند.
3. اختلاف صرفاً محتوایی در سلول‌های value نباید TemplateVersion جدید بسازد، مگر آنکه به ساختار/معنا لطمه بزند.
4. هر table/row/column ناشناخته، mapping مفقود یا چند mapping منطبق، ambiguity در Header/RowAxis، تغییر worksheet direction مؤثر بر layout، یا تغییر خارج از tolerance مصوب باید extraction را متوقف کند.
5. هیچ cell خارج از محدودهٔ مصوب، uncolored numeric، مقدار متنی شبیه عدد، یا blank غیر Gray را صرفاً با مجاورت، رنگ نزدیک، ترتیب یا حدس به Fact تبدیل نکن.
6. مقادیر null، zero، absent و excluded چهار حالت متمایزند. Rule 7 فقط Gray blank داخل slot value مصوب را به zero تبدیل می‌کند.
7. هر Fact باید period و duration_basis خود را از mapping/observation مربوط به همان slot بگیرد؛ یک دورهٔ کلی برای کل ReportVersion تحمیل نشود.
8. هیچ ReportVersion تا وقتی دقیقاً یک TemplateVersion و یک InterpretationStandardVersion سازگار و مصوب ندارد، برای ingestion پذیرفته نشود.
9. discovery و validation باید گزارش تشخیصی قابل ممیزی تولید کنند؛ diagnostic report مجوز ingest نیست و raw workbook/cell archive را وارد DB نمی‌کند.

### 24.7 معیار عبور از این مرحله و وضعیت

این قرارداد، مرز رفتار V1 را روشن می‌کند اما هنوز Template تولیدی Parsian را تصویب نمی‌کند. برای بستن Gate 7 لازم است:
- همهٔ 17 مرز candidate و 15 partition فرعی به‌صورت صریح بررسی و تصویب شوند؛ spot-check قبلی چند محدوده به معنی blanket approval نیست؛
- برای T01، currency/unit و بازهٔ واقعی Jalali و YTD/STANDALONE هر Fact با شواهد صریح تعیین شود؛
- برای T03، unit/scale و scope شرکت/تجمیع و Metric/Dimension canonical تعیین شود؛
- provenance و ranking نسخه‌های audited/restated به‌صورت مستقل از Header text اثبات شود؛
- همین قرارداد روی workbook مستقل دیگری از همان شرکت/ReportType آزموده شود تا drift ساختاری معلوم شود؛
- دست‌کم یک fixture direct mapping end-to-end و constraintهای عدم‌ابهام آن اثبات شود؛
- multi-input با نمونهٔ واقعی مستقل اثبات شود یا از V1 صریحاً خارج بماند؛
- reconciliation با قراردادهای DB-DES-008/013/014 و مسیر DB-ING-006 / Task 033 حفظ شود.

**وضعیت:** قرارداد شناسایی Template V1 به‌صورت طراحی PROPOSED ثبت شد؛ T01 نمونهٔ direct mapping ساختاری است و T03 برای proof محدود شواهد Header/RowAxis دارد. تصمیم‌های مالک دربارهٔ T02/T03/T06/T13/T17، Black/uncolored، U01 و Sheet1 اعمال شده‌اند. موارد باز اصلی دیگر صرفاً annotation نیستند: تأیید نهایی تمام 17 مرز و 15 partition (spot-check قبلی blanket approval نیست)، تعیین currency/unit و temporal basis برای T01، تعیین unit/scale برای T03، تثبیت provenance و ranking نسخه‌های گزارش، و workbook مستقل دورهٔ بعد. Gate 7 PARTIAL/OPEN؛ Gateهای فیزیکی 1/2/7/8 همچنان PROPOSED. هیچ کد، ORM، schema، migration، دیتابیس یا تستی تغییر نکرد/اجرا نشد.


## 25. ممیزی پوشش کامل Candidateها و Partitionهای Parsian — 2026-11-19

### 25.1 هدف و روش

این مرحله معیار بخش 24.7 را به یک ماتریس قابل‌ردیابی تبدیل می‌کند: هر 17 محدودهٔ T01 تا T17 و هر 15 marker سبز/partition به‌صورت جداگانه ارزیابی شده‌اند. مبنای شواهد، گزارش `database/reports/parsian_periodic_report_3.md` است که عنوان داخلی آن «Independent Re-Audit Report 2» است؛ هویت workbook با SHA-256 ثبت‌شده در بخش 23 و 24 تطبیق داده شده است.

این ممیزی سه موضوع را از هم جدا می‌کند:
- **تشخیص ساختاری:** آیا محدوده و نقش‌های سلولی از شواهد گزارش قابل تعیین‌اند؟
- **تصمیم مالک:** آیا قواعد خاص این workbook صریحاً تعیین تکلیف شده‌اند؟
- **آمادگی Semantic Mapping:** آیا Metric، Dimension، واحد/مقیاس، دوره و provenance به‌اندازهٔ کافی معلوم‌اند؟

تأیید ساختاری به‌تنهایی تأیید معنای مالی یا مجوز ingestion نیست. هرجا تصمیم مالک یا معنای مالی در اسناد موجود اثبات نشده، مورد باز می‌ماند.

### 25.2 ماتریس 17 محدوده

| Candidate | محدودهٔ گزارش | نتیجهٔ ساختاری بر مبنای شواهد و تصمیم‌های ثبت‌شده | وضعیت برای Semantic Mapping |
|---|---|---|---|
| T01 | A10:D42 | الگوی Direct Mapping؛ RowAxis سه گروه A12/A32/A35؛ B و D دو ColumnSlot مستقل؛ C excluded؛ E خارج محدوده | **STRUCTURE ACCEPTED / SEMANTICS OPEN**؛ واحد و temporal basis هر ستون باید جداگانه تثبیت شود |
| T02 | A60:D68 | محدوده با عنوان قرمز A58 تعیین می‌شود؛ امتداد Border در A58/A59 و E68 محدوده را توسعه نمی‌دهد؛ C excluded؛ A62 ردیف مستقل پیش از marker A63 است | **STRUCTURE ACCEPTED / SEMANTICS OPEN**؛ E خارج محدوده |
| T03 | A79:C119 | Header چندسطحی B/C؛ سه گروه A81/A96/A108؛ B95 و C95 تکرار Headerهای B79/C79 و نادیده گرفته می‌شوند؛ D/E خارج محدوده | **PARTIAL**؛ مرز معنایی گروه اول باید با تصمیم ثبت‌شده دربارهٔ A95 سازگار باشد؛ Metric/Dimension و واحد/مقیاس باز |
| T04 | A130:L165 | ردیف‌های Black از 131 تا 151 در کل A:L excluded؛ marker A152 و ردیف‌های زرد بعد از آن؛ Gray blankهای داخل slot مصوب طبق Rule 7 صفر | **STRUCTURE ACCEPTED WITH OWNER RULES / SEMANTICS OPEN**؛ هیچ مقدار Black نباید استخراج شود |
| T05 | A176:D213 | الگوی دو ColumnSlot مقداری B/D و ستون Black میانی C؛ سه marker سبز در A178/A182/A191؛ E بیرون محدوده | **STRUCTURE IDENTIFIED / OWNER SCOPE CHECK**؛ mapping دوره/وضعیت دو ستون مستقل است؛ E خارج محدوده و بدون مجوز جداگانه |
| T06 | A238:I253 | چهار ColumnSlot Gray متناوب C/E/G/I؛ ستون‌های Black B/D/F/H excluded؛ A243:A244 و مقادیر uncolored هم‌ردیف طبق تصمیم مالک excluded؛ C248:C251 Gray blank طبق Rule 7 صفر | **STRUCTURE ACCEPTED WITH OWNER RULES / SEMANTICS OPEN**؛ J:K خارج محدوده؛ Header/Metric/Dimension هنوز نیازمند mapping |
| T07 | A266:C275 | B Black و excluded؛ C تنها value slot؛ marker A268 و ردیف‌های زرد A269:A275؛ D:F بیرون محدوده | **STRUCTURE IDENTIFIED / SEMANTICS OPEN**؛ ستون‌های بیرونی D:F وارد نمی‌شوند |
| T08 | A279:B283 | محدودهٔ مستقل دارای Header A:B، چهار ردیف Yellow و چهار Gray value در B؛ C:F خارج محدوده و شامل جدول/اطلاعات uncolored دیگری است | **STRUCTURE ACCEPTED FOR A:B ONLY / SEMANTICS OPEN**؛ C:F جزو این Template نیست |
| T09 | A302:C308 | B Black و excluded؛ C value slot؛ D:E خارج محدوده؛ Header شامل دورهٔ سال مالی | **STRUCTURE IDENTIFIED / SEMANTICS OPEN**؛ معنای دوره و Metricها باید صریح map شوند |
| T10 | A313:D332 | B:C Black و excluded؛ D value slot؛ marker A314 و 18 ردیف Yellow؛ E:G خارج محدوده | **STRUCTURE IDENTIFIED / SEMANTICS OPEN**؛ چند Header/دوره در محدوده‌های بیرونی، بدون approval قابل ingest نیستند |
| T11 | A336:C339 | B Black و excluded؛ C value slot؛ سه ردیف Yellow؛ D:E خارج محدوده | **STRUCTURE IDENTIFIED / SEMANTICS OPEN** |
| T12 | A353:I358 | A:B نقش شرح/ردیف و Header ادغام‌شده؛ C:F Black و excluded؛ G:I سه value slot؛ J:K خارج محدوده | **STRUCTURE IDENTIFIED / SEMANTICS OPEN**؛ هر یک از G/H/I مسیر Header مستقل دارد |
| T13 | A361:C367 | B Black و excluded؛ C value slot؛ markerهای A362 و A366؛ ردیف 364 طبق تصمیم مالک حذف می‌شود و separator یا row node نیست | **STRUCTURE ACCEPTED WITH OWNER RULES / SEMANTICS OPEN** |
| T14 | A376:C378 | B Black و excluded؛ C value slot؛ دو ردیف Yellow | **STRUCTURE IDENTIFIED / SEMANTICS OPEN** |
| T15 | A386:C387 | B Black و excluded؛ C value slot؛ یک ردیف Yellow | **STRUCTURE IDENTIFIED / SEMANTICS OPEN** |
| T16 | A395:C398 | B Black و excluded؛ C value slot؛ سه ردیف Yellow؛ Border نازک اما پیوسته و قابل‌تشخیص است | **STRUCTURE IDENTIFIED / SEMANTICS OPEN**؛ thin border به‌تنهایی دلیل رد نیست |
| T17 | A404:E405 | استثنای مصوب بدون Yellow: Header آبی ردیف 404 و پنج مقدار Gray ردیف 405؛ Border نازک و پیوسته؛ عنوان قرمز A403 یک ردیف بالاتر است | **STRUCTURE ACCEPTED AS EXPLICIT EXCEPTION / SEMANTICS OPEN**؛ این استثنا عمومی نیست |

**نتیجهٔ ماتریس:** 17 محدوده از نظر مکان‌یابی در گزارش قابل‌شناسایی‌اند؛ اما «قابل‌شناسایی» مساوی «TemplateVersion تولیدی مصوب» نیست. T01 بهترین fixture برای Direct Mapping است. T03 به‌دلیل Header داخلی، T06 به‌دلیل ستون‌های متناوب و ردیف‌های خارج از slot، و T17 به‌دلیل استثنای بدون Yellow باید fixtureهای صریح و جداگانه باشند. T05 و هر ناحیه‌ای که ستون‌های بیرونی دارد تا زمانی که تصمیم مالک برای آن ستون‌ها مستند نشده، فقط در محدودهٔ bordered فعلی قابل‌استفاده است.

### 25.3 دفتر ثبت 15 Partition مبتنی بر Green Marker

گزارش 15 marker سبز را در 8 candidate ثبت می‌کند. شمارش: T01=3، T02=1، T03=3، T04=1، T05=3، T07=1، T10=1، T13=2؛ جمعاً 15.

| Candidate | Marker | Partition rows بر مبنای marker بعدی/پایان محدوده | تصمیم ساختاری |
|---|---|---|---|
| T01 | A12 — عملیات در حال تداوم | ردیف‌های زرد 13–31 | پذیرفته؛ parent group مستقل |
| T01 | A32 — عملیات متوقف شده | ردیف 33–34 | پذیرفته؛ parent group مستقل |
| T01 | A35 — سود (زیان) پایه هر سهم | ردیف‌های 36–42 | پذیرفته؛ parent group مستقل |
| T02 | A63 — سایر اقلام سود و زیان جامع | ردیف‌های 64–68؛ A62 بیرون این partition و یک ردیف مستقل است | پذیرفته؛ A62 به marker بعدی منتسب نشود |
| T03 | A81 — دارایی‌ها | ردیف‌های زرد 82–94؛ A95 Header تکراری/ساختاری است و leaf مالی نیست | پذیرفته با مرز پایان پیش از A95 |
| T03 | A96 — حقوق مالکانه | ردیف‌های زرد 97–107 | پذیرفته |
| T03 | A108 — بدهی‌ها | ردیف‌های زرد 109–119 | پذیرفته |
| T04 | A152 | ردیف‌های زرد 153–165؛ ردیف‌های Black 131–151 خارج از partition استخراجی‌اند | پذیرفته؛ Black block به RowAxis داده‌ای تبدیل نشود |
| T05 | A178 | ردیف‌های زرد 179–181 | پذیرفته؛ value columns B/D مستقل |
| T05 | A182 | ردیف‌های زرد 183–190 | پذیرفته؛ value columns B/D مستقل |
| T05 | A191 | ردیف‌های زرد 192–213 | پذیرفته؛ value columns B/D مستقل |
| T07 | A268 — سپرده‌های ریالی | ردیف‌های زرد 269–275 | پذیرفته |
| T10 | A314 — درآمد تسهیلات اعطایی | ردیف‌های زرد 315–332 | پذیرفته |
| T13 | A362 — سایر درآمدهای عملیاتی | ردیف A363؛ A364 حذف است و partition را نمی‌شکند | پذیرفته با حذف صریح A364 |
| T13 | A366 — سایر هزینه‌های عملیاتی | ردیف A367 | پذیرفته |

Partitionها فقط ساختار RowAxis را تعیین می‌کنند؛ عنوان Green به‌تنهایی Metric، Dimension یا حسابداری‌بودن ردیف را اثبات نمی‌کند. ردیف‌های جمع/زیرجمع نیز فقط در صورت mapping صریح و سیاست عدم‌دوباره‌شماری می‌توانند Fact شوند.

### 25.4 موارد خارج از مجموعهٔ 17 candidate

- **U01 (A297:D299):** table candidate بدون عنوان قرمز، border، Yellow یا Gray؛ مقادیر uncolored. طبق قاعدهٔ fail-closed، وارد Template استخراجی V1 نمی‌شود.
- **S01 / Sheet1:** شیت آزمایشی حذف‌شده طبق تصمیم مالک؛ هیچ بخشی از آن وارد Template نمی‌شود.
- **ستون‌های بیرون مرز:** دادهٔ uncolored بیرون border صرفاً به‌دلیل هم‌ردیفی یا شباهت Header وارد candidate نمی‌شود. گسترش هر محدوده فقط با تصمیم مالک و TemplateVersion جدید مجاز است.

### 25.5 مواردی که واقعاً هنوز Gate 7 را باز نگه می‌دارند

1. تعیین Metric/Dimension و unit/scale برای هر ColumnSlot منتخب؛ به‌خصوص T01، T03، T04 و T06.
2. تعیین دورهٔ Jalali و duration_basis مستقل برای هر ستون مقداری؛ متن Header باید به rule صریح و بدون حدس تبدیل شود.
3. اثبات provenance و ranking نسخه‌های audited/restated از metadata واقعی CODAL؛ رنگ/متن Header به‌تنهایی provenance منبع را اثبات نمی‌کند.
4. تأیید همین قرارداد روی workbook مستقل دیگری از همان Company و ReportType برای سنجش layout drift.
5. ساخت fixture end-to-end direct mapping و constraintهای رد ambiguity. Multi-input یا باید با مثال واقعی و rule مالی مستقل اثبات شود یا صریحاً از V1 خارج بماند.
6. reconcile نهایی با DB-DES-008/013/014 و DB-ING-006/Task 033؛ تا وقتی متن کامل اسناد مرجع در دسترس و تطبیق داده نشده، این مرحله بسته اعلام نمی‌شود.

### 25.6 تصمیم اجرایی بعدی

دیگر لازم نیست 17 محدوده و 15 marker را از ابتدا با کاربر مرور کنیم. قدم بعدی باید یک **Semantic Mapping Readiness Matrix** محدود به ColumnSlotهای استخراجی باشد: برای هر slot، ثبت شود که HeaderPath، RowAxisPath، Metric، Dimension، unit/scale، Jalali period، duration_basis و provenance چه چیزی را اثبات می‌کنند و چه چیزی هنوز نامعلوم است. موارد نامعلوم به‌صورت BLOCKED باقی می‌مانند؛ هیچ مقدار مالی با حدس تکمیل نمی‌شود.

**وضعیت:** پوشش ساختاری 17/17 candidate و 15/15 partition بر مبنای گزارش و تصمیم‌های ثبت‌شده مستند شد. این به معنی approval نهایی همهٔ Templateها یا semantic mapping نیست. Gate 7 همچنان PARTIAL / OPEN؛ physical design همچنان PROPOSED. هیچ کد، ORM، schema، migration، دیتابیس یا تستی تغییر نکرد/اجرا نشد.


## 26. ماتریس آمادگی Semantic Mapping در سطح ColumnSlot — 2026-11-19

### 26.1 دامنه

بر اساس 17 candidate و نقش‌های سلولی ثبت‌شده در بخش 25، تعداد **40 ColumnSlot مقداری** در محدوده‌های فعلی شناسایی می‌شود. این ماتریس مشخص می‌کند ساختار هر slot تا کجا قابل مشاهده است و چه اطلاعاتی برای تبدیل آن به FinancialFact هنوز لازم است. «Slot شناسایی شد» به معنی «Metric آن معلوم است» نیست.

### 26.2 ماتریس ColumnSlotها

| Candidate | ColumnSlotهای مقداری | تعداد | Header/RowAxis evidence | وضعیت Metric و Dimension | واحد/مقیاس | Period و duration_basis |
|---|---|---:|---|---|---|---|
| T01 | B, D | 2 | HeaderPath دو سطحی و RowAxis سه گروهی؛ direct intersection روشن | Metric هر ردیف باید به catalog متصل شود؛ Dimension هنوز مصوب نیست | یادداشت «میلیون» در A9 شاهد candidate است؛ canonical unit/scale نیازمند تأیید mapping | Header تاریخ و audit status دارد؛ تبدیل به period و YTD/STANDALONE هنوز اثبات نشده |
| T02 | B, D | 2 | HeaderPath دو سطحی؛ یک marker و یک ردیف مستقل قبل از آن | Metric/Dimension باز | یادداشت «میلیون» در A59 candidate evidence | تاریخ و audit status قابل‌مشاهده؛ temporal basis باز |
| T03 | B, C | 2 | دو HeaderPath مستقل؛ RowAxis سه گروهی؛ Header آبی A95 نقش ساختاری دارد و B95/C95 تکراری‌اند | Metric و Dimension گروه‌های دارایی/حقوق مالکانه/بدهی باید canonical شوند | یادداشت واحد در A78 candidate evidence؛ scale نهایی باز | تاریخ/وضعیت در Header؛ دوره و duration_basis هر ستون باید تثبیت شود |
| T04 | B:L | 11 | Headerهای 12 ستونی در ردیف 130؛ RowAxis labelهای زرد بعد از marker A152؛ Black rows قبل از آن excluded | ستون‌ها اجزای سرمایه/حقوق مالکانه‌اند؛ تعیین اینکه هر ستون Metric یا Dimension است نیازمند catalog mapping صریح | واحد/scale در گزارش ساختاری به‌تنهایی کافی نیست | temporal semantics از Header/عنوان و rule گزارش باید تعیین شود |
| T05 | B, D | 2 | HeaderPath دو سطحی و سه RowAxis partition | Metric/Dimension باز | یادداشت واحد نزدیک جدول باید با محدوده و معنای دقیقش تطبیق داده شود | تاریخ و audit status دیده می‌شود؛ YTD/STANDALONE باز |
| T06 | C, E, G, I | 4 | چهار slot متناوب؛ Headerهای تاریخ/گروه در دو سطح؛ black columns excluded | دسته‌بندی معنایی هر slot و Metric ردیف‌ها هنوز به mapping مصوب نیاز دارد | یادداشت واحد در A237 candidate evidence | تاریخ‌های Header موجود؛ معنای هر ستون و دورهٔ قابل‌تفسیر باید جداگانه ثبت شود |
| T07 | C | 1 | HeaderPath و RowAxis هفت‌ردیفی با marker A268 | Metricها و Dimensionهای نوع سپرده باید canonical شوند | یادداشت واحد در A265 candidate evidence | Header تاریخ دارد؛ duration_basis و period semantics باز |
| T08 | B | 1 | Header یک‌سطحی؛ RowAxis چهار ردیفی؛ C:F خارج محدوده | Metric هر ردیف باز | یادداشت واحد در A278 candidate evidence | تاریخ Header قابل‌مشاهده؛ duration_basis نامشخص |
| T09 | C | 1 | HeaderPath و RowAxis شش‌ردیفی | Metricهای حق‌الوکاله/کفایت سرمایه باید جداگانه map شوند | یادداشت واحد در A301 candidate evidence | Header دورهٔ 6 ماهه دارد؛ آیا مقدار مستقل دوره یا تجمعی است، از این گزارش به‌تنهایی قطعی نیست |
| T10 | D | 1 | Header چندستونی در A313:D313؛ RowAxis دارای یک marker و 18 label | Metricها از نام تسهیلات قابل حدس نیستند؛ mapping صریح لازم است | یادداشت واحد در A312 candidate evidence | Header دورهٔ 6 ماهه؛ YTD/STANDALONE و scope زمانی نیازمند rule |
| T11 | C | 1 | Header در C336 و سه ردیف Yellow | Metricها باید جداگانه map شوند | یادداشت واحد در A335 candidate evidence | Header دورهٔ 6 ماهه؛ duration_basis باز |
| T12 | G:I | 3 | Headerهای چندسطحی و merge؛ RowAxis در A:B؛ Black C:F excluded | معنای سه slot و ردیف‌های شرکت‌های سرمایه‌پذیر باید Dimension/Metric شوند | یادداشت واحد در A352 candidate evidence | Headerهای هر slot باید به دوره/وضعیت دقیق resolve شوند |
| T13 | C | 1 | Header در C361؛ دو partition؛ A364 excluded | Metric درآمد/هزینهٔ عملیاتی و جمع‌ها نیازمند mapping مجزا و کنترل double-counting | یادداشت واحد در A360 candidate evidence | تاریخ Header قابل‌مشاهده؛ duration_basis باز |
| T14 | C | 1 | Header و دو ردیف Yellow | Metricهای دو ردیف باید canonical شوند | یادداشت واحد در A375 candidate evidence | تاریخ Header و duration_basis نیازمند تثبیت |
| T15 | C | 1 | Header و یک ردیف Yellow | Metric نیازمند mapping | یادداشت واحد در A385 candidate evidence | تاریخ Header و duration_basis نیازمند تثبیت |
| T16 | C | 1 | Header و سه ردیف Yellow؛ thin border پیوسته | Metricهای سه ردیف نیازمند mapping | یادداشت واحد در A394 candidate evidence | تاریخ Header و duration_basis نیازمند تثبیت |
| T17 | A:E | 5 | Header آبی و پنج مقدار Gray؛ Yellow ندارد؛ RowAxis کلاسیک ندارد | هر ستون احتمالاً یک مفهوم مستقل است، اما Metricها فقط از Headerهای دقیق قابل تعیین‌اند؛ تا آن زمان BLOCK | واحد/scale باید از Header/یادداشت معتبر استخراج و تأیید شود | تاریخ/افق زمانی هر Header باید مستقل resolve شود |

### 26.3 قواعد تصمیم برای تکمیل Mapping

برای هر ColumnSlot باید این رکوردها پیش از approval کامل شوند:
1. هویت TemplateVersion، worksheet و table/layout node.
2. RowAxisPath کامل یا برای ساختار بدون Yellow، نقش صریح alternative row identity.
3. HeaderPath کامل، مرتب و resolved؛ merged cells فقط از anchor/path تعریف‌شده استفاده کنند.
4. Metric canonical و در صورت لزوم DimensionSet canonical؛ نام فارسی ردیف به‌تنهایی شناسهٔ Metric نیست.
5. unit، scale و measurement basis؛ یادداشت «میلیون» فقط وقتی قابل استفاده است که scope آن به همان table/slot اثبات شود.
6. Jalali period و duration_basis مستقل برای هر slot؛ Header date به‌تنهایی YTD یا STANDALONE را ثابت نمی‌کند.
7. audit/restatement/source revision provenance از metadata filing، نه از رنگ یا صرفاً متن Header.
8. value-state rule برای numeric، explicit zero، Gray blank=zero طبق Rule 7، NULL، absent و excluded.

اگر یکی از این اجزا برای Fact موردنظر نامعلوم باشد، همان mapping در حالت BLOCKED می‌ماند و نباید مقدار canonical تولید کند.

### 26.4 جمع‌بندی آمادگی

- **40/40 ColumnSlot** از نظر موقعیت ساختاری قابل‌شناسایی‌اند.
- هیچ‌یک از این 40 مورد صرفاً با گزارش ساختاری، برای ingestion نهایی به‌طور کامل از نظر Metric + Dimension + unit/scale + period/duration_basis + provenance اثبات نشده‌اند.
- T01 مناسب‌ترین fixture برای پیاده‌سازی آزمایشی direct mapping است، ولی حتی آن نیز پیش از تعیین temporal basis و provenance، فقط fixture ساختاری است.
- T17 باید با alternative row identity صریح مدل شود؛ نباید با جعل Yellow/RowAxis عادی normalize شود.
- هیچ evidence برای Multi-input Fact ایجاد نشده؛ 40 slot مشاهده‌شده، 40 ورودی بالقوهٔ مستقل‌اند، نه شاهد ترکیب چند ورودی در یک Fact.

**قدم بعدی:** به‌جای بررسی دوبارهٔ workbook، یک «Mapping Decision Register» برای T01 و T03 ساخته شود و فقط فیلدهای semantic واقعاً لازم برای این دو fixture تعیین شوند. پس از اثبات یک direct mapping، الگو به candidateهای دیگر تعمیم داده شود. Provenance CODAL همچنان یک workstream مستقل و مسدودکنندهٔ ingestion نهایی است.

**وضعیت:** ساختار 40 ColumnSlot ثبت شد؛ Semantic Mapping هنوز BLOCKED/INCOMPLETE و Gate 7 PARTIAL / OPEN است. طرح فیزیکی همچنان PROPOSED. هیچ کد، ORM، schema، migration، دیتابیس یا تستی تغییر نکرد/اجرا نشد.


## 27. T01 — Row-level Semantic Mapping Readiness Register — 2026-11-19

### 27.1 شواهد Header ودو ColumnSlot

T01 محدودهٔ `Recovered_Sheet1!A10:D42` دارد. Headerها:

| Slot | Header level 1 | Header level 2 | Interpretation ثبت‌شده از متن |
|---|---|---|---|
| B | دوره منتهي به ۱۴۰۳/۰۶/۳۱ | حسابرسی نشده | گزارش‌شده برای تاریخ پایان ۱۴۰۳/۰۶/۳۱؛ وضعیت حسابرسی نشده |
| D | تجدید ارائه شده ۱۴۰۲/۱۲/۲۹ | حسابرسی شده | نسخه/مقایسهٔ تجدیدارائه‌شده با تاریخ ۱۴۰۲/۱۲/۲۹؛ وضعیت حسابرسی شده |

این دو ستون دو observation مستقل‌اند و نباید به‌عنوان دو input یک Fact ادغام شوند. تفاوت تاریخ و وضعیت audit در Header صریح است. از Header به‌تنهایی نمی‌توان نتیجه گرفت B مقدار سه‌ماهه، شش‌ماهه، YTD یا standalone است؛ همچنین D را نباید بدون rule مالی به‌عنوان دورهٔ هم‌طول B تفسیر کرد. هر دو slot از نظر period semantics برای ingestion نهایی BLOCKED هستند تا نوع گزارش و duration basis از metadata/قاعدهٔ معتبر گزارش اثبات شود.

سلول A9 متن `کلیه مبالغ درج شده به میلیون` دارد؛ بنابراین scale «میلیون» به‌عنوان note مشاهده شده است، اما متن ثبت‌شده currency را مشخص نمی‌کند. برای ردیف‌های EPS، خود label واحد ریال را صریح می‌گوید و این واحد بر note عمومی scale اعمال نمی‌شود. واحد ردیف سرمایه نیز از این شواهد به‌تنهایی قطعی نیست.

### 27.2 RowAxis و row labelها

| Parent RowAxis node | Leaf rows | Leaf label / family | Semantic mapping status |
|---|---|---|---|
| A12 — عملیات در حال تداوم | 13 | درآمد تسهیلات اعطایی و سپرده‌گذاری و اوراق بدهی | label مشخص؛ canonical Metric و unit/currency هنوز تصویب نشده |
| A12 | 14 | هزینه سود سپرده‌ها | label مشخص؛ canonical Metric و sign convention باید تثبیت شود |
| A12 | 15 | خالص درآمد تسهیلات و سپرده‌گذاری | subtotal/derived-like line؛ Metric مستقل فقط با تصمیم catalog و double-count policy |
| A12 | 16 | درآمد کارمزد | label مشخص؛ canonical Metric باز |
| A12 | 17 | هزینه کارمزد | label مشخص؛ sign convention باز |
| A12 | 18 | خالص درآمد کارمزد | subtotal line؛ مستقل بودن Metric و double-count policy لازم |
| A12 | 19 | خالص سود (زیان) سرمایه‌گذاری‌ها | label مشخص؛ canonical Metric باز |
| A12 | 20 | خالص سود (زیان) مبادلات و معاملات ارزی | label مشخص؛ canonical Metric باز |
| A12 | 21 | سایر درآمدها و هزینه‌های عملیاتی | label مشخص؛ canonical Metric باز |
| A12 | 22 | جمع درآمدهای عملیاتی | total line؛ mapping مستقل و کنترل دوباره‌شماری لازم |
| A12 | 23 | خالص سایر درآمدها و هزینه‌ها | subtotal line؛ mapping مستقل و کنترل دوباره‌شماری لازم |
| A12 | 24 | هزینه‌های اداری و عمومی | label مشخص؛ canonical Metric باز |
| A12 | 25 | هزینه مطالبات مشکوک‌الوصول | label مشخص؛ canonical Metric باز |
| A12 | 26 | هزینه‌های مالی | label مشخص؛ canonical Metric باز |
| A12 | 27 | هزینه استهلاک | label مشخص؛ canonical Metric باز |
| A12 | 28 | سود (زیان) عملیات در حال تداوم قبل از مالیات | subtotal/result line؛ metric و double-count policy لازم |
| A12 | 29 | مالیات بر درآمد سال جاری | label مشخص؛ canonical Metric باز |
| A12 | 30 | مالیات بر درآمد سال‌های قبل | label مشخص؛ canonical Metric باز |
| A12 | 31 | سود (زیان) خالص عملیات در حال تداوم | result line؛ metric و double-count policy لازم |
| A32 — عملیات متوقف شده | 33 | سود (زیان) خالص عملیات متوقف شده | result line؛ canonical Metric باز |
| A32 | 34 | سود (زیان) خالص | result line؛ رابطه‌اش با ردیف 31 و 33 باید در catalog تعریف شود، نه از عدد حدس زده شود |
| A35 — سود (زیان) پایه هر سهم (ریال) | 36 | عملیاتی (ریال) | label صریحاً Rial را تعیین می‌کند؛ Metric/EPS basis و temporal semantics باز |
| A35 | 37 | غیرعملیاتی (ریال) | Rial صریح؛ Metric/EPS basis و temporal semantics باز |
| A35 | 38 | ناشی از عملیات در حال تداوم (ریال) | Rial صریح؛ Metric/EPS basis و temporal semantics باز |
| A35 | 39 | ناشی از عملیات متوقف شده (ریال) | Rial صریح؛ Metric/EPS basis و temporal semantics باز |
| A35 | 40 | سود (زیان) پایه هر سهم (ریال) | Rial صریح؛ تعریف canonical EPS و basis باز |
| A35 | 41 | سود (زیان) خالص هر سهم — ریال | Rial صریح؛ تعریف canonical EPS و basis باز |
| A35 | 42 | سرمایه | unit/scale و اینکه سرمایه به‌صورت چه مبنای مقداری گزارش شده، اثبات نشده |

### 27.3 وضعیت value و provenance

- 28 leaf row label زرد و دو slot مقداری B/D از نظر ساختاری روشن‌اند؛ هر دو slot برای هر leaf row یک candidate مستقل می‌سازند.
- 56 سلول Gray مقداری در B/D وجود دارد؛ هیچ Gray blank در T01 وجود ندارد. بنابراین Rule 7 در T01 trigger نمی‌شود.
- ستون C کاملاً Black و excluded است؛ با وجود اعداد ذخیره‌شده در آن، هیچ‌کدام مجاز به استخراج نیستند.
- ستون E بیرون محدودهٔ T01 است؛ Header درصد تغییر و مقادیر uncolored آن به extraction اضافه نمی‌شوند.
- در workbook formula cell وجود ندارد؛ با این حال وجود اعداد در Gray cells اثبات‌کنندهٔ منبع/روش محاسبه نیست.
- Headerهای audit status، وضعیت همان slot را نشان می‌دهند؛ اما provenance کامل شامل filing identity، revision identity و ranking نهایی audited/restated را جایگزین نمی‌کنند.

### 27.4 تصمیم‌های لازم پیش از تصویب T01

1. **Report period:** آیا گزارش مربوط به ۶ ماه منتهی به ۱۴۰۳/۰۶/۳۱ است؟ مدرک باید از خود metadata/عنوان رسمی گزارش یا قرارداد report type بیاید؛ صرف تاریخ پایان کافی نیست.
2. **duration_basis:** آیا B برای ردیف‌های جریان سود و زیان YTD است؟ آیا ردیف‌های EPS نیز همان basis را دارند؟ D برای هر ردیف چه دوره‌ای را پوشش می‌دهد؟ این‌ها باید با نوع صورت مالی و قواعد زمانی مصوب پاسخ داده شوند.
3. **Currency/scale:** آیا note «به میلیون» به معنی میلیون ریال است؟ این گزارش فقط عبارت «به میلیون» را در A9 ثبت کرده؛ currency را حدس نمی‌زنیم. EPS ردیف‌های 36–41 به‌طور صریح Rial است.
4. **Capital row:** واحد و measurement basis ردیف 42 باید از مستند معتبر گزارش روشن شود.
5. **Metric catalog:** برای leafها canonical Metric ID و برای موارد لازم DimensionSet تعریف شود. نام row label فقط source label است، نه canonical ID.
6. **Sign/aggregation policy:** درآمد/هزینه، EPS و total/subtotalها باید sign convention و double-count policy مستقل داشته باشند.
7. **Provenance:** شناسهٔ filing، revision/correction identity، audit status و ranking باید از CODAL metadata به هر observation متصل شود.

### 27.5 خروجی فعلی T01

- **ساختار:** ACCEPTED AS STRUCTURAL FIXTURE.
- **RowAxis:** سه parent node و 28 leaf row مشخص.
- **ColumnSlot:** B و D مستقل و دقیقاً resolve شده‌اند.
- **Semantic mapping:** PARTIAL؛ source labelها ثبت شده‌اند ولی canonical Metric/Dimension کامل نیست.
- **Period/duration_basis:** BLOCKED.
- **Currency/scale:** PARTIAL؛ scale عمومی «میلیون» مشاهده شده؛ currency نامعلوم؛ EPS واحد صریح ریال دارد؛ ردیف 42 نامعلوم.
- **Provenance/revision:** BLOCKED برای ingestion نهایی.
- **Ingestion:** ممنوع تا رفع موانع فوق. هیچ مقدار نمونه‌ای به FinancialFact تبدیل نشده است.

**قدم بعدی:** بررسی T03 با همین روش، اما با تمرکز بر دو ستون B/C، سه RowAxis group و اثر header داخلی A95:C95. پس از آن دو fixture از نظر پوشش مشترک و تفاوت‌های واقعی مقایسه شوند.

هیچ کد، ORM، schema، migration، دیتابیس یا تستی در این مرحله تغییر نکرد/اجرا نشد.


## 28. T03 — Row-level Semantic Mapping Readiness Register — 2026-11-19

### 28.1 شواهد Header وColumnSlotها

T03 محدودهٔ `Recovered_Sheet1!A79:C119` دارد. ستون A شرح و دو ستون مقداری مستقل‌اند:

| Slot | Header level 1 | Header level 2 | Interpretation مشاهده‌شده |
|---|---|---|---|
| B | دوره منتهي به ۱۴۰۳/۰۶/۳۱ | حسابرسی نشده | تاریخ ۱۴۰۳/۰۶/۳۱؛ وضعیت حسابرسی‌نشده |
| C | تجدید ارائه شده ۱۴۰۲/۱۲/۲۹ | حسابرسی شده | تاریخ ۱۴۰۲/۱۲/۲۹؛ تجدیدارائه‌شده و حسابرسی‌شده |

D و E بیرون از مرز T03 هستند؛ با وجود Header و دادهٔ عددی در آن‌ها، وارد mapping این candidate نمی‌شوند. B و C دو observation مستقل‌اند.

سلول A78 متن `کلیه مبالغ درج شده به میلیون` دارد. بنابراین scale میلیون مشاهده شده، اما currency از همین note به‌تنهایی اثبات نمی‌شود.

### 28.2 RowAxis سه‌گروهی

| Parent node | Leaf rows | Leaf labels | Mapping status |
|---|---|---|---|
| A81 — دارایی‌ها | 82–94 | موجودی نقد؛ مطالبات از بانک‌ها و سایر مؤسسات اعتباری؛ مطالبات از دولت؛ تسهیلات اعطایی و مطالبات از اشخاص دولتی؛ تسهیلات اعطایی و مطالبات از اشخاص غیردولتی؛ سرمایه‌گذاری در سهام و سایر اوراق بهادار؛ مطالبات از شرکت‌های فرعی و وابسته؛ سایر حساب‌های دریافتنی؛ دارایی‌های ثابت مشهود؛ دارایی‌های نامشهود؛ سپرده قانونی؛ سایر دارایی‌ها؛ جمع دارایی‌ها | ساختار 13 leaf روشن؛ Metric ID و policy جمع دارایی‌ها باز |
| A96 — حقوق مالکانه | 97–107 | سرمایه؛ افزایش سرمایه در جریان؛ صرف سهام؛ اندوخته صرف سهام؛ اندوخته قانونی؛ سایر اندوخته‌ها؛ مازاد تجدید ارزیابی دارایی‌ها؛ تفاوت تسعیر ارز؛ سود (زیان) انباشته؛ سهام خزانه؛ جمع حقوق مالکانه | ساختار 11 leaf روشن؛ canonical Metric و sign/presentation policy باز |
| A108 — بدهی‌ها | 109–119 | بدهی به بانک‌ها و سایر مؤسسات اعتباری؛ سپرده‌های مشتریان؛ سود سهام پرداختنی؛ اوراق بدهی؛ ذخیره مالیات عملکرد؛ ذخایر و سایر بدهی‌ها؛ ذخیره مزایای پایان خدمت و تعهدات بازنشستگی کارکنان؛ جمع بدهی‌های قبل از حقوق صاحبان سپرده‌های سرمایه‌گذاری؛ حقوق صاحبان سپرده‌های سرمایه‌گذاری؛ جمع بدهی‌ها؛ جمع بدهی‌ها و حقوق مالکانه | ساختار 11 leaf روشن؛ canonical Metric و policy جمع‌ها باز |

جمعاً 35 leaf row و 3 parent node ثبت می‌شود. A95:C95 یک ردیف Header/مرزبندی داخلی است، نه leaf مالی:
- A95 = «حقوق مالکانه و بدهی‌ها»؛
- B95 و C95 تکرار Headerهای B79 و C79 هستند و طبق تصمیم مالک نادیده گرفته می‌شوند؛
- A95 مرز ساختاری بین گروه دارایی‌ها و دو گروه بعدی را مشخص می‌کند؛ گروه A81 به ردیف 94 ختم می‌شود.
- D95 خارج محدودهٔ T03 است.

### 28.3 نوع زمانی و واحد

عنوان اصلی T03 «صورت وضعیت مالی» است و هر دو Header به تاریخ مشخص اشاره می‌کنند. بنابراین semantic candidate قوی برای این جدول **INSTANT / point-in-time balance** است، نه DURATION؛ در صورت تأیید accounting contract، هر Fact به period/date همان slot متصل می‌شود و duration_basis برای آن applicable نخواهد بود. متن «دوره منتهی به» در Header به‌تنهایی نباید این جدول را به YTD تبدیل کند.

این تشخیص از ماهیت صورت وضعیت مالی ناشی می‌شود، اما تا زمان ثبت rule مصوب ReportType/Metric در Interpretation Standard، وضعیت temporal mapping **PROPOSED, NOT APPROVED** باقی می‌ماند.

Scale note «به میلیون» در A78 ثبت شده؛ currency نامعلوم است. همهٔ 70 سلول Gray در B/C عددی و دارای مقدار ذخیره‌شده‌اند؛ Gray blank وجود ندارد و Rule 7 فعال نمی‌شود.

### 28.4 Value, exclusion و provenance

- 35 leaf × دو slot = 70 observation candidate مستقل.
- B و C باید period/status خود را جداگانه حفظ کنند؛ C تجدیدارائه‌شده است، اما provenance کامل revision identity و ranking باید از metadata CODAL بیاید.
- هیچ‌یک از D/E خارج از border، حتی اگر Header و عدد داشته باشند، وارد Template T03 نمی‌شود.
- هیچ Black cell در محدوده نیست؛ هیچ formula cell در workbook وجود ندارد.
- جمع دارایی‌ها (ردیف 94)، جمع حقوق مالکانه (107)، جمع بدهی‌ها (118) و جمع بدهی‌ها و حقوق مالکانه (119) باید Metricهای مستقل یا کنترل‌های سازگاری با سیاست صریح باشند؛ نباید هم‌زمان به‌صورت اجزای قابل‌جمع دوباره‌شماری شوند.
- رابطهٔ ترازنامه‌ای `Assets = Liabilities + Equity` می‌تواند validation invariant باشد، ولی خود این invariant جایگزین mapping ردیف‌ها یا مجوز ساخت مقدار missing نیست.

### 28.5 خروجی فعلی T03

- **ساختار:** ACCEPTED AS STRUCTURAL FIXTURE.
- **RowAxis:** سه parent node، 35 leaf row؛ ردیف 95 به‌عنوان Header/boundary غیرمالی.
- **ColumnSlot:** B و C مستقل و resolve شده‌اند؛ D/E excluded.
- **Temporal type:** INSTANT candidate قوی، اما نیازمند approval در Interpretation Standard.
- **Unit/scale:** scale میلیون مشاهده شده؛ currency نامعلوم.
- **Metric/Dimension:** source labelها روشن‌اند؛ canonical Metric/Dimension و جمع‌ها هنوز نیازمند catalog mapping.
- **Provenance/revision:** BLOCKED برای ingestion نهایی.
- **Ingestion:** ممنوع تا تصویب currency، temporal rule، canonical mapping و CODAL provenance.

### 28.6 مقایسهٔ T01 و T03 و نتیجهٔ طراحی

| Concern | T01 — صورت سود و زیان | T03 — صورت وضعیت مالی | نتیجه برای قرارداد |
|---|---|---|---|
| RowAxis | 3 گروه / 28 leaf | 3 گروه / 35 leaf، با یک Header داخلی | مدل باید parent/leaf و non-data structural row را پشتیبانی کند |
| ColumnSlot | B و D | B و C | هر slot مستقل و دارای HeaderPath کامل است |
| Time semantics | DURATION محتمل؛ YTD/STANDALONE هنوز تعیین نشده | INSTANT محتمل؛ duration_basis نامرتبط در صورت approval | temporal type باید per Metric/Fact یا semantic mapping تعیین شود، نه یک فیلد کلی برای ReportVersion |
| Unit | note میلیون؛ EPS ردیف‌های 36–41 صریحاً ریال؛ ردیف 42 نامعلوم | note میلیون؛ currency نامعلوم | واحد و scale باید به mapping/metric level متصل شوند؛ note scope باید اثبات شود |
| Header exception | دو سطح Header با وضعیت audit | دو سطح Header با وضعیت audit + row 95 تکراری/مرزی | HeaderPath و structural row role باید صریح version شوند |
| Aggregation | subtotal/result و EPS | total rows و balance invariant | metric role و double-count policy لازم است |
| Provenance | ستون D تجدیدارائه‌شده/حسابرسی‌شده | ستون C تجدیدارائه‌شده/حسابرسی‌شده | Header status کافی برای revision identity/ranking نیست |

**نتیجه:** T01 و T03 دو fixture مکمل‌اند و نشان می‌دهند قرارداد واحد باید هر دو DURATION و INSTANT را پشتیبانی کند، RowAxis hierarchy را از structural header row جدا سازد و unit/scale و provenance را از سطح ReportVersion به سطح slot/mapping محدود نکند. با این حال، هیچ‌یک هنوز برای ingestion نهایی تصویب نشده‌اند.

**قدم بعدی:** تثبیت قرارداد معنایی مشترک برای Template/Interpretation: تعریف صریح TemporalType (INSTANT/DURATION)، scope واحد/scale، HeaderPath، RowAxisPath، structural non-data rows و metric aggregation role؛ سپس reconciliation با DB-DES-008/013/014 و DB-ING-006/Task 033. تا آن زمان Gate 7 PARTIAL/OPEN و physical design PROPOSED باقی می‌مانند.

هیچ کد، ORM، schema، migration، دیتابیس یا تستی تغییر نکرد/اجرا نشد.


## 29. قرارداد معنایی مشترک برای Template و Interpretation — 2026-11-19

### 29.1 هدف و مرز

این بخش نتیجهٔ تطبیق T01/T03 با DB-DES-008، DB-DES-011، DB-DES-013 و DB-DES-014 است. هدف، تثبیت قرارداد منطقی مشترک پیش از هر تصمیم نهایی دربارهٔ جدول‌های فیزیکی Semantic Mapping است.

این قرارداد ساختار فیزیکی Template را از معنای مالی جدا نگه می‌دارد؛ معنای هر مشاهده را در تقاطع RowAxis و HeaderPath و در context جدول تعیین می‌کند؛ و با temporal contract پذیرفته‌شدهٔ DB-DES-011 سازگار است. این بخش هیچ مجوزی برای تکمیل حدسی، ingestion، ORM، migration یا تغییر DB ایجاد نمی‌کند.

### 29.2 قرارداد TemporalType و FinancialPeriod

1. TemporalType فقط دو مقدار کنترل‌شده دارد: INSTANT و DURATION.
2. نوع زمانی از معنای canonical Metric و rule مصوب Interpretation Standard تعیین می‌شود؛ عنوان فایل، عنوان کلی گزارش، شماره فصل یا محل سلول به‌تنهایی کافی نیست.
3. FinancialPeriod بازهٔ واقعی Jalali را نگه می‌دارد: INSTANT تاریخ شروع و پایان یکسان دارد؛ DURATION تاریخ شروع و پایان واقعی و معتبر دارد.
4. duration_basis فقط به Fact از نوع DURATION تعلق دارد و برای هر Fact باید صریحاً YTD یا STANDALONE باشد، هرجا که این تمایز برای Metric کاربرد دارد.
5. برای INSTANT، duration_basis برابر NULL / NOT_APPLICABLE است؛ مقدار ساختگی مانند STANDALONE برای آن ذخیره نمی‌شود.
6. Header که فقط تاریخ پایان را نشان می‌دهد، نه شروع بازه را اثبات می‌کند و نه YTD/STANDALONE را. تاریخ‌های واقعی و basis باید با rule مصوب report family/template و شواهد معتبر حل شوند.
7. نوع زمانی در سطح ReportVersion به‌صورت یک مقدار مشترک تحمیل نمی‌شود؛ یک گزارش می‌تواند Factهای INSTANT و DURATION داشته باشد. هر mapping باید نوع زمانی سازگار با Metric خود را resolve کند.

**اعمال به fixtureها:** T01 صورت سود و زیان، candidate از نوع DURATION است ولی بازه و basis آن هنوز تصویب نشده؛ T03 صورت وضعیت مالی، candidate قوی INSTANT است ولی rule آن تا تصویب Interpretation Standard نهایی نیست.

### 29.3 قرارداد HeaderPath و ColumnSlot

1. ColumnSlot هویت فیزیکی یک موقعیت ستونی در یک layout node است؛ به‌تنهایی Metric یا FinancialFact نیست.
2. HeaderPath برای هر slot، زنجیرهٔ مرتب و کامل Headerها از بالاترین سطح مؤثر تا سطح leaf است.
3. سلول mergeشده از anchor و topology مصوب resolve می‌شود؛ سلول‌های خالی ناشی از merge، Header مستقل یا مقدار جایگزین تولید نمی‌کنند.
4. Header inheritance فقط طبق OWN/INHERIT در DB-DES-008 و با یکسان بودن کامل تعداد/ترتیب ستون، HeaderPath، واحد/scale، temporal meaning، scenario و slot role مجاز است.
5. Headerهای تاریخ، وضعیت حسابرسی، تجدید ارائه، سناریو، نوع سنجه و واحد باید در مسیر کامل یا rule مصوب قابل بازیابی باشند؛ هر slot مستقل resolve می‌شود.
6. ستون خارج از bounds یا فاقد extraction span مصوب، حتی اگر داده یا Header داشته باشد، وارد mapping نمی‌شود.

### 29.4 قرارداد RowAxisPath و ردیف‌های غیرمالی

1. RowAxisPath زنجیرهٔ مرتب parent-to-leaf از تمام ancestorهای مؤثر تا ردیف داده است؛ نگهداری صرف leaf label کافی نیست.
2. هر node ساختاری باید نقش کنترل‌شده داشته باشد؛ حداقل نقش‌های منطقی:
   - GROUP_HEADER: عنوان گروه/والد؛
   - DATA_ROW: ردیف دارای مشاهدهٔ مالی؛
   - COLUMN_HEADER: Header ستونی یا Header تکرارشدهٔ داخلی؛
   - SEPARATOR: جداکنندهٔ ساختاری؛
   - EXCLUDED: خارج از scope استخراج.
3. این نقش‌ها، نقش ساختاری‌اند و نباید با Metric، subtotal یا aggregation role یکی شوند.
4. Header داخلی تکراری مانند B95/C95 در T03 باید به‌عنوان ساختار Header/boundary ثبت شود، نه leaf مالی و نه Header جدید مستقل برای ColumnSlot.
5. ردیف‌های Black/uncolored و هر سلول خارج از extraction mask، طبق تصمیم‌های مالک و قرارداد Template از mapping کنار گذاشته می‌شوند.
6. استثنای فاقد Yellow مانند T17 نباید با RowAxis جعلی normalize شود. برای آن، mapping فقط با یک AlternativeRowIdentity صریح و نسخه‌دار که از Header/ساختار مصوب به‌دست آمده باشد مجاز است؛ تا آن زمان BLOCKED است.
7. RowAxisPath و HeaderPath هر دو بخشی از کلید scope معنایی‌اند. هیچ row label یا column label به‌تنهایی کلید mapping نیست.

### 29.5 قرارداد Unit, Currency, Scale و Measurement Basis

1. هر SemanticMapping باید واحد canonical، currency در صورت پولی بودن، scale و measurement basis لازم را به‌طور صریح تعیین کند.
2. این ویژگی‌ها به سطح mapping در تقاطع RowAxisPath و HeaderPath تعلق دارند؛ نباید به کل ReportVersion یا کل workbook تعمیم داده شوند.
3. یادداشت واحد در سطح جدول فقط وقتی برای یک mapping قابل اعمال است که scope آن به همان table/node و slot/ردیف اثبات و در rule ثبت شده باشد.
4. واحد صریح یک ردیف می‌تواند بر یادداشت عمومی جدول تقدم داشته باشد، مشروط بر اینکه این تقدم در rule مصوب مشخص باشد. مثال T01: EPS ردیف‌های 36–41 صریحاً Rial هستند؛ note «به میلیون» به‌تنهایی مجوز تبدیل آن‌ها به میلیون واحد پولی نیست.
5. «میلیون» scale را نشان می‌دهد، نه currency را. از آن نمی‌توان ریال/تومان یا ارز دیگر را حدس زد.
6. فرمت عددی Excel، بزرگی مقدار، صنعت شرکت یا مجاورت سلول‌ها به‌تنهایی مبنای استنتاج واحد/scale نیست.
7. اگر هر یک از واحد، currency، scale یا measurement basis لازم نامعلوم یا متعارض باشد، همان mapping BLOCKED می‌ماند و هیچ Fact canonical تولید نمی‌شود.

### 29.6 قرارداد Metric Role و Aggregation

1. مفهوم مالی هر DATA_ROW با canonical Metric و در صورت نیاز DimensionSet تعیین می‌شود؛ label منبع به‌تنهایی شناسهٔ Metric نیست.
2. نقش تجمیعی Metric/ردیف باید جدا از نقش ساختاری RowAxis ثبت شود. نقش‌های منطقی پیشنهادی برای catalog/mapping:
   - COMPONENT: جزء/قلم مستقل؛
   - SUBTOTAL: جمع میانی؛
   - TOTAL: جمع نهایی یا کل؛
   - RATIO_OR_PER_SHARE: نسبت، نرخ یا مقدار به‌ازای هر سهم/واحد؛
   - BALANCE_CONTROL: مقدار یا رابطهٔ کنترلی؛
   - MEMORANDUM: قلم یادداشتی/اطلاعاتی غیرقابل‌جمع؛
   - NON_ADDITIVE: مقدار غیرجمع‌پذیر یا دارای قاعدهٔ تجمیع خاص.
3. این فهرست، قرارداد مفهومی برای جلوگیری از double-counting است؛ هنوز catalog نهایی یا enum فیزیکی تصویب نشده است.
4. SUBTOTAL و TOTAL می‌توانند در صورت نیاز به‌عنوان Fact ورودی مستقل حفظ شوند، اما در aggregationهای runtime نباید هم‌زمان با اجزای تشکیل‌دهنده دوباره‌شماری شوند.
5. RATIO_OR_PER_SHARE، نرخ‌ها و EPS با جمع سادهٔ اقلام قابل‌تجمیع نیستند.
6. کنترل‌هایی مانند Assets = Liabilities + Equity فقط invariant اعتبارسنجی‌اند؛ این روابط مجوز محاسبه و پرکردن مقدار missing یا جایگزینی منبع نیستند.
7. هر mapping باید sign convention، additive/non-additive behavior و duplicate/double-count policy لازم را روشن کند؛ نبود آن مانع approval همان mapping است.

### 29.7 قرارداد SemanticMapping و Provenance

هر mapping قابل‌تصویب باید دست‌کم به این context نسخه‌دار و کامل مقید باشد:
- InterpretationStandardVersion و TemplateVersion؛
- company/report family و layout/table/sub-table node؛
- RowAxisPath کامل یا AlternativeRowIdentity مصوب؛
- ColumnSlot و HeaderPath کامل؛
- canonical FinancialMetric و DimensionSet؛
- TemporalType، FinancialPeriod و duration_basis در صورت کاربرد؛
- unit، currency، scale و measurement basis؛
- value-state policy و aggregation/sign policy؛
- source revision/audit provenance موردنیاز.

برای هر تقاطع استخراجی باید دقیقاً یک mapping مصوب وجود داشته باشد. صفر یا بیش از یک match، ambiguity و reject است. Provenance هر ورودی مستقل حفظ می‌شود؛ چند ColumnSlot یا چند تاریخ به‌خودی‌خود Multi-input Fact نیستند. Multi-input تا ارائهٔ نمونهٔ واقعی و تعریف صریح رابطهٔ چندمنبعی UNPROVEN می‌ماند.

### 29.8 Reconciliation با اسناد موجود و وضعیت Task 033

- **DB-DES-008:** مالک ساختار فیزیکی Template، layout node، Header binding، ColumnSlot و extraction span باقی می‌ماند. این قرارداد معنای Metric را داخل ColumnSlot قرار نمی‌دهد و RowAxisPath را به‌عنوان لایهٔ معنایی مستقل لازم می‌داند.
- **DB-DES-011:** مرجع قطعی TemporalType، FinancialPeriod و fact-level duration_basis است؛ این بخش آن را با Header/Metric mapping پیوند می‌دهد، نه اینکه جایگزین کند.
- **DB-DES-013:** Template Resolver باید دقیق، نسخه‌دار و fail-closed بماند. شناسایی candidate یا شباهت ظاهری هرگز SemanticMapping را جایگزین نمی‌کند؛ عدم تطبیق قطعی یا ساختار ناشناخته، کل گزارش را متوقف می‌کند.
- **DB-DES-014:** قرارداد دو‌محورهٔ RowAxisPath + HeaderPath و mapping نسخه‌دار حفظ می‌شود؛ این بخش نقش‌های ساختاری و aggregation و temporal/unit scope را صریح‌تر می‌کند، بدون اینکه schema فیزیکی را نهایی کند.
- **DB-ING-006 / Task 033:** همچنان PARTIAL است. گزارش متنی Parsian برای تحلیل ساختار و تصمیم‌های مالک مبنای این مرحله است، اما جای اجرای detector/reader روی bytes فایل، تأیید نهایی bounds/template، مقایسه با workbook مستقل دورهٔ بعد و fixture end-to-end را نمی‌گیرد. هیچ heuristic عمومی یا نتیجهٔ ساختاری به‌تنهایی این gate را نمی‌بندد.

### 29.9 تصمیم نهایی این مرحله

- قرارداد معنایی مشترک در سطح منطقی **DEFINED / PROPOSED FOR PHYSICAL DESIGN** است.
- T01 و T03 دو fixture مکمل برای DURATION و INSTANT، RowAxis سلسله‌مراتبی، HeaderPath مستقل، scope واحد و aggregation هستند؛ هیچ‌کدام مجوز ingestion نهایی نیستند.
- Gate 7 همچنان PARTIAL/OPEN؛ Gate 8 و طراحی فیزیکی همچنان PROPOSED/OPEN.
- گام بعدی: ساخت ماتریس تصمیم mapping برای T01/T03 در سطح row/slot، با وضعیت هر فیلد (PROVEN / PROPOSED / BLOCKED) و ruleهای لازم؛ سپس انتخاب کوچک‌ترین direct mapping بدون ابهام برای fixture end-to-end، مشروط به بسته‌شدن پیش‌نیازهای Task 033 و provenance.
- هیچ کد، ORM، schema، migration، دیتابیس یا تستی در این مرحله تغییر نکرد/اجرا نشد.

## 30. T01/T03 Mapping Decision Matrix — 2026-11-19

### 30.1 Scope and counting

This matrix consolidates the row-level registers in Sections 27–28 and the shared contract in Section 29. It is a decision/readiness matrix, not an approved production mapping catalog.

- T01: 28 leaf rows × 2 independent slots (B, D) = 56 source observations.
- T03: 35 leaf rows × 2 independent slots (B, C) = 70 source observations.
- Combined: 63 row identities and 126 independent row-slot observations.
- T03 row 95 is a structural boundary/header repeat, not a leaf row. B95/C95 duplicate B79/C79 and are ignored.
- T01 C, T01 E, T03 D/E, all black/uncolored cells and all coordinates outside the approved candidate masks are excluded. Gray blank → zero applies only within a confirmed value slot; neither T01 nor T03 has a Gray blank.

### 30.2 Slot-level decision matrix

| Table / slot | Header evidence | RowAxis / source labels | Temporal decision | Unit / scale | Metric / aggregation | Provenance | Current disposition |
|---|---|---|---|---|---|---|---|
| T01 / B | PROVEN: period end 1403/06/31; unaudited | PROVEN structurally: A12/A32/A35 and 28 leaves | BLOCKED: DURATION candidate; exact start and YTD vs STANDALONE unresolved | PARTIAL: scale note «به million»; currency unresolved; EPS rows 36–41 explicitly Rial; row 42 unresolved | BLOCKED: canonical Metric IDs, sign rules and subtotal/result/EPS double-count policy not approved | BLOCKED: CODAL filing/revision identity and full source ranking not attached | Not ingestible |
| T01 / D | PROVEN: 1402/12/29; audited + restated | Same 28 leaf identities; independent observation from B | BLOCKED: actual comparison interval and relation to B not approved | Same row-scoped unit constraints as T01/B | BLOCKED: same row catalog and aggregation rules; no automatic comparability | BLOCKED: restatement/revision identity and ranking require source metadata | Not ingestible |
| T03 / B | PROVEN: period end 1403/06/31; unaudited | PROVEN structurally: A81/A96/A108 and 35 leaves; row 95 excluded from leaf axis | PROPOSED: INSTANT candidate from balance-sheet semantics; rule approval required | PARTIAL: scale note «به million»; currency unresolved | BLOCKED: canonical Metric IDs; totals rows 94/107/118/119 need balance/control and double-count rules | BLOCKED: CODAL filing/revision identity not attached | Not ingestible |
| T03 / C | PROVEN: 1402/12/29; audited + restated | Same 35 leaf identities; independent observation from B | PROPOSED: INSTANT candidate; date semantics require approved rule | Same row-scoped unit constraints as T03/B | BLOCKED: same metric and total/control rules; not safe to aggregate totals with components | BLOCKED: restatement/revision identity and ranking require source metadata | Not ingestible |

### 30.3 Row-family decision matrix

| Row family | T01 rows | T03 rows | Structural state | Financial interpretation state |
|---|---|---|---|---|
| Group headers | A12, A32, A35 | A81, A96, A108 | PROVEN as parent RowAxis nodes | Not FinancialFacts; do not assign Metric |
| Ordinary leaf candidates | 13–14, 16–17, 19–21, 24–27, 29–30, 33, 36–41 | 82–93, 97–106, 109–117 | PROVEN labels and row positions | Metric IDs and any required dimensions still require approved catalog mapping |
| Subtotal/result/total candidates | 15, 18, 22–23, 28, 31–34 | 94, 107, 118–119 | PROVEN source labels/positions | PROPOSED roles only; explicit metric role, sign and double-count policy required before approval |
| Non-additive / per-share | 36–41 | None specifically identified in current row register | PROVEN row labels; Rial explicitly present | EPS definition, numerator/denominator basis and temporal rule remain BLOCKED |
| Unknown measurement basis | 42 (capital) | Currency/scale scope across table | PROVEN row identity / table note only | BLOCKED until source unit and measurement basis are evidenced |
| Structural non-data row | None additional in T01 register | 95 | PROVEN non-leaf boundary; duplicate B95/C95 ignored | Never map as a FinancialFact |

### 30.4 Explicit decisions and non-decisions

1. The 126 row-slot observations are independent source observations. No pair of comparative/audited/restated columns is a multi-input Fact.
2. HeaderPath and RowAxisPath are structurally identified for these fixtures; their presence does not approve canonical Metric, Dimension, temporal basis or unit.
3. T01's period remains BLOCKED, not merely “six-month YTD”, until exact interval and basis are supported by authoritative report metadata or an approved company/report-family rule.
4. T03's INSTANT classification is PROPOSED, not approved solely by its title. The accounting/interpretation rule must be versioned.
5. «به million» is a scale note, not currency evidence. Do not infer Rial/Toman. EPS rows with explicit Rial remain row-specific exceptions; capital row 42 is blocked.
6. Total/subtotal labels are source evidence. Their aggregation roles remain unapproved until catalog mapping and double-count behavior are explicit.
7. The source report's audit/restatement header is not sufficient revision provenance. CODAL filing identity, correction linkage and publication ranking must be resolved separately.
8. No direct mapping in these fixtures currently satisfies all mandatory fields for canonical ingestion. This is a valid fail-closed result, not a reason to weaken admission.

### 30.5 Task 033 progress disposition

The T01/T03 mapping decision matrix is now complete as a readiness artifact. It resolves the next design sub-step promised in Section 29. It does not close DB-ING-006 / Task 033 because:
- the full set of 17 table and 15 sub-table candidate bounds has only spot-check evidence, not explicit owner approval of every range;
- the report-3 source hash refers to the earlier workbook version containing the experimental Sheet1; the final retained-workbook byte identity is therefore not established by that report;
- a genuinely independent Parsian periodic workbook from another reporting period is still required for drift validation;
- deterministic extraction against an approved TemplateVersion and owner-run end-to-end acceptance have not yet been demonstrated.

The next execution step is not another broad audit: obtain/record explicit approval or correction of the 17+15 coordinate register, then run the existing annotation/template utility on the final retained workbook and compare it with the report-3 evidence. After that, validate the same Template against an independent-period workbook. Do not design or implement financial semantic ingestion from these candidates while the above gates remain open.

No code, ORM, schema, migration, database data or tests changed/run in this step.



---

### Absorbed: DB_IMPL_001_CANONICAL_DATABASE_AND_EXCEL_WRITER.md

# DB-IMPL-001 — Canonical database and Excel writer implementation

**Date:** 2026-11-21  
**Status:** PARTIAL — implementation and owner-run tests are ready; production approval, test execution, and historical database reconciliation remain open.

## Implemented architecture

The existing `financial_periods`, `normalized_financial_facts`, `reports`, and `report_versions` tables remain intact for their legacy consumers. Migration 9 adds an independent Jalali-native canonical write model in `src/models/canonical.py`: approvals and external-to-internal identity bindings; report and append-only report versions; an explicit company fiscal calendar; Jalali period components; non-null dimension-set identities and members; integer financial facts; and per-fact source provenance. This keeps the Gregorian contract out of canonical period identity and avoids rewriting or silently converting legacy rows.

The canonical fact stores the rounded signed integer required by admission, explicit INSTANT/DURATION and duration basis, unit/currency/scale, scenario, and value state/origin. The source Decimal is retained as canonical text in the provenance record to audit the approved rounding boundary, together with whether the original cell was text, numeric, or blank. Each fact has one non-null `dimension_set_id`, including the empty dimension set, so SQLite NULL behavior cannot disable economic uniqueness. Approval references are checked against active catalog rows; company and Metric IDs must resolve through explicit bindings. Template approval uses the exact ID/version/SHA-256 tuple and its approval reference is stored on the report version. No mapping, fiscal start, currency conversion, or approval is inferred.

## Migration 9 and existing data

`canonical_jalali_excel_writer` is additive and idempotent for the repository's supported v8 schema. It creates canonical tables, adds a fiscal calendar table, and installs unique company ticker and non-null `codal_symbol` indexes after a duplicate preflight. Duplicate legacy symbols stop the migration without changing existing values. It does not translate Gregorian periods, alter legacy fact rows, or remove the historical `source_sheet` / `source_column_header` metadata.

The repository has owner-reported evidence of an earlier migration 9 named `codal_excel_source_metadata`, with populated columns, but its implementation source remains unrecovered. The runner therefore refuses any existing version-9 ledger entry whose name is not `canonical_jalali_excel_writer`. This avoids recording or assuming that the two different migrations are equivalent. The conflict is intentionally not auto-repaired. No real database was opened or changed and Migration 9 was not executed against any user database.

## Writer, transactions, and replay behavior

`src/ingestion/canonical_writer.py::ingest_excel_source()` creates and commits an `IngestionRun` in STARTED state before calling the current Excel adapter with admission enabled. It then validates the admitted plan again and resolves its BANK company, Metric, extraction standard, template, and all supplied approvals against active catalog rows. The caller must supply report title, positive version number, publication datetime, audit/restatement flags, and scenario explicitly. For BANK PERIODIC_FINANCIAL only, a DURATION YTD fact must start on day 1 of the explicitly configured Jalali fiscal-start month and span 3, 6, 9, or 12 complete Jalali months ending at month-end. MONTHLY_ACTIVITY is excluded from this periodic-report validator and remains governed by its separately reviewed temporal standard. INSTANT requires equal endpoints and no duration basis. Metric FLOW/STOCK must match DURATION/INSTANT. Derived Metrics and malformed source coordinates are rejected.

The writer owns a SQLAlchemy session. A report version, every period/dimension/fact/provenance row, accepted/duplicate/rejected audit counts, and the transition to COMPLETED are committed together. A failed validation or write rolls that transaction back, then marks the same run FAILED in a separate transaction using a stable code without source values or raw exception details. No commit occurs inside the fact loop. An exact replay of report metadata, source revision, fact payload, source locator, and approval provenance returns duplicate counts without inserting rows. Any difference under the same external version is a conflict. Reuse of a source revision or version number is rejected. A correction must identify a prior version and is appended while the prior version remains stored.

`src/forecast/canonical_queries.py` adds a Jalali-native read API. It filters by ReportVersion publication time at the requested PIT cutoff, keeps report types separate, and applies the approved audit/restatement quality ordering before publication/version tie-breaks for each metric/period/dimension identity. It returns exact integer values and source coordinates. Existing `src/forecast/queries.py` and Stage 5/6 are intentionally still on the legacy schema; they have not been silently switched to canonical tables.

## Tests added or updated (not run)

`src/tests/test_canonical_writer.py` adds temporary-SQLite coverage for a supported v8 upgrade and legacy-row preservation, migration failure without a successful ledger entry, conflicting historical migration history, symbol uniqueness, Jalali validity/non-calendar fiscal start and YTD persistence, synthetic XLSX through reader/matcher/admission/writer/read-back, exact Decimal and source coordinates, approved zero fallback, exact replay, changed-payload conflict, append-only correction, publication-time PIT and audit/restatement quality ordering, batch rollback, and non-null dimension identity. `src/tests/test_task017_model_constraints.py` and `src/tests/test_stage1_database_integrity.py` update migration-version expectations; `src/tests/test_canonical_ingestion_admission.py` and `src/tests/test_excel_adapter.py` now assert that structurally compatible plans are executable and persistence-compatible.

Per `PROMPT.md`, these tests were not executed. After reviewing the patch, the owner can run the focused suites from the repository root:

```powershell
.\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_db_impl_001_20261121 src/tests/test_canonical_writer.py src/tests/test_task017_model_constraints.py src/tests/test_stage1_database_integrity.py src/tests/test_canonical_ingestion_admission.py src/tests/test_excel_adapter.py src/tests/test_excel_canonical_input.py src/tests/test_excel_template_matching.py
```

No migration command is included: deployment requires a separate read-only inventory and explicit reconciliation of each target database's migration ledger and schema first.

## Remaining gates and risk

- Status remains **PARTIAL** until the owner executes the focused test command and resolves any failures.
- Production template and semantic/temporal approvals are not available. The writer fails closed until explicit active catalog approvals and company/Metric identity bindings are installed.
- Locale-specific Persian/Arabic digit and separator parsing remains unapproved; existing accepted numeric syntax is retained.
- The historical `codal_excel_source_metadata` migration 9 source and target database lineage remain unresolved. Any such target will stop at the migration-name guard pending reconciliation; do not rename or delete its history or columns based on this code change.
- Legacy Stage 5/6 consumers continue to query the old Gregorian/Numeric models and will not see canonical facts until a separately reviewed compatibility/read-path change is made.
- The writer path is implemented, but production readiness and real-workbook end-to-end acceptance are not established. No real source workbook or user database was used.

## Exact changed files

- `12_Database_Architecture_V1.1.md`
- `database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md`
- `database/reports/DB_EXIT_001_FINAL_ASSESSMENT.md`
- `database/reports/DB_IMPL_001_CANONICAL_DATABASE_AND_EXCEL_WRITER.md`
- `reply.md`
- `src/forecast/canonical_queries.py`
- `src/ingestion/canonical_admission.py`
- `src/ingestion/canonical_writer.py`
- `src/migrations/runner.py`
- `src/models/canonical.py`
- `src/tests/test_canonical_writer.py`
- `src/tests/test_canonical_ingestion_admission.py`
- `src/tests/test_excel_adapter.py`
- `src/tests/test_stage1_database_integrity.py`
- `src/tests/test_task017_model_constraints.py`

`src/models/entity.py` and legacy physical models remain unchanged. `WORKFLOW_RULES.md`, PDF extraction code, real databases, and stored user data were not touched.


## Post-implementation code review — 2026-11-21 (before owner test run)

Static review found a temporal-scope defect that must be corrected before the owner runs the new test suite or treats the writer as accepted:

1. `_validate_report_calendar()` currently applies the BANK periodic YTD alignment rule (3/6/9/12 complete Jalali months and month-end) to every BANK `DURATION/YTD` fact. It does not check `report_type_id`. This incorrectly couples `MONTHLY_ACTIVITY` to the separately reviewed `PERIODIC_FINANCIAL` standard. Apply the 3/6/9/12 rule only to BANK `PERIODIC_FINANCIAL`; monthly activity must use its own approved temporal standard and must not inherit periodic-report rules.
2. `CanonicalCompanyFiscalCalendar` stores only `fiscal_year_start_month`, and the writer hardcodes start day 1. The approved contract requires the actual company fiscal-year start, not an assumed first day. Store and approve the exact Jalali start month and day, validate YTD starts against both, and do not infer either from a generic calendar convention.
3. Add focused regression tests for both report types and for a non-first-day fiscal-year start, including migration/model coverage. Keep all date identity Jalali-native.

This is a concrete implementation defect, not an owner-data or production-approval blocker. DB-IMPL-001 remains PARTIAL pending this correction, the focused owner test run, historical migration-9 lineage reconciliation, and production approvals. No tests were run during this static review; no real database or migration was used.

## Post-implementation correction — report-type scope — 2026-11-21

The static review's report-type finding has been corrected in src/ingestion/canonical_writer.py: _validate_report_calendar() now receives the exact shared report-type code and applies the BANK 3/6/9/12-month cumulative YTD rule only to PERIODIC_FINANCIAL. MONTHLY_ACTIVITY returns from this periodic-specific validator and is not forced into the periodic template's month-count or month-end pattern. The writer still validates each fact's Jalali period and approved report-type/period mapping through the normal admission path.

A second point in the earlier review note is superseded by the existing owner-approved architecture decision: only fiscal_year_start_month is collected; the start day is day 1 of that month. No fiscal-start-day column, approval-identity change, model change, or migration change is warranted. The existing month-only calendar implementation is retained.

Added regression coverage:
- test_monthly_activity_ytd_is_not_subject_to_periodic_quarter_alignment
- test_periodic_financial_ytd_still_requires_three_six_nine_or_twelve_months

Changed in this correction:
- src/ingestion/canonical_writer.py
- src/tests/test_canonical_writer.py
- database/reports/DB_IMPL_001_CANONICAL_DATABASE_AND_EXCEL_WRITER.md
- database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md
- reply.md (temporary handoff only)

No tests were run. No migration, real database, production workbook, or user data was touched. DB-IMPL-001 remains PARTIAL pending the owner-run test command above, historical Migration 9 lineage reconciliation, and approved production templates/mappings.

## Consolidation update ? 2026-11-21

The owner has since accepted the focused DB-IMPL-001 test set: 93 passed in the full run, followed by 1 passed in 1.11s for the corrected isolated case (94 successful tests, zero known failures). This is owner-run evidence and predates DB-CONSOLIDATION-002 changes. No tests were executed during that later implementation.

Migration 10 (`market_fx_approval_scope_schema`) was added without rewriting Migration 9. Canonical approval rows now have exact scope JSON; fact provenance can retain the original source token. A shared resolver validates active approval reference, exact scope and uniqueness. Strict Decimal parsing is wired into canonical Excel/CSV inputs, and EXCHANGE_CENTER plus DB-level Jalali Market/FX uniqueness are supported by Migration 10. See `DB_CONSOLIDATION_002_IMPLEMENTATION.md` for exact grammar, tests and owner commands.

Status remains PARTIAL: owner tests for the new changes are pending, production approvals and a verified real BANK workbook are unavailable (`excel/parsian_periodic.xlsx` is absent), Stage 5/6 still consume legacy interfaces, and the historical `codal_excel_source_metadata` Migration 9 implementation was not recovered from repository Git history. No actual database was opened or migrated.



---

### Absorbed: DB_TEST_003_CANONICAL_FORECAST_GAP_CLOSURE_PLAN.md

# وضعیت جاری بر مبنای کد و شواهد مالک — 2026-12-13

> **این بخش بر یافته‌های متناقض و مبتنی بر snapshot قدیمی در متن تاریخی پایین‌تر اولویت دارد.** معیار وضعیت، فایل‌های جاری شاخهٔ `master` و شواهد تستی است که مالک گزارش می‌کند؛ قدیمی‌بودن گزارش نباید مانع پیشرفت کار شود.

## وضعیت As-built فعلی

لایهٔ Canonical → Forecast در کد production وجود دارد و opt-in است:
- `src/forecast/service.py::generate_forecast` در نبود bindingهای Canonical مسیر Legacy را حفظ می‌کند و با bindingهای صریح به مسیر Canonical dispatch می‌کند.
- `src/forecast/canonical_adapter.py::load_stage5_input` و `CanonicalMetricBinding` ورودی Stage 5 را از facts کانونیکال می‌سازند.
- `src/forecast/canonical_queries.py` کوئری‌های واقعی خواندن Canonical، فیلتر PIT و رتبه‌بندی نسخه‌ها را پیاده می‌کند.
- مسیر Canonical به‌طور پیش‌فرض به Legacy financial facts fallback نمی‌کند.
- Task 023 اصلاحات tie-break نسخه، حفظ `value_state/value_origin`، رد `ZERO_FALLBACK` و provenance مشتق‌شدهٔ Canonical را پیاده کرده است.
- Task 026 تست یکپارچهٔ DB موقت → کوئری Canonical → adapter → `generate_forecast` را افزوده است؛ فقط مرز نهایی `ForecastEngine.generate_forecast` stub شده است.
- Task 027 وابستگی بازهٔ weighted shares در حالت Canonical به `FinancialPeriod` را حذف کرده است. این مسیر اکنون تاریخ شروع و پایان Jalali صریح می‌گیرد؛ تاریخ مفقود/نامعتبر یا بازهٔ وارونه fail-closed می‌شود. شاخهٔ Legacy و رفتار پیش‌فرض آن حفظ شده‌اند.

## شواهد و نتیجهٔ تست مالک

مالک اجرای مجموعهٔ زیر را گزارش کرده است:

```
pytest -q src/tests/test_canonical_writer.py src/tests/test_canonical_stage5_adapter.py src/tests/test_canonical_share_history.py src/tests/test_stage5_forecast.py
366 passed in 13.40s
```

این نتیجه شواهد قبولی همین چهار ماژول در اجرای مالک است؛ نه ادعای قبولی کل test suite یا پذیرش عملیاتی برنامه. Agent و ChatGPT تستی اجرا نکرده‌اند.

## وضعیت واقعی موانع

| مورد | وضعیت جاری | تصمیم |
|---|---|---|
| G1 — تبدیل source unit/currency/scale به IRR | **کد و تست مالک بسته؛ Migration/DB نصب‌شده معوق** | سیاست نسخه‌دار میلیون‌ریال، تبدیل Decimal، marker value_conversion_policy، fail-closed Query/Adapter و تست owner-run 419/420 پاس وجود دارد. Migration 16 clean / 17 historical-v9 در source تعریف شده اما روی DB نصب‌شده اجرا نشده؛ factهای قدیمی marker نمی‌گیرند. |
| G2 — اتصال هویت Metric به Stage 5 key | **باز؛ Guard fail-closed پیاده و تست‌شده** | قرارداد تخصصی BANK Stage5 و mapping/approval معنایی برای NII/NIM/loan/deposit/NPL/attributable profit/equity هنوز مصوب نیست. Guard خطای CANONICAL_BANK_STAGE5_INPUT_CONTRACT_INCOMPLETE می‌دهد و owner-run 420 pass آن را پوشش می‌دهد؛ fixtureها approval تولیدی نیستند. |
| G3 — حفظ value state/origin و ZERO_FALLBACK | اصلاح کد و تست‌شده | `value_state/value_origin` حفظ می‌شوند و `ZERO_FALLBACK` تا تصویب سیاست fail-closed است. |
| G4 — tie-break نسخه‌ها | اصلاح کد و تست‌شده | tie حل‌نشده با شناسهٔ جانشین انتخاب نمی‌شود و fail-closed است. |
| G5 — provenance مشتق‌شده | اصلاح کد و تست‌شده | برچسب مشتق‌شدهٔ Canonical از Legacy جداست و source refs حفظ می‌شوند. |
| G6 — دورهٔ هدف weighted shares | **اصلاح کد و تست‌شده؛ بسته در سطح شکاف** | بازهٔ Canonical از دو تاریخ Jalali صریح می‌آید؛ loader دیگر برای تعیین بازه `FinancialPeriod` را نمی‌خواند. تست عدم اثر دورهٔ Legacy نامنطبق، تاریخ‌های مفقود/نامعتبر و بازهٔ وارونه اضافه/به‌روزرسانی شده است. Legacy path حفظ شده است. |
| G7 — ترتیب زمانی دوره‌های Legacy | اصلاح کد و تست‌شده | مرتب‌سازی بر اساس `end_date` و سپس `period_id` است. |
| G9 — تست یکپارچهٔ واقعی | پیاده‌سازی شده؛ نتیجهٔ مالک تأییدکننده است | تست در مسیر واقعی DB موقت تا Forecast اجرا شده و در اجرای 366تایی مالک سبز بوده است. |

## پیشرفت معیارمحور شکاف‌ها

از ۸ شکاف مستقل G1، G2، G3، G4، G5، G6، G7 و G9، **۷ مورد از ۸ مورد (۸۷٫۵٪)** در سطح کد و تست مالک بسته/دارای شواهد هستند: G1، G3، G4، G5، G6، G7 و G9. G2 تنها شکاف معنایی باز است؛ Guard fail-closed آن پیاده و در تست مالک پوشش داده شده، اما mapping/approval تولیدی BANK Stage5 وجود ندارد. G8 قابلیت مجاز runtime-only است و مانع مستقل محسوب نمی‌شود؛ در مخرج این محاسبه نیست.

این ۸۷٫۵٪ فقط پیشرفت کد/تست مجموعهٔ شکاف‌هاست؛ درصد تکمیل کل Task 019 یا کل پروژه نیست و جایگزین وضعیت رسمی PARTIAL نمی‌شود. Migrationهای 16 clean / 17 historical-v9 اجرا نشده‌اند، factهای قدیمی marker تبدیل ندارند و installed-DB acceptance باز است. نتایج 366/419/420 تست فقط شواهد مجموعه‌های مشخص owner-run هستند، نه پذیرش عملیاتی یا تأیید mappingهای تولیدی.

## اصلاح صریح یافته‌های قبلی

ادعاهای قدیمی این سند مبنی بر نبود `canonical_adapter.py`، نبود `canonical_queries.py`، نبود `load_stage5_input` و نبود مسیر Canonical در `generate_forecast` نادرست و superseded هستند. پیشنهاد ساخت دوبارهٔ همین فایل‌ها منسوخ است و نباید اجرا شود.

توصیف قدیمی G6 به‌عنوان وابسته به `FinancialPeriod` نیز با Task 027 و تست‌های جاری superseded شده است. Callerهای Canonical باید تاریخ شروع و پایان Jalali هدف را ارسال کنند؛ در نبود یا نامعتبر بودن آن‌ها، محاسبهٔ سهام قابل استفاده نخواهد بود. رفتار Legacy بدون تغییر باقی می‌ماند.

جدول‌های G1 و G2 در §۳ و §۴ فقط به‌عنوان فهرست تصمیم‌های دامنه‌ای حل‌نشده معتبرند؛ نه به‌عنوان توصیف نبود adapter. ساخت دوبارهٔ adapter/query/schema ممنوع است.

## گام بعدی

G1 از حیث تصمیم، کد و تست مالک بسته است؛ اما Migration 16/17 و نصب marker در محیط‌های هدف هنوز gate عملیاتی مستقل‌اند. G2 تنها شکاف معنایی باز این مجموعه است: باید قرارداد BANK Stage5 و mapping/approval تولیدی ورودی‌های تخصصی Engine تصویب شود. هیچ Metric ID، معنای مالی یا approval نباید حدس زده یا از fixture تست به production تعمیم داده شود. Task 019 همچنان PARTIAL می‌ماند تا G2، migration/installed-DB acceptance و سایر معیارهای downstream/عملیاتی تکمیل شوند.

## Current reconciliation — 2026-12-13

- G1: current owner evidence in Master Packet §§9.89–9.90 records versioned monetary conversion implementation and 419 passed; §9.92 records the later 420-pass owner run. G1 is closed at code/test level only. Clean Migration 16 / historical-v9 Migration 17 remain unexecuted on installed databases; old facts remain NULL-marker and fail closed.
- G2: Master Packet §§9.90–9.96 records the canonical BANK Stage5 fail-closed guard, its 420-pass owner regression and the semantic contract gaps. The guard prevents incomplete output; it does not create or approve BANK Metric mappings. G2 remains open.
- G6: explicit Jalali weighted-share target range is implemented and owner-tested (366-pass four-module run, §9.86); no Legacy FinancialPeriod lookup is used in Canonical mode.
- The eight-gap code/test subscore is 7/8 (87.5%), not Task 019 overall progress. Task 019 remains PARTIAL.
- Current source migration lineages are clean v1–v19 and historical-v9 v10–v20; owner restoration evidence reaches v13 only. No operational Migration 16/17 execution is inferred.
- No new Metric ID, mapping, financial definition or approval is inferred. No tests, migrations or database operations were run by the agent.

---

# DB-TEST-003 — برنامهٔ بستن شکاف Canonical → Forecast (G1 و G2)

- **وضعیت سند:** PROPOSED — پیش‌نویس تصمیم برای تصویب مالک
- **تاریخ:** 2026-12-06
- **دامنه:** Task 025 / DB-IMPL-002
- **مبنا:** کد و تست‌های موجود در درخت‌های تحویلی (`src/ingestion/canonical_writer.py`، `src/ingestion/canonical_admission.py`، `src/ingestion/approval_catalog.py`، `src/models/canonical.py`، `src/models/normalized.py`، `src/forecast/queries.py`، `src/forecast/schema.py`، `src/tests/test_canonical_writer.py`، `src/migrations/runner.py`) و اسناد `DB_TEST_003_CANONICAL_FORECAST_READ_CONTRACT.md`، `DB_STD_005_AND_DB_AUD_001`، `DB_DES_004`، `DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md`.
- **قاعدهٔ حاکم:** در هر تعارض، کد و تست جاری مقدم است؛ تعارض‌ها در §۶ فهرست شده‌اند و با حدس پر نشده‌اند.

> این سند هیچ ضریب، Metric ID، معنای مالی یا approval جدیدی نمی‌سازد. هر ردیف که شواهد کافی ندارد `UNKNOWN` / `MISSING_OWNER_DECISION` است.

---

## ۱. خلاصهٔ مدیریتی

| مانع | وضعیت | دلیل یک‌خطی |
|---|---|---|
| **G1** — تبدیل `(source_unit, source_currency, source_scale)` به IRR | **BLOCKED** | سه فیلد فقط به‌صورت رشتهٔ متنی NOT NULL ذخیره می‌شوند (خط ۴۶۲–۴۶۶ و ۵۰۹–۵۱۱ در `canonical_writer.py`)؛ هیچ کاتالوگ، جدول نگاشت یا ضریب تبدیلی در هیچ درخت تحویلی وجود ندارد. تأییدیه‌ها فقط «وجود و تطابق دامنه» را بررسی می‌کنند، نه معنا یا ضریب. |
| **G2** — نگاشت هویت Metric به کلیدهای Stage 5 | **BLOCKED** | پل ساختاری وجود دارد (`canonical_financial_facts.metric_id` → `financial_metrics.metric_id`) اما هیچ `canonical_adapter.py` / `canonical_queries.py` / کاتالوگ متریک BANK در درخت‌ها نیست؛ `load_stage5_input` فقط در تست p3 تعریف شده و در `src/` وجود ندارد. هیچ migration‌ای برای `canonical_metric_bindings` نیست (هدف ارتقا = ۱۵). |

**نتیجه:** DB-IMPL-002 همچنان **PARTIAL** است. هیچ‌یک از دو مانع با کد فعلی قابل بستن نیست؛ هر دو به تصمیم صریح مالک نیاز دارند.

---

## ۲. شواهد کد (مسیر + تابع/مدل)

### G1
| # | مسیر | شاهد |
|---|---|---|
| 1 | `src/models/canonical.py:156-158` | `source_unit String(100)`، `source_currency String(30)`، `source_scale String(50)` — هر سه `nullable=False`، بدون FK، بدون enum، بدون جدول مرجع. |
| 2 | `src/ingestion/canonical_writer.py:227-228` | همان سه رشته بدون هیچ تبدیلی روی `CanonicalFinancialFact` نوشته می‌شوند. |
| 3 | `src/ingestion/canonical_writer.py:461` | در `_validate_fact` فقط `isinstance(str) and value.strip()` بررسی می‌شود. |
| 4 | `src/ingestion/canonical_writer.py:484-486` + `67` | `_APPROVAL_KIND_ALIASES = {"unit": "source_unit", ...}` — تأییدیهٔ واحد/ارز/مقیاس صرفاً به‌عنوان یک `CanonicalApproval` با دامنهٔ `{"metric_id": ...}` (خط ۵۰۹–۵۱۱) بررسی می‌شود. |
| 5 | `src/ingestion/canonical_writer.py:453-456` | تنها تبدیل مجاز: `Decimal.quantize(Decimal("1"), ROUND_HALF_UP)` و سپس بررسی `rounded != fact.value_integer` → `ROUNDED_VALUE_MISMATCH`. این **گرد کردن ذخیره‌سازی** است، نه تبدیل واحد. |
| 6 | `src/ingestion/canonical_writer.py:725` | بازپخش idempotency فقط برابری سه رشته را چک می‌کند؛ هیچ محاسبه‌ای انجام نمی‌شود. |
| 7 | `src/ingestion/approval_catalog.py` (`resolve_approval`, `canonical_scope_json`) | هیچ منطق تبدیل واحد/ارز/مقیاس ندارد؛ فقط missing/revoked/scope-mismatch. |
| 8 | `src/tests/test_canonical_writer.py:135-137, 174, 272-274, 664-665, 731, 743` | تمام مقادیر نمونه `unit-rial` / `currency-irr` / `scale-unit` هستند — رشته‌های ساختگی تست، نه کاتالوگ واقعی. |

### G2
| # | مسیر | شاهد |
|---|---|---|
| 1 | `src/models/canonical.py:147-165` | `CanonicalFinancialFact.metric_id` کلید خارجی به `financial_metrics.metric_id` است؛ یعنی هویت متریک از جدول قدیمی می‌آید، نه جدول Canonical جدید. |
| 2 | `src/models/normalized.py:40-65` | `FinancialMetric`: `metric_code` (unique)، `category`، `flow_or_stock`، `statement_type`، `parent_metric_id`، `sign_convention`، `is_derived` — هیچ ستون Stage-5-key ندارد. |
| 3 | `src/ingestion/canonical_writer.py:441-450` | `_resolve_binding(session, "metric", ...)` با دامنهٔ `{"industry_code": industry_code}`؛ سپس `metric.is_derived` → `DERIVED_METRIC_PROHIBITED` و `(flow_or_stock == "STOCK") != (kind == "INSTANT")` → `METRIC_TEMPORAL_MISMATCH`. |
| 4 | `src/ingestion/canonical_writer.py:564-575` | `_resolve_binding` نیازمند `CanonicalIdentityBinding(identity_kind="metric", is_active=True)` با `approval_ref` برابر است؛ در غیر این صورت `IDENTITY_BINDING_NOT_RESOLVED`. |
| 5 | `src/migrations/runner.py` | `_add_column_if_missing` فقط `statement_type`, `parent_metric_id`, `sign_convention`, `is_derived` را به `financial_metrics` اضافه می‌کند؛ هیچ جدول `canonical_metric_bindings` ساخته نمی‌شود. |
| 6 | `src/tests/test_canonical_writer.py:627` (`test_stage5_loader_requires_approved_company_calendar_and_metric_bindings`) | API آیندهٔ loader را توصیف می‌کند: `load_stage5_input(session, company_id, cutoff=..., bindings=...)` با `CanonicalMetricBinding(input_key, metric_id, temporal_type, duration_basis, duration_aggregation, source_unit, source_currency, source_scale)` و متریک‌های `BANK_REV/BANK_OP/BANK_NET/BANK_EQ`. **این API در `src/` وجود ندارد.** |
| 7 | `src/forecast/queries.py` | مسیر خواندن فعلی Forecast روی `NormalizedFinancialFact.value_irr` و joinهای legacy است؛ پارامتر `metric_codes` روی `FinancialMetric.metric_code.in_(...)` فیلتر می‌کند و `fact_key=metric_code` می‌گذارد. هیچ نگاشت به `REVENUE`/`OPERATING_PROFIT`/`NET_PROFIT`/`TOTAL_EQUITY` انجام نمی‌شود. |
| 8 | جست‌وجوی `metric_code` در کل درخت‌ها | تنها در `src/tests/test_canonical_writer.py:81, 633, 641`. هیچ کاتالوگ متریک BANK در production وجود ندارد. |

### جست‌وجوهای ناموفق (مسیرهای غایب)
`src/forecast/canonical_adapter.py`، `src/forecast/canonical_queries.py`، `src/models/metric.py`، `database/reports/DB_TEST_003_CANONICAL_FORECAST_GAP_CLOSURE_PLAN.md` (پیش از این سند)، `database/reports/DB_TEST_003_EXCEL_DOWNSTREAM_INTEGRATION.md`، هر فایل کاتالوگ unit/currency/scale، هر فایل BANK mapping، هر migration مربوط به `canonical_metric_bindings` — در `/mnt/data/p3`, `p4`, `p5`, `p6` و بستهٔ `canonical_forecast_read_contract_files` یافت نشدند.

---

## ۳. جدول G1

ستون `Exact Factor` فقط وقتی پر شده که شاهد مستقیم وجود دارد؛ در غیر این صورت `UNKNOWN`.

| Source Unit | Source Currency | Source Scale | Target | Exact Factor | Evidence | Status |
|---|---|---|---|---|---|---|
| `unit-rial` | `currency-irr` | `scale-unit` | IRR | UNKNOWN | فقط fixture تست (`test_canonical_writer.py:174`)؛ رشتهٔ ساختگی، بدون معنای تجاری اثبات‌شده | `MISSING_OWNER_DECISION` |
| ریال (صریح در هدر/یادداشت) | IRR | واحد (بدون مقیاس) | IRR | 1 (پیشنهادی) | T01 §8.94 ردیف‌های ۳۶–۴۱ «ریال» صریح؛ T03 §8.95 واحد ریال | `SUPPORTED_BUT_NOT_APPROVED` |
| ریال | IRR | میلیون | IRR | 1,000,000 (پیشنهادی) | T01 یادداشت A9 فقط مقیاس «میلیون» را نشان می‌دهد؛ Parsian نمونه‌ها «میلیون ریال» (Master §591, §604) | `MISSING_OWNER_DECISION` — مقیاس اثبات شده، ارز نه |
| ریال | IRR | میلیارد | IRR | UNKNOWN | هیچ نمونهٔ واقعی با «میلیارد» در شواهد موجود نیست | `MISSING_OWNER_DECISION` |
| تومان | IRR | واحد | IRR | 10 (پیشنهادی) | تنها شاهد ×۱۰ مربوط به `FREE_MARKET` FX است (`DB_DES_004:28`، `DB_STD_005:46`) و به صورت‌های مالی بانکی تعمیم داده نشده | `SUPPORTED_BUT_NOT_APPROVED` |
| نامشخص / خالی | هر | هر | IRR | — | T01 ردیف ۴۲ واحد نامعلوم؛ `canonical_writer.py:461` فقط non-blank را چک می‌کند | `INVALID_COMBINATION` — باید fail-closed |
| ریال | USD | واحد | IRR | — | `EXCHANGE_CENTER` (`DB_STD_005:45`) — دامنهٔ FX، خارج از دامنهٔ صورت‌های مالی | `APPROVED_BY_EXISTING_CONTRACT` (خارج از G1) |
| تومان | USD | واحد | IRR | 10 | `FREE_MARKET` (`DB_DES_004:28`, `DB_STD_005:46`) — دامنهٔ FX | `APPROVED_BY_EXISTING_CONTRACT` (خارج از G1) |

**نتیجهٔ G1:** هیچ ردیف در دامنهٔ صورت‌های مالی بانکی وضعیت `APPROVED_BY_EXISTING_CONTRACT` ندارد. تنها دو ردیف مصوب موجود، FX هستند و قابل تعمیم نیستند.

### الزامات تصمیم مالک برای G1
1. جدول قطعی `(source_unit, source_currency, source_scale) → factor` با `Decimal` دقیق (نه float) و دامنهٔ اعتبار (metric/industry/report_type).
2. فهرست ترکیب‌های مجاز و نامجاز؛ ترکیب نامجاز = رد قطعی، بدون fallback.
3. ترتیب عملیات: `value × factor` → سپس `ROUND_HALF_UP` به عدد صحیح → سپس بررسی بازهٔ int64. (امروز فقط مرحلهٔ گرد کردن وجود دارد.)
4. رفتار مقدار غیرصحیح پس از تبدیل (پذیرش با گرد کردن یا رد).
5. وضعیت `ZERO_FALLBACK` در مسیر Forecast (آیا مقدار ۰ با مقیاس صفر تبدیل می‌شود یا مستثناست).
6. تأیید صریح این‌که `value_integer` ذخیره‌شده **به‌طور پیش‌فرض IRR فرض نمی‌شود**.

---

## ۴. جدول G2

| Stage5 Key | Canonical Metric ID | Canonical Meaning | Report Scope | Dimensions | Evidence | Approval Status |
|---|---|---|---|---|---|---|
| `REVENUE` | UNKNOWN | UNKNOWN — هیچ تعریف تأییدشده‌ای در کد نیست | UNKNOWN | UNKNOWN | فقط نام متریک ساختگی `BANK_REV` در `test_canonical_writer.py:633` (FLOW) | `MISSING_OWNER_DECISION` |
| `OPERATING_PROFIT` | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | `BANK_OP` ساختگی در همان تست (FLOW) | `MISSING_OWNER_DECISION` |
| `NET_PROFIT` | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | `BANK_NET` ساختگی (FLOW) | `MISSING_OWNER_DECISION` |
| `TOTAL_EQUITY` | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | `BANK_EQ` ساختگی (STOCK) | `MISSING_OWNER_DECISION` |

**نتیجهٔ G2:** هیچ نگاشت تأییدشده‌ای وجود ندارد. `BANK_REV/BANK_OP/BANK_NET/BANK_EQ` صرفاً fixture تست‌اند و **مجوز تولید نیستند**.

### الزامات تصمیم مالک برای G2
1. برای هر کلید Stage 5: `metric_code` پایدار + معنای مالی + `temporal_type` (DURATION برای سه کلید اول، INSTANT برای `TOTAL_EQUITY` طبق DB-DES-010).
2. `duration_basis` و `duration_aggregation` مجاز (YTD/STANDALONE؛ نحوهٔ تجمیع YTD).
3. دامنهٔ approval: industry-scoped (`{"industry_code": "BANK"}`) کافی است یا company-scoped/report-type-scoped هم لازم است.
4. سیاست ابعاد: پیش‌فرض `EMPTY_DIMENSION_SET_ONLY`؛ آیا هیچ کلیدی dimension دارد.
5. سیاست تک‌هویتی: یک متریک → یک کلید، یا چند متریک → یک کلید با قاعدهٔ اولویت.
6. تصمیم دربارهٔ مفاهیم تلفیقی/غیرتلفیقی و «جمع در برابر خالص» به‌عنوان معیار رد نگاشت اشتباه.
7. تأیید این‌که هر چهار کلید برای همهٔ شرکت‌های BANK و همهٔ انواع گزارش معتبرند یا خیر.

---

## ۵. اثر بر سایر مکانیزم‌ها (بخش C)

| موضوع | اثر | نیاز به تغییر schema؟ |
|---|---|---|
| `value_state` / `value_origin` | تبدیل G1 نباید `REPORTED_VALUE` را به `ZERO_FALLBACK` تبدیل کند؛ صفر واقعی صفر می‌ماند | خیر |
| `ZERO_FALLBACK` | نیازمند تصمیم صریح (بند ۵ الزامات G1)؛ رفتار فعلی: `value_integer = 0` با قید `chk_canonical_fact_value_state` | خیر |
| `INSTANT` / `DURATION` | G2 باید `temporal_type` هر کلید را تثبیت کند؛ قید `chk_canonical_fact_temporal` و `chk_canonical_fact_basis` از قبل وجود دارد | خیر |
| `YTD` / `STANDALONE` | `duration_basis` در مدل هست (nullable برای INSTANT)؛ `duration_aggregation` در `CanonicalMetricBinding` **وجود خارجی ندارد** | فقط اگر binding جدول شود |
| dimensions / scenario | پیش‌فرض `EMPTY_DIMENSION_SET_ONLY`؛ `scenario` پیش‌فرض `ACTUAL` و approval جدا دارد | خیر |
| PIT cutoff | مسیر فعلی `_latest_per_metric` بر `publication_datetime` تکیه دارد؛ مسیر Canonical به `available_at` نیاز دارد که در `ForecastInputRef` هست | خیر |
| provenance | `CanonicalFactProvenance` سه رشتهٔ منبع را نگه می‌دارد؛ کافی است، به شرط آن‌که factor و approval_ref تبدیل هم ثبت شود | احتمالاً خیر (ستون JSON موجود) |
| canonical report-version identity | `supersedes_version_id` و `uq_canonical_fact_identity` موجودند | خیر |

**نتیجه:** هیچ‌یک از دو مانع، به‌خودی‌خود نیازمند migration نیست؛ **مگر** مالک تصمیم بگیرد `CanonicalMetricBinding` به جدول تبدیل شود (که امروز فقط در تست وجود دارد).

---

## ۶. تعارض‌های مستند در برابر کد (گزارش رسمی)

| # | سند می‌گوید | کد/تست نشان می‌دهد |
|---|---|---|
| 1 | `DB_TEST_003_..._READ_CONTRACT.md` §4.3 خروجی را Decimal می‌خواهد | `src/forecast/queries.py:145` از `float(value)` استفاده می‌کند |
| 2 | همان سند §4.2 اولویت «حسابرسی‌شده» را الزام می‌کند | `src/models/report.py` هیچ ستون `is_audited` ندارد |
| 3 | همان سند `period_id` مستقل از legacy می‌خواهد | `FinancialPeriod.period_id` کلید عددی legacy است و `load_financial_fact_periods` بر همان مرتب می‌کند |
| 4 | همان سند حفظ `INSTANT/DURATION` و `YTD/STANDALONE` را الزام می‌کند | `ForecastInputRef` (`src/forecast/schema.py`) این دو را حمل نمی‌کند |
| 5 | `DB_TEST_003` §3 مسیر legacy را حفظ می‌کند | `canonical_writer.py` فقط جداول Canonical را می‌نویسد؛ دو مدل قابل تبدیل با rename نیستند |
| 6 | `DB-DES-009` برای DURATION نامنظم `months_length` مثبت می‌خواهد | `DB-DES-011` و قید `chk_canonical_period_month_length_semantics` مقدار NULL را هم مجاز می‌دانند |

تعارض ۶ حل‌نشده است و باید پیش از هر کار روی دوره‌های نامنظم تعیین تکلیف شود.

---

## ۷. برنامهٔ اجرایی (بخش D)

### گام ۰ — بدون تصمیم مالک قابل انجام نیست
تصویب جدول G1 (§۳) و جدول G2 (§۴). **هیچ کدی پیش از این تصویب نوشته نشود.**

### گام ۱ — قابل انجام با کد فعلی (پس از تصویب جداول)
| فایل | تغییر |
|---|---|
| `src/ingestion/common/` (فایل جدید `unit_conversion.py`) | تابع خالص `convert_to_irr(value: Decimal, unit: str, currency: str, scale: str, table) -> Decimal` با جدول تزریقی؛ بدون I/O، بدون fallback |
| `src/ingestion/canonical_writer.py` | در `_validate_fact` پس از `DECIMAL_VALUE_INVALID` و پیش از `ROUND_HALF_UP`: فراخوانی تبدیل + رد ترکیب نامجاز با کد خطای جدید `SOURCE_UNIT_UNSUPPORTED` |
| `src/ingestion/canonical_admission.py` | افزودن فیلد `conversion_approval_ref` به DTO و بررسی آن در `_approval_references` (خط ۵۵۸–۵۶۰) |
| `src/ingestion/approval_catalog.py` | افزودن نوع approval `unit_conversion` با دامنهٔ `{"metric_id", "source_unit", "source_currency", "source_scale"}` |

### گام ۲ — ساخت لایهٔ خواندن Canonical (وابسته به گام ۱)
| فایل | تغییر |
|---|---|
| `src/forecast/canonical_queries.py` (جدید) | کوئری Canonical با PIT روی `available_at`، بدون `float`، حفظ `temporal_type`/`duration_basis` |
| `src/forecast/canonical_adapter.py` (جدید) | `load_stage5_input(session, company_id, cutoff, bindings)` مطابق امضای تست p3؛ `CanonicalMetricBinding` به‌عنوان dataclass تا زمانی که جدول نشده |
| `src/forecast/schema.py` | گسترش `ForecastInputRef` با `temporal_type`, `duration_basis`, `value: Decimal` |
| `src/core/jalali.py` | افزودن `jalali_to_gregorian` (امروز فقط جهت معکوس وجود دارد) |

### گام ۳ — fail-closed باقی بماند
- ترکیب `(unit, currency, scale)` بدون ردیف مصوب → `SOURCE_UNIT_UNSUPPORTED`.
- متریک بدون `CanonicalIdentityBinding` فعال → `IDENTITY_BINDING_NOT_RESOLVED` (موجود).
- متریک بدون approval با دامنهٔ `BANK` → `APPROVAL_MISSING` (موجود).
- `metric_id` بدون نگاشت Stage 5 → کلید از خروجی حذف نمی‌شود؛ **خطای صریح** `STAGE5_KEY_UNMAPPED`.
- `value_state = REPORTED_NULL` هرگز صفر نشود.

### گام ۴ — ترتیب وابستگی
`تصویب جداول` → `unit_conversion.py` → `canonical_writer` → `canonical_admission` → `canonical_queries` → `canonical_adapter` → `schema` → `jalali` → تست‌های یکپارچه.

---

## ۸. تست‌های لازم

| گروه | سناریو |
|---|---|
| G1 مثبت | ریال/واحد → factor 1؛ ریال/میلیون → 1,000,000؛ تومان/واحد → 10 (پس از تصویب) |
| G1 منفی | واحد خالی؛ ترکیب نامجاز؛ واحد نامعلوم (T01 ردیف ۴۲) → `SOURCE_UNIT_UNSUPPORTED` |
| G1 مرزی | مقدار منفی؛ صفر واقعی؛ `2**63-1` و `-2**63`؛ سرریز پس از تبدیل |
| G1 دقت | مقدار اعشاری که پس از تبدیل `.5` می‌شود → `ROUND_HALF_UP`؛ عدم استفاده از float |
| G1 idempotency | بازپخش همان plan با factor یکسان → همان مقدار؛ factor متفاوت → رد |
| G2 مثبت | چهار کلید با binding مصوب BANK → خروجی کامل با `temporal_type` درست |
| G2 منفی | بدون binding؛ approval با دامنهٔ صنعت دیگر؛ متریک `is_derived`؛ `STOCK` روی کلید DURATION |
| G2 ابعاد | `EMPTY_DIMENSION_SET_ONLY` پیش‌فرض؛ dimension غیرخالی بدون approval → رد |
| PIT | نسخهٔ منتشرشده پس از cutoff حذف شود؛ نسخهٔ جایگزین (`supersedes_version_id`) درست انتخاب شود |
| PIT مرزی | `available_at` برابر cutoff دقیقاً → شامل؛ NULL → fail-closed (نه fail-open فعلی) |

---

## ۹. ریسک‌های باقی‌مانده

1. **ریسک اصلی:** اگر `value_integer` امروز به‌عنوان IRR تفسیر شود، اعداد میلیون‌ریالی هزار بار کوچک‌تر خوانده می‌شوند. تا تصویب G1، هر مصرف‌کننده باید fail-closed کند.
2. **ریسک G2:** نگاشت بر اساس شباهت عنوان (مثلاً «سود عملیاتی» در برابر «سود عملیاتی خالص») خطای خاموش تولید می‌کند؛ نگاشت باید فقط با `metric_id` پایدار باشد.
3. **ریسک تلفیقی/غیرتلفیقی:** بدون تصمیم مالک، دو متریک متفاوت می‌توانند به یک کلید بنشینند.
4. **ریسک PIT:** `filter_pit_inputs` امروز در `available_at is None` fail-open است؛ برای دادهٔ Canonical باید fail-closed شود.
5. **ریسک تعارض ۶:** دوره‌های DURATION نامنظم تا حل تعارض DB-DES-009/011 نباید در مسیر Forecast مصرف شوند.

---

## ۱۰. جمع‌بندی

- G1: **BLOCKED** — نیازمند جدول تبدیل مصوب؛ امروز فقط سه رشتهٔ متنی ذخیره می‌شود.
- G2: **BLOCKED** — نیازمند کاتالوگ نگاشت مصوب + لایهٔ adapter که وجود ندارد.
- DB-IMPL-002: **PARTIAL** — تغییری در وضعیت داده نشد.
- هیچ فایل کد، migration، ORM یا تستی در جریان این تحلیل تغییر نکرد و هیچ تستی اجرا نشد.


## الحاقیهٔ جدید — اصلاح مبنای G1 پس از تصمیم قطعی مالک و بازبینی کد/Query — 2026-12-06

این الحاقیه بر تمام عبارات تاریخی این سند که G1 را منتظر تصمیم مالک دربارهٔ ضریب عمومی میلیون ریال می‌دانند اولویت دارد.

### تصمیم دامنه‌ای قطعی
- تمام مبالغ پولی صورت‌های مالی بر حسب **میلیون ریال** هستند؛ ضریب تبدیل به ریال دقیقاً **1,000,000** است.
- این قاعده برای مبالغی که در گزارش از قبل معادل ریالی ارز خارجی‌اند نیز اعمال می‌شود؛ تبدیل FX جداگانه روی آن‌ها اعمال نمی‌شود.
- قاعده فقط برای Metricهای پولی است؛ EPS/per-share، درصدها، تعداد سهام، تعداد معاملات و سایر Metricهای غیرپولی مستثنا هستند.
- مقدار اصلی Decimal و provenance منبع باید حفظ شود؛ ضرب دقیق Decimal، سپس یک‌بار ROUND_HALF_UP و سپس کنترل signed int64.
- قاعدهٔ ×10 نرخ FREE_MARKET فقط مربوط به ورودی نرخ ارز Toman→Rial است و مستقل می‌ماند.

### وضعیت فنی پس از بازبینی
کد جاری هنوز این قاعده را پیاده نمی‌کند:
- Admission عدد منبع را مستقیم گرد می‌کند.
- Writer همان گردکردن خام را اعتبارسنجی می‌کند و تبدیل واحد انجام نمی‌دهد.
- Canonical Query اکنون provenance را می‌خواند، اما DTO خروجی نشانگر/نسخهٔ سیاست تبدیل را منتقل نمی‌کند.
- مدل provenance فیلد اختصاصی برای conversion policy ندارد؛ فیلد موجود `approval_references_json` در Writer به‌صورت آرایهٔ approvalهای واقعی serialize و در idempotency مقایسه می‌شود. تزریق یک pseudo-approval بدون تغییر قرارداد اعتبارسنجی امن نیست.
- Admission خالص به دیتابیس/Metric metadata دسترسی ندارد؛ بنابراین تشخیص value_type باید در مرزی انجام شود که Metric معتبر از binding و DB resolve شده است، نه با حدس از نام Metric.

### تصمیم ایمنی داده‌های موجود
هیچ دادهٔ موجودی تبدیل یا اصلاح نشده است. چون factهای موجود فاقد نشانگر اجرای سیاست‌اند، مخلوط‌کردن آن‌ها با factهای جدیدِ تبدیل‌شده در یک Forecast قابل قبول نیست. قبل از فعال‌کردن تبدیل باید در همان تغییر، ثبت و انتقال نشانگر نسخه‌دار سیاست در provenance و رد fail-closed factهای فاقد نشانگر در مسیر Canonical Forecast پیاده شود. اگر این قرارداد بدون schema change قابل تضمین نباشد، باید تغییر schema جداگانه و با مجوز تازه بررسی شود؛ هیچ migration یا دسترسی به DB عملیاتی در این مرحله انجام نشده است.

### وضعیت شکاف‌ها
- **G1: باز — تصمیم واحد و ضریب قطعی است؛ پیاده‌سازی تبدیل، provenance marker، سازگاری factهای قدیمی و fail-closed Query باقی است.** دیگر نباید از «نبود تصمیم مالک دربارهٔ ضریب» به‌عنوان مانع نام برد.
- **G2: باز — نگاشت معنایی و approval تولیدی Stage5 keyها هنوز اثبات نشده است.** نام Metric در seed، قاعدهٔ زمانی Adapter یا fixture تست به‌تنهایی approval معنایی تولیدی نیست.
- این الحاقیه وضعیت Task 019، داشبورد یا درصد پیشرفت را تغییر نمی‌دهد.


## بررسی تکمیلی G2 — شواهد فعلی کد و seed — 2026-12-06

| Stage5 key | Metric code موجود در seed پایه | شواهد value_type و FLOW/STOCK در seed | قاعدهٔ زمانی فعلی Adapter | نتیجهٔ approval معنایی |
|---|---|---|---|---|
| `REVENUE` | `REVENUE` | `CURRENCY_IRR`, `FLOW` | `DURATION`, `YTD`, `ADDITIVE_YTD` | اثبات نشده |
| `OPERATING_PROFIT` | `OPERATING_PROFIT` | `CURRENCY_IRR`, `FLOW` | `DURATION`, `YTD`, `ADDITIVE_YTD` | اثبات نشده |
| `NET_PROFIT` | `NET_PROFIT` | `CURRENCY_IRR`, `FLOW` | `DURATION`, `YTD`, `ADDITIVE_YTD` | اثبات نشده |
| `TOTAL_EQUITY` | `TOTAL_EQUITY` | `CURRENCY_IRR`, `STOCK` | `INSTANT` | اثبات نشده |

شواهد دقیق:
- `src/scripts/seed_data.py` کدها، نام‌های پایه، `value_type` و `flow_or_stock` بالا را seed می‌کند. این seed به‌تنهایی سند تعریف حسابداری کامل، دامنه اقلام، شرکت/تلفیقی، ابعاد یا approval اتصال Stage5 key به Metric نیست.
- `src/forecast/canonical_adapter.py::validate_stage5_bindings` چهار کلید را اجباری می‌کند و FLOW-like سه مورد اول را در قرارداد DURATION/YTD/ADDITIVE_YTD و Equity را INSTANT می‌خواهد. این اعتبارسنجی ساختاری است؛ `duration_aggregation` در این مسیر به‌عنوان یک رشته در binding کنترل می‌شود و approval مستقل برای معنای جمع‌پذیری/نگاشت Stage5 key اثبات نشده است.
- `validate_active_bank_metric_bindings` فعال‌بودن Metric، دسته BANK و approval هویت Metric را بررسی می‌کند؛ اما approval جداگانه‌ای برای رابطهٔ `Stage5 key → metric_id` یا تعریف دقیق حسابداری آن نشان نمی‌دهد.
- fixtureهای تست که همین کدها را به کلیدهای Stage5 وصل می‌کنند، شاهد رفتار تست‌اند، نه approval تولیدی.

**مواردی که همچنان برای G2 نیازمند سند/تصمیم معتبرند:** تعریف حسابداری و اقلام مشمول/مستثنا برای هر چهار Metric؛ تصریح standalone/YTD و جمع‌پذیری برای سه جریان؛ مبنای زمانی Equity به‌عنوان مقدار لحظه‌ای؛ صورت‌های انفرادی/تلفیقی و سایر ابعاد؛ و approval صریح و قابل resolve برای هر اتصال Stage5 key به Metric identity. هیچ‌یک در این مرحله حدس زده یا ثبت تولیدی نشده است.

نتیجه: G2 باز می‌ماند؛ شواهد فعلی برای پیشنهاد نامزدهای Metric کافی است، اما برای بستن شکاف approval معنایی کافی نیست.


## G1 — پیاده‌سازی کد سیاست تبدیل نسخه‌دار — 2026-12-06

**وضعیت دقیق: کد پیاده‌سازی شده؛ تأیید با تست مالک و اجرای Migration هنوز انجام نشده است. G1 تا آن دو مرحله بسته محسوب نمی‌شود.**

- `src/core/financial_value_policy.py` دو سیاست نسخه‌دار را تعریف می‌کند: `BANK_MONETARY_MILLION_RIAL_TO_RIAL_V1` برای `CURRENCY_IRR` با ضریب دقیق 1,000,000 و `BANK_NON_MONETARY_NO_SCALE_V1` برای انواع شناخته‌شدهٔ `PER_SHARE_IRR`، `PERCENTAGE`، `SHARES`، `SHARE_COUNT`، `COUNT` و `TRADE_COUNT`. نوع ناشناخته fail-closed است.
- `src/ingestion/canonical_writer.py` در مرز DB-backed که Metric واقعی resolve شده، مقدار Decimal خام را دقیقاً یک بار تبدیل و سپس با `ROUND_HALF_UP` به integer Rial تبدیل می‌کند؛ int64 پس از تبدیل کنترل می‌شود. Admission همچنان مقدار خام را گرد می‌کند تا قرارداد Plan تغییر نکند؛ Writer مقدار نهایی ذخیره‌شده را مستقل از آن Plan محاسبه می‌کند.
- `source_decimal_text` همچنان مقدار اعشاری دقیق ورودی را نگه می‌دارد. سیاست اعمال‌شده در ستون افزایشی `canonical_financial_facts.value_conversion_policy` ذخیره می‌شود؛ آرایهٔ approvalها دست‌نخورده می‌ماند.
- Migration تمیز 16 و مسیر تاریخی v9 در نسخهٔ 17 ستون و triggerهای INSERT/UPDATE را اضافه می‌کنند. ردیف‌های تاریخی به‌صورت NULL باقی می‌مانند و هیچ مقدار قدیمی backfill یا بازنویسی نمی‌شود. Triggerها برای ردیف جدید، policy را با `FinancialMetric.value_type` تطبیق می‌دهند.
- Query سیاست را به DTO منتقل می‌کند. Stage5 فقط policy پولی را می‌پذیرد و Metricهای غیر `CURRENCY_IRR` را رد می‌کند. مسیر Stage6 نیز policy را با نوع Metric تطبیق می‌دهد. هیچ تبدیل دیگری در Forecast/KPI انجام نمی‌شود.
- دادهٔ قدیمی فاقد marker در مسیرهای مصرف Canonical رد می‌شود؛ replay یک نسخهٔ قدیمی با payload فاقد policy نیز به‌جای ارتقای خاموش، conflict می‌دهد.
- آزمون‌های واحد/یکپارچهٔ تبدیل پولی، عدم تبدیل نوع غیرپولی، نوع ناشناخته، overflow، marker و trigger دیتابیس به مجموعهٔ تست اضافه شده‌اند. **هیچ تستی توسط پیاده‌ساز اجرا نشده است.**
- Migration فقط در کد تعریف شده است؛ روی DB عملیاتی یا محلی اجرا نشده است.

برای تأیید مالک، پس از دریافت تغییرات، مجموعهٔ چهارماژولی قبلی Stage5/Canonical را به‌علاوهٔ تست‌های Stage6 و Migration اجرا کنید. نتیجهٔ تست مالک باید پیش از بستن G1 ثبت شود.


## بازبینی G1 پس از تست مالک و کشف تکمیلی G2 در مرز واقعی Stage5 بانک — 2026-12-06

### G1 — وضعیت پس از تست مالک

مالک پس از اصلاح import در `src/forecast/canonical_adapter.py` مجموعهٔ هشت‌ماژولی زیر را اجرا کرد:

```powershell
pytest -q src/tests/test_canonical_writer.py src/tests/test_canonical_stage5_adapter.py src/tests/test_canonical_share_history.py src/tests/test_stage5_forecast.py src/tests/test_canonical_stage6_adapter.py src/tests/test_canonical_queries.py src/tests/test_migration_12_constraints.py src/tests/test_historical_v9_recovery_lineage.py
```

**نتیجهٔ گزارش‌شده توسط مالک: 419 passed in 22.89s.** هیچ تستی توسط ChatGPT یا Agent اجرا نشده است.

بنابراین G1 از حیث تصمیم واحد، پیاده‌سازی کد و مجموعهٔ تست مالک بسته است. این نتیجه شامل اجرای Migration روی دیتابیس نیست؛ Migrationهای 16 (مسیر clean) و 17 (مسیر historical-v9) فقط در کد تعریف شده‌اند و اجرای آن‌ها همچنان gate عملیاتی جداگانه و نیازمند مجوز صریح است. بسته‌شدن G1 به معنی تأیید دیتابیس عملیاتی یا backfill factهای تاریخی نیست.

### G2 — بازبینی اتصال به مصرف‌کنندهٔ واقعی Stage5 بانک

بازبینی هم‌زمان `src/forecast/canonical_adapter.py`، `src/forecast/service.py`، `src/forecast/engine.py`، `src/scripts/seed_data.py` و سند قفل‌شدهٔ `05_Stage5_Forecast_Engine.md` یک شکاف مهم‌تر از صرف نبود approval نشان می‌دهد:

1. Canonical Stage5 adapter فعلی دقیقاً چهار کلید عمومی `REVENUE`, `OPERATING_PROFIT`, `NET_PROFIT`, `TOTAL_EQUITY` را اجباری می‌کند.
2. `service.py::_to_context` این کلیدها را به context عمومی `recent_run_rate_revenue`, `recent_operating_profit`, `recent_net_profit`, `forecast_ending_equity` تبدیل می‌کند.
3. اما شاخهٔ واقعی `industry_code == "BANK"` در `ForecastEngine.generate_forecast` از این زنجیرهٔ عمومی Revenue استفاده نمی‌کند. ورودی‌های مستقیم آن شامل `base_nii`, `baseline_nii_growth`, `bank_net_profit_nii_conversion`, `forecast_net_profit`, `beginning_equity`, `forecast_ending_equity`, `npl_ratio`, `nim`, `loan_growth`, `deposit_growth` و weighted shares است.
4. در حالت Canonical، `generate_forecast` وجود `extra_facts` و override مستقل `share_count` را رد می‌کند. در نتیجه caller نمی‌تواند ورودی‌های تخصصی بانک را از مسیر override قدیمی به‌صورت امن وارد کند.
5. سند قفل‌شدهٔ Stage5 نیز برای بانک مسیر تخصصی Loans/Deposits → NII/NIM → Net Profit → EPS → ROE را تعریف کرده است؛ بنابراین نگاشت چهار Metric عمومی به‌تنهایی قرارداد کامل ورودی Canonical بانک نیست.
6. Adapter مستقل Stage6 پنج کلید `nii`, `nim`, `loan_growth`, `deposit_growth`, `npl` دارد؛ این قرارداد Stage6 به‌خودی‌خود Stage5 را تغذیه نمی‌کند و نباید به‌عنوان جایگزین mapping Stage5 تلقی شود.

**نتیجه:** G2 فقط «چهار نامزد Metric بدون approval» نیست. پیش از ساخت approvalهای تولیدی، باید قرارداد Stage5 بانک و ورودی‌های لازم آن به‌صورت کامل با مسیر Canonical تطبیق داده شود. در وضعیت فعلی، حتی اگر چهار اتصال عمومی approval شوند، این کار به‌تنهایی ثابت نمی‌کند که ورودی‌های لازم برای شاخهٔ BANK فراهم شده‌اند.

### تفکیک شواهد و موارد باز

- Seed پایه، نام و value_type چهار Metric عمومی را نشان می‌دهد؛ تعریف کامل حسابداری، دامنهٔ صورت مالی، تلفیقی/انفرادی، ابعاد و اتصال به ورودی‌های بانک را تصویب نمی‌کند.
- اسناد Draft مربوط به فهرست Metricهای تسهیلات/سپرده، نامزدها و تفسیرهای منبعی مفیدی ارائه می‌کنند، اما خودشان صراحتاً پیش‌نویس‌اند و approval تولیدی محسوب نمی‌شوند.
- `NII`، `NIM`، رشد تسهیلات/سپرده، NPL، تبدیل NII به سود خالص، سود خالص قابل انتساب و weighted shares هرکدام semantics و دوره/بُعد/منبع جداگانه می‌خواهند. نباید فرمول، alias یا Metric ID از روی شباهت عنوان ساخته شود.
- `TOTAL_EQUITY` و داده‌های سود خالص می‌توانند بخشی از context بانک باشند، اما بدون قرارداد مصرف‌کننده و مبنای دقیق (از جمله attributable profit برای EPS) کافی نیستند.
- در حال حاضر هیچ کد mapping یا approval تولیدی برای این ورودی‌های Stage5 بانک اضافه نشده است؛ هیچ داده یا DB تغییر نکرده است.

### اقدام فنی بعدی

گام بعدی باید طراحی یک **BANK Stage5 input contract** باشد که برای هر ورودی واقعی Engine این موارد را مشخص کند: نقش ورودی در مدل، Metric/تعریف حسابداری، منبع گزارش و سرستون، temporal basis (INSTANT/DURATION و YTD/STANDALONE)، واحد/ارز/مقیاس، dimensions و selector، صورت انفرادی/تلفیقی، قواعد PIT و approval مستقل. سپس قرارداد باید به Adapter متصل و با تست query→adapter→service→BANK engine اثبات شود.

تا پیش از تکمیل این قرارداد، G2 باز می‌ماند و نباید چهار mapping عمومی فعلی به‌عنوان approval کامل BANK Stage5 معرفی شوند. وضعیت Task019 و داشبورد تغییر نمی‌کند. هیچ Migration یا DB عملیاتی اجرا نشده است.


### G2 — تکمیل crosswalk شواهد منبع برای BANK Stage5 — 2026-12-06

سند فنی `database/reports/DB_DES_011_CANONICAL_BANK_STAGE5_INPUT_CONTRACT_DRAFT.md` با crosswalk واقعی بین کلیدهای Engine و نمونه‌های گزارش بانکی تکمیل شد. شواهد بررسی‌شده:
- Parsian periodic report 3: جدول T01 صورت سود و زیان، T06 تسهیلات و ذخیره، T07 سپرده‌ها، T10 درآمد تسهیلات اعطایی.
- Saman monthly draft catalogues: چهار Metric تسهیلات و چهار Metric سپرده، هر دو محدود به نمونه و هنوز پیش‌نویس.
- Locked Stage5 BANK engine branch: ورودی‌های NII، رشد NII، تبدیل NII به سود خالص، سود خالص Forecast، equity، NPL، NIM، رشد تسهیلات/سپرده و weighted shares.

نتیجه‌های دقیق:
1. نزدیک‌ترین ردیف منبع به NII، Parsian T01/A15 «خالص درآمد تسهیلات و سپرده‌گذاری» است؛ اما A13 شامل اوراق بدهی و A14 فقط هزینه سود سپرده را نام می‌برد. تطبیق A15 با تعریف `base_nii` هنوز اثبات/تصویب نشده است.
2. T06 در نمونه Parsian مقادیر خاکستری را به تفکیک طبقات کیفیت اعتباری در تاریخ جاری دارد؛ جمع مقایسه‌ای J:K خارج از ناحیه خاکستری مجاز است. بنابراین از همین نمونه رشد هم‌مقایسه تسهیلات قابل استخراج نیست. طبقات «سررسید گذشته/معوق/مشکوک‌الوصول» نیز بدون قاعده رسمی، numerator نسبت NPL را تعیین نمی‌کنند.
3. T07 در نمونه Parsian مانده سپرده را در یک تاریخ و به تفکیک انواع سپرده نشان می‌دهد؛ برای رشد سپرده یا میانگین دارایی‌های مولد سود کافی نیست. نرخ متوسط خارج از مرز جدول/سلول‌های استخراج مجاز این نمونه قرار دارد.
4. کاتالوگ Saman برای مانده آغاز/پایان تسهیلات و سپرده‌ها نامزدهای سری زمانی دارد، اما مختص همان نمونه است و تاریخ/علامت/دامنه مقایسه هنوز در بخش‌هایی باز است.
5. هیچ‌یک از منابع بررسی‌شده تعریف کامل NIM (صورت، میانگین دارایی مولد، annualization و دوره)، NII growth، NII-to-net-profit conversion یا سود قابل انتساب EPS را تصویب نمی‌کند.

**تصمیم فنی:** هیچ Metric ID، mapping، فرمول مشتق، approval یا داده‌ای بر اساس این نامزدها ساخته نشد. G2 همچنان باز است. سند DB_DES_011 فقط پیش‌نویس فنی است و cross-bank standard محسوب نمی‌شود.

**گام مهندسی امن پیشنهادی:** تا وقتی قرارداد BANK-specific Stage5 کامل نشده، Canonical Stage5 نباید با چهار کلید عمومی Revenue/Profit/Equity به‌عنوان ورودی کافی برای BANK تلقی شود. گزینهٔ fail-closed در مرز Service/Adapter باید با تست‌های مالک تثبیت شود، بدون تغییر مسیر Legacy. این guard هنوز پیاده‌سازی نشده است. هیچ DB یا Migration اجرا نشده است.



---

### Absorbed: DB_TEST_003_CANONICAL_FORECAST_READ_CONTRACT.md

# Canonical-to-Forecast Read Contract
**Status:** PROPOSED — source-grounded boundary contract; not an implementation approval  
**Date:** 2026-12-06  
**Scope:** BANK financial facts written by the canonical Excel ingestion path and consumed by Forecast.

## 1. Purpose

Define the safe boundary between canonical Excel persistence and the existing Forecast input query path. This contract does not replace the legacy read path, authorize a database migration, or create production metric/unit mappings.

The canonical Writer is already implemented and has owner-run isolated persistence/readback evidence. The remaining issue is downstream consumption: the current Forecast query reads legacy normalized tables, not canonical tables.

## 2. Source facts established by current code

- `src/ingestion/canonical_writer.py` writes `CanonicalReportVersion`, `CanonicalFinancialPeriod`, and `CanonicalFinancialFact`; it does not write legacy `NormalizedFinancialFact` or legacy `FinancialPeriod`.
- `src/forecast/queries.py` reads `NormalizedFinancialFact.value_irr`, joins legacy `FinancialPeriod` and `ReportVersion`, filters publication time at the caller's cutoff, and emits `ForecastInputRef` values tagged `normalized_financial_facts`.
- Canonical facts hold an integer value plus `value_state`, `value_origin`, source unit/currency/scale, scenario, temporal type and duration basis. Canonical periods hold Jalali date components and `INSTANT/DURATION`. Canonical report versions have their own primary-key namespace and publication/audit/restatement metadata.
- The legacy Forecast model expects a Gregorian period end date and a numeric `value_irr`. The two models are not interchangeable by field renaming or ID reuse.
- The shared Jalali module validates Jalali dates and provides calendar conversion utilities. This makes date projection technically possible, but does not by itself define financial-period semantics.

## 3. Architecture decision

1. Keep the current legacy Forecast query path unchanged and operational while canonical integration is developed.
2. Implement a separate canonical read adapter/query module. Do not add dual writes from the canonical Writer into legacy normalized tables.
3. The adapter must produce the existing Forecast input contract only after every required conversion and selection rule is satisfied.
4. Keep canonical source identity explicit in provenance. Never present a canonical report-version ID as a legacy `report_version_id` without a source-qualified identity contract.
5. Fail closed per unsupported fact/period. No silent unit assumptions, dimension aggregation, period inference, zero substitution, or fallback to legacy data inside the canonical adapter.
6. Do not change ORM schema or migrations for this read adapter unless a later, separately justified requirement proves that the existing schema cannot support the contract.

## 4. Required read semantics

### 4.1 Company and scope

- Require the requested company ID to match the canonical report's company.
- BANK is the only active industry scope. Do not generalize the adapter to other industries.
- Only canonical facts with scenario `ACTUAL` are eligible for the actual financial input path. Forecast/plan scenarios are not actuals.
- Never read `derived_financial_facts` or compute financial outputs in this adapter.

### 4.2 Point-in-time availability and version choice

- A canonical report version is eligible only when its publication datetime is at or before the Forecast cutoff, normalized using the existing UTC-aware cutoff convention.
- Apply the established report-version priority among eligible versions: audited before unaudited; within the same audit status, restated before initial; then latest publication datetime. If the final priority fields still tie and no approved deterministic order exists, fail closed rather than choosing by database ID.
- The version's publication datetime and canonical version identity must be carried into provenance.
- A later-published version must never replace an earlier version for a historical cutoff.

### 4.3 Metric identity and units

- Resolve metric identity through the existing approved identity binding; do not match by display name or fuzzy text at read time.
- A fact can be exposed to Forecast only when its metric is explicitly supported by the BANK Forecast metric contract.
- Convert the stored integer to IRR only through an explicit, approved mapping for the exact source unit, currency, and scale combination. Approval of an identity binding alone is not evidence of a conversion factor.
- Reject missing, conflicting, inactive, or unsupported unit/currency/scale mappings. Never assume that an integer is already IRR.
- The target value must preserve the existing Forecast numeric contract without a second rounding step. No binary-float conversion may occur before the approved numeric boundary.
- Preserve exact source decimal provenance independently of the Forecast-facing numeric value.

### 4.4 Period identity and temporal semantics

- Convert valid Jalali start/end components to Gregorian dates using the shared calendar implementation; do not construct Gregorian dates by arithmetic on Jalali components.
- Preserve `INSTANT` versus `DURATION`. For duration facts, preserve `YTD` versus `STANDALONE`; do not infer one from the other.
- A period is eligible only when its complete temporal identity can be represented by the Forecast consumer. A null/unknown duration length, invalid date, unsupported period span, or ambiguous temporal role must fail closed.
- The adapter must not manufacture quarter values from YTD values. Standalone-quarter and TTM derivation remain runtime-only and belong to their separately defined Forecast logic.
- The company's approved fiscal calendar is required wherever fiscal-year alignment is needed. Missing or unapproved calendar information must not be guessed from the report end date.

### 4.5 Dimensions and value states

- Do not aggregate across canonical dimensions. Only dimensionless facts or facts requested with an exact approved dimension selection may be returned.
- Preserve `REPORTED_VALUE`, `REPORTED_NULL`, and `ZERO_FALLBACK` as distinct states.
- Until a Forecast participation rule explicitly accepts `ZERO_FALLBACK`, it must not be exposed as an ordinary reported zero.
- A reported NULL remains missing; it must not become zero.
- Preserve source provenance for every selected fact.

## 5. Forecast-facing interface requirements

The adapter must preserve the behavioral contract currently relied on by Forecast callers:

- One result per requested metric and eligible reporting period after the version-selection rules are applied.
- Period ordering is chronological and deterministic.
- The latest-period convenience query must select the latest eligible reporting period, not merely the most recently inserted row.
- Every returned metric value has a source-qualified provenance reference containing the canonical version identity and publication datetime.
- The interface must not overload a legacy integer primary key with a canonical ID. If the current `ForecastInputRef` shape cannot represent the canonical source identity safely, extend it compatibly with an explicit source namespace rather than reusing an ID from another table.
- Existing legacy callers and tests remain behaviorally unchanged until the canonical path is explicitly enabled.

## 6. Acceptance gates before implementation

The following evidence is required before the adapter can return production BANK values:

1. A complete approved BANK Forecast metric allowlist, including the exact metric identity for every Forecast input.
2. An approved conversion table from each allowed `(source_unit, source_currency, source_scale)` tuple to the Forecast target unit (IRR), including exact factor and rejection rules.
3. An approved dimension-selection policy for each exposed metric; no implicit aggregation.
4. A complete mapping from canonical temporal identities to the period semantics required by each Forecast consumer, including YTD and standalone handling.
5. A decision on whether `ZERO_FALLBACK` participates in Forecast inputs.
6. A caller-level compatibility review of every use of `load_financial_facts` and `load_financial_fact_periods`, including assumptions about period IDs and provenance IDs.
7. Isolated integration tests for PIT cutoffs, audit/restatement priority, exact ties, unit conversion, Jalali conversion, INSTANT/DURATION, YTD/STANDALONE, dimensions, NULL/zero states, and coexistence with legacy reads.

No operational database, migration, or production workbook is required to draft this logical contract. Those remain separate acceptance gates.

## 7. Explicit non-goals

- No copying canonical facts into legacy tables.
- No automatic conversion based solely on a unit label or display name.
- No universal/non-BANK metric mapping.
- No inference of missing fiscal calendars, dimensions, temporal roles, or unit scale.
- No database migration or schema alteration.
- No Forecast algorithm, valuation, or derived-metric changes.

## 8. Current disposition

This document records the safest implementation boundary from the current source. It is a proposed contract, not proof that all mappings have been approved. The legacy Forecast path remains the only currently evidenced read path. Task 019 / DB-TEST-003 remains **PARTIAL** until the acceptance gates above are closed and the canonical adapter is implemented and owner-tested.

## 9. As-built reconciliation — Task 021 (2026-12-06)

This section supersedes the conflicting as-built statements in §8. The current repository already contains an opt-in canonical Forecast path; the adapter is not a future-only component.

Verified current path:
- `src/forecast/service.py::generate_forecast` selects the legacy financial read path when `canonical_metric_bindings` is omitted.
- When canonical bindings are supplied, the service rejects legacy financial overrides and calls `src/forecast/canonical_adapter.py::load_stage5_input`; canonical financial facts are not silently mixed with legacy financial facts.
- `load_stage5_input` validates BANK scope, active approved metric identity bindings, and an approved company fiscal calendar, then reads canonical facts through `src/forecast/canonical_queries.py::load_canonical_financial_facts`.
- Canonical weighted-share calculation remains dependent on a legacy `FinancialPeriod` target-period row, even though the share observations and financial facts are canonical.
- The canonical query applies publication-time PIT filtering and ranks audited/restated quality, publication datetime, version number, and finally canonical surrogate ID.

The following statements in §8 are therefore superseded:
1. “The legacy Forecast path remains the only currently evidenced read path” — inaccurate; an opt-in canonical path exists and is exercised by adapter/service tests.
2. “The adapter must not manufacture quarter values” — too broad for the existing Stage 5 contract. The current implementation intentionally derives runtime-only standalone quarters from contiguous additive YTD facts, and tests assert the differences and both source-version references. This behavior is not persisted. The contract now permits this narrowly for approved `PERIODIC_FINANCIAL` additive YTD chains with supported 3/6/9/12-month spans; it does not approve arbitrary period inference or direct standalone input.
3. “The canonical adapter is not implemented” — superseded by the current source and tests.

Open gaps, not yet production approvals:
- Source unit/currency/scale are checked for exact tuple consistency, but no approved conversion to Forecast IRR is applied; integer values pass through unchanged.
- The DTO carries `value_state` but drops ORM `value_origin`; `ZERO_FALLBACK` is accepted by quarter derivation and can enter numeric Stage 5 inputs. Its participation policy remains unapproved.
- Final version ties are currently broken by `canonical_report_version_id`, while the proposed policy requires fail-closed ambiguity when approved priority fields tie.
- Canonical fact provenance is source-labelled and includes canonical version ID/publication time, but lineage is incomplete; canonical-derived service refs currently inherit the legacy `FACT_SOURCE` label.
- Weighted canonical shares still use legacy `FinancialPeriod` to resolve the forecast target window.
- The legacy financial query orders periods by surrogate `period_id`, not chronological `end_date`; this is a separate legacy-path correctness risk.
- Existing tests do not yet prove the complete real database-query → canonical adapter → Forecast service path in one isolated integration scenario.

The complete gap register, evidence, implementation sequence, and file list are recorded in `database/reports/DB_TEST_003_CANONICAL_FORECAST_GAP_CLOSURE_PLAN.md`.

**Disposition:** keep the canonical path opt-in and the legacy default unchanged. Task 019 / DB-TEST-003 remains **PARTIAL**. No production BANK metric/unit mapping, ZERO_FALLBACK policy, EPS attribution rule, operational database acceptance, or production workbook approval is inferred. No code, ORM, schema, migration, or database was changed; no tests or scripts were run.
## 10. Task 023/024 — implemented Forecast corrections and owner-run verification (2026-12-06)

The current code now addresses four bounded defects identified by the Task 021/022 audit:
1. Canonical report-version ties that remain unresolved after business-priority ranking fail closed instead of using the surrogate canonical version ID.
2. Canonical Forecast input references preserve `value_state` and `value_origin`; `ZERO_FALLBACK` is rejected until its business policy is explicitly approved.
3. Canonical-derived Stage 1 provenance is source-qualified as `derived_from_canonical_financial_facts`; the legacy path retains its legacy label.
4. Legacy financial period groups are ordered by `FinancialPeriod.end_date`, with `period_id` as a deterministic secondary key.

Task 024 updated two stale assertions in `src/tests/test_canonical_stage5_adapter.py` to match the correct canonical-mode provenance label. This was a test-only correction; no production code changed in Task 024.

The owner ran `src/tests/test_canonical_writer.py`, `src/tests/test_canonical_stage5_adapter.py`, and `src/tests/test_stage5_forecast.py` together and reported **345 passed in 9.50s**.

This verifies the targeted regression set only. The adapter remains opt-in and the legacy default remains unchanged. No production BANK metric-key approval or source unit/currency/scale → IRR conversion is established. The canonical weighted-share target window still depends on legacy `FinancialPeriod`; the complete database-query → adapter → service integration test is still outstanding. `ZERO_FALLBACK` remains unsupported and fails closed.

**Disposition:** Task 019 / DB-TEST-003 remains **PARTIAL**. The result does not authorize or imply operational database access, migrations, production workbook approval, or production semantic mapping approval. Task 015 and Task 018 statuses remain unchanged. Dashboard counts and percentages are not changed. The owner ran the tests; neither ChatGPT nor the Agent ran them.



## Absorbed source reports — downstream integration

The complete downstream integration and canonical ingestion alignment reports below are consolidated verbatim. Their implementation evidence is bounded to the named code paths and owner-run tests; production caller and semantic approval gaps remain as stated in the current Master Packet/W8 report.


---

### Absorbed: DB_TEST_003_EXCEL_DOWNSTREAM_INTEGRATION.md

# DB-TEST-003 - Excel integration and downstream contracts

## Prompt 13 integration increment (2026-12-06)

Task 019 remains **PARTIAL**. Added `src/tests/test_excel_canonical_ingestion_integration.py`. It runs the real in-process Reader, deterministic Matcher, adapter candidate builder, canonical admission, and the real `ApprovalGate` wrapper. The database-backed template repository is replaced at its existing injection point by a controlled resolver. The gate's shared `resolve_plan_approvals` database lookup is replaced by a narrow session/resolver double; therefore live approval catalog behavior remains unverified.

The new integration cases cover a `CANONICAL_PLAN_READY` result with source/template/fact provenance continuity and a literal zero, while preventing any call to `write_canonical_plan`. Failure cases cover unreadable workbooks, missing and ambiguous templates, candidate rejection, incomplete selections, malformed and mismatched artifact hashes, unsupported report type, and approval rejection. Each asserts status/diagnostics and absence of partial submissions or a plan on failure. This proves only the pure plan boundary; it does not prove persistence.

No production module, ORM model, schema, migration, database file, or master task register was changed. Tests were not run.

## Task 015 source-level audit

`CanonicalPersistencePlan` and `PlannedFact` use external string identities and preserve both a `Decimal` source value and an integer projection. The canonical ORM models use database integer foreign keys and persist canonical Jalali date components; the Writer resolves external bindings before writing the canonical tables. Separately, the legacy `FinancialPeriod` uses Gregorian `Date` columns and an `is_ytd` flag, and `NormalizedFinancialFact` stores `Numeric(30,4)` values behind that legacy period model. No source bridge from a canonical plan into the legacy normalized-fact contract was found, so equivalence between those read models is not established.

`CanonicalPersistencePlan.physical_persistence_compatible` defaults to `True`, but this source review did not inspect or operate a database and cannot substantiate physical compatibility. Task 015 remains **PARTIAL**; no physical-persistence compatibility is claimed.

Status: `PARTIAL` (owner tests accepted)

## Integration path exercised

The integration tests call the public `adapt_excel_source()` interface with in-memory synthetic XLSX bytes. That function invokes the actual `read_excel_source()` reader, `match_template()` with a synthetic `TemplateVersion`, candidate construction and submission, and, when explicitly requested, `prepare_canonical_batch()`. These fixtures demonstrate the code path only; they are not production template or mapping approvals.

## Coverage added and strengthened

Two new test functions were added to `src/tests/test_excel_adapter.py`:

- `test_instant_period_and_exact_decimal_survive_the_full_chain` exercises an explicitly selected INSTANT Jalali period and verifies its type, equal start/end, absent duration basis, source coordinate on the candidate, and exact `Decimal` retained in the plan.
- `test_duplicate_and_conflicting_facts_keep_all_or_nothing_admission_semantics` verifies that identical same-identity facts collapse with `duplicate_count == 1`, while differing values for the same identity return `INTRA_BATCH_CONFLICT` and no partial plan or submissions.

Existing full-chain cases were strengthened:

- The successful admission case asserts explicit company, report type/version, metric, unit, currency, scale, period mapping, exact source decimal, the plan's integer projection, Jalali period identity, duration basis, source artifact hash, template identity/hash, extraction owner, approval references, and the execution-disabled/non-persistence-compatible plan flags.
- The YTD/STANDALONE multi-period case asserts both distinct period identities, explicit bases, exact source decimals, integer values, and source coordinates.
- Fingerprint rejection now uses a separately generated workbook with changed source content and the original expected hash.
- Selection validation now covers an explicitly unapproved currency mapping.
- The partially invalid owned unit is exercised with admission requested and verifies deterministic diagnostics, no submissions, and no plan.

Existing adapter tests continue to cover blank versus reported zero versus approved ZERO_FALLBACK, formula rejection, unapproved templates, wrong worksheet identity, missing and ambiguous selections, and deterministic fail-closed behavior. No existing assertions were weakened.

## Downstream contracts and concrete blocker

The chain genuinely exercises the reader observation contract, approved structural matcher, candidate/submission DTOs, and the pure all-or-nothing admission plan. It verifies period identity as `(temporal_type, Jalali start, Jalali end)`, explicit `duration_basis`, metric identity, source units/currency/scale, source `Decimal`, and the plan's separate rounded integer projection.

No supported production bridge currently accepts `CanonicalPersistencePlan` or `PlannedFact` and writes to the downstream ORM contracts. `src/forecast/queries.py` reads `NormalizedFinancialFact` joined to `FinancialMetric`, `ReportVersion`, and `FinancialPeriod`; `src/models/normalized.py` requires database IDs and stores `value_irr` as `Numeric(30,4)`; `src/models/period.py` stores Gregorian dates and period-wide `is_ytd`. The available `src/ingestion/service.py` is the existing raw-row ingestion path, not a canonical-plan writer. Creating a bridge would exceed this test task's boundaries, so consumer-level period/date, unit conversion, metric-ID mapping, numeric storage, publication, and transaction behavior remain unproven.

Source coordinates are retained on `CanonicalInputCandidate` in each adapter submission. They are not fields on `PlannedFact`, consistent with the current Section 3.11 decision not to require permanent exact cell locators. Therefore the tests assert the coordinate at the candidate/submission boundary and do not claim it is persisted downstream.

Synthetic fixtures do not establish production template approval, authenticated company/report/metric/unit/currency/scale mappings, production period mapping, or an approved extraction standard. Those approvals and the canonical ORM writer remain open blockers. No production approval is inferred by these tests.

## Changed files

- `src/tests/test_excel_adapter.py`
- `database/reports/DB_TEST_003_EXCEL_DOWNSTREAM_INTEGRATION.md` (this report)
- `database/reports/DB_TEST_002_CORRECTION.md` (owner acceptance recorded)
- `database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md` (Sections 9.40, 9.42, and new 9.43)
- `reply.md`

No production module, ORM/model, schema, migration, database, or `WORKFLOW_RULES.md` was changed. The pre-existing workspace modification to `prompt.md` was preserved.

## Static checks and test status

Static AST parsing and inspection of the public call chain and downstream interfaces were performed. The test file has two new test functions; existing functions were extended. `git diff --check` was run. Tests were not run by the agent, as required by `PROMPT.md`.

Owner command:

```powershell
.\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_task019_20261121 src/tests/test_excel_adapter.py src/tests/test_excel_canonical_input.py src/tests/test_excel_template_matching.py src/tests/test_excel_source_reader.py src/tests/test_canonical_ingestion_admission.py src/tests/test_stage6_evaluation_foundation.py src/tests/test_stage6_p25_selection.py
```

Owner acceptance for the command above was reported exactly as:

```text
115 passed in 2.75s
```

Task 019 remains `PARTIAL`: production template and semantic mapping approvals are unavailable, no physical writer connects the plan to downstream ORM models, and compatibility with `NormalizedFinancialFact` / `FinancialPeriod` has not been proven. The owner test result does not resolve those blockers. Dashboard totals were not changed.


## Owner-run focused regression evidence — 2026-12-06

The owner executed:

```powershell
.\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_task019_20261206 src/tests/test_excel_canonical_ingestion_integration.py src/tests/test_excel_adapter.py
```

**Result: 19 passed in 4.06s.** This command includes the new test_excel_canonical_ingestion_integration.py module and the complete test_excel_adapter.py module. It supersedes neither the separately reported historical 115-test command nor the broader acceptance commands; the 19-pass result is a distinct, focused owner-run verification.

The passing tests verify the in-process plan/admission boundary only. They do not exercise live database-backed template or approval catalog resolution, canonical ORM persistence, commit/rollback, or downstream read-model compatibility. Task 019 remains **PARTIAL**.

## Reconciliation with current canonical Writer evidence — 2026-12-06

The earlier statements in this report that no canonical-plan ORM writer exists and that canonical writer/approval resolution remain wholly unimplemented are superseded by current source and owner-run evidence.

`src/tests/test_canonical_writer.py::test_synthetic_xlsx_runs_reader_match_admission_writer_and_readback` calls `ingest_excel_source()` with a synthetic XLSX and an isolated SQLite session factory. The test creates and approves a template through `TemplateCatalogRepository` and `TemplateLifecycleService`, supplies controlled selection approvals, invokes the actual writer, and verifies persisted canonical report-version/template linkage, canonical fact readback, Jalali period, rounded integer value, exact Decimal provenance, and completed ingestion/audit state. The same test module includes a whole-report-version rollback regression. The owner ran the full module with **23 passed in 628.73s**, recorded in Master Packet §9.79.

This evidence means canonical persistence is no longer an unimplemented path. It does not mean the dedicated `test_excel_canonical_ingestion_integration.py` itself reaches the writer: that module intentionally stops at `CANONICAL_PLAN_READY` and substitutes the database-backed template/approval resolver at its injection boundary. The Writer module supplies the separate synthetic XLSX-to-persistence/readback evidence.

Task 019 remains **PARTIAL** for narrower, still-open reasons:
- no approved representative production workbook/template and authenticated production semantic/temporal mapping set has been accepted;
- the canonical Jalali/integer store has not been shown equivalent to or bridged into downstream consumers still reading legacy `FinancialPeriod` and `NormalizedFinancialFact` contracts;
- no owner acceptance against the operational database or production concurrency/cross-database environment is established.

The 23 passing tests use isolated temporary SQLite fixtures. No operational database or migration was accessed or changed in this reconciliation, and no tests were run by ChatGPT.

## Forecast consumer source audit — 2026-12-06

A direct source review confirms a real remaining downstream integration gap; this conclusion is based on executable code, not the older report wording.

- `src/forecast/queries.py` imports and queries only `NormalizedFinancialFact`, `FinancialPeriod`, `FinancialMetric`, and legacy `ReportVersion`. Its PIT filter is `ReportVersion.publication_datetime <= cutoff`, and its emitted provenance source is `normalized_financial_facts`. No query of `CanonicalFinancialFact` or `CanonicalReportVersion` occurs in this module.
- `src/ingestion/canonical_writer.py` writes `CanonicalFinancialFact` and `CanonicalReportVersion`; it does not write `NormalizedFinancialFact` or legacy `FinancialPeriod`. No supported conversion/dual-write path from the canonical Writer to the legacy Forecast read model was found in the reviewed files.
- The schemas are not drop-in interchangeable. Canonical facts store `value_integer`, `value_state`, `value_origin`, `source_unit`, `source_currency`, and `source_scale`; the legacy Forecast query reads `value_irr` (Numeric(30,4)). Canonical periods store Jalali components and `INSTANT/DURATION`; legacy periods expose Gregorian `start_date/end_date`, `period_type`, `fiscal_year`, and `is_ytd`. Canonical report versions have their own integer key and external string identity; legacy report versions have a separate keyspace and publication/version contract.
- Therefore, switching Forecast reads directly to canonical rows or mirroring them into legacy rows would require explicit, approved semantics for unit/currency/scale → IRR, Jalali → Gregorian period projection, temporal/YTD interpretation, scenario and dimension filtering, report-version provenance identity, and quality/value-state eligibility. The current reviewed code does not establish a complete approved mapping for those transformations.

**Engineering disposition:** do not change the Forecast query or add dual writes as a mechanical refactor. The remaining work is a separately specified canonical-to-Forecast read contract, followed by implementation and tests. Until that contract is approved, the existing legacy Forecast path remains the only evidenced production consumer path. Task 019 remains **PARTIAL**. This audit changed documentation only; no tests, database, migrations, or workbooks were accessed or changed.

## Canonical-to-Forecast read contract — 2026-12-06

The proposed logical boundary is now recorded in `database/reports/DB_TEST_003_CANONICAL_FORECAST_READ_CONTRACT.md`. It selects a separate canonical read adapter and preserves the legacy Forecast path until approved BANK metric/unit mappings, temporal and dimension semantics, source-qualified provenance, and all relevant caller assumptions are covered. The contract is proposed only; no production adapter or owner acceptance is claimed. Task 019 remains **PARTIAL**.

## Canonical Forecast as-built audit and gap-closure plan — Task 021/022 (2026-12-06)

The independent read-only Task 021 audit established that the current repository already has an opt-in canonical Forecast path. This corrects earlier sections that described the adapter as absent or the legacy path as the only evidenced consumer path.

Current source path:
- `src/forecast/service.py::generate_forecast` dispatches to the legacy read path by default and to `canonical_adapter.load_stage5_input` when canonical bindings are explicitly supplied.
- The canonical adapter validates BANK scope, approved active metric identity bindings, and the approved fiscal calendar; canonical facts are read from `CanonicalFinancialFact` through `canonical_queries.py`.
- Canonical financial facts are not dual-written to legacy normalized tables, and canonical mode rejects legacy financial fact overrides.
- Canonical weighted shares still use a legacy `FinancialPeriod` row to determine the target period window.

Task 021 identified these concrete gaps:
1. Exact source unit/currency/scale tuples are validated, but no conversion to the Forecast target unit (IRR) is applied; `value_integer` passes through unchanged.
2. `CanonicalFactAtCutoff` carries `value_state` but not ORM `value_origin`; `ZERO_FALLBACK` can enter the derived numeric quarter path.
3. The canonical version rank uses `canonical_report_version_id` as its final tie-break, contrary to the proposed fail-closed tie policy.
4. Canonical refs carry a source label, canonical version ID, and publication time, but provenance is incomplete; service-derived refs use the legacy `FACT_SOURCE` label even in canonical mode.
5. Legacy period grouping sorts by `period_id`, not chronological `end_date`.
6. Current tests cover DTO/builder behavior and mocked service dispatch, but do not prove the complete database query → adapter → Forecast service path together.

The existing runtime-only additive-YTD-to-standalone-quarter derivation is intentional and covered by tests. The earlier contract's blanket prohibition is narrowed: only the existing explicitly declared additive YTD chain and supported period spans are permitted; no derived values are persisted.

The ordered gap-closure plan and exact file boundaries are in `database/reports/DB_TEST_003_CANONICAL_FORECAST_GAP_CLOSURE_PLAN.md`. No production mappings or business policies are inferred. Task 019 remains **PARTIAL**. No production code, ORM, schema, migration, or database was changed; no tests or scripts were run by ChatGPT.
## Task 023/024 — targeted Forecast gap corrections and owner acceptance (2026-12-06)

Task 023 made the following code corrections:
- Canonical report-version ties that remain equal after business-priority fields now fail closed rather than selecting by surrogate ID.
- Canonical input refs preserve `value_state` and `value_origin`; `ZERO_FALLBACK` is rejected pending an explicit approved policy.
- Canonical-derived Stage 1 refs use `derived_from_canonical_financial_facts`, while legacy provenance remains unchanged.
- Legacy financial period groups sort by chronological `end_date`, using ID only as a deterministic secondary key.

Task 024 corrected the two obsolete canonical-mode test expectations in `src/tests/test_canonical_stage5_adapter.py`. It changed no production code.

The owner ran the following modules together and reported **345 passed in 9.50s**:
`src/tests/test_canonical_writer.py`, `src/tests/test_canonical_stage5_adapter.py`, and `src/tests/test_stage5_forecast.py`.

This is focused regression acceptance for the changes above, not full Task 019 acceptance. Remaining gaps include approved BANK metric-key mappings, source unit/currency/scale conversion to IRR, the canonical weighted-share target-period dependency on legacy `FinancialPeriod`, and a database-backed end-to-end canonical query → adapter → Forecast service test. Task 019 remains **PARTIAL**. No operational database, migration, or production mapping approval is claimed. Tests were run by the owner, not by ChatGPT or the Agent.

## Current-source reconciliation — 2026-12-13 (W8 Discovery)

This addendum supersedes stale statements in earlier sections that say the canonical Stage 5/6 read bridge is absent, that canonical weighted shares still require a legacy FinancialPeriod lookup, or that canonical version ranking still uses a surrogate-ID tie-break. Those statements describe earlier source snapshots.

### Current executable source boundary

- `src/ingestion/excel/reader.py` → deterministic template matcher / adapter → canonical admission and approval gate → `src/ingestion/canonical_writer.py::ingest_excel_source()` now provides the canonical Excel persistence path. The writer persists canonical report versions, Jalali periods, integer facts, provenance and ingestion audit; it does not write legacy `NormalizedFinancialFact` or `FinancialPeriod` rows.
- `src/forecast/service.py::generate_forecast()` preserves legacy behavior when `canonical_metric_bindings` is omitted and explicitly selects `src/forecast/canonical_adapter.py::load_stage5_input()` when bindings are supplied. Canonical mode rejects legacy financial overrides and does not silently fall back.
- Stage 5 canonical reads use `src/forecast/canonical_queries.py::load_canonical_financial_facts()`. The query applies publication-time cutoff before ranking, uses audited/restated/publication priority and raises on unresolved priority ties rather than choosing a surrogate ID. The returned DTO carries both `value_state` and `value_origin`; `ZERO_FALLBACK` is rejected by the Stage 5 adapter pending policy approval.
- Canonical Stage 5 weighted-share calculation now accepts an explicit Jalali target start/end and reads canonical share observations; it no longer requires a legacy `FinancialPeriod` target row. The target range and coverage must be supplied/validated; unavailable coverage remains unavailable rather than inferred.
- Stage 6 has an opt-in canonical adapter in `src/kpi/canonical_adapter.py` with exactly five supported input keys (`nii`, `nim`, `loan_growth`, `deposit_growth`, `npl`). It validates BANK scope, selected metric approvals, explicit temporal/unit/dimension/period bindings and invokes existing KPI formulas unchanged. It does not create a production binding catalog or caller workflow.

### Current owner evidence and remaining acceptance gaps

- The owner-reported six-suite Stage 5/6/query/writer regression run is 370 passed (DB-IMPL-002 report; duration was truncated in the recorded output). The owner-reported follow-up run of writer + Stage 5 adapter + Stage 5 Forecast suites is 345 passed in 9.50s. These are fixture regression results, not production semantic approval.
- The eight-gap Stage 5/6 code/test subscore in the current gap-closure report is 7/8 (87.5%); it is not Task 019's overall acceptance percentage. The remaining G2 gate is the approved BANK Stage 5 metric meaning/binding package. The same report records that G1 conversion implementation is closed at code/test level, but clean Migration 16 / historical-v9 Migration 17 and installation of the policy marker remain operational gates.
- The canonical path remains opt-in. The current source audit reports no in-repository production caller supplying the Stage 5 bindings and no application-shell caller for the Stage 6 canonical adapter. External callers cannot be ruled out from this checkout.
- Production workbook/template identity, authenticated semantic/temporal approvals and independent later-period acceptance remain open. W5/W6 owner decisions are prerequisites; synthetic XLSX fixtures do not satisfy them.
- No complete database-backed query → adapter → Forecast service acceptance against an installed target is recorded here. The historical Migration 9 conflict and current installed DB lineage remain unresolved.

**Disposition:** Task 019 remains PARTIAL. No metric ID, financial meaning, unit conversion, company binding, approval or production workflow is inferred. No source code, tests, ORM, schema, migration, database or workbook was changed by this reconciliation; no tests were run by the agent.
### Superseding owner evidence and Stage 5/6 gap reconciliation — 2026-12-13

This subsection supersedes the immediately preceding summary where it cites 370/345 as the latest owner evidence or describes the canonical weighted-share path as unresolved.

- Master Packet §§9.89–9.90 and §9.92 record owner-run monetary conversion-policy evidence of 419 and then 420 passed. G1 is closed at code/test level only: the versioned conversion policy and provenance marker are implemented, but clean Migration 16 / historical-v9 Migration 17 have not been applied to installed targets and older facts without the marker remain fail-closed.
- Master Packet §§9.90–9.96 records the BANK Stage 5 fail-closed guard and the 420-pass owner regression. The guard rejects incomplete mappings; it does not approve Metric meaning or create production BANK mappings. G2 remains the outstanding semantic gate.
- Master Packet §9.86 records 366 passed in 13.40s across the four-module Stage 5/canonical-share suite. Canonical weighted-share loading now uses an explicit Jalali target range and canonical share observations; it no longer looks up a legacy `FinancialPeriod` in canonical mode. Missing/invalid/reversed ranges or incomplete coverage remain unavailable/fail-closed.
- The current gap-closure report records 7/8 (87.5%) across its eight named Stage 5/6 code/test gaps. This is a subscore only, not Task 019 completion. G2 remains open; installed Migration 16/17, old-fact marker reconciliation and other operational/production acceptance remain open.
- Task 026's integration evidence includes a temporary-DB canonical query → Stage 5 adapter → `generate_forecast` test, with only the final `ForecastEngine.generate_forecast` boundary stubbed. The owner 366-pass run includes this integration module. This is stronger than a DTO-only test, but remains isolated-fixture evidence and does not prove a production application caller or installed DB workflow.
- The Stage 6 adapter retains its exact five-key contract (`nii`, `nim`, `loan_growth`, `deposit_growth`, `npl`) and invokes existing KPI formulas; no approved production binding package or in-repository application caller has been located.

**Current disposition:** Task 019 remains PARTIAL. The 420-pass G1/G2 guard evidence, 366-pass canonical share/Stage5 integration evidence and 7/8 subscore do not close production G2 semantics, installed Migration 16/17, production callers, workbook/template approvals or global downstream acceptance. No tests, migrations or database operations were run by the agent.


---

### Absorbed: DB_ING_002_CANONICAL_INGESTION_ALIGNMENT.md

# DB-ING-002 — canonical ingestion admission and persistence alignment

**Task:** 015  
**Status:** PARTIAL  
**Date:** 2026-11-20

## Result

Added a pure, deterministic admission boundary in `src/ingestion/canonical_admission.py`. It accepts a complete tuple/list of `CanonicalInputCandidate` submissions plus explicit revision context and immutable snapshots of existing versions/facts. It either returns a frozen logical plan or rejects the complete batch with sorted, stable diagnostics. It has no ORM/session imports and cannot execute persistence. The plan explicitly records `transaction_owner=CALLER`, `atomicity_unit=REPORT_VERSION`, `execution_allowed=False`, and `physical_persistence_compatible=False` (`PHYSICAL_SCHEMA_INCOMPATIBLE`).

Focused synthetic tests were added in `src/tests/test_canonical_ingestion_admission.py`. **Tests were not run**, as PROMPT.md assigns execution to the owner. Owner command:

```powershell
.\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_task015_20261120 src/tests/test_canonical_ingestion_admission.py src/tests/test_excel_canonical_input.py
```

## Implemented behavior

- Admission is all-or-nothing. Missing or malformed context, candidate identity, source value, provenance, approvals or period causes rejection; no candidate is silently omitted.
- Source revision and artifact hash are explicit inputs. Correction identity is explicit through a new version and optional `supersedes_version_id`; neither correction status, publication time, audit state nor revision identity is inferred. Existing versions are only referenced and preserved.
- Fact identity in the logical plan is report-version + temporal period + Metric + dimensions. Identical duplicate submissions collapse deterministically; different payloads at the same identity reject. Replays against supplied existing snapshots are accepted as unchanged only when payload, revision, standard and source identity agree. Conflicts and incomplete replays reject.
- Exact source Decimal is retained, with the logical signed-64-bit integer computed using `ROUND_HALF_UP` and range checked. A source-reported zero remains `SOURCE_REPORTED`. `ZERO_FALLBACK` is a distinct origin and requires a blank source value, exact zero, and a unique explicit approved rule for the candidate Metric. Missing values are never automatically changed to zero.
- An `OTHER_*` Metric requires a unique explicit approved selection whose identity exactly matches that Metric. Raw-row and calculated submissions have explicit prohibition codes.
- The plan contains canonical identities, source/revision/artifact and template identities, period and duration basis, unit/currency/scale, value origin, and approval references; it excludes source text and cell/workbook-row observations.
- No connection to the legacy CODAL writer or database is made. This code opens no transaction and performs no commit. A future writer must own the DB-DES-005 `REPORT_VERSION` atomic unit: durable STARTED audit, validate complete batch, atomically write Report/Version/facts/audit COMPLETED, and record FAILED separately after rollback.

## Stable rejection codes

`BATCH_EMPTY`, `BATCH_CONTEXT_INVALID`, `CANDIDATE_TYPE_INVALID`, `RAW_ROW_PROHIBITED`, `CALCULATED_FACT_PROHIBITED`, `IDENTITY_MISSING`, `APPROVAL_REFERENCE_MISSING`, `MAPPING_AMBIGUOUS`, `REPORT_VERSION_MISMATCH`, `COMPANY_MISMATCH`, `SOURCE_ARTIFACT_MISMATCH`, `CANDIDATE_INVALID`, `VALUE_MISSING`, `VALUE_INVALID`, `SOURCE_NUMBER_MISMATCH`, `SOURCE_FLOAT_PRECISION_UNAVAILABLE`, `ZERO_FALLBACK_INVALID`, `ZERO_FALLBACK_APPROVAL_MISSING`, `OTHER_APPROVAL_MISSING`, `INTEGER_RANGE_EXCEEDED`, `INTRA_BATCH_CONFLICT`, `EXISTING_FACT_CONFLICT`, `EXISTING_VERSION_CONFLICT`, `SOURCE_REVISION_REUSED`, `SUPERSESSION_TARGET_MISSING`, `SUPERSESSION_IDENTITY_INVALID`, and `ZERO_FALLBACK_SOURCE_UNSUPPORTED`.

Diagnostics are deduplicated and sorted by code and identity, so rejection output does not depend on candidate ordering. Duplicate economic payloads now collapse only when complete plan provenance also matches: template ID/version/hash, source label/header identities and their approval references, extraction owner, and all other identity/reference pairs. Different provenance rejects with `DUPLICATE_PROVENANCE_CONFLICT`; no first-candidate provenance is selected or merged away. Existing-fact replay equality includes the same provenance.

Additional stable codes for this correction: `DUPLICATE_PROVENANCE_CONFLICT` at the batch boundary and `ZERO_FALLBACK_APPROVAL_INVALID` at the candidate builder boundary.

## Correction update — duplicate provenance and ZERO_FALLBACK builder path

`PlannedFact` retains extraction owner and exposes a normalized provenance key. The admission duplicate-collapse path compares both economic payload and that key. Synthetic cases cover a different template hash, a different header approval, a different label approval, and a different extraction owner; each is evaluated in both input orders and expects identical diagnostics. The old identical duplicate and conflicting-value cases remain.

The Excel builder now accepts an optional `zero_fallback_rule`. With no rule, BLANK still fails with `SOURCE_VALUE_MISSING`; a rule must be approved, unique, carry an approval reference, and match the selected Metric. Only then can it produce a candidate whose source kind remains `BLANK`, with no source text/native number and a logical Decimal zero. `build_candidate_submission()` binds that candidate to `ValueOrigin.ZERO_FALLBACK` and the exact rule. Populated cells reject a supplied fallback rule. A builder-to-submission-to-batch synthetic test exercises this full path and checks reported zero remains separate. This is a narrow, backward-compatible extension to the Task 014 builder boundary required to avoid manufacturing source evidence.

## Physical incompatibilities and open work

The logical plan is **not compatible with production persistence on the current ORM/schema**:

1. `NormalizedFinancialFact` uses `value_irr Numeric(30,4)` and a uniqueness key on `(company_id, period_id, metric_id, source_report_version_id)`. It does not represent the plan's canonical signed integer, explicit value origin/state, dimensions in the logical key, source currency/unit/scale, extraction-standard identity, or approval/provenance references. Its current raw/mapping foreign keys are optional and do not provide the required canonical identity.
2. `FinancialPeriod` stores Gregorian `Date` endpoints and period-wide `is_ytd`; it does not encode the Jalali period tuple plus the per-fact temporal type/duration basis required by the plan and DB-DES-011.
3. `ReportVersion` has version/publication/current/restatement/supersedes fields but no explicit source revision identity and source artifact hash to enforce the plan's idempotency boundary. `IngestionRun` does not supply the full required source/standard revision identity either.
4. The existing CODAL ingestion path writes raw financial facts and commits independently; it does not implement this boundary or DB-DES-005's report-version atomicity. It was not modified or invoked.

Accordingly the new plan sets `physical_persistence_compatible=False` and cannot be submitted to an ORM writer. Migration 9 remains unresolved. Open work includes approved physical schema/migration decisions, complete model mapping for these identities/invariants, authenticated approval resolution, writer integration with DB-DES-005 transaction/audit semantics, and owner-run execution of the focused suite. The original admission increment did not modify Task 014; this correction makes only the documented, backward-compatible builder extension for approved BLANK fallback. No Parsian template or production mapping was connected.

## Changed files

- `src/ingestion/canonical_admission.py` — pure admission and logical-plan boundary.
- `src/ingestion/excel/canonical_input.py` — explicit rule-gated BLANK candidate construction.
- `src/tests/test_canonical_ingestion_admission.py` — synthetic focused coverage; not executed.
- `database/reports/DB_ING_002_CANONICAL_INGESTION_ALIGNMENT.md` — this evidence report.
- `database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md` — Task 015 status, dashboard and evidence entry.
- `reply.md` — execution note.

No ORM, schema, migration, database, workbook, unrelated Task 014 behavior or production writer was changed or used. The narrow fallback-gated builder extension is described above.

**Final Task 015 status: PARTIAL.** Evidence: pure non-executable admission plan and synthetic tests added. Remaining: physical schema approval/compatibility, production writer and atomicity integration, and owner-run tests.

Correction update changed six files: `src/ingestion/canonical_admission.py`, `src/ingestion/excel/canonical_input.py`, `src/tests/test_canonical_ingestion_admission.py`, this report, `database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md` (evidence wording only; status/dashboard unchanged), and `reply.md`. Tests were not run.


## Follow-up — canonical writer report-type guard (PROMPT 12, 2026-12-04)

A shared runtime whitelist now defines the two permitted CODAL report types in `src/ingestion/excel/report_types.py`. Canonical admission and canonical writer both consume the same predicate. The writer independently validates the plan envelope and rejects unsupported report types with `REPORT_TYPE_UNSUPPORTED`, rather than relying solely on upstream admission. The new focused contract suite covers this rejection path and confirms the exact two accepted values.

Owner-run command: `python -m pytest src/tests/test_report_type_contract.py -q` — **25 passed in 1.57s**. This is not evidence of production ORM/schema compatibility or REPORT_VERSION transaction atomicity. SQL migration whitelist/trigger declarations are still separately maintained and require explicit parity review and migration-level regression coverage. Task 015 remains **PARTIAL**; no schema, migration, database or production persistence integration was accepted by this follow-up.

## Source and owner-evidence reconciliation — 2026-12-06

This reconciliation supersedes the earlier statements in this report that no canonical ORM writer exists, that the admission plan is execution-disabled, or that the canonical physical schema is absent. Those statements describe an earlier implementation state and are no longer accurate for the current source tree.

Current source evidence:

- `src/ingestion/canonical_writer.py` implements `write_canonical_plan()`. It owns a SQLAlchemy session and `session.begin()` transaction, resolves plan approvals, resolves the approved company/report template version, writes `CanonicalReport`, `CanonicalReportVersion`, `CanonicalFinancialPeriod`, `CanonicalFinancialFact`, `CanonicalFactProvenance`, and completion audit state. Failure handling records a failed ingestion after the write transaction rolls back.
- `src/ingestion/canonical_admission.py` returns a `CanonicalPersistencePlan`; the current dataclass defaults `execution_allowed=True`, `physical_persistence_compatible=True`, and `transaction_owner="WRITER"`. The previous report's execution-disabled/non-compatible description is stale. These flags are declarations in the plan contract, not independent proof of production database compatibility.
- `src/models/canonical.py` declares the canonical Jalali-period, integer-fact, value-state, dimension, report-version, approval, and provenance tables. `src/migrations/runner.py` includes the additive canonical schema path and later template-catalog migrations. This does not imply that a migration was executed against the owner's operational database during this reconciliation.
- `src/tests/test_canonical_writer.py::test_synthetic_xlsx_runs_reader_match_admission_writer_and_readback` exercises a synthetic XLSX through the reader, template catalog/lifecycle, candidate/admission, `ingest_excel_source()`, actual canonical writer, and canonical readback using an isolated temporary SQLite database. Other tests in the module cover approval resolution, replay/conflict, PIT selection, and whole-report-version rollback.
- Owner-run evidence for this module is recorded in Master Packet §9.79: **23 passed in 628.73s**. The broader Task 018 batch in §9.78 returned **135 passed**.

Revised boundary:

- Canonical ORM persistence and report-version transaction behavior are implemented and have focused owner-run evidence against temporary SQLite fixtures; they must not be described as nonexistent.
- This evidence is not acceptance against the owner's operational database, is not a production migration authorization, and does not establish production concurrency or cross-database behavior.
- Synthetic catalog/approval rows prove the resolver and writer path against a test database. They do not prove that approved production BANK templates, semantic mappings, and approval records exist or are correct.
- The canonical Jalali/integer store remains distinct from the legacy `FinancialPeriod` / `NormalizedFinancialFact` read model. No general bridge or downstream semantic equivalence is established by the writer tests.

**Task 015 / DB-ING-002 remains PARTIAL**, but its remaining blockers must now be stated accurately: owner acceptance against the intended operational schema/environment; approved production template and semantic/temporal mapping records; and separately evidenced compatibility or integration for downstream consumers of the legacy read model. No operational database, migration, workbook, or production approval catalog was accessed or changed in this reconciliation. No tests were run by ChatGPT.

## Canonical-to-Forecast consumer boundary — 2026-12-06

Current code evidence distinguishes persistence from consumption:

- The Writer persists canonical integer facts with source unit/currency/scale, value state/origin, Jalali period components, canonical report-version identity, and publication time.
- The Forecast query module still selects legacy normalized `value_irr` values joined to Gregorian `FinancialPeriod` and legacy `ReportVersion`; it does not read canonical tables.
- No direct canonical-to-legacy bridge or approved canonical Forecast read adapter is established by the reviewed source.

This is not evidence that canonical persistence is broken. It is a distinct downstream integration requirement. A bridge must not infer conversion of source-unit integers to IRR, Jalali-to-Gregorian dates, YTD/standalone semantics, dimensions/scenarios, or Forecast provenance keys. Those require an explicit domain contract and approved mappings. Task 015 remains **PARTIAL** for operational schema/environment and production mapping acceptance; downstream consumer integration is tracked separately under Task 019. No code, database, migration, or workbook was changed or inspected operationally.

## Final closure reconciliation — 2026-12-07

**Task 015 / DB-ING-002: DONE (canonical persistence implementation boundary).** This addendum supersedes the historical PARTIAL statements above that predate the canonical Writer and physical canonical models. Current code includes the canonical ORM models, additive migration definitions, executable admission plan, transactional Writer, exact-scope approval resolution, whole-report-version rollback, failure audit, replay/conflict checks, and synthetic XLSX-to-persistence/readback coverage. Owner-run Writer regression evidence is 23 passed (§9.79); the broader owner-run regression is recorded in Master Packet §9.90.

The closure is limited to implementation and isolated-schema/code acceptance. It does **not** claim that an operational migration was executed or that the owner's live database was accepted. Those are tracked by Tasks 012/013. Production Template and semantic/temporal mapping approval remain in Tasks 007/016/033; Canonical Forecast consumption remains in Task 019. No live database or migration was accessed or executed for this closure.



## Canonical ReportVersion lifecycle hardening — 2026-12-24

The bounded canonical version-lifecycle stabilization is implemented in the current source:

- Writer and PIT now require exactly one root in each non-empty report supersession chain. Multiple roots/disconnected lineage fail with `CANONICAL_SUPERSESSION_LINEAGE_DISCONNECTED`; fork and cycle checks remain active, and PIT validates the full persisted chain beyond the cutoff.
- Correction snapshot identity resolution uses outer joins for period and dimension-set references. Missing/unresolved period or dimension-set identity and cross-company period references are rejected; no predecessor fact can silently vanish from the snapshot completeness check.
- PIT's complete-snapshot validation also uses outer-joined period/provenance evidence and rejects missing or inconsistent scope/provenance rather than falling back to older facts.
- Changed code: `src/ingestion/canonical_writer.py`, `src/forecast/canonical_queries.py`. Regression tests: `src/tests/test_canonical_writer.py`, `src/tests/test_canonical_queries.py`.
- Agent-reported final focused run: **70 passed in 19.60s**. This supersedes the earlier 66-pass result recorded at the beginning of `reply.md`. The assistant did not execute the tests independently.
- No schema, migration, operational DB or data changes. Task 036 remains PARTIAL; W8 remains OPEN / NOT BASELINED pending its separate owner/production and migration acceptance gates.
