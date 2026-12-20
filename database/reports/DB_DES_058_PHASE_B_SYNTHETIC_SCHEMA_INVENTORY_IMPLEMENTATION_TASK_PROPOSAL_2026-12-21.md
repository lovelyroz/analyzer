# DB-DES-058 — Phase B Synthetic Schema Inventory Implementation Task Proposal

تاریخ: 2026-12-21  
وضعیت: PROPOSAL ONLY — NOT REGISTERED, NOT AUTHORIZED, NO IMPLEMENTATION  
پیشنهاد شناسه موقت: DB-IMPL-PHASEB-SYNTHETIC-001 (شناسه رسمی نیست)  
دامنه پیشنهادی: ساخت هستهٔ schema/catalog inventory فقط روی SQLite synthetic fixtures  
مراجع حاکم: DB-DES-034، DB-DES-036، DB-DES-037، DB-DES-038، DB-DES-039، DB-DES-041، DB-DES-042، DB-DES-043، DB-DES-046، DB-DES-047، DB-DES-057

## 1. تصمیم موردنیاز مالک

این سند صرفاً پیشنهاد یک Task مستقل است. هیچ Task رسمی به Master Packet یا Task Checklist اضافه نشده و هیچ مجوز کدنویسی، تست، اجرای verifier یا دسترسی به snapshot واقعی صادر نشده است.

برای آغاز implementation باید مالک صریحاً این scope را تأیید کند:
- implementation فقط روی synthetic/in-memory/disposable SQLite fixtures؛
- ممنوعیت بازکردن operational DB، backup واقعی، snapshot واقعی یا فایل‌های WAL/SHM پروژه؛
- ممنوعیت filesystem discovery خارج از مسیر fixtureهای ایجادشده توسط تست؛
- ممنوعیت migration، DDL/DML روی هر DB پروژه، restore، recovery و operation dispatch؛
- خروجی ابزار prototype/incomplete است و حق صدور Phase B EXACT_MATCH یا project snapshot acceptance را ندارد.

اگر این scope تأیید نشود، کار در وضعیت design-only می‌ماند.

## 2. Outcome پیشنهادی

تحویل یک کتابخانه و CLI آزمایشی versioned که بتواند روی fixtureهای SQLite ایجادشده توسط تست:
1. runtime identity/capability probes را ثبت کند؛
2. catalog objects و raw DDL را به‌صورت deterministic جمع‌آوری کند؛
3. table/column/index/FK metadata را با PRAGMAهای allowlist شده ثبت کند؛
4. integrity_check و foreign_key_check را جداگانه اجرا و parse کند؛
5. snapshot byte/hash stability را فقط در fixture controlled environment بسنجد؛
6. هر capability یا object taxonomy پشتیبانی‌نشده را fail-closed گزارش کند؛
7. خروجی canonical JSON گزارش را با schema نسخه‌دار تولید کند؛
8. هیچ‌گاه به علت نبود قابلیت، خروجی ناقص را EXACT_MATCH/VALID اعلام نکند.

این Outcome به معنی تکمیل Phase B یا G1–G10 نیست و صرفاً foundation آزمایشی برای بررسی رفتار verifier است.

## 3. Explicit exclusions

- هیچ دسترسی به `D:\winprojects\analyzer\tehran_stock.db` یا `tehran_stock_backup.db`؛
- هیچ snapshot یا backup واقعی پروژه؛
- هیچ production/operational DB path discovery؛
- هیچ data invariant query از DB-DES-041؛ G2 همچنان unresolved است؛
- هیچ virtual table content query و هیچ extension/module loading؛ G3 همچنان unresolved است؛
- هیچ full SQLite DDL parser/canonicalizer یا ادعای semantic equivalence؛ G4 همچنان unresolved است؛
- هیچ backup/WAL provenance qualification؛ G5 همچنان unresolved است؛
- هیچ Authorization trust, signature, revocation, trusted-time یا expiry validation؛ G6/G7 unresolved؛
- هیچ composite scope digest policy approval؛ G8 unresolved؛
- هیچ production resource-limit policy؛ G9 unresolved؛
- هیچ approved supported SQLite runtime range؛ G10 unresolved؛
- هیچ migration runner، restore, recovery یا database write روی پروژه؛
- هیچ ادعای Phase B READY یا Operational Recovery authorization.

## 4. Proposed work packages and acceptance criteria

| WP | Deliverable | Acceptance evidence |
|---|---|---|
| WP1 — Capability profile prototype | versioned profile of required SQLite probes, runtime version/source ID, compile options and output-shape validation | synthetic tests for supported runtime, missing/ignored PRAGMA, missing required output column, additive output column, malformed output |
| WP2 — Read-only connection boundary | isolated fixture-only connection factory; explicit read-only behavior; no read-write fallback; no extension loading | tests assert URI/mode, connection flags, extension loading disabled, read-only mutation rejected, failure remains BLOCKED |
| WP3 — Catalog inventory | raw sqlite_schema rows with deterministic ordering; preserve raw SQL; classify table/index/trigger/view and virtual declaration | fixtures cover ordinary table, view, index, trigger, partial/expression index, WITHOUT ROWID, STRICT, generated/hidden columns |
| WP4 — Table/index/FK introspection | table_list/table_xinfo/index_list/index_xinfo/foreign_key_list result schemas and capability checks | fixtures assert PK order, generated columns, partial predicates, expression terms, auxiliary index columns, composite FK grouping/actions |
| WP5 — Integrity checks | separate integrity_check and foreign_key_check result parsing; no conflation | healthy fixture passes; corruption/FK violation fixtures produce distinct MISMATCH diagnostics |
| WP6 — Snapshot stability harness | hash/size/metadata before/after for controlled fixture artifacts; no claim of WAL consistency | mutation-between-hash fixture BLOCKED; sidecar presence/unknown provenance BLOCKED; no source writes |
| WP7 — Report contract | versioned deterministic report with capability, inventory, limitations and status | canonical serialization golden vectors; stable diagnostics; unsupported constructs never produce EXACT_MATCH |
| WP8 — Safety regression and docs | negative tests, boundary tests, explicit non-production label and owner command | all tests use tmp_path/in-memory fixtures; test instrumentation proves no project path access |

