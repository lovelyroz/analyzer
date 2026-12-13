# Database Configuration — Wave Execution Plan V1

**Authority:** The Master Working Packet remains the sole formal authority for Task IDs, Outcomes, Acceptance Criteria, dependencies and formal statuses. This file assigns existing Database Configuration Tasks to execution/control Waves; it does not create or redefine Tasks.

**Baseline:** Master Packet at `cfb551e17b0f44b5a5c34e1b467077ae6cf09819` (2026-12-13): 38 official Task IDs; 12 DONE / 26 PARTIAL. Task Checklist Register identifies 36 defined IDs; 036 and 037 remain unresolved.

## Final Wave allocation

| Wave | Title | Task IDs | Count | Purpose |
|---|---|---|---:|---|
| W0 | Inventory & baseline reconciliation | 006, 014, 015, 018, 024, 028, 029, 030, 031, 032, 034, 038 (DONE carry-forward); 035 (preflight only); 036, 037 (unresolved) | 14 dispositions | Establish complete inventory; preserve DONE tasks; reconcile 035 placement; resolve or retain 036/037. W0 does not re-execute DONE Tasks or absorb Task 035 delivery. |
| W1 | Integrity parity & model tests | 013, 017 | 2 | Database integrity parity and model/migration verification. |
| W2 | Schema/entity audit & CODAL readiness | 001, 003, 027 | 3 | Schema, Entity/Industry and CODAL readiness evidence. |
| W3 | Report/Period/PIT/atomicity | 002, 004, 008, 010 | 4 | Report identity, period semantics, PIT and ingestion atomicity. |
| W4 | Migration & environment | 005, 011, 012 | 3 | Existing environment evidence and approved migration scope. |
| W5 | BANK standards & semantic mapping | 007, 022, 023 | 3 | BANK reporting standards and metric/mapping semantics. |
| W6 | Shared BANK Template & Excel Adapter | 016, 033 | 2 | Shared Template, adapter readiness and workbook acceptance. |
| W7 | Market/FX/Share standards & ingestion | 009, 021, 025, 035 | 4 | Market/FX/Share contracts, input standards and atomic ingestion. |
| W8 | Canonical end-to-end & exit | 019, 020, 026 | 3 | Integration/downstream verification and final exit assessment. |

## Assignment invariants

1. Every official ID 001–038 is accounted for exactly once as either a DONE carry-forward, an active execution Task, or an unresolved inventory ID.
2. The 12 DONE Tasks are recorded under W0 for inventory coverage only. Their formal status remains DONE; they are not execution work and are not reopened absent owner instruction or proven regression against original Outcome/AC.
3. Task 035 is assigned to W7 for delivery. W0 performs only baseline/placement reconciliation.
4. Task 036 and 037 have no invented titles, Outcomes, ACs or statuses. They remain unresolved until authoritative evidence is found.
5. W1–W8 membership does not imply that all Tasks are ready. Each Wave must complete Discovery and freeze its contract before Delivery.
6. Dependency order and shared mutable resource conflicts must be verified in each Wave Discovery. If evidence shows an unsafe dependency, adjust sequencing/membership through documented reconciliation without changing Task Outcomes/ACs.
7. Wave progress remains NOT BASELINED until every active member Task's complete authoritative AC inventory is reconciled. W0 uses a coverage checklist, not a fabricated AC percentage.
8. Task status and Wave completion are independent. BLOCKED/PARTIAL criteria remain visible and in progress denominators.
9. This plan covers the 38 official Database Configuration Tasks only. Other project task registers retain their own authorities and require a separate wave plan.

## Execution order

Default order: W0 → W1 → W2 → W3 → W4 → W5 → W6 → W7 → W8. A later Wave may begin Discovery or collect owner inputs earlier only when its dependencies permit; Delivery may be parallelized only after explicit shared-resource/dependency review.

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

