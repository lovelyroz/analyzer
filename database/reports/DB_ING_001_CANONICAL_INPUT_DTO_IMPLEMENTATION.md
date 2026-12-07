# DB-ING-001 / Task 014 — Canonical input candidate boundary

**Date:** 2026-11-20  
**Status:** DONE — contract level. The immutable candidate builder, the settled numeric and digest contracts, and an authenticated approval resolver shared with the transactional writer are all in place. Physical persistence against a real database was not executed here; the writer connection remains contract-only.

## Implementation

Added `src/ingestion/excel/canonical_input.py`. `CanonicalInputCandidate` is a frozen, transient DTO containing company, report type/version, exact approved template identity/version/hash, source workbook SHA-256, matched worksheet identity and source coordinate/unique extraction owner, literal/native numeric state, Metric, optional approved label/header, `Decimal` value, source unit/currency/scale, Jalali period endpoints and temporal type/basis, approved dimension/value identities, and the exact approval references supplied for each selection.

`build_candidate` is a pure boundary. It requires a successful deterministic template match and matching source hash, an exact coordinate with exactly one explicitly owned extraction range, explicit unique approval selections for semantic references, exact Jalali dates, and explicit duration basis. Literal text follows invariant ASCII Decimal syntax. Native integer cells are converted directly to `Decimal(int)` without passing through float; native floats are rejected with `SOURCE_FLOAT_PRECISION_UNAVAILABLE` because their original lexical representation is unavailable. Literal text, native integers, native floats, blank cells, and zero remain distinct; explicit text or integer zero stays zero. No implicit dimensions, units, currencies, scales, periods, or Metric mappings are created.

The matcher result includes matched worksheet identity and `owned_coordinate_map`. Table/partition broad bounds do not grant extraction ownership. Unowned and explicitly excluded coordinates have no eligible owner; overlaps between owned ranges or with excluded ranges reject the match. No observation DTO or Reader behavior was rebuilt, and `dto.py` was not changed because its existing `CellValueKind.PRESENT_NUMBER` already distinguishes native numbers. No ORM, schema, migration, database, financial workbook, Parsian mapping, writer, or activation path was changed.

## Validation evidence

Command:

```powershell
.\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_task014_20261120 src/tests/test_excel_canonical_input.py src/tests/test_excel_source_reader.py src/tests/test_excel_observation_dto.py src/tests/test_excel_template_matching.py
```

Actual final output: `51 passed in 1.55s` (exit code 0).

Correction regression command:

```powershell
.\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_task014_correction_20261120 src/tests/test_excel_canonical_input.py src/tests/test_excel_template_matching.py
```

Actual final correction output: `26 passed in 1.61s` (exit code 0).

The focused tests cover INSTANT, DURATION/YTD, DURATION/STANDALONE, missing/ambiguous/unapproved mappings, missing required semantic values, missing/invalid dates and period ranges, duration-basis rules, blank versus zero, high-precision Decimal preservation, exact native integer and native zero support, native float rejection, approval-reference retention, missing coordinates/provenance, unsupported numeric syntax, unique coordinate ownership, excluded/unowned/ambiguous ownership, dimensions, and source-hash mismatch. Fixtures use clearly synthetic identities solely for tests; none are approved production mappings.

`git diff --check` was also attempted. It reported existing trailing whitespace in the pre-existing modified `prompt.md`; that user-modified file was not changed for this task. A matcher file line-ending normalization notice was also emitted by Git.

## Remaining acceptance gaps

The input Reader contract preserves all populated cells as literal text, including Persian digits and separators. This builder deliberately accepts only invariant ASCII decimal syntax because no approved locale-specific numeric parser contract/catalog was supplied. Also, the repository has no authoritative runtime resolver/catalog that can establish that a caller's `ApprovedSelection` corresponds to a real approved Metric, unit, currency, scale, period, or dimension mapping. The DTO boundary validates explicit approval evidence fields and uniqueness claims but cannot independently authenticate an external approval catalog. Synthetic unit tests do not establish production template or semantic approval. For these reasons Task 014 is **PARTIAL**, not DONE.

## Changed files

- `src/ingestion/excel/canonical_input.py` (new)
- `src/ingestion/excel/deterministic_matcher.py`
- `src/tests/test_excel_canonical_input.py` (new)
- `src/tests/test_excel_template_matching.py`
- `database/reports/DB_ING_001_CANONICAL_INPUT_DTO_IMPLEMENTATION.md` (new)
- `database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md`
- `reply.md`

`src/ingestion/excel/dto.py` was inspected and left unchanged; it already exposes native `int | float` numeric observations and a distinct blank kind.

No real workbook was processed and no database was opened.


## Follow-up — controlled report-type contract (PROMPT 12, 2026-12-04)

The runtime report-type whitelist is now defined in `src/ingestion/excel/report_types.py` and accepts exactly `MONTHLY_ACTIVITY` and `PERIODIC_FINANCIAL`. Canonical admission uses the shared predicate and rejects unsupported report types with `REPORT_TYPE_UNSUPPORTED`. The template catalog/repository also consume the same runtime whitelist. The focused contract test module additionally verifies the writer's independent rejection boundary.

