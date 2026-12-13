# W7 — Market/FX/Share standards

**State:** DISCOVERY COMPLETE — DELIVERY EVIDENCE PENDING  
**Member Tasks:** 009, 021, 025, 035  
**Purpose:** Close Market/FX/Share feed semantics, publication/revision, calendar/provenance and intake contracts.

## Progress dashboard

| Measure | Current |
|---|---:|
| Wave acceptance progress | **NOT BASELINED** |
| Discovery checklist | 6 / 6 |
| Delivery checklist | 0 / 6 |
| Reconcile checklist | 0 / 5 |
| Task AC inventory | Tasks 009/021/025/035: narrative task scopes; no complete numbered Master Packet AC denominator |

**Calculation rule:** Do not publish a numeric Wave percentage until every member Task's authoritative AC inventory has been checked against the Master Packet and all Task percentages have a complete denominator. Once baselined, Wave % = pooled MET ACs ÷ pooled in-scope ACs × 100. The four member Tasks are reported separately. Task 035 remains PARTIAL; its known schema and concurrency residuals must not be treated as authorized implementation work. The three stage checklists are reported separately.

## Task progress and checklist

| Task | Formal status at baseline | Task % | AC denominator | Current residual / control note |
|---|---|---:|---:|---|
| 009 | To verify in Discovery | NOT BASELINED | TBD | [ ] Copy exact Outcome/AC; [ ] evidence map; [ ] dependencies and blockers |
| 021 | To verify in Discovery | NOT BASELINED | TBD | [ ] Copy exact Outcome/AC; [ ] evidence map; [ ] dependencies and blockers |
| 025 | To verify in Discovery | NOT BASELINED | TBD | [ ] Copy exact Outcome/AC; [ ] evidence map; [ ] dependencies and blockers |
| 035 | PARTIAL | NOT BASELINED | TBD | Application-level atomic ingestion accepted by focused owner test (13 passed); residuals: EXCHANGE_CENTER schema support and physical Jalali concurrency uniqueness remain owner-gated. [ ] Extract exact authoritative ACs; [ ] map each residual to AC; [ ] dependency/evidence review |

## DISCOVERY checklist — read-only
- [x] Verify Task IDs, titles and formal PARTIAL statuses against Master Packet and Task Checklist Register.
- [x] Reconcile scopes: DB-DES-004 logical Market/FX/Share contract; DB-STD-001 input-type inventory; DB-STD-005 Feed standards; DB-ING-008 atomic ingestion. No numbered Master Packet AC denominator is fabricated.
- [x] Verify dependencies: Task 035 implementation consumes Task 009/021/025 semantics; Task 021/025 depend on real source/profile evidence. W7 can be reviewed as one source batch.
- [x] Revalidate current Market/FX models, adapters, services, migration10/11 and owner v13 lineage evidence; separate source-defined schema from installed environments.
- [x] Identify remaining scope mismatch: generic FX DTO service accepts types beyond the two owner-approved V1 feed types.
- [x] Freeze the read-only Wave Contract and consolidate Owner Request Package.

## DELIVERY checklist
- [x] Execute coordinated Task 009/021/025/035 source and contract crosswalk.
- [x] Verify MarketDaily allowlist and FX XLSX type boundary against current adapters and owner decisions.
- [x] Reconcile old Task035 schema residuals against Migration10/11, current ORM indexes and owner-reported v13 restore lineage.
- [x] Update DB-DES-004, DB-ING-008 and DB-STD-005 reports; update W0/Task035 residual wording without changing formal statuses.
- [x] Prepare one consolidated owner-run regression command and explicit source/schema evidence request.

## RECONCILE checklist
- [x] Update each Task's checklist state and evidence in TASK_CHECKLIST_REGISTER.md.
- [x] Leave Task percentages unchanged because no complete formal numbered AC denominator is registered for all members.
- [ ] Recalculate Wave % only after authoritative denominator reconciliation.
- [ ] Record post-Migration-10 owner test output and date when supplied; command is prepared below.
- [x] Record remaining Feed provenance/revision, FREE_MARKET, Share/CorporateAction and generic FX type-scope blockers.
- [x] Update Master Packet/W0 descriptive evidence while preserving all formal PARTIAL statuses; append one Work Log entry.

## Blockers and Owner Request Package
| ID | Required owner input / decision | Blocks AC | State |
|---|---|---|---|
| 035-A | EXCHANGE_CENTER persistence support requires explicit schema/migration authorization. | Relevant Task 035 AC | Owner-gated |
| 035-B | DB-enforced Jalali-key concurrency uniqueness requires explicit schema decision. | Relevant Task 035 AC | Owner-gated |
| — | Additional owner input to be identified during Discovery | — | Not assessed |

## Consolidated owner verification request

Run once from the repository root in PowerShell after syncing the current master revision:

```powershell
.\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_wave_w7 src\tests\test_market_fx_atomic_ingestion.py src\tests\test_ingestion_ohlc.py src\tests\test_ingestion_fx.py src\tests\test_market_fx_adapters.py src\tests\test_market_fx_preflight.py src\tests\test_share_history_ui.py src\tests\test_canonical_share_history.py src\tests\test_historical_v9_recovery_lineage.py
```

This command covers the current Market/FX adapter, whole-batch atomicity, Jalali key and Share-history fixture regressions. It does not prove installed schema across environments or activate any Feed. The agent did not run this command.
## Evidence and changed files
- **Evidence:** DB-DES-004, DB-STD-005, DB-ING-008; Master Packet §§9.28–9.33 and §9.59; current Market/FX models, adapters, validation/service, migration10/11 and owner-run test records.
- **Changed files:** W7 report; DB_DES_004_MARKET_FX_SHARE_CONTRACT.md addendum; DB_ING_008_MARKET_FX_ATOMIC_INGESTION.md addendum; DB_STD_005_AND_DB_AUD_001_MARKET_FX_EVIDENCE_REVIEW.md addendum; Master Packet §9.33 current-source amendment; W0 report; TASK_CHECKLIST_REGISTER; Work Log.
- **Verification boundary:** Static source/document review only. No tests, migrations, SQLite/PRAGMA or operational/staging/recovery database operations were run.

## Reconciliation history
| Date | Change | Evidence | Wave % after update |
|---|---|---|---|
| 2026-12-13 | Added Task 035 as a W7 delivery member after W0 verified its formal PARTIAL status and residual boundaries. | Master Packet §9.33; W0 reconciliation. | NOT BASELINED |
