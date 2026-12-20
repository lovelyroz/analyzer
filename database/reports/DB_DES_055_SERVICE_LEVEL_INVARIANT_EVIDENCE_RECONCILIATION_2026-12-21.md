# DB-DES-055 — Service-Level Invariant Evidence Reconciliation

تاریخ: 2026-12-21  
وضعیت: SOURCE-REVIEWED POLICY EVIDENCE — G2 OPEN; NO EXECUTABLE QUERY  
دامنه: تطبیق candidateهای DB-DES-054 با service/writer code فعلی master

## 1. نتیجه اجرایی

بازبینی service/writer code تعدادی semantics قطعی را روشن کرد. این قواعد در مسیرهای write enforce می‌شوند، اما به‌تنهایی یک query read-only برای وضعیت تاریخی کل دیتابیس یا expected result آن ایجاد نمی‌کنند.

**مواردی که source code به‌طور مستقیم enforce می‌کند:**
- CODAL ingestion: شرکتِ گزارش و دورهٔ مالی باید یکسان باشند؛ شرکت باید از pre-registration readiness عبور کند.
- Legacy report versions: هنگام ایجاد نسخه، نسخهٔ current قبلی unset و نسخهٔ جدید current می‌شود؛ version_number append-only و supersession target باید متعلق به همان report باشد.
- Canonical report writer: تمام factهای یک plan باید identity envelope یکسان داشته باشند؛ شرکت از readiness و BANK scope عبور می‌کند؛ report identity و source revision/version identity conflict بررسی می‌شود؛ template و approvalهای موردنیاز exact-scope و active resolve می‌شوند.
- Canonical period/YTD: برای YTD، شروع دوره باید با fiscal-year bounds شرکت منطبق باشد؛ برای BANK periodic cumulative periods ماه‌های 3/6/9/12 و پایان ماه لازم است.
- Share observations: correction باید parent همان شرکت و همان effective date را مشخص کند؛ parent نباید قبلاً superseded شده باشد؛ recorded_by و reason الزامی‌اند؛ historical effective date می‌تواند پیش از software-use start باشد.
- Market ingestion: Jalali date معتبر، کلید اقتصادی ticker/date یکتا در batch، هویت ticker/company سازگار، close و value موجود، volume و trade_count عدد صحیح غیرمنفی و عدم overwrite کلید موجود لازم است. رابطهٔ ریاضی OHLC بین high/low/open/close در این مسیر صریحاً enforce نشده است.
- FX ingestion: rate باید finite و مثبت، rate_type مجاز، تاریخ identity کامل/معتبر و currency pair غیرخالی باشد؛ duplicate یکسان شمارش می‌شود، conflict باعث رد کل batch می‌شود.

**نتیجه:** این source-level قواعد، candidateها را دقیق‌تر می‌کنند؛ اما برای G2 هنوز باید ثابت شود کدام‌یک باید روی همهٔ داده‌های تاریخی به‌عنوان invariant سراسری اعمال شوند و چه legacy exceptionهایی دارند. اجرای read-only query یا ساخت expected result بدون این تصمیم مجاز نیست.

## 2. Source evidence matrix

| Domain | Source behavior established | Historical read-only invariant implication |
|---|---|---|
| CODAL report ownership | `ingest_codal_report` صریحاً `period.company_id == company_id` را الزام می‌کند. | cross-company report/period mismatch candidate قوی است؛ بررسی همهٔ رکوردهای قدیمی هنوز به scope و legacy exception نیاز دارد. |
| Company readiness | `require_company_report_readiness` company active/identity/binding/fiscal calendar/lifecycle و حداقل یک root share observation معتبر را می‌خواهد. | readiness یک شرط admission برای ingestion جدید است؛ لزوماً نباید به‌عنوان شرط سلامت تمام شرکت‌های تاریخی بدون cutoff اعمال شود. |
| Legacy report versions | service نسخهٔ قبلی current را unset می‌کند، شمارهٔ نسخه را append می‌کند و supersedes را به آخرین نسخه وصل می‌کند. | «حداکثر یک current» native partial unique است؛ «دقیقاً یک current» برای هر report نیازمند policy برای reportهای draft/legacy است. chain integrity می‌تواند candidate بماند. |
| Canonical report versions | writer report/version/source revision identity، append-only numbering و supersession target same-report را کنترل می‌کند. | رکوردهای موجود باید با source policy و تاریخ شروع canonical writer تفکیک شوند؛ writer contract به‌تنهایی cutoff تاریخی را تعیین نمی‌کند. |
| Canonical approvals | `resolve_approval` active row، identity، kind و exact scope را بررسی می‌کند و ambiguity را رد می‌کند. | approval inactive/mismatched برای operation جدید رد می‌شود؛ برای رکوردهای تاریخی باید زمان اعتبار/approval history معلوم باشد. |
| Fiscal period alignment | canonical writer YTD start و BANK periodic month-end/3-6-9-12 rule را بررسی می‌کند. | این invariant فقط برای report type و دورهٔ مشخص اعمال می‌شود؛ به همهٔ financial_periods تعمیم داده نشود. |
| Share observations | correction identity same company/date، predecessor existence و no existing successor را بررسی می‌کند. | branching/root uniqueness تا حدی native unique index دارد؛ acyclicity و historical trigger state نیازمند بررسی DDL و migrationهای واقعی است. |
| Market observations | ingest path validates Jalali date, economic key, ticker/company identity, required close/value, integer nonnegative volume/trade_count, numeric precision, no overwrite. | OHLC algebraic consistency از کد دیده‌شده قابل ادعا نیست؛ close positivity هم در ingest شرط صریح نیست. |
| FX observations | positive finite rate، supported rate_type، complete valid Jalali identity یا Gregorian date، currency pair و conflict policy enforce می‌شوند. | candidateهای rate positivity/date completeness قوی‌اند، اما legacy records و rate types تاریخی باید scope شوند. |
| Ingestion audit | canonical writer شمارنده‌های accepted/duplicate/rejected را در CanonicalIngestionAudit می‌نویسد؛ market/FX و CODAL مسیرهای audit متفاوت دارند. | یک معادلهٔ عمومی برای records_found/inserted/updated/failed قابل فرض نیست؛ semantics per-source است. |

