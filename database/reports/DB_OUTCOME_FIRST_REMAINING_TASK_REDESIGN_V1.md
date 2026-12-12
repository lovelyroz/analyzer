# Database Remaining Work — Outcome-First Redesign V1

**Status:** INITIAL REDESIGN BLUEPRINT — not yet the final replacement text for every Task.
**Authority:** `DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md` remains the sole authority for IDs, statuses, scope and acceptance.
**Method:** Master Packet §2.1; adoption recorded in §9.221.
**Date:** 2026-12-12.

## 1. Objective

Redesign every remaining Database Task around a complete, independently verifiable outcome. Eliminate operation-driven fragmentation while preserving existing Task IDs, approved decisions, safety boundaries and evidence requirements.

This document is the execution map for that redesign. It does not close, reopen, merge, split, renumber or change the official status of any Task.

## 2. Inventory reconciliation — unresolved count discrepancy

The current Master Packet dashboard states **38 Tasks: 12 DONE / 26 PARTIAL / 0 OPEN**.

A machine-readable extraction of the current checklist section identifies **34 unique IDs**:
- 11 checklist entries marked DONE;
- 23 checklist entries marked PARTIAL;
- IDs 001–033 plus 038.

A full-text scan additionally finds:
- **Task 034 / DB-ING-007 — DONE**, owner UAT accepted (24 tests; WARNING states accepted under §9.31).
- **Task 035 / DB-ING-008 — PARTIAL**, isolated tests passed, but schema CheckConstraint and Jalali-key concurrency uniqueness remain unresolved.

Thus the currently identified set is **36 Tasks: 12 DONE / 24 PARTIAL**, not the dashboard's 38 / 12 / 26. No Task 036 or 037 definition was found in the current Master Packet text. The two-task discrepancy must be resolved against the historical task register and packet history before the final redesign inventory is approved. Do not invent IDs or silently alter dashboard totals.

## 3. Identified PARTIAL Tasks

The following 24 Tasks are currently evidenced as PARTIAL in the checklist or explicit status sections:

| Task ID | Existing identity | Initial outcome domain |
|---|---|---|
| 001 | DB-AUD-001 | Complete evidence-backed inventory of DB schema, code paths, consumers and environment-specific state |
| 002 | DB-AUD-002 | Verified multi-period Report/FinancialPeriod/Fact relationship and consumer impact |
| 003 | DB-AUD-003 | Verified Company/Industry identity, catalog and lifecycle model |
| 004 | DB-AUD-004 | Verified Report/ReportVersion/replay/late-arrival/PIT behavior |
| 005 | DB-AUD-005 | Owner-verified read-only inventory of actual DB files, schema versions and environment state |
| 007 | DB-DES-002 | Approved BANK metric identity and semantic mapping contract |
| 008 | DB-DES-003 | Approved executable multi-period, Jalali and PIT contract |
| 009 | DB-DES-004 | Approved Market/FX/Share/CorporateAction contract aligned with actual feeds and persistence |
| 010 | DB-DES-005 | End-to-end ingestion unit, atomicity, idempotency and failure-audit contract implemented and proven |
| 011 | DB-MIG-001 | Safe, evidence-backed forward migration and data compatibility plan |
| 012 | DB-MIG-002 | Complete owner-approved migration implementation and acceptance across the authorized schema/data scope |
| 013 | DB-MIG-003 | Final ORM/schema/constraint/index/relationship alignment with approved contracts |
| 016 | DB-ING-003 | Real BANK Excel/CSV source accepted through approved Template, semantic/temporal mapping, Adapter and Writer |
| 017 | DB-TEST-001 | Complete model/schema/migration regression proof for supported DB contract |
| 019 | DB-TEST-003 | Integrated Excel-to-canonical and downstream contract acceptance |
| 020 | DB-EXIT-001 | Evidence-backed final Database exit decision against all critical gates |
| 021 | DB-STD-001 | Complete input/feed catalog and source-type boundaries for the current BANK/Market/FX/Share scope |
| 022 | DB-STD-002 | Approved BANK monthly-activity semantic Metric/Dimension catalog with ambiguity resolved |
| 023 | DB-STD-003 | Approved BANK periodic-report structural, temporal and version/revision extraction standard |
| 025 | DB-STD-005 | Complete non-financial feed profiles for MarketDaily, FX, ShareCountHistory and CorporateAction |
| 026 | DB-DES-006 | Production-ready CODAL Excel-to-canonical FinancialFact ingestion contract and verified bridge |
| 027 | DB-AUD-006 | Complete evidence-backed readiness assessment of the CODAL-to-canonical implementation path |
| 033 | DB-ING-006 | Approved reusable BANK table-layout Template and independent subsequent-workbook acceptance |
| 035 | DB-ING-008 | Atomic Market/FX persistence with schema-compatible constraints and concurrency-safe identity |

