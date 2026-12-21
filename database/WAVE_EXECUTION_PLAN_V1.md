# Database Configuration — Wave Execution Plan V1

**Authority:** The Master Working Packet remains the sole formal authority for Task IDs, Outcomes, Acceptance Criteria, dependencies and formal statuses. This file assigns existing Database Configuration Tasks to execution/control Waves; it does not create or redefine Tasks.

**Task inventory baseline (current 2026-12-21):** Master Packet contains **41 Tasks: 14 DONE / 26 PARTIAL / 1 OPEN** (status-weighted progress 65.85%). The original W0–W8 allocation below covers **38 Tasks**: 12 DONE carry-forwards under W0 and 26 PARTIAL execution members across W1–W8. Tasks 039–041 are separately registered workstreams and are deliberately outside W0–W8 allocation: Task 039 DONE (8/8), Task 040 DONE (4/4), Task 041 OPEN (7/8 AC). Thus the 41-Task dashboard must not be confused with the 38-Task Wave allocation. Task 036 = DB-IMPL-001 and Task 037 = DB-IMPL-003 remain part of the original 38-Task allocation; DB-DES-036/037 are design-document identifiers, not task identities.

## Final Wave allocation

| Wave | Title | Task IDs | Count | Purpose |
|---|---|---|---:|---|
| W0 | Inventory & baseline reconciliation | 006, 014, 015, 018, 024, 028, 029, 030, 031, 032, 034, 038 (DONE carry-forward) | 12 carry-forwards | Preserve the 12 DONE carry-forwards; W0 inventory is CLOSED after Task 036/037 registration; do not reopen any DONE Task. |
| W1 | Integrity parity & model tests | 013, 017 | 2 | Database integrity parity and model/migration verification. |
| W2 | Schema/entity audit & CODAL readiness | 001, 003, 027 | 3 | Schema, Entity/Industry and CODAL readiness evidence. |
| W3 | Report/Period/PIT/atomicity | 002, 004, 008, 010 | 4 | Report identity, period semantics, PIT and ingestion atomicity. |
| W4 | Migration & environment | 005, 011, 012 | 3 | Existing environment evidence and approved migration scope. |
| W5 | BANK standards & semantic mapping | 007, 022, 023 | 3 | BANK reporting standards and metric/mapping semantics. |
| W6 | Shared BANK Template & Excel Adapter | 016, 033 | 2 | Shared Template, adapter readiness and workbook acceptance. |
| W7 | Market/FX/Share standards & ingestion | 009, 021, 025, 035, 037 | 5 | Market/FX/Share contracts, input standards, atomic ingestion and canonical share-count history. |
| W8 | Canonical end-to-end & exit | 019, 020, 026, 036 | 4 | Canonical database/Excel Writer implementation, integration/downstream verification and final exit assessment. |

## Current Wave status snapshot — 2026-12-21

| Wave | Current disposition | Acceptance progress |
|---|---|---|
| W0 | CLOSED — inventory/control baseline | Not applicable; no AC percentage |
| W1 | CLOSED — Tasks 013 and 017 are DONE under Master Packet §9.257 | NOT BASELINED; Task 017 has no numbered AC denominator |
| W2 | OPEN — Tasks 001, 003 and 027 remain incomplete | NOT BASELINED |
| W3 | OPEN — member Task Outcomes remain incomplete | NOT BASELINED |
| W4 | OPEN — migration and installed-environment acceptance remains incomplete | NOT BASELINED |
| W5 | OPEN — BANK semantic/source acceptance remains incomplete | NOT BASELINED |
| W6 | Delivery blocked by owner evidence; Tasks 016/033 remain PARTIAL | 10/15 AC = 66.7% |
| W7 | OPEN — owner evidence/verification remains pending | NOT BASELINED |
| W8 | OPEN — final exit and upstream owner evidence remain pending | NOT BASELINED |

Tasks 039–041 are tracked separately from W0–W8; their statuses are reported in the 41-Task dashboard and Master Packet, not added to a Wave denominator.

## Assignment invariants

1. The W0–W8 allocation covers 38 Tasks: 12 DONE carry-forwards and 26 PARTIAL Tasks. The project dashboard is now 41 Tasks because separately tracked Tasks 039–041 add two DONE and one OPEN; do not merge those populations or alter the original Wave denominators. Task 036/DB-IMPL-001 and Task 037/DB-IMPL-003 are included in the original 38.
2. The 12 DONE Tasks are recorded under W0 for inventory coverage only. Their formal status remains DONE; they are not execution work and are not reopened absent owner instruction or proven regression against original Outcome/AC.
3. Task 035 / DB-ING-008 is confirmed PARTIAL in Master Packet §9.33 and assigned to W7 for delivery. W0 verifies its formal title/status and known residual boundaries only.
4. Task 036 and Task 037 are no longer unresolved. Task 036 maps to DB-IMPL-001 (Master Packet §9.45–§9.49; canonical database/Excel Writer) and Task 037 maps to DB-IMPL-003 (§9.50; canonical share-count history). Their existing implementation reports provide the task scopes and evidence. DB-DES-036/037 remain design-document IDs and are not used as task definitions.
5. W1–W8 membership does not imply that all Tasks are ready. Each Wave must complete Discovery and freeze its contract before Delivery.
6. Dependency order and shared mutable resource conflicts must be verified in each Wave Discovery. If evidence shows an unsafe dependency, adjust sequencing/membership through documented reconciliation without changing Task Outcomes/ACs.
7. Wave progress remains NOT BASELINED until every active member Task's complete authoritative AC inventory is reconciled. W0 uses a coverage checklist, not a fabricated AC percentage.
8. Task status and Wave completion are independent. BLOCKED/PARTIAL criteria remain visible and in progress denominators.
9. This plan assigns the original 38-Task W0–W8 population. The current Master Packet dashboard has 41 Tasks because Tasks 039–041 are separate workstreams and are not members of W0–W8. Other project task registers retain their own authorities and require a separate wave plan.

## Execution order

Default order: W0 → W1 → W2 → W3 → W4 → W5 → W6 → W7 → W8. A later Wave may begin Discovery or collect owner inputs earlier only when its dependencies permit; Delivery may be parallelized only after explicit shared-resource/dependency review.

**Mandatory delivery gate:** Each Wave must satisfy the current governing [Project Execution Control Protocol](PROJECT_EXECUTION_CONTROL_PROTOCOL_V1.md) before a delivery prompt is issued. The existing assignment/order does not itself establish eligibility. A complete AC traceability matrix, consolidated owner request, one final owner-run command and objective exit criteria are required; otherwise the Wave remains NOT READY / NOT BASELINED.

## Prompt-efficiency target

The planning target remains no more than 25 prompts for the initial reconciliation and eight execution Waves. This is an efficiency target, never a reason to omit an AC, owner decision, verification or safety boundary.

## Wave reports

- [W0 Report](reports/waves/WAVE_W0_REPORT.md)
- [W1 Report](reports/waves/WAVE_W1_REPORT.md)
- [W2 Report](reports/waves/WAVE_W2_REPORT.md)
- [W3 Report](reports/waves/WAVE_W3_REPORT.md)
- [W4 Report](reports/waves/WAVE_W4_REPORT.md)
- [W5 Report](reports/waves/WAVE_W5_REPORT.md)
- [W6 Report](reports/waves/WAVE_W6_REPORT.md)
- [W7 Report](reports/waves/WAVE_W7_REPORT.md)
- [W8 Report](reports/waves/WAVE_W8_REPORT.md)