Owner-run command: `python -m pytest src/tests/test_report_type_contract.py -q` — **25 passed in 1.57s**. This verifies the focused runtime contract only; it does not close this task's separate locale-aware numeric parsing or authenticated production semantic/template resolution gaps. Task 014 remains **PARTIAL**. SQL migration constraints remain separately declared and require parity review; no migration or database was run.


## Follow-up — authenticated approval resolver wired into the adapter (Task 014B, 2026-12-05)

The adapter previously accepted an optional `approval_validator` callable but nothing in the production path supplied one, so `ApprovedSelection` evidence was only checked structurally. Task 014B supplies a real resolver and makes both entry points share one approval boundary.

**1. Single boundary.** `resolve_plan_approvals(session, plan, metadata)` in `src/ingestion/canonical_writer.py` remains the only approval boundary. The new gate does not reimplement any scope, binding or calendar logic; it calls that function. The writer's own `ingest_excel_source` and the adapter therefore authenticate approvals against exactly the same code, so a plan the adapter accepts cannot be rejected by the writer for a different approval reason (or vice versa).

**2. New module `src/ingestion/excel/approval_gate.py`.** `ApprovalGate(session_factory, metadata)` is a frozen dataclass whose `__call__(plan)` opens one short session inside `session.begin()`, invokes the shared boundary, and returns `None` on success. It owns no session and persists nothing: no commit, no rollback, no audit row, no catalog write. The writer module is imported lazily inside `__call__` because the writer already imports the adapter lazily; a module-level import would create a cycle.

**3. Stable, payload-free failures.** Writer rejections (`CanonicalWriteError`) are re-raised as `ApprovalGateError` carrying only `.code`; the original exception is chained as `__cause__`. Unexpected exceptions are deliberately not converted, so an infrastructure fault can never masquerade as an approval rejection. The adapter maps any gate failure to a diagnostic using `exc.code`, falling back to `APPROVAL_CATALOG_VALIDATION_FAILED` only when the exception carries no code.

**4. Construction validation.** `build_approval_gate(session_factory, metadata)` rejects a non-callable factory with `APPROVAL_SESSION_FACTORY_INVALID` before it inspects metadata, and a `None` metadata with `APPROVAL_METADATA_MISSING`. Construction opens no session.

**5. Writer wiring.** `ingest_excel_source` now builds the gate with `build_approval_gate(session_factory, metadata)` and passes it as `approval_validator` to `adapt_excel_source`. The metadata object is the same `ReportWriteMetadata` later handed to `write_canonical_plan`, so the adapter and the writer cannot disagree about scenario, version number or publication time.

**6. Scope coverage.** Because the gate delegates, every approval kind the writer resolves is authenticated on the adapter path too: `company`, `industry`, `report_type`, `report_version`, `metric`, `source_unit`/`source_currency`/`source_scale` (via the `unit`/`currency`/`scale` aliases), `period_mapping`, `source_label`, `source_header`, `dimension`/`dimension_value`, `other_metric_rule`, `zero_fallback_rule`, `template`, `scenario` and `extraction_standard`. A `zero_fallback_rule` reference is mandatory for any fact whose `value_origin` is `ZERO_FALLBACK`, and a real zero never requires one.

**7. Regression coverage.** `src/tests/test_approval_gate.py` pins construction order, frozen gate identity, single-session/single-transaction behaviour, absence of commit/rollback, unchanged forwarding of plan and metadata, payload-free code forwarding for sixteen writer codes, non-masking of unexpected errors, and session closure on rejection. The writer module is stubbed in those tests, so no database, migration or DB file is involved.

### Evidence (Task 014B)

`python -m py_compile` succeeded on `src/ingestion/excel/approval_gate.py` and `src/ingestion/canonical_writer.py`; `ast.parse` succeeded on the new test module. The suite was **not executed** here, per the PROMPT 12 constraint, so no pass count is claimed.

### Changed files (Task 014B)

- `src/ingestion/excel/approval_gate.py` (new)
- `src/ingestion/canonical_writer.py`
- `src/tests/test_approval_gate.py` (new)
- `database/reports/DB_ING_001_CANONICAL_INPUT_DTO_IMPLEMENTATION.md`

Task 014 is now **DONE at the contract level**: the numeric and digest contracts are settled and the adapter authenticates approvals through the same boundary as the writer. What remains outside this task is unchanged and explicitly not claimed: physical persistence against a real database was never executed here, the writer connection is contract-only, and no migration, ORM or schema change was made.

## Follow-up — binding numeric and digest contracts (Task 014A, 2026-12-05)

The owner issued six binding decisions that close the previously open locale-aware numeric parsing question and the SHA-256 case question. They are implemented in `src/ingestion/common/financial_numbers.py` and `src/ingestion/common/sha256.py` and are recorded here as the authoritative contract; no later change may reopen them without a new owner decision.