Task 034 is DONE and is excluded from remaining work. Task 038 is DONE under §9.220 and is excluded from remaining work.

## 4. Proposed execution outcome clusters

These are execution batches, not new Task IDs. A batch may advance several existing Tasks when they share a genuine outcome/dependency; each Task retains its own acceptance and status.

### Batch A — Establish trustworthy current-state evidence

**Primary IDs:** 001, 002, 003, 004, 005, 027.

**Outcome:** One reconciled, evidence-backed map of current models, schema, data/environment state, read/write paths, Report/PIT/Period semantics, catalog lifecycle and CODAL pipeline readiness.

**Acceptance groups:**
1. Actual schema and environment state are owner-verified read-only, with no sensitive row values exposed.
2. All relevant model, migration, reader, writer, API/DTO, query and downstream consumer references are inventoried.
3. Current-vs-target discrepancies are classified by contract, runtime behavior, data compatibility and caller impact.
4. Each finding has source path/line, test or owner evidence, severity and dependency.
5. No migration or destructive action is inferred from source-only evidence.

**Constraints:** No operational DB access by the assistant; owner performs approved read-only inventory. No data writes, schema changes or migration in this batch.

### Batch B — Close BANK financial semantics and feed standards

**Primary IDs:** 007, 021, 022, 023, 025, 033.

**Outcome:** Approved, evidence-linked BANK source-to-standard definitions sufficient for deterministic interpretation of monthly, periodic and supported non-financial inputs.

**Acceptance groups:**
1. Every in-scope source Header/field is classified as structural, semantic, temporal, dimensional, numeric or explicitly ignored.
2. Metric and Dimension identities are approved; ambiguity, sign, NULL/zero, FX, revisions and double-counting are resolved or explicitly rejected.
3. Monthly and periodic standards remain separate; INSTANT/DURATION, YTD, comparative and PIT rules are source-evidenced.
4. Template geometry is fingerprinted and versioned; semantic mapping and approval are explicit; independent workbook acceptance proves no overfit to one workbook.
5. MarketDaily/FX/Share/CorporateAction profiles specify source, units, calendar, publication/availability, correction and identity behavior; missing sample evidence is a named blocker, not guessed.

**Constraints:** BANK only for financial statements; no extrapolation to unreviewed industries. No implicit Template approval or mapping from a structural Header alone.

### Batch C — Converge canonical temporal and ingestion contracts

**Primary IDs:** 008, 009, 010, 026.

**Outcome:** One consistent executable contract for ReportVersion, Fact-level periods, Jalali temporal meaning, canonical FinancialFact admission, feed identity, replay, idempotency and transaction ownership.

**Acceptance groups:**
1. Report primary-period metadata is distinguished from each Fact's own period/basis.
2. Report identity, version ordering, amendments, late arrivals, publication/availability and PIT selection follow approved rules.
3. Source-to-canonical mapping is deterministic and preserves approved provenance, units and raw reported values.
4. Full-batch validation precedes persistence; atomic success/failure, idempotency, duplicate/conflict, retry and concurrency behavior are proven.
5. No derived analysis values or prohibited raw archives are persisted.

### Batch D — Safe physical schema and migration convergence

**Primary IDs:** 011, 012, 013, 017.

**Outcome:** Approved physical schema and ORM match the accepted logical contracts, and authorized forward migrations preserve all required existing data with verified rollback/recovery controls.

**Acceptance groups:**
1. Schema delta and data compatibility are derived from Batch A evidence and approved contracts.
2. Forward-only migration plan identifies FK order, version history, ambiguous rows, backup/rollback and stop conditions.
3. ORM models, constraints, indexes, relationships and migration outputs match the approved physical contract.
4. Owner-run tests prove migration from every supported baseline, integrity, FK, uniqueness/concurrency, Jalali constraints and round-trip behavior.
5. No destructive data change occurs without explicit owner approval and independently reviewed backup/recovery evidence.

