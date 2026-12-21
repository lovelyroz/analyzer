# Task Checklist Register — Database Configuration (V1)

**Authority:** This is a traceability/checklist index. The Master Packet remains the only formal Task status and acceptance register. Checklists below summarize the current Master Packet scope and must be reconciled against the exact AC text before each Wave Contract is frozen.

**Baseline:** Master Packet reconciled on 2026-12-21. It declares 41 Tasks: 14 DONE / 26 PARTIAL / 1 OPEN. W1 is CLOSED under Master Packet §9.257; Tasks 013 and 017 are DONE. Task 041 / DB-IMPL-005 is OPEN (7/8 AC); AC8 remains open for independent reviewer sign-off and final admission reconciliation. The C14 BLOCKED-envelope correction (implementation `abd62883dff9aa682c0f543c47359c58d4238587`, test `101e4edcabcbdd03e89b3e5ffeef97d5985d6bd7`) is committed but requires fresh focused/full tests and CI on that corrected head; previous passing results belong to commit `fcd46fd665363b82c84567ccc0826f265554ff72` and must not be attributed to the new head. Task 039 = DB-IMPL-004 is DONE (8/8 AC); Task 040 = DB-TEST-001 is DONE (4/4 AC; Master Packet §9.340–§9.341). Tasks 036 and 037 remain PARTIAL. DB-DES-036/037 remain design-document identifiers and are not used as task definitions.

## Common control checklist — applies to every Task

- [ ] Confirm immutable Task ID, title and formal status against Master Packet.
- [ ] Copy the current Outcome and every existing AC verbatim into the Wave Contract.
- [ ] Map each AC to observable evidence and an explicit verification method.
- [ ] Confirm genuine dependencies, shared resources and owner-only inputs.
- [ ] Before delivery, freeze the full AC traceability matrix: `Task / AC → Source or Contract → Required Change → Test → Evidence → Closure Rule`; mark NOT READY / NOT BASELINED and do not launch if any design input is missing.
- [ ] Identify one consolidated owner-run final verification command and every owner-only action, environment/input, expected output, threshold and criterion it verifies.
- [ ] Freeze in-scope/out-of-scope boundaries and safety constraints.
- [ ] Deliver the complete in-scope result in one comprehensive agent batch and review the full diff.
- [ ] Obtain owner-run test/acceptance output where required; record exact command and result.
- [ ] If owner verification fails, map every failure to an AC and allow at most one consolidated corrective prompt for all actionable items.
- [ ] Reconcile each AC, update this checklist and the relevant Wave Report.
- [ ] Update formal status only in the Master Packet when closure evidence is sufficient.

## Task-specific checklists

### Task 001 — DB-AUD-001 — Schema and database-path inventory
**Formal status:** PARTIAL · **Wave:** W2
- [x] Initial ORM/schema and migration inventory; selected downstream consumer review recorded.
- [x] Reused existing Packages A/B and final consolidation decision; retained formal PARTIAL status.
- [x] Updated Package A/B and final consolidation to the current registered clean v1–v22 / historical-v9 v1–v23 endpoints; corrected Migration10/11 vs Migration12/13 Jalali enforcement attribution. Older endpoint references in historical report sections are superseded by the dated current-source reconciliation.
- [x] Reconciled current Task013 F-02 six-case direct-SQL matrix, F-03 defaults parity and F-04 Jalali tests across the supported schema fixtures.
- [x] Obtain owner-run result for the expanded Task 001 parity/lineage matrix: W2 Part 1 passed **116 tests, 0 failed** across six schema/lineage/architecture modules (2026-12-15), including all four parity/lineage overlap modules. Historical result remains scoped to its exact six-module revision.
- [x] Reconcile the current migration registry endpoints: clean v1–v26; historical-v9 v1–v27 (continuation v10–v27). The FK retrofit remains clean v20 / historical-v9 v21; seed-history is clean v21 / historical-v9 v22; manual-share audit is clean v22 / historical-v9 v23; Feed Profile, Market CSV, Market correction and application authentication advance the endpoints through v26/v27. See the 2026-12-18 endpoint refresh in DB_AUD_001_ORM_MIGRATION_PARITY_MATRIX_V1.md.
- [x] Supersede the pending updated W2 Part 1 request with the owner-reported repository-wide run on 2026-12-18: `python -m pytest -q` — **2768 passed in 102.05s**. This includes the then-current test suite; no separate partition timing or tested SHA is inferred, and no duplicate partition rerun is requested.
- [x] Complete the five current-source entity-level ORM ↔ DDL ↔ lineage crosswalk segments; see DB_AUD_001_ORM_MIGRATION_PARITY_MATRIX_V1.md.
- [x] Add disposable SQLite structural parity tests for Base.metadata and current migration lineages in `src/tests/test_task001_compiled_metadata_parity.py`; current fixture endpoints are clean-v26 and historical-v9-v27. Owner runtime verification of these newest endpoints remains pending.
- [x] Historical owner-run normalized ORM-to-physical comparator on disposable clean-v22 and historical-v9-v23 fixtures: 5 passed in 2.35s; both audit difference arrays were empty (owner-reported `temp.md`, 2026-12-18; tested SHA not supplied). This is not runtime verification of the now-current v26/v27 endpoints. Trigger/view policy remains separately inventoried.
- [x] Reconcile the current static in-repository Market/FX/Share/Forecast caller inventory and desktop entrypoint wiring; checked-in desktop shell exposes Company, Fiscal Calendar and Share History only, while ingestion APIs remain package callables. [ ] Obtain owner confirmation for separate CLI/scheduler/external host/deployed downstream callers (or explicit out-of-scope confirmation); static repository search cannot prove their absence.
- [x] Record owner-supplied read-only inventory for the declared local SQLite database. [ ] Resolve only remaining live-process connection identity/additional deployment scope; do not repeat the same local inventory request.
- [x] Reconcile W1 owner-verified F-01/F-02/F-03 corrections and final 198-pass suite as evidence for the relevant migration/constraint controls. [ ] Map remaining evidence to the authoritative Task 001 Outcome/AC source and reconcile all original ACs.
- [x] Owner-run current focused normalized ORM↔physical comparator against disposable clean-v26 and historical-v9-v27 fixtures: **5 passed in 2.72s**; both `ORM_DDL_AUDIT` summaries report `differences: []`. Each lineage emitted 121 triggers / 0 views; the two normalized trigger/view inventories are exactly equal. Owner output is in `temp.md` (2026-12-18); tested SHA not supplied.

### Task 002 — DB-AUD-002 — FinancialPeriod and Report/Period audit
**Formal status:** PARTIAL · **Wave:** W3
- [x] Logical multi-period contract evidence exists in DB-DES-003.
- [x] Revalidated current split: legacy FinancialPeriod/Report still use one Gregorian Report period; canonical Excel path assigns a Jalali period per CanonicalFinancialFact through explicit evidence-backed coordinate groups.
- [x] Identified direct-SQL gap: CanonicalFinancialPeriod CHECKs do not enforce month-specific Jalali day/leap validity; application writer validates but does not prove schema enforcement.
- [x] Reconciled owner-reported W3 regression partitions: 104 + 93 + 385 = 582 passed, 0 failed across the 18 contracted modules; exact commands/durations and isolation limits are in WAVE_W3_REPORT.md. Revision SHA was not supplied.
- [x] Complete the in-repository static crosswalk of located period consumers, DTOs, adapters and contracted tests; dynamic/external deployment reachability is explicitly bounded in the W3 report.
- [x] Reconcile Report primary-period metadata with Fact-level period ownership against the settled owner decision: optional descriptive metadata; each Fact owns its actual period.
- [ ] Determine operational fiscal-calendar and existing-data evidence with owner input.
- [ ] Freeze safe implementation/verification scope against the original ACs.

**Baseline limitation:** The original Master Packet §1.1 narrative scope/outcome remains authoritative, but no separate Outcome field or numbered Task AC set is registered. DB-DES-003 §12 provides linked closure requirements; they are mapped in the W3 report and are not treated as formal Task ACs. Task percentage remains NOT BASELINED.

### Task 003 — DB-AUD-003 — Entity/Industry audit
**Formal status:** PARTIAL · **Wave:** W2
- [x] Initial read-only review of Entity/Industry models, migration runner and CODAL resolution recorded.
- [x] Revalidated the 2026-11-19 owner decisions: Company V1 field boundary, seven Industry codes, versioned/idempotent seed, and global ticker uniqueness. No decisions are re-asked.
- [x] Corrected the symbol-index crosswalk: Migration 9 already creates uq_company_ticker and partial uq_company_codal_symbol after duplicate preflight; ORM metadata declarations were missing and are now aligned in src/models/entity.py, with a regression assertion added to test_stage1_database_architecture.py. Owner test verification is pending.
- [x] Hardened Industry seed behavior: code-level seed version constant, idempotent insert of missing approved rows, preflight drift rejection, and rollback/re-raise on failure. Added disposable SQLite regression module src/tests/test_industry_seed.py.
- [x] Implement persistent Industry seed-version history and terminal forward-only migrations in both lineages (clean v21 / historical-v9 v22), including SHA-256 definition fingerprint, immutable UPDATE/DELETE triggers, monotonic INSERT trigger and contiguous-version preflight. Owner verification remains pending.
- [ ] Owner-run updated W2 Part 1 after Sync for seed-history migration/immutability and Company symbol metadata parity.
- [x] Record static in-repository Company/Industry writers, readers, UI/template/forecast/KPI consumers, relationship constraints and legacy-field usage in DB_AUD_003_COMPANY_INDUSTRY_CALLER_INVENTORY_2026-12-17.md.
- [ ] Complete dynamic/external API/DTO/deployment caller inventory and obtain confirmation of any external deployment command, scheduled job or operator procedure that invokes seed_data.py. Static in-repository review found no automatic call from desktop UI startup or init_db.py; direct script execution is the only located invocation path.
- [x] Record W2 regression evidence: Part 2 passed 84 tests across Company onboarding, fiscal-calendar and canonical-writer modules; this is historical evidence for the prior revision and does not verify the newly added metadata assertion.
- [x] Include Company symbol metadata parity assertion in the updated W2 Part 1 owner-run partition; verification is pending under the combined item above.
- [x] Add privacy-safe, read-only Company/Industry evidence collector and disposable SQLite tests: `src/scripts/inspect_company_industry_state.py` / `src/tests/test_inspect_company_industry_state.py`. This is tooling only, not a database observation.
- [x] Owner ran the privacy-safe collector after Sync and supplied aggregate JSON; result is recorded in WAVE_W2_REPORT.md (2026-12-18).
- [x] Obtain owner-run aggregate catalog/data evidence for the configured local SQLite database; seven approved Industry rows, one Company row, zero blank/duplicate ticker groups and both expected indexes are reported. This snapshot does not establish all deployment environments.
- [x] Resolve legacy-field retention and lifecycle questions through explicit owner decisions; any physical removal/change still requires a separate approved migration plan.
- [ ] Reconcile all original ACs.

### Task 004 — DB-AUD-004 — Report/ReportVersion/PIT audit
**Formal status:** PARTIAL · **Wave:** W3
- [x] Initial model/ingestion/PIT findings recorded.
- [x] Revalidated owner-approved four-level audit/restatement rank and canonical cutoff-first selector; canonical query fails closed on equal rank/time tie.
- [x] Confirmed legacy selector/query still omit quality rank and deterministic equal-publication tie-break; legacy CODAL still accepts missing source ID, lacks payload fingerprint and makes late-arriving versions current.
- [x] Identified canonical selector review risks: report-level grouping key does not explicitly include canonical_report_id, and persisted audit/restatement fields cannot represent UNKNOWN.
- [x] Reconciled owner-reported W3 regression partitions: 582 passed, 0 failed across the exact 18-module union; the result is fixture evidence and is not tied to a supplied Git SHA.
- [x] Complete the in-repository static Report identity, replay/fingerprint and located reader/query crosswalk; external/deployment reachability remains explicitly bounded.
- [x] Analyze late-arriving publication and current-version selection across the located legacy and canonical consumers.
- [x] Reconcile primary period versus Fact-level period against the settled owner decision and DB-DES-003.
- [ ] Obtain owner-supplied installed Report/ReportVersion identity evidence; test fixtures do not substitute for real rows.
- [ ] Reconcile all original ACs.

**Baseline limitation:** The original Master Packet §1.1 narrative scope/outcome remains authoritative, but no separate Outcome field or numbered Task AC set is registered. Settled owner decisions remain in force and are not re-asked. Task percentage remains NOT BASELINED.

### Task 005 — DB-AUD-005 — Existing data and environment audit
**Formal status:** PARTIAL · **Wave:** W4
- [x] Source-level database configuration and migration-ledger behavior reviewed.
- [x] Reconciled owner §9.59 historical-v9 restore through v13 and §9.60 bounded numeric-storage audit (505 raw values; 497 INTEGER / 8 REAL).
- [x] Revalidated current source lineages: clean v1–v19 and historical-v9 v10–v20; relative SQLite URL still makes actual target identity working-directory dependent.
- [x] Obtain owner-run read-only inventory for the configured local SQLite database: `D:\\winprojects\\analyzer\\tehran_stock.db`, SQLite 3.45.3, journal `delete`, historical-v9 ledger v1–v13, DDL/PRAGMA/counts, `foreign_key_check=[]`, `integrity_check=['ok']` (2026-12-15).
- [x] Reuse successful owner-run W2 regression evidence for the four schema/lineage modules in W4's test set: all passed within Part 1 (116 passed, 0 failed).
- [x] Record target data disposition: canonical writer tables empty; `raw_financial_facts` has 505 rows; `forecast_versions` and `forecast_input_refs` absent on this target.
- [ ] Establish any additional environment and live SQLAlchemy-connection identity; complete target-specific migration-safety evidence.
- [ ] Reconcile each original AC and any explicit environment limitations.

### Task 006 — DB-DES-001 — Canonical financial input logical contract
**Formal status:** DONE · **Wave:** W0 (baseline carry-forward; no re-execution)
- [x] Canonical FinancialFact identity and required relationships.
- [x] Metric versus source-label/mapping boundaries and OTHER_* handling.
- [x] Value/unit/NULL/ZERO_FALLBACK and numeric policy.
- [x] Uniqueness, dimensions, immutable versions and PIT/comparative facts.
- [x] Provenance, standards/data separation, audit, atomicity and idempotency.
- [x] Logical-design boundary and independent follow-up Tasks preserved.

