# DB-DES-041 — Data Invariant Query Registry V1: Evidence Review and Gate Status

تاریخ: 2026-12-10  
وضعیت: DESIGN REGISTRY REVIEW — G2 BLOCKED; NO EXECUTABLE QUERY APPROVED  
دامنه: تعیین آنچه از اسناد موجود دربارهٔ data invariant queryها قابل اثبات است و ثبت شکاف‌های لازم پیش از ایجاد Registry اجرایی  
مراجع: DB-DES-034 تا DB-DES-040، به‌ویژه DB-DES-035 §4.5، DB-DES-036 §4.3 و §8، DB-DES-037 §6، DB-DES-038 §14.2 و DB-DES-039 §3.5 و §14.11

## 1. نتیجهٔ اجرایی

بازبینی اسناد نشان داد قرارداد artifact، وجود یک query registry داخلی و versioned را الزامی می‌کند، اما هیچ سند بررسی‌شده مجموعهٔ قابل‌اجرایی از query ID/version، SQL یا implementation ثابت، parameter schema، result schema و read-only proof را تعریف نکرده است.

بنابراین:
- هیچ query_id اجرایی در این نسخه ثبت یا تأیید نمی‌شود.
- هیچ SQL، پارامتر، expected result، comparator یا tolerance ساخته یا حدس زده نمی‌شود.
- Manifest.data_invariants باید خالی بماند تا Registry واقعی و تأییدشده در دسترس باشد.
- خالی بودن این آرایه به معنی PASS بودن data checks نیست؛ نبود invariant قابل اجرا باید در نتیجهٔ Preflight به‌صورت limitation/INDETERMINATE منعکس شود، نه موفقیت.
- G2 در وضعیت **BLOCKED — SPECIFICATION/EVIDENCE MISSING** باقی می‌ماند.

## 2. تفکیک سه خانوادهٔ check

### 2.1 SQLite integrity checks — تعریف‌شده، اما خارج از Data Invariant Registry

DB-DES-034، DB-DES-036، DB-DES-037 و DB-DES-039، integrity_check و foreign_key_check را به‌عنوان checkهای مستقل و اجباری معرفی می‌کنند. DB-DES-039 برای Manifest انتظارهای زیر را تعریف کرده است:
- integrity_check_expected: آرایهٔ دقیقاً تک‌عضوی ["ok"].
- foreign_key_check_expected: آرایهٔ خالی.
- comparison_policy: فقط EXACT.

این موارد در integrity_baseline و integrity_results قرار می‌گیرند، نه در data_invariants[]. DB-DES-039 Amendment 2 همچنین schema ردیف‌های خروجی این دو check را جداگانه تعریف کرده است. این تعریف، query registry عمومی برای business/data invariants ایجاد نمی‌کند.

### 2.2 SQLite catalog, introspection و migration-history reads — queryهای داخلی verifier

اسناد DB-DES-034 تا DB-DES-037 خواندن catalog، PRAGMAهای introspection مجاز و مشاهدهٔ کامل migration history را لازم می‌دانند. DB-DES-036 و DB-DES-037 مقرر می‌کنند queryهای داخلی از allowlist ثابت و versioned ابزار انتخاب شوند و SQL دلخواه Manifest اجرا نشود.

بااین‌حال، این اسناد برای هر عملیات، یک query_id/query_version با parameter/result schema کامل و read-only proof قابل ثبت در Manifest ارائه نمی‌کنند. این عملیات باید در capability/query inventory داخلی verifier طراحی شوند و نباید به‌عنوان business data invariants جا زده شوند.

### 2.3 Business/data invariants — G2

DB-DES-034 §5.3 و §6 به‌صورت مفهومی به cardinality، NULLها، duplicateها، orphanها و دامنهٔ مقادیر کلیدی اشاره می‌کنند. DB-DES-035 §4.5 و DB-DES-036 §4.3 الزام می‌کنند هر invariant دارای query implementation ثابت، شناسه و نسخه، پارامترهای typed، result/expected schema و comparator باشد.

این موارد فقط خانواده‌های موضوعی هستند؛ جدول‌ها، کلیدها، predicateها، scope، expected result و رفتار مقایسه مشخص نشده‌اند. بنابراین هیچ‌کدام هنوز query قابل اجرا یا Registry entry نیستند.

## 3. Evidence register