**Constraints:** Operational migration and any destructive change remain owner-authorized. The assistant does not inspect or mutate the live DB.

### Batch E — Real ingestion and downstream acceptance

**Primary IDs:** 016, 019, 033, 035 (with dependencies from B–D).

**Outcome:** Approved real BANK workbook and supported Market/FX feeds traverse their production Adapter/Writer paths and downstream consumers without losing source, semantic, temporal, unit, PIT or atomicity meaning.

**Acceptance groups:**
1. A workbook independent of the template-defining sample is accepted through the full Excel Reader→Matcher→Candidate→Admission→Writer path.
2. Semantic/temporal mapping is approved and all ambiguous reports fail closed at whole-report scope.
3. CSV/Market/FX feed paths preserve source units, dates, publication/correction and duplicate/conflict behavior.
4. Schema constraints and concurrency behavior match the atomic ingestion contract.
5. Downstream consumers preserve Fact-level periods, PIT cutoffs, YTD/INSTANT/DURATION and source values.

### Batch F — Database exit certification

**Primary ID:** 020 (depends on all critical acceptance groups above).

**Outcome:** A single auditable exit decision classifies every critical Database requirement PASS, BLOCKED or OPEN, with direct evidence and no hidden exclusions.

**Acceptance groups:**
1. All critical contracts, physical schema, migrations, ingestion paths and downstream consumers have evidence.
2. All required owner test commands and outputs are recorded.
3. Every unresolved blocker has owner, impact and explicit disposition.
4. No unauthorized Phase B, Recovery or operational database work is implied.
5. The Master Packet dashboard and Task statuses are reconciled to the verified task register.

## 5. Dependency ordering (initial)

1. Batch A establishes facts and prevents design based on stale assumptions. Owner-only read-only evidence is a hard input for physical migration decisions.
2. B and C may proceed in parallel where source evidence is already available; unresolved semantic/temporal decisions must not be guessed.
3. D depends on the reconciled contracts from B/C and actual-state evidence from A.
4. E depends on the approved standards/templates and compatible schema/Writer path; independent workbook/feed evidence is mandatory.
5. F is last and cannot substitute for unfinished acceptance in upstream outcomes.

The clusters intentionally overlap Task IDs where one Task has dependencies in more than one outcome. The final Task-by-Task rewrite will define a single primary outcome and cross-reference secondary acceptance dependencies, avoiding duplicate ownership.

## 6. Work batching rules

- Prefer one complete vertical batch across the necessary code, tests, schemas, docs and mappings rather than one prompt per file or function.
- Do not include unrelated tasks just to increase file count; batch only changes sharing acceptance evidence or a hard dependency.
- Use a preflight impact map, then implement, then one consolidated regression set. Avoid repeated full audits after every tiny edit.
- Owner executes tests; assistant provides one exact consolidated command per coherent batch, plus focused commands only where isolation is necessary.
- If a real source sample or owner decision is missing, finish all independent work and isolate that blocker rather than repeatedly revisiting already settled material.
- Code and tests are the source of truth; work logs summarize activity, and the Master Packet records reconciled outcome.

## 7. Required next step before final task rewrite

Resolve the 38-vs-36 inventory discrepancy. Search Master Packet history and task register sources for the two missing Task identities or correct the dashboard if the history proves 36 is the true total. Only then produce the final per-Task outcome/acceptance rewrite and promote it to the Master Packet.

## 8. چک‌لیست مستقل پذیرش برای هر Task باقی‌مانده

هر checkbox یک شرط پذیرش است، نه یک عملیات اجرایی. فقط با شاهد قابل بازبینی بسته می‌شود. تکمیل Batch یا درصد پیشرفت، وضعیت رسمی Task را خودکار تغییر نمی‌دهد.

### Batch A — شواهد وضع موجود