### Task 007 — DB-DES-002 — Metric identity and Mapping contract
**Formal status:** PARTIAL · **Wave:** W5
- [x] Metric identity and separation of Raw Header, Standard Header, Label/Category, Metric and Mapping Rule documented.
- [x] BANK periodic structural dictionary and sample crosswalk evidence recorded.
- [x] Revalidated current FinancialMetric/MappingRule/MappingDecision and canonical approval/binding model; writer requires caller-supplied metric/dimension selections and scoped approval.
- [x] Confirmed DB-ING-010/011 assigns zero canonical Metric IDs; all BANK Metric/Dimension candidates remain non-executable.
- [ ] Complete semantic row/column mapping and dimension identity/reconciliation.
- [ ] Obtain valid workbook/hash-linked structural evidence where required.
- [ ] Resolve ambiguous mappings only through approved owner decisions; preserve fail-closed behavior.
- [ ] Reconcile original ACs.

### Task 008 — DB-DES-003 — Report/Period and multi-period contract
**Formal status:** PARTIAL · **Wave:** W3
- [x] Logical Jalali, INSTANT/DURATION, Fact-level basis, comparative, PIT and runtime-derived contract documented.
- [x] Revalidated explicit period-assignment groups, evidence refs, exact coordinate coverage and canonical writer's per-Fact period persistence.
- [x] Identified physical CHECK gap for impossible Jalali day/month/leap tuples under direct SQL; writer-level validation alone is insufficient.
- [x] Reconciled owner-reported W3 regression partitions: 582 passed, 0 failed across the exact 18-module union; installed-schema and real-source acceptance remain open.
- [x] Mapped all six existing DB-DES-003 §12 closure requirements in the W3 report without promoting them to formal Task ACs.
- [x] Reconcile contract with DB-AUD-002 and all located in-repository consumers; dynamic/external paths remain a stated limit.
- [ ] Resolve operational fiscal calendar and physical constraints.
- [ ] Close remaining selector/date questions and define executable acceptance evidence.
- [ ] Reconcile original ACs.

**Baseline limitation:** DB-DES-003 §12 has six explicit linked closure requirements and an acceptance paragraph, but Master Packet §1.1 does not register them as numbered Task ACs. Formal Task percentage remains NOT BASELINED pending owner authority.

### Task 009 — DB-DES-004 — Market/FX/Share contract
**Formal status:** PARTIAL · **Wave:** W7
- [x] Logical MarketDaily, FXRate, ShareCountHistory, CorporateAction and FX conversion contract documented.
- [x] Owner-approved MarketDaily field/unit and FX conversion rules recorded.
- [x] Revalidated current source: Migration10/11 and models provide EXCHANGE_CENTER plus unique partial Jalali indexes; current Market/FX adapters enforce the approved V1 fields/types.
- [ ] Resolve publication/availability and revision/correction contracts.
- [x] G-06 design: define the source-backed Feed Profile-to-service admission contract proposal (server-resolved active/versioned profile, immutable V1 context, domain-specific bindings, fail-closed validation, and generic FX compatibility boundary); see DB_AUD_004 §9.284 and Master Packet §9.284. [ ] G-06 implementation/acceptance remains open: complete front-end Feed Profile linkage and owner-approved revision/time semantics; implement/prove V1 admission so file feeds are restricted to FREE_MARKET/EXCHANGE_CENTER while generic six-value FX persistence remains compatible pending owner disposition; run owner preflight on tracked Market/EXCHANGE_CENTER artifacts (FREE_MARKET sample is a test fixture, not a distinct schema prerequisite under §9.31). OPERATIONAL is intentionally covered by test_ingestion_fx.py; do not remove enum values or narrow ORM/migrations without caller/FXConversionRule row inventory and explicit approval.
- [x] G-06 persistence/revision design review: recommend persistent FeedProfile/FeedProfileVersion catalog using the template-catalog lifecycle and CanonicalApproval for scoped approval; preserve duplicate/conflict behavior until an append-only revision store/read policy is owner-approved. See DB_AUD_004 §9.285 and Master Packet §9.285. This is design only, not implementation authorization.
- [x] G-06 schema design: specify FeedProfile, immutable FeedProfileVersion, typed Market/FX configuration subtypes, lifecycle/supersession/immutability constraints, nullable IngestionRun version binding, and dual-lineage forward-migration/rehearsal contract. Design only; owner decisions and implementation remain open. See DB_AUD_004 §9.286 and Master Packet §9.286.
- [x] G-06 scope/approval refinement: align Feed Profile approval with exact-scope CanonicalApproval resolution; define Market/FX V1 scope constraints, digest canonicalization boundaries and conservative source-grounded defaults. Owner confirmation remains pending; no implementation. See DB_AUD_004 §9.287 and Master Packet §9.287.
- [x] G-06 implementation test plan: map Feed Profile unit, approval, lifecycle, Market/FX admission, IngestionRun binding, clean-v23/historical-v9-v24 migration parity and disposable rehearsal coverage onto existing repository test harnesses. Design only; no tests executed. See DB_AUD_004 §9.288 and Master Packet §9.288.
- [ ] Define ShareCountHistory/CorporateAction entry and effective/publication semantics.
- [ ] Reconcile model/readers/writers, legacy migration constraints and atomicity.
- [ ] Reconcile original ACs.

### Task 010 — DB-DES-005 — IngestionRun and atomicity contract
**Formal status:** PARTIAL · **Wave:** W3
- [x] Logical ingestion unit, lifecycle, validation-before-persistence, atomicity, audit, idempotency, duplicate/conflict and retry/concurrency contracts documented.
- [x] Revalidated current Market/FX whole-batch rejection and durable STARTED/FAILED audit helpers; old partial-acceptance findings are superseded.
- [x] Revalidated Excel canonical STARTED + whole-report transactional writer/readback path.
- [x] Confirmed legacy CODAL durable-STARTED/same-Run transition gap and single-period/raw-fact boundary; manual ShareHistory has no IngestionRun and CorporateAction batch writer was not established.
- [x] Reconciled owner-reported W3 regression partitions: 582 passed, 0 failed across the exact 18-module union; this does not close production/caller or concurrency evidence.
- [x] Mapped all 10 DB-DES-005 §11 contract criteria in the W3 report without promoting them to formal Task ACs.
- [x] Reconcile the located service writers/callers and IngestionRun model against DB-DES-005; external/deployment callers remain a stated limit.
- [ ] Determine real feed fingerprint/revision identity.
- [x] Review transaction ownership and caller/session boundaries for the located source paths; manual ShareHistory policy and external callers remain owner-gated.
- [ ] Complete concurrency uniqueness and atomicity/idempotency/failure/retry test evidence.
- [ ] Reconcile original ACs.

**Baseline limitation:** DB-DES-005 §11 provides 10 linked contract acceptance criteria, but Master Packet §1.1 does not register them as numbered Task ACs. Manual ShareHistory boundary, CorporateAction path, remaining CODAL gaps and owner verification remain open; Task percentage stays NOT BASELINED.

### Task 011 — DB-MIG-001 — Migration and data compatibility plan
**Formal status:** PARTIAL · **Wave:** W4
- [x] Forward-only migration and data-compatibility plan artifact exists.
- [x] Updated the plan to current clean v1–v19 / historical-v9 v10–v20 source paths.
- [x] Identified Migration 18/19 forecast table DROP without populated-row preflight and Migration 17/18 company_table_template rebuild as explicit owner-evidence/approval gates.
- [x] Obtain configured local target inventory and resolve its migration-9 lineage as historical `codal_excel_source_metadata`, followed by valid historical-v9 migrations 10–13.
- [x] Establish forecast table disposition on this target: both tables absent; no rows to retain here. Other targets remain unverified.
- [ ] Obtain remaining owner decisions and exact ambiguous-record dispositions for any other target.
- [x] Record regression evidence for migration/lineage/template/writer modules: all seven W4 test modules passed within W2's 324/0 owner run.
- [ ] Complete safe migration/backup/rollback acceptance plan; no migration execution by agent.
- [ ] Reconcile original ACs.

### Task 012 — DB-MIG-002 — Approved migration implementation
**Formal status:** PARTIAL · **Wave:** W4
- [x] Historical v9 recovery and controlled migrations 10–13 recorded on isolated candidate/rehearsal paths; owner restored target at v13 in §9.59.
- [x] Reconciled that current source now defines clean v14–v19 and historical-v9 v14–v20; runtime evidence for these later migrations is not yet located.
- [x] Record owner-run regression evidence from W2: historical-v9 lineage, migration guards, schema parity, architecture/template catalog and canonical writer modules passed; this is not a substitute for isolated v14–v20 migration rehearsal.
- [ ] Complete owner-run isolated rehearsal and cross-lineage acceptance for v14–v19 / v14–v20.
- [ ] Reconcile owner evidence and operational rollout boundaries.
- [ ] Preserve immutable historical migrations and no unapproved data rewrite.
- [ ] Reconcile original ACs.

### Task 013 — DB-MIG-003 — Database integrity parity
**Formal status:** DONE · **Wave:** W1
- [x] F-02 six NULL/SQL-UNKNOWN cases, valid controls, idempotency and preflight coverage authored.
- [x] Expanded F-02 direct-SQL INSERT/UPDATE matrix authored across metadata-created, clean v1–19 and historical-v9 v10–20 fixtures in `test_schema_integrity_parity.py`.
- [x] F-03 raw-SQL server-default parity authored across metadata, clean and historical-v9 schemas.
- [x] F-04 Jalali validity/incomplete-tuple direct-SQL coverage authored for clean and historical-v9 lineages.
- [x] Historical owner-run focused result recorded: 13 passed in 4.66s; this predates the expanded three-schema matrix and is not its pass result.
- [x] Owner supplied the initial consolidated W1 output: 166 passed / 13 failed / 179 total (2876.79s); all failures were traced to fixture setup and corrected in test-only changes.
- [x] Owner reran the consolidated W1 command after those fixture corrections: **179 passed in 3092.75s; 0 failed**. Owner-run evidence; exact local commit SHA was not supplied. No pytest was run by the agent.
- [x] Owner-approved forward-only FK retrofit implemented and owner-verified: clean v20 / historical-v9 v21; exact FK metadata/actions, orphan preflight, preservation and rollback.
- [x] Reconcile AC1–AC6 against the final owner-run eight-module result: 198 passed in 1037.62s, 0 failed (2026-12-17); separate rollback-interruption test: 1 passed. Task 013 DONE per Master Packet §9.257.

### Task 014 — DB-ING-001 — Canonical Excel input candidate boundary
**Formal status:** DONE · **Wave:** W0 (baseline carry-forward; no re-execution)
- [x] Immutable candidate boundary, source provenance, explicit approval selections and Jalali/temporal validation.
- [x] Exact Decimal/source-literal preservation, explicit zero and ZERO_FALLBACK distinctions.
- [x] Ownership/exclusion and matcher-bound coordinate controls.
- [x] Owner acceptance evidence recorded; remaining locale/production resolver work stays outside this Task's closed scope.

### Task 015 — DB-ING-002 — Canonical admission and persistence plan
**Formal status:** DONE · **Wave:** W0 (baseline carry-forward; no re-execution)
- [x] Pure all-or-nothing admission and non-executable persistence plan.
- [x] Explicit context, approval, value, period, duplicate/conflict and correction checks.
- [x] Signed-64-bit conversion and ZERO_FALLBACK semantics.
- [x] Owner acceptance evidence recorded; physical persistence compatibility remains in separate Tasks.

### Task 016 — DB-ING-003 — Excel adapter readiness
**Formal status:** PARTIAL (4/7 = 57%) · **Wave:** W6
- [x] Reader → deterministic matcher → Candidate → Admission chain and scope controls.
- [x] Persistent shared-BANK Catalog/lifecycle and Writer FK integration.
- [x] Explicit period grouping on Template-owned coordinates and adapter evidence.
- [x] Existing owner-run regression evidence recorded.
- [ ] Register and approve a real shared Template.
- [ ] Complete semantic/temporal mapping and financial CSV contract.
- [ ] Accept an independent real Workbook end-to-end through Adapter and Writer.

### Task 017 — DB-TEST-001 — Model and migration tests
**Formal status:** DONE · **Wave:** W1
- [x] Focused SQLite model/migration tests and historical owner-reported 23-pass command recorded; that result predates the current consolidated W1 revision.
- [x] Owner supplied initial consolidated W1 output: 166 passed / 13 failed / 179 total; fixture-only causes were corrected.
- [x] Owner reran the consolidated W1 command after fixture corrections: **179 passed in 3092.75s; 0 failed**. Exact local commit SHA was not supplied; no pytest was run by the agent.
- [x] Reconciled the available authoritative legacy scope in Master Packet §9.39, task-specific report and this checklist.
- [x] Complete direct-SQL Jalali-native CanonicalFinancialPeriod INSERT/UPDATE coverage through both supported full migration lineages, including leap-year and month/day boundaries.
- [x] Verify Migration 12 nullable-source partial unique indexes across independent SQLite connections.
- [x] Reconcile the finite narrative scope in Master Packet §9.39; no numbered AC denominator is invented. The final eight-module owner run passed 198 tests in 1037.62s (2026-12-17). Task 017 DONE per Master Packet §9.257.

### Task 018 — DB-TEST-002 — Ingestion and PIT tests
**Formal status:** DONE · **Wave:** W0 (baseline carry-forward; no re-execution)
- [x] Multi-period Excel interpretation/admission coverage.
- [x] Report-version PIT selection and replay/conflict coverage.
- [x] Canonical Writer persistence/readback and approval resolution.
- [x] Transaction rollback and owner-run regression evidence.
- [x] Test scope closed; production template/mapping, operational migration and Stage 5 consumer integration remain separate Tasks.

