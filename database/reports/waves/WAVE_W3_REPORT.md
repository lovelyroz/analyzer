# W3 — Report/Period/PIT/atomicity

**State:** OPEN — TASK OUTCOMES NOT YET COMPLETE; CONTRACT / OWNER EVIDENCE GAPS REMAIN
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
| 002 | PARTIAL | NOT BASELINED | Narrative audit scope; no numbered AC set | Legacy FinancialPeriod/Report still use a single Gregorian period; canonical Excel facts have per-fact Jalali periods. Full consumers, real fiscal calendars and direct-SQL period validation remain open. |
| 004 | PARTIAL | NOT BASELINED | Narrative audit scope; no numbered AC set | Canonical path now has cutoff-first quality ranking and tie rejection; legacy PIT readers and CODAL writer remain non-conformant. Canonical per-Report grouping and UNKNOWN metadata representation need verification. |
| 008 | PARTIAL | NOT BASELINED | DB-DES-003 logical acceptance paragraph; no formal numbered Master Packet denominator | Explicit per-coordinate period assignment and canonical per-fact period persistence exist. Direct-SQL Jalali leap/day constraints, fiscal-calendar evidence, legacy coexistence and consumer parity remain open. |
| 010 | PARTIAL | NOT BASELINED | DB-DES-005 §11 lists 10 contract acceptance requirements; no formal numbered Master Packet AC register | Market/FX and Excel canonical paths now use durable STARTED and whole-batch transactions; legacy CODAL STARTED durability/replay/chronology remains open. Manual share action option A is implemented; focused owner verification passed 32 tests on 2026-12-18, while broader Task 010 acceptance remains open. |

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
| 002 / 008 | In each configured application environment, run `.\.venv\Scripts\python.exe src\scripts\inspect_database_migration_state.py` from the same working directory as the application. Return its read-only output with local paths redacted, plus the non-financial columns `company_id`, `fiscal_year_start_month`, `source_identity`, and `approval_ref` from `canonical_company_fiscal_calendars` (if present). Also identify an already-approved multi-period workbook/revision by pseudonymous issuer, source/revision IDs, SHA-256, and redacted header/period-group evidence; no fact values. | Installed schema/lineage, actual fiscal-calendar state, and mapping of approved temporal groups to a real source revision. Threshold: inventory shows `query_only=1`, `integrity_check=['ok']`, no FK violations; any missing table/approval/period assignment is reported as a gap, never inferred. | Pending; only synthetic test fixtures are present in the run evidence. |
| 004 | Provide a sanitized table of Report/ReportVersion identities: pseudonymous report key, stable source ID/fingerprint, publication datetime, audit/restatement state including UNKNOWN, version/supersedes/current flags, and correction/replay relationship. Omit titles, financial values and raw payloads. | Real identity, replay, late-arrival and audit/restatement behavior across the installed legacy/canonical paths. Threshold: every row has stable identity and publication evidence; unresolved metadata and conflicts remain explicitly unresolved. | Pending; test fixtures do not establish production rows. |
| 010 | Owner selected option A: manual audited action outside feed/IngestionRun. Required operator-supplied identifier and reason, UTC timestamp, UI-owned transaction and DB insert guard are implemented via clean migration 22 / historical-v9 migration 23. Identifier is not authenticated. No active CorporateAction writer/caller was found. | Remaining cross-feed lifecycle/retry acceptance and any required owner-only evidence. | Focused migration/service/UI verification passed: 32 tests in 4.17s (owner-reported 2026-12-18); Task 010 remains PARTIAL. |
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
- **Artifacts changed during that prior delivery:** W3 report; DB_DES_003_REPORT_PERIOD_CONTRACT.md; DB_DES_005_INGESTION_ATOMICITY_CONTRACT.md; DB_AUD_003_004_ENTITY_REPORT_PIT_AUDIT_2026-11-19.md; DB_TEST_002_INGESTION_PIT_TESTS.md; گزارش موج مربوط در `reports/waves/`; Work Log. These are historical delivery records, not files changed in the 2026-12-14 reconciliation.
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
| 004 / DB-AUD-004 | Original scope/outcome statement in Master Packet §1.1; `DB_AUD_003_004_ENTITY_REPORT_PIT_AUDIT_2026-11-19.md` §§49–70, 110–134, 153–171; `12_Database_Architecture_V1.1.md` Report / ReportVersion / PIT section; DB-DES-003 §§7–8; settled owner decisions in the audit §§73–107. | Original narrative remains authoritative, but no formal Task AC denominator exists. The owner decisions are settled and are not re-asked; an acceptance set for the audit remains absent. NOT BASELINED. |
| 008 / DB-DES-003 | Master Packet §1.1 narrative; `12_Database_Architecture_V1.1.md` FinancialPeriod and DB-DES-003 consolidated interpretation sections; DB-DES-003 §12 (six numbered closure requirements and its acceptance paragraph), §14. | Six existing linked contract closure requirements are individually mapped below. They are not promoted to formal Master Packet Task ACs; formal Task denominator remains NOT BASELINED. |
| 010 / DB-DES-005 | Master Packet §1.1 narrative; Architecture's “Ingestion transaction and atomicity — DB-DES-005” section; DB-DES-005 §11 (10 explicit contract acceptance requirements), §§12–14; current-source crosswalk in §14. | Ten linked contract criteria are individually mapped below. They are not promoted to formal Master Packet Task ACs; formal Task denominator remains NOT BASELINED. |

