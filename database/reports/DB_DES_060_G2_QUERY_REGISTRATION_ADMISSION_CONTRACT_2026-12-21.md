# DB-DES-060 — G2 Query Registration Admission Contract

تاریخ: 2026-12-21  
وضعیت: DESIGN CONTRACT — DRAFT; G2 OPEN; NO EXECUTABLE QUERY PROMOTED  
دامنه: تعریف دروازهٔ پذیرش یک candidate به Registry اجرایی G2 با اتکا به DB-DES-041 و شواهد DB-DES-054 تا DB-DES-056

## 1. نتیجهٔ اجرایی

این سند قرارداد تصمیم‌گیری برای انتقال یک candidate از inventory شواهد به Registry اجرایی را تثبیت می‌کند. این سند خود Registry اجرایی نیست و هیچ SQL یا query implementation قابل اجرا تعریف نمی‌کند.

اصل حاکم: یک write-path rule فقط وقتی می‌تواند invariant تاریخی شود که scope، زمان شروع، legacy exception و expected-result contract مستقل و روشن باشند. migration introduction به‌تنهایی سلامت داده‌های قدیمی را ثابت نمی‌کند.

نتیجهٔ این مرحله:
- candidateهای DB-DES-054/055/056 به وضعیت‌های admission طبقه‌بندی شدند.
- قواعد native SQLite از business invariant جدا می‌مانند.
- هیچ query_id اجرایی، SQL، parameter schema، result schema، comparator یا expected result ایجاد/تصویب نشده است.
- G2 همچنان OPEN؛ Phase B همچنان NOT READY است.

## 2. State model

هر candidate دقیقاً یکی از وضعیت‌های زیر را می‌گیرد:

| State | Meaning | Permitted next action |
|---|---|---|
| NATIVE_CONTROL | پوشش اصلی از SQLite integrity/catalog/constraint است | فقط schema capability/inventory؛ ثبت به‌عنوان business invariant ممنوع |
| EVIDENCE_INCOMPLETE | منبع، cutoff، scope یا implementation evidence ناکافی است | تکمیل source/migration/service review |
| OWNER_POLICY_REQUIRED | semantics، retroactivity یا exception نیازمند تصمیم مالک است | ثبت تصمیم صریح؛ تا آن زمان query ممنوع |
| CONTRACT_READY_FOR_REVIEW | semantics و scope مستند است، اما قرارداد query هنوز review نشده | تکمیل query-specific schemas و proof |
| REGISTRY_APPROVED | تمام معیارهای پذیرش §4 با evidence مستقل تأیید شده‌اند | فقط implementation ثابت و versioned مجاز است |
| IMPLEMENTED_SYNTHETIC_ONLY | implementation فقط با fixture مصنوعی آزموده شده است | اجرای تست synthetic؛ بدون ادعای سلامت DB واقعی |
| OPERATIONAL_EVIDENCE_PENDING | implementation پذیرفته شده اما اجرای واقعی مجوز/ورودی مستقل می‌خواهد | هیچ اتصال به operational DB بدون مجوز جداگانه |

Stateها مترادف PASS نیستند. نبود query یا نبود ورودی به‌معنی INDETERMINATE است، نه موفقیت.

## 3. Candidate admission matrix

| Candidate family | Current evidence | Admission state | Reason / blocking decision |
|---|---|---|---|
| SQLite CHECK/UNIQUE/FK integrity | ORM + migration source | NATIVE_CONTROL | با inventory و integrity/FK check پوشش داده شود؛ duplicate query موازی نسازیم |
| CODAL company-period ownership | Service write-path equality | OWNER_POLICY_REQUIRED | cutoff و استثنای رکوردهای قدیمی/منابع دیگر تعیین نشده |
| Report current-version cardinality | Partial unique index + writer transition | OWNER_POLICY_REQUIRED | index فقط حداکثر یک را می‌دهد؛ صفر-current برای draft/legacy نامشخص است |
| Canonical version/supersedes chain | Writer append-only and same-report checks | OWNER_POLICY_REQUIRED | cutoff تاریخی، cycle semantics و legacy chain exceptionها تعیین نشده |
| Approval active/exact scope | New-operation resolver | OWNER_POLICY_REQUIRED | باید بین approval-at-write و current-active تفکیک شود |
| BANK periodic YTD/fiscal alignment | Specific writer admission rule | CONTRACT_READY_FOR_REVIEW | فقط report/temporal scope مشخص؛ cutoff و تاریخی‌بودن هنوز نیازمند تأیید |
| Share correction identity/chain | Service + migration trigger source | EVIDENCE_INCOMPLETE | DDL نهایی و semantics تاریخی acyclicity/root باید تکمیل شود |
| Market Jalali identity completeness | Migration 10/11 trigger/index source + service | CONTRACT_READY_FOR_REVIEW | snapshot trigger proof و cutoff/legacy handling لازم است |
| Market OHLC algebraic validity | No explicit write-path enforcement found | OWNER_POLICY_REQUIRED | نباید invariant فرض شود؛ null/zero/partial OHLC semantics نامشخص |
| FX positive finite rate/date/rate_type | Service + migration source | CONTRACT_READY_FOR_REVIEW | historical source cutoff و legacy exceptions باید دقیق شوند |
| Ingestion audit count reconciliation | Per-source writer behavior | EVIDENCE_INCOMPLETE | هیچ معادلهٔ عمومی معتبر نیست؛ هر source contract مستقل لازم دارد |
| Template lifecycle graph | Migration trigger family + catalog model | EVIDENCE_INCOMPLETE | final trigger replacement and historical graph/cycle semantics require review |
| Provenance minimum cardinality | ORM/FK evidence only | OWNER_POLICY_REQUIRED | حداقل تعداد provenance و legacy/manual exceptions نامشخص |
| Dimension-set cardinality/key derivation | Model evidence | OWNER_POLICY_REQUIRED | semantics canonical_key and empty-set policy not established |