#### [ ] Task 001 — DB-AUD-001
- [ ] Inventory schema، مدل‌ها، migrationها، constraintها و indexها با ارجاع فایل/خط کامل است.
- [ ] تمام مسیرهای read/write و مصرف‌کنندگان downstream به موجودیت‌های DB نگاشت شده‌اند.
- [ ] اختلاف وضع موجود و قرارداد هدف با اثر، شدت، dependency و شاهد ثبت شده است.
- [ ] محدودیت کشف ایستا و مسیرهای پویا صریح‌اند؛ هیچ gapی با فرض نبودن حذف نشده است.

#### [ ] Task 002 — DB-AUD-002
- [ ] تمام callerها و consumerهای FinancialPeriod و مسیر Excel/CODAL بررسی شده‌اند.
- [ ] نمونه‌های واقعی چنددوره‌ای، comparative، INSTANT/DURATION و دوره‌های نامنظم به شواهد مشخص متصل‌اند.
- [ ] اثر یک-period-per-Report در برابر دورهٔ مستقل Fact بر reader/writer/downstream روشن است.
- [ ] هیچ period assignment یا Golden value حدسی وجود ندارد و کمبود نمونه به‌عنوان blocker ثبت شده است.

#### [ ] Task 003 — DB-AUD-003
- [ ] Company/Industry مدل و schema جاری با هویت V1 مصوب تطبیق داده شده‌اند.
- [ ] انحراف از چهار فیلد هویتی Company و قاعدهٔ دقیقاً یک Industry فهرست شده است.
- [ ] تمام مسیرهای ایجاد و resolve شرکت/صنعت، از جمله CODAL، بررسی شده‌اند.
- [ ] اثر سازگاری داده و migration برای هر gap مشخص است؛ تغییر داده مجوزدهی نشده انجام نمی‌شود.

#### [ ] Task 004 — DB-AUD-004
- [ ] هویت Report/ReportVersion، ترتیب نسخه، amendment/restatement و current-version با کد/schema تطبیق دارند.
- [ ] قواعد انتخاب نسخهٔ audited/unaudited، amended، restated و latest publication به callerها نگاشت شده‌اند.
- [ ] اثر versioning بر PIT، late arrival، publication/availability و downstream مستند است.
- [ ] رفتار مبهم یا ناسازگار با شاهد مشخص شده و انتخاب نسخهٔ حدسی پذیرفته نیست.

#### [ ] Task 005 — DB-AUD-005
- [ ] مالک inventory فقط‌خواندنی فایل‌ها و محیط‌های DB را با path، size، hash و زمان snapshot ارائه کرده است.
- [ ] schema version، migration history، integrity و foreign-key state هر محیط مجاز ثبت شده‌اند.
- [ ] تفاوت محیط‌ها و ریسک backup/WAL/SHM و مسیر اتصال مشخص است.
- [ ] شواهد به محیط و زمان مشخص مقیدند؛ دستیار DB عملیاتی را باز یا تغییر نمی‌دهد.

#### [ ] Task 027 — DB-AUD-006
- [ ] مسیر CODAL از Excel reader تا Adapter، Candidate، Admission، Writer و canonical consumer ترسیم شده است.
- [ ] transaction boundary، partial acceptance، retry و failure audit در CODAL/Market/FX مقایسه شده‌اند.
- [ ] مسیرهای legacy/PDF/RawFact از مسیر جاری Excel/CSV تفکیک شده‌اند.
- [ ] gapها به Task مالک و dependency مشخص متصل‌اند؛ readiness با پذیرش واقعی اشتباه نشده است.

### Batch B — استانداردهای معنایی BANK و Feed

#### [ ] Task 007 — DB-DES-002
- [ ] Metric از Raw Header، Standard Header، Label/Category و Mapping Rule مستقل تعریف شده است.
- [ ] هر Metric بانکی به Header/Dimension و scope گزارش با شواهد منبع متصل است.
- [ ] ابهام نام، علامت، واحد، صفر/NULL، تکرار و تعارض تعیین تکلیف یا fail-closed شده است.
- [ ] mapping نسخه‌دار و نیازمند approval صریح است؛ Header ساختاری به‌تنهایی مجوز معنایی نیست.