## 3. Candidate disposition update

| Candidate from DB-DES-054 | Updated evidence status | Decision needed before registry |
|---|---|---|
| CODAL company-period ownership | WRITE-PATH ENFORCED | تعیین cutoff و legacy exception برای historical scan |
| Current report version | WRITE-PATH MAINTAINS ONE; DB INDEX MAXIMUM ONE | آیا report قدیمی/بدون نسخه یا zero-current مجاز است؟ |
| Canonical version append-only/supersession | WRITE-PATH ENFORCED FOR NEW CANONICAL WRITES | تعیین دامنه و legacy cutoff؛ بررسی acyclic chain |
| Active exact-scope approvals | WRITE-PATH ENFORCED FOR NEW CANONICAL OPERATIONS | آیا current active بودن باید برای historical facts هم لازم باشد یا فقط approval-at-write؟ |
| YTD/fiscal alignment | WRITE-PATH ENFORCED FOR SPECIFIC BANK PERIODIC RULES | تعریف query scope از همان report_type/temporal_type |
| Share correction identity | SERVICE ENFORCED; DB constraints partly support | migration trigger DDL and historic chain semantics |
| Market OHLC numeric/date/key admission | PARTIALLY WRITE-PATH ENFORCED | عدم وجود OHLC relational rule در مسیر ingest؛ owner decision if desired |
| FX positive/date/rate_type admission | WRITE-PATH ENFORCED | historic source/version cutoff and legacy exceptions |
| Ingestion count reconciliation | SOURCE-SPECIFIC, NOT UNIVERSAL | هر domain قرارداد audit مجزای خودش را لازم دارد |

## 4. Important non-inferences

1. Admission checks for new writes do not prove all historical rows satisfy the same policy.
2. Current active approval is not automatically equivalent to approval state at the time a historical fact was written.
3. Exactly-one-current report-version is not implied by a unique partial index.
4. The MarketDaily reader's preference for positive usable prices is not a write-time constraint on every stored market row.
5. The Market ingestion code validates numeric bounds but does not establish a mathematical OHLC invariant.
6. FX service's positive-rate rule is evidence for its ingestion contract, but historic rows created by earlier paths require version/cutoff review.
7. No universal equality among `records_found`, `records_inserted`, `records_updated`, `records_failed`, `records_duplicated` and canonical audit counts can be inferred across CODAL, MARKET, FX and EXCEL.
8. ORM/service source review does not prove that the local backup's DDL and data are identical to the currently checked-out source.

## 5. Next evidence step

قبل از ثبت query اجرایی:
1. برای هر candidate، اولین migration نسخه‌ای را مشخص کنیم که قاعده را در schema/trigger enforce می‌کند.
2. service/write-path introduction commit و cutoff تاریخی آن را مشخص کنیم.
3. مشخص کنیم preflight invariant، current-state invariant است یا admission-policy invariant با cutoff.
4. expected result را فقط از قرارداد مستقل/تصمیم مالک استخراج کنیم؛ از دادهٔ همان snapshot ناشناخته expected value نسازیم.
5. بعد از این، برای candidateهای قطعی query implementation ثابت و read-only proof طراحی شود.

## 6. Gate and change boundary

- G2 remains OPEN/BLOCKED; no executable query registry entry created.
- No SQL, query_id, expected result, comparator or fixture was authored.
- No database, snapshot, SQLite connection, schema, migration, trigger or application was accessed/executed.
- No tests were run.
- Source reviewed only through GitHub master files.
- Details supplement DB-DES-054 and DB-DES-041 Addendum 10.