**Minimum owner action to resolve the formal baseline gap:** the existing narrative scope/outcome statements for all four Tasks remain in force. For Tasks 002 and 004, provide an existing authoritative AC source if one exists outside the current Master Packet, or approve a separately identified AC clarification derived from the cited audit scope. For 008/010, confirm whether the existing linked contract closure requirements are to serve as the Task-level acceptance baseline; until that authority is explicit, they remain linked requirements, not formal Task ACs. No percentage or denominator is inferred for W3.

### Traceability matrix — Tasks 002 and 004

Rows marked **proposal** are design clarifications awaiting approval, not approved ACs.

| Task / source requirement | Authoritative source | Current source / caller crosswalk | Required outcome or current gap | Test evidence | Owner evidence | Closure rule |
|---|---|---|---|---|---|---|
| 002 — period audit scope; **proposal, not AC** | Master Packet §1.1 Task 002; DB-AUD-002; DB-DES-003 §§12.1, 14 | Legacy: `src/models/period.py`, `src/models/report.py`, `src/models/normalized.py`, `src/ingestion/service.py::ingest_codal_report`, `src/forecast/queries.py`, plus legacy `src/core/point_in_time.py`; canonical: `src/models/canonical.py`, `src/ingestion/excel/period_assignment.py`, `src/ingestion/canonical_writer.py`, `src/forecast/canonical_queries.py`, `src/forecast/canonical_adapter.py`, `src/kpi/canonical_adapter.py`; downstream KPI/Forecast/Valuation/Decision services use period identifiers. Test modules include period assignment, canonical writer/query, Excel admission/adapter, CODAL, and Stage 5. | Legacy Report still requires one Gregorian `financial_period_id`, propagated to all RawFinancialFacts. Canonical Excel assigns explicit, evidence-backed Jalali periods per canonical Fact. Full dynamic/external caller reachability is not proven. | Owner 582/0 run includes all above named W3 suites where listed; fixture result only, no installed or real-source proof. | Read-only installed inventory and approved multi-period source/revision evidence requested below. | Reconcile every identified period consumer and approved source group; demonstrate actual fiscal-calendar/schema state and resolve legacy primary-period role before any implementation/migration decision. |
| 002 — DB-DES-003 closure requirement 1: reconcile DB-AUD-002 findings with current consumers | DB-DES-003 §12.1 | Same legacy/canonical split above; current contract crosswalk §14. | Some current-source consumers are documented; exhaustive callers, DTOs/adapters and dynamic entrypoints remain open. | 18-module run covers contracted test modules, not complete caller inventory. | Installed-environment and source-specific evidence pending. | Inventory/report must cover all found readers/writers and explicitly bound unlocated dynamic/external callers. |
| 002 — DB-DES-003 closure requirement 3: define company fiscal-calendar operation and change handling | DB-DES-003 §12.3; `CanonicalCompanyFiscalCalendar` in `src/models/canonical.py`; `src/forecast/canonical_adapter.py` fiscal-calendar loader; company fiscal-calendar service/UI | Writer validation is application-level; installed rows and temporal change history are not established by test fixtures. | Calendar boundary/validity over time and actual approved-company rows are owner/environment evidence, not inferable from code alone. | Synthetic calendar fixtures in the owner run only. | Redacted per-company calendar rows plus read-only schema/count output. | Evidence shows the authoritative approved calendar values and effective behavior for representative sources; missing/ambiguous values remain unresolved. |
| 002 — DB-DES-003 closure requirement 4: resolve incomplete/ambiguous source periods or reject | DB-DES-003 §12.4; DB-AUD-002 conclusions | `period_assignment.py` requires explicit groups and exact coordinate coverage; does not infer by title/column position. | Real ambiguous cases from approved workbook revisions need expected dispositions; historical workbook audit alone is not an approved mapping. | Assignment tests in partition 1. | Redacted approved headers/group mapping and revision hash. | Each required assignment is evidence-backed or the source is explicitly rejected/quarantined; no guessed period. |
| 004 — PIT/report audit scope; **proposal, not AC** | Master Packet §1.1 Task 004; DB-AUD-003/004 report §§49–70, 110–134, 153–171 | Models: `src/models/report.py`, `src/models/canonical.py`; writers: `src/ingestion/service.py::ingest_codal_report`, `src/ingestion/canonical_writer.py::ingest_excel_source`; readers: `src/core/point_in_time.py::select_report_version`, `src/forecast/queries.py::_period_rows` / `_latest_per_metric`, `src/forecast/canonical_queries.py::load_canonical_financial_facts`, canonical KPI/Forecast adapters. | Legacy selector ignores approved quality rank/tie rule; legacy CODAL accepts missing source ID, has no payload-fingerprint replay, and current flag follows ingestion order. Canonical selector applies cutoff/rank but grouping omits explicit report ID; canonical audit/restatement booleans cannot represent UNKNOWN. Late arrival and publication identity need owner rows/evidence. | Owner run includes CODAL, canonical writer/query, Stage 6 selection/adversarial and consumer suites. These do not establish real row distribution or production reachability. | Sanitized report/version identity inventory requested below. Settled owner policy decisions remain authoritative. | Demonstrate every active reader/writer against settled identity, cutoff, rank, tie, UNKNOWN, coherence and replay rules; no inference from synthetic fixtures. |
| 004 — audit completion gate: repository-wide callers, installed report/version data and PIT selector evidence | DB-AUD-003/004 report §85; current follow-up §153–171 | Current source paths enumerated above; no claim that unlocated callers do not exist. | Full caller reachability and real version rows are unverified. `load_share_history` treats NULL announcement dates as visible via `coalesce`, a separate current-source PIT risk recorded in the audit. | Test suite does not prove external invocation or production data behavior. | Sanitized identity inventory and environment/schema readout. | All discovered callers and real rows satisfy or fail closed under approved policies; unresolved callers/data remain explicit blockers. |