این ماتریس disposition طراحی است، نه نتیجهٔ اجرای query روی داده.

## 4. Mandatory admission package

هیچ candidateی به REGISTRY_APPROVED ارتقا نمی‌یابد مگر اینکه همهٔ موارد زیر به‌صورت قابل بازبینی موجود باشند:

1. **Invariant identity:** نام پایدار، دامنهٔ کسب‌وکار، مالک معنایی و توضیح دقیق predicate.
2. **Temporal scope:** نوع invariant (current-state یا admission-policy)، اولین cutoff معتبر و lineage-specific migration mapping.
3. **Legacy policy:** رفتار برای دادهٔ پیش از cutoff، null/unknown، manual entry، migration/backfill و رکوردهای فاقد provenance.
4. **Object dependency:** جدول/ستون/index/triggerهای مورد نیاز و capabilityهای لازم؛ عدم اتکا به نام‌های حدسی.
5. **Implementation identity:** query_id یکتا، query_version، implementation identifier ثابت و allowlist داخلی؛ Manifest هرگز SQL آزاد حمل نمی‌کند.
6. **Read-only proof:** ممنوعیت DDL/DML، PRAGMA assignment، ATTACH، extension loading، dynamic SQL و identifier injection؛ اثبات در مسیر اجرا.
7. **Typed parameters:** نام، type، requiredness، nullability، bounds، enum و normalization.
8. **Result contract:** فیلدها، type، nullability، ordering، cardinality و حد/صفحه‌بندی.
9. **Expected-result provenance:** قرارداد مستقل یا policy مصوب؛ مقدار snapshot مورد آزمون منبع expected result نیست.
10. **Comparator:** فقط enum مجاز در DB-DES-039؛ تعریف دقیق equality/set/count و tolerance، در صورت مجاز بودن.
11. **Failure semantics:** unsupported/missing capability، malformed input، query error و incomplete output باید fail closed و INDETERMINATE/BLOCKED/ERROR شوند.
12. **Regression vectors:** synthetic positive، negative، boundary، legacy-cutoff، malformed-parameter و unsupported-capability cases.
13. **Version immutability:** تغییر predicate/schema/comparator مستلزم query_version جدید است؛ نسخهٔ قدیمی overwrite نمی‌شود.
14. **Independent review:** تطبیق source/migration evidence و تأیید semantics/expected result پیش از promotion.

## 5. Cutoff rules

- Migration version تنها به‌عنوان شاهد زمان ورود constraint به schema ثبت می‌شود؛ جایگزین cutoff داده نیست.
- برای هر lineage، clean version و historical-v9 version جداگانه نگهداری می‌شوند.
- Service introduction، SQLite migration introduction، row creation time و snapshot state چهار مفهوم مستقل‌اند.
- اگر timestamp/lineage evidence برای یک row قابل اتکا نیست، نتیجه باید UNKNOWN/INDETERMINATE باشد؛ نباید cutoff تخمینی اعمال شود.
- قاعده‌ای که فقط مسیر جدید را validate می‌کند، بدون تصمیم retroactivity نباید تمام دادهٔ قدیمی را fail کند.
- query باید violation rows/keys را با ordering قطعی گزارش کند؛ از expected count ثابت و حدسی استفاده نشود.

## 6. Implementation sequencing

1. تکمیل source/migration evidence برای candidateهای CONTRACT_READY_FOR_REVIEW.
2. تعیین policyهای لازم برای candidateهای OWNER_POLICY_REQUIRED؛ تا آن زمان آن‌ها executable نمی‌شوند.
3. انتخاب کوچک‌ترین candidate با semantics قطعی و scope محدود.
4. تعریف parameter/result schema و comparator قبل از نوشتن SQL.
5. ساخت implementation ثابت و read-only در verifier allowlist؛ SQL ورودی Manifest ممنوع.
6. synthetic regression در برابر fixtureهای pass/fail/legacy/unsupported.
7. review مستقل و سپس promotion نسخه‌دار به Registry.
8. operational snapshot evidence فقط پس از تکمیل مجوزها و gateهای مستقل Phase B.

## 7. Immediate next action

گام بعدی کم‌ریسک، تکمیل evidence برای دو candidate محدود و دارای source rule روشن است: Market Jalali identity completeness و FX rate/date validity. این کار باید DDL/trigger نهایی، replacement migration، service cutoff و legacy policy را کنار هم قرار دهد. تا وقتی snapshot inventory مالک در دسترس نباشد، ادعای وجود trigger در دیتابیس واقعی ممنوع است. پس از آن می‌توان برای candidate واجد شرایط query contract و synthetic implementation طراحی کرد.

## 8. Gate disposition and safety boundary

- G2: OPEN — admission contract drafted; no executable query registered.
- Phase B: NOT READY.
- Historical-v9 v28 forward upgrade: HOLD; no v29 allocation or execution.
- No operational database, backup, WAL/SHM or snapshot was opened.
- No SQL invariant query was executed; no database data was read or changed.
- No migration, ORM, trigger, schema or application behavior was changed.
- This document is source/design work only; it is not operational preflight evidence.