#### [ ] Task 021 — DB-STD-001
- [ ] انواع ورودی پایه، دو ReportType CODAL و Feedهای Market/FX/Share/CorporateAction فهرست شده‌اند.
- [ ] برای هر ورودی منبع، فرمت، هویت، تقویم، واحد، publication/availability و اصلاح تعریف شده است.
- [ ] ورودی خارج از دامنه یا فاقد نمونه معتبر صریحاً رد/BLOCKED است؛ نوعی حدس زده نشده است.
- [ ] قرارداد مشترک و اختصاصی feedها تفکیک و به Task تخصصی متصل شده است.

#### [ ] Task 022 — DB-STD-002
- [ ] Taxonomy شش‌گانهٔ ماهانه و Metric/Dimensionهای پذیرفته‌شده با تعریف، واحد و scope ثبت شده‌اند.
- [ ] نگاشت نمونه‌های واقعی به Metric قابل ردیابی است؛ عنوان یا ردیف مبهم fail-closed می‌شود.
- [ ] انتخاب مقدار اصلی/اصلاحی، audited status، sign، zero/NULL و تکرار تعریف شده‌اند.
- [ ] Candidate از Approved جداست و هیچ mapping کاندید خودکار production-approved نیست.

#### [ ] Task 023 — DB-STD-003
- [ ] استاندارد periodic از Taxonomy ماهانه جدا و ۱۷ Standard Header بانکی crosswalk شده‌اند.
- [ ] ساختار جدول/زیرجدول و header چندسطحی با نمونه‌های معتبر پوشش داده شده است.
- [ ] YTD، INSTANT/DURATION، comparative، اصلاح نسخه و انتخاب نسخه مستند و آزمون‌پذیرند.
- [ ] ابهام بخش/جدول طبق قرارداد به رد کامل منتهی می‌شود؛ استخراج معکوس فقط با شواهد کافی است.
- [ ] نمونه‌های سالم و مستقل برای تنوع بانک‌ها موجودند؛ workbook خراب مبنای پذیرش نیست.

#### [ ] Task 025 — DB-STD-005
- [ ] پروفایل مستقل MarketDaily، FXRate، ShareCountHistory و CorporateAction تکمیل شده است.
- [ ] هویت، تقویم، واحد، زمان انتشار، correction/revision و duplicate/conflict هر feed تعریف شده‌اند.
- [ ] تبدیل FX فقط طبق قرارداد مصوب و با حفظ مقدار گزارش‌شده و provenance انجام می‌شود.
- [ ] Share history به کل سهام شرکت و مرز زمانی مصوب محدود است؛ فیلد فروش برای بانک تعریف نشده است.
- [ ] feed فاقد نمونه یا تصمیم مالک، پذیرفته‌شده علامت نخورده است.

#### [ ] Task 033 — DB-ING-006
- [ ] fingerprint و نسخهٔ Template با workbook مرجع قابل بازتولید است.
- [ ] ۱۷ جدول، ۱۵ زیرجدول، Header anchorها و spanها با شواهد سلولی ثبت شده‌اند.
- [ ] قواعد رنگ/استخراج، merged/header/subtable و جلوگیری از over-extraction اثبات شده‌اند.
- [ ] Semantic mapping و approval به نسخهٔ مشخص Template متصل‌اند.
- [ ] workbook مستقل از دورهٔ مرجع از matcher تا پذیرش کامل عبور می‌کند یا drift آن درست رد می‌شود.

### Batch C — قرارداد canonical، temporal و ingestion

#### [ ] Task 008 — DB-DES-003
- [ ] تقویم جلالی، INSTANT/DURATION، fiscal year و months_length با قواعد مصوب سازگارند.
- [ ] primary-period گزارش از دورهٔ اختصاصی هر Fact تفکیک شده است.
- [ ] YTD/STANDALONE، comparative، اصلاح نسخه، late arrival و PIT در سطح درست تعریف شده‌اند.
- [ ] انتخاب ReportVersion و سازگاری زنجیرهٔ دوره برای محاسبات runtime مشخص است؛ خروجی مشتق‌شده ذخیره نمی‌شود.
- [ ] قرارداد به مدل، DTO، Writer و downstream نگاشت شده و ابهام‌ها fail-closed هستند.