### Traceability matrix — Task 008 linked contract closure requirements

| Task / requirement (existing DB-DES-003 §12 item) | Current source / gap | Existing test evidence | Owner evidence | Closure rule |
|---|---|---|---|---|
| 008.1 — DB-DES-003 §12: “DB-AUD-002 در Master Packet هنوز PARTIAL است؛ یافته‌های گزارش ممیزی باید در صورت نیاز با داده‌ها و مصرف‌کنندگان فعلی کد تطبیق داده شوند.” | See Task 002 crosswalk above; legacy and canonical paths differ. | Owner's partition suite; regression only. | Approved representative source/revision and caller/environment evidence. | Reconcile all source findings against current implementation and actual owner evidence; retain unresolved cases. |
| 008.2 — DB-DES-003 §12: “ساختار فیزیکی `FinancialPeriod` و قیدهای unique/check باید در مرحلهٔ Physical Schema بر اساس این قرارداد طراحی شوند؛ این سند نام قطعی جدول/ستون یا migration را تصویب نمی‌کند.” | `src/models/canonical.py` CHECKs bound month/day components but do not establish month-specific Jalali day or leap-year direct-SQL enforcement; no migration is authorized here. | Canonical writer and period tests exercise application paths/fixtures, not installed direct-SQL acceptance. | Installed schema DDL/count evidence; any physical change remains separate approved scope. | Physical constraints meet the logical identity/date rules and direct-SQL tests; no migration runs in this task. |
| 008.3 — DB-DES-003 §12: “مدل عملیاتی نگهداری تقویم مالی شرکت‌ها و تغییر احتمالی آن در طول زمان باید پیش از پیاده‌سازی مشخص شود.” | Model/service establishes an approved start month but no installed-company row/history proof here. | Synthetic fiscal-calendar tests only. | Redacted installed calendar rows and approved source references. | Defined and evidenced lifecycle for current and changed calendars; unknown calendar fails closed. |
| 008.4 — DB-DES-003 §12: “تشخیص دوره برای جدول‌هایی که فقط «ابتدای دوره/انتهای دوره» یا تاریخ ناقص دارند، باید با استاندارد منبع/پرسش از مالک حل شود؛ در غیر این صورت گزارش رد می‌شود.” | Explicit group assignment rejects missing/overlapping/out-of-scope coordinate coverage; the real audit documents ambiguous source cases. | `test_period_assignment.py`, Excel admission/adapter and canonical writer suites. | Approved, redacted workbook header/period group examples with revision identity. | Every required source period is evidenced, or source/report is rejected; no heuristic fill. |
| 008.5 — DB-DES-003 §12: “رفتار نسخه‌های دارای audit/restatement status نامعلوم در حضور نسخه‌های رتبه‌بندی‌شده باید در selector اجرایی با حالت unresolved و دلیل قابل ممیزی پیاده شود.” | Canonical schema uses non-null booleans; legacy selector lacks rank. | Canonical query adversarial and Stage 6 tests offer bounded synthetic evidence. | Real sanitized version metadata, with UNKNOWN retained where present. | Any rank-affecting UNKNOWN produces unresolved selection; all consumers are coherent per Report. |
| 008.6 — DB-DES-003 §12: “تست‌های سازگاری YTD-differencing، comparative facts، PIT و Instant/Duration در DB-TEST-002/مرحلهٔ پیاده‌سازی طراحی و اجرا شوند.” | Runtime and canonical adapters exist; legacy period path and physical enforcement gaps persist. | Owner 582/0 suite contains period, PIT and forecast modules, not complete real-source acceptance. | Representative approved workbook/revision and read-only installed-schema/calendar evidence. | Required temporal cases pass on supported paths and real-source expectations are approved; no TTM/derived quarter persistence. |
| 008.7 — DB-DES-003 §12 acceptance paragraph: “همهٔ قواعد منطقی این سند در Architecture منعکس شده باشند؛ تعارض چهارسطحی نسخه‌گزینی رفع شده باشد؛ گزارش‌های چندجدولی/چنددوره‌ای و تفاوت Stock/Flow قابل مدل‌سازی باشند؛ و هیچ مورد مبهمی با حدس حل نشود.” | Architecture includes the logical contract; unresolved physical, selector, legacy and calendar gaps remain as listed above. | Owner 582/0 test run is fixture regression evidence only. | Owner source, environment and calendar evidence listed in the package. | Confirm each clause against Architecture, selector behavior, supported report shape, stock/flow representation and evidence-led ambiguity handling. |

