# DB-DES-046 — SQLite Capability Support Matrix Evidence Review

**Status:** EVIDENCE REVIEW ONLY — G10 BLOCKED  
**Date:** 2026-12-10  
**Scope:** SQLite runtime capability requirements for the Recovery Verifier object taxonomy defined by DB-DES-039 §14.2–§14.4.  
**Sources:** DB-DES-036, DB-DES-037, DB-DES-038, DB-DES-039, DB-AUD-010, `requirements.txt`, `src/core/database.py`, and `src/migrations/runner.py`.  
**Out of scope:** Runtime probing, opening any database, verifier implementation, backup/restore, migration, schema/data changes, and operational Recovery.

---

## 1. Executive finding

**G10: BLOCKED — NO APPROVED SQLITE CAPABILITY PROFILE OR PINNED TARGET RUNTIME EVIDENCE.**

The source documents establish that object inventory depends on more than a SQLite version string. In particular:

- `PRAGMA table_xinfo` is required to observe generated/hidden columns that `table_info` omits.
- `PRAGMA table_list` is required by the current taxonomy to distinguish ordinary tables, views, virtual tables, and shadow tables. SQLite documents its introduction in 3.37.0.
- `PRAGMA index_xinfo` is required for key/auxiliary index metadata; raw `sqlite_schema.sql` remains necessary for expression and partial-index definitions.
- The verifier must record runtime version/build identity and relevant compile options, then probe actual behavior. A version string alone is not sufficient evidence.
- Missing required capability must not be silently replaced by a weaker PRAGMA or an inferred empty result.

The repository does not pin a SQLite runtime version or define an approved minimum/maximum support range. The previously recorded SQLite 3.45.3 value is owner-reported historical runtime evidence in DB-AUD-010, not a current independently verified verifier-build identity. No database was opened for this review.

## 2. Evidence inventory

| Evidence | Observation | What it proves | Limitation |
|---|---|---|---|
| DB-DES-037 §3 | Identifies `table_xinfo`, `table_list`, `index_list`, `index_xinfo`, and `foreign_key_list` compatibility concerns | Required introspection surface and fail-closed intent | Does not approve a project support range |
| DB-DES-037 §8 | Explicitly leaves the verifier's exact SQLite support range unresolved | G10 is an outstanding decision | No capability profile or runtime matrix |
| DB-DES-039 §14.2–§14.4 | Requires virtual/shadow taxonomy, table-list evidence where available, full column/index metadata, and raw DDL retention | Object taxonomy and evidence fields | No approved runtime/build profile |
| DB-DES-039 §14.11 | Defines G10 as SQLite capability support and missing-feature behavior | Gate scope | No closure evidence |
| DB-AUD-010 §1, §9 | Records SQLite 3.45.3 as owner-supplied runtime observation | A historical reported runtime value | Not independently verified here; does not establish the verifier's runtime |
| `requirements.txt` | Lists SQLAlchemy and pytest without versions; no SQLite runtime pin is present | Python dependencies are not fully pinned in this file | Does not identify the Python distribution or linked SQLite library |
| `src/core/database.py` | Creates a SQLAlchemy engine using the standard SQLite URL and no explicit SQLite runtime pin | Application uses SQLite through its Python/SQLAlchemy stack | Does not identify the linked SQLite version/build |
| `src/migrations/runner.py` | Imports Python `sqlite3` and uses SQLAlchemy connections | Source-level dependency on the Python SQLite stack | Does not prove the Recovery Verifier's future runtime/build |

No source evidence found in this review establishes a current verifier binary, SQLite source ID, compile-option set, or a supported deployment matrix.

## 3. Capability matrix

The following is an evidence/decision matrix, not an approved support policy.

