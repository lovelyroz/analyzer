# W3 — Report/Period/PIT/atomicity

**State:** OPEN — OWNER BLOCKED under the current Wave Execution Plan status rule; member Tasks remain PARTIAL (2026-12-23)
**Member Tasks:** 002, 004, 008, 010  
**Purpose:** Align Report, ReportVersion, FinancialPeriod, Fact-level period, PIT and atomicity contracts with current consumers.

## Progress dashboard

| Measure | Current |
|---|---:|
| Wave acceptance progress | **NOT BASELINED** |
| Discovery checklist | 6 / 6 |
| Delivery checklist | 5 / 5 |
| Reconcile checklist | 6 / 6 |
| Task AC inventory | No separate formal Outcome/numbered AC register located for Tasks 002/004; Task 008 has six linked contract closure items plus one acceptance paragraph in DB-DES-003 §12; Task 010 has 10 linked contract acceptance criteria in DB-DES-005 §11. These linked requirements are traceable but are not silently promoted to Master Packet Task ACs. |

**Calculation rule:** Do not publish a numeric Wave percentage until every member Task's authoritative AC inventory has been checked against the Master Packet and all Task percentages have a complete denominator. Once baselined, Wave % = pooled MET ACs ÷ pooled in-scope ACs × 100. The three stage checklists are reported separately.

## Task progress and checklist

| Task | Formal status at baseline | Task % | AC denominator | Current residual / control note |
|---|---|---:|---:|---|
| 002 | PARTIAL | NOT BASELINED | Master Packet §1.1 narrative; no numbered Task AC set | Current source implements stable legacy CODAL tracking/replay checks, fail-closed late-arrival handling, per-fact period validation and version history. The owner-provided local inventory is recorded in Master Packet §9.235 and shows an empty canonical calendar; approved real multi-period source evidence remains open. |
| 004 | PARTIAL | NOT BASELINED | Master Packet §1.1 narrative; no numbered Task AC set | Current legacy and canonical PIT readers select coherent versions and fail closed on relevant ambiguity. Owner inventory now closes the installed-schema/read-only inventory for the configured local target; sanitized real Report/ReportVersion identity, publication, correction/replay and supersession evidence remains open. |
| 008 | PARTIAL | NOT BASELINED | Master Packet §1.1 narrative; DB-DES-003 §12 is linked, not formally promoted | Explicit per-fact Jalali periods and temporal bases exist in current application paths. Master Packet §9.235 records the installed local target and empty canonical calendar state; approved multi-period source evidence and direct-SQL physical enforcement remain unresolved. |
| 010 | PARTIAL | NOT BASELINED | Master Packet §1.1 narrative; DB-DES-005 §11 is linked, not formally promoted | Current Market/FX and canonical Excel atomic paths remain in scope; legacy CODAL replay/period corrections are implemented. Manual ShareHistory option A is settled; no active CorporateAction writer/caller was found. Broader Task acceptance remains open. |

## DISCOVERY checklist — read-only
- [x] Verify Task IDs, titles and formal PARTIAL statuses against the current Master Packet and Task Checklist Register.
- [x] Reconcile available task scopes: DB-AUD-002 and DB-AUD-004 narrative audit entries; DB-DES-003 logical period contract; DB-DES-005 §11 ten contract requirements. No Master Packet numbered AC denominator was invented.
- [x] Verify dependencies and shared source areas: 002/008 share period identity; 004 depends on both report and period semantics; 010 shares ReportVersion/ingestion writer boundaries. Read-only review can be batched; no shared mutable-resource conflict blocks Discovery.
- [x] Map current source, historical reports, owner-run test evidence and owner-only inputs; distinguish canonical Excel path from legacy CODAL/Normalized path.
- [x] Classify current implementation gaps versus historical report statements superseded by current source.
- [x] Freeze the read-only Wave Contract and consolidate the Owner Request Package.

## DELIVERY checklist
- [x] Execute the frozen source crosswalk as one coordinated batch across Tasks 002, 004, 008 and 010.
- [x] Verify each current finding against models, services, queries, adapters, tests and lineage definitions.
- [x] Update the four supporting audit/design/test reports with dated current-source amendments; preserve formal PARTIAL statuses.
- [x] Review the documentation diff and keep legacy schema, migrations, data and owner-only DB evidence out of scope.
- [x] Prepare one consolidated owner-run command; do not run owner-reserved tests.

## RECONCILE checklist
- [x] Update each Task's checklist state and current evidence in گزارش موج مربوط در `reports/waves/`.
- [x] Leave Task percentages unchanged because formal numbered denominators are not established for all members.
- [x] Reconcile Wave % as NOT BASELINED; no numeric percentage is valid until authoritative Task AC denominators are established.
- [x] Record owner-run output and verification date when supplied; see “Owner-run verification reconciliation — 2026-12-14” below.
- [x] Record residual blockers, settled owner decisions and legacy/current path boundaries.
- [x] Preserve all formal PARTIAL statuses; no Master Packet status change is justified, and append one coordinated Work Log entry.

## Blockers and Owner Request Package

| ID | Required owner input / decision | Blocks | State |
|---|---|---|---|
| 002 / 008 | Installed inventory already recorded for the configured local SQLite target in Master Packet §9.235: migration v13 (historical-v9 lineage), `query_only=1`, integrity `ok`, and no FK violations; its canonical calendar table is empty. Provide an already-approved multi-period workbook/revision by pseudonymous issuer, source/revision IDs, SHA-256, and redacted header/period-group evidence; no fact values. A new inventory is needed only if another configured application environment or a changed target must be evidenced. | Confirms the inspected target's schema/lineage and its empty calendar state; approved temporal groups mapped to a real source revision remain unverified. | Installed inventory: owner evidence in Master Packet §9.235; no calendar rows or approved multi-period source evidence is recorded. |
| 004 | Provide a sanitized table of real, owner-approved Report/ReportVersion identities: pseudonymous report key, stable source ID/fingerprint, publication datetime, audit/restatement state, version/supersedes/current flags, and correction/replay relationship. Omit titles, financial values and raw payloads. | Real identity, replay, late-arrival and audit/restatement behavior across the installed legacy/canonical paths. Threshold: every row has stable identity and publication evidence; unresolved metadata and conflicts remain explicitly unresolved. | Installed-schema inventory CLOSED for the configured local target by owner evidence in Master Packet §9.368; real accepted Report/ReportVersion evidence remains PENDING. |
| 010 | Owner selected option A: manual audited action outside feed/IngestionRun. Required operator-supplied identifier and reason, UTC timestamp, UI-owned transaction and DB insert guard are implemented via clean migration 22 / historical-v9 migration 23. Identifier is not authenticated. No active CorporateAction writer/caller was found. | Latest owner-reported focused results: ShareHistory 28 passed in 3.60s, CODAL 18 passed in 4.19s, and Market/FX 20 passed in 10.17s (2026-12-23); the earlier 32-test migration/service/UI result from 2026-12-18 remains historical. No tested SHA was supplied for the latest results. | Technical focused coverage is reported, but formal Task acceptance and current full-W3 attribution remain open; Task 010 remains PARTIAL. |
| 002 / 004 / 010 | No migration, legacy Report period nullability change, CODAL writer rewrite or operational DB access is authorized by this audit Wave. | Any schema/data implementation beyond audit. | Explicit scope boundary |

## Owner verification scope — executed as three partitions

The owner ran the exact three non-overlapping partitions below from the repository root in PowerShell. This section supersedes the previously prepared single-command invocation as the recorded execution form; the 18-module coverage set is unchanged.

```powershell
.\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_wave_w3_1 src\tests\test_period_assignment.py src\tests\test_canonical_writer.py src\tests\test_canonical_queries.py src\tests\test_excel_canonical_input.py src\tests\test_excel_adapter.py src\tests\test_canonical_ingestion_admission.py
```

Owner-reported result: **104 passed in 1257.15s; 0 failed**.

```powershell
.\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_wave_w3_2 src\tests\test_codal_extraction.py src\tests\test_stage6_p25_selection.py src\tests\test_stage6_p25_adversarial.py src\tests\test_stage6_evaluation_foundation.py src\tests\test_market_fx_atomic_ingestion.py src\tests\test_ingestion_fx.py
```

Owner-reported result: **93 passed in 409.71s; 0 failed**.

```powershell
.\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_wave_w3_3 src\tests\test_ingestion_ohlc.py src\tests\test_share_history_ui.py src\tests\test_canonical_share_history.py src\tests\test_canonical_stage5_adapter.py src\tests\test_stage5_forecast.py src\tests\test_report_type_contract.py
```

Owner-reported result: **385 passed in 6.55s; 0 failed**.

Partition reconciliation: **6 + 6 + 6 = 18 distinct modules; 104 + 93 + 385 = 582 passed; 0 failed.** Each command has its own `--basetemp`. The exact local revision/SHA tested was not supplied.

Together, the partitions cover explicit period assignment, canonical writer/readback, canonical and legacy PIT/forecast consumers, CODAL replay, Market/FX whole-batch atomicity, and Share-history behavior. They do not replace owner-supplied installed-schema, fiscal-calendar or real report/version evidence. The agent did not run these commands.
## Prior delivery evidence and artifacts (2026-12-13)
- **Evidence:** DB-AUD-002 temporal workbook audit; DB-DES-003 period contract; DB-DES-005 atomicity contract; DB-AUD-003/004 owner decisions and PIT audit; DB_TEST-002 owner-run test history; current period models, assignment adapter, canonical/legacy queries, CODAL/Market/FX/Excel services and focused tests.
- **Artifacts changed during that prior delivery:** W3 report; DB_DES_003_REPORT_PERIOD_CONTRACT.md; DB_DES_005_INGESTION_ATOMICITY_CONTRACT.md; WAVE_W2_REPORT.md — absorbed Entity/Report/PIT audit; DB_TEST_002_INGESTION_PIT_TESTS.md; گزارش موج مربوط در `reports/waves/`; Work Log. These are historical delivery records, not files changed in the 2026-12-14 reconciliation.
- **Verification boundary at that time:** Static source/document review only. No tests, migrations, SQLite/PRAGMA or operational database actions were run during the 2026-12-13 delivery review. Owner test evidence received later is recorded below.

## Reconciliation history
| Date | Change | Evidence | Wave % after update |
|---|---|---|---|
| 2026-12-13 | Initial report skeleton created; progress intentionally left NOT BASELINED. | Current Master Packet inventory; Wave plan remains provisional pending W0. | NOT BASELINED |
| 2026-12-13 | Completed coordinated W3 source crosswalk and current-source amendments: per-Fact Jalali period path, canonical-vs-legacy PIT selection, and Market/FX/Excel-vs-CODAL atomicity boundaries. Formal Task statuses remain PARTIAL. | DB-DES-003/005, DB-AUD-003/004, DB_TEST-002 addenda; current model/service/query/test source. | NOT BASELINED — no complete formal numbered AC denominator for all members |

## Governing prompt protocol registration — 2026-12-14

The permanent project Wave protocol is registered in `database/بخش کنترل اجرای Wave در همین Wave Plan` and linked from the Master Packet and Wave Plan. At the time of this protocol-registration note, W2 verification was in progress and W3 owner verification was pending; the W3 test evidence and current disposition are superseded by the reconciliation in this report dated 2026-12-14. No W2 work is changed here.

## Owner-run verification reconciliation — 2026-12-14

### Owner evidence and module reconciliation

The owner supplied the three PowerShell command transcripts in `reply.md`. Results are recorded verbatim by command, module list, duration, and pass count in the “Owner verification scope” section above: partition 1 **104 passed in 1257.15s**, partition 2 **93 passed in 409.71s**, partition 3 **385 passed in 6.55s**. Their sum is **582 passed, 0 failed**. The local Git revision/SHA tested is not present in `reply.md`; no revision attribution is inferred. These are successful owner-run regression results for the listed temporary test fixtures. They do not establish installed-schema state, real issuer/workbook acceptance, production caller reachability, operational PIT correctness, or real concurrency behavior.

The 18 modules occur exactly once across the three commands (six each): `test_period_assignment.py`, `test_canonical_writer.py`, `test_canonical_queries.py`, `test_excel_canonical_input.py`, `test_excel_adapter.py`, `test_canonical_ingestion_admission.py`; `test_codal_extraction.py`, `test_stage6_p25_selection.py`, `test_stage6_p25_adversarial.py`, `test_stage6_evaluation_foundation.py`, `test_market_fx_atomic_ingestion.py`, `test_ingestion_fx.py`; `test_ingestion_ohlc.py`, `test_share_history_ui.py`, `test_canonical_share_history.py`, `test_canonical_stage5_adapter.py`, `test_stage5_forecast.py`, `test_report_type_contract.py`. No omissions or duplicate module names were found against the contracted list. Each invocation has a distinct `--basetemp`.

### Parallel-isolation assessment

Static inspection of the listed tests found disposable SQLite engines (in-memory or under pytest `tmp_path`) and per-test temporary input files in the inspected DB/CSV/XLSX fixtures. No shared operational database, fixed port, or network service was identified in this source scan. This supports isolation of the principal database/file fixtures, but it is not proof of full process isolation: the invocations share one checkout and default pytest cache location (`.pytest_cache`), and Python may write shared bytecode caches. The transcripts also provide per-command durations but no start/end timestamps proving that the three processes overlapped. Therefore the **582/0 execution result is accepted as reported**, while **parallel isolation and actual simultaneous execution remain unverified**; the result is not retroactively invalidated.

### Outcome / acceptance-criteria authority and baseline

Master Packet §1.1 contains the original Task IDs, titles, PARTIAL statuses and narrative scope/outcome statements for 002, 004, 008 and 010. Those original statements remain authoritative and unchanged; none has a separately labeled Outcome field or a numbered Task-level AC set. Per the governing protocol, narrative scope and checklist activities are not silently converted into formal ACs.

| Task | Existing authoritative material and traceable inventory | Baseline disposition |
|---|---|---|
| 002 / DB-AUD-002 | Original scope/outcome statement in Master Packet §1.1; `DB-AUD-002_REAL_EXCEL_TEMPORAL_AUDIT.md`; DB-DES-003 §12 items 1–4; current-source crosswalk in DB-DES-003 §14. The linked sources identify a legacy single-Gregorian-period path, a canonical per-Fact Jalali path, direct-SQL limits, fiscal-calendar and consumer evidence needs. | Original narrative remains authoritative, but no formal Task AC denominator exists. The crosswalk below maps known source requirements; a separately labeled AC clarification remains unapproved. NOT BASELINED. |
| 004 / DB-AUD-004 | Original scope/outcome statement in Master Packet §1.1; `WAVE_W2_REPORT.md — absorbed Entity/Report/PIT audit` §§49–70, 110–134, 153–171; `12_Database_Architecture_V1.1.md` Report / ReportVersion / PIT section; DB-DES-003 §§7–8; settled owner decisions in the audit §§73–107. | Original narrative remains authoritative, but no formal Task AC denominator exists. The owner decisions are settled and are not re-asked; an acceptance set for the audit remains absent. NOT BASELINED. |
| 008 / DB-DES-003 | Master Packet §1.1 narrative; `12_Database_Architecture_V1.1.md` FinancialPeriod and DB-DES-003 consolidated interpretation sections; DB-DES-003 §12 (six numbered closure requirements and its acceptance paragraph), §14. | Six existing linked contract closure requirements are individually mapped below. They are not promoted to formal Master Packet Task ACs; formal Task denominator remains NOT BASELINED. |
| 010 / DB-DES-005 | Master Packet §1.1 narrative; Architecture's “Ingestion transaction and atomicity — DB-DES-005” section; DB-DES-005 §11 (10 explicit contract acceptance requirements), §§12–14; current-source crosswalk in §14. | Ten linked contract criteria are individually mapped below. They are not promoted to formal Master Packet Task ACs; formal Task denominator remains NOT BASELINED. |

**Minimum owner action to resolve the formal baseline gap:** the existing narrative scope/outcome statements for all four Tasks remain in force. For Tasks 002 and 004, provide an existing authoritative AC source if one exists outside the current Master Packet, or approve a separately identified AC clarification derived from the cited audit scope. For 008/010, confirm whether the existing linked contract closure requirements are to serve as the Task-level acceptance baseline; until that authority is explicit, they remain linked requirements, not formal Task ACs. No percentage or denominator is inferred for W3.

### Traceability matrix — Tasks 002 and 004

Rows marked **proposal** are design clarifications awaiting approval, not approved ACs.

| Task / source requirement | Authoritative source | Current source / caller crosswalk | Required outcome or current gap | Test evidence | Owner evidence | Closure rule |
|---|---|---|---|---|---|---|
| 002 — period audit scope; **proposal, not AC** | Master Packet §1.1 Task 002; DB-AUD-002; DB-DES-003 §§12.1, 14 | Legacy: `src/models/period.py`, `src/models/report.py`, `src/models/normalized.py`, `src/ingestion/service.py::ingest_codal_report`, `src/forecast/queries.py`, plus legacy `src/core/point_in_time.py`; canonical: `src/models/canonical.py`, `src/ingestion/excel/period_assignment.py`, `src/ingestion/canonical_writer.py`, `src/forecast/canonical_queries.py`, `src/forecast/canonical_adapter.py`, `src/kpi/canonical_adapter.py`; downstream KPI/Forecast/Valuation/Decision services use period identifiers. Test modules include period assignment, canonical writer/query, Excel admission/adapter, CODAL, and Stage 5. | Legacy Report still requires one Gregorian `financial_period_id`, propagated to all RawFinancialFacts. Canonical Excel assigns explicit, evidence-backed Jalali periods per canonical Fact. Full dynamic/external caller reachability is not proven. | Owner 582/0 run includes all above named W3 suites where listed; fixture result only, no installed or real-source proof. | Read-only installed inventory and approved multi-period source/revision evidence requested below. | Reconcile every identified period consumer and approved source group; demonstrate actual fiscal-calendar/schema state and resolve legacy primary-period role before any implementation/migration decision. |
| 002 — DB-DES-003 closure requirement 1: reconcile DB-AUD-002 findings with current consumers | DB-DES-003 §12.1 | Same legacy/canonical split above; current contract crosswalk §14. | Some current-source consumers are documented; exhaustive callers, DTOs/adapters and dynamic entrypoints remain open. | 18-module run covers contracted test modules, not complete caller inventory. | Installed-environment and source-specific evidence pending. | Inventory/report must cover all found readers/writers and explicitly bound unlocated dynamic/external callers. |
| 002 — DB-DES-003 closure requirement 3: define company fiscal-calendar operation and change handling | DB-DES-003 §12.3; `CanonicalCompanyFiscalCalendar` in `src/models/canonical.py`; `src/forecast/canonical_adapter.py` fiscal-calendar loader; company fiscal-calendar service/UI | Writer validation is application-level; Master Packet §9.235 records that the inspected installed target has no canonical calendar rows. | Calendar boundary/validity over time and actual approved-company rows are not evidenced; fiscal-calendar change policy is out of W3 scope per DB-WL-246. | Synthetic calendar fixtures plus owner read-only inventory for the local target. | Approved period/source mapping must use an existing valid calendar or remain unresolved; no calendar change is inferred or requested here. |
| 002 — DB-DES-003 closure requirement 4: resolve incomplete/ambiguous source periods or reject | DB-DES-003 §12.4; DB-AUD-002 conclusions | `period_assignment.py` requires explicit groups and exact coordinate coverage; does not infer by title/column position. | Real ambiguous cases from approved workbook revisions need expected dispositions; historical workbook audit alone is not an approved mapping. | Assignment tests in partition 1. | Redacted approved headers/group mapping and revision hash. | Each required assignment is evidence-backed or the source is explicitly rejected/quarantined; no guessed period. |
| 004 — PIT/report audit scope; **proposal, not AC** | Master Packet §1.1 Task 004; DB-AUD-003/004 report §§49–70, 110–134, 153–171 | Models: `src/models/report.py`, `src/models/canonical.py`; writers: `src/ingestion/service.py::ingest_codal_report`, `src/ingestion/canonical_writer.py::ingest_excel_source`; readers: `src/core/point_in_time.py::select_report_version`, `src/forecast/queries.py::_period_rows` / `_latest_per_metric` / `load_share_history`, `src/forecast/canonical_queries.py::load_canonical_financial_facts`, canonical KPI/Forecast adapters. | Legacy `ReportVersion` has no persisted `is_audited`; the selector fails closed when multiple versions cannot be ranked and on publication ties rather than substituting arrival order/version number. CODAL now requires `codal_tracking_id`, compares same-publication replay metadata and persisted fact signatures, rejects unresolved late arrivals, and rejects later-publication changes to unversioned report metadata. Canonical selectors fail closed on relevant ambiguity, but non-null audit/restatement booleans cannot persist UNKNOWN. CorporateAction with unknown announcement date is excluded at a historical cutoff; ShareCountHistory still lacks publication/availability evidence. Real identity and publication chronology remain unverified. | The 314-pass Stage5 owner result covers the updated focused forecasting/PIT module; CODAL/canonical/selection results are reported separately below or in historical owner evidence. Fixture runs do not establish real row distribution or production reachability. | Sanitized report/version identity inventory requested below. Settled owner policy decisions remain authoritative. | Demonstrate every active reader/writer against settled identity, cutoff, rank, tie, UNKNOWN, coherence and replay rules; no inference from synthetic fixtures. |
| 004 — audit completion gate: repository-wide callers, installed report/version data and PIT selector evidence | DB-AUD-003/004 report §85; current follow-up §153–171 | Current source paths enumerated above; no claim that unlocated callers do not exist. | Full caller reachability and real version rows are unverified. The legacy share-history reader and builder now exclude CorporateAction rows with unknown announcement dates at a historical cutoff; ShareCountHistory still lacks publication/availability metadata, so its PIT cannot be established from effective date alone. | Test suite does not prove external invocation or production data behavior. | Sanitized identity inventory and environment/schema readout. | All discovered callers and real rows satisfy or fail closed under approved policies; unresolved callers/data remain explicit blockers. |

### Traceability matrix — Task 008 linked contract closure requirements

| Task / requirement (existing DB-DES-003 §12 item) | Current source / gap | Existing test evidence | Owner evidence | Closure rule |
|---|---|---|---|---|
| 008.1 — DB-DES-003 §12: “DB-AUD-002 در Master Packet هنوز PARTIAL است؛ یافته‌های گزارش ممیزی باید در صورت نیاز با داده‌ها و مصرف‌کنندگان فعلی کد تطبیق داده شوند.” | See Task 002 crosswalk above; legacy and canonical paths differ. | Owner's partition suite; regression only. | Approved representative source/revision and caller/environment evidence. | Reconcile all source findings against current implementation and actual owner evidence; retain unresolved cases. |
| 008.2 — DB-DES-003 §12: “ساختار فیزیکی `FinancialPeriod` و قیدهای unique/check باید در مرحلهٔ Physical Schema بر اساس این قرارداد طراحی شوند؛ این سند نام قطعی جدول/ستون یا migration را تصویب نمی‌کند.” | `src/models/canonical.py` CHECKs bound month/day components but do not establish month-specific Jalali day or leap-year direct-SQL enforcement; no migration is authorized here. | Canonical writer and period tests exercise application paths/fixtures, not installed direct-SQL acceptance. | Installed schema DDL/count evidence; any physical change remains separate approved scope. | Physical constraints meet the logical identity/date rules and direct-SQL tests; no migration runs in this task. |
| 008.3 — DB-DES-003 §12: “مدل عملیاتی نگهداری تقویم مالی شرکت‌ها و تغییر احتمالی آن در طول زمان باید پیش از پیاده‌سازی مشخص شود.” | Model/service establishes an approved start month but no installed-company row/history proof here. | Synthetic fiscal-calendar tests only. | Redacted installed calendar rows and approved source references. | Defined and evidenced lifecycle for current and changed calendars; unknown calendar fails closed. |
| 008.4 — DB-DES-003 §12: “تشخیص دوره برای جدول‌هایی که فقط «ابتدای دوره/انتهای دوره» یا تاریخ ناقص دارند، باید با استاندارد منبع/پرسش از مالک حل شود؛ در غیر این صورت گزارش رد می‌شود.” | Explicit group assignment rejects missing/overlapping/out-of-scope coordinate coverage; the real audit documents ambiguous source cases. | `test_period_assignment.py`, Excel admission/adapter and canonical writer suites. | Approved, redacted workbook header/period group examples with revision identity. | Every required source period is evidenced, or source/report is rejected; no heuristic fill. |
| 008.5 — DB-DES-003 §12: “رفتار نسخه‌های دارای audit/restatement status نامعلوم در حضور نسخه‌های رتبه‌بندی‌شده باید در selector اجرایی با حالت unresolved و دلیل قابل ممیزی پیاده شود.” | Canonical schema uses non-null booleans; legacy `ReportVersion` lacks persisted audit status and its selector fails closed when multiple candidates cannot be ranked. | Canonical query adversarial and Stage 6 tests offer bounded synthetic evidence. | Real sanitized version metadata, with UNKNOWN retained where present. | Any rank-affecting UNKNOWN produces unresolved selection; all consumers are coherent per Report. |
| 008.6 — DB-DES-003 §12: “تست‌های سازگاری YTD-differencing، comparative facts، PIT و Instant/Duration در DB-TEST-002/مرحلهٔ پیاده‌سازی طراحی و اجرا شوند.” | Runtime and canonical adapters exist; legacy period path and physical enforcement gaps persist. | Owner 582/0 suite contains period, PIT and forecast modules, not complete real-source acceptance. | Representative approved workbook/revision and read-only installed-schema/calendar evidence. | Required temporal cases pass on supported paths and real-source expectations are approved; no TTM/derived quarter persistence. |
| 008.7 — DB-DES-003 §12 acceptance paragraph: “همهٔ قواعد منطقی این سند در Architecture منعکس شده باشند؛ تعارض چهارسطحی نسخه‌گزینی رفع شده باشد؛ گزارش‌های چندجدولی/چنددوره‌ای و تفاوت Stock/Flow قابل مدل‌سازی باشند؛ و هیچ مورد مبهمی با حدس حل نشود.” | Architecture includes the logical contract; unresolved physical, selector, legacy and calendar gaps remain as listed above. | Owner 582/0 test run is fixture regression evidence only. | Owner source, environment and calendar evidence listed in the package. | Confirm each clause against Architecture, selector behavior, supported report shape, stock/flow representation and evidence-led ambiguity handling. |

### Traceability matrix — Task 010 linked contract acceptance criteria

| DB-DES-005 §11 criterion | Current-source/caller evidence | Test evidence from owner run | Owner evidence / closure rule |
|---|---|---|---|
| 1. “مرز Ingestion Unit برای هر خانواده و adapter روشن باشد.” | Market CSV, FX/XLSX, canonical Excel report, legacy CODAL report and manual ShareHistory are different units; CorporateAction writer not established. | `test_market_fx_atomic_ingestion.py`, FX/OHLC, CODAL and canonical writer modules. | ShareHistory option A is settled. No in-repository CorporateAction path was found; any external/deployed path remains unverified. |
| 2. “چرخهٔ STARTED/COMPLETED/FAILED و دوام audit شکست تعریف شده باشد.” | `src/ingestion/common/atomic.py` provides durable helper for Market/FX; canonical Excel records durable STARTED; legacy CODAL rolls back STARTED and creates a separate FAILED row. | Relevant CODAL, Market/FX, canonical writer run; synthetic fixtures only. | Every active feed proves durable lifecycle/failure audit and same-run transition or approved alternative. |
| 3. “کل واحد پس از validation موفق در یک transaction commit شود.” | Market/FX and canonical writer commit whole batch/report; CODAL transaction/session boundary remains caller-sensitive. | Market/FX atomicity and canonical writer integration modules. | Transaction owner/boundary identified for every actual caller and real path. |
| 4. “هر hard error کل واحد را rollback کند؛ هیچ partial canonical write باقی نماند.” | Whole-batch behavior is covered for current Market/FX/canonical paths; legacy CODAL/control boundaries need full reconciliation. | Market/FX and canonical writer failure tests in run. | Per-feed failure injection confirms no partial committed business rows and correct durable audit. |
| 5. “replay یکسان idempotent و تعارض بدون revision مصوب رد شود.” | Market/FX and canonical source/revision paths have current duplicate/conflict guards; legacy CODAL requires tracking identity and compares same-publication report metadata plus persisted fact signatures, but does not establish artifact fingerprint or publisher revision identity. | Replay/conflict tests present in Market/FX, canonical writer and CODAL modules. | Real stable source/revision identity and artifact-level provenance remain unverified; replay/correction distinction must be reconciled against owner-approved real identities. |
| 6. “رقابت هم‌زمان با constraints پایگاه داده ایمن شود.” | Market/FX tests include two independent sessions; full per-feed constraints and installed schema not verified. | Owner run includes Market/FX concurrency-oriented module. | Installed unique constraints and deterministic concurrent replay/conflict evidence for each active feed. |
| 7. “adapter و repository مالک commit نباشند؛ service boundary مالک transaction باشد.” | Current Market/FX and canonical service boundaries have explicit transaction helpers; manual ShareHistory uses caller-owned transaction; CODAL caller/session ownership needs full map. | Source/integration tests in run cannot establish every external caller. | Complete caller/session map and service-level transaction acceptance for each feed. |
| 8. “Run audit حداقلی و بدون raw payload یا جایگزینی provenance باشد.” | IngestionRun plus canonical audit exists; some duplicate/invalid counts are in error_log/result rather than dedicated fields; CODAL lifecycle differs. | Current service suites exercise bounded audit behavior. | Audit fields/count semantics reconciled and verified without raw financial payload; actual source provenance preserved. |
| 9. “counts، retry و رفتار failure در نتیجه و audit معنای یکسان داشته باشند.” | Result objects and audit counts exist; structured count consistency across all feed families is open. | Tests cover selected Market/FX/CODAL/canonical results only. | Failure/retry/replay outputs reconcile exact counts and statuses for each active feed. |
| 10. “قواعد با CODAL/Market/FX تطبیق داده شوند و برای Share/CorporateAction پیش از writer جدید الزام‌آور باشند.” | Current Market/FX and Excel canonical improved; legacy CODAL remains a compatibility boundary; manual ShareHistory has no IngestionRun; no in-repository CorporateAction batch writer was established. | Historical 18-module run and later focused results are fixture evidence. | ShareHistory option A is settled. Any external/deployed CorporateAction path remains unverified; all active writers must meet the contract before Task closure. |

### Current-source/caller crosswalk completion and limits

- **Period models and writes:** legacy `src/models/period.py`, `report.py`, `normalized.py`; canonical period/fact/version types in `src/models/canonical.py`; legacy writer `src/ingestion/service.py::ingest_codal_report`; explicit Excel assignment in `src/ingestion/excel/period_assignment.py`; canonical persistence in `src/ingestion/canonical_writer.py`.
- **Period/PIT reads and downstream:** legacy `src/core/point_in_time.py`, `src/forecast/queries.py`, `src/forecast/service.py`; canonical `src/forecast/canonical_queries.py`, `src/forecast/canonical_adapter.py`, `src/kpi/canonical_adapter.py`; period IDs pass through Stage 5/6, KPI, Valuation and Decision service/schema boundaries. Legacy consumers remain separate from opt-in canonical adapters.
- **Fiscal calendar:** `CanonicalCompanyFiscalCalendar` in `src/models/canonical.py`; write/validation in `src/companies/fiscal_calendar_service.py`, `src/companies/service.py`, and `src/ui/company_fiscal_calendar.py`; writer check in `src/ingestion/canonical_writer.py`; approved-calendar load and temporal checks in `src/forecast/canonical_adapter.py` and `src/kpi/canonical_adapter.py`.
- **Version/PIT writes and reads:** legacy `src/models/report.py`, `src/ingestion/service.py`; canonical `src/models/canonical.py`, `src/ingestion/canonical_writer.py`; selectors in `src/core/point_in_time.py`, `src/forecast/queries.py`, `src/forecast/canonical_queries.py`, with downstream canonical KPI/Forecast and legacy Forecast readers.
- **Ingestion lifecycle/writers:** `src/models/audit.py`; `src/ingestion/common/atomic.py`; `src/ingestion/market/ingestion.py`; FX facade/service in `src/ingestion/fx/ingestion.py` and `src/ingestion/service.py`; canonical Excel orchestration/writer in `src/ingestion/canonical_writer.py`; legacy CODAL facade in `src/ingestion/codal/ingestion.py` and persistence in `src/ingestion/service.py`; manual ShareHistory in `src/ingestion/share_history.py` called by `src/ui/share_history.py`. `CorporateAction` is modeled and consumed by `src/forecast/queries.py` / `src/forecast/builder.py`; no batch persistence writer was located. Tests are the exact 18 modules listed above.
- **Inventory limit:** this crosswalk covers the located code and contracted test modules. It does not prove absence of reflection/dynamic imports, deployment wiring outside the repository, or external callers. No production DB was opened and no migration, SQL, ORM transaction, or test command was run by the agent.

### Consolidated Owner Request Package and policy alternatives

**Scope note for Tasks 002/008 — fiscal-calendar changes:** DB-WL-246 records fiscal-calendar change policy as out of W3 scope. This Wave does not request a prospective-only versus effective-dated history decision or change existing calendar semantics. The inspected local target has no canonical calendar rows; real approved multi-period source/revision evidence remains necessary for the in-scope period mapping evidence.

1. **Tasks 002/008 — installed schema and actual source evidence.** The owner-provided read-only inventory for the configured local target is recorded in Master Packet §9.235 and reports migration v13, `query_only=1`, integrity `ok`, zero FK violations, and empty canonical calendar/data tables. No new run is requested for that target. Provide an already-approved multi-period workbook/revision's pseudonymous ID/hash and redacted header-to-period groups; no financial values. If another configured application environment exists or the target has changed, provide its corresponding read-only inventory as a separate evidence item.
2. **Task 004 — installed identity/revision evidence.** Provide the sanitized Report/ReportVersion table described above (stable source/fingerprint, publication timestamp, audit/restatement including UNKNOWN, version/current/supersedes/correction/replay links). Do not provide titles, raw payloads or financial values. Acceptance is complete identity/time metadata for representative original, correction/restatement, late-arrival and replay cases; unknown/conflicting cases must be labeled unresolved.
3. **Task 010 — CorporateAction external/deployed route, if any.** ShareHistory option A is already settled and implemented; no further choice is requested. No in-repository CorporateAction batch writer/caller was found in the reviewed source. If an external/deployed writer exists, provide its caller/service and batch/transaction boundary; otherwise the current source finding remains bounded to this checkout. No raw prices/share amounts are needed.
4. **Formal baseline authority — Tasks 002/004/008/010.** The original narrative scope/outcome statements remain authoritative. For Tasks 002/004, provide any existing authoritative AC source absent from the current Master Packet, or approve a separately labeled AC clarification. For Tasks 008/010, explicitly state whether DB-DES-003 §12 and DB-DES-005 §11 respectively should become their formal Task-level baselines. Until then, their contract matrices are traceable but not promoted ACs.