### Traceability matrix — Task 010 linked contract acceptance criteria

| DB-DES-005 §11 criterion | Current-source/caller evidence | Test evidence from owner run | Owner evidence / closure rule |
|---|---|---|---|
| 1. “مرز Ingestion Unit برای هر خانواده و adapter روشن باشد.” | Market CSV, FX/XLSX, canonical Excel report, legacy CODAL report and manual ShareHistory are different units; CorporateAction writer not established. | `test_market_fx_atomic_ingestion.py`, FX/OHLC, CODAL and canonical writer modules. | Owner supplies actual CorporateAction path and ShareHistory policy; unit identity/boundary documented per active feed. |
| 2. “چرخهٔ STARTED/COMPLETED/FAILED و دوام audit شکست تعریف شده باشد.” | `src/ingestion/common/atomic.py` provides durable helper for Market/FX; canonical Excel records durable STARTED; legacy CODAL rolls back STARTED and creates a separate FAILED row. | Relevant CODAL, Market/FX, canonical writer run; synthetic fixtures only. | Every active feed proves durable lifecycle/failure audit and same-run transition or approved alternative. |
| 3. “کل واحد پس از validation موفق در یک transaction commit شود.” | Market/FX and canonical writer commit whole batch/report; CODAL transaction/session boundary remains caller-sensitive. | Market/FX atomicity and canonical writer integration modules. | Transaction owner/boundary identified for every actual caller and real path. |
| 4. “هر hard error کل واحد را rollback کند؛ هیچ partial canonical write باقی نماند.” | Whole-batch behavior is covered for current Market/FX/canonical paths; legacy CODAL/control boundaries need full reconciliation. | Market/FX and canonical writer failure tests in run. | Per-feed failure injection confirms no partial committed business rows and correct durable audit. |
| 5. “replay یکسان idempotent و تعارض بدون revision مصوب رد شود.” | Market/FX and canonical source/revision paths have current duplicate/conflict guards; legacy CODAL replay compares tracking ID/publication but not payload fingerprint. | Replay/conflict tests present in Market/FX, canonical writer and CODAL modules. | Real stable source/revision identity and payload fingerprints approved; replay/correction distinction verified. |
| 6. “رقابت هم‌زمان با constraints پایگاه داده ایمن شود.” | Market/FX tests include two independent sessions; full per-feed constraints and installed schema not verified. | Owner run includes Market/FX concurrency-oriented module. | Installed unique constraints and deterministic concurrent replay/conflict evidence for each active feed. |
| 7. “adapter و repository مالک commit نباشند؛ service boundary مالک transaction باشد.” | Current Market/FX and canonical service boundaries have explicit transaction helpers; manual ShareHistory uses caller-owned transaction; CODAL caller/session ownership needs full map. | Source/integration tests in run cannot establish every external caller. | Complete caller/session map and service-level transaction acceptance for each feed. |
| 8. “Run audit حداقلی و بدون raw payload یا جایگزینی provenance باشد.” | IngestionRun plus canonical audit exists; some duplicate/invalid counts are in error_log/result rather than dedicated fields; CODAL lifecycle differs. | Current service suites exercise bounded audit behavior. | Audit fields/count semantics reconciled and verified without raw financial payload; actual source provenance preserved. |
| 9. “counts، retry و رفتار failure در نتیجه و audit معنای یکسان داشته باشند.” | Result objects and audit counts exist; structured count consistency across all feed families is open. | Tests cover selected Market/FX/CODAL/canonical results only. | Failure/retry/replay outputs reconcile exact counts and statuses for each active feed. |
| 10. “قواعد با CODAL/Market/FX تطبیق داده شوند و برای Share/CorporateAction پیش از writer جدید الزام‌آور باشند.” | Current Market/FX and Excel canonical improved; legacy CODAL remains behind; manual ShareHistory has no IngestionRun; no CorporateAction batch writer was established. | 18-module suite includes all named relevant paths, as fixture evidence. | Owner resolves manual ShareHistory boundary and identifies/denies active CorporateAction path; all active writers meet the contract before Task closure. |