## 5. Proposed status semantics

Prototype statuses:
- `EXACT_MATCH` is disabled for this task; no project Manifest comparison is in scope.
- `INVENTORY_COMPLETE_FOR_FIXTURE` only if all required capabilities for the fixture taxonomy pass.
- `INDETERMINATE` when optional/unsupported semantics prevent a complete interpretation.
- `BLOCKED` when read-only boundary, source stability, capability or fixture identity preconditions fail.
- `MISMATCH` only for explicit synthetic expected-vs-actual fixture assertions, never for a project database.

The report schema must make the prototype scope unmistakable and must not reuse production Phase B success labels without a distinct type/version.

## 6. Required implementation constraints

1. Python SQLite API and SQLite library runtime identity must be captured from the active connection, not inferred from requirements.txt.
2. SQL statements must be internal constants; no SQL or PRAGMA names from user/Manifest input.
3. No `SELECT *` against arbitrary database tables; catalog/inventory queries are fixed and allowlisted.
4. No unknown PRAGMA, PRAGMA assignment, journal-mode change, WAL checkpoint, optimize, vacuum, attach, extension load or arbitrary function invocation.
5. No read-write fallback; no implicit sidecar creation beside a protected source artifact.
6. No virtual table data reads. Unknown virtual module => limitation and no completeness claim.
7. Raw DDL is retained; no semantic canonicalization beyond a separately versioned and tested profile.
8. Additive SQLite output columns must be handled under explicit compatibility rules; missing required columns must fail closed.
9. All test databases must be created under test-owned temporary locations or in-memory; no hard-coded user paths.
10. No project database or backup may appear in test fixture configuration, environment variables, CLI defaults or test helpers.

## 7. Dependencies and blockers

| Dependency | Current status | Consequence |
|---|---|---|
| G1 lineage registry | Prefix source verified; snapshot/manifest matching still open | no project lineage acceptance |
| G2 invariant registry | OPEN/BLOCKED; no executable query registry | no project data invariant coverage |
| G3 virtual module trust | BLOCKED | virtual-table content not read |
| G4 parser/canonicalizer | BLOCKED | no full semantic schema equivalence |
| G5 backup/WAL registry | BLOCKED | no real snapshot qualification |
| G6/G7 authorization trust/time | BLOCKED | no final authorization acceptance |
| G8 composite digest policy | BLOCKED | no production cross-artifact trust |
| G9 resource limits | BLOCKED | prototype limits cannot be called approved production limits |
| G10 SQLite capability support | BLOCKED | prototype probes cannot assert supported production range |

## 8. Proposed verification command

Proposed owner command after implementation and sync (subject to exact test module names frozen in the eventual Wave Contract):

```powershell
.\.venv\Scripts\python.exe -m pytest -q src/tests/test_phaseb_synthetic_schema_inventory.py
```

This command is a proposal only. The final Wave Contract must list every test module, exact test names, expected output and acceptance mapping. No test has been created or run.

## 9. Required owner decisions before implementation

1. Approve or reject the exact synthetic-only scope in §1–§3.
2. Confirm whether implementation should be registered as a new formal Database Task or as a bounded implementation increment under an existing formally authorized Task. The assistant must not choose or invent the official task identity.
3. Confirm whether a CLI is required in addition to the Python library/report API.
4. Confirm whether the initial prototype may target the current local Python SQLite runtime for fixture testing while remaining explicitly unsupported for production snapshots; this does not approve a global SQLite support range.

No project database path, backup hash, or operational snapshot approval is requested because they are explicitly out of scope.

## 10. Current disposition

- Proposal: READY FOR OWNER REVIEW.
- Formal Task registration: NOT DONE.
- Implementation authorization: NOT GRANTED.
- Code/tests/fixtures: NOT CREATED.
- Project DB/backup/snapshot: NOT OPENED.
- Phase B: NOT READY.
- G2: OPEN.
- Historical-v9 v28 forward-upgrade hold: unchanged.


## Addendum — Owner delegation and Task registration (2026-12-21)

The owner delegated technical decisions to the assistant. The proposal is therefore superseded as a proposal-only document: Task 039 / DB-IMPL-004 was registered in Master Packet §9.338 and Task Checklist. DB-DES-059 freezes the synthetic-only implementation contract. Initial API, bounded CLI and synthetic tests are now present in source. Task status remains PARTIAL pending test execution/review and AC evidence. The hard fixture connection boundary additionally requires an in-memory connection or a file under the private analyzer-synthetic-sqlite-* temporary namespace; all other file connections and attached databases are blocked. No project DB/backup/snapshot/WAL/SHM was accessed.

## Addendum — Task 039 acceptance closure (2026-12-21)

Superseding the prior PARTIAL implementation note: Task 039 / DB-IMPL-004 is now DONE (8/8) for the synthetic-only prototype. The focused CI command completed 14 passed / 13 warnings in 0.11s on tested commit 2f12786b8debfa022d732399467db84c4bf9d5f9. Production Phase B, G1–G10 and Recovery remain outside scope and unchanged.