### Objective W3 exit criteria, status and next-step eligibility

- Delivery source crosswalk and the owner-reported 18-module regression run are recorded; the run is not production, installed-schema, real-workbook, or concurrency evidence.
- The W3 formal AC denominator remains NOT BASELINED because the Master Packet has no numbered Task AC sets for these four entries; Tasks 002/004 lack formal acceptance criteria, and 008/010 contract requirements have not been explicitly made Task-level criteria. Their original narrative scope/outcome statements remain authoritative and unchanged.
- Approved multi-period source, sanitized ReportVersion identity, external/deployed CorporateAction reachability (if any), and formal acceptance authority remain pending. The configured local installed-schema inventory is recorded in Master Packet §9.235 and reports empty canonical calendar/data tables. Task 010's 10 contract criteria are not all met by fixture test runs.
- **HISTORICAL / SUPERSEDED DISPOSITION (2026-12-17):** This reconciliation labeled W3 CLOSED / RECONCILED as a source-audit and delivery workstream. That closure was premature because member Tasks remained PARTIAL; see the Status correction immediately below. It is not current closure authority. No implementation prompt was eligible under that historical disposition.
- Reconcile checklist is **6/6** administrative items; the final pooled acceptance-progress item is complete as NOT BASELINED because formal denominators are not established. No denominator or percentage is invented.

No application code, test file, ORM/model, schema, migration, database or data was modified or accessed in this reconciliation. No pytest or migration command was executed by the agent.

## HISTORICAL / SUPERSEDED — W3 reconciliation incorrectly marked CLOSED (2026-12-17)

Owner-run verification is complete across the three non-overlapping partitions: **104 + 93 + 385 = 582 passed, 0 failed across 18 distinct modules**. No duplicate test run is requested. The exact local revision tested was not supplied, so no SHA attribution is inferred.

All assistant-executable read-only source crosswalk and documentation work for Tasks 002, 004, 008 and 010 is complete. The Wave's remaining reconcile item is resolved administratively as **NOT BASELINED**, not as a fabricated percentage: the Master Packet has no complete numbered Task AC denominator, and linked DB-DES-003 §12 / DB-DES-005 §11 criteria have not been explicitly promoted to formal Task-level baselines.

**Task-level owner decisions/evidence carried forward:**
- Tasks 002/008: approved multi-period workbook/revision with redacted temporal groups. The installed local inventory and empty canonical calendar state are recorded in Master Packet §9.235. Fiscal-calendar change policy is out of W3 scope per DB-WL-246.
- Task 004: sanitized Report/ReportVersion identity, publication, audit/restatement/UNKNOWN, correction, replay and supersession evidence.
- Task 010: option A is settled for manual ShareHistory. Any external/deployed CorporateAction writer/caller remains unverified; no in-repository writer/caller was found.
- Baseline authority: Tasks 002/004 require an authoritative AC source or an explicitly approved clarification; Task 008 and Task 010 require explicit owner confirmation before their linked design contract criteria become formal Task baselines.

The 582-test run is regression evidence only. It does not establish installed-schema state, approved production workbook semantics, real ReportVersion identity, external caller reachability, actual feed concurrency or production PIT behavior. No operational database, migration, SQL, ORM transaction or data was accessed or changed.

**Historical disposition (superseded): W3 was labeled CLOSED / RECONCILED as a source-audit and delivery workstream.** This label was incorrect under the Wave exit rule because Tasks 002, 004, 008 and 010 remained formally **PARTIAL**. The later Status correction governs: W3 remains OPEN until authoritative member Task completion criteria or a formally approved scope disposition are satisfied. Acceptance percentage remains **NOT BASELINED**.


## Status correction — 2026-12-17

A prior administrative reconciliation incorrectly labeled this Wave CLOSED while one or more member Tasks remained PARTIAL. That closure was premature and is superseded. Owner test results and completed Discovery/Delivery/Reconcile checklists are evidence inputs only; they do not satisfy the member Task Outcomes or Acceptance Criteria. **This Wave remains OPEN until every member Task reaches its authoritative completion criteria or a formally approved scope disposition.** The dated historical reconciliation below is retained as history, not current closure authority.


## Owner clarification — manual shares and calendar (2026-12-18)

Owner confirms changed share counts and history are managed manually by the user. A future Excel report may read shares; no deployed external consumer is confirmed. No fiscal-calendar changes are in scope; do not request a calendar-change policy. Source review identifies src/ui/share_history.py → record_share_observation in src/ingestion/share_history.py → CanonicalShareObservation. The service appends observations and explicitly supersedes corrections; UI owns commit. Canonical readers are separate from legacy ShareCountHistory. This is not evidence of actual historical rows, deployed consumers, or a CorporateAction writer. No automatic writer is authorized. Other installed/source evidence and formal acceptance authority remain unresolved; W3 remains OPEN and member tasks PARTIAL.


## Stage 5 manual-share consumer integration (2026-12-18)

Owner confirmed that manually entered share-count history must be consumed by Stage 5. The default Stage 5 path now reads CanonicalShareObservation when a row is visible at the requested data cutoff, uses the forecast period's Gregorian bounds converted to Jalali for canonical weighted-share calculation, and carries canonical share provenance/audit detail into the forecast. PIT visibility is enforced when selecting the source path; corrections recorded after a historical cutoff do not replace the earlier visible observation. If no canonical observation is visible at cutoff, the legacy ShareCountHistory/CorporateAction path remains available for compatibility. If canonical history is visible but cannot cover the target period, the canonical result remains unavailable rather than silently using stale legacy counts. This respects the owner's manual history boundary; no automatic CorporateAction writer or data migration was introduced.

Added focused reader integration tests in src/tests/test_canonical_share_history.py. They have not been executed by the implementer and await owner-run verification. No migration or operational database was accessed. This code change supersedes the earlier report statement that no application code was modified, for this narrowly defined Stage 5 consumer integration only. Task 010 remains PARTIAL pending owner-run test evidence and other formal acceptance/baseline items; W3 remains OPEN.


## Owner-run verification — Stage 5 manual-share consumer (2026-12-18)

Owner reports successful execution of `pytest -q src/tests/test_canonical_share_history.py`: **24 passed in 3.03s**. This verifies the focused canonical share-history test module in the owner's environment. It is not a full W3 suite run and does not by itself satisfy all Task 010 acceptance/baseline items. W3 and Task 010 remain OPEN / PARTIAL pending the remaining formal evidence and acceptance.


## Source audit follow-up — manual share action and CorporateAction boundary (2026-12-18)

The owner has confirmed that share-count changes and history are entered and managed manually, and separately authorized those entries to feed Stage 5. The current source implements that Stage 5 reader connection; the owner reports **24 passed in 3.03s** for `src/tests/test_canonical_share_history.py`. Static inspection confirms the UI is the canonical share-history caller and owns the Session commit. `record_share_observation` generates UTC `recorded_at`, appends a row, and requires explicit supersession for a correction. At the time of the initial source review, the model/UI did not persist an actor identifier or correction reason. The owner subsequently selected option A and the implementation below adds required operator-supplied `recorded_by` and `change_reason` values for new observations. No active CorporateAction writer/caller was found in the reviewed source paths; `CorporateAction` remains a legacy Stage 5 reader input. The operator identifier is not authenticated because the standalone UI has no auth provider. Task 010 remains PARTIAL pending owner verification; W3 remains OPEN.


## Owner decision A — manual audited share action (2026-12-18)

Owner explicitly selected option A: canonical share-history entry is a manual audited action outside the general feed / `IngestionRun` lifecycle. The implementation now adds `recorded_by` (required operator-supplied identifier) and `change_reason` (required for every observation/correction) to `CanonicalShareObservation`; `recorded_at` remains service-generated UTC. Migration 22 adds the fields and a database insert guard for clean-install lineage; migration 23 is the corresponding forward-only step for historical-v9 lineage. The manual UI requires and displays both audit values, and the service validates them before insert. Existing pre-migration rows remain nullable and are labeled `(legacy)` in the UI.

Important limitation: the current standalone Tk UI has no authentication provider. `recorded_by` is therefore an operator-entered identifier, not a verified account identity. This is explicitly not represented as authenticated attribution. The caller/UI continues to own the Session transaction; no `IngestionRun`, automated `CorporateAction` writer, backfill, or dual-write was added. Focused tests for the new migration, validation, and UI persistence have been added but have not yet been run by the owner. Task 010 remains PARTIAL and W3 remains OPEN pending owner verification and remaining acceptance evidence.


## Owner verification — manual share audit implementation (2026-12-18)

- [x] Owner reported the focused command covering `src/tests/test_canonical_share_history.py`, `src/tests/test_share_history_ui.py`, and `src/tests/test_task001_compiled_metadata_parity.py`: **32 passed in 4.17s; 0 failed**.
- [x] Record this as owner-run verification of the manual audit migration lineage, service validation, UI capture/display, and compiled metadata parity assertions included in those modules.
- [ ] Retain Task 010 PARTIAL: this focused result does not establish remaining cross-feed lifecycle/retry acceptance, authenticated operator identity, installed production schema, or operational DB migration.
- [x] No operational database migration or data mutation is inferred from this test result.

The exact local Git revision/SHA tested was not supplied; no revision attribution is inferred.


## Absorbed source reports — temporal and fiscal-period contracts

The following complete audit/design documents are absorbed into W3. Their historical findings remain available for traceability; current owner decisions and later canonical/legacy-path corrections in the Master Packet and W3 report take precedence.


---

### Absorbed: DB_AUD_016_TEMPORAL_CONTRACT_RECONCILIATION.md

> **HISTORICAL / SUPERSEDED — 2026-11-21:** PDF-path observations and plans in this document describe the retired implementation and do not define current support or acceptance. File inputs are Excel/CSV only. See database/reports/DB_CODAL_RETIRE_001_EXCEL_CSV_ONLY_RETIREMENT.md.

# DB-DES-012 — Temporal Contract Reconciliation Audit

**Status:** RECONCILIATION AUDIT COMPLETE — fact-level duration_basis decision accepted and coordinated document amendments applied; source-evidence and implementation gates remain open  
**Date:** 2026-11-18  
**Scope:** Reconcile normative Architecture V1.3, DB-DES-003, DB-DES-009, DB-DES-010 and DB-DES-011 before ORM/migration  
**No implementation:** no ORM, migration, runtime code, database rows, or tests changed.

## 1. Executive result

The four supporting design documents are broadly aligned on the business rules, but they are **not yet fully reconciled with the normative Architecture V1.3**. The central conflict is temporal ownership:

- At audit time, Architecture V1.3 and DB-DES-003 described `is_ytd` as a FinancialPeriod attribute; this conflict has since been corrected by the coordinated amendment recorded below.
- DB-DES-009 already identifies this as unresolved and says YTD may need to move to fact-level interpretation.
- DB-DES-010 requires every duration observation to expose a `duration_basis`.
- DB-DES-011 recommends `duration_basis` on FinancialFact, because a shared FinancialPeriod identifies actual dates/shape and must not carry a value-specific accumulation meaning.

**Decision applied:** YTD/standalone belongs to each applicable FinancialFact as `duration_basis`; FinancialPeriod stores only actual Jalali interval, temporal kind and period classification. Architecture V1.3, DB-DES-003, DB-DES-009, DB-DES-010 and DB-DES-011 were amended in a coordinated documentation sequence. The amendments resolve ownership, but do not make the physical schema implementation-ready: source-evidence and fiscal-calendar gates remain open.

## 2. Normative hierarchy and change control

Architecture V1.3 explicitly states that it is the normative architecture entry point and supporting documents do not override its approved decisions. Therefore:
- DB-DES-011 did not silently supersede Architecture; the coordinated amendment explicitly changed the normative Architecture and all supporting contracts.
- This audit records a proposed architectural amendment; it does not itself amend the normative contract.
- DB-DES-003 remains PARTIAL and is a supporting logical contract.
- DB-DES-009 and DB-DES-010 remain physical/query proposals, not implementation authorization.

The sequence completed for this decision is: technical ownership rule selected → Architecture and supporting contracts amended together. Remaining source-evidence, fiscal-calendar and Migration 9 gates must close before physical ORM/migration design can proceed.

## 3. Reconciliation matrix

| Topic | Architecture V1.3 | DB-DES-003 | DB-DES-009 | DB-DES-010 | DB-DES-011 | Reconciled recommendation |
|---|---|---|---|---|---|---|
| Calendar authority | Jalali | Jalali | Jalali redesign | Jalali ordering | Jalali | Consistent; Jalali components are authoritative |
| Actual period identity | Company + shape + exact dates | Same | Jalali period FK | Period series by Jalali dates | Company + kind + exact dates | Consistent |
| INSTANT/DURATION | Both required | Both required | Both required | Metric-specific expected kind | Both required | Consistent |
| YTD ownership | FinancialPeriod `is_ytd` | FinancialPeriod `is_ytd` | Explicitly unresolved | Fact-level duration_basis needed | FinancialFact duration_basis | **RESOLVED: fact-level duration_basis** |
| Standalone source | Explicitly reported standalone may be stored | Same | Needs fact-level temporal interpretation | Comparable standalone inputs | STANDALONE basis | Consistent after ownership change |
| Standalone derived from YTD | Runtime only | Runtime only | Runtime-only calculations | Runtime-only | Runtime-only | Consistent |
| TTM | Runtime only, not source period | Same | Not source period | Query/analytical window | Runtime only | Consistent |
| Fiscal year | Company-specific, not presumed Farvardin | Same | Field retained | Comparability requires fiscal identity | Company fiscal calendar | Logical rule consistent; physical fiscal-calendar source unresolved |
| Fiscal quarter | 1–4 if valid | 1–4 if valid | Field retained | Fiscal interval class | Assign only with approved calendar | Consistent |
| months_length | Number of months represented | Actual duration | DURATION > 0 proposed | Required for duration comparisons | exact whole-month count; NULL for irregular | **Unresolved for irregular spans** |
| Rate/ratio temporal kind | Source-defined | Source-defined | Needs preservation | Not fully detailed in initial metric bindings | Source-defined instant or duration | Logical alignment; metric-specific catalog needed |
| Comparative role | Fact period is actual period | PRIMARY/COMPARATIVE/UNKNOWN context | Not a core identity field | ReportVersion provenance preserved | Not central to temporal shape | Preserve publication-version linkage; explicit role may need mapping metadata |
| Report primary period | Metadata only; facts have own periods | Explicit | Report-level period not allowed to constrain facts | Period series | Not disputed | Consistent |
| PIT/version ranking | Four-level ranking and latest equal-ranked publication | Same | ReportVersion reuse | Same | Not changed | Consistent; do not rewrite ranking |
| Date derivation | Source/approved calendar only | Same | Requires exact Jalali dates | Jalali order | Same | Consistent |
| Unknown/ambiguous period | Reject, no guessing | Reject | Fail closed | Inputs unavailable/reject | Reject ingestion unit | Consistent |

## 4. Required architectural amendment — YTD ownership

### Current wording that conflicts

Architecture Section 3 and its FinancialPeriod contract currently define:
- `is_ytd` as a FinancialPeriod attribute;
- cumulative quarterly filing examples with `is_ytd=true`;
- monthly source periods with `is_ytd=false`;
- a duration FinancialPeriod with applicable YTD semantics.

DB-DES-003 repeats this placement.

### Proposed replacement

**FinancialPeriod**
- company identity;
- temporal kind: INSTANT or DURATION;
- exact Jalali start and end;
- fiscal year and fiscal quarter where established;
- source interval class / period_type;
- months_length under the resolved rule.

**FinancialFact**
- `duration_basis`: `YTD` or `STANDALONE` for applicable DURATION facts;
- NULL / NOT_APPLICABLE for INSTANT facts;
- value-state, metric, dimensions, unit/basis, source ReportVersion and applicable interpretation standard as already defined by DB-DES-009.

Why: FinancialPeriod is a reusable identity for actual time boundaries. YTD/standalone describes how a particular reported value accumulates over those boundaries. A single period row must not force all facts attached to it to share the same value basis. This is particularly important for multi-table/multi-header workbooks and for period identity reuse.

The temporal basis must be explicit for source-reported DURATION facts where the metric's meaning requires it. It must not be inferred from quarter number, report title, publication date, or date-end alone.

## 5. months_length decision remains open

The documents agree that `months_length` must describe the actual interval and must never be guessed as day-count divided by 30. They differ in how to represent an irregular duration:

- DB-DES-009 proposes DURATION `months_length > 0`.
- DB-DES-011 recommends NULL if exact whole-calendar-month length cannot be established.
- Architecture says months_length is the number of months represented but does not explicitly settle irregular/non-whole-month cases.

**Recommendation:** retain exact Jalali start/end as authoritative; use integer months_length only for exact calendar-month spans. Permit NULL for irregular spans only if the V1 source audit confirms such spans can occur and query logic can compare exact intervals. If the real accepted V1 sources always use whole-month spans, a positive integer constraint for DURATION is simpler and safer. Do not choose either schema constraint without inspecting the source examples and the existing DB-AUD-002 evidence.

INSTANT remains unambiguous: start=end, months_length=0.

## 6. Fiscal-calendar source and lifecycle — still unresolved

All documents require company-specific fiscal boundaries but none yet fully specifies the operational physical source and lifecycle of that information.

Before schema implementation, define:
- whether fiscal-year start is maintained as company configuration, a versioned fiscal-calendar record, or derived from an approved report-family standard;
- effective-from/effective-to dates if a company changes its fiscal year;
- how a report's explicit dates are validated against the approved calendar;
- how fiscal_year labels are assigned when a fiscal year crosses Jalali year boundaries;
- whether historical calendar definitions are immutable/versioned.

**Recommendation:** use a versioned company fiscal-calendar record if fiscal-year boundaries can change or if historical periods must be reproducible. Do not add a static assumed month/day to Company without proving that the fiscal calendar is immutable. A source report may establish the dates for a period, but a one-off report label must not silently redefine the company's fiscal calendar.

## 7. Comparative role and source temporal axes

DB-DES-003 explicitly identifies each value's relation to the Report's primary period as PRIMARY, COMPARATIVE or UNKNOWN. DB-DES-009's fact identity centers on actual period and ReportVersion and does not yet clearly specify where this role is represented.

Recommendation:
- do not include PRIMARY/COMPARATIVE as part of FinancialPeriod identity;
- if this role is needed for audit, retain it as versioned interpretation/provenance metadata on the fact or extraction decision;
- never use it instead of actual FinancialPeriod;
- comparative facts remain published by the ReportVersion that contains them and become PIT-available only at that version's publication time;
- primary and comparative observations for the same economic period must not be silently summed or overwritten.

The exact physical field/table is a DB-DES-009 refinement, not yet approved.

## 8. Rate/ratio and metric temporal catalog

DB-DES-003 correctly permits a rate or ratio to be INSTANT or DURATION according to its source definition. DB-DES-010's initial binding table lists the principal Stage 5 metrics but does not fully define all rate/ratio semantics.

Before implementation:
- each metric definition must specify allowed temporal kind(s);
- each duration metric binding must specify whether STANDALONE, YTD, or both are accepted;
- each ratio must define numerator/denominator period and basis compatibility;
- a rate observed at a date must not be coerced into a duration;
- a period-average rate must not be treated as an instant.

No generic default should be introduced for all rates or ratios.

## 9. Already aligned decisions — do not reopen

The following are consistent across the reviewed documents and existing owner decisions:
- Jalali is authoritative; Gregorian conversion is not the financial-period source of truth.
- Each FinancialFact has its actual period; one ReportVersion may contain multiple periods.
- Report primary period is metadata and does not override fact-level period.
- INSTANT facts have start=end and no YTD.
- Stock/flow distinction controls temporal kind.
- YTD means from actual company fiscal-year start through the period end.
- Source-reported standalone may be stored; calculated standalone remains runtime-only.
- TTM remains runtime-only.
- Comparative facts are attached to the version that actually publishes them.
- PIT cutoff is applied before version ranking.
- Four-level audit/restatement ranking remains unchanged; equal-ranked candidates use newest valid CODAL publication datetime.
- Unknown/ambiguous dates or temporal meaning must fail closed.
- No calculated outputs are persisted.

## 10. Coordinated document amendments — completed

Completed in the coordinated documentation update:
1. Architecture V1.3: global FinancialPeriod `is_ytd` removed; fact-level `duration_basis` established.
2. DB-DES-003: period and YTD/standalone semantics updated; comparative and PIT semantics retained.
3. DB-DES-009: FinancialPeriod excludes `is_ytd`; FinancialFact includes `duration_basis`.
4. DB-DES-010: duration_basis is required in query projection and validation.
5. DB-DES-011: status changed to ACCEPTED DESIGN DECISION; remaining implementation gates retained.

Do not perform partial edits that leave Architecture and supporting documents contradictory.

## 11. Remaining gates before implementation

1. Source-evidence check for irregular/non-whole-month DURATION intervals and months_length constraint.
2. Identify authoritative fiscal-calendar source and lifecycle.
3. Decide physical representation of PRIMARY/COMPARATIVE/UNKNOWN role, if retained.
4. Resolve Migration 9 lineage discrepancy (local DB has migration 9; repository runner previously showed only 1–8).
5. Validate temporal headers and dates against a later-period workbook from a company already represented by an approved template.
6. Specify adversarial tests: non-calendar fiscal year, same period with different value bases, Q4/full-year, comparative period published in a later ReportVersion, PIT restatement, instant/flow mismatch, irregular interval and incomplete YTD differencing chain.

Until these gates are met, no ORM, migration, data migration, destructive legacy cleanup, or production PDF retirement is authorized.

## 12. Status

The reconciliation audit is complete. The fact-level duration_basis decision has been applied consistently to Architecture and supporting contracts. DB-DES-003 remains PARTIAL because fiscal-calendar, irregular interval, comparative-role and source-evidence gates remain open. No code, ORM, migration, database rows, or tests changed.



---

### Absorbed: DB_AUD_017_FISCAL_CALENDAR_SOURCE_AND_LIFECYCLE_AUDIT.md

# DB-AUD-017 — Company Fiscal Calendar Source and Lifecycle Audit

**Status:** EVIDENCE AUDIT COMPLETE — no fiscal-calendar ORM/schema/migration design authorized yet  
**Date:** 2026-11-18  
**Mode:** Report only. No code, ORM, migration, database, workbook, or test changes.  
**Repository:** `lovelyroz/analyzer` / `master`  
**Depends on:** Architecture V1.3, DB-DES-003, DB-DES-011, DB-AUD-002, DB-AUD-016

## 1. Executive result

The project has a sound logical requirement but does not yet have a sufficiently reliable, general source contract for company fiscal-year boundaries.

The real-workbook audit DB-AUD-002 explicitly concluded that exact fiscal-year start dates remain unresolved for its samples. Some workbooks say “from the beginning of the financial year” without printing the actual start date. Other workbooks show dates that are fiscal-year labels, prior-year end dates, investee-company dates, or point-in-time balances; those must not be reinterpreted as the reporting company's fiscal calendar.

One company-specific exception is already owner-confirmed in the Master Working Packet: Bank Saderat's reviewed sample has a fiscal year beginning ۱۴۰۳/۰۱/۰۱ and ending at the end of Esfand. This is usable as a company-specific approved fact, not as a default for other companies.

**Conclusion:** V1 needs exact, company-specific, evidence-backed fiscal-year intervals with historical preservation. It must not derive a universal fiscal calendar from Jalali year numbers, report publication dates, a single `fiscal_year_end` string, or the common Farvardin-to-Esfand pattern.

## 2. Existing implementation and model gap

Current repository models inspected:

- `src/models/entity.py`: `Company.fiscal_year_end` is a nullable `String(10)`. It is a single company-level scalar; it does not model a historical sequence of fiscal years, effective dates, transition years, source evidence, or approval/revision history.
- `src/models/period.py`: `FinancialPeriod` currently uses SQL `Date` for `start_date` / `end_date`, integer `fiscal_year`, optional `fiscal_quarter`, and `months_length`. It still contains legacy `is_ytd` and includes `TTM` in `PERIOD_TYPES`; both conflict with the accepted target contract and require a separate, evidence-based migration plan.
- No dedicated Company Fiscal Calendar / Company Fiscal Year model was found in the inspected ORM modules.
- The migration runner currently imports the legacy Company and FinancialPeriod models. Migration 9 lineage remains a separate blocker and was not resolved by this audit.

These are current-state observations only. No ORM changes are proposed in this audit.

## 3. Source evidence review

### 3.1 Owner-confirmed Bank Saderat sample

The Master Working Packet records that the sample `reports/saderat_seasonal_report_2.md` belongs to Bank Saderat, confirmed by the owner, and that its fiscal year runs from ۱۴۰۳/۰۱/۰۱ through the end of Esfand. The same entry identifies the current six-month period ending ۱۴۰۳/۰۶/۳۱, the comparative six-month period ending ۱۴۰۲/۰۶/۳۱, and the prior full year ending ۱۴۰۲/۱۲/۲۹.

**Assessment:** This is sufficient to register a company-specific, owner-confirmed calendar fact for the represented fiscal year, subject to preserving the cited source/owner confirmation. It does not establish that all Iranian issuers, all banks, or even every future fiscal year of Bank Saderat use the same boundaries.

### 3.2 Parsian periodic samples

The Parsian periodic reports contain six-month labels ending ۱۴۰۳/۰۶/۳۱ and prior full-year labels ending ۱۴۰۲/۱۲/۲۹. These labels support the reported interval classes and end dates. They do not, by themselves, explicitly establish the exact current fiscal-year start date or prove the issuer's full fiscal-calendar lifecycle. The workbook filename is not proof of issuer identity; the Master Working Packet itself notes that the second sample's issuer identity was not independently established.

**Assessment:** Do not register a company calendar from the filename or infer the exact start date solely from a six-month label and a prior year-end date.

### 3.3 Postbank-named periodic sample

`database/reports/postbank_periodic_report_1.md` records equity roll-forward opening/closing labels and nine-month YTD evidence. It also explicitly warns that the workbook's required title and file name disagree, workbook title/subject metadata are blank, and issuer identity remains unverified. The opening/closing evidence is limited to the represented period and cannot be generalized to an issuer-level calendar while identity is unresolved.

**Assessment:** Useful as a structural example of possible explicit opening-date evidence, but not an approved company-calendar record.

### 3.4 Real workbook temporal audit (DB-AUD-002)

DB-AUD-002 inspected four Excel workbooks:

- `fzar.xlsx`: headers explicitly say “from beginning of fiscal year” through ۱۴۰۵/۰۶/۳۱ and ۱۴۰۵/۰۷/۳۰, but do not print the fiscal-year start date.
- `cheshme.xlsx`: YTD labels are explicit, but the actual start date is not printed in the identified flow headers; prior full-year end labels do not prove the next fiscal-year start.
- `fzar2.xlsx`: workbook title and statement headers provide some period end/length evidence, but the report's own audit identifies missing start dates and conflicting local statement dates.
- `samanBank.xlsx`: six-month flow labels and balance-date pairs are explicit, but the actual start date is not printed in the identified headers.

DB-AUD-002's unresolved list explicitly includes exact fiscal-year start dates for YTD headers. It also documents that the same workbook can contain multiple issuers' fiscal-year dates (e.g. investee-company metadata), forecasts, snapshots, and unrelated dates.

**Assessment:** A YTD label alone is not enough to create a fiscal-year boundary. The ingestion layer must distinguish issuer calendar evidence from investee dates, comparative periods, forecast dates, and local table dates.

## 4. Evidence hierarchy for V1

Use the following evidence hierarchy when establishing a company's fiscal-year boundaries:

1. **Explicit official company/CODAL disclosure of the exact fiscal-year start and end dates**, including a formal notice or approved disclosure explaining a fiscal-year change.
2. **An official annual financial statement or report that explicitly identifies both the beginning and end dates of the company's fiscal year**, with issuer identity verified.
3. **An owner-confirmed company-specific calendar record**, tied to a cited official source or a documented reviewed sample. Owner confirmation can approve a record for V1 but must not be generalized to other companies.
4. **Other source evidence** may be retained as a candidate but cannot authorize automated YTD interpretation until reviewed and approved.

The following are insufficient on their own:

- a report's publication datetime;
- the workbook filename, worksheet name, creator metadata, or report title without verified issuer identity;
- a period end date alone;
- a six-/nine-/twelve-month label that omits the actual start date;
- “از ابتدای سال مالی” without an exact start date or a previously approved calendar covering that fiscal year;
- a date belonging to an investee, subsidiary, forecast, comparative column, or another table;
- a market-wide assumption that the fiscal year begins on Farvardin 1.

When an explicit source period conflicts with the approved calendar, do not silently overwrite the calendar or force the fact into the existing fiscal year. Stop admission for the affected report and reconcile the conflict.

## 5. Recommended logical lifecycle (design direction, not physical schema)

The data model should represent **actual fiscal-year instances**, not only a reusable month/day rule:

- Each record belongs to exactly one verified Company.
- Each record represents one actual fiscal year with exact Jalali start and end dates.
- The source fiscal-year label is retained separately from the exact date boundaries; it must not be assumed equal to the Jalali year of the end date.
- The record carries its evidence reference, evidence type, verification/approval state, and the time at which the application recorded/approved it.
- Historical fiscal-year records are immutable after approval. A correction creates a new auditable revision rather than silently rewriting history.
- A change in the company's financial year creates an explicitly bounded transition fiscal year (which may be shorter or longer than twelve months), followed by new fiscal-year instances. Do not force the transition into a standard 12-month year.
- A company's calendar may be considered continuous only when adjacent boundaries are supported by evidence. Do not auto-fill gaps or assume no gaps/overlaps.
- Company-level `fiscal_year_end` may remain as a legacy/display hint during transition, but it is not authoritative for historical periods and must not drive YTD assignment.

This direction allows a fiscal year to change without rewriting facts from earlier years. FinancialPeriod can then reference or resolve to the approved fiscal-year instance for its company and actual dates. The final FK/uniqueness design is deferred until the Migration 9 lineage and physical-model gates are closed.

## 6. Deterministic assignment rules

1. A FinancialPeriod's exact Jalali start/end dates remain authoritative for the observed interval.
2. `fiscal_year` and `fiscal_quarter` are assigned only when an approved company fiscal-year record and the source evidence establish them.
3. A DURATION FinancialFact receives `duration_basis=YTD` only when its actual start date equals the approved fiscal-year start date and the source semantics establish cumulative value.
4. A source-reported standalone value receives `duration_basis=STANDALONE` only when the source establishes its actual standalone interval.
5. A YTD label with no resolvable start date is unresolved. Do not manufacture the start date from publication date, report title, period length, or a guessed month.
6. A fiscal-year label or quarter number without exact dates cannot manufacture a FinancialPeriod.
7. A short/long transition year is valid only when supported by official source evidence; it must not be normalized to 12 months.
8. Unknown issuer identity blocks company-calendar assignment.
9. Conflicting or incomplete temporal evidence rejects the report under the existing all-or-nothing admission rule.
10. Comparative values remain attached to the ReportVersion that publishes them; their fiscal-year classification describes the period they represent, not the publishing version's current year.

## 7. Open evidence gates

Before physical schema/ORM/migration work:

- Verify and capture the official source supporting Bank Saderat's owner-confirmed ۱۴۰۳/۰۱/۰۱-to-Esfand fiscal year.
- Obtain an issuer-verified periodic/annual sample for at least one company with a non-Farvardin fiscal-year boundary, if such a company is in the V1 target set.
- Inspect at least one official source that documents an actual fiscal-year change, or explicitly record that transition-year behavior is not yet evidenced by the available V1 company set.
- Establish which CODAL/company metadata fields, official annual statements, and company notices are accessible and reliable enough to be admitted as source evidence.
- Resolve Migration 9 lineage before drafting a migration sequence.
- Reconcile legacy `Company.fiscal_year_end` and `FinancialPeriod` values against source evidence before any conversion. Do not bulk-convert legacy Gregorian SQL Date values by assumption.

## 8. Decision outcome

**Accepted design direction:** model exact, company-specific, evidence-backed fiscal-year instances with historical immutability and explicit transition years. A single mutable company-level fiscal-year-end string is insufficient as the authoritative historical calendar.

**Not decided by this audit:** exact physical table/column names, whether to introduce a separate calendar-definition/version parent, FK placement, fiscal-year label convention, and migration mechanics. Those require the remaining source and Migration 9 evidence.

**No implementation authorization:** this audit changes no ORM, migration, runtime code, database rows, workbook, or tests.


## 9. Owner clarification — every fiscal year is twelve months (2026-11-18)

The owner has clarified the domain rule: **each fiscal year is exactly twelve Jalali calendar months**. This is a project-level constraint and supersedes the earlier exploratory wording in Sections 5 and 7 that allowed a short or long transition fiscal year.

Consequences:
- Every approved CompanyFiscalYear interval must represent exactly twelve consecutive Jalali calendar months. This is a calendar-month rule, not a fixed 365-day duration; leap-year day counts may differ.
- Short/long transition fiscal years are not part of the V1 model.
- A company-specific fiscal-year boundary may differ from Farvardin 1, but its annual intervals must still each span twelve Jalali months.
- If a reported or official fiscal-year change appears to require a period shorter or longer than twelve months, the system must not normalize it, silently accept it, or create a short/long CompanyFiscalYear. Treat the affected calendar/report as unresolved and stop automated fiscal classification until the owner-approved policy and source evidence reconcile the apparent conflict.
- Approved years remain immutable; the next approved year must be checked against the preceding interval. Gaps, overlaps, or a shifted boundary that cannot be reconciled as consecutive twelve-month intervals are validation failures, not automatic transition periods.

This rule also means that a change in fiscal-year closing month cannot be represented by simply inserting a short/long transition year. The V1 system must fail closed on such a case rather than inventing a bridge.

**Supersession:** This Section 9 supersedes any earlier statement in this report that suggested an approved short/long transition year.

## 7. Owner decision — do not discover the fiscal calendar from opaque reports (2026-11-18)
The owner clarified the operational rule after reviewing the source limitations:

- The user can provide the company's fiscal-year start month.
- The application asks only for that Jalali month; it does not ask for exact start/end dates.
- Day 1 of the supplied month is the fiscal-year start. The application derives the end as the last day of the month before the next occurrence of that start month.
- Every fiscal year remains exactly twelve consecutive Jalali calendar months.
- If a report does not clearly state the fiscal-year start month, the application must not try to force-discover it from indirect clues. It asks the user.
- CODAL metadata and report text may be used when they clearly provide relevant information, but they are not mandatory evidence sources and do not replace the user's answer.
- A report-date conflict with the configured month is shown to the user for clarification; the application must not guess or silently revise the company setting.

This simpler owner-directed rule supersedes the earlier recommendation for mandatory evidence-backed per-year intervals and automated source discovery for V1. The audit findings above remain valid as historical observations about what the sampled reports did or did not disclose; they are no longer implementation gates for collecting the fiscal-year start month.