### Current-source/caller crosswalk completion and limits

- **Period models and writes:** legacy `src/models/period.py`, `report.py`, `normalized.py`; canonical period/fact/version types in `src/models/canonical.py`; legacy writer `src/ingestion/service.py::ingest_codal_report`; explicit Excel assignment in `src/ingestion/excel/period_assignment.py`; canonical persistence in `src/ingestion/canonical_writer.py`.
- **Period/PIT reads and downstream:** legacy `src/core/point_in_time.py`, `src/forecast/queries.py`, `src/forecast/service.py`; canonical `src/forecast/canonical_queries.py`, `src/forecast/canonical_adapter.py`, `src/kpi/canonical_adapter.py`; period IDs pass through Stage 5/6, KPI, Valuation and Decision service/schema boundaries. Legacy consumers remain separate from opt-in canonical adapters.
- **Fiscal calendar:** `CanonicalCompanyFiscalCalendar` in `src/models/canonical.py`; write/validation in `src/companies/fiscal_calendar_service.py`, `src/companies/service.py`, and `src/ui/company_fiscal_calendar.py`; writer check in `src/ingestion/canonical_writer.py`; approved-calendar load and temporal checks in `src/forecast/canonical_adapter.py` and `src/kpi/canonical_adapter.py`.
- **Version/PIT writes and reads:** legacy `src/models/report.py`, `src/ingestion/service.py`; canonical `src/models/canonical.py`, `src/ingestion/canonical_writer.py`; selectors in `src/core/point_in_time.py`, `src/forecast/queries.py`, `src/forecast/canonical_queries.py`, with downstream canonical KPI/Forecast and legacy Forecast readers.
- **Ingestion lifecycle/writers:** `src/models/audit.py`; `src/ingestion/common/atomic.py`; `src/ingestion/market/ingestion.py`; FX facade/service in `src/ingestion/fx/ingestion.py` and `src/ingestion/service.py`; canonical Excel orchestration/writer in `src/ingestion/canonical_writer.py`; legacy CODAL facade in `src/ingestion/codal/ingestion.py` and persistence in `src/ingestion/service.py`; manual ShareHistory in `src/ingestion/share_history.py` called by `src/ui/share_history.py`. `CorporateAction` is modeled and consumed by `src/forecast/queries.py` / `src/forecast/builder.py`; no batch persistence writer was located. Tests are the exact 18 modules listed above.
- **Inventory limit:** this crosswalk covers the located code and contracted test modules. It does not prove absence of reflection/dynamic imports, deployment wiring outside the repository, or external callers. No production DB was opened and no migration, SQL, ORM transaction, or test command was run by the agent.

