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