No ORM, migration, runtime code, database, workbook, or test was changed.



---

### Absorbed: DB_DES_003_REPORT_PERIOD_CONTRACT.md

# DB-DES-003 — قرارداد منطقی Report / FinancialPeriod و داده‌های چنددوره‌ای

**وضعیت: PARTIAL — قرارداد منطقی یکپارچه شده؛ تطبیق کامل با شواهد و اجرای فیزیکی باقی است.**

## 1. هدف و مرز

این سند قرارداد منطقی دورهٔ مالی و اتصال آن به Report، ReportVersion و FinancialFact را یکپارچه می‌کند. مبنای آن:
- قرارداد FinancialPeriod و Report/ReportVersion در `12_Database_Architecture_V1.1.md`
- گزارش ممیزی ساختار زمانی چهار workbook در `database/reports/DB-AUD-002_REAL_EXCEL_TEMPORAL_AUDIT.md`
- تصمیم‌های ثبت‌شدهٔ مالک دربارهٔ تقویم جلالی، YTD، standalone، comparative، نسخه‌های اصلاحی و PIT.

این سند گزارش ممیزی را به‌عنوان منبع شواهد می‌خواند؛ ادعای دسترسی یا بازرسی مستقیم فعلی دستیار به فایل‌های XLSX ندارد. این قرارداد منطقی است و هیچ Physical Schema، ORM، migration، ingestion code یا داده‌ای را تغییر نمی‌دهد.

## 2. اصل محوری: دوره در سطح هر مقدار تعیین می‌شود

1. یک Report می‌تواند چند جدول مستقل و چند ساختار زمانی متفاوت داشته باشد.
2. یک ReportVersion می‌تواند مقادیر مربوط به چند FinancialPeriod را منتشر کند.
3. هر FinancialFact دقیقاً به دوره‌ای متصل می‌شود که همان مقدار واقعاً توصیف می‌کند؛ نه لزوماً دورهٔ اصلی گزارش.
4. عنوان گزارش، تاریخ انتشار، نام فایل، موقعیت ستون یا دورهٔ غالب workbook به‌تنهایی برای انتساب دوره کافی نیست.
5. Headerهای چندسطری/ادغام‌شده و سلسله‌مراتب جدول باید در سطح همان جدول و ستون تفسیر شوند. یک worksheet ممکن است هم‌زمان جدول مانده، جریان، نرخ، پیش‌بینی و مقایسه را در خود داشته باشد.
6. اگر دورهٔ یک مقدار موردنیاز یا معنای زمانی آن مبهم بماند، سیستم نباید حدس بزند؛ ابهام لازم برای پذیرش گزارش باید رفع شود و در غیر این صورت کل گزارش رد می‌شود.

## 3. هویت و ویژگی‌های FinancialPeriod

### 3.1 تقویم و تاریخ

- تقویم مرجع دوره‌های مالی CODAL در V1 جلالی است.
- تاریخ شروع و پایان با اجزای دقیق جلالی ثبت می‌شوند؛ SQL/Gregorian Date مرجع نهایی دوره نیست.
- تاریخ واقعی شروع سال مالی از منبع یا تقویم مالی معتبر همان شرکت تعیین می‌شود. شروع سال مالی را فروردین ۱ فرض نکنید.
- اگر عبارت منبع «از ابتدای سال مالی» است، تاریخ شروع فقط با تقویم مالی معتبر همان شرکت تعیین می‌شود.
- تاریخ پایان به‌تنهایی برای تعیین طول دوره یا YTD/standalone کافی نیست.

### 3.2 دورهٔ بازه‌ای در برابر نقطه‌ای

FinancialPeriod باید دو ماهیت زمانی را از هم متمایز کند:

| ماهیت | معنای زمانی | مثال | مقدارهای معمول |
|---|---|---|---|
| `DURATION` / دورهٔ بازه‌ای | بازه‌ای از تاریخ شروع تا تاریخ پایان | یک ماه، سه‌ماهه، شش‌ماهه، نه‌ماهه، سال مالی | درآمد، هزینه، جریان نقد، تولید/فروش طی دوره |
| `INSTANT` / دورهٔ نقطه‌ای | وضعیت در یک تاریخ مشخص | به تاریخ ۱۴۰۵/۰۶/۳۱ | دارایی، بدهی، حقوق مالکانه، مانده تسهیلات/سپرده، تعداد در یک تاریخ |

قواعد:
- برای `INSTANT`، تاریخ شروع و پایان هر دو همان تاریخ مشاهده‌اند؛ `months_length=0` است و FinancialFact متناظر فاقد `duration_basis` خواهد بود.
- برای `DURATION`، تاریخ شروع باید قبل یا مساوی تاریخ پایان باشد؛ `months_length` طول واقعی بازه را توصیف می‌کند؛ هر FinancialFact مربوط به DURATION که معنای تجمعی/مستقل برایش کاربرد دارد باید `duration_basis=YTD` یا `STANDALONE` داشته باشد.
- `period_type` باید ماهیت واقعی را نشان دهد؛ برای نقطهٔ زمانی `INSTANT` و برای بازه، طبقهٔ متناسب مانند `MONTH`, `QUARTER`, `SEMI_ANNUAL`, `NINE_MONTH`, `ANNUAL` یا طبقهٔ بازه‌ای کنترل‌شدهٔ دیگر.
- هویت منطقی دوره: شرکت + ماهیت دوره (`INSTANT` یا `DURATION`) + تاریخ دقیق شروع جلالی + تاریخ دقیق پایان جلالی.
- دو دوره با تاریخ پایان یکسان اما ماهیت/بازهٔ متفاوت، یک دوره محسوب نمی‌شوند.
- `fiscal_year` و `fiscal_quarter` بر اساس تقویم مالی همان شرکت تعیین می‌شوند؛ quarter فقط در صورت انتساب معتبر ۱ تا ۴ ثبت می‌شود.

### 3.3 Stock، Flow، Rate و Ratio

- اقلام مانده‌ای/وضعیتی (Stock) به دورهٔ `INSTANT` متصل می‌شوند، نه بازهٔ YTD.
- اقلام جریانی (Flow) به دورهٔ `DURATION` متصل می‌شوند.
- نرخ و نسبت (Rate/Ratio) می‌توانند بر اساس تعریف منبع نقطه‌ای یا بازه‌ای باشند؛ ماهیت آن‌ها از روی معنا و عنوان دقیق منبع تعیین می‌شود، نه حدس.
- جدول roll-forward ممکن است ماندهٔ افتتاحیه، تغییرات طی دوره و ماندهٔ اختتامیه داشته باشد: افتتاحیه و اختتامیه نقطه‌ای‌اند؛ تغییرات بازه‌ای است. عبارت‌های «ابتدای دوره/انتهای دوره» بدون تاریخ دقیق، به‌تنهایی برای ساخت دورهٔ دقیق کافی نیستند.
- `duration_basis` ویژگی هر FinancialFact بازه‌ای است، نه FinancialPeriod مشترک. برای INSTANT کاربرد ندارد. Rate/Ratio نیز طبق تعریف منبع temporal kind و basis خود را می‌گیرند.

## 4. YTD، standalone و TTM

1. YTD یعنی مقدار جریانی تجمعی از شروع واقعی سال مالی شرکت تا تاریخ پایان مشخص.
2. `duration_basis=YTD` فقط وقتی برای FinancialFact ثبت می‌شود که منبع یا ساختار معتبر دوره آن را پشتیبانی کند. از شمارهٔ فصل، عنوان «دوره منتهی به»، تاریخ انتشار یا ترتیب ستون‌ها به‌تنهایی YTD استنتاج نشود.
3. در الگوی رایج گزارش‌های تجمعی: Q1 سه‌ماهه، Q2 شش‌ماهه، Q3 نه‌ماهه و Q4 سالانه است؛ این الگو پیش‌فرض قطعی همهٔ شرکت‌ها نیست و باید با سال مالی و شواهد همان گزارش سازگار باشد.
4. اگر منبع مقدار مستقل یک فصل را صریحاً گزارش کند، آن مقدار یک ورودی منبع با دورهٔ همان فصل و `duration_basis=STANDALONE` است و می‌تواند ذخیره شود.
5. مقدار مستقل فصل که برنامه از تفاضل دو مقدار YTD محاسبه می‌کند، خروجی مشتق‌شده است و فقط در runtime تولید می‌شود؛ در DB ذخیره نمی‌شود.
6. تفاضل YTD فقط زمانی مجاز است که دوره‌ها در یک زنجیرهٔ مالی سازگار باشند: همان شرکت، سال مالی، Metric، واحد/مبنای اندازه‌گیری و Dimensionها؛ نسخه‌های گزارش نیز باید طبق سیاست انتخاب نسخه و PIT به‌طور سازگار انتخاب شده باشند. اگر هر کدام ناسازگار یا نامشخص باشد، مقدار مستقل محاسبه نمی‌شود.
7. `TTM) دورهٔ منبع نیست؛ پنجرهٔ تحلیلی مشتق‌شده است و فقط در runtime محاسبه می‌شود.
8. مقدار YTD منبع، مقدار مستقل منبع و مقدار مستقل محاسبه‌شده سه وضعیت متفاوت‌اند و نباید با هم مخلوط یا جایگزین یکدیگر شوند.

## 5. Report primary period و FinancialFact period

- هر Report یک دورهٔ اصلی اعلام‌شده دارد که دورهٔ گزارش/پرونده را معرفی می‌کند.
- این دورهٔ اصلی، جایگزین دورهٔ واقعی هر مقدار نیست.
- هر FinancialFact دقیقاً یک FinancialPeriod دارد. در یک گزارش شش‌ماهه، درآمد و هزینه ممکن است به دورهٔ شش‌ماهه متصل باشند و هرکدام `duration_basis=YTD` داشته باشند، درحالی‌که دارایی‌ها و بدهی‌ها به تاریخ پایان شش‌ماهه به‌صورت `INSTANT` متصل می‌شوند و basis ندارند.
- گزارش مقایسه‌ای ممکن است دوره‌های قبلی با طول متفاوت داشته باشد؛ هر ستون باید دورهٔ خودش را داشته باشد.
- برای هر مقدار، زمینهٔ منبع حداقل یکی از `PRIMARY`, `COMPARATIVE`, `UNKNOWN` است. `UNKNOWN) فقط به معنای نامشخص‌بودن نقش آن نسبت به دورهٔ اصلی است؛ هرگز جایگزین FinancialPeriod واقعی و حل‌نشده نمی‌شود.
- دورهٔ گزارش/مقدار از نام فایل، تاریخ انتشار، موقعیت ستون یا عنوان کلی workbook حدس زده نمی‌شود.

## 6. Comparative facts

1. مقدار مقایسه‌ای، داده‌ای است که ReportVersion فعلی منتشر کرده، حتی اگر دورهٔ مالی آن مربوط به سال قبل باشد.
2. هر مقدار مقایسه‌ای به همان ReportVersion منتشرکننده و FinancialPeriod واقعی که توصیف می‌کند متصل می‌شود.
3. دسترس‌پذیری PIT آن از تاریخ/زمان انتشار ReportVersion حاوی آن آغاز می‌شود، نه از تاریخ پایان دورهٔ مالی مقایسه‌ای.
4. مقدار مقایسه‌ای، مقدار primary گزارش قبلی را overwrite یا به‌صورت خودکار جایگزین نمی‌کند.
5. اگر دو مشاهدهٔ primary و comparative برای یک Metric و دوره وجود داشته باشند، دو مقدار اقتصادی قابل جمع نیستند؛ هر دو provenance جداگانه دارند.
6. مقایسه/تطبیق فقط وقتی مجاز است که Metric، واحد، ارز، Dimension، ماهیت زمانی (INSTANT/DURATION) و مبنای YTD/standalone سازگار باشند.
7. اختلاف دو مشاهده باید قابل ردیابی بماند؛ میانگین‌گیری، overwrite یا انتخاب بی‌سروصدای یکی ممنوع است.

## 7. اصلاحات و نسخه‌های گزارش

- اصلاحات/تجدید ارائهٔ یک گزارش، نسخهٔ جدید همان Report است؛ نه دورهٔ جدید و نه overwrite نسخهٔ قبلی.
- ستون/بخش «اصلاحات» به‌خودی‌خود دورهٔ مالی مستقل نیست. باید تشخیص داده شود که مقدار، delta اصلاحی است یا مقدار بازبیان‌شدهٔ کل دوره؛ این معنا به Mapping/ساختار جدول وابسته است.
- مقدار بازبیان‌شده برای همان دوره، همچنان به همان FinancialPeriod متصل است، اما ReportVersion منتشرکنندهٔ آن نسخهٔ جدید است.
- همهٔ نسخه‌ها immutable و حفظ می‌شوند؛ انتخاب نسخه فقط پس از اعمال PIT انجام می‌شود.

### 7.1 ترتیب انتخاب نسخه — قاعدهٔ مصوب مالک

ابتدا فقط نسخه‌هایی بررسی می‌شوند که زمان انتشار معتبر آن‌ها در یا پیش از PIT cutoff باشد. سپس رتبهٔ کیفیت به این ترتیب است:

1. حسابرسی‌شده و تجدید ارائه‌شده (`AUDITED + RESTATED`)
2. حسابرسی‌شده و اولیه (`AUDITED + ORIGINAL`)
3. حسابرسی‌نشده و تجدید ارائه‌شده (`UNAUDITED + RESTATED`)
4. حسابرسی‌نشده و اولیه (`UNAUDITED + ORIGINAL`)