### Consolidated Owner Request Package and policy alternatives

**Additional owner decision for Tasks 002/008 — fiscal-calendar changes:** the current Company fiscal-calendar row stores one start month and the setter updates that row. Choose **A)** prospective-only changes, leaving accepted historical periods on their recorded interpretation and requiring explicit correction controls, or **B)** effective-dated calendar history, which requires a separately scoped schema/writer/query change and historical remapping rules. Until decided, do not backdate or reclassify existing facts by inference.

1. **Tasks 002/008 — installed schema and actual calendar/source evidence.** Run `.\.venv\Scripts\python.exe src\scripts\inspect_database_migration_state.py` once per configured environment from the application's working directory. The script statically resolves the configured SQLite URL, opens the existing file using `mode=ro`, enables `query_only`, and prints the ledger, full schema objects, per-table counts, focused calendar-table count, FK and integrity checks. Redact local paths before sharing. Required threshold: `query_only=1`, integrity `ok`, zero FK violations; missing/mismatched schema items remain explicit gaps. Add only non-financial calendar columns (`company_id`, `fiscal_year_start_month`, `source_identity`, `approval_ref`) if actual rows are needed. Provide an already-approved multi-period workbook/revision's pseudonymous ID/hash and redacted header-to-period groups; no financial values.
2. **Task 004 — installed identity/revision evidence.** Provide the sanitized Report/ReportVersion table described above (stable source/fingerprint, publication timestamp, audit/restatement including UNKNOWN, version/current/supersedes/correction/replay links). Do not provide titles, raw payloads or financial values. Acceptance is complete identity/time metadata for representative original, correction/restatement, late-arrival and replay cases; unknown/conflicting cases must be labeled unresolved.
3. **Task 010 — ShareHistory policy and CorporateAction route.** Select one of the two ShareHistory alternatives described in the blocker table; the agent does not choose. For CorporateAction, provide the active caller/service file and batch/transaction description or explicitly confirm no active ingestion path. No raw prices/share amounts are needed. Acceptance is an unambiguous unit boundary, transaction owner and lifecycle obligation for every active writer.
4. **Formal baseline authority — Tasks 002/004/008/010.** The original narrative scope/outcome statements remain authoritative. For Tasks 002/004, provide any existing authoritative AC source absent from the current Master Packet, or approve a separately labeled AC clarification. For Tasks 008/010, explicitly state whether DB-DES-003 §12 and DB-DES-005 §11 respectively should become their formal Task-level baselines. Until then, their contract matrices are traceable but not promoted ACs.