#### [ ] Task 009 — DB-DES-004
- [ ] هویت منطقی و unique key چهار feed غیرمالی تعریف شده است.
- [ ] واحد منبع و تبدیل FX با حفظ مقدار گزارش‌شده و provenance روشن است.
- [ ] correction، duplicate/conflict، late arrival و publication/availability هر feed تعریف شده‌اند.
- [ ] قواعد کل سهام شرکت، تاریخچه پس از شروع نرم‌افزار و ورود دستی رعایت می‌شوند.
- [ ] قراردادها با Task 025، schema و Adapter/Writer هم‌راستا هستند.

#### [ ] Task 010 — DB-DES-005
- [ ] واحد اتمیک ingestion و چرخهٔ STARTED/COMPLETED/FAILED دقیقاً تعریف شده‌اند.
- [ ] اعتبارسنجی کامل پیش از commit و rollback کل واحد در failure تضمین می‌شود.
- [ ] idempotency، duplicate/conflict، retry و concurrency با هویت پایدار تعریف شده‌اند.
- [ ] IngestionRun و failure audit بدون پذیرش partial ممنوع پیاده‌سازی شده‌اند.
- [ ] تست مالک success/failure/rollback/replay/concurrency را اثبات می‌کند.

#### [ ] Task 026 — DB-DES-006
- [ ] زنجیرهٔ Excel/CSV تا FinancialFact شامل source/company/industry/report-type resolution تعریف شده است.
- [ ] اتصال row/column/header/period به Metric/Dimension و temporal semantics قطعی است.
- [ ] Template، mapping، approval و provenance نسخه‌دار به ReportVersion متصل‌اند.
- [ ] گزارش مبهم پیش از persistence fail-closed است و مقدار/دوره/Metric حدسی تولید نمی‌شود.
- [ ] pipeline با ORM/Writer و downstream reader قرارداد مشترک و fixture مستقل دارد.

### Batch D — schema، migration و regression

#### [ ] Task 011 — DB-MIG-001
- [ ] schema delta از inventory واقعی و قرارداد مصوب استخراج شده و به gap مشخص متصل است.
- [ ] سازگاری داده، nullability، uniqueness، FK order، index و نسخه‌های تاریخی بررسی شده‌اند.
- [ ] backup، rollback/recovery، stop condition، preflight و post-migration verification تعریف شده‌اند.
- [ ] رکورد مبهم جدا گزارش شده و تبدیل حدسی/حذف برای آن تعریف نشده است.
- [ ] طرح owner-reviewable است؛ هر اقدام مخرب مجوز صریح مستقل می‌خواهد.

#### [ ] Task 012 — DB-MIG-002
- [ ] فقط migrationهای صریحاً تصویب‌شده و در محدودهٔ مجوز اجرا شده‌اند.
- [ ] upgrade از تمام baselineهای پشتیبانی‌شده با ترتیب FK و schema version ثبت شده است.
- [ ] داده و تاریخچهٔ ReportVersion/Fact حفظ شده و حذف/بازنویسی ناخواسته رخ نداده است.
- [ ] integrity، FK، uniqueness، constraints و rollback/recovery با شواهد مالک تأیید شده‌اند.
- [ ] نتیجهٔ هر محیط مستقل است؛ موفقیت candidate به محیط عملیاتی تعمیم داده نشده است.

#### [ ] Task 013 — DB-MIG-003
- [ ] ORM metadata با schema فیزیکی واقعی و قرارداد هدف تطبیق کامل دارد.
- [ ] FK، relationship، nullability، CHECK/UNIQUE و indexها مطابق قراردادند.
- [ ] persistence legacy ممنوع از مسیر production حذف یا enforceably غیرقابل‌استفاده شده است.
- [ ] migration head و model metadata در محیط‌های پشتیبانی‌شده هم‌خوان‌اند.
- [ ] تست مالک insert/read/update/delete مجاز، FK، uniqueness و constraint failure را اثبات می‌کند.

#### [ ] Task 017 — DB-TEST-001
- [ ] ماتریس پوشش مدل، constraint، migration و رابطه با قرارداد مصوب کامل است.
- [ ] تست مثبت/منفی FK، uniqueness، CHECK، Jalali key، versioning و temporal semantics وجود دارد.
- [ ] migration upgrade از baselineهای پشتیبانی‌شده و integrity پس از upgrade اثبات شده است.
- [ ] concurrency/race برای کلیدهای حساس و ingestion identity پوشش داده شده است.
- [ ] مالک فرمان تجمیعی و خروجی دقیق را گزارش کرده است؛ دستیار ادعای اجرای تست ندارد.