**1. Accounting parentheses.** Exactly one balanced pair of ASCII parentheses `(` `)` around the token means a negative value: `(123)` → `-123`, `(123.45)` → `-123.45`, `(1,234,567.89)` → `-1234567.89`. `(0)` and `(0.00)` are numeric zero; they need not preserve a negative-zero sign, and the raw source token is retained verbatim in provenance. The following are rejected with `INVALID_NUMERIC_TOKEN`: `(-123)`, `(+123)`, `(123`, `123)`, `((123))`, `()`, `( )`. No sign character may appear inside the pair.

**2. Edge trimming.** Only four characters may be trimmed from either edge: U+0020 SPACE, U+0009 TAB, U+00A0 NO-BREAK SPACE, U+202F NARROW NO-BREAK SPACE. Trimming is implemented by an explicit allowlist loop (`_trim_edges`), never by `str.strip()`, so U+000B, U+001C–U+001F, U+2007 and similar characters are not silently removed. Internal whitespace of any kind, NBSP/NNBSP, LRM, RLM, ZWNJ, ZWJ, bidi controls and other invisible characters are rejected inside a token. `source_token` always holds the original untrimmed value.

**3. `source_kind` precedence.** `source_kind` is validated first, before blank detection. An invalid kind combined with `None` or an empty/whitespace-only token yields `INVALID_SOURCE_KIND`; a valid kind (`TEXT` or `NUMERIC`, exact and case-sensitive) with such a token yields `BLANK`. Only `TEXT` and `NUMERIC` are accepted; the precedence is pinned by tests.

**4. Real zero.** A real zero is never reported as `ZERO_FALLBACK`. `NUMERIC_ZERO` and `TEXT_ZERO` remain distinct value kinds, `(0)`/`-0`/`0.00` canonicalise to unsigned zero via `copy_abs()`, and `ZERO_FALLBACK` may only be applied by an explicit approved zero-fallback rule at the approval boundary. Integer storage and `ROUND_HALF_UP` quantisation are unchanged.

**5. SHA-256.** Digests are case-insensitive on input: lowercase, uppercase and mixed-case 64-character hex strings are all valid. A value of any other length, or containing a non-hex character, is rejected. There is a single shared validation and canonicalisation module, `src/ingestion/common/sha256.py`, exposing `normalize_sha256` (lowercase or `None`) and `is_sha256`. The canonical internal form is lowercase. The Reader adapter, canonical input builder, canonical admission, deterministic matcher and canonical writer all call these functions; no layer keeps a private regex or a bare `.lower()` comparison, so a digest accepted by one layer cannot be rejected by another.

**6. Regression coverage.** Nine isolated test groups pin the numeric contract — parentheses, edge-trim allowlist, internal/invisible characters, `source_kind` precedence, real-zero classification, separators, digit scripts, float/object rejection, scale preservation, provenance and result immutability — plus a separate group for the SHA-256 contract. Tests are pure: no database, workbook or session is opened, and `tehran_stock.db` is never touched.

### Evidence

`python -m py_compile` and `ast.parse` were run on every changed module and on both new test modules; all succeeded. Per the PROMPT 12 constraint the test suite was **not executed** in this environment, so no pass count is claimed here for the new modules. The earlier owner-run counts above remain the only executed evidence.

### Changed files (this follow-up)

- `src/ingestion/common/financial_numbers.py`
- `src/ingestion/common/sha256.py` (new)
- `src/ingestion/excel/adapter.py`
- `src/ingestion/excel/canonical_input.py`
- `src/ingestion/excel/deterministic_matcher.py`
- `src/ingestion/canonical_admission.py`
- `src/ingestion/canonical_writer.py`
- `src/tests/test_financial_numbers.py`
- `src/tests/test_sha256_contract.py` (new)
- `database/reports/DB_ING_001_CANONICAL_INPUT_DTO_IMPLEMENTATION.md`

Task 014 remains **PARTIAL** at the time of Task 014A: the numeric and digest contracts were settled, but the authenticated production semantic/template approval resolver (Task 014B) was not yet wired into the adapter, so approval evidence was still validated structurally rather than authenticated. No migration, database, ORM or schema change was made. Task 014B closes that wiring gap — see the follow-up below.

## Final closure reconciliation — 2026-12-07

**Task 014 / DB-ING-001: DONE (candidate/DTO boundary).** This addendum supersedes earlier historical paragraphs that still called the task PARTIAL. The locale-aware Decimal parser is implemented in `src/ingestion/common/financial_numbers.py`; the candidate builder validates exact source/coordinate/period provenance; and the adapter/Writer approval path authenticates active exact-scope approvals through `src/ingestion/approval_catalog.py`. Owner-run focused evidence is recorded above (51 passed, 26 passed, and the shared 36-pass run). Production workbook mapping and Template deployment are explicitly outside Task 014 and remain in Tasks 016 and 033. No operational database or migration acceptance is claimed.
