# N1 — Period, PIT and Migration Safety Foundation

**State:** NOT BASELINED — discovery consolidation required before delivery  
**Members:** 002, 004, 005, 008, 010, 011, 012  
**Count:** 7 Tasks  
**Authority:** Master Packet Task Outcomes/ACs; Consolidated Wave Execution Plan V2.

## Objective
Close foundational Report/ReportVersion, FinancialPeriod, per-Fact period, PIT and transaction-boundary gaps while proving migration readiness against exact configured targets and both supported SQLite lineages. This is not authorization to run migrations.

## Task residual map

| Task | Existing residual to resolve |
|---|---|
| 002 | Legacy Report-level period coupling; canonical period/fiscal-calendar evidence; approved real multi-period source evidence and remaining caller inventory. |
| 004 | Sanitized owner-approved real Report/ReportVersion identity, publication, audit/restatement, correction/replay and supersession evidence; remaining PIT caller inventory. |
| 005 | Read-only inventory for every actually configured environment and live application-connection identity; do not repeat the already supplied inventory for the same local target. |
| 008 | Legacy/canonical period contract reconciliation, Jalali direct-SQL enforcement boundary, approved multi-period source evidence and remaining consumer inventory. |
| 010 | Reconcile ingestion audit/count/retry and transaction ownership across CODAL, Market/FX and canonical Excel; retain the settled manual ShareHistory policy. |
| 011 | Target-specific forward migration plan, full lineage and preservation/disposition gates, especially migration 17/18 rebuild and migration 18/19 forecast-table removal. |
| 012 | Isolated, exact-revision rehearsal and verification for clean and historical-v9 migration paths beyond the owner-evidenced v13 target; no deployment inferred. |

## Dependencies
- 002 and 008 share period identity and fiscal-calendar semantics.
- 004 depends on ReportVersion identity and period/PIT rules.
- 010 crosses CODAL, Market/FX and canonical Excel transaction boundaries; keep this Wave's work to shared lifecycle/ownership contracts, leaving Feed-specific implementation to N2.
- 005 inventory gates target-specific 011 planning; 011 planning/preservation approval gates any 012 rollout/rehearsal.
- N2 may perform read-only discovery earlier, but no implementation may assume an unverified installed schema.

## Owner-only evidence
Sanitized real Report/ReportVersion identity and publication/replay relationships; approved multi-period workbook/revision and evidence-backed period groups; read-only inventory for any additional configured environment or changed target; explicit data disposition and target-specific preservation/rehearsal evidence for rebuild/destructive migrations.

## Safety boundary
No migration execution, operational/backup/recovery DB access, production data rewrite, schema deployment or deletion is authorized. Migration work is source review, disposable isolated rehearsal and owner evidence preparation unless the owner explicitly authorizes a specific target/action.

## Delivery gate
Before a delivery prompt: reconcile every original AC for all seven Tasks, identify code/test/documentation changes, map each AC to source/contract/change/test/evidence/closure rule, and prepare one consolidated owner-run PowerShell command. No AC denominator or percentage is inferred.

## Exit condition
All agent-actionable gaps are addressed; owner-only evidence is precisely identified; migration plans and rehearsals are tied to exact source revision and lineage; no operational deployment or acceptance is claimed without owner evidence.