### Batch E — ingestion واقعی و downstream

#### [ ] Task 016 — DB-ING-003
- [ ] Template مشترک BANK در Catalog پایدار با lifecycle/version و FK معتبر ثبت و تأیید شده است.
- [ ] Semantic/Temporal mapping و approval به نسخهٔ مشخص Template متصل است.
- [ ] قرارداد مالی CSV و تطبیق آن با مسیر canonical/provenance تعیین تکلیف شده است.
- [ ] workbook مستقل از نمونهٔ تعریف Template از Reader→Matcher→Candidate→Admission→Writer عبور می‌کند.
- [ ] دادهٔ persisted و downstream با source value، دوره، واحد، version و provenance تطبیق دارد.

#### [ ] Task 019 — DB-TEST-003
- [ ] workbook واقعی از ورودی تا canonical persistence به‌صورت یکپارچه آزموده شده است.
- [ ] Market/FX از Adapter/Writer با correction، duplicate و atomicity آزموده شده‌اند.
- [ ] downstream، Fact-level period، PIT، YTD/INSTANT/DURATION، unit و provenance را حفظ می‌کند.
- [ ] رد گزارش مبهم، failure/rollback، retry و replay در سطح end-to-end پوشش داده شده‌اند.
- [ ] مالک خروجی تست و هویت fixture/source را ثبت کرده است.

#### [ ] Task 035 — DB-ING-008
- [ ] CheckConstraint لازم در schema با migration سازگار و تست مثبت/منفی پیاده‌سازی شده است.
- [ ] یکتایی concurrency-safe برای Jalali key در DB enforce و race test شده است.
- [ ] Market/FX persistence در یک transaction unit اتمیک است و failure هیچ partial commit ندارد.
- [ ] idempotency، duplicate/conflict، correction و retry deterministic هستند.
- [ ] تست مالک از ORM و DB واقعی پشتیبانی‌شده رفتار را اثبات می‌کند، نه صرفاً mock/helper.

### Batch F — گواهی خروج

#### [ ] Task 020 — DB-EXIT-001
- [ ] تمام معیارهای حیاتی Taskها به شواهد مستقیم کد/schema/migration/test/تأیید مالک متصل‌اند.
- [ ] هر معیار PASS، BLOCKED یا OPEN دارد و استثنای پنهان یا معیار حذف‌شده وجود ندارد.
- [ ] فرمان و خروجی owner-run، نسخهٔ کد و محیط آزمون قابل ردیابی‌اند.
- [ ] هر blocker مالک، اثر، تصمیم و شرط رفع دارد.
- [ ] داشبورد، checklist و register از نظر تعداد، شناسه و وضعیت reconciliation شده‌اند.
- [ ] هیچ نتیجه‌ای مجوز Phase B، Final Authorization، Recovery یا عملیات DB خارج از مجوز القا نمی‌کند.

## 9. قواعد تیک‌زدن و پوشش inventory

- هر Task مستقل است؛ معیار Task دیگر جای معیار آن را نمی‌گیرد، حتی در Batch مشترک.
- `[x]` فقط با ثبت evidence path/link یا نام تست و نتیجهٔ مالک مجاز است؛ در غیر این صورت checkbox باز می‌ماند.
- موارد منتظر نمونه یا تصمیم مالک با `[!]` و شرح blocker مشخص می‌شوند؛ این علامت به‌تنهایی وضعیت رسمی را عوض نمی‌کند.
- Task فقط با بسته‌شدن تمام معیارهای الزامی خودش DONE می‌شود؛ درصد چک‌لیست یا تکمیل Batch کافی نیست.
- Taskهای 034 و 038 که DONE هستند عمداً در فهرست باقی‌مانده نیستند.
- دو Task ناشناختهٔ اختلاف داشبورد تا شناسایی در این سند checklist ساختگی ندارند؛ شمارش رسمی Master Packet نیز فعلاً تغییر نمی‌کند.
- این 24 چک‌لیست پیش‌نویس پذیرش Task-level هستند و پیش از انتقال رسمی باید با تعریف کامل هر Task و شواهد تاریخی در Master Packet نهایی تطبیق داده شوند.