- در رتبهٔ برابر، جدیدترین نسخه بر اساس تاریخ/زمان انتشار معتبر CODAL انتخاب می‌شود.
- تاریخ انتشار نامعتبر/مفقود با زمان ingestion یا download جایگزین نمی‌شود.
- وضعیت‌های حسابرسی و تجدید ارائه مستقل‌اند؛ هیچ‌کدام از روی جدیدتر بودن نسخه یا اختلاف مقدار حدس زده نمی‌شود.
- نسخه‌های دارای وضعیت `UNKNOWN) به‌صورت خودکار به یکی از چهار رتبه منتسب نمی‌شوند. اگر وضعیت نامعلوم مانع تعیین نسخهٔ برتر شود، انتخاب باید unresolved اعلام شود؛ سیستم نباید آن را به‌طور ضمنی کم‌اولویت یا پر‌اولویت فرض کند.
- اگر هیچ نسخه‌ای با رتبهٔ قابل تعیین وجود نداشته باشد، انتخاب خودکار متوقف می‌شود.
- همهٔ نسخه‌ها حفظ می‌شوند. انتخاب یک نسخه برای تحلیل، نسخه‌های دیگر را حذف یا بازنویسی نمی‌کند.

این ترتیب، تصمیم چهارمرحله‌ای مصوب مالک در 2026-11-11 را اجرا می‌کند و جایگزین هر متن قدیمی Architecture است که فقط AUDITED+RESTATED و UNAUDITED+ORIGINAL را به‌عنوان دو سطح تعریف کرده باشد.

## 8. PIT و زمان دسترس‌پذیری

- PIT cutoff قبل از رتبه‌بندی نسخه‌ها اعمال می‌شود.
- زمان انتشار ReportVersion، زمان دسترس‌پذیری هر Fact منتشرشده در آن نسخه است؛ تاریخ پایان FinancialPeriod زمان انتشار نیست.
- Comparative fact نیز فقط از تاریخ انتشار نسخه‌ای که آن را منتشر کرده در دسترس PIT است.
- نسخهٔ اصلاحی پس از cutoff نمی‌تواند در snapshot تاریخی پیش از انتشار وارد شود.
- زمان ingestion، زمان دانلود و تاریخ دورهٔ مالی جایگزین publication datetime نیستند.
- انتخاب نسخه باید برای هر Report به‌صورت یکپارچه انجام شود؛ نباید برای Metricهای مختلف یک Report نسخه‌های متفاوت همان Report انتخاب شوند.

## 9. شواهد ممیزی زمانی و محدودیت‌هایشان

گزارش `database/reports/DB-AUD-002_REAL_EXCEL_TEMPORAL_AUDIT.md` چهار workbook را توصیف می‌کند و این الگوهای مهم را ثبت کرده است:

- `fzar.xlsx`: یک جدول واحد شامل YTD قبلی، اصلاحات، YTD اصلاح‌شده، یک ماه، YTD جاری، YTD سال قبل و Forecast؛ گروه ستون‌ها و Measureها چندسطری‌اند.
- `fzar2.xlsx`: صورت سود و زیان با چند تاریخ مقایسه‌ای و صورت وضعیت مالی با تاریخ‌های نقطه‌ای؛ یک worksheet هم جریان و هم snapshot دارد.
- `samanBank.xlsx`: جفت تاریخ‌های مانده، دوره‌های شش‌ماهه، نرخ‌های متوسط، برآوردهای آینده و چندین جدول مستقل در یک worksheet.
- `cheshme.xlsx`: جدول‌های افتتاحیه/تغییرات/اختتامیه، مقادیر ماهانه و YTD، و برخی جدول‌ها با تاریخ‌های ناقص یا صرفاً context.

نتیجهٔ معماری: فرض «یک دوره برای کل Report/Workbook» نادرست است؛ تشخیص دوره باید محلی و در سطح جدول/ستون/مقدار باشد. این گزارش، شواهد طراحی است؛ مواردی که تاریخ شروع یا معنای دوره در منبع روشن نیست، با حدس تکمیل نمی‌شوند.

## 10. موارد ممنوع

- تبدیل تاریخ جلالی به Gregorian و استفاده از آن به‌عنوان مرجع دورهٔ مالی.
- فرض شروع همهٔ سال‌های مالی در فروردین ۱.
- فرض YTD یا standalone از روی Q1/Q2/Q3/Q4، «دوره منتهی به»، تاریخ انتشار یا موقعیت ستون بدون شواهد.
- تعمیم YTD به اقلام Stock/INSTANT.
- انتساب یک دوره به همهٔ جداول/ستون‌های یک Report.
- اتصال comparative fact به ReportVersion قدیمی‌تر به‌جای نسخه‌ای که واقعاً آن را منتشر کرده است.
- جایگزینی primary با comparative، یا جمع‌کردن primary و comparative.
- ذخیرهٔ standalone-quarter مشتق‌شده یا TTM به‌عنوان FinancialFact.
- انتخاب نسخهٔ گزارش بدون PIT، رتبهٔ مصوب و تاریخ انتشار معتبر.
- migration یا تبدیل خودکار تاریخ‌های موجود پیش از بررسی معنای آن‌ها.

## 11. اصلاحیه مالکیت temporal basis — 2026-11-18

تصمیم طراحی DB-DES-011 و ممیزی DB-AUD-016 اعمال شد: FinancialPeriod فقط تاریخ‌های واقعی جلالی، temporal kind و طبقه‌بندی دوره را نگهداری می‌کند. `is_ytd` از FinancialPeriod حذف شده است. هر FinancialFact از نوع DURATION که basis برایش کاربرد دارد، `duration_basis=YTD|STANDALONE` را در سطح خود نگهداری می‌کند؛ برای INSTANT این فیلد NULL/NOT_APPLICABLE است. این ویژگی بخشی از هویت FinancialPeriod نیست و نباید روی همه Factهای متصل به یک دوره تحمیل شود.

## 12. موارد باز و معیار بسته‌شدن DB-DES-003

1. DB-AUD-002 در Master Packet هنوز PARTIAL است؛ یافته‌های گزارش ممیزی باید در صورت نیاز با داده‌ها و مصرف‌کنندگان فعلی کد تطبیق داده شوند.
2. ساختار فیزیکی `FinancialPeriod` و قیدهای unique/check باید در مرحلهٔ Physical Schema بر اساس این قرارداد طراحی شوند؛ این سند نام قطعی جدول/ستون یا migration را تصویب نمی‌کند.
3. مدل عملیاتی نگهداری تقویم مالی شرکت‌ها و تغییر احتمالی آن در طول زمان باید پیش از پیاده‌سازی مشخص شود.
4. تشخیص دوره برای جدول‌هایی که فقط «ابتدای دوره/انتهای دوره» یا تاریخ ناقص دارند، باید با استاندارد منبع/پرسش از مالک حل شود؛ در غیر این صورت گزارش رد می‌شود.
5. رفتار نسخه‌های دارای audit/restatement status نامعلوم در حضور نسخه‌های رتبه‌بندی‌شده باید در selector اجرایی با حالت unresolved و دلیل قابل ممیزی پیاده شود.
6. تست‌های سازگاری YTD-differencing، comparative facts، PIT و Instant/Duration در DB-TEST-002/مرحلهٔ پیاده‌سازی طراحی و اجرا شوند.

**معیار پذیرش:** همهٔ قواعد منطقی این سند در Architecture منعکس شده باشند؛ تعارض چهارسطحی نسخه‌گزینی رفع شده باشد؛ گزارش‌های چندجدولی/چنددوره‌ای و تفاوت Stock/Flow قابل مدل‌سازی باشند؛ و هیچ مورد مبهمی با حدس حل نشود. با وجود اصلاح مالکیت temporal basis، سایر موارد باز این سند پابرجاست؛ تا زمان تطبیق کامل با DB-AUD-002 و تعیین قیدهای اجرایی، Task 008 PARTIAL باقی می‌ماند.

## منابع

- `12_Database_Architecture_V1.1.md` — قرارداد جاری FinancialPeriod، Report/ReportVersion، comparative و PIT.
- `database/reports/DB-AUD-002_REAL_EXCEL_TEMPORAL_AUDIT.md` — گزارش ممیزی ساختار زمانی چهار workbook.
- `DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md` — بخش‌های 3.2، 4.1، 4.2 و تصمیم مصوب نسخه‌گزینی.
- تصمیم مالک مورخ 2026-11-11 دربارهٔ ترتیب چهارسطحی حسابرسی/تجدید ارائه و رفع تساوی با جدیدترین زمان انتشار.

## 13. تطبیق نقش‌های زمانی در مسیرهای گزارش BANK — 2026-12-01

این تکمیل، قرارداد منطقی بالا را با شواهد گزارش فعالیت ماهانه و گزارش دوره‌ای بانک تطبیق می‌دهد؛ دامنهٔ BANK است و به صنایع دیگر تعمیم داده نمی‌شود.

| مفهوم منبع | Temporal kind و basis | Report/period context |
|---|---|---|
| درآمد/هزینه گزارش‌شده برای یک ماه مستقل | `DURATION` + `STANDALONE`، اگر بازهٔ همان ماه صریح باشد | هر مقدار به دورهٔ همان جدول/ستون متصل می‌شود. |
| جریان صریحاً تجمعی از شروع سال مالی تا تاریخ پایان | `DURATION` + `YTD` در همان Fact | شروع واقعی سال مالی از منبع/تقویم معتبر همان شرکت؛ نه شروع فرضی فروردین. |
| مبلغ/تعداد/مانده در تاریخ مشخص | `INSTANT` و بدون basis | تاریخ مشاهده همان‌قدر مهم است که عنوان Metric؛ برای هر تاریخ FinancialPeriod مناسب لازم است. |
| مقایسهٔ دورهٔ قبل در یک نسخهٔ جاری | temporal kind و basis واقعی دورهٔ مقایسه‌شده + context `COMPARATIVE` | Fact به ReportVersion منتشرکننده و دورهٔ مقایسه‌ای متصل است؛ انتشار نسخه، زمان آغاز دسترس‌پذیری PIT است. |
| Forecast/Plan عددی در بخش مجاز گزارش دوره‌ای | دوره/افق مستقل مندرج در header + نقش مقدار `FORECAST` یا `PLAN` | با Actual مخلوط نمی‌شود؛ متن پیش‌بینی بدون مقدار عددی، Fact نیست. |
| «ابتدای دوره»، «پایان دوره»، یا تاریخ ناقص | دوره فقط در صورت حل تاریخ دقیق از منبع معتبر | اگر لازم باشد و حل نشود، ingestion کل گزارش متوقف/رد می‌شود؛ UNKNOWN جای period واقعی را نمی‌گیرد. |

بنابراین یک ReportVersion مجاز است Facts با چند FinancialPeriod و چند temporal role داشته باشد: برای مثال INSTANT مانده‌های پایان دوره، DURATION/YTD جریان‌های تجمعی، Facts مقایسه‌ای منتشرشده در همان نسخه و Forecastهای دارای افق مشخص. Report primary period همچنان filing metadata است و به این Facts تحمیل نمی‌شود. Standalone quarter حاصل تفاضل YTD و TTM فقط runtime-derived می‌مانند.

تطبیق با شواهد BANK، قراردادهای مصوب YTD/INSTANT، comparative و PIT را از نظر منطقی پشتیبانی می‌کند؛ اما auditهای موجود بعضی ستون‌های Parsian را فقط بر مبنای ساختار Markdown یا annotation تفسیر می‌کنند و workbook در checkout فعلی موجود نیست. نگاشت خاصِ ستون‌های مبهم به دوره یا basis تصویب نمی‌شود.

**وضعیت DB-DES-003:** PARTIAL. منطق temporal نقش‌محور و چنددوره‌ای روشن است؛ remaining gateهای §12 (به‌خصوص کاربردکنندگان و قیود اجرایی، تقویم مالی، metadata ناقص، selector و آزمون پذیرش) همچنان لازم‌اند. این تکمیل هیچ ORM، schema، migration، کد، داده یا تستی را تغییر نمی‌دهد.

## 14. Current-source and physical-parity revalidation — 2026-12-13

The following crosswalk distinguishes the retained legacy period path from the newer canonical Excel path. It does not authorize legacy schema retirement.

### Period identity and assignment

- Legacy FinancialPeriod in src/models/period.py remains Gregorian-date based and is consumed by the legacy normalized-fact/Stage 5 reader in src/forecast/queries.py.
- Legacy Report.financial_period_id remains non-nullable. src/ingestion/service.py::ingest_codal_report accepts one period_id and assigns it to every RawFinancialFact in that call. This is still inconsistent with the approved per-Fact period contract for multi-period reports.
- The canonical path is separate: CanonicalReport / CanonicalReportVersion do not impose a single period on the report; each CanonicalFinancialFact has its own period_id, and the writer resolves/creates the corresponding CanonicalFinancialPeriod.
- src/ingestion/excel/period_assignment.py requires explicit Jalali period groups, evidence references, exact coverage of owned coordinates, and rejects overlap, omissions and out-of-scope coordinates. It does not infer a period from a worksheet title or column position.
- src/ingestion/canonical_writer.py::_get_or_create_period validates Jalali components and company fiscal-calendar alignment before persistence. src/forecast/canonical_queries.py reads the canonical Jalali period identity.

### Remaining physical integrity gap

CanonicalFinancialPeriod has a unique company/temporal-type/exact-Jalali-start/end identity and basic component/order/month-length CHECK constraints. The CHECK constraints only bound month to 1–12 and day to 1–31; they do not independently enforce month-specific day limits or Jalali leap-year validity for direct SQL writes. The canonical writer validates these components in application code, but direct-SQL schema enforcement is not established by that validation alone. DURATION rows may also have NULL months_length under the current CHECK expression. The physical contract and direct-SQL acceptance need an explicit crosswalk before Task 008 can close.

### PIT and evidence boundary

The current canonical query path applies publication cutoff before quality ranking and fails closed on an equal rank/time tie; the legacy ReportVersion/forecast readers retain older selection behavior and are covered separately in the current DB-AUD-004 addendum. The existing DB-AUD-002 workbook audit is dated 2026-11-08 and records four workbooks; no workbook was opened or reinterpreted for this addendum.

**Status:** Task 008 / DB-DES-003 remains PARTIAL. Logical per-Fact period semantics and a canonical application path are present, but legacy coexistence, direct-SQL Jalali constraints, fiscal-calendar evidence, PIT consumer parity and owner-run acceptance remain open. Static source review only; no code, ORM, schema, migration, database or test was changed or run.


---

### Absorbed: DB_DES_011_FINANCIAL_PERIOD_TEMPORAL_BASIS_CONTRACT.md

> **Historical reference/status as of 2026-11-21:** Any PDF extraction implementation, test command, corpus, or pre-retirement status described here is superseded. Excel/CSV are the supported file inputs, and CODAL PDF extraction is retired. See database/reports/DB_CODAL_RETIRE_001_EXCEL_CSV_ONLY_RETIREMENT.md.

# DB-DES-011 — FinancialPeriod and Duration-Basis Temporal Contract

**Status:** ACCEPTED DESIGN DECISION — fact-level duration_basis is the canonical temporal ownership rule; implementation gates remain open; no ORM, migration, runtime code, data, or tests changed  
**Date:** 2026-11-18  
**Scope:** Jalali period identity, INSTANT/DURATION, fiscal-year boundaries, YTD versus standalone value basis, source interval classification, and Stage 5 comparability  
**Depends on:** Database Contract V1.3, DB-DES-003, DB-DES-006, DB-DES-009, DB-DES-010, DB-AUD-002, DB-AUD-013

## 1. Executive decisions proposed

This document makes the following design recommendations explicit:

1. **FinancialPeriod describes an actual time interval, not the way a value is accumulated.** Its identity is company + temporal kind + exact Jalali start and end dates.
2. **YTD versus standalone is a value-level temporal basis, not a global property of the period row.** It belongs to each duration FinancialFact (or an immutable temporal-interpretation record one-to-one with that fact). This resolves the open ambiguity in DB-DES-009.
3. **Fiscal-year boundaries are company-specific source facts.** Never assume Farvardin 1, Gregorian January 1, or a fixed 12-month calendar year.
4. **A report's publication date and report label do not define the financial period or value basis.** The source's explicit period dates and temporal meaning, or an approved company fiscal calendar, must establish them.
5. **Standalone values are source facts only when explicitly reported.** A standalone quarter computed by subtracting YTD values is runtime-derived and is not persisted as a source FinancialFact.
6. **TTM is never a FinancialPeriod source row.** It is a runtime analytical window over compatible source observations.
7. **Unknown or conflicting temporal interpretation rejects the whole ingestion unit.** No inferred period, default fiscal-year start, or guessed YTD status.

These are proposed design resolutions, not owner-approved implementation authorization.

## 2. Separate the three temporal concepts

The pipeline must not conflate:

### 2.1 Actual period interval — FinancialPeriod

The interval to which the reported value applies:
- an instant date for a stock/balance;
- a start date and end date for a flow/duration.

### 2.2 Fiscal classification — FinancialPeriod attributes

Labels that describe the company's fiscal calendar:
- fiscal year;
- fiscal quarter, when determinable;
- source interval class such as MONTH, QUARTER, SEMI_ANNUAL, NINE_MONTH, ANNUAL.

These labels do not replace the actual dates and do not establish whether the value is cumulative.

### 2.3 Value temporal basis — FinancialFact

How a DURATION value relates to the fiscal year:
- STANDALONE: value applies only to its stated actual interval;
- YTD: value is cumulative from the actual start of the company's fiscal year through the stated period end.

For INSTANT facts, duration basis is NOT_APPLICABLE. Do not store a fake FALSE/standalone value for an instant.

A possible physical representation is `duration_basis` on `financial_facts`, constrained to `STANDALONE`, `YTD`, or NULL (NULL only for INSTANT). If the same temporal semantics are bundled into a versioned interpretation object, the fact must still resolve to one unambiguous basis. Do not make it a single shared FinancialPeriod attribute.

## 3. FinancialPeriod logical identity and fields

### 3.1 Required logical fields

- `period_id`
- `company_id`
- `temporal_kind`: INSTANT or DURATION
- `start_year_jalali`, `start_month_jalali`, `start_day_jalali`
- `end_year_jalali`, `end_month_jalali`, `end_day_jalali`
- `period_type`: controlled source interval class, when known
- `fiscal_year`: company fiscal-year label, when established
- `fiscal_quarter`: 1–4 when established, otherwise NULL
- `months_length`: calendar-month span for a DURATION interval when it can be determined exactly; zero for INSTANT

### 3.2 Identity

Unique logical identity:

`(company_id, temporal_kind, start_jalali_date, end_jalali_date)`

Consequences:
- Two reports that refer to the same company and exact interval reuse the same logical period, even if their report labels differ.
- Fiscal labels and period_type are validated descriptive attributes, not identity substitutes.
- If the same exact interval is assigned conflicting fiscal classifications, do not silently create a second period; resolve the fiscal-calendar/source conflict or reject ingestion.
- An INSTANT has start = end.
- A DURATION has start <= end and, for a genuine duration, start < end.

### 3.3 Jalali date validation

Store Jalali components as integers. Validate month/day ranges and leap-year correctness in deterministic domain code. Do not convert to Gregorian merely to make SQL Date the authoritative representation. Gregorian helper values, if ever needed by an external library, are derived/transient and must not become the source of truth.

Sort by the tuple of Jalali components (year, month, day), not by period_id, insertion order, Gregorian conversion, or fiscal-quarter label.

## 4. INSTANT versus DURATION

### INSTANT
Use for balances and other values measured at one point in time:
- start date equals end date;
- months_length = 0;
- duration_basis = NULL / NOT_APPLICABLE;
- no YTD concept;
- period_type may be INSTANT (or an explicitly controlled point-in-time class), but must not pretend the value is a month/quarter flow.

Examples: closing cash balance, total equity at a reporting date, deposits outstanding at period end.

### DURATION
Use for flows accumulated or measured over an interval:
- start date is earlier than or equal to end date; for non-zero reporting spans it is strictly earlier;
- months_length is positive when the interval is an exact whole-calendar-month span;
- duration_basis must be explicitly STANDALONE or YTD for metrics whose semantics require this distinction;
- YTD interval must start on the actual fiscal-year start date and end on the reported end date;
- STANDALONE interval must use its actual source start and end dates and must not be assumed to begin at the fiscal-year start.

Examples: revenue over a month, net profit over a quarter, cumulative operating income from fiscal-year start to the reporting date.

If a source interval is not an exact whole-month span, preserve its exact Jalali dates. Do not fabricate months_length by dividing day count by 30. In that case, months_length may be NULL (recommended) unless the existing approved contract requires a stricter interval class; comparability must then use exact dates or an explicit interval-class rule. This point must be reconciled with DB-DES-003 before schema implementation.

## 5. Fiscal year and quarter rules

- `fiscal_year` is the label of the company's fiscal year, not necessarily the Jalali year of the period end.
- A fiscal-year start date must come from an authoritative company/report source or an approved company fiscal-calendar record.
- The first fiscal month may be any Jalali month; never default to month 1.
- A fiscal quarter is assigned only when the actual interval and approved company fiscal calendar establish it.
- A YTD value is cumulative from the exact fiscal-year start date, not from a guessed calendar-year start.
- A standalone Q2 interval is the actual interval covered by Q2 only; it is not the six-month YTD interval.
- The annual fiscal interval may be represented as YTD when the source reports the cumulative full fiscal year. Its duration basis remains explicit even though it spans the full fiscal year.
- Fiscal year/quarter labels alone cannot establish exact start/end dates. If dates are absent, derive them only from a previously approved fiscal calendar with deterministic coverage; otherwise reject.

## 6. Period type and months_length

`period_type` describes the source interval class, not report publication cadence. Controlled examples:
- MONTH
- QUARTER
- SEMI_ANNUAL
- NINE_MONTH
- ANNUAL
- INSTANT

Do not use TTM as a source period type. TTM is a runtime analytical window.

`months_length`:
- INSTANT = 0;
- DURATION = exact number of calendar months only when supported by the actual Jalali interval and company fiscal calendar;
- never infer it from day count / 30;
- if the interval is not an exact whole-month span, use NULL and compare by exact interval or an approved interval class rather than inventing a month count.

The existing DB-DES-009 proposal currently says DURATION months_length > 0. This should be refined to permit NULL for non-whole-month intervals, or the domain may explicitly reject such intervals if V1 source evidence proves they cannot occur. Do not choose the restrictive option without examining real reports.

## 7. YTD / standalone interpretation rules

### 7.1 Explicit source semantics take precedence

Determine basis from:
1. explicit header/column temporal axis or report label that has been semantically approved;
2. explicit source description and exact date interval;
3. an approved company/report-family temporal rule with unambiguous coverage.

Publication date, report title alone, fiscal_quarter alone, or period_type alone is insufficient.

### 7.2 No implicit arithmetic conversion at ingestion

- A source-reported YTD value is stored as YTD.
- A source-reported standalone value is stored as STANDALONE.
- A standalone quarter calculated as current YTD minus prior YTD is a runtime-derived value, not a source FinancialFact.
- Such subtraction is allowed only when fiscal year, metric, dimension set, unit/basis, report-version compatibility and temporal boundaries are all compatible.
- If the current and prior cumulative versions do not form a valid chain, the derived standalone interval is unavailable.
- No calculated standalone amount is written to FinancialFact or another persistent derived table.

### 7.3 Monthly activity reports

Monthly reports commonly represent a month-specific amount, but the pipeline must not assume this universally. Each report family/column mapping must explicitly declare STANDALONE or YTD. A monthly report that explicitly provides cumulative values is stored as YTD with its true fiscal-year-to-date interval.

### 7.4 Instant facts

YTD is inapplicable to INSTANT. A balance at a date is a point-in-time observation, not a cumulative duration.

## 8. Stage 5 temporal comparability

Stage 5 must query and compare temporal shapes explicitly.

### 8.1 Flow metrics

For REVENUE, OPERATING_PROFIT, NET_PROFIT and other DURATION metrics:
- select only approved temporal basis for the metric/binding;
- margin numerator and denominator must share the same exact period interval, duration_basis, fiscal-year identity where relevant, unit/basis compatibility and dimension selector;
- historical growth compares standalone intervals of comparable length and fiscal position, unless a separately versioned transformation is approved;
- YTD observations must never be compared directly to standalone quarters;
- if only YTD source values exist, a compatible runtime standalone derivation may be used only under §7.2; otherwise historical growth input is unavailable.

### 8.2 Stock metrics

For TOTAL_EQUITY and other stock metrics:
- require INSTANT;
- closing value is latest PIT-eligible instant at or before the selected reference date;
- opening value is the nearest earlier PIT-eligible instant under the same metric and dimension selector;
- no duration fact may substitute for a stock fact.

### 8.3 Non-calendar fiscal years

Comparability is based on fiscal-year identity and actual Jalali boundaries, not calendar-year labels. Q1 of a fiscal year beginning in Mehr is not comparable to Q1 of a company whose fiscal year begins in Farvardin merely because both are called Q1. For a single company, compare equivalent fiscal intervals within that company's approved calendar.

### 8.4 TTM

TTM is a runtime window, not a persisted period or source fact. It may be computed only from a complete, non-overlapping chain of compatible standalone durations (or through an explicitly approved deterministic conversion from cumulative values). Missing intervals, overlap, inconsistent fiscal boundaries or incompatible dimensions make TTM unavailable.

## 9. Ingestion acceptance and fail-closed cases

Reject the whole report ingestion unit if any in-scope fact has:
- missing or ambiguous actual Jalali start/end dates;
- unknown INSTANT/DURATION kind;
- a stock metric mapped to DURATION or a flow metric mapped to INSTANT;
- unknown YTD/standalone basis where the metric requires it;
- YTD dates that do not start at the approved fiscal-year boundary;
- conflicting fiscal-year/quarter assignments;
- period_type or months_length inferred from report publication date or guessed day arithmetic;
- conflicting duplicate facts whose only distinction is an unapproved temporal qualifier.

Do not create a placeholder FinancialPeriod or a NULL fact to hide a temporal interpretation failure. Explicit source-reported NULL is distinct and follows DB-DES-009 value-state rules.

## 10. Required refinements to DB-DES-009 and DB-DES-010

Before ORM/migration:
1. Keep `is_ytd` out of FinancialPeriod; represent `duration_basis` on FinancialFact.
2. Add `INSTANT` as a controlled period kind/class or otherwise represent it explicitly; do not classify instant rows as MONTH/QUARTER.
3. Make `months_length` zero for INSTANT, exact positive whole-month count for aligned DURATION, and NULL for irregular intervals unless owner-approved source evidence justifies rejection.
4. Remove TTM from source-period catalog; runtime-only.
5. Add explicit temporal basis to Stage 5 metric bindings and query identity/selection.
6. Keep exact Jalali dates authoritative and company fiscal-calendar boundaries explicit.
7. DB-DES-003, DB-DES-009 and DB-DES-010 have been amended to the same fact-level ownership rule; Architecture V1.3 has also been amended in the coordinated documentation update.

## 11. Remaining technical gates

The following are implementation questions, not requests for owner decision:
- whether irregular non-whole-month DURATION intervals occur in V1 reports; if none, schema may require months_length > 0 for all DURATION;
- which exact source fields/approved fiscal-calendar records establish company fiscal-year start and fiscal quarter;
- verify that `duration_basis` is a NOT NULL constrained field for applicable DURATION facts and NULL only for INSTANT facts (with metric-specific applicability checks).

**Resolved:** use a `duration_basis` field on FinancialFact. This is value semantics, is queried frequently, and must not be global to a period shared by different metric interpretations.

## 12. Implementation gates

No ORM or migration work should begin until:
- source evidence and fiscal-calendar gates below are closed;
- Migration 9 lineage is resolved;
- company fiscal-year boundary source is identified for each report family;
- the current real workbook samples are checked for explicit YTD/standalone headers and exact period dates;
- a later-period workbook is used to validate that temporal headers/bindings remain stable;
- adversarial tests are specified for non-calendar fiscal years, YTD vs standalone, Q4/full-year, missing periods, and PIT restatements.

Owner runs tests locally; no test result is claimed by this design document.

## 13. Status

DB-DES-011 records the accepted fact-level temporal ownership rule and its remaining implementation gates. It does not authorize code, ORM, migration, data mutation, PDF retirement, or legacy table deletion. All existing schemas and rows remain unchanged.



---

### Absorbed: DB_DES_012_COMPANY_FISCAL_YEAR_LOGICAL_MODEL.md

> **Historical reference/status as of 2026-11-21:** Any PDF extraction implementation, test command, corpus, or pre-retirement status described here is superseded. Excel/CSV are the supported file inputs, and CODAL PDF extraction is retired. See database/reports/DB_CODAL_RETIRE_001_EXCEL_CSV_ONLY_RETIREMENT.md.

# DB-DES-012 — Company Fiscal Year Logical Model

**Status:** LOGICAL DESIGN PROPOSAL — recommended model defined; source and migration gates remain open  
**Date:** 2026-11-18  
**Mode:** Documentation only. No ORM, migration, runtime code, database, workbook, or test changes.  
**Depends on:** Architecture V1.3, DB-DES-003, DB-DES-009, DB-DES-011, DB-AUD-002, DB-AUD-016, DB-AUD-017

## 1. Decision summary

Use **one explicit record for each actual fiscal-year interval of a company**, with exact Jalali start and end dates and evidence-backed approval. Do not model the authoritative calendar as a single mutable company field such as Company.fiscal_year_end, and do not assume that one recurring month/day rule covers every historical year.

A fiscal-year change is represented by new actual fiscal-year intervals, including an explicitly evidenced short/long transition year where applicable. Previously approved fiscal-year records are not silently rewritten.

This is a logical target, not an ORM or migration instruction. Migration 9 and source evidence remain implementation gates.

## 2. Why one record per actual fiscal year

The evidence audit DB-AUD-017 found:
- one owner-confirmed company-specific example (Bank Saderat) with a Farvardin-to-Esfand year;
- several workbooks with explicit YTD wording but no printed fiscal-year start date;
- a workbook with unresolved issuer identity;
- no evidence sufficient to establish one universal pattern or a full history of company fiscal-year changes.

A reusable rule such as “month 1 through month 12” would encode assumptions not supported for every company/year. A single current fiscal_year_end value cannot explain historical years or transition years. Actual fiscal-year instances are therefore the smallest reliable source of truth.

## 3. Logical entities

### 3.1 CompanyFiscalYear

One record represents one actual fiscal year for one verified company.

Required logical attributes:
- stable fiscal-year record identity;
- company_id;
- source/company fiscal-year label (fiscal_year_label), preserved as a label and not used as a substitute for dates;
- exact start_jalali_year, start_jalali_month, start_jalali_day;
- exact end_jalali_year, end_jalali_month, end_jalali_day;
- approval state (at minimum: candidate/unverified versus approved);
- source/evidence linkage;
- recorded/approved timestamp.

Optional operational attributes:
- supersedes_fiscal_year_id for an explicit correction/replacement of a previously registered boundary;
- concise correction reason;
- source-issued fiscal-year label when it differs from the application's canonical label.

The logical identity is the company plus the exact start and end Jalali dates. The label is descriptive and may be retained for source matching. Do not use only the Jalali end year as the unique identity.

### 3.2 Fiscal-year evidence

A fiscal-year record must have at least one attributable evidence item before approval. Evidence may include:
- official CODAL report/disclosure;
- official company notice/resolution about the fiscal year or its change;
- owner-confirmed company-specific calendar, tied to a reviewed source.

Logical evidence attributes:
- evidence type;
- source system and source reference (e.g. CODAL tracking identifier where available);
- source URL/reference;
- source publication/effective date where available;
- source artifact fingerprint when the exact source artifact was reviewed;
- verification/approval state and timestamp.

One fiscal-year record may have multiple evidence items. Do not archive the workbook or PDF merely to retain evidence linkage; keep source references and integrity metadata according to the existing artifact policy. If a source is an existing ReportVersion, link it where the final physical model can do so without forcing every notice into the financial-report entity.

### 3.3 Relationship to FinancialPeriod

FinancialPeriod continues to represent the actual interval described by a particular source value. It may resolve to one CompanyFiscalYear when the company and actual dates fit that fiscal year.

Recommended relationship:
- FinancialPeriod has an optional reference to the approved CompanyFiscalYear record during transition/legacy compatibility.
- A FinancialPeriod used to assert duration_basis=YTD must resolve to an approved fiscal-year record.
- A period assigned a fiscal_year or fiscal_quarter must be consistent with the referenced approved fiscal-year record and the source evidence.
- A duration interval classified as a quarter/month must be contained within the relevant fiscal-year interval. An interval that crosses a fiscal-year boundary is not forced into one year; it requires an explicit supported classification or rejection.
- INSTANT observations can be classified against the fiscal year containing their observation date when needed, but the balance date itself remains the period identity.

The final FK shape and whether a direct FK or deterministic service resolution is used are physical design questions for the later ORM proposal. The approved calendar record used for interpretation must nevertheless be identifiable and auditable.

## 4. Immutability, corrections, and fiscal-year changes

Distinguish three cases:

1. **Normal next fiscal year:** create a new CompanyFiscalYear record with its exact dates and evidence. Do not copy dates by adding 12 months unless the source/approved calendar establishes them.
2. **Actual company fiscal-year change:** create an explicitly bounded transition fiscal year, which may be shorter or longer than 12 months, followed by the new fiscal-year sequence. Preserve all prior years unchanged.
3. **Correction of a previously registered boundary:** do not update the approved record in place. Create a replacement/superseding record, retain the previous record and its evidence, and make the correction reason and source publication/effective date traceable.

Approval is company-specific and interval-specific. Approval for one company or one fiscal year does not authorize another company or another year.

A repeated pattern may be used as a validation expectation only after multiple actual years have been evidenced. It must not silently generate missing historical or future fiscal-year records.

## 5. Deterministic assignment and validation

- A company must be resolved and verified before assigning a fiscal-year record.
- The fiscal-year start and end must be exact valid Jalali dates, with start <= end.
- Overlapping approved fiscal years for the same company are prohibited unless a separately approved exceptional model explicitly represents the overlap; V1 should reject such a conflict.
- Gaps between consecutive fiscal years are not automatically filled. A gap requires source reconciliation; it may represent missing evidence or a genuine transition.
- A short/long year is valid only when explicitly supported by evidence.
- fiscal_year_label does not determine exact dates. Preserve the source label and do not infer boundaries from the label.
- A fiscal quarter is assigned only when exact dates and the approved company calendar establish it. Do not assume that every fiscal year can be divided into four equal three-month quarters, especially in a transition year.
- YTD is valid only if the FinancialFact is DURATION, its source semantics establish accumulation, and its actual start date equals the approved fiscal-year start date.
- STANDALONE must retain the actual source start/end dates and must not be rewritten to begin at the fiscal-year start.
- A conflict between an approved calendar and explicit report dates blocks the report; do not silently alter the calendar or the fact.
- If issuer identity, calendar evidence, or date boundaries are unresolved, fiscal classification remains unresolved and the all-or-nothing report admission rule applies.

## 6. Why not store only a recurring fiscal-calendar rule?

A recurring rule (e.g. start month/day and end month/day) may be useful as a derived validation profile after multiple actual years have been evidenced. It is not sufficient as the authoritative historical record because:
- the company may change its year-end;
- the change may create a short or long transition year;
- a one-off extension or shortened year may be approved;
- historical reports may require a corrected boundary with a traceable publication/effective date;
- the company may have gaps in source evidence.

V1 should store actual fiscal-year instances first. A separate recurring calendar-definition/version entity is deferred unless real source requirements prove it necessary.

## 7. Legacy compatibility and migration restrictions

- Company.fiscal_year_end is a legacy scalar and is not authoritative for historical assignment. Keep it unchanged until all readers/writers and existing values have been audited.
- Existing FinancialPeriod.start_date / end_date SQL Date values must not be assumed to be Jalali or Gregorian equivalents of Jalali values. No bulk conversion is authorized.
- Existing fiscal_year / fiscal_quarter labels must not be treated as verified calendar records without source evidence.
- Do not backfill CompanyFiscalYear rows from publication dates, report titles, a guessed Farvardin start, or the current fiscal_year_end scalar.
- Resolve Migration 9 lineage and inspect all target databases before drafting a migration.
- Legacy RawFinancialFact and normalized/derived tables remain outside this design and must not be deleted or repurposed.

## 8. Worked examples

### Example A — approved ordinary fiscal year

For the owner-confirmed Bank Saderat sample, a record may be registered for the exact approved fiscal year beginning ۱۴۰۳/۰۱/۰۱ and ending at the end of Esfand ۱۴۰۳. The evidence and owner confirmation must be linked. This record does not create a default for other companies.

### Example B — unknown start date

A monthly report says “از ابتدای سال مالی تا تاریخ ۱۴۰۵/۰۷/۳۰” but no approved CompanyFiscalYear covers that company and year. The pipeline cannot create a YTD FinancialFact with an invented start date. It must request/resolve evidence or reject the report.

### Example C — fiscal-year change

A company formally changes its year-end and the transition period runs for fewer or more than twelve months. Register the exact transition interval from the official notice and statements. Keep the preceding fiscal year unchanged. Assign quarter labels only if the source/calendar explicitly supports them.

## 9. Remaining gates before physical schema

1. Capture and retain the official source supporting the owner-confirmed Bank Saderat ۱۴۰۳ fiscal-year interval.
2. If a non-Farvardin company is in the V1 target population, obtain an issuer-verified sample and its authoritative fiscal-year source. Do not widen the audit to all listed companies without a defined V1 company set.
3. Identify the CODAL source fields/notice types and official company documents that can reliably evidence a fiscal-year change.
4. Resolve Migration 9 and legacy date semantics.
5. Decide whether approved fiscal-year corrections require PIT-effective version selection in addition to immutable superseding records; the default is to preserve source publication/effective dates and never retroactively rewrite prior analytical results without an explicit version rule.

## 10. Outcome

**Recommended logical model:** CompanyFiscalYear actual interval records + attributable evidence; immutable after approval; explicit superseding corrections; explicit transition fiscal years; optional FinancialPeriod relationship resolved under company/date consistency.

This design is sufficient to guide the later physical schema proposal, but not to start ORM/migration work. The source-evidence and Migration 9 gates above remain open.

No ORM, migration, runtime code, database row, workbook, or test was changed.


## 11. Owner clarification amendment — strict twelve-month fiscal year (2026-11-18)

The owner clarified the domain invariant: **every fiscal year is exactly twelve Jalali calendar months**. This amendment supersedes conflicting wording in Sections 1, 2, 4, 5, 6, 8, and 9 that allowed short/long transition years.

### Binding V1 rules

1. Every CompanyFiscalYear must span exactly twelve consecutive Jalali calendar months. This is not a fixed 365-day rule; actual day count can differ because of the Jalali leap-year cycle and month lengths.
2. The start month/day may be company-specific; Farvardin 1 is not a universal default.
3. No short or long transition fiscal-year record is permitted in V1.
4. A normal next year must follow the approved annual sequence without a gap or overlap. Its exact dates must be evidenced or deterministically established by an already approved company-specific rule.
5. If an official fiscal-year change appears to require a short/long interval, a gap, or an overlap, do not manufacture a transition record or silently rebase prior years. Mark the calendar/report unresolved and fail closed until an explicit owner-approved policy resolves the case.
6. Corrections to a previously approved boundary remain auditable and must not silently rewrite historical facts.
7. YTD assignment remains fact-level: the DURATION fact's actual start date must equal the approved Company's fiscal-year start, and source semantics must establish cumulative measurement.

### Fiscal-year change implication

A change in closing month cannot automatically be bridged while preserving both (a) twelve months in every fiscal year and (b) a continuous, non-overlapping annual sequence. Therefore, V1 does not implement automatic fiscal-year-boundary changes. It records only fully evidenced twelve-month fiscal-year intervals and rejects unresolved changes. If a real target-company case requires a different treatment, that is a separate policy decision; the system must not infer it.

**Status:** The twelve-month invariant is accepted owner input and binding for the V1 logical design. This amendment changes documentation only; no ORM, migration, code, database, or tests changed.

## 12. Owner decision amendment — collect only fiscal-year start month (2026-11-18)
The owner simplified the V1 requirement: **the user supplies only the Jalali month in which the company's fiscal year begins.** The application must not ask the user to provide a start day, end date, or a separate record for every fiscal year.

### Binding V1 model

1. Store one company-level setting, logically named `fiscal_year_start_month`, with a valid Jalali month value from 1 through 12.
2. The fiscal year begins on day 1 of that month. Its end is the final day of the month immediately preceding the next occurrence of the start month, so every fiscal year is exactly twelve consecutive Jalali calendar months.
3. Example: if the start month is Dey (10), a fiscal year ending in Azar 1404 runs from 1403/10/01 through 1404/09/30. This is a twelve-month interval.
4. Ask the user for the start month when a company's setting is unknown. Do not infer it from report titles, publication dates, CODAL metadata, prior-year labels, or incomplete workbook clues.
5. Once the month is known, derive the exact Jalali start/end dates needed for each report period. Preserve any fiscal-year label explicitly supplied by the source; do not use the label alone to override the calculated dates.
6. A report whose explicit dates conflict with the company's configured start month must be stopped and presented to the user for clarification. Do not silently change the company setting or force the report into a different year.
7. This is a V1 simplification. Do not introduce per-year evidence records, approval workflows, transition-year machinery, calendar-history entities, or automatic discovery unless a concrete requirement later demonstrates they are necessary.

### Supersession

This owner decision supersedes the per-actual-year evidence-backed entity, mandatory evidence gates, historical interval workflow, and transition-year machinery proposed in Sections 1–10 above wherever they conflict. The strict twelve-month invariant in Section 11 remains in force and is naturally satisfied by this month-based rule.

**Implementation boundary:** this amendment records the logical requirement only. It does not authorize ORM, migration, runtime code, or database changes. Migration 9 and legacy date semantics remain separate implementation prerequisites.



## Absorbed source reports — ingestion atomicity and PIT testing

The following complete contracts and test reconciliations are consolidated here. Historical test results remain scoped to their exact revision and owner execution; current Task status is determined only by the Master Packet.


---

### Absorbed: DB_DES_005_INGESTION_ATOMICITY_CONTRACT.md

> **HISTORICAL / SUPERSEDED — 2026-11-21:** PDF-path observations and plans in this document describe the retired implementation and do not define current support or acceptance. File inputs are Excel/CSV only. See database/reports/DB_CODAL_RETIRE_001_EXCEL_CSV_ONLY_RETIREMENT.md.

# DB-DES-005 — قرارداد IngestionRun، تراکنش و Atomicity

**تاریخ:** 2026-11-15  
**وضعیت:** قرارداد منطقی اولیه — PARTIAL تا زمان تطبیق کامل با سرویس‌ها، مدل audit و تست‌ها  
**دامنه:** مرز پردازش یک واحد ورودی، ثبت audit، اعتبارسنجی، persistence اتمیک، idempotency، retry و failure handling برای CODAL، Market، FX و ورودی‌های آتی Share/CorporateAction.

## 1. هدف و اصل حاکم

هر واحد ورودی یا به‌طور کامل پذیرفته و ثبت می‌شود یا هیچ canonical write از آن باقی نمی‌ماند. ثبت سابقهٔ شکست در IngestionRun مجاز و مطلوب است، اما رکورد شکست‌خورده نباید بخشی از دادهٔ تحلیلی/Canonical شود.

سه لایه جدا هستند:
1. Acquisition/parsing: خواندن فایل یا feed و ساخت DTO؛ بدون نوشتن canonical.
2. Validation/admission: احراز هویت منبع، پروفایل، شرکت، صنعت، تاریخ، واحد، مقدار، کلید منطقی و duplicate/conflict.
3. Persistence transaction: ثبت تمام رکوردهای پذیرفته‌شدهٔ همان واحد به‌همراه وضعیت نهایی موفق IngestionRun در یک transaction.

## 2. تعریف Ingestion Unit و مرز اتمیک

Ingestion Unit یک بستهٔ ورودی مستقل و قابل‌شناسایی است که یک اجرای ingestion آن را پردازش می‌کند. در V1:
- یک فایل CSV/XLSX با یک source/feed profile و یک هدف ingestion، یک واحد است.
- یک پاسخ کامل API/feed snapshot که به‌عنوان یک batch دریافت شده، یک واحد است.
- برای CODAL، یک ReportVersion به‌همراه تمام FinancialFactهای متعلق به همان نسخه، یک واحد است.
- اگر ورودی عمداً به چند بستهٔ مستقل تقسیم شود، هر بسته باید پیش از ingestion هویت مستقل، محدودهٔ روشن و امکان پذیرش مستقل داشته باشد؛ تقسیم پس از مشاهدهٔ خطا برای دور زدن رد کل بسته مجاز نیست.
- یک فایل شامل چند شرکت یا چند تاریخ همچنان یک واحد است، مگر استاندارد Feed صریحاً آن را به چند batch مستقل تعریف کرده باشد.

مرز اتمیک بر اساس نوع فایل، تعداد ردیف یا اندازهٔ batch تغییر نمی‌کند. transactionهای قطعه‌ای که بخشی از یک واحد را commit کنند در V1 مجاز نیستند.

## 3. چرخهٔ عمر IngestionRun

وضعیت‌های منطقی V1:
- STARTED: واحد ورودی برای پردازش ثبت شده است.
- COMPLETED: کل واحد با موفقیت commit شده است؛ ممکن است شامل رکوردهای جدید، duplicateهای بی‌تغییر یا موارد صریحاً خارج از دامنه باشد.
- FAILED: واحد رد شده یا persistence آن rollback شده است؛ canonical write از آن واحد باقی نمانده است.

چرخهٔ مجاز: STARTED → COMPLETED یا STARTED → FAILED. وضعیت نهایی terminal است. یک Run تکمیل‌شده یا شکست‌خورده دوباره باز و بازنویسی نمی‌شود؛ retry یک Run جدید با ارجاع به همان source identity/fingerprint است.

### 3.1 حداقل فیلدهای audit

IngestionRun باید حداقل اطلاعات عملیاتی زیر را نگهداری کند، مشروط به وجود در مدل/نیاز اجرایی:
- شناسهٔ پایدار Run؛
- source/feed و نوع ingestion؛
- زمان شروع و پایان پردازش؛
- status؛
- تعداد رکوردهای کشف‌شده، پذیرفته‌شده/درج‌شده، بدون تغییر به‌علت duplicate، ردشده و در صورت کاربرد به‌روزشده؛
- خلاصهٔ خطاها و هشدارهای قابل‌اقدام؛
- شناسه یا fingerprint ورودی و نسخهٔ پروفایل/adapter/استاندارد، در حدی که برای idempotency و بازتولید مسیر لازم باشد.

این فیلدها audit عملیاتی‌اند؛ جایگزین source publication/availability time، تاریخ اقتصادی، تاریخ اثر، ReportVersion یا provenance هر دامنه نمی‌شوند.

### 3.2 محدودیت محتوای audit

- فایل خام، محتوای کامل ردیف‌ها، مقادیر مالی خام، payloadهای حجیم یا خروجی محاسباتی در error log کپی نمی‌شوند.
- خطا باید با شمارهٔ ردیف/شناسهٔ موقت، نوع خطا و توضیح کوتاه قابل اقدام ثبت شود؛ نگهداری locator دقیق دائمی الزام نیست.
- پیام exception نباید ناخواسته secrets، credential، مسیر خصوصی یا payload کامل منبع را وارد log کند.
- IngestionRun آرشیو منبع یا جایگزین provenance canonical نیست.

## 4. ترتیب اجرای استاندارد

1. ایجاد Run با status=STARTED و ثبت حداقل source identity؛ ثبت audit شروع باید مستقل و پایدار باشد.
2. خواندن کامل واحد ورودی و parse به DTOهای موقت؛ هیچ canonical write انجام نمی‌شود.
3. اعتبارسنجی ساختاری و معنایی کل واحد، شامل company/industry/source resolution، تقویم، units/basis، required fields، numeric range، logical identity و duplicate/conflict.
4. اگر هر خطای سخت یا ابهام حل‌نشده وجود داشت، کل واحد رد می‌شود؛ Run در transaction مستقل به FAILED می‌رود و canonical write انجام نمی‌شود.
5. در صورت عبور کامل validation، یک transaction واحد برای همهٔ canonical writes باز می‌شود.
6. uniqueness و FKهای دیتابیس در برابر race/concurrency مرجع نهایی‌اند؛ conflict constraint باید transaction را fail کند.
7. تغییرات canonical و تغییر status همان Run به COMPLETED در همان transaction commit می‌شوند.
8. اگر هر write، constraint، FK یا commit شکست خورد، کل transaction rollback می‌شود. سپس status همان Run در یک transaction مستقل به FAILED تغییر می‌کند و خلاصهٔ خطا ثبت می‌شود.

ممنوع: commit درون حلقهٔ رکوردها، ذخیرهٔ بخشی از batch، ثبت ReportVersion بدون تمام facts مربوط، یا اعلام COMPLETED پیش از commit قطعی.

اگر ثبت STARTED ممکن نباشد، persistence آغاز نمی‌شود. اگر ثبت audit شکست پس از rollback نیز ممکن نباشد، خطا باید به caller بازگردد؛ سیستم نباید موفقیت یا شکست auditنشده را به‌عنوان نتیجهٔ ثبت‌شده گزارش کند.

## 5. Validation و رفتار خطا

### 5.1 Hard admission / persistence failure

نمونه‌ها:
- source/feed profile ناشناخته یا ناسازگار؛
- شرکت/صنعت نامعلوم یا چندمعنا؛
- تاریخ، تقویم، واحد، scale یا basis نامشخص؛
- فیلد الزامی خالی یا مقدار عددی نامعتبر/خارج از signed 64-bit؛
- mapping یا Metric مبهم؛
- تضاد دو ردیف با یک logical identity؛
- تعارض با رکورد قبلی بدون revision/preference rule مصوب؛
- شکست FK، unique/check constraint یا transaction.

هر مورد بالا کل Ingestion Unit را FAILED می‌کند. skip کردن ردیف نامعتبر و commit بقیه مجاز نیست.

### 5.2 موارد صریحاً خارج از دامنه

فقط موردی که استاندارد نسخه‌دار آن را به‌صراحت out-of-scope اعلام کرده می‌تواند بدون canonical persistence کنار گذاشته شود. تعداد آن در audit ثبت می‌شود. مورد unknown یا ambiguous را نمی‌توان به‌عنوان out-of-scope پنهان کرد.

### 5.3 Warning

هشدار غیرمسدودکننده فقط وقتی مجاز است که استاندارد مصوب اجازهٔ پذیرش آن وضعیت را بدهد و معنای canonical داده تغییر نکند. هشدار نمی‌تواند جایگزین مقدار اجباری، publication time اجباری برای PIT یا mapping حل‌نشده شود.

## 6. Idempotency، duplicate و conflict

### 6.1 تعریف replay یکسان

تکرار همان source artifact/revision با همان source/feed profile و همان نسخهٔ mapping/extraction استاندارد باید نتیجهٔ canonical یکسان بدهد و رکورد canonical تازه نسازد.

Fingerprint فایل به‌تنهایی هویت revision اقتصادی نیست؛ باید همراه source identity، نوع feed، شرکت/دامنهٔ هدف و نسخهٔ قرارداد/استاندارد لازم تفسیر شود.

### 6.2 Duplicateهای داخل batch

- دو ورودی با logical identity یکسان و payload canonical یکسان، duplicate محسوب می‌شوند و حداکثر یک رکورد canonical تولید می‌کنند؛ تعداد duplicateها در audit ثبت می‌شود.
- دو ورودی با logical identity یکسان و payload متفاوت، conflict است و کل واحد را رد می‌کند.
- برابری numeric به‌تنهایی هویت دو رکورد را تعیین نمی‌کند؛ logical identity و dimensions مصوب ملاک‌اند.

### 6.3 برخورد با رکورد موجود

- اگر همان source revision و همان canonical payload قبلاً ثبت شده باشد، replay بدون تغییر canonical موفق و idempotent است.
- اگر logical identity یکسان ولی payload متفاوت باشد، overwrite خودکار ممنوع است.
- جایگزینی فقط با source revision صریح، publication/availability metadata معتبر و قاعدهٔ version/supersession مصوب همان دامنه مجاز است.
- در نبود revision identity یا تقدم منبع مصوب، conflict موجب رد کل واحد می‌شود.
- last-write-wins، جمع‌زدن مقادیر، انتخاب بر اساس ترتیب ردیف/فایل یا زمان ingestion ممنوع است.

برای MarketDaily و FXRate، قرارداد منبع و revision باید پیش از پذیرش چندمنبعی/اصلاح خودکار تکمیل شود. برای CODAL، ReportVersion جدید و facts وابسته باید در یک transaction ثبت شوند؛ ReportVersion موجود immutable است.

## 7. Retry و هم‌زمانی

- Retry پس از FAILED یک Run جدید است؛ Run قبلی برای audit حفظ می‌شود.
- Retry همان ورودی باید idempotent باشد.
- retry خودکار برای validation failure، unknown mapping یا conflict مجاز نیست؛ ابتدا علت باید اصلاح یا revision rule مصوب شود.
- خطاهای گذرای infrastructure می‌توانند با backoff در لایهٔ orchestration retry شوند، اما هر تلاش باید audit قابل‌ردیابی داشته باشد.
- اجرای هم‌زمان دو Run برای یک logical identity نباید دو رکورد canonical بسازد؛ unique constraint/index دیتابیس لازم است.
- اگر دو transaction هم‌زمان روی یک هویت رقابت کنند، یکی ممکن است با unique conflict شکست بخورد؛ پس از rollback، orchestration می‌تواند وجود رکورد canonical معادل را بررسی کند و فقط در صورت اثبات برابری کامل و همان revision، نتیجه را به‌عنوان replay بی‌تغییر طبقه‌بندی کند.
- هیچ راهکار application-level جایگزین constraint پایدار دیتابیس نیست.

## 8. Transaction ownership و مرز Session

- یک لایهٔ service/use-case مالک transaction هر Ingestion Unit است.
- adapter فقط parse می‌کند و transaction یا commit ندارد.
- helperهای repository/identity فقط query یا stage write انجام می‌دهند و حق commit مستقل ندارند.
- در یک واحد ingestion، transaction boundary تو‌در‌تو یا commit ضمنی در helperها ممنوع است.
- مالک transaction باید با caller contract روشن کند که Session از قبل transaction فعال دارد یا خیر؛ nested transaction/savepoint نباید به‌عنوان commit مستقل واحد تلقی شود.
- در صورت استفادهٔ مجدد از Session، پس از rollback باید وضعیت Session پاک/قابل استفادهٔ مجدد باشد و audit FAILED در transaction سالم جداگانه ثبت شود.

جزئیات API/ORM و پیاده‌سازی این قواعد در Task تطبیق سرویس و migration تعیین می‌شود؛ این سند نام فیزیکی ستون یا روش SQLAlchemy خاصی را تحمیل نمی‌کند.

## 9. دامنهٔ اتمیک به تفکیک خانوادهٔ داده

| خانواده | مجموعه‌ای که باید با هم commit شود |
|---|---|
| CODAL | ReportVersion + تمام FinancialFactهای پذیرفته‌شده و provenanceهای وابسته + وضعیت COMPLETED همان Run |
| Market | تمام MarketDailyهای همان source/feed batch + وضعیت COMPLETED Run |
| FX | تمام FXRateهای همان batch + وضعیت COMPLETED Run |
| Share | تمام ShareCountHistoryهای همان batch + وضعیت COMPLETED Run |
| CorporateAction | تمام رویدادهای همان batch + وضعیت COMPLETED Run |

رکوردهای audit شکست خارج از transaction canonical ثبت می‌شوند تا پس از rollback باقی بمانند. اگر یک واحد چند خانواده را عمداً با هم حمل کند، تا وقتی قرارداد منبع و orchestration جداسازی مستقل را مجاز نکرده، کل واحد یک transaction دارد.

## 10. Counts و وضعیت نتیجه

تعریف counts باید در همهٔ ingestion resultها سازگار باشد:
- records_found: تعداد ردیف/مشاهده‌هایی که parser از واحد منبع تشخیص داده است.
- records_inserted: تعداد رکوردهای canonical جدیدی که commit شده‌اند.
- records_updated: فقط تعداد replacementهای revisionدار و صریح که با قرارداد همان دامنه مجاز و commit شده‌اند؛ در V1 پیش‌فرض صفر است.
- records_unchanged یا records_duplicate: رکوردهای replay/duplicate بدون تغییر؛ اگر مدل audit فیلد مستقل ندارد، حداقل در نتیجهٔ ingestion قابل گزارش باشد.
- records_rejected: تعداد ردیف‌های دارای hard error؛ وجود حتی یک مورد، کل واحد را FAILED می‌کند.
- records_ignored_out_of_scope: تعداد مواردی که استاندارد نسخه‌دار صریحاً خارج از دامنه شناخته است.

Counts نهایی باید با نتیجهٔ commit سازگار باشند. در FAILED، records_inserted/updated canonical committed برابر صفر است؛ counts تلاش/ردشده می‌توانند در audit ثبت شوند.

## 11. معیارهای پذیرش DB-DES-005

این قرارداد زمانی قابل‌بستن است که:
1. مرز Ingestion Unit برای هر خانواده و adapter روشن باشد.
2. چرخهٔ STARTED/COMPLETED/FAILED و دوام audit شکست تعریف شده باشد.
3. کل واحد پس از validation موفق در یک transaction commit شود.
4. هر hard error کل واحد را rollback کند؛ هیچ partial canonical write باقی نماند.
5. replay یکسان idempotent و تعارض بدون revision مصوب رد شود.
6. رقابت هم‌زمان با constraints پایگاه داده ایمن شود.
7. adapter و repository مالک commit نباشند؛ service boundary مالک transaction باشد.
8. Run audit حداقلی و بدون raw payload یا جایگزینی provenance باشد.
9. counts، retry و رفتار failure در نتیجه و audit معنای یکسان داشته باشند.
10. قواعد با CODAL/Market/FX تطبیق داده شوند و برای Share/CorporateAction پیش از writer جدید الزام‌آور باشند.

## 12. موارد باز و ارجاع‌ها

- DB-AUD-001: تکمیل inventory transaction/commit/rollback و تمام call-siteها؛ تطبیق مدل IngestionRun و migrationها.
- DB-STD-005: تثبیت Feed profile و تعریف Ingestion Unit برای هر منبع واقعی CSV/XLSX/API.
- DB-DES-004: source revision identity، publication time و source precedence برای Market/FX/Share/Action.
- DB-MIG-001: قیود unique/FK لازم برای concurrency و migration امن داده‌های قدیمی.
- Implementation follow-up: اصلاح partial commit در Market/FX، CODAL transaction/replay behavior، sanitized failure audit و تست‌های atomicity/idempotency/concurrency/boundary.

**محدودیت این Task:** این سند قرارداد منطقی است؛ هیچ ORM، schema، migration، داده، کد یا تستی را تغییر نمی‌دهد و به معنی اثبات رفتار فعلی سرویس‌ها نیست. DB-DES-005 تا زمان تطبیق با کد و تست‌ها PARTIAL باقی می‌ماند.


## 13. تطبیق خواندنی سرویس‌های فعلی با قرارداد — 2026-11-19

این بخش بر اساس snapshot شاخهٔ `master` و خواندن مستقیم فایل‌های `src/ingestion/service.py`, `src/ingestion/market/ingestion.py`, `src/ingestion/fx/ingestion.py`, `src/ingestion/codal/ingestion.py`, `src/ingestion/common/idempotency.py`, `src/ingestion/common/identity.py`, `src/ingestion/common/run_tracker.py` و مدل‌های audit/Market/FX تهیه شده است. این بررسی صرفاً خواندنی است و اجرای تست یا تغییر کد دربرندارد.

### 13.1 یافته‌های قطعی در Market

- `ingest_ohlc_csv` پس از parse، خطاهای parser و خطاهای validation/شرکت ناشناخته را در شمارندهٔ `failed` جمع می‌کند، اما ردیف‌های معتبر دیگر را همچنان stage می‌کند و در پایان با وجود `failed > 0`، Run را `COMPLETED` کرده و commit می‌کند. این partial acceptance صریحاً با §§4–5 قرارداد مغایر است.
- در صورت وجود رکورد با همان هویت، فیلدهای آن بدون source revision، publication/availability metadata یا fingerprint مقایسه/جایگزین می‌شوند؛ این رفتار overwrite/last-write-wins است، نه replay بی‌تغییر یا replacement مصوب.
- مسیر خطای exception کل transaction را rollback می‌کند و یک FAILED run جداگانه می‌سازد؛ اما در مسیر validation errors به‌جای rollback کامل، داده‌های معتبر commit می‌شوند.
- `MarketDaily` فقط `UniqueConstraint(company_id, trade_date)` دارد. رکوردهای جلالی این Feed با `trade_date=NULL` ثبت می‌شوند؛ در SQLite و بسیاری از DBها unique index چند مقدار NULL را مانع نمی‌شود. بنابراین این قید، uniqueness هویت جلالی `(company_id, jalali_year, jalali_month, jalali_day)` را تضمین نمی‌کند.

### 13.2 یافته‌های قطعی در FX

- `ingest_fx_rates` اعتبارسنجی هر عنصر را در حلقه انجام می‌دهد، اما موارد نامعتبر را فقط به `failed` و `errors` اضافه کرده و بقیهٔ batch را ادامه می‌دهد. در پایان حتی با `failed > 0`، Run را `COMPLETED` کرده و canonical rows معتبر را commit می‌کند؛ این نیز partial acceptance خلاف قرارداد است.
- اگر هویت موجود پیدا شود، `rate` و `source` بی‌قید revision/fingerprint/publication overwrite می‌شوند.
- مدل `FXRate` قید unique را بر `(rate_date, currency_from, currency_to, rate_type)` اعمال می‌کند. رکوردهای Jalali با `rate_date=NULL` هستند، بنابراین قید مذکور هویت جلالی `(jalali_year, jalali_month, jalali_day, currency_from, currency_to, rate_type)` را ایمن نمی‌کند.
- مسیر exception rollback و FAILED run جداگانه ایجاد می‌کند؛ اما خطاهای validation به‌صورت partial commit عبور می‌کنند.

### 13.3 یافته‌های قطعی در CODAL

- `ingest_codal_report` یک STARTED run را flush می‌کند، اما شروع Run در transaction مستقل commit نمی‌شود. در مسیر موفق، canonical writes و COMPLETED در یک commit قرار می‌گیرند؛ در مسیر exception، rollback باعث حذف STARTED می‌شود و سپس FAILED run جدیدی در transaction بعدی ساخته می‌شود. بنابراین audit شروع پایدار و همان Run با transition نهایی مطابق قرارداد وجود ندارد.
- اگر `codal_tracking_id` موجود نباشد، Report جدید ساخته می‌شود و کلید پایدار replay در دسترس نیست؛ این با الزام مالک به stable source ID برای ingestion خودکار سازگار نیست.
- اگر tracking ID و publication datetime یکسان پیدا شود، کد فقط تعداد RawFinancialFactهای نسخهٔ قبلی را می‌شمارد، Run را COMPLETED می‌کند و همان نسخه را برمی‌گرداند. نه fingerprint ورودی و نه برابری payload بررسی نمی‌شود؛ حتی محتوای جدید متفاوت نیز ممکن است بی‌صدا به‌عنوان replay یکسان پذیرفته شود. مقدار `records_updated` نیز به‌اشتباه با تعداد facts قبلی پر می‌شود، در حالی‌که هیچ replacement انجام نشده است.
- در مسیر ساخت نسخهٔ جدید، نسخهٔ جاری قبلی پیش از تعیین chronology demote می‌شود و نسخهٔ جدید همیشه `is_current_version=True` می‌گیرد؛ این با تصمیم مالک دربارهٔ عدم current شدن خودکار late-arriving publication قدیمی ناسازگار است.
- تمام RawFinancialFactهای ورودی با یک `period_id` مشترک ساخته می‌شوند؛ این مغایرت مستقل DB-AUD-002 است و در اینجا به‌عنوان ورودی/DTO نامتناسب برای واحد اتمیک ثبت می‌شود.
- `error_log=str(exc)` ممکن است مسیر خصوصی یا جزئیات حساس exception را وارد audit کند؛ sanitization مطابق §3.2 اثبات نشده است.

### 13.4 مدل audit و helperهای مشترک

- `IngestionRun` فقط source، timestamp، status، counts و error_log را دارد؛ source/feed profile version، artifact fingerprint، stable source identity، duplicate/unchanged و out-of-scope counts در مدل موجود نیستند.
- `start_run` صرفاً add/flush می‌کند و transaction مستقل/commit نمی‌کند. `fail_run` commit مستقل دارد. این helperها خودشان تضمین‌کنندهٔ مرز transaction واحد نیستند.
- `common/idempotency.py` صرفاً یادداشت قراردادی است؛ اجرای fingerprint یا source-revision idempotency در آن وجود ندارد.

### 13.5 وضعیت قیود و نتیجهٔ تطبیق

| معیار | وضعیت مشاهده‌شده |
|---|---|
| Hard error موجب رد کل Market batch | FAIL — ردیف‌های معتبر commit می‌شوند |
| Hard error موجب رد کل FX batch | FAIL — ردیف‌های معتبر commit می‌شوند |
| Market/FX replay بدون تغییر | FAIL — رکورد موجود overwrite می‌شود |
| هویت یکتای Jalali در DB | NOT ENFORCED — قیدهای فعلی بر ستون تاریخ میلادی NULLپذیرند |
| CODAL stable ID اجباری | FAIL — tracking ID اختیاری است |
| CODAL replay با fingerprint | FAIL — فقط tracking ID + publication datetime بررسی می‌شود |
| CODAL late-arriving chronology | FAIL — آخرین ingest current می‌شود |
| STARTED پایدار و همان Run terminal | FAIL/NOT PROVEN — شروع commit مستقل ندارد و شکست Run جدید می‌سازد |
| sanitized error audit | NOT PROVEN — متن exception خام ذخیره می‌شود |
| Share/CorporateAction | NOT IMPLEMENTED/NOT AUDITED در این vertical slice |

**نتیجه:** DB-DES-005 قطعاً PARTIAL باقی می‌ماند و سرویس‌های Market، FX و CODAL با قرارداد اتمیک/idempotency مصوب منطبق نیستند. این یافته‌ها مجوز تغییر کد یا schema نیستند. اصلاحات اجرایی باید به Taskهای پیاده‌سازی/مهاجرت مجزا، preflight داده و تست‌های atomicity/idempotency/concurrency ارجاع شوند. هیچ کد، ORM، schema، migration، دیتابیس یا داده‌ای تغییر نکرد و هیچ تستی اجرا نشد.


### 13.6 تطبیق تست‌های موجود و قرارداد تست — 2026-11-19

خواندن تست‌های `src/tests/test_ingestion_ohlc.py`, `src/tests/test_ingestion_fx.py`, `src/tests/test_codal_pdf_extraction.py` و `src/tests/test_stage1_database_integrity.py` نشان می‌دهد بخشی از رفتار ناسازگار فعلی نه‌تنها پوشش داده نشده، بلکه صریحاً به‌عنوان رفتار مورد انتظار تثبیت شده است:

- `test_ingestion_fx.py::test_invalid_rate_type_and_non_positive_rate_fail_explicitly` انتظار دارد با سه ردیف نامعتبر و یک ردیف معتبر، نتیجه `COMPLETED`، سه failed و یک inserted باشد؛ این مستقیماً خلاف hard-fail کل batch در قرارداد است.
- `test_ingestion_fx.py::test_fx_idempotent_upsert_jalali` تغییر rate و source برای همان هویت جلالی را `records_updated=1` و موفقیت می‌داند؛ این همان overwrite بدون revision/fingerprint است که قرارداد ممنوع می‌کند.
- `test_ingestion_ohlc.py` سناریوی idempotent upsert را با `records_updated` برای همان هویت انتظار دارد؛ باید پس از تعیین revision contract به replay بی‌تغییر یا conflict/revision صریح بازتعریف شود.
- تست‌های CODAL در `test_codal_pdf_extraction.py` replay بر اساس tracking ID و publication datetime را idempotent می‌دانند و `records_updated` را برابر تعداد RawFinancialFactهای قبلی assert می‌کنند؛ fingerprint/content comparison در تست‌ها دیده نمی‌شود. همچنین زنجیرهٔ نسخه‌ها، supersession و is_current در این فایل پوشش دارد، اما آزمون late-arriving publication قدیمی‌تر در برابر نسخهٔ جدیدتر به‌عنوان یک adversarial chronology test در قسمت‌های بررسی‌شده یافت نشد.
- `test_stage1_database_integrity.py` migration runner را تا نسخهٔ ۸ تثبیت می‌کند؛ هیچ migration فعال برای unique constraint هویت جلالی Market/FX در این تست وجود ندارد.

بنابراین صرف اصلاح سرویس کافی نیست: تست‌های موجودی که semantics قدیمیِ partial acceptance و overwrite را تثبیت می‌کنند نیز باید با قرارداد مالک بازنگری شوند. تست‌های لازمِ مفقود/ناکافی شامل failure injection در میانهٔ batch و commit، اثبات صفر ماندن canonical rows پس از هر hard error، duplicate/conflict درون batch، replay fingerprint یکسان/متفاوت، رقابت هم‌زمان روی هویت جلالی، failure در ثبت audit، و late-arriving CODAL publication هستند. هیچ تستی در این ممیزی اجرا نشده است؛ نتیجه صرفاً از خواندن assertionهای موجود به‌دست آمده است.


## 13. تطبیق کد جاری با قرارداد — ممیزی 2026-11-19

**وضعیت: PARTIAL؛ اختلاف اجرایی عمده با قرارداد §§4–10.** بررسی مستقیم مدل و سرویس‌ها:

| موضوع | رفتار فعلی مشاهده‌شده | نتیجه نسبت به قرارداد |
|---|---|---|
| Audit Run | فقط source/status/timestamps و counts پایه/error_log؛ بدون artifact fingerprint، profile/adapter version، duplicate count یا retry reference | ناقص |
| STARTED durability | Run و canonical writes در همان Session آغاز می‌شوند؛ ثبت مستقل و پایدار STARTED پیش از parse/validation اثبات نشده | مغایر §4 |
| CODAL identity | tracking ID اختیاری؛ replay فقط tracking ID + publication_datetime، بدون content fingerprint | مغایر §§6.1–6.4 |
| CODAL chronology | هر نسخهٔ جدید current می‌شود و قبلی demote؛ مقایسهٔ chronology برای late arrival دیده نشد | مغایر قرارداد PIT |
| Market batch | ردیف‌های invalid/parser errors شمرده می‌شوند، اما معتبرهای همان فایل commit می‌شوند؛ تست‌ها این رفتار را assert می‌کنند | مغایر fail-whole-unit §5 |
| Market correction | کلید شرکت + تاریخ جلالی؛ مقدار و source در برخورد با رکورد موجود بی‌قیدوشرط overwrite می‌شوند | مغایر §6.3 |
| FX batch | ردیف‌های نامعتبر skip و معتبرها commit می‌شوند؛ تست invalid-rate انتظار COMPLETED با partial insertion دارد | مغایر §5 |
| FX correction | همان کلید تاریخ/ارز/نوع نرخ با rate/source جدید overwrite می‌شود؛ تست آن را update idempotent می‌نامد | مغایر §6.3 |
| Exception API | CODAL پس از audit FAILED exception را raise می‌کند؛ Market/FX نتیجه FAILED برمی‌گردانند | ناهمگون |

تست‌های موجود صرفاً وجود audit و upsert را در چند حالت تأیید می‌کنند؛ failure injection برای اثبات rollback کل batch، race/unique conflict، durable STARTED، یا replay fingerprint یافت/اثبات نشد. در نتیجه، قرارداد مستند به‌تنهایی evidence پیاده‌سازی نیست.

**تصمیم اجرایی/محدودیت:** این یافته‌ها مجوز تغییر سرویس یا تست نیستند. پیش از implementation باید revision identity و fingerprint scope برای هر Feed و رفتار correction تأیید شود. هیچ کد، مدل، schema، migration یا DB تغییر نکرده و تستی اجرا نشده است.


### 8.99 — قیود یکتایی Jalali و اتلاف diagnostics در adapterها (2026-11-19)

**نتیجه: PARTIAL؛ دو نقص مستقل در هویت فیزیکی و مرز parse کشف شد.**

1. `MarketDaily` unique فعلی `(company_id, trade_date)` است، در حالی که مسیر Jalali مقدار `trade_date=NULL` می‌نویسد. `FXRate` unique فعلی `(rate_date,currency_from,currency_to,rate_type)` است، در حالی که مسیر Jalali `rate_date=NULL` می‌نویسد. SQLite چند NULL را در UNIQUE می‌پذیرد؛ بنابراین این قیود duplicateهای Jalali را متوقف نمی‌کنند. lookupهای `.one_or_none()` ممکن است با duplicateهای موجود شکست بخورند و قید DB مانع race نیست.
2. Market adapter diagnostics را برمی‌گرداند ولی service بخشی از ردیف‌های سالم را با وجود خطا commit می‌کند. FX adapter تعدادی ردیف malformed/blank را پیش از ساخت DTO بی‌صدا حذف می‌کند و service نیز DTOهای نامعتبر را skip می‌کند؛ این هم count خطا را ناقص می‌کند و هم با fail-whole-unit تعارض دارد.

اقدام امن بعدی فقط audit خواندنی duplicateهای فعلی روی کلیدهای Jalali و inventory نسخهٔ SQLite/migration chain است. هرگونه unique migration باید پس از duplicate preflight و تصمیم دربارهٔ داده‌های موجود طراحی شود؛ merge/delete خودکار ممنوع. هیچ کد، ORM، schema، migration یا DB تغییر نکرده و تستی اجرا نشده است.


### 13.7 دفتر تصمیم‌های باز برای Revision Identity و Fingerprint — 2026-11-19

این دفتر، ورودی لازم پیش از هر vertical-slice اجرایی را از هم جدا می‌کند. موارد زیر **پیشنهاد مصوب یا سیاست نهایی نیستند**؛ فقط تصمیم‌هایی‌اند که بدون آن‌ها پیاده‌سازی idempotency/correction قابل اتکا نیست.

| Feed | هویت پایدار منبع/رکورد | هویت revision یا correction | دامنهٔ fingerprint که باید تعیین تکلیف شود | رفتار تعارض حل‌نشده |
|---|---|---|---|---|
| CODAL Report | Stable source ID متعلق به گزارش منطقی (مانند CODAL tracking ID یا معادل مستند) برای ingestion خودکار الزامی است؛ عنوان/تاریخ/شرکت به‌تنهایی جایگزین مجاز نیست | شناسه/ترتیب نسخهٔ منتشرشده و publication identity؛ ارتباط نسخهٔ اصلاحی با نسخهٔ قبلی باید از metadata معتبر منبع یا review صریح بیاید | fingerprint کل artifact ورودی در برابر fingerprint محتوای canonicalized؛ باید روشن شود تغییرات غیرمالی، metadata انتشار، ترتیب sheet/table و تغییرات صرفاً formatting چه اثری دارند | stable ID یا publication identity مفقود/متناقض، یا payload متفاوت با identity یکسان: توقف و review؛ replay یکسان فقط پس از مقایسهٔ fingerprint قابل اعلام است |
| MarketDaily CSV | کلید مشاهدهٔ اقتصادی مصوب: Company + تاریخ جلالی؛ Feed/source identity نیز باید مشخص باشد | شناسه یا شواهد معتبر برای اصلاح/بازنشر همان روز؛ publication/availability و chronology هنوز تعیین نشده‌اند | fingerprint کل CSV در برابر fingerprint هر رکورد normalized؛ باید رفتار تغییر ترتیب ردیف‌ها، تغییر ترتیب ستون‌ها، ردیف تکراری و metadata غیرمؤثر مشخص شود | یک کلید روزانه با مقدار متفاوت، بدون revision معتبر، conflict است؛ overwrite یا انتخاب آخرین فایل مجاز نیست |
| FX daily workbook/feed | کلید اقتصادی مصوب: تاریخ جلالی + ارز مبدأ/مقصد + rate type؛ Feed profile و provenance artifact باید مشخص باشد | شناسه یا شواهد معتبر اصلاح/بازنشر همان تاریخ و نوع نرخ؛ publication/availability و تقویم کامل هنوز باز است | fingerprint artifact در برابر fingerprint نرخ normalized؛ اثر تغییر sheet/row order، formatting و مقدار منبع پس از تبدیل واحد باید تعیین شود | مقدار متفاوت برای کلید موجود، بدون revision معتبر، conflict است؛ overwrite یا انتخاب آخرین فایل مجاز نیست |

**تصمیم‌های مشترک که باید پیش از implementation بسته شوند:**
1. آیا fingerprint بر bytes خام artifact، محتوای معنایی parseشده، یا هر دو بنا می‌شود؛ و نسخهٔ الگوریتم/serialization چگونه ثبت می‌شود.
2. کدام metadata در fingerprint وارد می‌شود: source/feed profile، company identity، calendar/unit، publication/availability، parser/mapping version و revision identity.
3. replay دقیقاً چه زمانی UNCHANGED است؛ تغییر payload با stable identity یکسان چه زمانی correction معتبر و چه زمانی conflict است.
4. واحد اتمیک پذیرش برای هر Feed چیست (کل workbook/CSV، یک گزارش منطقی، یا batch مشخص) و کدام diagnosticها hard error، out-of-scope یا warning محسوب می‌شوند. تا تعیین این مرز، رفتار فعلی partial acceptance معیار قابل قبول نیست.
5. duplicate داخل یک artifact، duplicate بین artifactها، و دو ورودی هم‌زمان با identity یکسان چگونه fail-closed و audit می‌شوند.
6. در CODAL، publication chronology، supersession و رتبهٔ کیفیت مصوب مالک باید مستقل اعمال شوند؛ arrival order هرگز جای chronology نیست.

تا زمان پاسخ به این تصمیم‌ها، هیچ fingerprint scope، revision key، conflict winner یا batch policy در این دفتر تصویب نمی‌شود. نتیجهٔ اجرایی ثابت فعلی فقط این است: identity ناقص یا تعارض غیرقابل توضیح نباید به overwrite، partial commit یا پذیرش خودکار منجر شود؛ کل واحد ورودی متوقف و برای review گزارش شود. این بخش مستنداتی است؛ هیچ کد، تست، ORM، schema، migration، دیتابیس یا داده‌ای تغییر نکرده و تستی اجرا نشده است.


### 13.8 ماتریس پذیرش آزمون برای اصلاح DB-DES-005 — 2026-11-19

این ماتریس، رفتار موردنیاز را به سناریوهای مستقل و قابل‌اثبات تبدیل می‌کند. این‌ها **آزمون‌های پیشنهادی پذیرش** هستند، نه ادعای وجود یا اجرای تست. هر سناریو باید روی دیتابیس تست ایزوله اجرا شود و وضعیت canonical، Run audit و transaction را جداگانه assert کند.

| ID | حوزه | سناریو | انتظار canonical | انتظار audit / نتیجه |
|---|---|---|---|---|
| AT-01 | Run lifecycle | ثبت STARTED موفق، سپس پردازش موفق | فقط پس از validation کامل و در transaction نهایی نوشته شود | همان Run از STARTED به COMPLETED؛ یک Run جدید ساخته نشود |
| AT-02 | Run lifecycle | شکست parse/validation پس از ثبت STARTED | صفر canonical write | همان Run به FAILED؛ خطا خلاصه و sanitized |
| AT-03 | Run lifecycle | شکست ثبت STARTED | هیچ ingestion/persistence آغاز نشود | خطا به caller؛ Run جعلی یا نتیجهٔ موفق گزارش نشود |
| AT-04 | Atomicity | خطای hard در آخرین رکورد Market/FX batch | هیچ رکورد canonical از کل batch باقی نماند | Run برابر FAILED؛ rejected count و locatorهای امن ثبت شوند |
| AT-05 | Atomicity | exception پس از stage شدن چند write و پیش از commit | تمام writeهای همان واحد rollback شوند | همان Run در transaction مستقل FAILED شود |
| AT-06 | Atomicity | شکست commit یا constraint در میانهٔ flush | صفر canonical write از واحد | audit شکست باقی بماند؛ نتیجه COMPLETED نباشد |
| AT-07 | Adapter boundary | ردیف malformed یا تاریخ خالی در FX adapter | adapter نباید مورد را بی‌صدا حذف کند؛ کل واحد در صورت hard error رد شود | diagnostic و records_found/rejected با ورودی منبع قابل reconcile باشد |
| AT-08 | Adapter boundary | خطای parse در Market adapter همراه ردیف سالم | ردیف سالم نیز commit نشود | FAILED کل batch؛ partial acceptance ممنوع |
| AT-09 | Intra-batch identity | دو ردیف با logical identity و payload یکسان | حداکثر یک canonical record | duplicate/unchanged count دقیق |
| AT-10 | Intra-batch conflict | دو ردیف با logical identity یکسان و payload متفاوت | صفر canonical write از کل واحد | FAILED با conflict قابل‌تشخیص |
| AT-11 | Replay | همان artifact/revision و fingerprint یکسان | canonical state بدون تغییر | Run جدید برای تلاش جدید؛ نتیجهٔ unchanged، نه inserted/updated |
| AT-12 | Replay conflict | stable identity یکسان و fingerprint/payload متفاوت، بدون revision معتبر | canonical state قبلی دست‌نخورده | FAILED یا review-required طبق API مصوب؛ هرگز overwrite خاموش |
| AT-13 | Correction | revision معتبر و قاعدهٔ supersession مصوب | فقط replacement/versioning مجاز همان دامنه | updated فقط برای replacement واقعی؛ تاریخچهٔ نسخه حفظ شود |
| AT-14 | Concurrency | دو Run هم‌زمان برای یک logical identity و payload برابر | یک canonical identity یکتا | loser پس از rollback فقط با اثبات revision و payload برابر unchanged تلقی شود |
| AT-15 | Concurrency | دو Run هم‌زمان برای یک logical identity و payload متفاوت | حداکثر یک وضعیت canonical؛ هیچ last-write-wins | conflict ثبت و تصمیم winner خودکار انجام نشود |
| AT-16 | CODAL chronology | ورود نسخهٔ جدیدتر، سپس نسخهٔ قدیمی‌تر با arrival دیرتر | نسخهٔ قدیمی‌تر current نشود | chronology/supersession از publication evidence پیروی کند |
| AT-17 | CODAL completeness | ReportVersion به‌همراه چند fact؛ شکست یک fact در persistence | نه ReportVersion و نه هیچ fact وابسته باقی نماند | همان Run FAILED |
| AT-18 | Audit safety | exception شامل مسیر محلی، token یا payload نمونه | canonical outcome مطابق rollback | هیچ secret/path/payload خام در error_log نباشد |
| AT-19 | Counts | واحد FAILED پس از چند write موقت | committed inserted/updated برابر صفر | attempted/rejected از committed جدا باشد؛ counts معنای ثابت داشته باشند |
| AT-20 | Retry | retry پس از FAILED با همان ورودی اصلاح‌نشده | رفتار deterministic؛ validation/conflict دوباره canonical ننویسد | Run جدید با ارجاع به تلاش قبلی/source identity؛ retry خودکار خطای معنایی ممنوع |

**شرایط اجرای معتبر ماتریس:**
- هر تست باید با snapshot اولیه و query پس از پایان، تعداد و شناسهٔ canonical rows را مقایسه کند؛ صرفاً بررسی return value کافی نیست.
- برای failure injection، نقطهٔ شکست باید پس از حداقل یک write موقت stage‌شده باشد تا rollback واقعی اثبات شود.
- تست concurrency باید از دو Session/transaction مستقل استفاده کند؛ اجرای ترتیبی جایگزین رقابت نیست.
- تست Jalali uniqueness باید پس از preflight داده و migration طراحی‌شده اجرا شود؛ تا آن زمان AT-14/15 در وضعیت نیازمند constraint فیزیکی باقی می‌مانند.
- آزمون CODAL chronology به publication identity معتبر و rule ranking/supersession مصوب نیاز دارد؛ با timestamp ورود جایگزین نشود.
- تست‌های قدیمی که partial acceptance یا overwrite را موفقیت تلقی می‌کنند باید بازنویسی شوند؛ تا وقتی قرارداد revision نهایی نشده، AT-12/13 را فقط می‌توان در سطح fail-closed/conflict آزمود و replacement را نباید حدس زد.

**وضعیت:** هیچ‌یک از سناریوهای این ماتریس در این مرحله اجرا نشده‌اند. ماتریس، مجوز تغییر تست یا implementation نیست؛ ابتدا تصمیم‌های §13.7، preflight هویت جلالی DB-DES-004 §15 و قراردادهای Feed باید بسته شوند. DB-DES-005 همچنان PARTIAL است.

### 13.9 حداقل قرارداد provenance و رفتار fail-closed موقت برای Market/FX — 2026-11-20

این بخش میان metadata قابل ثبت در لحظهٔ بارگذاری و metadataای که فقط از ناشر/منبع قابل دریافت است تفکیک می‌کند. هدف، جلوگیری از جعل chronology یا revision با استفاده از زمان ورود فایل است. موارد زیر guardrail موقت مستنداتی‌اند؛ الگوریتم fingerprint، مدل نهایی revision و سیاست supersession را تصویب نمی‌کنند.

#### الف) سه زمان مستقل

| فیلد مفهومی | معنای دقیق | منبع مجاز | قاعده |
|---|---|---|---|
| source_published_at | زمان انتشار رسمی artifact/داده توسط ناشر | metadata رسمی منبع یا شواهد قابل استناد همان انتشار | اگر ارائه نشده، NULL/UNKNOWN؛ از تاریخ داخل فایل یا زمان بارگذاری استنتاج نشود |
| source_available_at | نخستین زمان قابل اثبات دسترسی به همان artifact/نسخه | timestamp معتبر منبع یا ثبت قابل اثبات دریافت | با published_at یکی فرض نشود؛ اگر نامعلوم است NULL/UNKNOWN |
| ingested_at | زمان دریافت/ثبت فایل در سامانه | ساعت سامانه هنگام upload/ingestion | زمان عملیاتی مستقل؛ هرگز جانشین publication/availability نیست |

برای upload کاربر، uploader/actor و زمان upload باید در audit ثبت شوند، اما این دو مقدار publication evidence نیستند. زمان فایل‌سیستم، زمان تغییر workbook و تاریخ ردیف‌ها به‌تنهایی شواهد انتشار رسمی محسوب نمی‌شوند.

#### ب) حداقل provenance artifact

برای هر تلاش بارگذاری، تا حدی که واقعاً معلوم است، این شواهد باید قابل ثبت/بازسازی باشند:
- feed/profile identity و نسخهٔ قرارداد parser/mapping؛
- source identity و روش دریافت اعلام‌شده؛
- نام artifact صرفاً به‌عنوان نام ارائه‌شده، نه شناسهٔ پایدار؛
- SHA-256 بایت‌های artifact دقیقاً همان‌طور که دریافت شده، بدون normalize یا بازذخیره؛
- اندازهٔ بایت، زمان دریافت، actor/uploader و شناسهٔ Run؛
- source_published_at و source_available_at همراه evidence reference و وضعیت KNOWN/UNKNOWN؛
- تقویم، واحد و شرکت/نوع نرخ resolveشده که هنگام parse اعمال شده‌اند؛
- parser/mapping version و نتیجهٔ validation.

ثبت hash فایل، به‌تنهایی هویت انتشار یا revision رسمی را اثبات نمی‌کند؛ فقط برابری بایت‌های دو artifact را می‌سنجد. نگهداری artifact خام و محل امن آن باید در سیاست retention/security جداگانه تعیین شود؛ این بخش مجوز ذخیره‌سازی payload یا تغییر schema نیست.

#### ج) حداقل قواعد موقت replay و conflict

1. Artifact با SHA-256 و feed/profile identity یکسان، فقط byte-identical replay candidate است. اعلام UNCHANGED نهایی مستلزم تطبیق identity، scope و نتیجهٔ parse با قرارداد مصوب است.
2. Hash متفاوت برای artifact، به‌تنهایی correction معتبر نیست؛ ممکن است صرفاً formatting، ترتیب ردیف/ستون یا metadata غیرمؤثر تغییر کرده باشد.
3. برای MarketDaily، کلید اقتصادی هر مشاهده همان Company + تاریخ جلالی است. برای FX، تاریخ جلالی + جفت ارز + rate_type است. مقدار متفاوت روی کلید موجود، بدون evidence معتبر revision، conflict است؛ overwrite و last-arrival-wins ممنوع‌اند.
4. اگر همان کلید در یک artifact چند بار بیاید، payloadهای یکسان duplicate داخلی و payloadهای متفاوت conflict داخلی‌اند؛ تا تعیین سیاست نهایی، هر دو حالت باید diagnostic کامل داشته باشند و هیچ انتخاب ردیف برنده خودکار انجام نشود.
5. اگر ناشر revision ID/sequence رسمی ارائه نکند، ترتیب دریافت فایل‌ها ترتیب نسخه‌ها نیست. زمان upload، mtime فایل و ترتیب ردیف‌ها مجوز supersession نیستند.
6. اگر publication/availability ناشناخته باشد، داده می‌تواند از نظر محتوایی بررسی شود، اما chronology/PIT و current-winner نباید از آن زمان‌سازی شود. پذیرش canonical نیز تابع gateهای identity، uniqueness و atomicity مستقل است.
7. برای FX workbook، hash فعلی eb85250100438335accb06ca1fdf364304887a71e361258b93836d3a90dd6fcf فقط به artifact بررسی‌شده متصل است؛ تا provenance منبع و profile identity آن ثبت نشود، این hash به‌تنهایی EXCHANGE_CENTER بودن یا revision رسمی را اثبات نمی‌کند.
8. برای Market CSV سامان، منبع CODAL و روش دریافت با اسکریپت اختصاصی مالک ثبت شده‌اند؛ اما publication/availability و revision metadata همچنان UNKNOWN هستند. نباید از تاریخ جلالی معاملات به‌عنوان زمان انتشار استفاده کرد.

#### د) evidence checklist برای بستن Feedها

| Feed | شواهد لازم بعدی | در صورت نبود شواهد |
|---|---|---|
| MarketDaily / CODAL | نمونهٔ metadata انتشار یا صفحه/شناسهٔ رسمی مرتبط با همان خروجی؛ زمان انتشار/دسترس‌پذیری؛ توضیح مستند CODAL دربارهٔ اصلاح/بازنشر یا تصریح نبود revision ID | هر تغییر مقدار روی Company+Jalali date conflict/review؛ chronology و supersession حل‌نشده |
| FX / EXCHANGE_CENTER | تأیید قابل ردیابی اینکه artifact با hash فوق متعلق به profile مرکز مبادله است؛ منبع/صفحهٔ دریافت؛ metadata زمان انتشار/دسترس‌پذیری؛ رفتار اصلاحیه | artifact در سطح provenance unverified؛ مقدار متعارض روی تاریخ/نوع نرخ conflict/review |
| FX / FREE_MARKET | artifact واقعی و قابل انتساب به منبع، header و نمونهٔ داده، واحد، تقویم، زمان انتشار و رفتار revision | Feed profile غیرفعال؛ هیچ schema یا mapping از EXCHANGE_CENTER کپی نشود |

**وضعیت تصمیم:** این بخش فقط حداقل شواهد و fail-closed guardrail را مشخص می‌کند. هیچ fingerprint algorithm، revision key، retention policy، schema، batch boundary یا conflict winner نهایی تصویب نشده است. DB-DES-005 و DB-STD-005 همچنان PARTIAL هستند. هیچ کد، ORM، schema، migration، دیتابیس، داده یا تستی تغییر/اجرا نشده است.

### 13.10 تطبیق دفتر provenance با تصمیم‌های مالک و رجیستر evidence — 2026-11-20

این یادداشت، ابهام ارجاع §13.7 به «تعیین Feed/source identity» را با تصمیم‌های مالک روشن می‌کند؛ هویت کلی منبع با stable artifact/revision identity یکسان نیست.

- MarketDaily نمونهٔ سامان: source برابر CODAL و دریافت با اسکریپت مالک OWNER-APPROVED است. J-Date جلالی YYYY-MM-DD؛ Close قیمت روزانه به Rial/share؛ Volume تعداد سهم؛ No تعداد معامله؛ Value مقدار مستقل منبع به Rial است. Final/Open/High/Low خارج mapping مصوب‌اند. فایل CSV با SHA-256 برابر d94f27405f257b4010e1d2b7db4a554311484a6dde2b35a9c81c548f381c1413 در checkout قابل مشاهده و hash آن مستقلاً match شده است. stable publisher artifact ID، source_published_at، source_available_at و evidence اصلاح/بازنشر هنوز اثبات نشده‌اند.
- FX: source/type کلی EXCHANGE_CENTER و قرارداد استفاده از sell column تنها با Rial/USD و بدون تبدیل OWNER-APPROVED است. فایل dollar-history.xlsx موجود و hash آن eb85250100438335accb06ca1fdf364304887a71e361258b93836d3a90dd6fcf است. این تطبیق بایت‌ها به‌تنهایی اتصال provenance همین artifact به profile، ناشر، زمان انتشار/دسترس‌پذیری یا revision رسمی را اثبات نمی‌کند؛ پیوند قابل ردیابی همچنان لازم است.
- FREE_MARKET: ورودی Toman/USD و تبدیل canonical با ضریب دقیق ۱۰ OWNER-APPROVED است؛ نمونهٔ واقعی و audit کامل source/header/calendar/provenance/revision در checkout وجود ندارد. پروفایل نباید فعال شود و mapping EXCHANGE_CENTER نباید کپی شود.
- source_published_at، source_available_at و ingested_at مفاهیم جدا هستند. upload، mtime و row date جای publication/availability نیستند. SHA-256 فقط byte equality را نشان می‌دهد.
- کلیدهای اقتصادی مستند: MarketDaily برابر Company + تاریخ جلالی؛ FX برابر تاریخ جلالی + جفت ارز + rate_type. payload متفاوت روی کلید موجود بدون evidence revision معتبر conflict/review می‌ماند؛ overwrite و last-arrival-wins مجاز نیست. fingerprint scope، revision ranking و conflict winner نهایی تصویب نشده‌اند.

برای ماتریس و closure register نهایی به DB_STD_005_AND_DB_AUD_001_MARKET_FX_EVIDENCE_REVIEW.md §19 و خلاصهٔ Master Working Packet §9.30 مراجعه شود. §13.8 همچنان test plan پیشنهادی است، نه ادعای اجرای تست یا سیاست implementation نهایی؛ acceptance criteria §11 نیز به‌تنهایی evidence اجرای کد نیست. DB-DES-005 همچنان PARTIAL است و هیچ feed با این note production-ready اعلام نمی‌شود. این یادداشت مستنداتی است؛ کد، ORM، schema، migration، database و داده تغییر نکرده و تستی اجرا نشده است.

## 14. Current service crosswalk — 2026-12-13

This addendum supersedes the older §13 observations that Market and FX validation errors were partially committed. Current source and test assertions were re-reviewed; no tests were executed for this addendum.

### Current Market and FX behavior

- src/ingestion/common/atomic.py::create_started_run refuses a Session with pending caller changes, commits STARTED independently, and returns a durable run ID. If STARTED cannot be persisted, it attempts a separate FAILED audit and refuses ingestion.
- src/ingestion/market/ingestion.py::ingest_ohlc_csv collects parser, identity, duplicate/conflict and value errors before persistence. Any hard error rolls back the complete batch and records FAILED using the same Run; only a clean batch commits MarketDaily rows and COMPLETED together.
- src/ingestion/service.py::ingest_fx_rates uses the same durable STARTED / whole-batch validation / rollback / FAILED pattern. FX XLSX adapters delegate to this service.
- src/tests/test_market_fx_atomic_ingestion.py includes invalid-row whole-batch rejection, duplicate/replay/conflict behavior, commit-failure rollback, sanitized failure audit and STARTED-audit failure. These current-source behaviors supersede the older partial-acceptance findings in §§13.2–13.4.

### Current Excel canonical behavior

- src/ingestion/canonical_writer.py::ingest_excel_source commits a durable STARTED IngestionRun before adapter/admission work, then invokes the template repository, approval gate, adapter/admission and write_canonical_plan.
- write_canonical_plan persists the report version and all canonical facts/provenance in one transaction and marks the same Run COMPLETED within that transaction. On failure, canonical writes roll back and the Run is marked FAILED separately.
- src/tests/test_canonical_writer.py::test_synthetic_xlsx_runs_reader_match_admission_writer_and_readback covers the synthetic reader→matcher→admission→writer→readback path. Owner-run results for this module are recorded in DB_TEST_002; they are temporary SQLite fixture evidence, not production database acceptance.

### Remaining CODAL and manual-entry gaps

- Legacy src/ingestion/service.py::ingest_codal_report still creates STARTED in the caller transaction rather than committing it independently. On failure it rolls back that STARTED row and creates a new FAILED row, rather than transitioning the same durable Run. It accepts missing codal_tracking_id, does not compare content fingerprint on replay, marks the newest-ingested version current without publication chronology, and assigns one period_id to all RawFinancialFact rows.
- src/ingestion/share_history.py::record_share_observation is a caller-owned manual transaction and does not create an IngestionRun. Its treatment as a manual audited action versus an ingestion unit still needs explicit reconciliation; no CorporateAction batch writer was established in this review.
- IngestionRun stores records_found/inserted/updated/failed and error_log. Duplicate/invalid counts are currently serialized in error_log summaries and returned in service result objects, not dedicated structured columns. Whether this satisfies the contract's cross-feed audit requirement remains a design/reconciliation item.

**Status:** DB-DES-005 / Task 010 remains PARTIAL. Current Market/FX and Excel canonical paths materially satisfy whole-batch atomicity in source and focused tests, but CODAL durable-run/replay/chronology behavior, Share/CorporateAction boundaries, audit count schema and complete caller/test inventory remain open. Static review only; no tests, migration or database operation was run.


---

### Absorbed: DB_DES_010_STAGE5_FINANCIAL_FACT_QUERY_MIGRATION_CONTRACT.md

# DB-DES-010 — Stage 5 FinancialFact Query Migration Contract

**Status:** DESIGN PROPOSAL; NO CODE OR SCHEMA CHANGE AUTHORIZED  
**Date:** 2026-11-18  
**Depends on:** DB-DES-009, DB-AUD-014, DB-AUD-015  
**Scope:** Replace Stage 5 reads from legacy `normalized_financial_facts` with dimension-aware, Jalali-period-aware reads from the proposed canonical `financial_facts` table.

## 1. Objective and non-goals

Stage 5 is the only direct production reader of `NormalizedFinancialFact` found in DB-AUD-014. Its database query is in `src/forecast/queries.py`; `src/forecast/service.py` uses those observations to build an in-memory forecast context and returns runtime results.

This contract defines the query behavior required when the canonical Excel pipeline begins writing `financial_facts`.

It does **not** authorize:
- ORM or migration changes;
- a new canonical writer;
- a production switch or dual-read;
- deletion of legacy Normalized/Derived tables;
- persisted forecast or derived outputs;
- automatic migration/backfill of legacy rows.

The local database snapshot from DB-AUD-015 has zero rows in all four Normalized/Derived tables. This removes a local row-backfill requirement for that one database file, but does not prove other environments are empty.

## 2. Current Stage 5 behavior inspected

Current `src/forecast/queries.py`:
1. Reads `NormalizedFinancialFact.value_irr`, metric code, period ID/end date, source ReportVersion ID and publication datetime.
2. Filters by company, requested metric codes and `publication_datetime <= cutoff`.
3. Groups observations by `period_id`.
4. Within each period and metric code, chooses the row with latest publication datetime.
5. Builds a period series; NULL values are omitted from the numeric fact dictionary.
6. Converts selected values to Python `float`.
7. Sorts periods by numeric `period_id`, then treats the final one as latest.
8. Creates `ForecastInputRef(fact_key, report_version_id, available_at, source)`.
9. Stage 5 derives margins, prior revenue and beginning equity in memory. No database writes occur.

### 2.1 Behaviors to preserve

- Strict publication-time PIT cutoff, inclusive at the exact cutoff.
- Report-version provenance for every reported input.
- Latest eligible report version for each logical fact, under the approved version ranking.
- One selected value per Stage 5 metric/dimension/period.
- NULL is not treated as zero.
- A genuine reported zero remains a valid zero.
- Historical observations remain available for opening balance and prior-period context.
- Derived values remain in memory and do not create database rows.
- Stage 5 forecast generation remains read-only.

### 2.2 Current implementation details that must not be copied as new canonical rules

- Sorting by numeric `period_id` is not a valid chronological contract. The canonical query must sort by authoritative Jalali period boundaries.
- Latest publication timestamp alone is not sufficient when the report-version audit/restatement ranking has a higher-priority rule. Apply the approved ReportVersion ranking first, then choose newest publication among equal-ranked candidates.
- Metric code alone is no longer a sufficient selector when facts may have different approved dimension sets.
- The legacy `value_irr`/float conversion cannot define canonical unit, basis or numeric precision.
- The current query does not prove comparability of duration values (standalone vs YTD, or period length) before constructing historical growth inputs.

## 3. Query identity and scope

The canonical query starts from:
- `company_id`;
- a requested Stage 5 metric binding (stable `metric_code`);
- a requested forecast cutoff datetime;
- an approved Stage 5 dimension-selection policy for that metric;
- the required temporal kind and basis policy.

Company identity is resolved through:
`financial_facts.report_version_id -> reports.company_id`.

The query must verify the ReportVersion belongs to the requested company. Do not rely on a duplicated company ID on FinancialFact unless the physical schema later introduces and enforces it.

A selected canonical fact is identified by:
`(report_version_id, period_id, metric_id, dimension_set_id)`.

No query may silently aggregate across different dimension sets.

## 4. ReportVersion eligibility and PIT selection

### 4.1 Cutoff

A version is eligible only if:
- `publication_datetime` is known and valid;
- normalized publication instant is less than or equal to the requested cutoff;
- the version belongs to the requested company's Report;
- required template and interpretation-standard bindings are valid for new canonical facts.

A publication exactly equal to cutoff is eligible. A later publication is excluded even if it is marked current or restated today.

### 4.2 Version ranking

For each logical fact identity apart from ReportVersion (company, actual period, metric, dimension set and applicable scenario/basis), apply the approved report-version precedence:
1. audit/restatement eligibility and ranking rules;
2. among versions tied at the same priority, newest publication datetime wins;
3. if publication datetime also ties, use a deterministic stable final tie-break only if the source contract establishes one; otherwise treat the candidates as ambiguous and fail closed.

Preserve all versions and their provenance. Selection is a read-time PIT decision; never overwrite an older version.

A future restatement must not replace the version that was knowable at an earlier cutoff. A report marked current now is not automatically the version visible at a historical cutoff.

### 4.3 Publication time and missing metadata

A new canonical ReportVersion without a valid publication datetime cannot supply a Stage 5 PIT fact. Do not substitute ingestion time, file timestamp, current time, or report period end.

## 5. Period ordering and temporal comparability

### 5.1 Authoritative order

Use Jalali components from the redesigned FinancialPeriod as the authoritative period order:
- duration: compare end date, then start date and deterministic period identity;
- instant: compare the exact Jalali instant date;
- do not sort by database ID, insertion order, Gregorian conversion, or fiscal-quarter label alone.

The query returns chronological periods oldest to newest. The latest period is the greatest eligible Jalali end boundary under the relevant metric policy.

### 5.2 Temporal kind

The Stage 5 metric binding declares expected temporal kind:
- flow metrics (e.g. revenue, operating profit, net profit): DURATION;
- stock metrics (e.g. total equity): INSTANT;
- ratios/per-share metrics require explicit metric-specific semantics and are not inferred from the current `flow_or_stock` field alone.

Reject facts whose temporal kind conflicts with the approved metric definition.

### 5.3 Duration basis and period length

For each duration fact, the query must project and validate the fact-level `duration_basis`:
- exact Jalali start/end from FinancialPeriod;
- months_length under the approved interval rule;
- `duration_basis=STANDALONE` or `YTD` from FinancialFact (never from FinancialPeriod);
- fiscal-year identity where needed.

For INSTANT facts, duration_basis is NULL / NOT_APPLICABLE. Reject an INSTANT fact carrying YTD/standalone or a DURATION fact missing a required basis. Validate the basis against the approved metric/report-family temporal mapping.

Do not compare or combine duration values with incompatible bases or lengths.

For Stage 5 V1:
- margins may be calculated only from numerator and denominator observations with the same actual period and compatible temporal basis;
- historical revenue comparisons must use comparable standalone intervals (same duration length and matching fiscal interval class), or an explicitly approved transformation that produces comparable standalone values before query consumption;
- do not treat a YTD cumulative amount as a standalone quarter;
- if only cumulative/YTD values exist and no approved deterministic conversion is available, the affected historical growth input is unavailable; do not fabricate a flat rate or silently compare mismatched intervals.

### 5.4 Stock observations

For TOTAL_EQUITY and other stock metrics:
- use INSTANT period facts;
- the current ending balance is the latest PIT-eligible instant at or before the selected forecast reference date;
- beginning equity is the nearest earlier PIT-eligible instant observation with the same metric and dimension selector;
- do not use a duration/flow value as a stock observation.

### 5.5 Latest reporting period across metrics

Do not force every metric to share one global latest period if the latest report legitimately omits a metric. Select the latest eligible observation per metric under its own temporal/dimension policy, then construct the Stage 5 context only from compatible facts. If a Stage 5 calculation requires same-period inputs (e.g. operating profit/revenue margin), both facts must resolve to the same period identity and compatible basis; otherwise that derived input is unavailable.

## 6. Dimension selection contract

The new model is dimension-aware. Every Stage 5 metric binding must declare one of these policies:

1. **EXACT_DIMENSION_SET** — select one explicitly approved canonical dimension-set key.
2. **EMPTY_DIMENSION_SET_ONLY** — select only the canonical empty set for company-level facts.
3. **APPROVED_SELECTOR** — select one dimension-set matching a versioned, metric-specific selector (for example a consolidated/company-total value) with deterministic exact matching.

Rules:
- No automatic SUM, MAX, MIN, first-row, latest-row, or arbitrary choice across dimension sets.
- If more than one fact matches the declared selector for the same ReportVersion/period/metric, reject the query result as ambiguous; do not pick one.
- If no fact matches, the metric is unavailable for that period.
- If a metric needs aggregation across segments/products, that aggregation must be separately specified as a versioned semantic calculation with explicit non-overlap and completeness rules. It is not part of the generic Stage 5 query.
- Dimension selector version must be included in the Stage 5 model/configuration provenance.

The initial Stage 5 bindings should default to EMPTY_DIMENSION_SET_ONLY unless an approved metric definition explicitly requires a non-empty dimension. This prevents accidental use of a segment/product amount as a company-wide metric.

## 7. Value state, units and numeric handling

### 7.1 Value states

| FinancialFact state | Stage 5 query behavior |
|---|---|
| `REPORTED_VALUE` with non-NULL integer (including 0) | Eligible subject to metric policy |
| `REPORTED_NULL` with NULL | Omit as unavailable; never coerce to zero |
| `ZERO_FALLBACK` with integer 0 | Include only if the Stage 5 metric binding explicitly permits this fallback state; otherwise treat as unavailable and expose a quality/provenance reason |

A missing fact row is not a NULL fact and must not be synthesized by the query.

### 7.2 Unit/currency/basis

Stage 5 must consume only values whose canonical unit, currency and basis match the metric binding. No implicit Rial conversion, scale adjustment, per-share conversion, or quantity conversion is allowed in the query.

If a metric is monetary, the query may require canonical Rial. If it is quantity, ratio, price-per-unit or per-share, the binding must specify its exact canonical unit and basis.

### 7.3 Integer and Decimal

- Read persisted INTEGER values as integers/Decimal-compatible exact values.
- Do not convert to binary float at the SQL/persistence boundary.
- Any conversion to float for the existing forecast engine must occur at one explicit adapter boundary, after range/precision checks and only if the engine contract accepts the approximation.
- Document the numeric tolerance for each affected Stage 5 calculation. If precision cannot be represented safely, fail closed or migrate the engine arithmetic to Decimal; do not silently round.
- No second ROUND_HALF_UP operation occurs in Stage 5. The canonical persistence boundary already performed the one approved rounding.

## 8. Provenance contract for Stage 5

Current `ForecastInputRef` contains:
`fact_key`, `report_version_id`, `available_at`, `source`.

For the canonical path, each direct input reference must additionally preserve:
- `financial_fact_id`;
- `period_id`;
- `dimension_set_id`;
- `metric_code`;
- `template_version_id`;
- `interpretation_standard_version_id`;
- `value_state`;
- canonical unit/currency/basis identity as needed.

`available_at` is the exact ReportVersion publication datetime, never the ingestion timestamp.

For a runtime-derived value (margin, prior/current comparison, opening-equity selection, dispersion pair):
- do not create a FinancialFact row;
- retain references to **all** direct facts used to derive it, not only the maximum publication timestamp;
- derived reference availability is the latest publication datetime among its source facts;
- preserve each source fact's own ReportVersion, period and dimension-set identity;
- if inputs came from different ReportVersions, do not collapse them into one fabricated ReportVersion ID.

This likely requires a structured multi-input provenance object or a `source_fact_refs` collection in the runtime forecast schema. Keep this runtime-only; do not persist derived input graphs.

## 9. Metric-specific Stage 5 query bindings

Initial binding proposal:

| Metric code | Expected temporal kind | Initial dimension policy | Stage 5 use |
|---|---|---|---|
| `REVENUE` | DURATION | EMPTY_DIMENSION_SET_ONLY | Latest comparable revenue; historical comparable standalone series |
| `OPERATING_PROFIT` | DURATION | EMPTY_DIMENSION_SET_ONLY | Same-period numerator for operating margin |
| `NET_PROFIT` | DURATION | EMPTY_DIMENSION_SET_ONLY | Same-period numerator for net margin; EPS only if attributable basis is separately proven |
| `TOTAL_EQUITY` | INSTANT | EMPTY_DIMENSION_SET_ONLY | Latest closing balance and nearest prior closing balance |
| `EPS` | Metric-specific; explicit per-share basis required | EMPTY_DIMENSION_SET_ONLY | Not used as a substitute for profit; retain only if a separate Stage 5 rule consumes it |

These are defaults for the current Stage 5 seeded metric vocabulary, not authorization to create missing metric mappings. If the semantic standard establishes another valid dimension or temporal shape, revise the binding explicitly and version it.

The current Stage 5 EPS rule remains unchanged: `NET_PROFIT` is not presumed to be profit attributable to common shareholders. The query migration must not weaken the existing fail-closed behavior.

## 10. Query output shape and deterministic selection

Recommended logical output per selected fact:

```text
SelectedFinancialObservation:
  financial_fact_id
  company_id (resolved and validated)
  period_id
  jalali_period_start/end
  temporal_kind
  duration_basis
  months_length
  metric_id / metric_code
  dimension_set_id / canonical_key
  value_integer
  value_state
  canonical_unit/currency/basis
  report_version_id
  publication_datetime
  template_version_id
  interpretation_standard_version_id
