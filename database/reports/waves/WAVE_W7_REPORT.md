# W7 — Market/FX/Share standards

**State:** OPEN — DELIVERY CHECKLIST COMPLETE; OWNER EVIDENCE / VERIFICATION PENDING  
**Member Tasks:** 009, 021, 025, 035, 037  
**Purpose:** Close Market/FX/Share feed semantics, publication/revision, calendar/provenance and intake contracts.

## Progress dashboard

| Measure | Current |
|---|---:|
| Wave acceptance progress | **NOT BASELINED** |
| Discovery checklist | 6 / 6 |
| Delivery checklist | 6 / 6 |
| Reconcile checklist | 4 / 6 |
| Task AC inventory | Tasks 009/021/025/035/037: narrative task scopes; no complete numbered Master Packet AC denominator |

**Calculation rule:** Do not publish a numeric Wave percentage until every member Task's authoritative AC inventory has been checked against the Master Packet and all Task percentages have a complete denominator. Once baselined, Wave % = pooled MET ACs ÷ pooled in-scope ACs × 100. The five member Tasks are reported separately. Task 035 remains PARTIAL; the former EXCHANGE_CENTER/Jalali-index source gaps are superseded by Migration10/11, while post-migration owner verification, installed-schema inventory and generic FX V1 type scope remain open. The three stage checklists are reported separately.

## Task progress and checklist

| Task | Formal status at baseline | Task % | AC denominator | Current residual / control note |
|---|---|---:|---:|---|
| 009 | PARTIAL | NOT BASELINED | Narrative logical contract | Current source/migration10 provides EXCHANGE_CENTER and Jalali unique indexes; owner v13 restore includes migration10 by lineage. Feed publication/availability/revision and Share/CorporateAction boundaries remain open. |
| 021 | PARTIAL | NOT BASELINED | Narrative input-type inventory | MarketDaily field semantics and two FX types are owner-approved; FREE_MARKET sample/provenance, Market publication/revision and Share/CorporateAction input methods remain open. |
| 025 | PARTIAL | NOT BASELINED | Narrative non-financial Feed standards | MarketDaily adapter matches approved Close/Volume/No/Value allowlist; FX XLSX adapter restricts to FREE_MARKET/EXCHANGE_CENTER. Generic FX service still accepts extra types beyond V1; no Feed profile is activated. |
| 035 | PARTIAL | NOT BASELINED | Narrative atomic-ingestion task; no numbered Master Packet AC set | Historical EXCHANGE_CENTER/Jalali-index residuals are superseded by Migration10/11. Owner 13-pass test predates migration10; post-migration regression/concurrency and all-environment schema evidence remain. |
| 037 | PARTIAL | NOT BASELINED | DB-IMPL-003 implementation contract in Master Packet §9.50 and its design/implementation report; no numbered AC denominator | Canonical manual share-history model, clean Migration11 / historical-v9 Migration12, service, PIT query and Stage5 weighted-share adapter are implemented; owner regression 405 passed in 712.59s. Application-host navigation is not wired because no app entrypoint/menu exists in this checkout. The owner-reported historical-v9 v13 target inventory (§9.59) shows canonical share-history tables absent, so installed migration evidence is not established. |

## DISCOVERY checklist — read-only
- [x] Verify Task IDs, titles and formal PARTIAL statuses against Master Packet and Task Checklist Register.
- [x] Reconcile scopes: DB-DES-004 logical Market/FX/Share contract; DB-STD-001 input-type inventory; DB-STD-005 Feed standards; DB-ING-008 atomic ingestion; DB-IMPL-003 canonical share-history implementation. No numbered Master Packet AC denominator is fabricated.
- [x] Verify dependencies: Task 035 consumes Task 009/021/025 semantics; Task 037 implements the canonical share-history boundary and feeds Task 019 Stage5 weighted-share integration. Task 021/025 depend on real source/profile evidence. W7 can be reviewed as one source batch.
- [x] Revalidate current Market/FX models, adapters, services, migration10/11 and owner v13 lineage evidence; separate source-defined schema from installed environments.
- [x] Identify remaining scope mismatch: generic FX DTO service accepts types beyond the two owner-approved V1 feed types.
- [x] Freeze the read-only Wave Contract and consolidate Owner Request Package.

## DELIVERY checklist
- [x] Execute coordinated Task 009/021/025/035/037 source and contract crosswalk.
- [x] Verify MarketDaily allowlist and FX XLSX type boundary against current adapters and owner decisions.
- [x] Reconcile old Task035 schema residuals against Migration10/11, current ORM indexes and owner-reported v13 restore lineage.
- [x] Update DB-DES-004, DB-ING-008 and DB-STD-005 reports; update W0/Task035 residual wording without changing formal statuses.
- [x] Reconcile Task 037's owner-reported 405-pass regression, clean Migration11 / historical-v9 Migration12 source and remaining host-navigation / installed-target gates.
- [x] Prepare one consolidated owner-run regression command and explicit source/schema evidence request.

