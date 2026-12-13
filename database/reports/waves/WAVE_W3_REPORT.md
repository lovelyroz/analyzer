# W3 — Report/Period/PIT/atomicity

**State:** PROPOSED / NOT STARTED  
**Member Tasks:** 002, 004, 008, 010  
**Purpose:** Align Report, ReportVersion, FinancialPeriod, Fact-level period, PIT and atomicity contracts with current consumers.

## Progress dashboard

| Measure | Current |
|---|---:|
| Wave acceptance progress | **NOT BASELINED** |
| Discovery checklist | 0 / 6 |
| Delivery checklist | 0 / 6 |
| Reconcile checklist | 0 / 5 |
| Task AC inventory | Pending Wave Discovery |

**Calculation rule:** Do not publish a numeric Wave percentage until every member Task's authoritative AC inventory has been checked against the Master Packet and all Task percentages have a complete denominator. Once baselined, Wave % = pooled MET ACs ÷ pooled in-scope ACs × 100. The three stage checklists are reported separately.

## Task progress and checklist

| Task | Formal status at baseline | Task % | AC denominator | Current residual / control note |
|---|---|---:|---:|---|
| 002 | To verify in Discovery | NOT BASELINED | TBD | [ ] Copy exact Outcome/AC; [ ] evidence map; [ ] dependencies and blockers |
| 004 | To verify in Discovery | NOT BASELINED | TBD | [ ] Copy exact Outcome/AC; [ ] evidence map; [ ] dependencies and blockers |
| 008 | To verify in Discovery | NOT BASELINED | TBD | [ ] Copy exact Outcome/AC; [ ] evidence map; [ ] dependencies and blockers |
| 010 | To verify in Discovery | NOT BASELINED | TBD | [ ] Copy exact Outcome/AC; [ ] evidence map; [ ] dependencies and blockers |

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
| — | To be identified during Discovery | — | Not assessed |

## Evidence and changed files
- **Evidence:** None recorded for this Wave under this protocol yet.
- **Changed files:** None.
- **Verification boundary:** No tests, migrations or operational database actions are authorized by this report.

## Reconciliation history
| Date | Change | Evidence | Wave % after update |
|---|---|---|---|
| 2026-12-13 | Initial report skeleton created; progress intentionally left NOT BASELINED. | Current Master Packet inventory; Wave plan remains provisional pending W0. | NOT BASELINED |