```

The period-series query returns one observation per:
`(period identity, metric binding, selected dimension set)`.

The latest-facts query derives its values from that period series; it must not implement a second independent selection algorithm.

Deterministic order:
1. period chronological order by Jalali boundaries;
2. metric code;
3. ReportVersion ranking;
4. publication datetime;
5. stable ID only as a final tie-break when source semantics guarantee equivalent candidates.

If the last tie-break would conceal a semantic conflict, fail closed instead.

## 11. Acceptance and regression requirements

Before switching Stage 5 to the new table, add tests proving:

1. Publication exactly at cutoff is included; one instant after cutoff is excluded.
2. A future restatement/current flag cannot leak into an earlier cutoff.
3. Audit/restatement priority precedes newest-publication tie-break; equal-ranked candidates choose newest publication.
4. A publication-time tie without a valid source tie-break fails closed.
5. Period order follows Jalali dates even when period IDs are deliberately out of chronological order.
6. Non-calendar fiscal years and Jalali year boundaries order correctly without Gregorian conversion.
7. Flow and stock facts cannot be interchanged.
8. YTD and standalone values are never silently mixed.
9. Historical revenue comparisons require comparable standalone intervals.
10. Margins require same-period, compatible-basis numerator and denominator.
11. Beginning equity selects the nearest earlier valid INSTANT fact.
12. Empty dimension set is selected by default; segment/product facts are never substituted.
13. Multiple matching dimension sets fail closed; no implicit aggregation.
14. REPORTED_NULL is omitted; genuine REPORTED_VALUE zero remains zero.
15. ZERO_FALLBACK follows explicit metric policy and is traceable.
16. Unit/currency/basis mismatch is rejected or reported unavailable, never silently converted.
17. All direct and multi-input derived provenance is preserved in runtime output.
18. Integer precision is maintained until the explicit engine adapter boundary.
19. Forecast generation performs no INSERT/UPDATE/DELETE and persists no derived output.
20. Query behavior remains deterministic across repeated runs and database insertion orders.

Owner executes tests locally. Do not claim tests pass until owner supplies the result.

## 12. Migration sequence and gates

1. Approve DB-DES-009 physical model and resolve its open period/dimension/provenance decisions.
2. Approve Stage 5 metric binding and temporal comparability rules in this document.
3. Reconcile Migration 9 source/database lineage before any schema migration.
4. Implement additive ORM/migration for the canonical fact structures.
5. Implement Excel canonical writer and end-to-end atomicity/idempotency tests.
6. Implement canonical Stage 5 query behind an explicit switch/contract; keep legacy query intact until verified.
7. Run parity/adversarial tests using real approved report versions and independent-period workbooks.
8. Switch Stage 5 read path only after evidence; then separately authorize legacy table retirement if all environments and consumers are reconciled.

No dual-write and no unverified union of legacy/new fact rows.

## 13. Decisions and open gates

| Topic | Contract recommendation | Status |
|---|---|---|
| PIT cutoff | publication <= cutoff; apply approved version ranking | PROPOSED |
| Equal-ranked version tie | newest publication wins | OWNER-DECIDED |
| Period order | Jalali boundaries, never period ID | PROPOSED |
| Dimension selection | explicit metric binding; empty set default; fail on ambiguity | PROPOSED |
| Duration comparability | fact-level duration_basis; no YTD/standalone or length mixing | PROPOSED |
| Stock selection | latest/nearest prior INSTANT | PROPOSED |
| NULL / zero / fallback | three distinct states and metric policy | OWNER-DECIDED / PROPOSED query behavior |
| Provenance | preserve direct fact IDs and all inputs of runtime derivations | PROPOSED |
| Derived output persistence | none; runtime-only | OWNER-DECIDED |
| Numeric conversion | INTEGER/Decimal until explicit engine adapter | PROPOSED |
| Migration 9 | resolve before migration | OPEN BLOCKER |

## 14. Outcome

DB-DES-010 defines the proposed query contract and identifies several correctness improvements required beyond a mechanical table rename: Jalali chronological ordering, approved report-version ranking, dimension selectors, temporal comparability and complete multi-input runtime provenance.

No ORM, migration, production code, database data or tests were changed. No tests were run. Owner review is required before implementation.



---

### Absorbed: DB_TEST_002_CORRECTION.md

# DB-TEST-002-CORRECTION — Stage 6 fixture alignment

Status: `OWNER_ACCEPTED`; Task DB-TEST-002 remains PARTIAL

## Cause

The prior owner-run command initially recorded 42 failures and 125 passes. After this correction, the owner reran the exact command and reported `167 passed in 55.40s`. This is acceptance evidence for the corrected Stage 6 suites; DB-TEST-002 remains PARTIAL because production integration and physical persistence limitations remain. All 42 failures in the three Stage 6 suites shared the same setup error: test helper `_record()` supplied `forecast_id` and `forecast_version` to `ForecastRecord`, whose runtime dataclass does not define either field. The current contract uses natural forecast fields; database identity and version assignment are not part of `ForecastRecord`.

## Changes

- `src/tests/test_stage6_p25_selection.py`: removed both unsupported fixture fields. Replaced the database-ID key test with a contract test showing that EvaluationKey changes when any of its forecast identity fields change, while changing forecast output revenue does not change identity.
- `src/tests/test_stage6_p25_adversarial.py`: removed both unsupported fixture fields. The conflicting-duplicate case now uses two records with the same contract identity and different revenue values, retaining the fail-closed quarantine assertion.
- `src/tests/test_stage6_evaluation_foundation.py`: removed both unsupported fixture fields.

Three fixture helpers were corrected and two existing test cases were updated to preserve meaningful coverage. The three files retain their 55 test function definitions (13, 18, and 24 respectively); no tests were deleted or skipped. Existing PIT, actual selection, scenario, horizon, model version, quality, and quarantine assertions remain in place.

No production code, schema, ORM, migration, or database files were changed.

## Verification and owner command

Tests were not run by this agent, as required by `PROMPT.md`. Static verification confirmed that all three files parse, no `ForecastRecord` fixture or override passes `forecast_id` or `forecast_version`, and `git diff --check` is clean.

Owner command:

```powershell
.\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_codal_retire_001_20261121 src/tests/test_codal_extraction.py src/tests/test_codal_digit_normalization.py src/tests/test_excel_adapter.py src/tests/test_excel_canonical_input.py src/tests/test_excel_template_matching.py src/tests/test_excel_source_reader.py src/tests/test_excel_observation_dto.py src/tests/test_canonical_ingestion_admission.py src/tests/test_market_fx_atomic_ingestion.py src/tests/test_stage6_p25_selection.py src/tests/test_stage6_p25_adversarial.py src/tests/test_stage6_evaluation_foundation.py
```

Owner acceptance: the owner executed the command above and reported `167 passed in 55.40s`. The corrected suites are accepted. DB-TEST-002 is not fully DONE while the broader integration and production persistence limitations remain.

## Final closure reconciliation — 2026-12-07

**Task 018 / DB-TEST-002: DONE (isolated ingestion and PIT regression scope).** This addendum supersedes the earlier statement that the task must remain PARTIAL solely for production persistence or operational acceptance. The test scope now has owner-run evidence for the ingestion/PIT batch (135 passed, Master Packet §9.78), the canonical Writer integration/readback/rollback module (23 passed, §9.79), and subsequent broader regression (420 passed, §9.90). Coverage includes multi-period temporal semantics, report-version PIT selection, replay/conflict, approval resolution, canonical persistence/readback and transaction rollback.

Production workbook/template/semantic approval is not a test-suite defect and remains in Tasks 016/033; operational migration acceptance remains in Tasks 012/013; Stage 5 downstream consumer contract remains in Task 019. ChatGPT did not run tests, access an operational database, or execute migrations.



---

### Absorbed: DB_TEST_002_INGESTION_PIT_TESTS.md

> **2026-11-21 reconciliation:** PDF corpus coverage described in historical notes below is retired. The retained CODAL persistence and PIT contracts now use synthetic parsed-row DTOs in src/tests/test_codal_extraction.py. The active owner command below excludes PDF suites. See DB_CODAL_RETIRE_001_EXCEL_CSV_ONLY_RETIREMENT.md.
# DB-TEST-002 — Ingestion and Point-in-Time Test Increment

## Prompt 13 coverage review (2026-12-06)

Task 018 remains **PARTIAL**. No tests were executed for this review. The existing suite contains the coverage below; the new Prompt 13 integration file is listed in DB_TEST_003.

| Requested area | Existing test coverage | Remaining gap |
|---|---|---|
| Period and temporal semantics | `test_excel_canonical_input.py`, `test_excel_adapter.py`, and `test_canonical_writer.py` cover INSTANT/DURATION, YTD/STANDALONE, multiple explicit periods, Jalali validation, monthly/periodic rules, and a non-Farvardin fiscal start. | Fiscal-calendar and persistence-boundary cases use database fixtures and were not executed in this task. The Excel input contract does not select report periods automatically; selections remain explicit inputs. |
| Report-version choice and point-in-time | `test_canonical_writer.py`, `test_codal_extraction.py`, `test_stage6_p25_selection.py`, and `test_stage6_evaluation_foundation.py` cover corrections/supersession, retained versions, publication cutoffs, ordering, and ambiguous ties. | Canonical Excel admission accepts a supplied revision; it does not implement a general current-version selector. Database-backed writer cases were not executed. |
| Source and template identity | `test_sha256_contract.py`, `test_excel_template_matching.py`, `test_excel_canonical_input.py`, and `test_excel_adapter.py` cover digest syntax, source/template fingerprints, version identity, replay, and changed-source rejection. | Live catalog approval inheritance/invalidation remains dependent on database approval resolution. |
| Approval and admission | `test_approval_gate.py`, `test_canonical_ingestion_admission.py`, and `test_canonical_writer.py` cover fail-closed scopes, atomic rejection, controlled report types, and zero-fallback approval. | Full live approval-catalog scope resolution requires database-backed rows and was not exercised here. |
| Numeric behavior | `test_financial_numbers.py`, `test_excel_canonical_input.py`, `test_canonical_ingestion_admission.py`, and `test_canonical_writer.py` cover Decimal precision, digit scripts, parentheses, zero classes, float rejection, integer bounds, and integer-persistence rounding. | Writer boundary cases depend on the existing database fixtures and were not executed. |

The test files cited above already exist in the working tree; this review adds no duplicate unit assertions. Owner execution remains pending. No database compatibility or physical persistence claim is made.

## Status

Task 018 is **PARTIAL**. One new synthetic end-to-end regression now verifies a multi-period workbook through the Excel adapter and canonical admission boundary. This increment reuses focused existing tests for the other required behaviors instead of duplicating their assertions. No tests were run by the agent.

## New coverage

Added `test_multi_period_report_preserves_explicit_ytd_and_standalone_semantics` in `src/tests/test_excel_adapter.py`. It creates a synthetic workbook with two values for one metric, applies explicit selections at two exact coordinates, and submits different Jalali date ranges and duration bases. It asserts the admitted logical plan retains two separate fact identities, the correct YTD and STANDALONE labels, each source coordinate, and both values.

## Existing focused coverage reused

- `test_excel_canonical_input.py` and `test_excel_adapter.py`: explicit INSTANT/DURATION and YTD/STANDALONE semantics, incomplete or ambiguous temporal selections, approved matching, and provenance.
- `test_canonical_ingestion_admission.py`: all-or-nothing batch rejection, identical replay, changed-payload conflict, correction as a new version with prior-version preservation, provenance conflicts, explicit mapping approvals, BLANK/zero/ZERO_FALLBACK distinctions, and raw/calculated record rejection.
- `test_codal_extraction.py`: synthetic parsed-row coverage for ReportVersion chain, replay/idempotency, and publication-time PIT behavior against the existing CODAL persistence path.
- `test_market_fx_atomic_ingestion.py`: atomic multi-row batches, replay/conflict, rollback on commit failure, and audit failure behavior for existing Market/FX writers.
- `test_stage6_p25_selection.py`, `test_stage6_p25_adversarial.py`, and `test_stage6_evaluation_foundation.py`: deterministic publication-order selection, tie handling, future-version exclusion and PIT leakage status.

## Gaps and limits

The canonical Excel admission boundary produces a non-executable plan (`execution_allowed=False`) and has no ORM writer. Therefore this Task cannot test physical canonical Excel commit/rollback or writer audit-state behavior. No approved real Excel template or production semantic mappings are available. The synthetic regression does not establish production mapping correctness. SQLite and test fixtures do not establish production-database concurrency or cross-database behavior.

Task 017 remains **PARTIAL**. Owner-reported acceptance was **23 passed in 76.32s (0:01:16)** for:

```powershell
.\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_task017_20261120 src/tests/test_task017_model_constraints.py src/tests/test_stage1_database_integrity.py
```

Task 017 remains PARTIAL because the FinancialPeriod model has no Jalali constraint, supported-schema coverage is limited, SQLite composite uniqueness has a NULL-related gap, and production/concurrency behavior is not proven.

## Owner command for Task 018

```powershell
.\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_task018_20261121 src/tests/test_excel_adapter.py src/tests/test_excel_canonical_input.py src/tests/test_canonical_ingestion_admission.py src/tests/test_codal_extraction.py src/tests/test_codal_digit_normalization.py src/tests/test_market_fx_atomic_ingestion.py src/tests/test_stage6_p25_selection.py src/tests/test_stage6_p25_adversarial.py src/tests/test_stage6_evaluation_foundation.py
```

## Exact changed files

- `src/tests/test_excel_adapter.py`
- `database/reports/DB_TEST_002_INGESTION_PIT_TESTS.md`
- `database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md`
- `reply.md`


## Owner-run focused regression evidence — 2026-12-06

The owner executed:

```powershell
.\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_task019_20261206 src\tests\test_excel_canonical_ingestion_integration.py src\tests\test_excel_adapter.py
```

**Result: 19 passed in 4.06s.** This is evidence for the selected Excel integration and adapter modules only. It does not constitute execution of the broader Task 018 owner command listed above, nor does it close the full ingestion/PIT coverage matrix. Task 018 remains **PARTIAL**.


## Owner-run broad Task 018 regression evidence — 2026-12-06

The owner executed the full prescribed Task 018 focused-suite command after correcting the two stale `report-periodic` fixtures in `src/tests/test_canonical_ingestion_admission.py` to the controlled `PERIODIC_FINANCIAL` report type:

```powershell
.\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_task018_20261206 src\tests\test_excel_adapter.py src\tests\test_excel_canonical_input.py src\tests\test_canonical_ingestion_admission.py src\tests\test_codal_extraction.py src\tests\test_codal_digit_normalization.py src\tests\test_market_fx_atomic_ingestion.py src\tests\test_stage6_p25_selection.py src\tests\test_stage6_p25_adversarial.py src\tests\test_stage6_evaluation_foundation.py
```

**Owner result: 135 passed in 249.00s (4:09); zero failures.** This is owner-run regression evidence for the nine listed test modules. The two obsolete report-type fixture values were corrected without changing production behavior.

Task 018 remains **PARTIAL**. This run does not close the remaining canonical-writer/database-backed boundary cases or establish live approval-catalog resolution, canonical Excel ORM persistence, or production database behavior. Task 019 remains independently **PARTIAL** for its live catalog, physical writer, transaction, and downstream compatibility blockers. No database or migration operation was performed; tests were run by the owner, not ChatGPT or the Agent.


## Owner-run canonical Writer regression evidence — 2026-12-06

The owner executed the canonical Writer test module after updating its clean-lineage migration-head expectations from version 13 to version 15, matching the current clean migration list. The test-only correction changed four migration-head assertions and the expected applied-version range; no production migration or runtime code was changed.

```powershell
.\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_task018_writer_20261206 src\tests\test_canonical_writer.py
```

**Owner result: 23 passed in 628.73s (10:28), zero failures.** This module includes the synthetic XLSX Reader/Matcher/Admission/Writer/readback path; canonical fact and provenance persistence in its isolated test database; Jalali period and fiscal-calendar validation; monthly versus periodic YTD rules; approved blank-zero fallback; replay/conflict behavior; report-version correction and publication-time PIT selection; audited/unaudited quality ordering; explicit report-type reads; approved calendar/metric bindings; whole-batch rollback; and database fact-identity/value-state constraints. The migration assertions now expect the current clean-lineage head of 15, including the versions 1–15 sequence where applicable.

This is owner-run evidence against the test module's isolated temporary SQLite databases. It is not a migration or schema acceptance run against the owner's operational database, and it does not prove production database concurrency or cross-database behavior. It also does not close the live approval-catalog/template-catalog resolution and production canonical Excel workflow gaps.

Task 018 / DB-TEST-002 remains **PARTIAL**. The 23 passing Writer tests supplement the 135 passing tests recorded above, but the remaining live catalog and production-environment acceptance criteria remain open. Task 019 / DB-TEST-003 and Task 015 / DB-ING-002 remain independently **PARTIAL**; no status upgrade is inferred. The owner ran the tests; neither ChatGPT nor the Agent ran them.

## Canonical Writer evidence reconciliation — 2026-12-06

The owner-run **23 passed** result for `src/tests/test_canonical_writer.py` (Master Packet §9.79) supersedes earlier gap wording that canonical Excel ORM persistence, database-backed approval resolution, or whole-batch writer rollback had not been exercised at all. The module includes a synthetic XLSX → Reader/Matcher/Admission → template catalog/lifecycle approval → canonical Writer → readback path, uses actual approval resolution against seeded temporary SQLite rows, and tests report-version rollback. The broader Task 018 owner run remains **135 passed** across the nine modules listed in §9.78.

The evidence is deliberately bounded: temporary SQLite fixtures only; no owner operational database, production concurrency, cross-database behavior, or approved production workbook/mapping set. Task 018 therefore remains **PARTIAL**, but the remaining gap is production/operational acceptance and representative approved production inputs—not absence of a canonical writer or absence of all database-backed writer tests. No operational database or migration was accessed or changed; no tests were run by ChatGPT.

## Current-source writer and atomicity amendment — 2026-12-13

Earlier sections describe the Excel admission-only boundary before the canonical writer was added. Those statements are historical and are superseded by current source:

- src/ingestion/canonical_writer.py::ingest_excel_source now orchestrates the durable STARTED audit, Excel adapter, template repository, approval gate, admission and transactional writer.
- write_canonical_plan persists canonical ReportVersion, per-fact CanonicalFinancialPeriod, CanonicalFinancialFact and provenance in one transaction; failure rolls back canonical writes and marks the same Run FAILED separately.
- src/tests/test_canonical_writer.py::test_synthetic_xlsx_runs_reader_match_admission_writer_and_readback exercises the complete synthetic path through readback. The separate test_excel_canonical_ingestion_integration.py is intentionally adapter-boundary coverage and stops at CANONICAL_PLAN_READY.
- The owner-run 23-pass canonical Writer result recorded above includes this synthetic path and database-backed temporary SQLite approval/template rows. It does not prove a production UI caller, owner-approved production workbook, live catalog completeness, operational database behavior or production concurrency.
- The owner-run 135-pass Task 018 command includes test_market_fx_atomic_ingestion.py; current Market/FX code now rejects a hard-error batch as a whole and uses a durable STARTED/FAILED audit boundary. The old partial-acceptance description in DB-DES-005 §§13.2–13.4 is superseded by its 2026-12-13 current-service crosswalk.
- Legacy CODAL raw persistence remains distinct and retains its durable-STARTED/replay/late-arrival gaps; this amendment does not close Task 010 or Task 018.

Task 018 remains PARTIAL. This amendment records current source/test evidence only; it does not change Task status or claim new owner execution. No tests, migrations, SQLite/PRAGMA or operational database actions were run by the agent.

## W3 source reconciliation and implementation delivery — 2026-12-23

This section records the final source-backed implementation package for the authorized W3 scope. It does not change formal Task ACs or Master Packet statuses. No gate, test, migration, database, or Git command was run; the owner requested to run gates and tests.

### Delivered code and regression coverage

- Legacy CODAL ingestion now requires a stable tracking ID, validates the publication and report identity, checks every explicit per-fact period belongs to the company, and compares the full normalized payload on same-publication replay. Exact replay is counted as duplicated; changed-payload replay is rejected. Older late arrivals fail closed because the legacy model has no approved reconciliation relationship. Later publications retain prior versions and supersession history.
- Legacy PIT selection now excludes post-cutoff versions and refuses to select among multiple versions when the legacy schema cannot represent audit status. Publication-time ties also fail closed; database ID and version number do not resolve business ambiguity. Forecast queries select one coherent version per logical Report before reading facts and reject ambiguous facts.
- Canonical PIT selection now selects one quality-ranked version per logical CanonicalReport before reading facts. It no longer fills missing facts from an older version of that same report. If distinct logical reports claim the same report-type/scenario/period/metric/dimension identity, the query raises a stable ambiguity error.
- Regression tests were added or updated in `test_codal_extraction.py`, `test_stage1_rules.py`, `test_canonical_writer.py`, and `test_stage5_forecast.py` for payload replay, late arrivals, per-fact periods, unknown legacy audit status, version ties, canonical version isolation, cross-report ambiguity, and the changed query-row shape.
- No schema migration or database change was made. Canonical metadata still cannot represent UNKNOWN audit/restatement state; resolving that requires explicit schema-owner authorization. The legacy API/path remains a compatibility surface distinct from the current canonical XLSX intake.

### Remaining owner evidence and formal disposition

Tasks 002, 004, 008, and 010 remain **PARTIAL / NOT BASELINED**. The implementation above closes source-level gaps that fit the existing models, but it does not establish formal acceptance. One configured local installed-schema inventory is recorded in Master Packet §9.235; approved multi-period source/revision evidence, sanitized real ReportVersion evidence, current full-W3 test attribution, and authoritative Task-level AC baselines remain open. No criteria were marked MET from source presence or unrun tests. Overall Wave closure remains OPEN.

The source review was based on repository HEAD `17a83e3355b4f384a6980a5844f19a0689959ef0`; the user's pre-existing changes to `prompt.md` were preserved. The previously owner-reported 582-pass / 18-module result is not attributed to this revision. Tests below are authored/updated but not executed by the assistant.

### Consolidated owner verification command

This command includes the contracted W3 modules and current API, CODAL, legacy PIT, canonical writer/query, and share-route coverage. Run it from the repository root when ready:

```powershell
.\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_w3_owner_20261223 src\tests\test_period_assignment.py src\tests\test_canonical_writer.py src\tests\test_canonical_queries.py src\tests\test_excel_canonical_input.py src\tests\test_excel_adapter.py src\tests\test_canonical_ingestion_admission.py src\tests\test_codal_extraction.py src\tests\test_stage1_rules.py src\tests\test_stage6_p25_selection.py src\tests\test_stage6_p25_adversarial.py src\tests\test_stage6_evaluation_foundation.py src\tests\test_market_fx_atomic_ingestion.py src\tests\test_ingestion_fx.py src\tests\test_ingestion_ohlc.py src\tests\test_share_history_ui.py src\tests\test_canonical_share_history.py src\tests\test_canonical_stage5_adapter.py src\tests\test_stage5_forecast.py src\tests\test_report_type_contract.py src\tests\test_api_codal_drafts.py src\tests\test_api_client.py src\tests\test_api_companies.py src\tests\test_api_users_shares.py
```

### Owner test-result follow-up — 2026-12-23

The initial owner run was recorded as **640 passed, 3 failed**. The three failures were addressed: the distinct-report regression fixture now has an approval with the correct ReportVersion scope; canonical version selection checks ties only at the highest quality/publication rank; and legacy CODAL datetime validation uses a stable datetime type reference. The owner later reported **643 passed, 0 failed**. A still later owner message reported **644 passed in 448.15s (7:28)**. No raw transcript, exact command, or tested SHA was supplied for the 644 result, so it is recorded as owner-reported evidence and is not attributed to a specific revision. The assistant did not run the suite.

## Final W3 reconciliation — OPEN / OWNER BLOCKED (2026-12-23)

### Wave closure rule applied

The Wave Execution Plan §10 separates Wave closure from member-Task status and requires the contracted work, report, checklists, evidence, and residual Task states to be reconciled. Its §11 also requires objective exit evidence and exact residual owner dependencies. The current execution-status rule later in the plan explicitly says a Wave remains open while any member Task is PARTIAL/OPEN or an authoritative Outcome/AC is unmet. Tasks 002, 004, 008, and 010 are all still formally PARTIAL, so the current plan does not support closing W3 while those member outcomes remain unresolved. The W3 report records its administrative reconciliation checklist as complete (6/6). The current Wave Plan status snapshot reports W3 as OPEN / NOT BASELINED but does not publish a per-Wave checklist count; therefore there is no supported 5/6-versus-6/6 discrepancy and no checklist-count edit is required in the Wave Plan. **W3 therefore remains OPEN — OWNER BLOCKED.** This disposition does not change any Task status or imply that test count is an AC denominator.

### Current evidence matrix

| Task / linked contract | Current source | Test evidence | Owner evidence | Remaining gap and disposition |
|---|---|---|---|---|
| 002 — Report identity and period ownership | `src/ingestion/service.py` validates stable legacy tracking identity, replay payload, late arrivals, and each fact's period; canonical per-fact period paths remain in the Excel writer. | Historical 644-pass run plus later focused CODAL and Stage5 owner results; no SHA was supplied. | One configured local SQLite inventory is recorded in Master Packet §9.235; canonical calendar/data tables are empty. | No formal numbered Task AC set; approved real multi-period source/revision evidence remains absent. Task remains PARTIAL. |
| 004 — PIT and ReportVersion selection | `src/core/point_in_time.py`, `src/forecast/queries.py`, and `src/forecast/canonical_queries.py` apply cutoff visibility, coherent version selection, and ambiguity failures. `load_canonical_financial_facts()` rejects non-boolean `is_audited` / `is_restated` values with `CANONICAL_VERSION_FLAGS_UNKNOWN`; booleans still cannot persist UNKNOWN as a distinct state. | Historical 644-pass run plus later focused CODAL and Stage5 owner results; no SHA was supplied. | No sanitized real ReportVersion rows found in the repository. | No formal numbered Task AC set; real identity/publication/correction/replay evidence remains unresolved. A schema change is not needed for current fail-closed read behavior; persistent UNKNOWN representation remains a separate decision if required. Task remains PARTIAL. |
| 008 — FinancialPeriod and temporal semantics | Current period assignment and canonical writer preserve explicit per-fact Jalali periods and temporal basis; canonical physical checks do not establish Jalali leap/day validity for direct SQL. No migration was authorized. | Historical 644-pass run plus current focused Stage5 owner result; neither has a supplied tested SHA. | Master Packet §9.235 records one read-only local target with empty canonical calendar/data tables; approved real multi-period grouping remains absent. | DB-DES-003 §12 remains linked contract material, not a formal Task baseline. Any direct-SQL enforcement change requires separately authorized physical-schema scope. Task remains PARTIAL. |
| 010 — Ingestion atomicity and manual ShareHistory | Market/FX and canonical Excel writers retain whole-batch transaction boundaries; legacy CODAL changes are present. The current ShareHistory API caller attributes entries to its authenticated principal and owns the transaction. No active CorporateAction writer/caller was found in reviewed source. | Related atomic ingestion, CODAL and share-history tests are reported within the 644-test run. The separate 32-test owner report from 2026-12-18 remains bounded evidence only. | Owner selected manual ShareHistory option A. No further CorporateAction path is inferred. | DB-DES-005 §11 remains linked, not formally promoted to Task ACs; broader Task acceptance and exact 644-run command/revision evidence remain outstanding. Task remains PARTIAL. |

### Consolidated owner inputs still needed

1. **Formal Task baseline authority:** for 002/004, provide any existing authoritative numbered AC source or approve a separately labeled clarification. For 008/010, explicitly confirm whether DB-DES-003 §12 and DB-DES-005 §11 are to become formal Task baselines. Until then, the Wave and Task acceptance percentages remain NOT BASELINED.
2. **Tasks 002/008:** provide an already-approved multi-period source/revision identity with redacted header-to-period groups and no financial values. The configured local installed-schema evidence is already recorded in Master Packet §9.235; provide another inventory only for a different configured environment or changed target.
3. **Task 004:** provide a sanitized Report/ReportVersion identity table with stable pseudonymous keys, publication timestamps, audit/restatement state including UNKNOWN, and correction/replay/supersession links. Omit titles, raw payloads, and financial values.
4. **Current W3 test attribution:** the old 644-pass transcript lacks exact command/SHA, and subsequent source/test changes followed it. Provide the current full W3 partition transcripts (commands, counts, durations) and tested SHA when available. Focused results, including Stage5 314 passed in 4.99s, do not substitute for that current full-suite evidence. The assistant did not run or repeat tests.

No further ShareHistory policy choice is requested: option A is settled. No CorporateAction writer is requested or presumed. No migration, schema, operational database, or data change was made. No tests were run by the assistant.

## Source delivery addendum — 2026-12-23

The legacy CODAL replay check now compares report-level `title` and `source_url` as well as the complete multiset of persisted facts and the restatement flag. A replay at the same tracking identity and publication time with changed report metadata fails with `CODAL_REPLAY_CONFLICT`; it cannot be counted as a duplicate. Added parameterized regression coverage for title and URL changes in `src/tests/test_codal_extraction.py`.

Focused command: `.\.venv\Scripts\python.exe -m pytest -q src\tests\test_codal_extraction.py`. It was not run at the user's instruction. The historical owner-reported 644-pass result predates this change and is not attributed to current HEAD.

The current source review confirmed that canonical PIT still fails closed with `CANONICAL_VERSION_FLAGS_UNKNOWN` for non-boolean audit/restatement flags. Existing canonical financial period date guards remain in the migration lineage; the legacy `FinancialPeriod` ORM has date ordering, type, and identity constraints but does not enforce Jalali leap/day validity. No schema or migration was added. Manual ShareHistory remains caller-transaction-owned and its application API supplies authenticated-principal attribution; no active `CorporateAction` writer or caller was found under `src/`.

W3 remains **OPEN — OWNER BLOCKED / NOT BASELINED**. Formal Task AC authority, approved multi-period source evidence, sanitized real ReportVersion identity evidence, and current full-W3 test attribution remain unresolved. The configured local installed-schema inventory is already recorded in Master Packet §9.235; the inspected canonical calendar/data tables are empty. The source change closes an engineering-derived replay case but does not satisfy the remaining owner-only requirements or change formal Task statuses. The requested `database/reports/waves/TASK_CHECKLIST_REGISTER.md` does not exist in this checkout, so no replacement file was created.

### Owner-run focused verification — 2026-12-23

The owner supplied the result for `.\.venv\Scripts\python.exe -m pytest -q src\tests\test_codal_extraction.py`: **15 passed in 2.98s**. This verifies the CODAL module containing the two new metadata replay cases. No failure was shown in the supplied output; warning details and tested SHA were not supplied. The assistant did not run or repeat the test. This focused result does not replace the consolidated W3 evidence or resolve W3 owner-only closure dependencies.

## ShareHistory transaction-ownership correction — 2026-12-23

A current-source review found that `record_share_observation()` translated an `IntegrityError` by calling `session.rollback()`, which could discard unrelated pending work in the caller-owned transaction. The service now isolates the insert/refresh in a nested transaction and leaves outer-transaction disposition to the caller. Its docstring also matches the current boundary: authenticated API routes derive `recorded_by` from the authenticated principal; trusted direct callers provide actor identity themselves.

Added `test_share_observation_integrity_conflict_preserves_caller_transaction` in `src/tests/test_canonical_share_history.py` to cover the failed-write boundary and preservation of unrelated caller work. It was not run, per instruction. Suggested command: `.\.venv\Scripts\python.exe -m pytest -q src\tests\test_canonical_share_history.py`.

Task 010 remains PARTIAL / NOT BASELINED because formal Task-level acceptance authority and broader owner evidence remain unresolved. The technical source gap above is addressed; no test result is claimed. W3 remains OPEN under the Wave Execution Plan. No schema, migration, operational database, or data changed.
### Owner-run ShareHistory regression — 2026-12-23

The owner supplied **27 passed in 4.72s** for the previously provided command `.\.venv\Scripts\python.exe -m pytest -q src\tests\test_canonical_share_history.py`. This includes `test_share_observation_integrity_conflict_preserves_caller_transaction`. The agent did not run or repeat the test. No tested SHA was supplied, so the result is not attributed to a revision. Task 010 remains PARTIAL and W3 remains OPEN under the existing formal acceptance rule.

### ShareHistory savepoint flush isolation correction — 2026-12-23

A follow-up review identified one remaining SQLAlchemy edge case in the nested-transaction implementation: `Session.begin_nested()` flushes pending caller state before creating the savepoint. If that implicit flush raised `IntegrityError`, the service's handler could incorrectly translate an unrelated caller failure to `SHARE_OBSERVATION_CONFLICT`. The service now explicitly flushes caller-owned pending state before entering the `try` block; only an `IntegrityError` from the ShareObservation savepoint operation is translated. The caller remains responsible for the outer transaction. No schema or migration changed.

The previously owner-reported 27-pass result predates this follow-up source correction and is not evidence for the new revision. Focused owner verification is pending. Run: `.\\.venv\\Scripts\\python.exe -m pytest -q src\\tests\\test_canonical_share_history.py`. The assistant did not run tests. Task 010 remains PARTIAL / NOT BASELINED and W3 remains OPEN under the existing exit rule.

Owner-run verification after the pre-savepoint flush correction: **27 passed in 3.34s** for `.\\.venv\\Scripts\\python.exe -m pytest -q src\\tests\\test_canonical_share_history.py`. This result verifies the current focused ShareHistory module after the correction. No tested SHA was supplied, so no exact revision attribution is made. The assistant did not run or repeat the test. Task 010 remains PARTIAL / NOT BASELINED and W3 remains OPEN under the existing acceptance rule.

### Latest owner-run ShareHistory result — 2026-12-23

The owner subsequently supplied **27 passed in 4.47s** for the same focused command, `.\\.venv\\Scripts\\python.exe -m pytest -q src\\tests\\test_canonical_share_history.py`. This supersedes the earlier 27-pass timing as the latest reported run. No raw transcript or tested SHA was supplied; this result is owner-reported and is not attributed to the repository baseline. The assistant did not run or repeat the test. Task 010 remains PARTIAL / NOT BASELINED and W3 remains OPEN pending formal acceptance authority and the remaining owner evidence.

### Caller flush failure regression — 2026-12-23

Added `test_share_observation_does_not_translate_unrelated_caller_flush_failure` in `src/tests/test_canonical_share_history.py`. It verifies that an unrelated pending caller uniqueness failure propagates as `IntegrityError`, rather than being translated to `SHARE_OBSERVATION_CONFLICT`. The test has not been run. The owner-reported 27-pass run above predates this regression and does not verify it. Focused command: ` .\\.venv\\Scripts\\python.exe -m pytest -q src\\tests\\test_canonical_share_history.py` (remove the leading space before running). Task 010 remains PARTIAL / NOT BASELINED and W3 remains OPEN.

Owner subsequently supplied **28 passed in 4.29s** for the focused ShareHistory test module, after the new regression was added. This supersedes the earlier owner-reported counts for the module and is recorded as owner evidence. No command transcript or tested SHA was supplied, so it is not attributed to a specific revision. The assistant did not run or repeat the test. Task 010 remains PARTIAL / NOT BASELINED and W3 remains OPEN pending formal acceptance and remaining owner evidence.

### Regression boundary refinement — 2026-12-23

Review after the 28-pass report found that the first regression version could fail during an earlier ORM query autoflush, before reaching the explicit flush that was moved outside the ShareObservation savepoint handler. The test now preloads the relevant identity-map rows and suppresses query autoflush for its scalar lookup, so the injected unrelated uniqueness failure reaches the explicit pre-savepoint flush. The 28-pass owner result predates this refinement and does not verify the current test body. The refined test remains unrun. The focused command remains ` .\\.venv\\Scripts\\python.exe -m pytest -q src\\tests\\test_canonical_share_history.py` (remove the leading space before running).

### Later CODAL publication metadata guard — 2026-12-23

Source review found that a later publication under an existing CODAL tracking identity could supply a changed `title` or `source_url`. Since both fields are stored on `Report` and not on `ReportVersion`, the ingestion path previously accepted the version but retained the old metadata. `ingest_codal_report()` now rejects this case with `CODAL_TRACKING_ID_CONFLICT`; same-publication metadata changes continue to fail as `CODAL_REPLAY_CONFLICT`. Added parameterized regression coverage in `src/tests/test_codal_extraction.py` for title and URL changes on a later publication. These new CODAL cases have not been run. Command: ` .\.venv\Scripts\python.exe -m pytest -q src\tests\test_codal_extraction.py` (remove the leading space before running). The earlier owner-reported CODAL 15-pass result predates these cases and does not verify them.

### Owner-run focused verification after the latest regressions — 2026-12-23

The owner supplied these latest module results after the ShareHistory flush-boundary refinement and the later-publication CODAL metadata guard:

- `\.venv\Scripts\python.exe -m pytest -q src\tests\test_canonical_share_history.py`: **28 passed in 3.60s**.
- `\.venv\Scripts\python.exe -m pytest -q src\tests\test_codal_extraction.py`: **17 passed in 3.12s**.

These owner-provided results supersede earlier reported counts and timings for the corresponding modules. No tested SHA was supplied, so neither result is attributed to an exact revision. The assistant did not run or repeat tests. These are focused module results, not the complete W3 suite; formal acceptance authority and the remaining installed-environment/source evidence are still open. W3 remains OPEN / OWNER BLOCKED / NOT BASELINED, and formal Task statuses are unchanged.

### CODAL caller-transaction boundary correction — 2026-12-23

Further Task 010 review found that legacy `ingest_codal_report()` flushed a `STARTED` audit row before checking for caller-owned pending changes, then rolled back the Session on a later failure. This could persist or discard unrelated caller work. The service now rejects a Session with pending, dirty, or deleted objects before creating its run row, using `CODAL_SESSION_HAS_PENDING_CALLER_CHANGES`. Added `test_codal_ingestion_refuses_pending_caller_changes` in `src/tests/test_codal_extraction.py`.

The owner-reported **17 passed in 3.12s** result predates this change and does not cover the new regression. No tests were run by the assistant. Focused command: `\.venv\Scripts\python.exe -m pytest -q src\tests\test_codal_extraction.py`. Task 010 remains PARTIAL and W3 remains OPEN / OWNER BLOCKED / NOT BASELINED pending this test, the complete W3 verification gate, and the formal/owner evidence listed above.

### Market/FX principal-validation autoflush boundary — 2026-12-23

Review of the shared `create_started_run()` boundary found that the clean-Session check happened after DB-backed principal validation. Those validation queries could autoflush unrelated caller work before the check, after which the helper rolled the Session back. The guard now runs before principal validation. Added `test_market_fx_refuses_pending_work_before_principal_validation` to `src/tests/test_market_fx_atomic_ingestion.py`, using an authenticated admin principal and an unrelated pending Industry row.

This regression has not been run. Focused command: `\.venv\Scripts\python.exe -m pytest -q src\tests\test_market_fx_atomic_ingestion.py`. The previously reported W3 aggregate and focused module results predate this change and do not verify it. Task 010 remains PARTIAL; W3 remains OPEN / OWNER BLOCKED / NOT BASELINED.

### Latest owner-run CODAL and Market/FX verification — 2026-12-23

The owner supplied these results after the CODAL pending-Session guard and the Market/FX pre-authentication guard were added:

- `\.venv\Scripts\python.exe -m pytest -q src\tests\test_codal_extraction.py`: **18 passed in 4.19s**.
- `\.venv\Scripts\python.exe -m pytest -q src\tests\test_market_fx_atomic_ingestion.py`: **20 passed in 10.17s**.

These results supersede earlier reported counts for the respective modules and include the latest reported focused coverage for the two transaction-boundary regressions. No tested SHA was supplied, so the results are not attributed to an exact revision. The assistant did not run or repeat them. They do not replace the complete W3 suite or resolve formal AC and installed-environment/owner evidence. W3 remains OPEN / OWNER BLOCKED / NOT BASELINED; Task 010 remains PARTIAL.

### Current-source correction to earlier CODAL crosswalk statements — 2026-12-23

This addendum supersedes older statements in the Task 004/010 matrices and §14 that described the former CODAL behavior:

- `codal_tracking_id` is required (`CODAL_TRACKING_ID_REQUIRED`). A replay at the same publication time compares the complete persisted raw-fact signature multiset, `is_restated`, `Report.title` and `Report.source_url`; this is payload comparison, not an artifact-level fingerprint/revision identity.
- An older publication arriving after a newer one fails with `CODAL_LATE_ARRIVAL_UNRESOLVED`; a later publication that changes unversioned title/source URL fails with `CODAL_TRACKING_ID_CONFLICT`. Accepted versions follow publication chronology for current/supersession selection rather than arrival order.
- The legacy service still does not durably commit `STARTED` independently or transition that same row to FAILED after rollback. It owns commit/rollback of the passed Session and now refuses ORM `new`/`dirty`/`deleted` state before starting. No in-repository production caller was found in the reviewed source; external/dynamic reachability remains unproven.
- `Report.financial_period_id` remains the legacy report-level primary period propagated when a fact has no override; explicit line-level `period_id` values are individually validated and persisted when supplied. The canonical Excel path persists period identity per Fact.

The 18-pass CODAL result and 20-pass Market/FX result are owner-reported focused evidence for the latest regression modules. The earlier 582-pass/18-module run remains historical evidence and was not rerun after these source changes. This crosswalk correction changes no formal Task status or AC.

### CorporateAction historical PIT correction — 2026-12-23

The legacy share-history path no longer treats a missing `announcement_date` as knowable at a historical cutoff. `load_share_history()` requires a non-NULL announcement date on or before the cutoff, and `build_weighted_average_shares()` independently skips an action whose announcement date is unknown when a cutoff is supplied. The former production-path regression that asserted the action affected EPS now asserts that EPS remains on the seeded share baseline; a builder-level regression checks direct-call behavior and its diagnostic note. This follows the DB-DES-004 fail-closed rule already documented in W7. ShareCountHistory still has no publication/availability field, so its historical PIT remains unproven. Neither regression was run by the assistant; owner verification is pending. No schema, migration, database data, or formal Task status changed.

#### `zErrors.md` follow-up — fixture metadata correction

The owner-provided Stage5 run recorded in `zErrors.md` reported **302 passed, 12 failed in 5.48s**. The failures came from arithmetic-focused CorporateAction fixtures that omitted announcement dates, so the new fail-closed builder correctly excluded them. Those fixtures now explicitly declare announcement dates on or before the cutoff; the dedicated unknown-announcement regressions retain missing dates and expect exclusion. The owner subsequently reported **314 passed in 4.99s** for `\.venv\Scripts\python.exe -m pytest -q src\tests\test_stage5_forecast.py`, covering the fixture correction and PIT regressions. No tested SHA was supplied, so this is owner-reported focused evidence without exact revision attribution. The assistant did not run tests.

### CODAL failure-audit sanitization cross-check — 2026-12-23

Current-source review confirms that legacy CODAL failure auditing stores only an allowlisted stable error code. `_codal_failure_code()` returns a recognized domain code or the generic `CODAL_PERSISTENCE_FAILED`; it does not persist arbitrary exception text. The existing `test_commit_failure_rolls_back_business_rows_and_records_failed_run` exercises this fallback with a raw simulated exception message and asserts the stored generic code. This closes the source/test audit question for exception-text sanitization; it does not close the separate durable-STARTED/same-Run transition gap or Task 010 acceptance. The CODAL module's latest owner-reported result is 18 passed in 4.19s, but no tested SHA was supplied. No test was run by the assistant.


## Repository reconciliation after owner W3 delivery — 2026-12-23

This addendum reconciles the repository state at HEAD `1168a3fbbc6a9d7bd4c7fcf428c3cb5c0df831e0`. It supersedes any earlier statement in this report that the latest delivery had no commit or that its source changes were still merely local.

### Delivered revision

HEAD is `1168a3fbbc6a9d7bd4c7fcf428c3cb5c0df831e0` (parent `69897d7d686cbb4b8bd53c476c1685ad3e3d5b58`). The commit changes 13 files:

- Documentation / prompts: `database/DB_WORK_LOG.md`, `database/reports/waves/WAVE_W3_REPORT.md`, `prompt.md`, `reply.md`, and `new_prompt.md`.
- Runtime source: `src/forecast/builder.py`, `src/forecast/queries.py`, `src/ingestion/common/atomic.py`, `src/ingestion/service.py`.
- Regression tests: `src/tests/test_canonical_share_history.py`, `src/tests/test_codal_extraction.py`, `src/tests/test_market_fx_atomic_ingestion.py`, `src/tests/test_stage5_forecast.py`.

The source delta includes: fail-closed exclusion of CorporateAction rows with unknown announcement dates at historical cutoffs (query and builder); a Market/FX clean-Session guard before DB-backed principal validation; a CODAL pending-Session guard before creating/flushing its run; and the related regression/fixture changes. Existing CODAL metadata/replay guards and ShareHistory savepoint/flush-boundary changes are part of the delivered source state. The Stage5 fixtures were adjusted to declare announcement dates where arithmetic tests intend those actions to be known.

### Verification evidence and attribution

Latest owner-reported focused results recorded in the delivery are:

| Module | Result | Duration |
|---|---:|---:|
| `test_canonical_share_history.py` | 28 passed | 3.60s |
| `test_codal_extraction.py` | 18 passed | 4.19s |
| `test_market_fx_atomic_ingestion.py` | 20 passed | 10.17s |
| `test_stage5_forecast.py` | 314 passed | 4.99s |

These are owner-reported focused module runs. The exact tested SHA and raw full transcripts were not supplied; therefore they are not asserted to have tested HEAD `1168a3f`. The historical 644-pass aggregate predates this delivery and is not current full-W3 verification. The assistant did not run or repeat tests.

### Remaining work by Task

| Task | Current formal status | Work/evidence still outstanding |
|---|---|---|
| 002 — Report identity / period ownership | PARTIAL | Formal numbered Task AC authority is absent; an owner-approved real multi-period workbook/source revision with redacted header-to-period groups is still required. CODAL tracking/replay controls exist, but they do not prove artifact-level fingerprint or publisher revision identity. |
| 004 — PIT / ReportVersion | PARTIAL | Sanitized real Report/ReportVersion identity and publication/correction/replay/supersession evidence remain absent. Canonical UNKNOWN flags fail closed, but current Boolean columns cannot persist UNKNOWN as a distinct value. Legacy ShareCountHistory still lacks publication/availability metadata, so its historical PIT cannot be established from effective date alone. |
| 008 — FinancialPeriod / temporal semantics | PARTIAL | Formal Task AC authority and approved real multi-period source evidence remain absent. Application-level Jalali and temporal-basis validation exists; full month/day/leap-year validity for direct SQL is not enforced by the current physical constraints. No schema/migration change is authorized by this delivery. |
| 010 — ingestion atomicity / audit | PARTIAL | The CODAL, Market/FX and ShareHistory caller-boundary regressions are delivered, but CODAL still does not durably commit STARTED independently and transition that same run to FAILED after rollback. Its service owns commit/rollback of the passed Session; no in-repository production caller was found, so external/deployed caller reachability remains unverified. Formal Task acceptance authority and current full-W3 verification remain outstanding. ShareHistory option A remains settled; no CorporateAction writer/caller was found in the reviewed repository. |

### How much of W3 remains

- **Formal Task closure:** 0 of 4 member Tasks are formally DONE; all 4 remain PARTIAL. This is a status count, not a progress percentage.
- **Administrative report reconciliation:** the W3 report's administrative checklist is recorded as 6/6 complete. This does not satisfy technical outcomes or Task acceptance.
- **Acceptance percentage:** NOT BASELINED. Do not calculate a W3 percentage from test counts or checklist completion.
- **Technical residual:** at least the CODAL durable audit lifecycle and the ShareCountHistory historical-availability limitation remain explicit source/contract gaps; direct-SQL Jalali enforcement is also unresolved within the no-schema-change boundary.
- **Owner/evidence residual:** formal Task AC authority; approved real multi-period source/revision evidence for 002/008; sanitized real ReportVersion identity/publication/correction evidence for 004; and a current full-W3 partition run with exact commands, counts, durations and tested SHA.

No further fiscal-calendar policy decision is requested here: DB-WL-246 places that policy outside W3. No new ShareHistory option decision is requested. Any CorporateAction evidence request is limited to an actual external/deployed writer or caller, if one exists.

**Disposition: W3 remains OPEN — OWNER BLOCKED / NOT BASELINED.** The 13-file delivery advances implementation and focused regression coverage, but it does not close any of the four formal member Task statuses or satisfy the Wave exit rule. No tests, database operations, migrations or schema changes were performed by the assistant during this reconciliation.


## CODAL audit-lifecycle implementation update — 2026-12-23

The previously identified CODAL durable-audit gap has now received a source-level correction at the current repository head: `ingest_codal_report()` durably commits the STARTED run before business work; if business processing fails, it rolls back business rows and marks that same run FAILED. A separate FAILED row is used only when the initial STARTED commit itself fails, because no durable STARTED row exists in that case. Audit persistence failure is surfaced explicitly. A regression now asserts one failed run for a CODAL validation failure.

This is an implementation change, not yet verified test evidence. The focused CODAL module must be rerun by the owner; the earlier 18-pass result predates this patch. Task 010 remains PARTIAL until the regression passes and formal acceptance/evidence gates are satisfied. W3 remains OPEN / OWNER BLOCKED / NOT BASELINED.

The ShareCountHistory PIT limitation and direct-SQL Jalali constraint limitation remain unresolved under the current no-schema/migration authorization boundary. No schema, migration, production DB or data operation was performed.


## اصلاحیهٔ شواهد تست CODAL — ۲۰۲۶-۱۲-۲۳

مالک پس از اصلاح durable audit lifecycle این نتیجه را گزارش کرد:

- دستور: `\.venv\Scripts\python.exe -m pytest -q src\tests\test_codal_extraction.py`
- نتیجه: **18 passed in 2.92s**.

این نتیجه، نتیجهٔ قبلی 18 passed در 4.19s را برای اجرای متمرکز CODAL پس از اصلاح lifecycle به‌روزرسانی می‌کند. SHA دقیق checkout محلی و transcript کامل ارائه نشده است؛ بنابراین نتیجه به commit مشخصی منتسب نمی‌شود. تست را اجرا یا تکرار نکردم.

این اجرا regression مربوط به نگه‌داشتن همان رکورد durable `IngestionRun` و تغییر وضعیت آن از `STARTED` به `FAILED` را تأیید می‌کند. با این حال Task 010 همچنان PARTIAL است؛ اجرای کامل partitionهای W3 روی SHA مشخص، معیارهای پذیرش رسمی و سایر شواهد مالک‌محور باقی‌اند. W3 همچنان OPEN / OWNER BLOCKED / NOT BASELINED است.


## اجرای partitionهای W3 توسط مالک — ۲۰۲۶-۱۲-۲۳

مالک سه partition کامل زیر را گزارش کرد:

| Partition | ماژول‌ها | نتیجه | زمان |
|---|---:|---:|---:|
| 1 | 8 | 144 passed | 398.58s |
| 2 | 6 | 113 passed | 486.81s |
| 3 | 6 | 398 passed | 7.16s |
| **جمع** | **20** | **655 passed / 0 reported failures** | **892.55s** |

دستورهای دقیق اجرا:

```powershell
.\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_wave_w3_current_1 src\tests\test_period_assignment.py src\tests\test_canonical_writer.py src\tests\test_canonical_queries.py src\tests\test_excel_canonical_input.py src\tests\test_excel_adapter.py src\tests\test_canonical_ingestion_admission.py src\tests\test_company_fiscal_calendar_service.py src\tests\test_jalali_contract.py
.\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_wave_w3_current_2 src\tests\test_codal_extraction.py src\tests\test_stage6_p25_selection.py src\tests\test_stage6_p25_adversarial.py src\tests\test_stage6_evaluation_foundation.py src\tests\test_market_fx_atomic_ingestion.py src\tests\test_ingestion_fx.py
.\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_wave_w3_current_3 src\tests\test_ingestion_ohlc.py src\tests\test_share_history_ui.py src\tests\test_canonical_share_history.py src\tests\test_canonical_stage5_adapter.py src\tests\test_stage5_forecast.py src\tests\test_report_type_contract.py
```

پس از ارائهٔ نتایج، مالک خروجی git rev-parse HEAD را برابر 60845726ff7fbc0ca3bf9e54b7a19117cb90de56 گزارش کرد؛ این همان commit اصلاح fixture مالکیت دوره در آزمون Stage5 است. چون SHA قبل از شروع partitionها ارائه نشده، نتایج را به‌عنوان اجرای محلی گزارش‌شده توسط مالک، با HEAD مشاهده‌شده پس از اجرا ثبت می‌کنیم؛ ادعای قطعی مبنی بر اجرای هر سه partition روی یک SHA ثابت مطرح نمی‌شود. دستیار تست‌ها را اجرا یا تکرار نکرد.

در همان بررسی، working tree clean نبود: new_prompt.md و stage7/STAGE7_WAVE_REPORT.md تغییرکرده و پوشه‌های موقت pytest متعدد untracked بودند. این تغییرات و پوشه‌ها در این ثبت دست‌کاری یا پاک نشدند.

این نتیجه پوشش تستی ۲۰ ماژول W3 را به‌صورت owner-reported سبز می‌کند؛ اما W3 را نمی‌بندد. Taskهای 002، 004، 008 و 010 همچنان PARTIAL هستند، مرجع رسمی AC و شواهد owner-only باقیمانده حل نشده‌اند و طبق Wave exit rule وضعیت OPEN — OWNER BLOCKED / NOT BASELINED حفظ می‌شود. تعداد تست‌ها یا checklist اداری، denominator پذیرش رسمی ایجاد نمی‌کند و درصد پیشرفت اعلام نمی‌شود.

## Superseding owner-run verification addendum — 2026-12-23 (655-pass run)

This addendum supersedes the earlier 582-pass / 18-module execution record above for the overlapping test coverage. The owner subsequently reported the following three commands from the repository root:

```powershell
.\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_wave_w3_current_1 src\tests\test_period_assignment.py src\tests\test_canonical_writer.py src\tests\test_canonical_queries.py src\tests\test_excel_canonical_input.py src\tests\test_excel_adapter.py src\tests\test_canonical_ingestion_admission.py src\tests\test_company_fiscal_calendar_service.py src\tests\test_jalali_contract.py
```
Result: **144 passed in 398.58s** (8 modules).

```powershell
.\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_wave_w3_current_2 src\tests\test_codal_extraction.py src\tests\test_stage6_p25_selection.py src\tests\test_stage6_p25_adversarial.py src\tests\test_stage6_evaluation_foundation.py src\tests\test_market_fx_atomic_ingestion.py src\tests\test_ingestion_fx.py
```
Result: **113 passed in 486.81s** (6 modules).

```powershell
.\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_wave_w3_current_3 src\tests\test_ingestion_ohlc.py src\tests\test_share_history_ui.py src\tests\test_canonical_share_history.py src\tests\test_canonical_stage5_adapter.py src\tests\test_stage5_forecast.py src\tests\test_report_type_contract.py
```
Result: **398 passed in 7.16s** (6 modules).

**Reconciled result: 20 distinct modules, 655 passed, 0 reported failures, 892.55s total.** Each invocation used a distinct `--basetemp`. The owner reported `git rev-parse HEAD` after the runs as `60845726ff7fbc0ca3bf9e54b7a19117cb90de56`; no pre-run SHA was supplied, so these results cannot be asserted to have run against one unchanged revision. The owner also reported a non-clean working tree: `new_prompt.md` and `stage7/STAGE7_WAVE_REPORT.md` were modified, and multiple pytest temporary directories were untracked. These local artifacts were not modified or removed. The assistant did not run or repeat the tests.

This result supersedes the earlier 582-pass count as the latest owner-reported partition evidence. It does **not** close W3 or establish its acceptance denominator: Tasks 002, 004, 008 and 010 remain formally PARTIAL, and the Wave Execution Plan exit rule therefore keeps W3 **OPEN — OWNER BLOCKED / NOT BASELINED**. No Task status, AC, schema, migration, production database or data was changed by this reconciliation.

## Technical crosswalk correction — canonical ShareHistory PIT versus legacy fallback (2026-12-23)

A fresh source review narrows the previously stated ShareCountHistory blocker. The manual option-A path is not missing availability metadata: `CanonicalShareObservation` persists server-generated UTC `recorded_at`, corrections append a successor row, and `load_canonical_share_history()` selects the version visible at the forecast cutoff. The Stage5 service prefers this canonical path whenever a manual observation is visible by the cutoff; it returns unavailable when canonical coverage is insufficient rather than silently falling back to legacy counts. Existing owner-reported W3 partitions include `test_canonical_share_history.py`, but test results remain fixture evidence, not proof of deployed data state.

The residual PIT gap is narrower: for companies with no canonical observation visible at the cutoff, Stage5 retains the legacy `ShareCountHistory` compatibility path. That table has `effective_date` but no persisted publication/recording/availability timestamp, and `load_share_history()` filters only by effective date. Therefore a historical cutoff cannot establish when a legacy row became knowable.

**Technical disposition:** preserve the canonical manual option-A implementation as the preferred, PIT-capable path; do not add a duplicate timestamp to the canonical table and do not infer availability from `effective_date`. Keep the legacy fallback explicitly classified as a compatibility path, not as proven PIT evidence. Before Task 004/010 can claim full historical PIT correctness, the owner must either supply an authoritative availability rule and evidence for legacy rows, or authorize a separate deprecation/backfill/schema work item. No automatic backfill, migration, production-data read, or fallback behavior change is made in this W3 reconciliation. Until that disposition is approved and evidenced, the legacy fallback remains a residual blocker.

This correction supersedes any broader wording that implies all ShareHistory paths lack an availability timestamp. It does not change Task status, AC denominator, or W3 closure state.

## Stage5 caller-path audit — legacy share fallback is active and unproven (2026-12-23)

The source-level call chain was traced directly:

1. `src/forecast/service.py::generate_forecast()` in default (non-canonical) financial mode calls `_load_manual_share_base()`.
2. If no `CanonicalShareObservation` is visible by the cutoff, that helper returns `None`.
3. The service then calls `src/forecast/queries.py::load_share_history()`, followed by `src/forecast/builder.py::build_weighted_average_shares()`.
4. `load_share_history()` restricts legacy observations only by `ShareCountHistory.effective_date <= cutoff.date()`. Its returned tuple contains ORM rows and corporate actions, but no availability evidence or input-reference metadata for legacy share rows.
5. The corporate-action query does restrict `announcement_date` to non-null and no later than cutoff. This does not cure the missing availability timestamp on `ShareCountHistory`.

**Decision:** do not label this legacy result PIT-valid, and do not silently change the default path to fail closed in this documentation-only step. The default path is an active compatibility behavior; changing it to reject legacy-only companies could remove EPS/share-denominator availability from existing forecasts and is a behavioral/API acceptance change, not a harmless metadata patch. A no-schema provenance flag would improve observability but would not make the underlying row PIT-correct, so it must not be presented as a resolution.

The safe next implementation boundary is a separately reviewed, explicitly versioned Stage5 contract change: decide whether legacy-only share history is rejected for PIT-sensitive forecasts or accepted only under a declared non-PIT compatibility policy. Until then, forecasts using that fallback must not be represented as having proven share-history PIT lineage. No source code or runtime behavior was changed in this audit.


## GitHub Actions verification — exact Stage5 fixture-fix commit (2026-12-23)

GitHub Actions reports a completed `Tests` workflow for commit `60845726ff7fbc0ca3bf9e54b7a19117cb90de56` (run ID `51388013398`), triggered by `push`. The run conclusion is **success**. Its single job, `test`, also concluded **success**; the job completed the steps `Run Task 039 synthetic inventory tests`, `Run Task 040 migration and onboarding contract tests`, `Run Task 041 synthetic Market FX Jalali query contract tests`, and `Run test suite` successfully.

This is independent CI evidence tied to the exact post-fix commit SHA, unlike the owner-run 655-test partitions above, for which only a post-run HEAD was supplied. The workflow summary exposed step conclusions but not per-step pytest counts or a complete test transcript; no exact total test count is inferred from this run. The CI success does not replace owner-only deployed database/calendar/source evidence or formal Task acceptance. Tasks 002, 004, 008 and 010 remain PARTIAL; W3 remains **OPEN — OWNER BLOCKED / NOT BASELINED**. No Task status, AC, schema, migration, production data or local working-tree artifact was changed.


## Stage5 strict share-history policy — owner test-result correction (2026-12-23)

Correction to the earlier conversational report of the focused Stage5 policy verification: the owner supplied the final output for:

```powershell
.\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_stage5_share_policy src\tests\test_canonical_stage5_adapter.py src\tests\test_stage5_forecast.py
```

**Correct result: 331 passed in 3.00s.** The earlier 329-pass figure was an interim count and is superseded. The owner did not supply a tested SHA with this output; therefore no exact-revision attribution is inferred. The assistant did not run or repeat the tests.

This focused result verifies the two named Stage5 modules for the owner-tested checkout. It does not by itself prove that the new `REQUIRE_CANONICAL` policy is enabled by any production caller: the default remains `LEGACY_COMPAT`, and the reviewed API/UI paths did not establish a production `generate_forecast()` caller. No default behavior, schema, migration, production data or Task/Wave status was changed by this correction. W3 remains OPEN — OWNER BLOCKED / NOT BASELINED.


## Current-source crosswalk correction — CODAL durable Run lifecycle and Stage5 policy (2026-12-23)

A follow-up source review supersedes two stale statements in the earlier Task 010 matrix:

- **DB-DES-005 criterion 2 (durable STARTED/COMPLETED/FAILED audit):** legacy CODAL no longer rolls back the initial STARTED record and inserts a second FAILED record. `src/ingestion/service.py` now commits STARTED before business-row processing; on processing failure it rolls back business writes and transitions that same durable Run to FAILED in a separate transaction, recording counters and a sanitized failure code. If the initial STARTED commit itself fails, a best-effort fallback FAILED audit row remains the only possible path because no durable STARTED row existed. The focused CODAL regression asserts one Run row, FAILED status, failure count and sanitized code. The owner reported 18 passing CODAL tests after this change (2.92s); no tested SHA was supplied.
- **DB-DES-005 criterion 8 (minimal audit without raw payload):** CODAL failure audit now stores the sanitized failure code rather than raw source payload. Dedicated audit-field/count semantics across every active feed remain to be reconciled; this correction does not close criteria 8 or 9 globally.

The earlier matrix wording that CODAL's STARTED row is rolled back and replaced by a separate FAILED row is superseded. Remaining criterion 2/3/4/7 gates include full caller/session ownership and transaction-boundary evidence for every active or external caller, plus per-feed failure/retry acceptance. No in-repository CorporateAction writer was identified in the bounded review.

**Stage5 follow-on:** the strict `REQUIRE_CANONICAL` policy is implemented and the owner reports **331 passed in 3.00s** across `test_canonical_stage5_adapter.py` and `test_stage5_forecast.py` (corrected result; no tested SHA supplied). Its default remains `LEGACY_COMPAT`. The reviewed API/UI paths did not establish a production caller that opts into the strict policy, so the legacy fallback remains an active compatibility boundary and is not proven PIT-safe. This is not a Task 010 CODAL lifecycle fix and does not resolve the Task 004/010 legacy ShareCountHistory PIT evidence gap.

This is a current-source crosswalk correction only. It does not promote linked criteria to formal Task ACs, change Task/Wave status, or authorize schema/migration/production-data work. W3 remains OPEN — OWNER BLOCKED / NOT BASELINED.


## Task 004 read-path audit — UNKNOWN audit/restatement flags (2026-12-23)

Read-only source audit of the current `master` implementation:

- Canonical Stage5 reader: `src/forecast/canonical_queries.py::load_canonical_financial_facts` checks every version visible for the requested company/cutoff and optional report-type scope before ranking. A non-boolean `is_audited` or `is_restated` raises `CANONICAL_VERSION_FLAGS_UNKNOWN`. The report-type predicate is applied in the version query, so UNKNOWN rows in unrelated report types do not block a scoped read; regression coverage exists in `src/tests/test_canonical_queries.py`.
- Legacy Stage5 reader: `src/forecast/queries.py::_period_rows` routes visible versions through `choose_legacy_report_version`; metric-level selection in `_latest_per_metric` uses the same helper. The public `select_report_version` selector in `src/core/point_in_time.py` delegates to that helper as well. Unknown restatement state fails closed; unknown audit state fails closed when it can affect multi-version ranking. A singleton with no audit value can be selected because no audit-based comparison is needed.
- `derive_standalone_quarters` consumes already-selected DTOs and performs no report-version selection; it is not an independent DB reader/selector.
- Model declarations currently mark canonical `is_audited`/`is_restated` and legacy `is_restated` as non-nullable. Thus the defensive UNKNOWN reader guards and their unit tests do not establish that UNKNOWN values are persistable or present in an installed database. No installed-schema inspection or production DB access was performed.

Conclusion: the reviewed Stage5 canonical and legacy selection paths fail closed for UNKNOWN states that reach the reader. No source change is justified by this audit. Remaining Task 004 evidence gap is installed-schema/read-only evidence and owner-approved real ReportVersion identity evidence, plus formal Task AC authority. This source audit is scoped to the named selectors/readers and is not a claim that every repository/deployed consumer was exhaustively enumerated. W3 remains OPEN — OWNER BLOCKED / NOT BASELINED.


### Task 004 schema-artifact cross-check

The checked-in historical baseline DDL in `src/migrations/historical_v1_v8_schema.py` declares legacy `report_versions.is_restated` as `NOT NULL` and contains no legacy `is_audited` column. The canonical ORM declaration in `src/models/canonical.py` declares both `canonical_report_versions.is_audited` and `is_restated` as non-nullable. This supports the code-level expectation that UNKNOWN is not a normal persisted state in the declared baseline; it does not prove the actual installed database has matching DDL or migration lineage. The existing read-only inventory entry point is `src/scripts/inspect_database_migration_state.py`; it reads the configured SQLite database in read-only/query-only mode and prints the installed DDL, table structure, migration ledger, and integrity checks. No database was opened or inspected as part of this audit.


## Task 004 — installed database inventory received from owner (2026-12-23)

The owner supplied the complete output of `src/scripts/inspect_database_migration_state.py` from the configured local SQLite target. This is owner-provided evidence; the assistant did not open the database or run the inventory.

### Target and integrity

- Configured target: `sqlite:///./tehran_stock.db`, resolved locally to `D:\\winprojects\\analyzer\\tehran_stock.db`.
- File size: 749,568 bytes; last modified `2026-12-22T10:14:04.673492+00:00`.
- SQLite 3.45.3; `query_only=1`; `journal_mode=delete`.
- `PRAGMA integrity_check` returned `ok`; `PRAGMA foreign_key_check` returned no violations.

