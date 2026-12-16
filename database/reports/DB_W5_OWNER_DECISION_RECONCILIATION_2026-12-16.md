# W5 Owner Decision Reconciliation — 2026-12-16

**Status:** Owner policy inputs recorded; W5 acceptance remains NOT BASELINED and Tasks 007/022/023 remain PARTIAL.  
**Authority:** Owner statements in the 2026-12-16 conversation, reconciled against the current Master Working Packet and the existing Parsian evidence chain.  
**Scope:** BANK periodic financial statements and the monetary-unit convention. This record does not approve semantic Metric/Dimension identities or authorize ingestion.

## 1. Owner decisions recorded

The owner explicitly confirmed:

1. BANK periodic / interim financial statements (the 3-, 6-, 9- and 12-month family) follow one shared standard across banks. The fully analyzed Parsian workbook is the reference template for this shared structure; bank identity alone does not create a separate template.
2. The monetary reporting unit used in bank reports is **million Rial**.
3. Remaining technical implementation, source reconciliation, code, tests and documentation are delegated to the engineering workstream. Questions are to be raised only where a genuine owner-level economic or policy decision is missing.

These statements are recorded as owner-provided scope and unit policy. They do not imply approval of every row-level economic identity or of the candidate's production lifecycle state.

## 2. Authoritative current Parsian structural evidence

The current structural evidence chain is tied to:

- Workbook: `excel/parsian_periodic.xlsx`
- SHA-256: `55266751a5ae60666ebce05f1ed4ee1c4df94a4f78fa0c764aa4a0dc4325db85`
- Worksheet: `Recovered_Sheet1`
- Used range: `A1:L411`
- Structural inventory: 17 table nodes, 15 subtable partitions, 94 non-empty header anchors, 60 exact extraction spans, and 459 owned extraction cells.
- Machine-readable structural candidate: `database/reports/parsian_bank_periodic_template_definition_candidate.json`
- Primary current-source evidence: DB-ING-005, DB-ING-006 and DB-ING-007; semantic/temporal evidence: DB-ING-009 through DB-ING-013.

The existing Markdown reports are the primary review artifacts. The XLSX is retained as the fingerprinted source and is not to be re-audited from scratch absent a specific contradiction or a new source revision.

### Provenance boundary

The older `parsian_periodic_report_1.md`, `parsian_periodic_report_2.md`, `parsian_periodic_report_3.md`, annotation draft and structural review are historical audit evidence. Reports 2/3 identify an earlier workbook package hash (`69186f...`); the annotation draft records an intermediate corrected package hash (`95f94e...`). Those are not the current `552667...` package fingerprint. Do not silently attribute every historical OOXML/color/border finding to the current package. Current exact extraction and structural candidate claims must be grounded in DB-ING-005/006/007 and their current-hash-linked JSON artifacts. Historical reports remain useful for explaining prior review decisions and known exclusions.

The three Parsian report files are successive audits/reviews of the same sample workbook, not three independent reporting-period workbooks. They do not satisfy independent-period acceptance.

## 3. Unit policy and exceptions

For BANK periodic reports:

- Monetary amount and balance facts use `million_Rial`.
- This includes foreign-currency-denominated balances when the source reports their value under the workbook's Rial monetary convention; preserve denomination/currency as a separate semantic attribute where evidenced.
- Non-monetary measures retain their actual unit and must not be coerced to million Rial. Existing source examples include EPS in Rial/share, percentage/rate fields, ratios, ownership percentages, capital-adequacy measures and counts/quantities.
- A source unit note and row/field semantics remain authoritative for classifying a particular value as amount, rate, ratio, per-share amount, quantity or other measure.
- The owner decision resolves the BANK monetary scale convention; it does not turn every numeric cell into an amount or approve a canonical Metric.

## 4. Input-family boundary

The shared-template decision applies to `BANK / PERIODIC_FINANCIAL` (interim and annual periodic financial statements). It does not merge that family with one-month bank activity reports. The six-category taxonomy for monthly activity remains a separate standard and must not be applied to 3/6/9/12-month periodic statements.

## 5. Effect on open Tasks and implementation

### Task 007 — DB-DES-002

Resolved by this owner input:
- BANK monetary unit/scale convention: million Rial.
- Shared periodic BANK structural scope: one common reference template rather than a separate template per bank.

Still open:
- Final canonical Metric identities and stable IDs.
- Dimension definitions and controlled values, including economic meaning and aggregation behavior.
- Versioned, scoped SemanticMappingRule/Approval records and complete row/column mappings.
- Reconciliation rules preventing summary/detail, repeated profit, subtotal and component double counting.

The 17 Standard Headers remain structural table identities, not 17 Metrics. The current 459-cell candidate still assigns zero canonical Metric IDs.

### Task 023 — DB-STD-003

Resolved by this owner input:
- One shared BANK periodic standard is intended across banks.
- Million Rial is the monetary reporting unit.