### Task 019 — DB-TEST-003 — Excel integration and downstream contracts
**Formal status:** PARTIAL · **Wave:** W8
- [x] Canonical Excel adapter→admission→writer→readback path exists and has owner-run synthetic regression evidence; final ForecastEngine boundary in DB→query→adapter integration is stubbed.
- [x] G1 monetary conversion policy and marker are implemented and owner-tested at code level; G6 explicit Jalali weighted-share target range is implemented and owner-tested.
- [x] G2 fail-closed BANK Stage5 guard is implemented and owner-tested (420 passed), but semantic Metric/Dimension mapping and approval remain open.
- [ ] Apply/verify clean Migration16 / historical-v9 Migration17 on installed targets; old facts remain NULL-marker.
- [ ] Complete BANK Stage5 semantic mapping/approval and real production workbook/template acceptance.
- [x] Explicitly exclude retired PDF test scope.

### Task 020 — DB-EXIT-001 — Final Database Configuration exit assessment
**Formal status:** PARTIAL · **Wave:** W8
- [x] Evaluate all ten global exit criteria as PARTIAL with current evidence and explicit blockers in DB_EXIT_001_FINAL_ASSESSMENT.md (2026-12-13).
- [x] Reconcile architecture, ORM/schema, period, PIT, provenance, market/FX, migration, atomicity and integration boundaries against W0–W7 reports.
- [x] Record owner-run focused/integration test evidence and retain fixture/installed-DB limitations.
- [ ] Close only when all critical exit criteria are evidenced; all ten remain PARTIAL.

### Task 021 — DB-STD-001 — Input type inventory
**Formal status:** PARTIAL · **Wave:** W7
- [x] Shared base information and two CODAL ReportTypes fixed.
- [x] DB-STD-004 input selection contract completed.
- [x] MarketDaily sample field meanings/units and CODAL/script/Jalali date facts recorded.
- [x] Revalidated the V1 input boundary: Market adapter uses J-Date/Ticker/Close/Volume/No/Value; FX XLSX adapter permits only FREE_MARKET/EXCHANGE_CENTER.
- [ ] Resolve MarketDaily publication/availability and revision/correction.
- [ ] Resolve FX calendar/provenance and FREE_MARKET sample.
- [ ] Determine ShareCountHistory/CorporateAction intake method.
- [ ] Reconcile original ACs without reopening superseded owner decisions.

### Task 022 — DB-STD-002 — Monthly activity report standard
**Formal status:** PARTIAL · **Wave:** W5
- [x] Six-category parent taxonomy and three BANK samples reviewed.
- [x] Candidate Metric/Dimension register and key NULL/zero/sign/ambiguity rules recorded.
- [x] Reconciled the 18 Metric / 7 Dimension register as draft-only; six-category taxonomy applies to monthly BANK reports only.
- [x] Reconfirmed the open semantic set: A28/A29, finance-cost classification, profit/loss sign and dual nature, FX versus net open position, net change versus gross movement, and implicit adjustments.
- [ ] Resolve ambiguous/dual-nature metrics, sign semantics, A28/A29, finance-cost classification, FX, net change and implicit adjustments.
- [ ] Complete Metric/Dimension approval and reconciliation.
- [ ] Expand/close remaining sample coverage; absence of a row is not zero.
- [ ] Keep scope limited to monthly BANK reports.

### Task 023 — DB-STD-003 — Periodic annual financial report standard
**Formal status:** PARTIAL · **Wave:** W5
- [x] 3/6/9/12-month family and BANK dictionary v1.1 with 17 Standard Headers fixed.
- [x] Parsian title-to-header structural mapping and temporal crosswalk documented.
- [x] Reconciled DB-ING-010 459-cell candidate: 227 fully classified only across measure/row/temporal roles, 232 candidate/unresolved, zero canonical Metric IDs.
- [x] Recorded DB-ING-011 report-only review and Farvardin/YTD supplement; machine JSON remains unchanged due approval block and D211 correction is not persisted.
- [ ] Complete restatement bridge.
- [ ] Resolve supplementary/multilevel table structures and comprehensive income output defect.
- [ ] Validate independent 3- and 9-month samples and annual behavior.
- [ ] Independently establish Postbank sample identity and reconcile hash-linked workbook evidence.

### Task 024 — DB-STD-004 — Input selection and frontend admission contract
**Formal status:** DONE · **Wave:** W0 (baseline carry-forward; no re-execution)
- [x] Independent contract for CODAL and Market/FX/Share/CorporateAction domains.
- [x] Required context, source/company/industry resolution and active-standard controls.
- [x] UI versus server validation, Reject/clarification and no auto-reclassification.
- [x] Contract-only boundary preserved; UI/API implementation remains elsewhere.

### Task 025 — DB-STD-005 — Non-financial input standards
**Formal status:** PARTIAL · **Wave:** W7
- [x] MarketDaily, FXRate, ShareCountHistory and CorporateAction domain contract recorded.
- [x] MarketDaily field/unit decisions and EXCHANGE_CENTER/FREE_MARKET conversion semantics recorded.
- [x] Current adapter crosswalk matches the approved MarketDaily fields; current FX XLSX adapter matches the two approved V1 types and sell-only/×10 rules.
- [x] Identified generic ingest_fx_rates scope leak: VALID_FX_RATE_TYPES also accepts OPERATIONAL/OFFICIAL/ESTIMATED/MANUAL_OPERATOR beyond V1.
- [ ] Resolve MarketDaily publication/availability and revision/correction.
- [ ] Obtain FREE_MARKET sample and close FX calendar/provenance.
- [ ] Determine ShareCountHistory/CorporateAction intake method.
- [ ] Reconcile Feed profile with company/ticker and Market identity.
- [ ] No ingestion/mapping to another feed without a valid profile.

### Task 026 — DB-DES-006 — CODAL to canonical FinancialFact pipeline
**Formal status:** PARTIAL · **Wave:** W8
- [x] Target Excel adapter-to-canonical path and validation/admission stages documented.
- [x] Current canonical Excel writer orchestration and synthetic writer/readback path verified in source/tests; generic canonical Excel persistence exists.
- [x] Distinguished generic Excel writer from legacy CODAL acquisition/caller, which still writes RawFinancialFact and retains replay/late-arrival/single-period gaps.
- [ ] Complete CODAL-specific call-site and installed schema/data audit.
- [ ] Resolve safe disposition of Raw/Normalized/Derived legacy models and consumers.
- [ ] Determine real workbook fingerprint/revision and approved mappings.
- [ ] Complete physical design and non-destructive migration plan; no unapproved deletion/rewrite.
- [ ] Reconcile original ACs.

### Task 027 — DB-AUD-006 — CODAL canonical implementation readiness audit
**Formal status:** PARTIAL · **Wave:** W2
- [x] Current CODAL adapter/pipeline, DTO, writer, ReportVersion/Period and mapping evidence reviewed.
- [x] Revalidated PDF retirement and the current `ingest_excel_source()` → `write_canonical_plan()` orchestration; synthetic writer/readback integration test exists. Older DB-AUD-006/013 statements that no canonical writer exists are superseded by current source.
- [x] Confirmed the desktop UI shell has no ingestion entrypoint in the inspected tree; do not claim a complete production caller inventory from this limited finding.
- [ ] Complete call-site/dynamic-reference inventory.
- [x] Record W2 regression evidence: Part 3 passed 124 tests across Excel ingestion, admission and template-catalog modules; this does not replace representative production-source/revision or production-caller evidence.
- [ ] Obtain schema/data and source-revision evidence from authorized owner-run sources.
- [ ] Reconcile migration/legacy boundaries before any removal or schema change.
- [ ] Reconcile original ACs.

### Task 028 — DB-DES-007 — Excel source observation DTO
**Formal status:** DONE · **Wave:** W0 (baseline carry-forward; no re-execution)
- [x] Immutable DTO/Reader contract and implementation.
- [x] Literal text/native numeric, blank/zero, axes, merged ranges, diagnostics and unsupported-cell rejection.
- [x] Owner-run validation evidence recorded; template matching remains separate.

### Task 029 — DB-AUD-007 — Excel DTO evidence fit assessment
**Formal status:** DONE · **Wave:** W0 (baseline carry-forward; no re-execution)
- [x] Four workbook pattern crosswalk and DTO refinements documented.
- [x] Owner-run five-workbook validation evidence recorded.
- [x] Hash/version and independent-workbook limitations preserved; template approval remains separate.

### Task 030 — DB-AUD-008 — Excel library capability assessment
**Formal status:** DONE · **Wave:** W0 (baseline carry-forward; no re-execution)
- [x] Library inventory, feature spike, owner-run synthetic benchmark and workbook report crosswalk.
- [x] Final V1 Reader profile and unsupported cell kinds documented.
- [x] No Calamine/pandas selection or unapproved dual-pass parsing introduced.

### Task 031 — DB-ING-004 — Excel DTO literal-value correction
**Formal status:** DONE · **Wave:** W0 (baseline carry-forward; no re-execution)
- [x] Literal text and native numeric represented separately.
- [x] Blank distinct from zero; bool separated from numeric.
- [x] Owner-run combined regression evidence recorded.

### Task 032 — DB-ING-005 — openpyxl native numeric reader correction
**Formal status:** DONE · **Wave:** W0 (baseline carry-forward; no re-execution)
- [x] Literal text and native numeric accepted without stringification/coercion/rounding.
- [x] Formula rejected; unsupported Boolean/date/error cells explicitly bounded.
- [x] Owner-run workbook and focused regression evidence recorded.

### Task 033 — DB-ING-006 — Company Table Layout Template
**Formal status:** PARTIAL (6/8 = 75%) · **Wave:** W6
- [x] Workbook fingerprint and structural Candidate definition (17 tables, 15 subtables, 94 header anchors, 60 spans).
- [x] 17 title crosswalk to BANK Header dictionary.
- [x] Shared-BANK Catalog compatibility and deterministic table-level matcher.
- [x] Owner-run structural regression and 60-span/459-cell DRAFT batch evidence.
- [ ] Complete semantic mapping and owner approval.
- [ ] Accept an independent later-period Workbook through Adapter/Writer.

### Task 034 — DB-ING-007 — Market/FX file adapter alignment
**Formal status:** DONE · **Wave:** W0 (baseline carry-forward; no re-execution)
- [x] Owner UAT acceptance recorded (24 tests; MarketDaily/EXCHANGE_CENTER warnings accepted under owner decision).
- [x] Historical proposed scope explicitly superseded; do not reopen without regression evidence.

### Task 035 — DB-ING-008 — Atomic Market/FX ingestion
**Formal status:** PARTIAL · **Wave:** W7
- [x] Application-level fail-closed batch validation and atomic transaction/audit behavior implemented.
- [x] Owner-run focused acceptance evidence recorded (13 passed; 2026-11-20).
- [x] Revalidated current source: clean Migration10 / historical-v9 Migration11 and current models support EXCHANGE_CENTER and unique partial Jalali indexes; owner §9.59 restore through v13 includes that migration by lineage.
- [x] Current MarketDaily adapter allowlist and FX XLSX two-type boundary match the owner-approved V1 input contract.
- [ ] Obtain post-Migration10 owner regression/concurrency output and full installed-schema inventory across environments; the 13-pass run predates the migration.
- [ ] Restrict generic ingest_fx_rates to V1 types or obtain explicit owner disposition for non-V1 direct callers.
- [ ] Keep source-defined indexes distinct from proof of installed schema in every environment.

### Task 036 — DB-IMPL-001 — Canonical database and Excel writer implementation
**Formal status:** PARTIAL · **Wave:** W8
- [x] Reconciled identity to Master Packet §9.45–§9.49 and `reports/DB_IMPL_001_CANONICAL_DATABASE_AND_EXCEL_WRITER.md`; this was one of the two implementation workstreams included in the dashboard but omitted from the numbered Task register.
- [x] Canonical Jalali ORM/schema and additive Migration 9 source exist; legacy tables/rows are preserved and historical alternate-v9 ledger names fail closed.
- [x] Canonical Excel Writer implements explicit bindings/approvals, report/version/period/fact/provenance persistence, durable STARTED, atomic completion, rollback/FAILED audit, replay/conflict/correction behavior and canonical PIT query.
- [x] Owner-run focused evidence in the implementation report: 94 successful tests; later owner evidence for conversion and Stage5/6 integration is separately recorded in Master Packet §§9.86, 9.89–9.96.
- [ ] Reconcile historical `codal_excel_source_metadata` Migration 9 lineage and obtain owner-run read-only inventory for each installed target.
- [ ] Obtain explicit owner approval and controlled target verification for the clean/historical migration lineage; no agent migration is authorized.
- [ ] Obtain production workbook, Template, Metric/Dimension, temporal/unit approvals and complete real caller integration.
- [ ] Reconcile original acceptance scope; no numbered Task AC denominator is registered, so Task/Wave percentages remain NOT BASELINED.

### Task 037 — DB-IMPL-003 — Canonical share-count history implementation
**Formal status:** PARTIAL · **Wave:** W7
- [x] Reconciled identity to Master Packet §9.50 and `reports/DB_IMPL_003_CANONICAL_SHARE_HISTORY_DESIGN.md`; this was the second implementation workstream included in the dashboard but omitted from the numbered Task register.
- [x] Owner-approved V1 scope preserved: manual total company shares only, effective Jalali date, no historical backfill before software-use start, no share-class split and no CorporateAction/CODAL feed.
- [x] Append-only canonical observation and software lifecycle models, clean Migration 11 / historical-v9 Migration 12 guards, transactional recording service, UTC recorded-at PIT visibility, explicit correction/supersession chain and canonical history query implemented.
- [x] Canonical Stage5 weighted-share adapter uses explicit target Jalali range and full-window coverage; no fallback to legacy ShareCountHistory/CorporateAction. Owner-run regression: 405 passed in 712.59s on 2026-11-29.
- [x] Owner §9.59 target inventory through historical-v9 v13 reports canonical share-history tables absent; this does not prove installation of the new historical Migration12.
- [ ] Integrate `register_share_history_menu_action()` with an actual application host/navigation entrypoint; none is present in the current repository checkout.
- [ ] Obtain owner-run target-specific inventory and controlled verification/deployment of clean Migration11 / historical-v9 Migration12 on each supported target; no agent migration is authorized.
- [ ] Complete UI/application-host acceptance and reconcile original acceptance scope; no numbered Task AC denominator is registered, so Task/Wave percentages remain NOT BASELINED.
### Task 038 — DB-IMPL-002 — Recovery Artifact V1 Milestone A
**Formal status:** DONE · **Wave:** W0 (baseline carry-forward; no re-execution) (8/8)
- [x] Artifact-only validator for Manifest/Report/Authorization with strict parsing and closed-world schemas.
- [x] JCS, envelope, G8/G9 digest checks and cross-artifact structural binding.
- [x] Eight official ACs reconciled with owner-run result 204 passed.
- [x] Hard exclusions retained: no SQLite, filesystem discovery, backup/snapshot, SQL, module loading, clock/trusted time, authentication, ORM, migration, DB writes, Runner or dispatch.