| Capability ID | Required evidence / probe | Why it matters | Missing/unsupported behavior |
|---|---|---|---|
| SQLITE-IDENTITY-01 | `sqlite_version()`, `sqlite_source_id()`, Python sqlite module/runtime identity where applicable | Identifies the actual library/build used by the connection | BLOCKED; never infer from package or OS version |
| SQLITE-BUILD-02 | Raw `PRAGMA compile_options` output, preserving absence/errors | Build options can alter available behavior | Record unknown; do not claim an unobserved option |
| SQLITE-SCHEMA-03 | Read-only query of `sqlite_schema` (or compatibility name only if explicitly qualified) retaining raw SQL and all supported object rows | Base catalog evidence for tables/indexes/triggers/views/virtual declarations | Incomplete catalog read => BLOCKED/INDETERMINATE |
| SQLITE-TABLE-XINFO-04 | Execute `PRAGMA table_xinfo` against each supported table/view; validate expected result columns and row semantics | Includes generated and hidden columns omitted by `table_info` | No silent fallback to `table_info`; capture incomplete and no EXACT_MATCH |
| SQLITE-TABLE-LIST-05 | Execute `PRAGMA table_list`; validate type values and required output columns | Distinguishes table/view/virtual/shadow and exposes STRICT/WITHOUT ROWID metadata | Without it, virtual/shadow classification is not complete; INDETERMINATE and no EXACT_MATCH |
| SQLITE-INDEX-LIST-06 | Execute `PRAGMA index_list`; validate uniqueness, origin and partial-index metadata | Finds index inventory and partial status | Missing/unknown columns => index inventory incomplete |
| SQLITE-INDEX-XINFO-07 | Execute `PRAGMA index_xinfo`; validate sequence, cid, name, desc, collation and key fields | Captures key versus auxiliary terms and expression/rowid markers | No downgrade to `index_info`; incomplete index fingerprint |
| SQLITE-FOREIGN-KEY-08 | Execute `PRAGMA foreign_key_list` for every relevant table and retain id/seq ordering | Captures FK grouping, columns and actions | Missing/ambiguous rows => FK inventory incomplete |
| SQLITE-INTEGRITY-09 | Execute only the versioned allowlisted `integrity_check` and `foreign_key_check` checks | Independent integrity evidence | Unsupported/error/unknown result is not PASS |
| SQLITE-READONLY-10 | Verify read-only open semantics, source isolation and no read-write fallback; record WAL/SHM set evidence separately | Prevents mutation and false snapshot assumptions | Any fallback or unclassified sidecar state => BLOCKED |
| SQLITE-PRAGMA-11 | Fixed, versioned allowlist; validate result shape, not merely absence of SQL error | Unknown PRAGMAs can be silently ignored; some PRAGMAs mutate state | Unrecognized or unexpected output => capability failure |
| SQLITE-MODULE-12 | Do not load extensions; record virtual module declarations and trusted registration evidence separately | Module callbacks can have side effects | Untrusted module => catalog-only evidence; no virtual-table data query or EXACT_MATCH |

### Version facts established by SQLite documentation

- `PRAGMA table_xinfo` was added in SQLite 3.26.0 (2018-12-01).
- `PRAGMA table_list` first appeared in SQLite 3.37.0 (2021-11-27).
- `PRAGMA index_xinfo` exposes both key and auxiliary index columns; the current reviewed documentation does not establish a minimum version in the cited material. The implementation must probe it rather than invent a threshold.
- SQLite documents that `table_list` may gain additional output columns in future versions. A verifier should validate required columns and tolerate/record additive columns only under a versioned compatibility rule; exact column-count equality is not a safe forward-compatibility test.

## 4. Version-cohort implications (not an approved support policy)

| Runtime cohort | Evidence-based implication | Verifier outcome under current taxonomy |
|---|---|---|
| Earlier than 3.26.0 | `table_xinfo` unavailable | Cannot produce complete column inventory; no EXACT_MATCH |
| 3.26.0 through 3.36.x | `table_xinfo` available; `table_list` not yet available | Cannot reliably classify virtual/shadow tables through the required table-list capability; INDETERMINATE unless a separately approved alternative evidence path is defined |
| 3.37.0 and later | Both `table_xinfo` and `table_list` are available by version history | Candidate baseline only; still requires live behavior probes, build identity, expected result-shape validation, parser/module/backup gates, and the other independent gates |

