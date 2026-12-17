# Wave Reports — Database Configuration

Each Wave has one living report file. The report is the operational source for that Wave's progress percentage, stage checklists, Task checklist state, evidence and blockers. Formal Task status/AC authority remains the Master Packet.

## Approved allocation

See [Database Configuration Wave Execution Plan V1](../../WAVE_EXECUTION_PLAN_V1.md) for the reconciled 38-ID allocation, DONE carry-forward rules, Task 035 placement, Task 036/037 registration and W7/W8 assignments.

## Allocation note

W0 is CLOSED after reconciling all 38 Task identities: 12 DONE carry-forwards + 26 PARTIAL Tasks. The two previously unnumbered workstreams are registered as Task 036 / DB-IMPL-001 (W8) and Task 037 / DB-IMPL-003 (W7); both were already included in the 26 PARTIAL count. Task 035 remains a W7 delivery member (W0 preflight only). DB-DES-036/037 remain design-document IDs, not task identities.

## Current reconciliation status (2026-12-17)

| Wave | Delivery/reconciliation state | Member Task status |
|---|---|---|
| W0 | CLOSED | Carry-forward inventory reconciled |
| W1 | CLOSED / RECONCILED | Tasks 013/017 remain PARTIAL |
| W2 | CLOSED / RECONCILED | Tasks 001/003/027 remain PARTIAL |
| W3 | CLOSED / RECONCILED | Tasks 002/004/008/010 remain PARTIAL |
| W4 | CLOSED / RECONCILED | Tasks 005/011/012 remain PARTIAL; no operational migration authorized or needed on the sole inventoried target |
| W5 | CLOSED / RECONCILED | Tasks 007/022/023 remain PARTIAL |
| W6 | Delivery complete; owner approval/evidence gates remain | Tasks 016/033 remain PARTIAL; 10/15 ACs met |
| W7–W8 | Separate later workstreams; not part of this reconciliation batch | Preserve their own Wave reports and Master Packet authority |

W1–W5 Wave workstreams are reconciled and closed; this does not promote their member Tasks to DONE. All five Wave acceptance percentages remain NOT BASELINED where authoritative Task AC denominators are incomplete.

## Reports
- [W0 — inventory and baseline reconciliation](WAVE_W0_REPORT.md)
- [W1 — integrity parity and model/migration tests](WAVE_W1_REPORT.md)
- [W2 — schema/entity inventory and CODAL readiness](WAVE_W2_REPORT.md)
- [W3 — Report/Period/PIT/atomicity](WAVE_W3_REPORT.md)
- [W4 — migration and installed-environment evidence](WAVE_W4_REPORT.md)
- [W5 — BANK standards and semantic mapping](WAVE_W5_REPORT.md)
- [W6 — shared BANK Template and Excel Adapter](WAVE_W6_REPORT.md)
- [W7 — Market/FX/Share standards](WAVE_W7_REPORT.md)
- [W8 — canonical end-to-end and exit assessment](WAVE_W8_REPORT.md)

## Progress rules
- Task % = MET ACs / total authoritative ACs × 100.
- Wave % = pooled MET ACs / pooled authoritative ACs across all member Tasks × 100.
- A Wave is **NOT BASELINED** until every member Task's current AC inventory is reconciled. Do not publish a guessed numeric percentage.
- Discovery, Delivery and Reconcile checklists are reported separately and do not inflate AC progress.
- BLOCKED criteria remain in the denominator.
- Report updates require new evidence; administrative edits alone do not increase progress.
- Each report carries a dated reconciliation history. The latest verified state is the current state; prior entries remain as history.

## Authority
The Task Checklist Register is [TASK_CHECKLIST_REGISTER.md](../../TASK_CHECKLIST_REGISTER.md). The formal Task register is [DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md](../../DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md). The global execution rules are [PROJECT_EXECUTION_CONTROL_PROTOCOL_V1.md](../../PROJECT_EXECUTION_CONTROL_PROTOCOL_V1.md).