## Wave assignment index

| Wave | Tasks | Purpose |
|---|---|---|
| W0 | 12 DONE carry-forwards; inventory reconciliation now CLOSED | Preserve DONE evidence; register Task 036/DB-IMPL-001 and Task 037/DB-IMPL-003 from existing Master Packet workstreams. Task 035 preflight only; delivery is W7. |
| W1 | 013, 017 | Integrity parity and model/migration test evidence |
| W2 | 001, 003, 027 | Schema/entity inventory and CODAL readiness audit |
| W3 | 002, 004, 008, 010 | Report/Period/PIT/atomicity contracts and audits |
| W4 | 011, 012, 005 | Migration plan/implementation acceptance and installed-environment evidence |
| W5 | 022, 023, 007 | BANK monthly/periodic standards and semantic mapping |
| W6 | 016, 033 | Shared BANK Template, Adapter, semantic approval and independent workbook acceptance |
| W7 | 009, 021, 025, 035, 037 | Market/FX/Share contracts, input standards, atomic ingestion and canonical share history |
| W8 | 019, 020, 026, 036 | Canonical database/Excel Writer, end-to-end integration, downstream contracts and final exit |

**Wave assignment is reconciled and W0 is CLOSED.** All 38 numeric Task identities are now accounted for, including Task 036/DB-IMPL-001 in W8 and Task 037/DB-IMPL-003 in W7. Each execution Wave still verifies original Outcomes/ACs, dependencies and mutable-resource conflicts before Delivery. Completed Tasks are not scheduled for rework. Task 035 is assigned to W7 for delivery; W0 performed inventory/status preflight only. Its historical EXCHANGE_CENTER/Jalali-index source residuals are superseded by Migration10/11; W7 still requires post-migration owner verification, all-environment schema inventory and generic FX service V1-scope reconciliation.



## W2 owner test verification — 2026-12-15

The owner supplied successful output for the three non-overlapping W2 partitions in `temp.md`: Part 1 **116 passed**, Part 2 **84 passed**, Part 3 **124 passed**. Total: **324 passed / 0 failed across 19 unique modules**. Durations: 6640.34s, 4973.98s and 2509.46s respectively. This supersedes the earlier 323 passed / 1 failed consolidated attempt for current W2 test verification; the stale migration-version expectation was corrected to 19 before these successful runs.

Task 001's owner-run test subset is verified; Tasks 003 and 027 have successful relevant regression coverage, but their broader catalog/caller/source evidence remains open. All three Tasks remain formally PARTIAL. W2 remains OPEN pending non-test owner evidence and source-inventory closure. Wave acceptance remains NOT BASELINED; no formal AC denominator or percentage is invented. The assistant did not run pytest or migrations.


## W4 regression-test evidence — 2026-12-15

All seven modules in the W4 prepared regression command were already executed successfully in the owner's W2 partitions: four in Part 1, one in Part 2 and two in Part 3. Their results are included in **324 passed / 0 failed across 19 unique modules**. The W4 regression-test evidence is therefore reconciled; no duplicate test run is requested. Tasks 005/011/012 remain PARTIAL because installed-environment inventory, migration data disposition/rebuild safety and isolated later-lineage migration rehearsal remain open.


## W4 focused forecast-trigger regression evidence — 2026-12-15

- [x] Correct invalid INSERT-trigger fixture syntax (explicit target columns and VALUES; SQLite does not accept DEFAULT VALUES in trigger bodies).
- [x] Record owner rerun of `test_stage1_database_integrity.py`: **16 passed / 0 failed in 1.25s** after the fixture correction.
- [ ] Continue owner evidence for Migration 17/18 rebuild preservation and isolated clean/historical-v9 v14–v20 rehearsal; this focused test does not close those gates.

Tasks 005/011/012 remain PARTIAL; W4 remains OPEN and acceptance NOT BASELINED.


## W4 Migration 17/18 rebuild-preservation follow-up — 2026-12-15

- [x] Harden shared BANK template rebuild to preserve caller-created SQL indexes/triggers and fail closed on unsupported legacy schema extensions.
- [x] Add regression coverage for custom index retention and custom trigger behavior after rebuild.
- [x] Verify changed GitHub files by refetching exact content.
- [ ] Owner runs the focused regression module and reports the result; no pass is assumed before that run.
- [ ] Complete isolated clean v14–v19 and historical-v9 v14–v20 migration rehearsals and remaining installed-environment evidence.

Runner commit: `7f4de583df20aada2fe1e2e1cdace156a57a0789`; test commit: `7a438d703077b270aea91e78b0b7cc7749b0ad93`. Tasks 005/011/012 remain PARTIAL; W4 OPEN; acceptance NOT BASELINED.


## W4 owner test result — template rebuild preservation (2026-12-16)

- [x] Owner ran the focused `test_shared_bank_scope_migration_rebuilds_legacy_root_and_preserves_version_fk` regression: **1 passed / 26 deselected in 35.41s**.
- [ ] Full clean v14–v19 and historical-v9 v14–v20 migration rehearsals remain outstanding.
- [ ] Installed-environment/connection identity and remaining rollout evidence remain outstanding.

W4 remains OPEN; Tasks 005/011/012 remain PARTIAL; acceptance NOT BASELINED.


## W4 rollback regression — owner run pending (2026-12-16)

- [x] Add deterministic fault-injection test for failure during custom-trigger restoration after the template table replacement.
- [x] Assert original legacy schema/data, custom trigger, no temporary table, and original FK pragma state after rollback.
- [x] Refetch and exact-content verify the test file.
- [ ] Owner runs the rollback regression together with the previously passing preservation regression.

Test commit: `ab542ce129259b5dcd7ea063b8af66b24c010765`. W4 remains OPEN; Tasks 005/011/012 PARTIAL; acceptance NOT BASELINED.

## W4 owner verification — atomic template rebuild rollback (2026-12-16)

- [x] Owner ran both focused rebuild regressions together: **2 passed / 26 deselected in 77.35s**.
- [x] Preservation regression passed for the targeted legacy-root rebuild scenario.
- [x] Injected custom-trigger-restore failure regression passed, including rollback assertions for original schema/data, trigger, temporary-table cleanup, and FK pragma restoration.
- [ ] Complete isolated clean v14–v19 and historical-v9 v14–v20 migration rehearsals.
- [ ] Complete installed-environment/connection identity and remaining rollout evidence.

This closes the owner-run verification item for the two focused regressions only. W4 remains OPEN; Tasks 005/011/012 remain PARTIAL; acceptance NOT BASELINED.

## W4 historical-v9 end-to-end rehearsal — owner verification pending (2026-12-16)

- [x] Strengthen historical-v9 lineage test to pause at v18 and seed Forecast output tables plus a linked input-reference row before migration 19.
- [x] Add an unrelated sentinel table/row and assert it survives the complete v18→v20 continuation.
- [x] Assert Forecast output tables are removed, legacy source metadata columns remain, and the complete migration ledger/final schema markers are correct.
- [x] Refetch and exact-content verify the test file.
- [ ] Owner runs the strengthened historical-v9 lineage test and reports the result.
- [ ] Complete clean-lineage end-to-end rehearsal with equivalent data-backed assertions and remaining installed-environment evidence.

Test commit: `e98b600c20376a0f0bddfdfb2e1543929650cf82`. W4 remains OPEN; Tasks 005/011/012 PARTIAL; acceptance NOT BASELINED.

## W4 owner verification — lineage rehearsal tests (2026-12-16)

- [x] Owner ran selected historical-v9 and clean-lineage rehearsal/integrity tests: **3 passed / 17 deselected in 22.79s**.
- [x] Strengthened historical-v9 v18→v20 path passed with Forecast output tables and linked input reference present before removal.
- [x] Unrelated sentinel data and legacy source metadata preservation assertions passed.
- [ ] Complete remaining clean-lineage data-backed rebuild coverage and any untested migration boundary cases.
- [ ] Complete installed-environment/connection identity and remaining rollout evidence.

W4 remains OPEN; Tasks 005/011/012 PARTIAL; acceptance NOT BASELINED.


### W4 — Migration 19/20 nullable guard collision hardening (2026-12-16)
- [x] Inspect shared helper and both lineage mappings (clean v19; historical-v9 v20).
- [x] Confirm no rebuild; existing rows are preflighted and trigger DDL is transactional.
- [x] Fix reserved trigger-name collision fail-open: compare expected SQL and fail closed before adding missing guards.
- [x] Add collision regression test asserting no partial installation.
- [x] Owner-run nullable guard regression and idempotence tests (50 passed); selected historical-v9 continuation passed; selected clean-lineage rehearsal evidence is recorded separately above. Full clean v14–v19 rehearsal remains a separate W4 gate.
- Status: PARTIAL; W4 remains OPEN. No live database migration.


### W4 — nullable integrity guard owner verification (2026-12-16)
- [x] Owner: `test_schema_integrity_parity.py` — 50 passed, 0 failed (1256.58s).
- [x] Owner: filtered historical-v9/Stage1 lineage run — 1 passed, 19 deselected (61.58s); selected test was historical-v9 continuation.
- [ ] Do not infer full clean/historical lineage coverage from the filtered run; retain earlier selected clean-lineage evidence separately.
- Status: nullable guard implementation/regression owner-verified; W4 remains OPEN/PARTIAL because Tasks 005/011/012 and remaining evidence are outstanding.


## W4 — Task 005 read-only inventory inspector correction (2026-12-16)

- [x] Identify and correct clean-only migration-name checks that generated false positives for historical-v9 lineage.
- [x] Add full known clean v9–v19 and historical-v9 v9–v20 name maps with fail-unknown classification for absent/ambiguous/unrecognized v9 history.
- [x] Add regression tests for clean, historical-v9, and unknown/ambiguous lineage classification.
- [x] Refetch and exact-content verify the inspector and test files.
- [ ] Owner runs the focused inspector tests.
- [ ] Owner reruns the read-only inventory and supplies its output for the configured local database.
- [ ] Establish actual live application connection identity and inventory every deployment/environment target; static `DATABASE_URL` inspection alone is insufficient.

Source commit: `793247f468f508f10eceaf3d5e89451fc259d0de`; test commit: `2d654c9a000660a6f0cc837d5441dae10ec2e440`. No database access or migration was performed by the assistant. Task 005 remains PARTIAL; W4 OPEN; Tasks 011/012 PARTIAL; acceptance NOT BASELINED.


## W4 Task 005 — owner verification of lineage-aware inventory (2026-12-16)

Owner supplied `temp.md` with the focused test and read-only inventory output:

- `src/tests/test_inspect_database_migration_state.py`: **3 passed in 0.47s**.
- Working directory: `D:\\winprojects\\analyzer`; configured URL: `sqlite:///./tehran_stock.db`; resolved file and `PRAGMA database_list` both identify `D:\\winprojects\\analyzer\\tehran_stock.db`.
- SQLite 3.45.3; `query_only=1`; journal mode `delete`; file size 688,128 bytes; last modified 2026-12-01 15:38:02 UTC.
- Migration ledger is contiguous v1–v13 and correctly classified `HISTORICAL_V9`; no missing/duplicate/invalid versions, and `unexpected_version_names=[]`.
- `PRAGMA foreign_key_check` returned no violations; `PRAGMA integrity_check` returned `ok`.
- `raw_financial_facts` has 505 rows; both `source_sheet` and `source_column_header` are populated for all 505. `reports` and `report_versions` each have 2 rows; `ingestion_runs` has 2; `industries` has 7.
- `forecast_versions` and `forecast_input_refs` are absent from this inspected file. The 2 report rows both use `CODAL_XLSX_TEMP_TEST` as `report_type`.
- Canonical and share-history structures are present but their inspected tables are empty; Market/FX tables are present and empty. The output also confirms Jalali identity indexes and validation/identity triggers are installed.

**Evidence boundary:** this verifies one configured local file reached through a statically declared URL and the supplied working directory. It does not prove that a running application process uses this exact connection, discover environment-variable/launcher overrides, or inventory other deployment targets. Therefore Task 005 remains PARTIAL. The Forecast tables are absent in this one target, but this observation alone is not the owner's explicit per-target retention/deletion decision required by Task 011. Full disposable clean v14–v19 and historical-v9 v14–v20 rehearsals remain outstanding under Task 012. No migration or database write was performed.


## W4 — final lineage rerun and database-scope confirmation (2026-12-16)

- [x] Owner confirmed the application has one database only; the main application will not be used for development. Disposable test fixtures remain isolated and are not a second application database.
- [x] Owner reran the selected post-hardening migration-lineage tests: **3 passed, 17 deselected in 42.87s** (clean-install path without Forecast outputs; clean v17 sentinel preservation; historical-v9 continuation with legacy Forecast output/input rows before removal).
- [x] Sole inventoried application database has no `forecast_versions` or `forecast_input_refs` tables; no Forecast output rows exist in that inspected target. Historical-v9 disposable regression covers removal when those legacy tables and linked rows are present.
- [ ] Complete any remaining full-lineage rehearsal criteria under Task 012; the three selected tests do not by themselves establish every possible v14–v20 rehearsal criterion.

Task 005 target-count/scope question is resolved for the declared application scope; retain the limitation that static inventory does not independently prove a live process's connection identity. Task 011's sole target contains no Forecast output tables/rows; the legacy drop path is covered by the selected disposable historical-v9 test. Task 012 remains PARTIAL; W4 remains OPEN. No operational migration or write was performed.


## W4 Task 012 — clean-lineage data-backed Migration 17 test

