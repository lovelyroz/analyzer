# W2 + W5 — Consolidated owner input package

**Date:** 2026-12-17  
**Waves:** W2 (Tasks 001, 003, 027) and W5 (Tasks 007, 022, 023)  
**Status:** Evidence/decision request only. W2 and W5 remain OPEN; all member Tasks remain PARTIAL.

## Purpose

This package consolidates the remaining owner-only inputs for the coordinated W2/W5 workstream. It avoids repeating already supplied decisions and regression results. Responses and artifacts may be supplied incrementally; incomplete evidence does not imply acceptance.

## Decisions already recorded — do not re-answer

- Company V1 fixed identity fields are company_id, company_name, ticker and industry_id; codal_symbol and fiscal_year_end are retained V1 extras. national_id, status, is_active and created_at are outside the target V1 field set. No physical removal is authorized without consumer/data inventory and a separate migration plan.
- Industry V1 has the seven approved codes BANK, INVESTMENT, PETROCHEMICAL, METALS, CEMENT, FOOD and PHARMACEUTICAL. Industry has no active/status field; seed definitions must be versioned, idempotent and immutable once used.
- Company ticker is globally unique. Migration 9 already creates uq_company_ticker and the partial uq_company_codal_symbol index with duplicate preflight. ORM metadata parity has now been corrected in src/models/entity.py; its new assertion is pending owner test verification.
- BANK periodic/interim statements at 3/6/9/12 months share one structural standard, using the current-hash-linked Parsian workbook as reference. Monetary values are standardized to million Rial; non-monetary units retain their actual units.
- Monthly BANK activity reports remain a separate report family with their approved six-category taxonomy.
- No canonical Metric/Dimension identity, semantic mapping, TemplateVersion approval or ingestion authorization is inferred from candidate material.

## A. Task 003 — Company/Industry catalog and legacy-field evidence

Provide a sanitized, read-only snapshot; do not upload operational database files or sensitive rows.

1. Confirm the seven catalog code/name pairs and the actual count of Industry rows by code, including any unrecognized code.
2. Provide counts only for Company rows with blank/NULL ticker and, if available, duplicate ticker values. Also provide whether the expected unique indexes uq_company_ticker and uq_company_codal_symbol exist on the inspected target.
3. For the legacy fields national_id, status, is_active and created_at, provide row-population counts and identify known readers/writers or API/DTO consumers. For industries.parent_industry_id, provide populated-row count and known consumers.
4. Identify whether the seed script is used only for development/bootstrap or also in deployed environments, and whether any existing catalog name/code drift has been observed.

No row-level personal/company-sensitive values are requested. The installed-schema inventory already supplied under W4 must not be repeated unless the application target scope changes.

**Read-only collection helper now available:** after syncing `master`, run this from the same PowerShell working directory used to launch the application:
```powershell
.\\.venv\\Scripts\\python.exe src\\scripts\\inspect_company_industry_state.py
```
It opens the already-existing configured SQLite file with `mode=ro` and `PRAGMA query_only=ON`, then prints only the approved Industry catalog names and aggregate counts: rows by code/name, unexpected codes, blank/null ticker rows, duplicate ticker/CODAL-symbol groups, legacy-field non-NULL counts, hierarchy population and the two expected index definitions. It does not print company names, ticker values, national IDs or row-level data, and it does not create an output file. Paste the terminal JSON output; separately confirm whether the seed script is used only for development/bootstrap or also in deployed environments. The helper's regression tests have been added but still require owner execution.

## B. Task 027 — Representative Excel/CSV ingestion evidence

Provide one sanitized representative BANK source for the actual supported ingestion path (monthly or periodic), with:

- source identity and revision identity;
- SHA-256 of the exact sanitized file;
- publication datetime and report family;
- expected fiscal/temporal period group(s);
- workbook and worksheet names plus redacted header/row-label geometry;
- the owner-run ingestion result or failure output from the supported entrypoint, including the resulting audit/run identity and high-level admission/readback outcome.

The file may use pseudonymous issuer identity and redacted financial values, but must preserve workbook structure, headers, merged cells, row/column positions, formulas/types and period layout relevant to extraction. The Parsian reference-template workbook is not, by itself, evidence of a real report-ingestion run.

## C. Task 007 — Canonical Metric/Dimension approval

For each candidate to be promoted, provide an explicit approve/reject decision for:

- stable Metric identity/code and display name;
- Dimension identity and allowed values;
- unit and scale (including monetary vs per-share, percentage, ratio and count);
- sign convention and economic nature;
- applicable BANK report family, statement/category and temporal scope;
- version/effective-date policy and reusable reconciliation identity.

Candidate labels and proposed mappings are not canonical IDs. No IDs or executable mappings will be generated from implicit approval.

## D. Task 022 — Monthly BANK semantic decisions

Resolve these cases explicitly, or mark each unresolved (which keeps the affected mapping non-executable):

1. A28/A29: economic nature and whether either is a subtotal, flow, stock or memorandum item.
2. Financial expense: operating vs non-operating classification and any bank-specific treatment.
3. Profit/loss: natural sign convention and whether the same Metric supports dual positive/negative economic meaning.
4. FX: distinguish realized/unrealized FX income from net open position and rate-date/measurement basis.
5. Net movement vs gross activity: confirm which source lines are net changes and which are gross flows/turnover.
6. Source-specific adjustments: identify whether each adjustment is a separate Metric, a Dimension/qualifier, or excluded from canonical mapping.

The existing six-category taxonomy remains unchanged unless an explicit new decision is recorded.

## E. Task 023 — Periodic BANK source and coverage evidence

Provide, where available:

1. Independent authenticated 3-month and 9-month periodic workbooks; 12-month evidence where needed to establish annual coverage. Include exact file SHA-256, issuer identity, publication datetime, report revision/restatement state and redacted worksheet geometry.
2. A corrected Parsian source revision only if the current reference file is superseded or its worksheet geometry is wrong; include the new hash and a concise change description.
3. Restatement Bridge evidence linking initial and amended/restated statements without exposing sensitive row values.
4. An explicit scope decision for supplementary statements and multi-level/nested subtables.
5. A reproducible example of the Comprehensive Income extraction/output defect, with sheet/cell coordinates and expected vs actual structural result.
6. Authenticated Postbank issuer identity/source evidence before any issuer-specific mapping is approved.

The D211 correction and nine temporal resolutions remain report-only until the approved candidate-update route is explicitly authorized. Do not edit the locked machine-readable candidate JSON or bypass its approval gate.

## F. Acceptance-baseline authority (optional governance input)

The current Task records for 001/003/007/022/023 do not provide a complete numbered acceptance denominator. If a formal percentage is required, provide the authoritative numbered AC source or approve a narrowly scoped clarification for the relevant Task. Until then, keep Task/Wave acceptance NOT BASELINED rather than inventing a denominator.

## Verification and safety boundary

- Existing owner-run evidence remains historical evidence for the exact modules/revisions recorded in the W2/W3/W4 reports. Do not rerun overlapping W5 modules solely to create a duplicate W5 total.
- The newly added Company symbol metadata parity assertion is in src/tests/test_stage1_database_architecture.py, already part of W2 Part 1. Owner verification is pending after Sync. The coordinated W2 regression partitions should be run once after the current source batch is ready; no isolated preliminary run is requested.
- No operational database access, backup/restore, migration, SQL/data mutation, workbook mutation or candidate JSON update is authorized by this package.