| Source | What it establishes | What it does not establish |
|---|---|---|
| DB-DES-034 §5.3, §6 | نمونهٔ مفهومی cardinality, NULL, duplicate, orphan و key-domain checks؛ نیاز به read-only manifest-defined queries | query IDs، SQL، پارامترها، خروجی مورد انتظار یا semantics هر check |
| DB-DES-035 §4.5 | فیلدهای لازم هر invariant: ID، query ID/version، read-only، parameters، expected output، comparator، tolerance، description | Registry و schemaهای وابسته به query ID |
| DB-DES-036 §2.2, §3.2, §4.3 | فقط snapshot read-only؛ fixed/versioned internal query allowlist؛ منع اجرای SQL آزاد Manifest | محتوای allowlist یا implementation proof برای data invariants |
| DB-DES-036 §8 | رفتار مورد انتظار برای invariant pass/fail/unknown در fixture matrix | تعریف queryهای واقعی یا expected values واقعی |
| DB-DES-037 §6 | محدودیت PRAGMAها و جداسازی integrity/FK checks | business invariant registry |
| DB-DES-038 §14.2 | Milestone A نباید nested schema یا queryهای نامشخص را اختراع یا fully supported اعلام کند | مجوز ساخت/اجرای verifier یا registry |
| DB-DES-039 §3.5, §14.11 G2 | ساختار Manifest item و comparator enum مجاز؛ نیاز به query registry مستقل | query-specific parameter/result schemas و read-only proofs |
| DB-DES-040 §4 | lineage matching باید data invariants پشتیبانی‌شده را جدا از schema/history ارزیابی کند | هیچ data invariant query مشخصی تعریف نمی‌کند |

## 4. Registry state — V1 evidence-gated

در این مرحله فقط وضعیت شواهد ثبت می‌شود؛ این جدول Registry اجرایی یا allowlist قابل مصرف توسط verifier نیست.

| Candidate family | Evidence status | Executable query registration |
|---|---|---|
| Row/cardinality checks | CONCEPT ONLY | NOT REGISTERED |
| NULL/distribution checks | CONCEPT ONLY | NOT REGISTERED |
| Duplicate/key uniqueness checks | CONCEPT ONLY | NOT REGISTERED |
| Orphan/relationship checks | CONCEPT ONLY | NOT REGISTERED |
| Key-domain/range checks | CONCEPT ONLY | NOT REGISTERED |
| Migration-history observation | INTERNAL VERIFIER REQUIREMENT; schema partially specified separately | NOT REGISTERED AS DATA INVARIANT |
| SQLite integrity_check | SEPARATE INTEGRITY CHECK; expected output specified | NOT A DATA INVARIANT |
| SQLite foreign_key_check | SEPARATE INTEGRITY CHECK; expected output specified | NOT A DATA INVARIANT |

## 5. Minimum evidence required to register one query

هر entry آینده فقط پس از تکمیل و review موارد زیر قابل ثبت است:

1. query_id پایدار و یکتا و query_version مستقل؛
2. شناسه و نسخهٔ implementation ثابت در verifier؛
3. متن/هویت implementation یا reference immutable به build مورد اعتماد؛ SQL ورودی Manifest هرگز executable نیست؛
4. اثبات read-only بودن مسیر اجرا و رد DDL/DML، PRAGMA assignment، extension loading و dynamic SQL؛
5. parameter schema دقیق شامل نام، نوع، requiredness، دامنه و قواعد null؛
6. result schema دقیق شامل ستون‌ها/فیلدها، نوع، nullability، cardinality و ordering؛
7. semantics دقیق comparator از enum مجاز (EXACT, EQUALS, COUNT_EQUALS, SET_EQUALS) و تعریف روشن tolerance؛
8. expected-result contract و منشأ آن؛ مقدار نمونه یا placeholder evidence محسوب نمی‌شود؛
9. محدودهٔ object/table و وابستگی‌های schema که query به آن‌ها نیاز دارد؛
10. رفتار مشخص در نبود capability، object، داده یا در مواجهه با خروجی ناقص؛
11. نسخه‌بندی immutable و regression vectors مستقل برای pass، fail، malformed input و unsupported query؛
12. ثبت منبع و approval لازم برای invariant و expected result.

هیچ query با SELECT * عمومی، نام جدول/ستون قابل تزریق، SQL دلخواه Manifest یا comparator/tolerance تعریف‌نشده قابل پذیرش نیست.

## 6. Result interpretation and fail-closed rules

- Query ID ناشناخته، نسخهٔ پشتیبانی‌نشده یا implementation غیرقابل اثبات: INDETERMINATE؛
- read-only proof ناموجود یا query غیرقابل طبقه‌بندی: BLOCKED؛
- parameter/result schema ناقص یا ناسازگار: INDETERMINATE؛
- اجرای query ناموفق یا خروجی غیرقابل parse: ERROR/INDETERMINATE طبق Report contract؛
- نتیجهٔ واقعی ناسازگار با expected result و comparator تأییدشده: MISMATCH؛
- PASS فقط وقتی مجاز است که query ثبت‌شده، نسخهٔ مورد انتظار، پارامترها و comparator دقیقاً معتبر باشند و نتیجه با expected result منطبق شود.