- [x] Add an end-to-end disposable clean-lineage regression that pauses at v16, seeds a legacy company-scoped template and linked version, adds a custom index and INSERT trigger, and resumes the actual v17→v19 path.
- [x] Assert root identity/scope conversion, linked version preservation, custom index/trigger retention and trigger behavior, exact v1–v19 ledger, Forecast output table absence, and empty FK check.
- [x] Commit and refetch/verify the test source: `3b2967e5e52705c1513fc094a11fb207be3b9eaf`.
- [ ] Owner runs: `pytest -q --basetemp .pytest_w4_clean_lineage_rebuild src/tests/test_template_catalog_repository.py -k clean_lineage_runs_scope_rebuild_with_data_and_custom_schema_objects`.

Task 012 remains PARTIAL pending owner verification and any remaining formal exit criteria. No operational migration or write was performed.


## Task 012 — correction after clean-lineage regression failure (2026-12-16)

- [x] Reviewed owner failure: 1 failed, 28 deselected. Failure was a test assertion mismatch, not a reported migration exception.
- [x] Corrected original template row expectation from `after-v17` to `before-v17`; the audit trigger is exercised by inserting a separate second row and does not update the original.
- [x] Commit `c83e8a9c6ead062fc73f5f8c40f07c328a46b81c`; refetched and exact-content verified.
- [ ] Owner reruns the corrected test. Task 012 remains PARTIAL; W4 OPEN.


## Task 012 — corrected clean-lineage Migration 17 verification (2026-12-16)

- [x] Owner reran corrected regression: **1 passed, 28 deselected in 40.15s**.
- [x] Clean disposable v16→v19 path with pre-existing template root/version data, custom index/INSERT trigger preservation and behavior, idempotent repeat upgrade, exact ledger, Forecast table absence, and empty FK check.
- [x] Initial failed run was a test expectation defect; corrected passing run supersedes it.
- [ ] Reconcile all remaining formal Task 012 exit criteria before closure.

Task 012 remains PARTIAL; W4 OPEN. No operational database migration or write was performed.


## Task 012 — cross-lineage rehearsal reconciliation (2026-12-16)

- [x] Clean lineage: owner-run data-backed actual v16→v19 path including Migration 17 rebuild with pre-existing root/version rows and custom index/trigger; **1 passed, 28 deselected in 40.15s**.
- [x] Historical-v9 lineage: owner-run v8→v20 continuation with actual Forecast output/input rows present before controlled removal and source/unrelated sentinel preservation; selected test passed in the recorded owner run.
- [x] Post-hardening selected clean/historical lineage rerun: **3 passed, 17 deselected in 42.87s**.
- [x] Nullable guard parity/lineage evidence separately recorded: **50 passed** and selected historical continuation **1 passed**.
- [ ] Complete safe operational migration, backup, rollback and recovery acceptance plan; no operational migration is authorized.
- [ ] Obtain explicit owner approval for rollout boundary and reconcile original Task 012 ACs.

The isolated cross-lineage test-coverage gap is closed. Task 012 remains PARTIAL; W4 remains OPEN.


## W4 Task 012 — operational migration and recovery protocol design (2026-12-16)

- [x] Review `MigrationRunner.upgrade()` transaction boundary and record the apply/ledger split-transaction interruption risk.
- [x] Draft target freeze, writer quiescence, immutable SQLite backup, read-only backup verification, disposable candidate rehearsal, explicit owner approval, post-migration checks, and atomic whole-file rollback sequence.
- [x] Reconcile the 2026-12-01 historical-v9 v1–v13 recovery scripts as precedent only; they are pinned to old hashes/candidate and are not reusable v20 rollout tools.
- [ ] Implement/review a lineage-aware guarded v19/v20 rollout and restore invocation with explicit target path.
- [ ] Owner-run disposable backup/restore failure drill; verify hash, ledger, data snapshot, integrity and FK recovery.
- [ ] Owner approval of exact target, backup, rehearsal report, maintenance window and rollback operator before any operational migration.

Protocol design is recorded in WAVE_W4_REPORT.md and Master Packet. No backup, restore drill, or operational migration was executed. Task 012 remains PARTIAL; W4 OPEN; acceptance NOT BASELINED.


## Task 012 — reusable SQLite backup/restore utility (2026-12-16)

- [x] Add explicit-path SQLite Backup API utility with exclusive destination and read-only integrity/FK verification.
- [x] Add hash-pinned restore with verified pre-restore safety copy, same-volume staging/atomic replacement, failed-target preservation, and rollback attempt.
- [x] Add focused safety tests including wrong hash, non-empty sidecar, overwrite collision, and injected post-replacement verification failure.
- [x] Refetch and exact-content verify source/test files (script commit `d92e1948`; test commit `4f7adb8d`).
- [x] Owner ran `test_sqlite_migration_safety.py`: **6 passed in 5.87s**.
- [ ] Add lineage-aware disposable candidate migration/rehearsal and v19/v20 final-ledger verification.
- [ ] Run owner-controlled disposable restore drill and obtain explicit operational authorization before any app DB operation.

The utility does not migrate a database and does not infer the configured app target. Task 012 remains PARTIAL; W4 OPEN.


## Task 012 — lineage-aware candidate rehearsal tooling (2026-12-16)

- [x] Add explicit-path disposable candidate rehearsal for clean and historical-v9 lineages.
- [x] Validate full contiguous source ledger before creating a candidate; reject wrong/mixed lineage and existing candidate paths.
- [x] Run MigrationRunner only on a fresh SQLite-backup-API candidate; verify exact final ledger, integrity and FK checks.
- [x] Add focused clean-lineage/source-immutability and fail-closed tests.
- [x] Refetch and exact-content verify script, tests, and SQLite connection-close correction.
- [x] Owner ran safety utility tests (**6 passed**) and candidate rehearsal tests (**3 passed**).
- [ ] Owner verifies historical-v9 v13→v20 candidate rehearsal from a disposable copy.
- [ ] Complete operational recovery drill and obtain explicit authorization before any app DB operation.

No operational database was accessed or changed. Task 012 remains PARTIAL; W4 OPEN.


## Task 012 — owner verification of safety tooling (2026-12-16)

- [x] SQLite backup/restore safety module: **6 passed in 5.87s**.
- [x] Lineage-aware candidate rehearsal module: **3 passed in 113.46s**.
- [x] Combined owner-run result: **9 passed, 0 failed**.
- [ ] Owner verifies historical-v9 v13→v20 candidate rehearsal from a disposable source copy.
- [ ] Complete the disposable restore/recovery drill, including exact pre/post hash, ledger, data, integrity and FK acceptance.
- [ ] Obtain explicit operational authorization before any application DB operation.

No operational database was accessed or changed. Task 012 remains PARTIAL; W4 OPEN.


## Task 012 — restore rollback hardening (2026-12-16)

- [x] Refuse restore before target replacement when `.failed-restore` or `.rollback.tmp` evidence paths already exist.
- [x] Verify rollback target against the exact SHA-256 of the pre-restore safety copy.
- [x] Add collision and exact-hash rollback regression coverage; source/test commits recorded in W4 report and DB-WL-107.
- [x] Owner reran `test_sqlite_migration_safety.py` against the hardened implementation: **8 passed in 10.44s**.

Task 012 remains PARTIAL; W4 OPEN. No operational database operation was performed.


## Task 012 — hardened SQLite safety module verified (2026-12-16)

- [x] Owner reran the safety module after restore rollback hardening: **8 passed in 10.44s**.
- [x] New artifact-collision preflight and exact safety-copy hash rollback assertions are covered by the passing module.
- [ ] Owner verifies historical-v9 v13→v20 candidate rehearsal from a disposable source copy.
- [ ] Complete the separate end-to-end disposable restore/recovery drill, including exact pre/post hash, ledger, data, integrity and FK acceptance.
- [ ] Obtain explicit operational authorization before any application DB operation.

Task 012 remains PARTIAL; W4 OPEN. No operational database operation was performed.


## Task 012 — Historical-v9 v13→v20 candidate rehearsal coverage (2026-12-16)

- [x] Correct candidate validator to compare full historical ledger v1–v20, including v1–v8 prefix and exact historical v9 marker.
- [x] Add disposable v13→v20 candidate rehearsal regression with source immutability, final ledger, sentinel and metadata preservation assertions.
- [x] Refetch and exact-content verify script/test changes; commits recorded in DB-WL-109.
- [ ] Owner runs the focused historical-v9 candidate rehearsal regression.
- [ ] Complete the separate disposable restore/recovery drill, including exact pre/post hash, ledger, data, integrity and FK acceptance.
- [ ] Obtain explicit operational authorization before any application DB operation.

Task 012 remains PARTIAL; W4 OPEN. No operational application database was accessed or changed.

## Task 012 — Historical-v9 candidate rehearsal owner verification (2026-12-16)

- [x] Owner-run historical-v9 v13→v20 candidate rehearsal regression: **1 passed, 3 deselected in 41.41s**.
- [ ] Complete the separate disposable restore/recovery drill, including exact pre/post hash, ledger, data, integrity and FK acceptance.
- [ ] Obtain explicit operational authorization before any application DB operation.

Task 012 remains PARTIAL; W4 OPEN. No operational application database was migrated or restored.


## Task 012 — Disposable backup/restore recovery drill regression (2026-12-16)

- [x] Add end-to-end disposable backup→mutate→restore test with hash, source immutability, pre-restore safety-copy, ledger, data, integrity and FK assertions.
- [x] Refetch test source and verify corrected assertions are present.
- [x] Owner ran full `src/tests/test_sqlite_migration_safety.py`: **9 passed in 12.39s**; disposable backup/restore recovery-drill gate closed.
- [ ] Complete separate owner-controlled operational readiness and authorization gates before any application DB operation.

Task 012 remains PARTIAL; W4 OPEN. No operational application database was backed up, restored or migrated.

### Recovery-drill test correction after owner run (2026-12-16)

Owner ran the full SQLite safety module and reported **8 passed, 1 failed in 12.42s**. The sole failure was in the new disposable recovery-drill test: it compared the online-Backup-API safety-copy file hash with the original target file hash. That byte-for-byte equality is not a valid expectation because SQLite backup can produce a logically equivalent database file with different physical bytes. The restore implementation itself completed; the failing assertion was the test's hash assumption.

Corrected the test to compare the safety-copy hash with the safety_copy_sha256 returned by restore_database, then independently verify the safety-copy's pre-restore payload and migration ledger. Removed the now-obsolete original-target hash snapshot. Test commit: 036fd5f56f00e747831fdef30b52d8de69de55b2; cleanup commit: 102381897b71e9fea6a2db46bcb80baa0aaa3ee6. The updated test file was refetched and exact-content verified after both commits. Owner rerun is pending:

```powershell
.\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_w4_recovery_drill src\tests\test_sqlite_migration_safety.py
```

No operational application database was opened, backed up, restored, or migrated. Task 012 remains PARTIAL; W4 OPEN.


### Owner verification — disposable SQLite backup/restore recovery drill (2026-12-16)

Owner reran the full safety module after correcting the recovery-drill test's invalid file-hash assumption. Result: **9 passed in 12.39s**. This includes the disposable backup→restore drill, source immutability, hash-pinned restored target, safety-copy verification, migration-ledger and row-level data checks, SQLite integrity/FK checks, plus the prior backup/restore refusal and rollback regressions. The safety copy is validated against the SHA-256 returned by its own SQLite Backup API operation and its pre-restore payload/ledger are independently asserted; physical byte identity with the original target is not assumed.

This closes the owner-run disposable recovery-drill test gate. It does not constitute a recovery drill against the application database, live-writer quiescence proof, or operational migration authorization. No operational application database was opened, backed up, restored, or migrated. Task 012 remains PARTIAL; W4 OPEN pending remaining task acceptance criteria and explicit owner-only operational decisions.


## W4 / W6 consolidated reconciliation — 2026-12-16

- [x] W4 Task 012 disposable recovery-drill test owner result recorded: **9 passed in 12.39s**. This closes the assistant-buildable safety regression, not operational migration approval.
- [x] W4 remaining gates explicitly separated as owner-only: live connection/deployment identity evidence (Task 005), destructive Forecast disposition approval (Task 011), and specific operational migration authorization/rollback operator (Task 012).
- [x] W6 current-source audit completed for shared BANK catalog resolution, lifecycle approval scope, deterministic matching, adapter period groups, canonical Writer enforcement and existing fixture tests.
- [x] W6 delivery checklist reconciled: independently executable source review is complete; no code change or extra test was justified without approved source workbook/semantic mapping.
- [ ] W6 complete Wave Contract and close remaining ACs only after owner supplies authenticated shared-template revision/geometry, semantic Metric/Dimension approvals and independent later-period workbook evidence.

W4 delivery work is complete but Wave acceptance remains OPEN / NOT BASELINED pending owner-only operational gates. W6 remains 10/15 ACs met (66.7%); Task 016 remains 4/7 and Task 033 6/8. No formal Task status or acceptance percentage was changed.

## W4 final reconciliation — 2026-12-17

- [x] Owner synchronized current-master regression run: **104 passed in 14.17s, 0 failed** across the five migration/schema/template modules.
- [x] Prior owner evidence reconciled: disposable recovery drill (9 passed), clean and historical-v9 candidate rehearsal, BANK rebuild preservation and rollback, and read-only sole-database inventory.
- [x] Owner scope confirmed: one application database; no separate application development database; Forecast output tables absent from the sole inventoried target.
- [x] No assistant-executable W4 work remains. Future operational migration is a separately authorized operation, not a pending Wave delivery item.
- [x] **W4 CLOSED / RECONCILED.** Tasks 005/011/012 retain PARTIAL status under their broader original Outcomes. Live connection identity caveat and future operational approval gates remain explicit.
- [x] Wave percentage reconciled as NOT BASELINED because no complete authoritative numbered AC denominator has been established.

No operational application database was opened, backed up, restored or migrated.

## W2 final reconciliation — 2026-12-17

- [x] Three owner-run partitions reconciled: **324 passed, 0 failed across 19 unique modules**.
- [x] Reused the current owner read-only inventory for Task 001 configured installed-schema evidence; one application DB and no separate application development DB confirmed.
- [x] No duplicate test run or repeated database inventory requested.
- [x] Task 001 residual source crosswalk/caller/metadata gaps retained as PARTIAL.
- [x] Task 003 sanitized catalog/ticker/legacy-field evidence retained as PARTIAL.
- [x] Task 027 real representative workbook/revision and owner-run ingestion acceptance retained as PARTIAL.
- [x] **W2 CLOSED / RECONCILED.** Discovery 6/6, Delivery 5/5, Reconcile 6/6; Tasks 001/003/027 remain PARTIAL.
- [x] Wave percentage reconciled as NOT BASELINED because authoritative numbered AC denominators are incomplete.