### Migration lineage

- Migration ledger contains every version 1 through 28, with no gaps, duplicate versions, duplicate names, invalid versions, or missing names.
- Version 9 is `codal_excel_source_metadata`; the inventory classifies this as `HISTORICAL_V9` lineage.
- The inventory's `unexpected_version_names` list contains versions 21–28 because its hard-coded historical-lineage name map ends at version 20. This is a limitation of the inventory classifier, not evidence by itself that the installed ledger is corrupt or that migrations 21–28 were not applied. Their observed names are present in the ledger and the sequence is contiguous.

### Installed ReportVersion schema and rows

- Legacy `report_versions`: 2 rows. Installed columns include `publication_datetime NOT NULL`, `is_current_version NOT NULL`, `is_restated NOT NULL`, and `supersedes_version_id`; there is no `is_audited` column.
- Legacy `reports`: 2 rows; both are counted under the synthetic/test report type `CODAL_XLSX_TEMP_TEST`. The inventory does not provide row-level identities or evidence that these are real accepted CODAL reports.
- Canonical `canonical_reports`: 0 rows; `canonical_report_versions`: 0 rows. The installed canonical DDL has both `is_audited NOT NULL` and `is_restated NOT NULL`.
- The inventory does not expose the two legacy ReportVersion rows' publication values, correction/replay links, or relationship to one another; no such facts are inferred.