### Objective W3 exit criteria, status and next-step eligibility

- Delivery source crosswalk and the owner-reported 18-module regression run are recorded; the run is not production, installed-schema, real-workbook, or concurrency evidence.
- The W3 formal AC denominator remains NOT BASELINED because the Master Packet has no numbered Task AC sets for these four entries; Tasks 002/004 lack formal acceptance criteria, and 008/010 contract requirements have not been explicitly made Task-level criteria. Their original narrative scope/outcome statements remain authoritative and unchanged.
- Owner-only installed-schema/calendar, approved-source, sanitized ReportVersion, and ShareHistory/CorporateAction inputs remain pending. Task 010's 10 contract criteria are not all met by the test run.
- **W3 is CLOSED / RECONCILED as a source-audit and delivery workstream; no implementation prompt is eligible yet.** Resolve formal baseline authority and receive the specified owner-only evidence/decisions before assessing implementation. No member Task status changed; Tasks 002, 004, 008 and 010 remain PARTIAL.
- Reconcile checklist is **6/6** administrative items; the final pooled acceptance-progress item is complete as NOT BASELINED because formal denominators are not established. No denominator or percentage is invented.

No application code, test file, ORM/model, schema, migration, database or data was modified or accessed in this reconciliation. No pytest or migration command was executed by the agent.

## W3 final reconciliation — CLOSED / RECONCILED (2026-12-17)

Owner-run verification is complete across the three non-overlapping partitions: **104 + 93 + 385 = 582 passed, 0 failed across 18 distinct modules**. No duplicate test run is requested. The exact local revision tested was not supplied, so no SHA attribution is inferred.

All assistant-executable read-only source crosswalk and documentation work for Tasks 002, 004, 008 and 010 is complete. The Wave's remaining reconcile item is resolved administratively as **NOT BASELINED**, not as a fabricated percentage: the Master Packet has no complete numbered Task AC denominator, and linked DB-DES-003 §12 / DB-DES-005 §11 criteria have not been explicitly promoted to formal Task-level baselines.

**Task-level owner decisions/evidence carried forward:**
- Tasks 002/008: actual approved fiscal-calendar change policy (prospective-only vs effective-dated history), configured calendar rows and approved multi-period workbook/revision with redacted temporal groups.
- Task 004: sanitized Report/ReportVersion identity, publication, audit/restatement/UNKNOWN, correction, replay and supersession evidence.
- Task 010: explicit manual ShareHistory boundary (manual audited action vs Ingestion Unit), plus actual CorporateAction writer/caller and batch/transaction boundary or explicit confirmation no active path exists.
- Baseline authority: Tasks 002/004 require an authoritative AC source or an explicitly approved clarification; Task 008 and Task 010 require explicit owner confirmation before their linked design contract criteria become formal Task baselines.

The 582-test run is regression evidence only. It does not establish installed-schema state, approved production workbook semantics, real ReportVersion identity, external caller reachability, actual feed concurrency or production PIT behavior. No operational database, migration, SQL, ORM transaction or data was accessed or changed.

**Wave disposition: W3 CLOSED / RECONCILED** as a source-audit and delivery workstream. Tasks 002, 004, 008 and 010 remain formally **PARTIAL**. Implementation remains ineligible until the listed owner decisions/evidence and formal baseline authority are resolved. Wave acceptance percentage remains **NOT BASELINED**.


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