No schema, migration or data mutation was authorized or performed.

## W3 final reconciliation — 2026-12-17

- [x] Owner-run three-part test evidence reconciled: **582 passed, 0 failed across 18 distinct modules**.
- [x] Current-source crosswalk and documentation delivery for Tasks 002/004/008/010 complete.
- [x] Final reconcile criterion resolved as NOT BASELINED; no percentage inferred without formal Task AC denominators.
- [x] Owner-only residuals carried forward: fiscal-calendar policy and approved multi-period workbook; sanitized Report/ReportVersion identity evidence; ShareHistory boundary; CorporateAction writer/caller or explicit no-path confirmation; formal AC baseline authority.
- [x] **W3 CLOSED / RECONCILED** as a source-audit/delivery workstream. Tasks 002/004/008/010 remain PARTIAL.
- [ ] No implementation begins until owner decisions/evidence and formal baseline authority are supplied.

No operational database, migration, SQL or data mutation occurred.

## W5 final reconciliation — 2026-12-17

- [x] Owner-approved shared BANK periodic template scope and million-Rial monetary unit recorded; non-monetary units remain distinct.
- [x] Monthly activity and periodic financial statement standards kept separate.
- [x] All 11 W5 regression modules mapped to successful owner-run W2/W3 partitions; no duplicate rerun required.
- [x] 18/7 monthly Metric/Dimension candidates and 459-cell periodic candidate reconciled without fabricating canonical IDs or bypassing approval.
- [x] D211 correction and nine temporal resolutions explicitly remain report-only; machine-readable candidate JSON unchanged.
- [x] Independent 3/9/12-month samples, Restatement Bridge, supplementary/multi-level scope, Comprehensive Income defect and Postbank identity remain owner evidence gates.
- [x] **W5 CLOSED / RECONCILED.** Tasks 007/022/023 remain PARTIAL; Wave acceptance NOT BASELINED.

No candidate JSON, workbook, code, schema, migration or database was modified.

## W1 final cross-wave reconciliation — 2026-12-17

- [x] Reconfirmed W1 CLOSED / RECONCILED with owner result **179 passed in 3092.75s**.
- [x] Reconciled later W2/W3/W4 overlapping regression evidence without reopening W1 or requesting duplicate tests.
- [x] Reconciled Task 013 AC1–AC6 and Task 017's complete narrative scope to the final owner-verified result; both Tasks are DONE per Master Packet §9.257.
- [x] W1 checklists: Discovery 7/7, Delivery 6/6, Reconcile 6/6; W1 CLOSED. Acceptance remains NOT BASELINED because Task 017 has no numbered AC denominator.

No formal Task status or AC changed; no operational DB or migration was accessed.

## W1 / Task 017 remediation — historical steps superseded by final closure (2026-12-17)

- [x] Corrected the stale nullable-UNIQUE test: it now applies Migration 12 and verifies the partial unique indexes reject duplicate nullable-source rows.
- [x] Added direct-SQL canonical Jalali period INSERT/UPDATE coverage for leap-year and non-leap Esfand 30.
- [x] The final consolidated owner run after F-01 implementation passed 198 tests / 0 failures; the separate rollback-interruption regression passed 1 test.
- [x] Task 013 AC1/F-01 owner decision and forward-only FK parity disposition completed; exact lineage endpoints are clean v20 / historical-v9 v21.
- [x] Task 017 narrative scope and final acceptance matrix reconciled; both member Tasks DONE and W1 CLOSED under Master Packet §9.257. The pending items below are historical and superseded.


## Task 017 — consolidated coverage expansion (2026-12-17)

- [x] Corrected the migration-4 fixture to seed the exact supported migration identities; owner confirmed the preceding revision at 19 passed / 0 failed.
- [x] Expanded CanonicalFinancialPeriod Jalali direct-SQL INSERT/UPDATE coverage to execute through full clean v1–v19 and historical-v9 v1–v20 migration paths.
- [x] Added leap-year, non-leap Esfand 30, invalid month/day, INSERT and UPDATE boundaries.
- [x] Added cross-connection duplicate-source checks for both partial unique indexes installed by Migration 12.
- [x] Asserted exact contiguous migration ledger for both supported histories.
- [x] Final consolidated owner run on the post-F-01 revision: 198 passed / 0 failed in 1037.62s; separate rollback-interruption test: 1 passed.
- [x] Reconcile the final result against Task 013 AC1–AC6 and Task 017's narrative scope. Task 017 remains without a numbered AC denominator; no percentage is inferred.

Task 017 and Task 013 are DONE and W1 is CLOSED under Master Packet §9.257. No operational DB access, migration or write was performed.

## W2–W5 current-status correction — 2026-12-17

The historical final-reconciliation checklist entries above that mark W2, W3, W4 or W5 as CLOSED are superseded by the dated Status correction at the end of each corresponding Wave report and by Master Packet §9.258.

- [x] Preserve the historical owner-test results and completed Discovery/Delivery/Reconcile evidence; do not rerun overlapping modules merely to restate those results.
- [x] Correct the current Wave disposition: **W2, W3, W4 and W5 are OPEN** until every member Task reaches its authoritative Outcome/Acceptance Criteria or receives a formally approved scope disposition.
- [x] Keep all member Task statuses unchanged at PARTIAL; this correction does not promote or close any Task.
- [x] Keep Wave acceptance NOT BASELINED wherever the authoritative numbered Task AC denominator is incomplete.
- [x] Retain owner-only decision/evidence gates and all operational database safety restrictions.

This entry supersedes the older CLOSED / RECONCILED checklist statements for W2–W5; it does not delete or rewrite the historical records.

- [x] Owner-run corrected W2 modules reconciled: `test_migration_2_foreign_key_retrofit.py` **7 passed in 22.40s**, `test_canonical_writer.py` **37 passed in 189.77s**, and `test_task001_compiled_metadata_parity.py` **4 passed in 29.79s** (owner-reported 2026-12-18; tested revision/SHA not supplied).
- [ ] Remaining Task 001 acceptance evidence and owner decisions; do not rerun these corrected modules solely to restate their passing results.


## Task 001 — Company / Industry crosswalk segment (2026-12-17)

- [x] Reconcile Company and Industry ORM columns, nullability, primary keys, foreign keys and delete actions against baseline migration source.
- [x] Reconcile Company ticker and partial codal-symbol unique indexes against clean v9 / historical-v9 v10 migration source; current ORM metadata is aligned.
- [x] Reconcile persistent Industry seed history and mutation/monotonic guards against clean v21 / historical-v9 v22.
- [x] Separate SQL-enforced constraints from application-level seven-code seed policy; no SQL catalog CHECK or FK is claimed.
- [ ] Complete equivalent crosswalk for remaining ORM entities and compiled metadata-vs-physical DDL comparison.
- [ ] Obtain installed-schema evidence for all relevant targets and owner-run verification.
- [ ] Task 001 remains PARTIAL; no AC denominator or Task closure is inferred.

No tests, migrations, PRAGMA or operational database operations were performed.


## Task 001 — FinancialPeriod / Report / ReportVersion crosswalk segment (2026-12-17)

- [x] Reconcile FinancialPeriod columns, FK, date/type CHECKs and compound uniqueness against clean baseline metadata.
- [x] Reconcile Report company/period/self FKs, nullable unique CODAL tracking identity and client-side defaults.
- [x] Reconcile ReportVersion composite version uniqueness, supersedes self-FK and partial current-version index.
- [x] Map clean Migration 1 baseline and Migration 4 duplicate-current preflight/index installation.
- [x] Record historical-v9 baseline dependency and missing continuation-level Migration 4 evidence gate.
- [ ] Verify installed historical-v9 indexes/FKs and complete remaining ORM entity crosswalk / compiled metadata comparison.
- [ ] Obtain owner-run verification; Task 001 remains PARTIAL.

No tests, migrations, PRAGMA or operational database operations were performed.


### Task 001 — current-source crosswalk progress (2026-12-17)

Third entity segment completed in source documentation: RawFinancialFact, FinancialMetric, MappingRule, MappingDecision, NormalizedFinancialFact, NormalizedFinancialFactInput, DerivedFinancialFact and DerivedFinancialFactInput. See `database/reports/DB_AUD_001_ORM_MIGRATION_PARITY_MATRIX_V1.md` and Master Packet §9.270. Clean Migration 1–3 creation and clean v20 / historical-v9 v21 F-01 FK retrofit are mapped. Remaining: other model families, repository-wide caller inventory, compiled-metadata comparison, historical-v9 foundational-schema evidence and owner installed-schema evidence. Open candidates (derived-input nullable UNIQUE behavior; fractional-capable Numeric columns versus BANK integer policy; normalization_rule_id without FK target) are recorded for approved disposition. Task 001 remains PARTIAL.


### Task 001 — canonical and template source crosswalk progress (2026-12-17)

Fourth segment completed in static source documentation: canonical approvals, identity bindings, reports/versions, fiscal calendars, ingestion audits, periods, dimensions, facts/provenance, and all Template Catalog entities. See `DB_AUD_001_ORM_MIGRATION_PARITY_MATRIX_V1.md` and Master Packet §9.271. Clean canonical/catalog creation is v9/v13; historical-v9 is v10/v14; later guards/scope operations map through clean v19 / historical-v9 v20. Remaining: other model families, full caller inventory, compiled metadata comparison and owner installed-schema evidence. Task 001 remains PARTIAL.

- [x] Complete current-source entity crosswalk segments for Company/Industry, FinancialPeriod/Report/ReportVersion, financial/mapping/provenance, Canonical/Template Catalog, and Market/FX/Share/Forecast in DB_AUD_001_ORM_MIGRATION_PARITY_MATRIX_V1.md.
- [x] Consolidate historical ORM/DDL discrepancy dispositions against W1 owner-verified F-01/F-02/F-03 corrections; do not carry resolved findings as open defects.
- [x] Add reproducible disposable compiled Base.metadata ↔ migration structural-parity and clean/historical-v9 constraint-inventory tests; owner-reported `test_task001_compiled_metadata_parity.py`: **4 passed in 29.79s** (2026-12-18).
- [x] Complete and owner-verify the focused normalized physical-constraint inventory ↔ compiled ORM declaration comparator on disposable clean-v22 and historical-v9-v23 fixtures: **5 passed**, both `differences` arrays empty. Trigger/view policies remain a separate inventory. Overall G-07 remains PARTIAL for policy and acceptance dispositions.
- [ ] Finish Market/FX/Share/Forecast repository-wide reader/writer/import/downstream caller inventory; separate static findings from dynamic/external deployment callers.
- [ ] Owner evidence still required: live process DB identity/additional deployment scope; explicit G-05 decision resolving §9.50 canonical-only versus §9.278/current-code legacy fallback and legacy retention; G-06 front-end Feed Profile linkage plus changed-payload/revision and time semantics. External publisher/URL proof and a separate FREE_MARKET schema/parser are NOT prerequisites under §9.31; FREE_MARKET sample bytes may still be supplied as an owner-run test fixture.
- [ ] Map final evidence to the authoritative Task 001 Outcome/AC source and reconcile all closure criteria. Task 001 remains PARTIAL.

- [x] Map static in-repository MarketDaily, FXRate, legacy/canonical ShareHistory and Forecast read/write callers; see DB_AUD_004_MARKET_FX_SHARE_FORECAST_CALLER_INVENTORY_2026-12-17.md.
- [ ] Obtain owner confirmation for external hosts, dynamic imports, scheduled jobs and deployed downstream consumers not visible in repository source.
- [x] Implement the owner-authorized Stage 5 default reader selection: use canonical manual observations visible at the forecast cutoff; retain the legacy ShareCountHistory/CorporateAction path only when no canonical observation is visible; fail closed on incomplete canonical coverage. Focused owner run: 24 passed in 3.03s (2026-12-18).
- [x] Owner selected Task 010 option A: manual audited share action outside the feed/IngestionRun lifecycle; require operator identifier, reason and service-generated UTC time; caller/UI owns transaction.
- [x] Add `recorded_by` and `change_reason`, database insert guard (clean migration 22 / historical-v9 migration 23), UI inputs/display, service validation and focused regression tests. Operator identifier is manually supplied, not authenticated; no active CorporateAction writer was found.
- [x] Owner-run focused verification of migration lineage, service validation and UI tests: **32 passed in 4.17s** across `test_canonical_share_history.py`, `test_share_history_ui.py`, and `test_task001_compiled_metadata_parity.py` (owner-reported 2026-12-18; tested revision/SHA not supplied).
- [ ] Remaining cross-feed lifecycle/retry acceptance and owner-only evidence; Task 010 remains PARTIAL. Operator identifier is manually supplied, not authenticated.

- [x] Add and owner-verify disposable clean-v22 versus historical-v9-v23 SQLite constraint inventory comparison covering defaults, CHECK/UNIQUE, indexes, PK/FK, triggers and views; focused comparator result is 5 passed in 2.35s, with both ORM_DDL_AUDIT difference arrays empty.
- [x] Compare normalized physical constraint inventory directly against compiled ORM declarations; focused owner verification passed with no unresolved ORM/physical deltas in either disposable lineage. Retain G-07 PARTIAL for migration-policy disposition and remaining owner acceptance evidence.

## 2026-12-18 — W2 owner test remediation

- [x] Review owner-provided temp.md failures.
- [x] Correct Migration-2 test expectation: baseline seed-history table exists before Migration 21; guard triggers are the Migration-21 delta.
- [x] Correct Migration-9 duplicate fixture to use distinct globally unique tickers with duplicate CODAL symbols.
- [x] Correct Task001 clean/historical-v9 parity to explicitly allow only the two documented historical-v9 raw_financial_facts source metadata columns.
- [x] Owner rerun reconciled for all three corrected modules: Migration-2 retrofit **7 passed in 22.40s**; canonical writer **37 passed in 189.77s**; Task001 compiled metadata parity **4 passed in 29.79s**.
- [x] No duplicate rerun requested; results are owner-reported and tested local revision/SHA was not supplied.
- Status unchanged: Task001 PARTIAL; W2 OPEN. No operational database operation performed.


