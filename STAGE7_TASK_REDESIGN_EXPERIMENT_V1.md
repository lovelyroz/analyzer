# Stage 7 Task Redesign Experiment — V1

> **EXPERIMENTAL — NOT AUTHORITATIVE.** This document does not modify, replace, or reinterpret the official Stage 7 Master Working Packet. `STAGE7_MASTER_WORKING_PACKET.md` remains the sole authority for task identity, status, dependencies, acceptance, ordering, and progress.

Date: 2026-12-12

## 1. Purpose

Test the outcome-first task design and rolling work-log process used in the Database track, without changing the official Stage 7 task list or dashboard.

The experiment asks whether a task can be understood and executed from a bounded outcome, explicit acceptance evidence, dependencies, and constraints—without turning the task itself into a long sequence of operational instructions or repeatedly re-reading the entire project history.

## 2. Pilot selection

**Pilot: 029 · S7-T007 — Parameter Registry / temporal evidence / historical valuation provenance**

Official status remains **PARTIAL (3/8, 38%)** as recorded in the Master Packet. The three already-closed criteria and five remaining criteria are not changed by this experiment.

Task 029 is a useful stress test because its remaining scope currently combines several technically related but independently evidenced outcomes. It is therefore suitable for testing whether outcome-first design exposes task-boundary problems rather than merely shortening wording.

## 3. Existing outcome problem

The current residual scope groups these five distinct evidence obligations:

1. Runtime validation of effective-date evidence and anti-backdating.
2. Immutable model-versioning for material parameter changes.
3. Authentic historical parameter vintages.
4. Calibration/validation evidence.
5. Temporal provenance, validation, and linkage for Benchmark P/E.

These are related by point-in-time integrity, but they do not necessarily share one implementation boundary, evidence source, or completion event. For example, a runtime evidence validator can be independently implemented and tested while authentic historical vintages or calibration evidence remain unavailable. Benchmark P/E provenance also depends on separate source and temporal-linkage evidence.

The current task is consequently at risk of remaining PARTIAL for a long period even after some independently useful outcomes become complete. This is a task-design issue, not evidence that the official task is incorrectly tracked.

## 4. Proposed outcome model (experimental only)

Proposed parent outcome:

**A valuation input may claim historical validity only when its identity, effective-time evidence, immutable version, and source lineage are independently verifiable; otherwise the system fails closed and reports the exact evidence gap.**

For execution and evidence tracking, decompose the remaining work into these candidate outcomes:

| Candidate | Independently verifiable outcome | Primary acceptance evidence | Known dependency / blocker |
|---|---|---|---|
| 029-A — Effective-date evidence enforcement | Runtime accepts a dated parameter version only under an approved, traceable evidence contract; otherwise it fails closed. | Approved contract reference; runtime validation; positive/negative, boundary, ambiguity, and anti-backdating tests using authentic evidence. | Owner-approved evidence contract is absent. Do not invent its fields or semantics. |
| 029-B — Material parameter versioning | Every material parameter/model change is represented by an immutable, traceable version identity. | Version identity rules; immutable implementation; tests for mutation, identity reuse, and version transitions. | Exact material-change and persistence/registry authority must already be defined; do not invent policy. |
| 029-C — Historical parameter vintages | Required historical parameter vintages are available with authentic lineage and can be selected only under the approved temporal contract. | Authentic vintage records, source lineage, and selection tests. | Authentic historical records and approved evidence contract are not currently established. |
| 029-D — Calibration and validation evidence | Calibration/validation claims are backed by reproducible, version-linked evidence rather than unsupported metadata. | Approved methodology, source dataset identity, reproducible evidence artifacts, and version linkage. | Approved methodology and authentic evidence must be supplied; do not fabricate them. |
| 029-E — Benchmark P/E provenance | Each benchmark observation used by valuation is traceably linked to company/peer identity, observation period, source, publication/availability evidence, and applicable cutoff. | Source-linked observations, temporal validation, linkage tests, and rejection of unproven numeric sequences. | Depends on approved source/temporal rules and relevant EPS/market-data contracts, including Tasks 023/024/052 where specified by the Master Packet. |

This is a candidate decomposition, not a proposal to create five new official Task IDs immediately. Before any official split, ChatGPT must reconcile the mapping against the complete Master Packet, dependency graph, existing task numbering, and acceptance rules. Existing Task 029 identity/status must not be silently changed.

## 5. Prompt-generation contract

A prompt generated from an outcome should contain only:

1. **Outcome:** one independently useful result.
2. **Acceptance evidence:** observable conditions proving that outcome.
3. **Dependencies:** only authoritative contracts, data, or decisions necessary to achieve it.
4. **Allowed scope:** exact initial files and bounded additional-file inspection rules.
5. **Constraints:** safety, architecture, ownership, and prohibited actions.
6. **Handoff:** changed files, evidence, unresolved blockers, and exact owner test commands.

Implementation steps belong in the prompt only when needed to bound risk or clarify sequencing. A task definition must not become a checklist of every file operation. The prompt should permit the agent to choose the technical implementation within the approved architecture.

## 6. Rolling work-log contract

`STAGE7_WORK_LOG.md` is an informational chronological record, not a second Master Packet.

Each meaningful operation records:
- date and batch/prompt identifier;
- official Task ID(s) touched;
- intended outcome;
- files inspected and why;
- files changed;
- concrete result and evidence;
- owner-reported test results separately from agent actions;
- unresolved blocker / owner decision;
- proposed Master Packet reconciliation (if any).

The work log must not assign official status, alter criterion percentages, or declare a Task DONE. After a coherent batch, ChatGPT reviews the evidence and deliberately reconciles accepted changes into the Master Packet. Only after reconciliation may the active log be archived and reset. No unreconciled entry may be discarded.

## 7. Test plan for this experiment

This is a workflow experiment, not a code test suite. It is considered successful only after one real Stage 7 agent batch is processed using the new workflow and all of the following are true:

1. The agent receives one bounded outcome and explicit acceptance evidence.
2. The agent completes useful work or identifies a concrete authoritative blocker—not merely a broad audit.
3. Every meaningful operation is recorded in `STAGE7_WORK_LOG.md`.
4. The handoff identifies exact changed files, evidence, and owner test commands.
5. Agent-reported work is distinguished from owner-run test results.
6. ChatGPT can reconcile the verified evidence into the Master Packet without re-reading unrelated history.
7. No official Task status changes without sufficient evidence and explicit ChatGPT reconciliation.

If the pilot cannot be completed because an owner decision or authoritative contract is missing, the experiment can still validate the reporting and blocker-tracking workflow, but it must be recorded as a **partial workflow test**, not a successful implementation test.

## 8. Promotion and rollback

- This experiment does not authorize edits to `STAGE7_MASTER_WORKING_PACKET.md`.
- No official Task is split, renumbered, reprioritized, or re-statused by this document.
- After one pilot batch, evaluate task clarity, prompt size, number of repeated file inspections, evidence traceability, and reconciliation effort.
- If the model works, ChatGPT may prepare a deliberate Master Packet amendment. If it does not, retain the official packet and revise or abandon this experiment.