Still open:
- Independent 3-, 9- and 12-month source workbooks or equivalent independently authenticated examples where required by the formal acceptance criteria.
- A later-period workbook accepted end-to-end through the actual Adapter and canonical Writer.
- Any outstanding source-specific restatement bridge, supplementary/multi-level, comprehensive-income defect and institution-identity evidence.
- Final semantic mapping/approval. The three historical Parsian audit reports are not independent samples.

### Task 022 — DB-STD-002

No change is made to the monthly bank activity standard by this decision record. Its economic classification rules and unresolved monthly-specific approvals must be assessed against monthly-activity evidence, not inferred from the periodic Parsian template.

### Tasks 016 and 033 — DB-ING-003 / DB-ING-006

The owner decision establishes the intended shared BANK periodic scope, but it does not itself:
- create or approve a persistent Catalog TemplateVersion;
- create a Catalog Approval;
- convert the 459-cell candidate into executable semantic mappings;
- establish a later-period Adapter→Admission→Writer readback;
- authorize any operational database or migration action.

The current candidate remains `CANDIDATE_ONLY_NOT_APPROVED`. Tasks 016 and 033 remain PARTIAL at the existing formally recorded 4/7 and 6/8 criteria respectively.

## 6. Locked semantic matrix and no-bypass rule

The DB-ING-010 machine-readable 459-cell matrix remains the existing candidate snapshot. DB-ING-011 records a subsequent read-only review of the remaining cells and identifies the D211 misclassification; DB-ING-012 adds a period crosswalk. The report states that an automatic approval review blocked overwriting the candidate JSON. Therefore:

- Do not overwrite or replace the locked matrix through an alternate file, renamed artifact, or bypass.
- Do not report the DB-ING-011 review classifications as persisted in the matrix.
- D211 remains a known candidate-matrix defect until a policy-compliant update route is available.
- No canonical Metric IDs, Dimension approvals, or executable mappings are fabricated by this owner-decision record.

This is an explicit preservation of the approval boundary, not a technical claim that the semantic review is complete.

## 7. Next engineering actions

1. Reconcile all current-hash-linked Markdown/JSON artifacts against the shared-template and million-Rial decisions without rewriting the locked semantic matrix.
2. Inspect and document the existing Template Catalog, matcher, period assignment, Admission and Writer contracts against the shared BANK scope; reuse implemented behavior rather than duplicating it.
3. Build a deterministic, evidence-linked semantic gap register that separates: (a) already evidenced measure/unit/row/temporal facts, (b) canonical Metric/Dimension identity requiring approval, and (c) genuinely missing source evidence.
4. Implement only technical behavior that is fully determined by the approved contracts. Do not invent financial identities or period values.
5. Keep independent-workbook acceptance and persistent owner approval as explicit exit gates. Obtain owner-run test results for any changed code; no tests are claimed by this record.

## 8. Non-actions

No workbook was modified. No candidate JSON was overwritten. No Metric/Dimension catalog or approval was created. No ORM, schema, migration, operational database, ingestion or application runtime was changed or executed. No tests were run as part of this reconciliation.


## 9. Current source-code audit — shared BANK scope

The owner-confirmed shared-template policy is already represented by the current implementation; a parallel catalog or per-bank template path is not needed.

- `src/models/template_catalog.py` permits an industry-scoped template root with `scope_type='INDUSTRY'`, `industry_code='BANK'`, and a controlled report type; company-scoped legacy rows remain a distinct compatibility scope.
- `src/ingestion/excel/template_repository.py` resolves the incoming company's industry, then selects the industry-scoped BANK root. `create_draft()` creates/reuses an industry root with `company_id=None`; it does not create one root per bank.
- `src/ingestion/excel/template_catalog.py`'s in-memory resolver receives the requesting company identity, but the persistent repository materializes the same industry-owned template version for each eligible BANK company.
- `src/ingestion/canonical_writer.py` independently validates that the approved template root is industry-scoped and BANK-compatible while preserving the actual company identity on the report/facts.
- `src/tests/test_template_catalog_repository.py::test_all_bank_companies_resolve_the_same_industry_template_version` directly exercises two BANK company identities resolving to the same industry-owned version.
- Existing owner-run evidence recorded in DB-ING-003 §“Owner-run BANK shared-template regression acceptance” reports 21 repository tests, 27 adapter/matcher/integration tests and 46 catalog/input/DTO tests passing (94 focused tests total; all included in the separately reported 2,287-test full suite). This is historical owner evidence, not a test run performed for this reconciliation.

**Audit result:** the code architecture already matches the shared BANK scope decision. No code change is justified merely to make the template common across banks. The remaining production gate is to register and approve the exact current-hash-linked Parsian definition in the persistent Catalog under the BANK industry scope, then prove a genuinely independent workbook through Adapter → Admission → Writer and readback. The candidate JSON is not an approval record.