## 2026-12-18 — Task 010 manual share audit verification

- [x] Owner-reported focused verification: **32 passed in 4.17s** across canonical share history, share-history UI, and Task 001 compiled metadata parity modules.
- [x] Clear the focused migration/service/UI test gate for the clean-v22 / historical-v9-v23 manual audit implementation.
- [ ] Retain Task 010 PARTIAL for remaining cross-feed lifecycle/retry acceptance and owner-only evidence; manually entered operator identifiers are not authenticated.
- [x] No operational database migration, backup/restore, or data mutation is implied or recorded.

The tested local Git revision/SHA was not supplied; no revision attribution is inferred.


## 2026-12-18 — W2 corrected-module owner verification reconciliation

- [x] Reconcile owner-reported corrected Migration-2 retrofit result: **7 passed in 22.40s**.
- [x] Reconcile owner-reported corrected canonical-writer result: **37 passed in 189.77s**.
- [x] Reconcile owner-reported corrected Task001 compiled metadata parity result: **4 passed in 29.79s**.
- [x] Supersede the prior pending-rerun checklist item; no duplicate run is requested for these same corrected modules.
- [ ] Keep Task 001 PARTIAL / W2 OPEN for remaining ORM/DDL difference dispositions, external/deployed caller evidence, share policy and feed profile/revision evidence, and authoritative Task outcome reconciliation.

The tested local Git revision/SHA was not supplied. These are owner-reported disposable-test results only; no operational database was accessed or changed.


## 2026-12-18 — G-07 source audit refinement

- [x] Review current compiled-metadata parity test boundary: structural table/column/PK/FK checks plus clean-v22 vs historical-v9-v23 physical inventory equality; no direct normalized ORM-to-physical comparison is currently implemented.
- [x] Record source-evidenced G-07 difference classes in DB_AUD_001_ORM_MIGRATION_PARITY_MATRIX_V1.md: Market/FX CHECK-vs-trigger enforcement; migration-owned share-audit and Industry seed-history triggers; client-side defaults versus physical server defaults. CanonicalApproval server defaults are aligned in current ORM source (P-A03 corrected).
- [ ] Implement and owner-verify normalized all-table ORM declaration ↔ physical DDL inventory for both disposable migration lineages, with a reviewed disposition for every delta.
- [ ] Keep G-07 PARTIAL; do not treat clean-vs-historical lineage equality or the existing 4-pass owner run as ORM-vs-DDL equivalence.
- [ ] Separately resolve/accept P-A01 migration-2 FK omission and P-A06 nullable CHECK/preflight candidate; this source audit does not close either.
- No tests, migrations, PRAGMAs or operational database actions were performed for this source audit.


### G-07 source reconciliation — 2026-12-18

- Corrected the current ORM parity matrix: the prior P-A03 CanonicalApproval server-default mismatch is resolved in current `src/models/canonical.py` because both `scope_json` and `is_active` now declare `server_default` matching migration DDL. Do not retain P-A03 as an open current-source discrepancy.
- Reconfirmed current migration endpoints: clean lineage v22; historical-v9 continuation v23. Older v19/v20 references in historical report sections are superseded for current execution.
- G-07 remains PARTIAL: existing tests compare structural shape and cross-lineage physical inventories, but do not yet provide a complete normalized comparison of ORM CHECK/UNIQUE/INDEX/server-default declarations against physical DDL plus a separately classified trigger-policy inventory.
- Known distinctions remain separately tracked: Market/FX Jalali CHECK-vs-trigger enforcement; canonical share audit trigger with nullable legacy-compatible columns; IndustryCatalogSeedHistory mutation guards; P-A01 legacy FK retrofit/pre-v2 fixture; P-A06 nullable CHECK/preflight behavior.
- No test, migration, PRAGMA, or operational database was executed or inspected during this source-only reconciliation. Owner-run verification is still required for any new comparator implementation.


### G-07 comparator source increment — 2026-12-18

- Added a normalized ORM-vs-physical SQLite inventory helper to `src/tests/test_task001_compiled_metadata_parity.py`: CHECKs, UNIQUE constraints, indexes/partial predicates, and server defaults are compared independently.
- Trigger/view SQL remains a separate physical policy inventory; it is not treated as an equivalent CHECK constraint.
- Deltas remain explicitly `UNCLASSIFIED` until evidence-based disposition; no broad allowlist was introduced. The test prints categorized JSON audit lines for both lineages; use `pytest -s` to capture them.
- Added a disposable comparator test for both clean-v22 and historical-v9-v23 fixtures. It has not been run in this increment; owner review of emitted differences remains pending.
- G-07 remains PARTIAL until the owner runs the focused parity suite, reviews every emitted delta, and approves or corrects the individual dispositions.


### G-07 comparator reconciliation — 2026-12-18

- [x] Reconcile SQLite unnamed table-level UNIQUE constraints via `PRAGMA index_list/index_info` so they compare by column signature with ORM-declared unnamed UniqueConstraints.
- [x] Declare the two Migration 12 `DerivedFinancialFactInput` partial unique indexes in ORM metadata with matching SQLite predicates.
- [x] Normalize SQLite boolean predicate spellings `IS TRUE/IS FALSE` against `IS 1/IS 0` without dropping index identity, uniqueness, columns, or predicate from comparison.
- [x] Make the comparator fail if any unexplained ORM/physical contract deltas remain after those explicit equivalence rules.
- [x] Owner-run focused verification on clean-v22 and historical-v9-v23 disposable fixtures: `pytest -s src/tests/test_task001_compiled_metadata_parity.py -q` — **5 passed in 2.35s**; both `ORM_DDL_AUDIT[clean]` and `ORM_DDL_AUDIT[historical_v9]` report `differences: []`. The tested local revision/SHA was not supplied.


### G-07 comparator predicate qualification correction — 2026-12-18

- [x] Reconcile the latest owner-provided `temp.md` output: one repeated failure remains in `report_versions.uq_report_current_version`; four other tests passed (focused result: **1 failed, 4 passed**).
- [x] Add table-specific normalization for SQLite partial-index predicates only; strip the exact current table qualifier without changing the predicate expression or other index signature fields.
- [x] Keep general CHECK/default SQL normalization unchanged; do not introduce a broad qualifier-removal rule or allowlist.
- [x] Reconcile the post-correction owner rerun: **5 passed in 2.35s**, with zero comparator differences on both clean-v22 and historical-v9-v23 fixtures; the `report_versions.uq_report_current_version` predicate mismatch is resolved.
- [x] Close the focused normalized ORM↔physical comparator verification gate based on owner-reported disposable-fixture evidence.
- [ ] Keep overall G-07 and Task 001 PARTIAL pending remaining policy dispositions, owner-only evidence, and authoritative Task acceptance reconciliation.

No tests, migrations, PRAGMAs or operational database actions were performed by this source update.


## 2026-12-18 — G-07 comparator owner verification reconciliation

- [x] Reconcile `temp.md`: `pytest -s src/tests/test_task001_compiled_metadata_parity.py -q` — **5 passed in 2.35s**.
- [x] Confirm `ORM_DDL_AUDIT[clean]` and `ORM_DDL_AUDIT[historical_v9]` each report an empty `differences` array.
- [x] Supersede the prior pending-rerun item and clear the focused normalized ORM-to-physical comparator verification gate.
- [ ] Keep overall G-07 / Task 001 PARTIAL for remaining migration-policy/acceptance dispositions, external/deployed caller confirmation, legacy share-data disposition, actual Market/FX feed profile/revision evidence, and authoritative Task Outcome/AC reconciliation.
- [x] Record that the tested local Git revision/SHA was not supplied; no revision attribution is inferred.

Owner-reported disposable-fixture test evidence only. No operational database, migration, PRAGMA, or data mutation was performed.


## 2026-12-18 — G-06 owner decisions: Market CSV and historical imports

- [x] Owner confirmed one `market_identity` per company for V1; profile identity fields accepted.
- [x] Owner designated repository file `saman_price_history.csv` as the standard real-world price-history CSV.
- [x] Persist all CSV columns except `Final` and `Market`: `J-Date, Open, High, Low, Close, Volume, Value, No, Ticker, Name`. Reconcile parser, ORM and writer; prior non-persistence assumption for optional OHLC fields is superseded.
- [x] Permit historical reports and missing-date backfills regardless of whether their dates precede the latest stored date; no latest-date watermark.
- [x] Reject any already-existing economic key/date as duplicate-key error regardless of payload equality; never persist a Duplicate row/history entry.
- [x] Route changed payload for an existing key only through approved correction workflow (prior-record reference, reason, authorized actor, server UTC recorded time).
- [ ] Implement and test out-of-order historical imports, gap filling, duplicate-key rejection and correction flow. No code/schema/tests changed or executed by this decision record.


## 2026-12-18 — G-06 implementation increment: Feed Profile and Market/FX V1

- [x] Add FeedProfile / FeedProfileVersion ORM catalog and typed Market/FX subtype models.
- [x] Enforce one logical Market profile per company, immutable profile identity, one approved version, explicit same-profile supersession, and immutable approved config.
- [x] Add deterministic config canonicalization/fingerprint and exact-scope CanonicalApproval lifecycle/resolver. Resolution requires explicit version number; no implicit latest selection.
- [x] Add server-generated UTC approval/retirement timestamps and actor injection contract. Authenticated host-principal integration remains OPEN; repository does not authenticate actor strings.
- [x] Add nullable IngestionRun profile-version FK and SQLite guards for approved, non-revoked profile/domain binding. Legacy rows remain NULL; no backfill or profile seeding.
- [x] Add profile-bound Market CSV and FX XLSX V1 entrypoints. Market profile company_id is authoritative and ticker mismatch rejects without redirect. FX V1 permits only FREE_MARKET/EXCHANGE_CENTER USD/IRR SELL with TOMAN×10 / RIAL×1; generic six-type FX contract preserved.
- [x] Reconcile Market CSV persistence: raw J-Date and Jalali components, Open/High/Low/Close, Volume, Value, No, Ticker, Name; Final and Market excluded. Add MarketDaily source_jalali_date/source_ticker/source_name.
- [x] Normal Market ingestion rejects every existing economic key regardless of payload equality and still accepts historical missing-key dates without a latest-date watermark.
- [x] Add tests for pure contract, repository/approval/supersession, Market/FX profile admission, historical backfill, duplicate rejection and migration guards.
- [x] Register clean migrations v23-v24 and historical-v9 continuation v24-v25; update metadata-parity endpoints to clean v24 / historical-v9 v25.
- [ ] Run disposable migration rehearsals on both clean and historical-v9 lineages; record FK/integrity checks, ledger continuity and trigger inventory.
- [ ] Owner-run focused Feed Profile, Market/FX and Task001 parity tests, then full pytest suite; record tested source SHA and outputs. No tests have been run in this increment.
- [ ] Integrate authenticated approver principal and UI/entrypoint registration.
- [ ] Implement approved changed-payload correction workflow for existing Market keys (prior-row reference, reason, authorized actor, server UTC time).
- [ ] Supply actual approved profile definitions and activation evidence; no profile seeds or historical run backfill are authorized.

G-06 and Tasks 009/025 remain PARTIAL. Source implementation is not migration execution, test pass, authenticated approval, or production activation evidence.

 
## 2026-12-18 — G-06 audited Market correction workflow source increment

- [x] Add append-only `MarketDailyCorrection` referencing the exact prior MarketDaily row.
- [x] Capture exact prior/corrected payload snapshots, mandatory reason, injected authorized actor and server-generated UTC recorded time.
- [x] Add explicit `correct_market_daily` transaction service; normal ingestion remains duplicate-key rejecting.
- [x] Add SQLite guards for exact audited payload updates, immutable economic identity and append-only correction history.
- [x] Register clean migration v25 and historical-v9 continuation v26; exclude correction table from baseline bootstrap.
- [x] Add focused correction tests and advance Task001 parity endpoints.
- [ ] Integrate host authentication and authorization for the actor principal; current actor is caller-injected, not authenticated.
- [ ] Run owner-side focused correction/profile tests, both disposable migration rehearsals, parity comparison and full pytest; record exact tested SHA/results. No tests or migrations have been executed for this increment.
- [ ] Review complete diff and resolve any owner-run failures before considering G-06 closure.

G-06 and Tasks 009/025 remain PARTIAL. Source implementation does not constitute migration execution, test pass, authenticated approval or production activation.


## 2026-12-18 — G-06 correction authorization boundary

- [x] Remove free-form `authorized_actor` argument from Market correction service.
- [x] Require `MarketCorrectionAuthorizer` protocol and derive actor identity from its authorization call.
- [x] Fail closed on denied authorization and blank actor identity.
- [x] Add tests for authorization denial, missing actor identity and caller-forged actor argument.
- [ ] Implement a concrete authorizer backed by the host's authenticated principal and permission policy.
- [ ] Run focused tests, migration rehearsals, parity comparison and full pytest; record tested source SHA.
- [ ] Do not enable correction workflow in production before concrete host authorization exists.

Current repository shell has no authentication/session/role subsystem. The protocol is an integration boundary only, not production authentication evidence. G-06 remains PARTIAL.


## 2026-12-18 — In-app authentication foundation for G-06

- [x] Add local application-user model with PBKDF2-HMAC-SHA256 salted password hashes.
- [x] Add database-backed random 8-hour login sessions; persist only token SHA-256 digests.
- [x] Add five-failure / 15-minute account lockout.
- [x] Add one-time first-ADMIN bootstrap command with hidden password prompt and migration upgrade.
- [x] Add modal desktop login before exposing the application shell.
- [x] Add ADMIN-only user provisioning UI with ADMIN / MARKET_APPROVER / VIEWER roles.
- [x] Revalidate live session, active account and current role for user provisioning and Market correction authorization.
- [x] Add logout revocation and database guards for immutable session identity/expiry and one-way revocation.
- [x] Register clean migration v26 and historical-v9 continuation v27; exclude auth tables from metadata bootstrap.
- [x] Add authentication and UI tests; advance migration parity expectations.
- [ ] Owner runs authentication/UI/correction focused tests, both migration rehearsals, parity comparison and full pytest; record tested SHA/results.
- [ ] Owner performs first-admin bootstrap only after verifying SQLite file permissions and backup/recovery procedure.
- [ ] Add password reset/recovery and account disable/role-change workflows with audit trail before broader operational rollout.
- [ ] Add the Market correction UI; the correction service is authorized but not yet exposed as an application screen.