### Task 004 disposition

This inventory closes the previously open **installed-schema/read-only inventory** evidence item for this one local database target. It confirms the legacy schema cannot persist an audit flag because the column is absent, and the canonical schema cannot persist SQL NULL for either boolean flag. The defensive reader guards for non-boolean UNKNOWN remain useful for malformed/in-memory inputs but do not imply that these UNKNOWN states can be stored in this database.

It does **not** close the real-data acceptance gap: the two legacy reports are explicitly classified as `CODAL_XLSX_TEMP_TEST`, canonical report/version tables are empty, and no sanitized, owner-approved real Report/ReportVersion identity set with publication, correction, replay, and supersession evidence was supplied. Task 004 remains PARTIAL; W3 remains OPEN / OWNER BLOCKED / NOT BASELINED.

### reply.md intake and disposition

The owner-provided `reply.md` was reviewed. Its durable W3 scope/status, implementation notes, and test evidence are already represented in the current W3 report and work log. Older ShareHistory/CODAL counts in that file are superseded by later owner-reported results already recorded in the repository; they are not promoted as current evidence. No additional unambiguous acceptance evidence was found in `reply.md` beyond what is recorded here and in the existing W3 artifacts.


## W3 current-source reconciliation — CODAL lifecycle supersession (2026-12-23)