## RECONCILE checklist
- [x] Update each Task's checklist state and evidence in گزارش موج مربوط در `reports/waves/`, including the newly registered Task 037 / DB-IMPL-003.
- [x] Leave Task percentages unchanged because no complete formal numbered AC denominator is registered for all members.
- [ ] Recalculate Wave % only after authoritative denominator reconciliation.
- [ ] Record post-Migration-10 owner test output and date when supplied; command is prepared below.
- [x] Record remaining Feed provenance/revision, FREE_MARKET, Share/CorporateAction and generic FX type-scope blockers.
- [x] Update Master Packet/W0 descriptive evidence while preserving all formal PARTIAL statuses; append one Work Log entry.

## Blockers and Owner Request Package

| ID | Required owner input / decision | Blocks | State |
|---|---|---|---|
| 009 / 021 / 025 | Provide MarketDaily source publication/availability and revision/correction evidence, source script identity, EXCHANGE_CENTER artifact/profile linkage and timestamps, and an authenticated FREE_MARKET sample with unit/calendar/provenance. | Feed activation and PIT/revision acceptance. | Owner evidence required |
| 021 / 025 | Decide V1 intake method, effective/announcement date semantics, source identity and correction policy for ShareCountHistory and CorporateAction. | Share/CorporateAction standard and ingestion boundary. | Owner decision required |
| 035 / FX | Confirm generic FX service must be restricted to FREE_MARKET and EXCHANGE_CENTER for V1, or document intended non-V1 direct callers and separate authorization. | V1 Feed scope and fail-closed API boundary. | Owner decision required |
| 035 / migration10 | Provide owner-run post-Migration10 regression/concurrency output and full installed-schema inventory for every environment; the prior 13-pass run predates migration10. | Physical uniqueness and EXCHANGE_CENTER acceptance. | Owner evidence required |
| 037 / migration11/12 | Integrate `register_share_history_menu_action()` with the real application host/navigation when one exists; provide target-specific owner inventory and explicitly authorize any future clean Migration11 / historical-v9 Migration12 deployment only after backup/preservation review. Owner §9.59 target v13 currently reports canonical share-history tables absent. | Usable share-history UI and installed canonical share-history schema. | Owner evidence required; no migration authorized |

## Consolidated owner verification request

Run once from the repository root in PowerShell after syncing the current master revision:

```powershell
.\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_wave_w7 src\tests\test_market_fx_atomic_ingestion.py src\tests\test_ingestion_ohlc.py src\tests\test_ingestion_fx.py src\tests\test_market_fx_adapters.py src\tests\test_market_fx_preflight.py src\tests\test_share_history_ui.py src\tests\test_canonical_share_history.py src\tests\test_historical_v9_recovery_lineage.py
```

This command covers the current Market/FX adapter, whole-batch atomicity, Jalali key and Share-history fixture regressions. It does not prove installed schema across environments or activate any Feed. The agent did not run this command.
## Evidence and changed files
- **Evidence:** DB-DES-004, DB-STD-005, DB-ING-008, DB-IMPL-003; Master Packet §§9.28–9.33, §9.50 and §9.59; current Market/FX models/adapters/migration10/11; canonical share-history clean Migration11 / historical-v9 Migration12; owner-run test and target inventory records.
- **Changed files:** W7 report; DB_DES_004_MARKET_FX_SHARE_CONTRACT.md addendum; DB_ING_008_MARKET_FX_ATOMIC_INGESTION.md addendum; DB_STD_005_AND_DB_AUD_001_MARKET_FX_EVIDENCE_REVIEW.md addendum; Master Packet §§9.33 and 9.50 current-source amendments; DB_IMPL_003_CANONICAL_SHARE_HISTORY_DESIGN.md current lineage/target addendum; W0 report; TASK_CHECKLIST_REGISTER; Work Log.
- **Verification boundary:** Static source/document review only. No tests, migrations, SQLite/PRAGMA or operational/staging/recovery database operations were run.

## Reconciliation history
| Date | Change | Evidence | Wave % after update |
|---|---|---|---|
| 2026-12-13 | Added Task 035 as a W7 delivery member after W0 verified its formal PARTIAL status and residual boundaries. | Master Packet §9.33; W0 reconciliation. | NOT BASELINED |
| 2026-12-13 | Completed W7 current-source reconciliation: Migration10/11 supersedes old EXCHANGE_CENTER/Jalali-index gaps; current adapters match approved fields/types; generic FX service extra-type scope and Feed provenance/Share/CorporateAction remain open. | DB-DES-004/DB-STD-005/DB-ING-008 addenda; Master Packet §9.33; current models/adapters. | NOT BASELINED |
| 2026-12-13 | Registered Task 037 / DB-IMPL-003 as the previously unnumbered canonical share-history implementation already recorded in Master Packet §9.50. Added it to W7 because its Share-history and Stage5 weighted-share boundary belongs with Market/FX/Share. Preserved PARTIAL status; owner 405-pass test remains fixture evidence, no application host exists, and owner §9.59 target v13 shows canonical share-history tables absent (clean Migration11 / historical-v9 Migration12 installation is not evidenced). | Master Packet §9.50; DB_IMPL_003 report; TASK_CHECKLIST_REGISTER; W0 reconciliation. | NOT BASELINED — no common numbered AC denominator |