خالی بودن data_invariants[] هرگز به معنی «تمام invariantها پاس شدند» نیست. اگر Manifest هیچ invariant ثبت‌شده‌ای ندارد، Report باید نبود coverage را صریحاً در limitations[] منعکس کند و از ادعای data-check PASS یا EXACT_MATCH مبتنی بر coverage ناقص خودداری کند.

## 7. Gate G2 closure criteria

G2 فقط زمانی قابل بستن است که:
- queryهای مورد نیاز و محدودهٔ آن‌ها با source evidence مستقل مشخص شده باشند؛
- برای هر query، ID/version، implementation ثابت، read-only proof، parameter schema و result schema کامل وجود داشته باشد؛
- comparator، tolerance و expected-result semantics تعریف و review شده باشند؛
- unknown/unsupported/failure behavior و regression vectors تعریف شده باشند؛
- Registry versioned immutable و قابل اتصال به Manifest/Report باشد؛
- هیچ query یا expected value از روی نام جدول، حدس ساختاری یا دادهٔ دیتابیس عملیاتی ساخته نشده باشد.

این سند G2 را نمی‌بندد؛ فقط وضعیت واقعی evidence و شروط closure را تثبیت می‌کند.

## 8. Non-authorization and change boundary

- این سند صرفاً evidence review و design status register است؛ JSON Schema اجرایی، query allowlist، SQL، verifier، fixture اجرایی یا runtime registry ایجاد نمی‌کند.
- هیچ code، test، migration، ORM، schema، history، data یا database تغییر نکرد.
- هیچ test، script، command یا application اجرا نشد و هیچ دیتابیس عملیاتی باز یا بررسی نشد.
- Stage 7، reply.md و zErrors.md دست‌نخورده ماندند.
- Dashboard Database بدون تغییر می‌ماند: 11 DONE / 26 PARTIAL / 0 OPEN، شاخص وزنی 65%؛ Task 033 برابر 6/8 (75%).

## 9. Approval history

| Version | Date | Change | Approval |
|---|---|---|---|
| 1.0.0-draft | 2026-12-10 | Evidence review; no executable query entries | Not approved |


## 10. Addendum — candidate inventory از ORM فعلی (2026-12-21)

DB-DES-054 با بازبینی source مدل‌های فعلی master تهیه شد. این inventory، کنترل‌های native قابل مشاهده (CHECK/UNIQUE/partial UNIQUE/FK) را از نامزدهای بین‌جدولی/تجاری جدا می‌کند. مواردی مانند cross-entity ownership، حداقل cardinality برای current report version و provenance، چرخه supersedes، approval activity/scope، period/fiscal alignment، OHLC/FX semantics و reconciliation شمارنده‌های ingestion صرفاً candidate هستند و تا تعیین semantics/exceptionها query اجرایی نمی‌گیرند.

هیچ query_id، SQL، parameter/result schema، expected result یا comparator ثبت/تصویب نشده است. G2 همچنان OPEN/BLOCKED است. ORM source به‌تنهایی اثبات schema واقعی فایل SQLite نیست؛ migration DDL، triggerها و service/writer code باید در مرحله بعد تطبیق داده شوند. جزئیات در DB-DES-054 آمده است.


## 11. Addendum — service-level evidence refinement (2026-12-21)

DB-DES-055 candidateهای DB-DES-054 را با service/writer code فعلی master تطبیق داد. تعدادی از قواعد، write-path policy قطعی دارند: CODAL company-period ownership، readiness، report-version append-only/current transition، canonical active exact-scope approvals، BANK periodic YTD alignment، share correction identity، Market date/key/value admission و FX positive-rate/date admission.

این evidence به معنی سلامت همه رکوردهای تاریخی نیست؛ باید cutoff معرفی policy و legacy exceptions مشخص شوند. current-version index حداکثر یک را تضمین می‌کند، نه دقیقاً یک را؛ Market ingest قاعده algebraic OHLC را enforce نمی‌کند؛ audit counters نیز per-source هستند و معادله عمومی ندارند. هیچ query اجرایی ثبت نشده و G2 باز می‌ماند. مرجع: DB-DES-055.


## 12. Addendum — migration introduction/cutoff crosswalk (2026-12-21)

DB-DES-056 maps relevant migration introduction points across clean and historical-v9 lineages. Key offsets: Market/FX approval scope and Jalali identity is clean v10 / historical-v9 v11; canonical share history clean v11 / historical-v9 v12; valid Jalali and derived-input guards clean v12 / historical-v9 v13; template catalog and subsequent hardening clean v13–15 / historical-v9 v14–16; migration-2 FK retrofit clean v20 / historical-v9 v21; share effective-date-before-onboarding correction clean v27 / historical-v9 v28.

This is source introduction evidence only, not live sqlite_master proof or retroactive historical compliance. For each candidate, admission-policy date, SQLite enforcement date, row creation date and current snapshot state remain distinct. No invariant query is promoted; G2 remains OPEN. See DB-DES-056.
