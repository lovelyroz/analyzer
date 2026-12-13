# Wave Reports — Database Configuration

Each Wave has one living report file. The report is the operational source for that Wave's progress percentage, stage checklists, Task checklist state, evidence and blockers. Formal Task status/AC authority remains the Master Packet.

## Approved allocation

See [Database Configuration Wave Execution Plan V1](../../WAVE_EXECUTION_PLAN_V1.md) for the full 38-ID allocation, DONE carry-forward rules, Task 035 placement and unresolved 036/037 handling.

## Allocation note

W0 reconciles the Master Packet dashboard discrepancy: 12 DONE carry-forwards + 24 identified active Tasks + two unresolved dashboard slots. Task 035 is a W7 delivery member (W0 preflight only). DB-DES-036/037 are design-document IDs, not Task 036/037 contracts.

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