The 3.37.0 cohort is a technically defensible candidate for a future minimum version if full virtual/shadow taxonomy is mandatory. It is **not approved here**. A support policy may instead define older runtimes as diagnostic-only, but must not allow them to produce EXACT_MATCH where required evidence is absent.

## 5. Required capability-probe semantics

A future versioned capability profile must define, for every capability:

1. Stable `capability_id` and profile version.
2. Exact probe statement from a fixed internal allowlist; no artifact-supplied SQL.
3. Required output column names and types, including the treatment of additive future columns.
4. Expected success, empty-result, unsupported-PRAGMA, and malformed-output distinctions.
5. Required scope (connection, database schema, table, index, or build).
6. Whether absence is fatal, diagnostic-only, or permitted only for a specifically declared object-free case.
7. Stable diagnostic code and resulting phase status.
8. Synthetic fixture vectors for supported and unsupported capability cases.

A PRAGMA that returns no rows is not automatically proof that the feature is supported and the database contains no matching objects. The verifier must distinguish successful execution with valid result shape from an unsupported PRAGMA that SQLite silently ignores.

## 6. Read-only and WAL constraints remain independent

The capability profile does not close G5. A successful `mode=ro` open is not proof that no sidecar is created or that a WAL snapshot is consistent. The profile must not enable `immutable=1` as a generic fallback. Backup method, WAL/SHM roles, snapshot consistency and restore qualification remain governed by the independent G5 registry.

Similarly, a successful `table_list` probe does not establish virtual-module trust (G3), parser completeness (G4), lineage correctness (G1), or data-invariant coverage (G2).

## 7. G10 closure criteria

G10 can be reconsidered only after all of the following exist:

1. Owner-approved minimum/maximum SQLite runtime support policy, with explicit diagnostic-only versus EXACT_MATCH eligibility.
2. Versioned capability profile covering all capabilities in §3, including exact probe/result schemas and stable failure semantics.
3. Explicit policy for SQLite builds with missing or altered compile options; no compile option may be assumed without evidence.
4. Runtime provenance for the actual verifier build: SQLite version, source ID, Python/driver identity where relevant, compile options and build fingerprint.
5. Positive and negative synthetic vectors for each required PRAGMA, including unsupported/ignored PRAGMA, missing output column, unexpected/additive output column, empty catalog, generated/hidden columns, virtual/shadow classification and index auxiliary/expression cases.
6. Evidence that unsupported capabilities never degrade into a complete-looking inventory or EXACT_MATCH.
7. Cross-version test evidence for every approved support cohort, executed by the owner/authorized environment and recorded with exact runtime identity.

Until then, no minimum version, compile-option allowlist, capability profile, or supported build is approved.

## 8. Decision and project impact

- **G10: BLOCKED — APPROVED SUPPORT RANGE, VERSIONED CAPABILITY PROFILE AND CURRENT RUNTIME/BUILD PROVENANCE MISSING.**
- The owner-reported SQLite 3.45.3 observation remains historical context only; it does not close G10.
- The current repo dependency declarations do not pin SQLite or Python runtime versions.
- No fallback to `table_info`, `index_info`, inferred empty results, or version-string-only acceptance is approved.
- G10 remains independent of G1–G9. Passing G10 would not close any other gate.

## 9. Change and safety record

- This document is an evidence review and closure checklist only.
- No source code, validator, capability profile, schema, test, fixture, migration, ORM, database, history, or data was changed.
- No Python command, test, script, application, SQLite connection, or database operation was run.
- No operational database was opened or inspected.
- Stage 7, `reply.md`, and `zErrors.md` were not changed.
- No Database Task was closed and no Dashboard percentage was changed by this evidence review.

## 10. References

- SQLite PRAGMA documentation: https://www.sqlite.org/pragma.html
- SQLite 3.26.0 release history: https://www.sqlite.org/changes.html
- DB-DES-037 §3, §8; DB-DES-039 §14.2–§14.4 and §14.11.
