# W7 — Market/FX/Share standards

**State:** PROPOSED / NOT STARTED  
**Member Tasks:** 009, 021, 025, 035  
**Purpose:** Close Market/FX/Share feed semantics, publication/revision, calendar/provenance and intake contracts.

## Progress dashboard

| Measure | Current |
|---|---:|
| Wave acceptance progress | **NOT BASELINED** |
| Discovery checklist | 0 / 6 |
| Delivery checklist | 0 / 6 |
| Reconcile checklist | 0 / 5 |
| Task AC inventory | Pending Wave Discovery |

**Calculation rule:** Do not publish a numeric Wave percentage until every member Task's authoritative AC inventory has been checked against the Master Packet and all Task percentages have a complete denominator. Once baselined, Wave % = pooled MET ACs ÷ pooled in-scope ACs × 100. The four member Tasks are reported separately. Task 035 remains PARTIAL; its known schema and concurrency residuals must not be treated as authorized implementation work. The three stage checklists are reported separately.

## Task progress and checklist

| Task | Formal status at baseline | Task % | AC denominator | Current residual / control note |
|---|---|---:|---:|---|
| 009 | To verify in Discovery | NOT BASELINED | TBD | [ ] Copy exact Outcome/AC; [ ] evidence map; [ ] dependencies and blockers |
| 021 | To verify in Discovery | NOT BASELINED | TBD | [ ] Copy exact Outcome/AC; [ ] evidence map; [ ] dependencies and blockers |
| 025 | To verify in Discovery | NOT BASELINED | TBD | [ ] Copy exact Outcome/AC; [ ] evidence map; [ ] dependencies and blockers |
| 035 | PARTIAL | NOT BASELINED | TBD | Application-level atomic ingestion accepted by focused owner test (13 passed); residuals: EXCHANGE_CENTER schema support and physical Jalali concurrency uniqueness remain owner-gated. [ ] Extract exact authoritative ACs; [ ] map each residual to AC; [ ] dependency/evidence review |

## DISCOVERY checklist — read-only
- [ ] Verify each Task ID, title and formal status in the current Master Packet.
- [ ] Extract every existing Outcome and AC verbatim; reconcile with Task Checklist Register.
- [ ] Verify dependency graph, concurrent-wave conflicts and shared mutable resources.
- [ ] Identify source artifacts, exact evidence, owner-run tests and owner-only inputs.
- [ ] Classify all findings as AC-blocking (exact AC + evidence) or backlog/out-of-scope.
- [ ] Freeze one Wave Contract and consolidate Owner Request Package.

## DELIVERY checklist
- [ ] Execute the complete frozen Wave Contract as one coordinated batch.
- [ ] Verify each finding against current source before changing anything.
- [ ] Complete all independently executable in-scope outcomes together.
- [ ] Review full diff, scope boundaries and regression risks.
- [ ] Provide exact owner-run test commands; do not run owner-reserved tests.

## RECONCILE checklist
- [ ] Update each Task's checklist state and evidence in TASK_CHECKLIST_REGISTER.md.
- [ ] Update Task % only from complete, authoritative AC denominators and verified evidence.
- [ ] Recalculate Wave % using the documented pooled-AC formula.
- [ ] Record exact owner test command/output and verification date, if supplied.
- [ ] Record residual blockers, owner decisions and out-of-scope backlog.
- [ ] Reconcile formal status/AC in Master Packet only when justified; append one Work Log entry.

## Blockers and Owner Request Package
| ID | Required owner input / decision | Blocks AC | State |
|---|---|---|---|
| 035-A | EXCHANGE_CENTER persistence support requires explicit schema/migration authorization. | Relevant Task 035 AC | Owner-gated |
| 035-B | DB-enforced Jalali-key concurrency uniqueness requires explicit schema decision. | Relevant Task 035 AC | Owner-gated |
| — | Additional owner input to be identified during Discovery | — | Not assessed |

## Evidence and changed files
- **Evidence:** None recorded for this Wave under this protocol yet.
- **Changed files:** None.
- **Verification boundary:** No tests, migrations or operational database actions are authorized by this report.

## Reconciliation history
| Date | Change | Evidence | Wave % after update |
|---|---|---|---|
| 2026-12-13 | Added Task 035 as a W7 delivery member after W0 verified its formal PARTIAL status and residual boundaries. | Master Packet §9.33; W0 reconciliation. | NOT BASELINED |