This reconciliation consolidates the later CODAL lifecycle correction already described in the current-source crosswalk above and explicitly bounds older snapshots in this report.

### Current implementation and evidence

- `src/ingestion/service.py::ingest_codal_report()` commits the `STARTED` `IngestionRun` before business processing. If processing fails, business writes are rolled back and that same durable Run is transitioned to `FAILED` in a separate transaction, with counters and an allowlisted sanitized failure code.
- A separate fallback `FAILED` audit row is attempted only if the initial `STARTED` commit fails; in that case no durable STARTED row exists to transition. Failure to persist the audit is surfaced as `CODAL_INGESTION_AUDIT_PERSISTENCE_FAILED`.
- The focused regression asserts one Run row, FAILED status, failed-record count and sanitized failure code. The owner-reported focused result is **18 passed in 2.92s**; no tested SHA was supplied, so this is not attributed to a specific commit.
- Current-source crosswalk also confirms required `codal_tracking_id`, exact-publication replay comparison of persisted fact signatures and report metadata, late-arrival rejection, and publication-chronology selection. These controls do not establish publisher artifact fingerprint/revision identity or prove every external/deployed caller boundary.

### Superseded statements

The following earlier report statements are historical snapshots, not current findings:
- §11 matrix row for DB-DES-005 criterion 2, which says CODAL rolls back STARTED and inserts a separate FAILED row.
- §§13.3 and 14.3 / 14.6 descriptions of the former CODAL STARTED/replay behavior.
- The 2026-12-23 paragraphs in the earlier current-source correction and delivery reconciliation that say CODAL still lacks durable STARTED/same-Run FAILED transition (including the corresponding Task 010 residual row and technical-residual bullet).
- The earlier failure-audit sanitization paragraph insofar as it describes sanitization as unresolved independently of the durable lifecycle correction.

Those snapshots are retained as historical audit trail; they must not be used as the current implementation description. The later crosswalk in this report and this reconciliation govern current interpretation.

### Remaining Task 010 residuals

The CODAL durable STARTED/same-Run FAILED source gap is **closed at the implementation level and has focused owner-reported test evidence**. Task 010 nevertheless remains **PARTIAL / NOT BASELINED** because:
1. formal Task-level AC authority/denominator has not been established;
2. full caller/session ownership and transaction-boundary evidence for every active or external caller remains incomplete;
3. cross-feed audit/count/retry semantics remain to be reconciled; and
4. ShareHistory and other feed-family acceptance evidence remains bounded and incomplete.

No Task AC or formal status is changed. W3 remains **OPEN — OWNER BLOCKED / NOT BASELINED** under the Wave Execution Plan. No tests, schema, migration, production database or data operations were performed for this documentation reconciliation.


## W3 current-source reconciliation — CODAL caller and Session-boundary audit (2026-12-23)

### Scope and inspected paths

Read-only review of the current `master` tree covered:
- `src/ingestion/service.py::ingest_codal_report()` and its ORM pending-state guard, durable STARTED commit, business rollback, same-row FAILED transition, and exception propagation.
- Public compatibility facade `src/ingestion/codal/ingestion.py`, exported through `src/ingestion/codal/__init__.py` and `src/ingestion/__init__.py`.
- API CODAL routes `src/api/routes/codal.py`, API session dependency `src/api/dependencies.py::get_db()`, and desktop report-import client path `src/api/client.py`.
- The current API CODAL commit route, which performs canonical admission and calls `ingest_excel_source(..., session_factory=SessionLocal)`; it does not call the legacy `ingest_codal_report()` service.
- Focused legacy persistence regression module `src/tests/test_codal_extraction.py`, including the ORM pending-caller-change refusal and durable same-run FAILED assertion.

### Findings

1. The legacy CODAL service owns the supplied SQLAlchemy Session transaction boundary: after refusing pending ORM `new/dirty/deleted` state, it flushes and commits STARTED before business writes; on processing failure it rolls back business work and commits FAILED on the same durable run. Audit persistence failures are surfaced.
2. The guard is specifically an ORM-state guard. It does not establish that the Session has no active transaction or no unflushed/uncommitted SQL Core or direct-connection DML. Such writes are not necessarily represented in `session.new`, `session.dirty`, or `session.deleted`; the service's STARTED `session.commit()` could therefore commit caller-owned Core work if a caller shares that Session. This is a real contract limitation, not evidence that the current API endpoint triggers it.
3. No active in-repository production route/UI caller of the legacy service was identified in the inspected call path. The current user-facing CODAL draft API is a different canonical Excel ingestion path. The legacy facade remains publicly exported, and repository inspection cannot establish whether external, dynamically loaded, deployed, or downstream callers use it.
4. The focused legacy test suite verifies ORM pending-state refusal and lifecycle persistence, but does not establish isolation from caller-issued Core/direct-connection writes. No test was run by the assistant in this audit.

### Disposition

- Durable STARTED → same-row FAILED implementation remains correct for a dedicated Session whose caller has not staged unrelated work.
- Do not claim general transaction isolation for arbitrary shared Sessions. Treat `ingest_codal_report()` as owning the Session transaction and require callers to pass a dedicated Session with no caller-owned writes.
- No speculative runtime guard was added: rejecting every active SQLAlchemy transaction would also reject legitimate Sessions that have performed authentication/read queries, and this repository audit did not establish a production legacy caller whose lifecycle could safely be changed.
- A separately scoped follow-up should decide whether to make the legacy API accept a session factory / create an independently owned audit/business Session, or to formally deprecate the legacy facade in favor of the canonical CODAL route. That is an API/transaction-contract decision, not a schema or migration requirement.
- Task 010 remains PARTIAL; W3 remains OPEN / OWNER BLOCKED / NOT BASELINED. External/deployed caller reachability, formal Task AC, and broader cross-feed acceptance remain unresolved. No source, test, schema, migration, production database, or data was changed.


## W3 implementation addendum — isolated CODAL Session-factory entry point (2026-12-23)

Following the caller/transaction audit, a backward-compatible safe entry point was added:
- `src/ingestion/service.py::ingest_codal_report_with_session_factory(session_factory, ...)` creates a fresh Session from the supplied factory, delegates to the existing atomic CODAL persistence implementation, and always closes the owned Session.
- The API is re-exported by `src/ingestion/codal/ingestion.py`, `src/ingestion/codal/__init__.py`, and the top-level `src/ingestion` package.
- A focused regression test was added to `src/tests/test_codal_extraction.py`: it stages unrelated caller ORM state, ingests through a separate factory-created Session, verifies caller state remains pending, and verifies the CODAL run and report commit independently.
- The original `ingest_codal_report(session, ...)` remains backward-compatible and still requires a dedicated, clean Session. Existing direct callers are not silently migrated. The new API's guarantee depends on the supplied factory returning a fresh Session, as documented.
- No active in-repository production caller of the legacy service was identified in the prior audit; therefore no runtime caller was switched in this change. External/deployed callers remain unknown.
- The assistant did not run tests. Owner verification command:
  `python -m pytest -q --basetemp .pytest_codal_session_factory src/tests/test_codal_extraction.py`
- Source/test commits on master: `d95da1a`, `c6bb376`, `dbb64a3`, `80515de`, `3bc3d12`, `97a0b2f`, `7613856`, `726f276`. Final touched-file blob SHAs are recorded in the corresponding repository commits.

This closes the identified API-design implementation step for a safe, separately owned Session entry point, but does not prove that downstream/external legacy callers have migrated. Task 010 remains PARTIAL; W3 remains OPEN / OWNER BLOCKED / NOT BASELINED. No schema, migration, production database, or data was changed.


## W3 implementation addendum — legacy CODAL caller guard (2026-12-23)

The follow-on compatibility package made the old transaction contract explicit and added a source-level regression guard:
- The docstring on `src/ingestion/service.py::ingest_codal_report(session, ...)` now states that this is a legacy Session-owning API: it commits and rolls back the supplied Session, so callers must provide a dedicated clean Session and must not share it with request handling or unrelated ORM/Core work. New operational integrations are directed to `ingest_codal_report_with_session_factory` with a fresh Session per call.
- `test_production_code_does_not_call_or_import_legacy_codal_entrypoint` was added. It parses production Python modules under `src/` and fails if a module outside the explicitly allowed compatibility/export layer imports or calls `ingest_codal_report`. Test modules are excluded.
- Reinspection of `src/api/routes/codal.py` confirms that the CODAL draft commit path calls the canonical `ingest_excel_source(..., session_factory=SessionLocal)` path, not the legacy raw-row API.
- The guard is intentionally static: it catches direct Python imports/calls, not reflection, string-based dynamic imports, external packages, deployed copies, or runtime-loaded code. It does not justify removing the public compatibility facade.
- The source scan/search in this package was not an exhaustive fetch-and-parse of every tracked Python file; the AST regression guard is the executable repository-level enforcement intended to catch future direct callers when the owner runs tests.
- The assistant did not run tests. Owner reported the preceding CODAL test run as `19 passed in 5.63s`; that result predates this new AST guard and does not validate it. Run the focused CODAL test file again to validate the added guard.

Commits: service contract documentation `201e0045ca6a89423111d2493b305de9f3137282`; AST caller guard `23864aa0650c0c8d38f2060549891c016b84b9fa`.

The old API remains exported for compatibility; no runtime caller was migrated because the inspected operational CODAL route already uses the canonical writer and external consumers are unknown. Task 010 remains PARTIAL; W3 remains OPEN / OWNER BLOCKED / NOT BASELINED. No schema, migration, production database, or data was changed.


## W3 Task 004 installed-inventory reconciliation — 2026-12-24

The owner-provided read-only inventory recorded in Master Packet §9.368 closes the installed-schema/read-only inventory evidence item for the configured local SQLite target. The reported ledger is contiguous through v28 and classified as historical-v9 lineage; integrity_check is `ok` and foreign_key_check is empty. The legacy ReportVersion table has two rows, both associated with the synthetic/test report type `CODAL_XLSX_TEMP_TEST`; canonical report/version tables have zero rows.

This narrows the remaining Task 004 owner request: do not ask the owner to repeat the installed inventory for the same unchanged target. The outstanding evidence is a sanitized, owner-approved set of real Report/ReportVersion identities with stable source identity/fingerprint, publication datetime, correction/replay/supersession relationships and current-version disposition. The existing inventory does not provide those row-level facts and does not establish real accepted reports.

Task 004 remains PARTIAL / NOT BASELINED; W3 remains OPEN — OWNER BLOCKED / NOT BASELINED. No formal Task AC/status, Wave status, schema, migration, production database or data was changed. The assistant did not access the local database or run tests.


## W3 current-source reconciliation — temporal and audit-field boundary review (2026-12-24)

This is a read-only source review of the current `master` implementations. It does not promote linked contract items into formal Task ACs.

### Tasks 002 / 008 — explicit period assignment and calendar boundary

- `src/ingestion/excel/period_assignment.py` requires immutable, evidence-referenced period groups and an exact one-to-one assignment over the caller-supplied owned A1 coordinate set. It rejects missing, duplicate, overlapping and out-of-scope coordinates; it does not infer periods from headers or assign canonical approvals.
- `src/companies/fiscal_calendar_service.py` requires one active company identity binding and a matching approval. It refuses a fiscal start-month change once canonical financial periods exist because the current single-row calendar model has no effective-dated history. This is an explicit fail-closed limitation, not a historical-calendar solution.
- These service-level controls do not by themselves establish physical database enforcement for arbitrary direct SQL. The installed-target inventory previously recorded in Master Packet §9.235 / §9.368 shows no canonical calendar rows; it cannot demonstrate real multi-period issuer evidence or direct-SQL leap/day validation.

### Task 004 — report/version identity and publication evidence

- `src/models/report.py` currently stores a unique nullable `codal_tracking_id` on Report and stores ReportVersion publication datetime, version number, current-version flag, restatement flag and superseded-version link. The model has no dedicated source fingerprint column in the inspected definition.
- Those fields provide useful lineage primitives, but source identity/fingerprint and real accepted publication/correction/replay evidence cannot be inferred from model shape. The installed inventory still contains only synthetic/test legacy rows and empty canonical report/version tables.

### Task 010 — ShareHistory temporal semantics

- `src/models/canonical_share.py` defines canonical share observations with both an effective Jalali date and a recorded-at timestamp, plus operator/reason audit fields and a supersession link. `src/ingestion/share_history.py` validates the Jalali effective date, generates the UTC recording timestamp, requires actor/reason, and enforces same-company/same-effective-date correction lineage.
- Current canonical Stage5 test coverage includes recorded-time cutoff behavior and correction visibility. Therefore the broad statement that all ShareHistory lacks a recorded timestamp would be inaccurate: the canonical manual ShareHistory path has `recorded_at`.
- This does not establish bitemporal coverage for legacy `ShareCountHistory`, nor does it prove every feed family or external caller follows the same audit/count/retry contract. The existing W3 residual is therefore narrowed to legacy/feed-wide parity and broader owner acceptance, not absence of a timestamp in canonical manual observations.

### Disposition

The source review confirms bounded controls and narrows the documentation language; it does not close the real-source evidence gaps for Tasks 002/004/008 or the feed-wide acceptance gap for Task 010. No source or test file was changed, no tests were run by the assistant, and no schema, migration, operational database or data was accessed or changed. Formal Task statuses, AC denominators and W3 status remain unchanged: **PARTIAL / NOT BASELINED** for member Tasks and **OPEN — OWNER BLOCKED / NOT BASELINED** for W3.


## W3 implementation package — reject forked canonical report-version lineage (2026-12-24)

A source-level integrity gap was identified in the canonical report writer: it verified that a supersession target existed in the same logical report, but did not reject a second new version that named an already-superseded version as its parent. That permitted a forked lineage at the application validation boundary.

The writer now checks for an existing successor before accepting a new supersession edge and fails closed with `SUPERSESSION_TARGET_ALREADY_SUPERSEDED`. A focused regression test creates an initial version and one correction, then verifies that a second correction attempting to supersede the same initial version is rejected and no third version is persisted.

Commits:
- Writer guard: `02ead2c02f0c7158961edfb52ada7a8e789c2f91`
- Regression test: `41d1185bbcd85938b477064aa1249d3ccf2b5047`

Boundary: this is an application-level guard only. No schema migration or unique database constraint was added, so concurrent writers could still race unless the database/transaction isolation serializes the competing inserts. Database-level enforcement would require a separately authorized migration and is not claimed here. The assistant did not run tests; owner verification is required. No operational database, schema, migration or data was accessed or changed. Task 004 and W3 formal statuses remain unchanged pending the remaining source evidence and acceptance baseline.