G-06 remains PARTIAL. The code is not yet validated by an executed test run or migration rehearsal.


## 2026-12-18 — Feed Profile service authorization integration

- [x] Require a live ADMIN principal for Feed Profile creation and draft-version creation (`feed_profile.manage`).
- [x] Require a live ADMIN or MARKET_APPROVER principal for approval and retirement (`feed_profile.approve`).
- [x] Derive Feed Profile audit actor IDs from the current database user; do not accept caller-asserted actor strings for lifecycle operations.
- [x] Revalidate session digest, expiry, revocation, account active state and current role at each privileged repository operation.
- [x] Add/adjust repository tests for missing principal, VIEWER denial and MARKET_APPROVER least-privilege behavior.
- [ ] Owner runs `pytest -q src/tests/test_authentication.py src/tests/test_feed_profile_repository.py src/tests/test_application_shell.py` and reports output plus tested source SHA.
- [ ] Owner runs clean/historical migration rehearsals, parity comparison and full pytest after focused tests pass.

No Feed Profile administration UI was added. These source and test changes have not been executed by the assistant. G-06 remains PARTIAL.


## 2026-12-18 — Task 001 migration endpoint refresh

- [x] Re-read the current migration registry after the Feed Profile, Market CSV, Market correction and application-authentication increments.
- [x] Update Task 001's current source endpoint record to clean v26 / historical-v9 v27.
- [x] Confirm the parity test source now targets clean-v26 / historical-v9-v27 disposable fixtures.
- [ ] Obtain the focused owner-run normalized comparator result for these current endpoints. The prior 5-pass / empty-delta output is retained as historical v22/v23 evidence and is not promoted to v26/v27 verification.
- Task 001 remains PARTIAL; W2 remains OPEN. Static source inspection only; no tests, migrations, PRAGMAs or operational database actions were performed.


## 2026-12-18 — Task 001 current v26/v27 comparator owner verification

- [x] Reconcile owner-run `python -m pytest -s src/tests/test_task001_compiled_metadata_parity.py -q`: **5 passed in 2.72s**.
- [x] Confirm clean-v26 and historical-v9-v27 `ORM_DDL_AUDIT` summaries both report empty `differences` arrays.
- [x] Confirm each lineage emits 121 triggers and zero views, and both normalized trigger/view inventories are exactly equal.
- [x] Close the focused current-endpoint comparator execution gate; prior v22/v23 evidence is superseded for current endpoint verification.
- [ ] Keep G-07 / Task 001 PARTIAL for remaining migration-policy dispositions, P-A01/P-A06, owner-only data/feed/caller/live-connection evidence, and authoritative Outcome/AC reconciliation.
- Tested local Git SHA was not supplied; no revision attribution is inferred. Owner-run disposable-fixture test only; no operational DB access, migration or data mutation.


## 2026-12-18 — P-A01 / P-A06 source coverage reconciliation

- [x] Confirm P-A01 forward retrofit exists as clean v20 / historical-v9 v21; current dedicated tests cover all three FK definitions/actions, orphan preflight, object/data/sequence preservation, clean/historical migration ledger placement and interruption rollback on disposable fixtures.
- [x] Confirm P-A06 nullable-integrity guards exist as clean v19 / historical-v9 v20; dedicated tests cover six exact NULL cases with direct-SQL INSERT/UPDATE, trigger-specific error attribution, valid controls, metadata-created/clean-v26/historical-v9-v27 fixtures, and preflight no-partial-install behavior.
- [ ] Obtain owner-run current-checkout results for pytest -q src/tests/test_migration_2_foreign_key_retrofit.py and pytest -q src/tests/test_schema_integrity_parity.py, with tested source SHA. The latest temp.md comparator result (5 passed) does not cover these modules.
- Implementation/source coverage is reconciled; do not mark P-A01/P-A06 runtime acceptance closed until the dedicated owner-run evidence and remaining Task001 acceptance dispositions are complete. Task001 PARTIAL; W2 OPEN.


## 2026-12-18 — P-A01 / P-A06 owner regression evidence

- [x] Owner-run dedicated regression modules on checkout `fdf9026fd677c93eed66ef213e7b148a013d0b05`: `python -m pytest -q src/tests/test_migration_2_foreign_key_retrofit.py src/tests/test_schema_integrity_parity.py` — **57 passed in 9.35s**.
- [x] Focused runtime evidence gate for P-A01/P-A06 source regression coverage satisfied on the stated local checkout.
- [ ] Remaining Task001/G-07 policy, legacy Share, Feed Profile/source revision, external/deployed caller/live-connection scope, and authoritative Outcome/acceptance-criteria reconciliation remain open. Task001 PARTIAL; W2 OPEN.


### Task 039 — DB-IMPL-004 — Synthetic SQLite Schema Inventory Prototype
**Formal status:** DONE · **Wave:** Phase B tooling foundation (synthetic-only) · **AC: 8/8**
- [x] Freeze DB-DES-059 implementation contract and explicit exclusions.
- [x] Implement capability profile from the active SQLite connection.
- [x] Implement read-only catalog inventory API with fixed SQL and safe identifier quoting.
- [x] Capture table/index/FK metadata using supported introspection interfaces.
- [x] Separate integrity_check and foreign_key_check diagnostics.
- [x] Implement bounded no-input CLI using only a self-created disposable fixture.
- [x] Add deterministic report serialization and fail-closed unsupported-capability behavior.
- [x] Add synthetic-only safety/regression tests; enforce in-memory/private-temp connection scope and reject user-supplied DB paths and ATTACH.
- [x] Latest GitHub Actions run 50687060482 on commit b765d051758af3d4782fe04a0e47805ddb6e3542: 14 passed in 0.10s, no warnings.
- [x] Review complete Task 039 diff and reconcile all eight ACs against DB-DES-059 and §9.339.

**Boundary:** this DONE status applies only to the synthetic prototype. No project DB/backup/snapshot/WAL/SHM, filesystem discovery, data invariant execution, virtual-table content reads, migration, restore, Recovery or production Phase B acceptance. G1–G10 and historical-v9 v28 forward-upgrade hold remain unchanged.

**Explicit boundary:** no project database, backup, snapshot, WAL/SHM, filesystem discovery, data invariant execution, virtual-table content read, migration, restore, Recovery or production Phase B acceptance. G1–G10 and historical-v9 v28 forward-upgrade hold remain unchanged.


### Task 040 — DB-TEST-001 — Current Migration Head and Company Pre-registration Test Reconciliation
**Formal status:** DONE · **AC: 4/4** · **Wave:** CI contract reconciliation
- [x] Inventory stale migration-head assertions; preserve intermediate-version tests.
- [x] Update clean/historical expected endpoints to clean-v27 / historical-v9-v28 where they target current heads.
- [x] Update register_company tests with explicit required onboarding/share fields and required fixture tables.
- [x] Update successful CODAL ingestion fixtures to use complete user-entered company pre-registration.
- [x] Preserve negative readiness tests and validation-order/atomicity assertions.
- [x] Add a dedicated CI step for the 14 affected modules.
- [x] Latest focused modules: 163 passed in 19.25s on commit b765d051758af3d4782fe04a0e47805ddb6e3542.
- [x] Full repository suite: 2835 passed in 65.72s, zero warnings/failures/errors on the same commit.
- [x] Confirm no production behavior was weakened; no production service/model/migration code changed.

**Boundary:** test/fixture/CI reconciliation only. No operational DB/backup/snapshot/WAL/SHM access or migration execution.

**Explicit boundary:** tests/fixtures only unless a separately evidenced source defect is found. No operational DB/backup/snapshot/WAL/SHM access or migration execution.


### Task 041 — DB-IMPL-005 — Synthetic Market/FX Jalali Query Harness
**Formal status:** OPEN · **AC: 7/8** · **Wave:** G2 / synthetic verifier tooling
- [x] Consolidate DB-DES-062 and DB-DES-064 into immutable DB-DES-068 query contract version 1.0.0-draft.4, including exact envelope, 14 expected case families/subcases, type semantics, SET_EQUALS allowlist/equality semantics (DB-DES-065), ordering and fail-closed behavior; preserve all prior drafts.
- [x] Implement only the fixed query ID/version through the private statement allowlist and fixed SQL; reject caller SQL, identifiers, fragments, comparator and filesystem paths. Verified by source review and focused tests.
- [x] Enforce synthetic-only disposable in-memory SQLite; reject caller connections, operational/backup/WAL/SHM paths, ATTACH and external files. Verified by focused rejection tests.
- [x] Implement exact schema/runtime-type/tuple/calendar/result semantics from DB-DES-068, with no coercion and no partial output on failure. Verified by focused expected-result and fail-closed tests.
- [x] Add independent C01–C14 expected-result tests, including exact violation sets and deterministic ordering. Owner-run focused module: 25 passed.
- [x] Prove read-only behavior at runtime (DDL/DML/PRAGMA mutation/extension loading/ATTACH and caller-controlled SQL/path rejection); prove the fixture is unchanged. Owner-run focused module passed all 25 tests, including read-only and isolation rejection cases.
- [x] Add a dedicated focused CI step; run the focused synthetic suite and full repository suite. GitHub Actions run **50762891684**, tested commit **1cac72f002125c21faaca87ee5eb01a7adb69d50**: Task 041 focused **25 passed / 0.08s**; full suite **2860 passed / 63.37s**; no pytest failures; runner emitted a Node.js 20 deprecation warning. Owner-run local results on the same updated checkout: focused **25 passed / 0.60s**; full src/tests **2861 passed / 119.22s**.
- [ ] Complete independent review and DB-DES-060 admission reconciliation; keep Registry admission and all operational gates closed unless separately approved.

**Boundary:** synthetic current-state only. No operational database, backup, snapshot, WAL/SHM, owner data, migration, restore or Recovery. No historical cutoff/retroactivity inference; missing temporal/lineage evidence remains INDETERMINATE. G2 OPEN; Phase B NOT READY; historical-v9 v28 forward-upgrade HOLD.

**Dashboard:** 14 DONE / 26 PARTIAL / 1 OPEN across 41 Tasks; weighted progress 65.85% (≈66%).


**Task 041 verification note (2026-12-21):** syntax correction committed as 1cac72f002125c21faaca87ee5eb01a7adb69d50. GitHub Actions run **50762891684** completed successfully on that commit; its focused Task 041 step passed 25 tests and the full repository suite passed 2860 tests. Owner reported local focused 25 passed and full src/tests 2861 passed. AC2–AC7 are closed for the synthetic implementation and test/CI scope; AC8 independent review and DB-DES-060 admission reconciliation remain open. This does not authorize Registry admission, operational queries, Phase B, migrations, restore or Recovery.

**Task 041 latest-head verification note (2026-12-21; supersedes the earlier 25-test evidence):** On master commit `fcd46fd665363b82c84567ccc0826f265554ff72`, owner reported focused **26 passed in 0.49s** and full `src/tests` **2862 passed in 114.48s**. GitHub Actions run **50764915958** on the exact commit passed Task 039 (**14/0.10s**), Task 040 (**163/12.18s**), Task 041 (**26/0.06s**) and the full suite (**2861/40.14s**). Both environments passed; preserve the one-test total-count difference without inventing a cause. Independent review fixes on this head reject ordinary caller-created in-memory SQLite connections before query-only activation and make the query allowlist/fixed SQL mappings immutable under normal module use. AC2–AC7 remain complete; AC8 remains open because the exact DB-DES-060 admission package is not yet reconciled and C14's public API argument rejection versus BLOCKED-envelope expectation needs explicit disposition. Formal status remains **OPEN · 7/8**; Registry admission NOT APPROVED; G2 OPEN; Phase B NOT READY; historical-v9 v28 HOLD.


**DB-DES-060 reconciliation update (2026-12-21):** Assistant-side cross-review located `database/reports/DB_DES_060_G2_QUERY_REGISTRATION_ADMISSION_CONTRACT_2026-12-21.md` and reconciled all 14 §4 admission requirements against DB-DES-068, source, tests and latest evidence. Fixed identity/allowlist, schema dependency checks, runtime read-only/isolation tests, zero-parameter dispatch, result/failure contracts, C01–C14 vectors, comparator and version immutability are evidenced for the synthetic-only harness. Historical cutoff and legacy policy are deliberately unresolved and cannot be inferred; therefore no operational Registry promotion. **AC8 remains open**: C14's contract calls for a BLOCKED envelope, while extra args to the public zero-argument Python API currently produce a pre-entry TypeError; a separate independent reviewer sign-off is also not evidenced. This review does not mark AC8 complete.

**C14 implementation update (2026-12-21; test/CI verification pending):** The public API now converts attempted caller SQL, path or connection inputs into the exact empty `BLOCKED` envelope required by DB-DES-068 C14. The inputs are not used or forwarded; diagnostic labels remain test-side. Implementation commit `abd62883dff9aa682c0f543c47359c58d4238587`; regression test commit `101e4edcabcbdd03e89b3e5ffeef97d5985d6bd7`. This addresses the previously recorded C14 result-envelope discrepancy at source level. Re-run focused and full tests plus CI on the new head before claiming AC2–AC7 remain verified. AC8 remains open for independent reviewer sign-off; Task 041 stays OPEN · 7/8 and Registry admission remains NOT APPROVED.


## W1 current-status reconciliation — 2026-12-21

The final owner-run evidence and acceptance disposition in Master Packet §9.257 supersede the earlier W1 checklist statements that kept Task 013/017 PARTIAL or W1 OPEN. Task 013 / DB-MIG-003 is DONE (AC1–AC6); Task 017 / DB-TEST-001 is DONE against its finite narrative scope; W1 is CLOSED. The final eight-module owner run was 198 passed / 0 failed in 1037.62s, with a separate rollback-interruption test of 1 passed. W1 acceptance remains NOT BASELINED because Task 017 has no numbered AC denominator. This is a status reconciliation only; no test or database operation was performed here.
