# DB-DES-054 — Data Invariant Candidate Inventory and G2 Evidence Classification

تاریخ: 2026-12-21  
وضعیت: SOURCE-REVIEWED CANDIDATE INVENTORY — NOT AN EXECUTABLE REGISTRY; G2 OPEN  
دامنه: استخراج محدودیت‌های قابل مشاهده در ORM فعلی و طبقه‌بندی نامزدهای invariant برای طراحی G2  
مراجع: DB-DES-041، DB-DES-047، DB-DES-034، مدل‌های فعلی `src/models/*.py` در master

## 1. نتیجه اجرایی

بازبینی source مدل‌ها نشان می‌دهد بخشی از قواعد داده در سطح SQLite به‌صورت CHECK، UNIQUE، partial UNIQUE، FK و index تعریف شده‌اند. این قواعد را می‌توان از مسیر `PRAGMA integrity_check`، `PRAGMA foreign_key_check` و inventory دقیق schema پوشش داد؛ آن‌ها به‌خودی‌خود نیازمند Data Invariant Query نیستند.

در مقابل، چند خانواده invariant بین‌ردیفی/بین‌جدولی یا معنایی وجود دارد که constraintهای مدل به‌تنهایی آن‌ها را تضمین نمی‌کنند. این موارد فقط **نامزد بررسی و تصمیم‌گیری** هستند. از روی مدل نمی‌توان expected result، دامنه مجاز، exceptionهای تاریخی یا tolerance آن‌ها را حدس زد.

بنابراین:
- هیچ query_id، SQL، parameter schema، expected result یا comparator اجرایی ایجاد/تأیید نشده است.
- G2 همچنان OPEN/BLOCKED می‌ماند.
- هیچ دیتابیس، snapshot یا فایل SQLite باز نشده؛ هیچ query یا تستی اجرا نشده است.
- این سند صرفاً inventory مبتنی بر source فعلی است و اثبات نمی‌کند schema عملیاتی دقیقاً با ORM فعلی منطبق است.

## 2. روش و محدودیت شواهد

منابع، فایل‌های ORM فعلی در master هستند: `audit.py`, `canonical.py`, `canonical_share.py`, `entity.py`, `feed_profile.py`, `fx.py`, `market.py`, `normalized.py`, `normalized_provenance.py`, `period.py`, `report.py`, `share_action.py`, `template_catalog.py`.

ORM declaration یک شاهد source-level برای طراحی schema است؛ برای ادعای وجود constraint در فایل SQLite باید inventory همان snapshot و migration DDL تطبیق داده شود. همچنین برخی triggerها در migrationها تعریف می‌شوند و الزاماً در مدل ORM دیده نمی‌شوند. این سند هیچ‌یک را از روی حدس تکمیل نمی‌کند.

## 3. کنترل‌هایی که عمدتاً با SQLite integrity/catalog پوشش داده می‌شوند

| حوزه | شاهد source-level | پوشش native محتمل | مرز |
|---|---|---|---|
| Company identity | `Company`: unique ticker، partial unique codal_symbol، unique nullable national_id؛ FK به industries | UNIQUE/FK checks | مقدار NULL برای codal_symbol و national_id مجاز است؛ uniqueness آن‌ها به معنی completeness نیست. |
| Financial periods | `FinancialPeriod`: end_date >= start_date، period_type domain، unique company/fiscal_year/type/end_date | CHECK/UNIQUE/FK | هم‌خوانی با fiscal calendar شرکت یا طول واقعی دوره را اثبات نمی‌کند. |
| Reports/versions | `ReportVersion`: unique report/version_number و partial unique current version per report؛ FKها | UNIQUE/FK checks | وجود حداقل یک current version برای هر report از partial unique به‌تنهایی تضمین نمی‌شود. |
| Market daily | `MarketDaily`: unique company/trade_date و partial unique Jalali identity؛ تکمیل هم‌زمان اجزای Jalali و دامنه ماه/روز | CHECK/UNIQUE/FK | صحت قیمت‌ها، OHLC relation و معنای تاریخ/منبع را تضمین نمی‌کند. |
| FX rates | `FXRate`: unique Gregorian identity و partial unique Jalali identity؛ rate_type domain و تکمیل Jalali identity | CHECK/UNIQUE | positivity، جهت نرخ و سازگاری تاریخی/منبعی از این constraints قابل استنتاج نیست. |
| Normalized facts | `NormalizedFinancialFact`: unique business key و quality_status domain | CHECK/UNIQUE/FK | company/period/metric/report-version cross-consistency و provenance completeness جداست. |
| Canonical facts | `CanonicalFinancialFact`: unique fact identity؛ value_state/value_integer/value_origin، temporal_type/duration_basis، scenario domain | CHECK/UNIQUE/FK | سازگاری شرکت report version با company دوره و metric، یا semantic validity مقدار را تضمین نمی‌کند. |
| Canonical periods | `CanonicalFinancialPeriod`: temporal domain، component ranges، order/range، months_length semantics و unique identity | CHECK/UNIQUE/FK | تقویم جلالی واقعی و صحت روزهای ماه/کبیسه را از range روز 1..31 اثبات نمی‌کند. |
| Canonical shares | `CanonicalShareObservation`: nonnegative shares، Jalali component ranges، unique root identity، unique successor | CHECK/UNIQUE/FK | زنجیره supersedes بدون cycle و وجود یک root جاری در هر شرکت/تاریخ نیازمند بررسی جداگانه است؛ triggerهای تاریخی باید از DDL inventory شوند. |
| Template catalog | `template_catalog.py`: status/lifecycle, scope, bounds, order, unique keys, composite FKs و hash shape | CHECK/UNIQUE/FK | چرخه‌های supersedes، اتصال صحیح همه range/bindingها و semantics layout ممکن است فراتر از constraintهای محلی باشند. |
| Mapping/provenance | `normalized.py`, `normalized_provenance.py`: domain checks، unique keys، FKها و mutually-exclusive derived input source | CHECK/UNIQUE/FK | APPROVED بودن mapping برای fact، reviewer policy و completeness ورودی‌ها را کامل تضمین نمی‌کند. |

## 4. نامزدهای Data Invariant برای تصمیم و evidence بیشتر

این جدول query registry نیست و به معنی الزام قطعی اجرای همه موارد نیست.

| Candidate family | سؤال دقیقِ نیازمند تصمیم | چرا native constraints کافی نیستند؟ | وضعیت |
|---|---|---|---|
| Cross-entity ownership | آیا company_id در fact باید با company_id گزارش/period منطبق باشد؟ | FKها وجود هر parent را می‌سنجند، نه برابری company_id در چند parent مستقل را. | OWNER POLICY REQUIRED |
| Current report version cardinality | آیا هر report باید دقیقاً یک current version داشته باشد، یا صفر هم مجاز است؟ | partial unique حداکثر یک را تضمین می‌کند، نه حداقل یک را. | OWNER POLICY REQUIRED |
| Canonical supersedes chain | آیا هر مشاهده باید در زنجیرهٔ بدون cycle و با یک successor حداکثر قرار گیرد؟ چه چیزی root/current محسوب می‌شود؟ | uniqueness بعضی یال‌ها را محدود می‌کند، اما cycle و semantics زنجیره را کامل نمی‌کند. | SEMANTICS REQUIRED |
| Template lifecycle graph | آیا supersedes باید acyclic باشد و نسخه retired/approved چه محدودیت predecessor دارد؟ | self-reference check و unique successor به‌تنهایی cycleهای چندگرهی را رد نمی‌کنند. | SEMANTICS REQUIRED |
| Mapping approval linkage | آیا هر normalized fact باید mapping_decision داشته باشد و status آن APPROVED باشد؟ exception برای manual/legacy چیست؟ | FK nullable و status domain وجود دارد؛ الزام conditional/تاریخی تعریف نشده. | OWNER POLICY REQUIRED |
| Provenance cardinality | آیا هر normalized/canonical fact باید حداقل یک provenance input داشته باشد؟ برای factهای legacy چه استثنایی وجود دارد؟ | FK/unique مانع orphan می‌شوند اما حداقل یک child row را enforce نمی‌کنند. | OWNER POLICY REQUIRED |
| Canonical approval references | آیا هر approval_ref باید active باشد و scope_json با نوع عملیات منطبق باشد؟ | FK وجود approval row را تضمین می‌کند، نه active بودن یا تطبیق scope در زمان استفاده. | AUTHORIZATION POLICY REQUIRED |
| Feed profile domain ownership | آیا feed profile نسخه‌دار باید دقیقاً یک profile والد معتبر و domain-compatible داشته باشد؟ | بعضی uniqueness/domain checks موجود است؛ lifecycle/version consistency باید از مدل کامل و triggerها استخراج شود. | FURTHER SOURCE REVIEW |
| Ingestion audit reconciliation | آیا records_found باید برابر accepted+duplicate+rejected یا رابطه مشخص دیگری باشد؟ | مدل audit فقط nonnegative را تضمین می‌کند؛ معنای شمارنده‌ها از comment/نام فیلد قطعی نیست. | OWNER POLICY REQUIRED |
| Market OHLC validity | آیا high >= max(open,close,low)، low <= min(open,close,high)، volume/trade_count غیرمنفی و صفرها چگونه تفسیر شوند؟ | مدل فعلی این قیود را صریحاً تعریف نکرده است؛ nullability و domain semantics نیازمند تصمیم است. | OWNER POLICY REQUIRED |
| FX rate validity | آیا rate باید مثبت باشد؟ آیا currency pair و rate_type ترکیب‌های خاصی را مجاز می‌کنند؟ | مدل فعلی positive constraint یا allowlist pair ندارد؛ منبع و manual exception مهم‌اند. | OWNER POLICY REQUIRED |
| Period/fiscal alignment | آیا periodهای MONTH/QUARTER/ANNUAL باید دقیقاً با تقویم مالی شرکت و months_length سازگار باشند؟ | CHECK فعلی فقط ترتیب تاریخ و domain نوع را می‌سنجد. | CALENDAR POLICY REQUIRED |
| Canonical dimension membership | آیا هر dimension_set باید حداقل یک member داشته باشد و canonical_key دقیقاً از اعضا ساخته شود؟ | unique key و unique dimension per set وجود دارد؛ حداقل cardinality و key derivation enforce نشده است. | SEMANTICS REQUIRED |

## 5. مواردی که نباید بدون تصمیم به invariant تبدیل شوند

1. «تمام شرکت‌ها باید codal_symbol داشته باشند» — مدل nullable بودن را مجاز می‌داند و مالک نیز national_id را اختیاری تعیین کرده است؛ completeness rule را نمی‌توان تعمیم داد.
2. «هر report باید current version داشته باشد» — نیازمند تصمیم صریح درباره draft/failed/legacy reports است.
3. «تمام factها باید provenance داشته باشند» — nullable بودن برخی FKها و داده‌های تاریخی، policy استثنا را ضروری می‌کند.
4. «تمام مقادیر قیمت/نرخ باید مثبت باشند» — صفر، منفی، اصلاحیه، نرخ خاص یا مقدار placeholder باید از semantics منبع و policy روشن شود.
5. «تمام periodها باید ۱۲ ماه باشند» — مدل از دوره‌های ماهانه، فصلی، شش‌ماهه، نه‌ماهه، سالانه و TTM پشتیبانی می‌کند.
6. «تعداد رکوردهای ingestion باید جمع سادهٔ شمارنده‌ها باشد» — semantics شمارنده‌ها باید از writer/service قرارداد استخراج شود.
7. هیچ‌یک از queryهای data invariant نباید جایگزین `PRAGMA integrity_check`، `foreign_key_check` یا schema inventory شود.

## 6. مسیر بستن G2

ترتیب پیشنهادی، بدون اجرای query:

1. از migration DDL و service/writer code، قواعد واقعاً enforced و lifecycleهای واقعی را کنار ORM استخراج و cross-reference کنیم.
2. candidateها را به سه دسته تقسیم کنیم: (a) redundant با SQLite native integrity، (b) source-verifiable invariant با semantics قطعی، (c) owner-policy decision required.
3. فقط برای دسته (b)، implementation ثابت، read-only proof، parameter/result schema، comparator و regression vectors طراحی شود.
4. برای دسته (c)، تصمیم مالک ثبت شود؛ تا قبل از آن query تعریف نشود.
5. Registry اجرایی immutable/versioned جداگانه طراحی شود؛ DB-DES-041 تا زمان تصویب و پیاده‌سازی همچنان evidence registry باقی بماند.

## 7. Gate disposition

- G2: **OPEN — candidate inventory improved; executable registry absent**.
- SQLite integrity/FK: جدا از G2 و طبق manifest contract اجباری.
- Phase B: همچنان NOT READY طبق DB-DES-047.
- هیچ query اجرایی، SQL، verifier، fixture یا manifest ساخته نشد.
- هیچ code، migration، ORM، trigger، schema، database یا data تغییر نکرد.
- هیچ test، script، application یا SQLite connection اجرا نشد.
- این بررسی فقط source review از GitHub است؛ هیچ ادعایی دربارهٔ محتوای فایل محلی `tehran_stock.db` یا backup مطرح نمی‌کند.

## 8. Evidence references

- DB-DES-041 — Data Invariant Query Registry V1.
- DB-DES-047 — Recovery Gates G1–G10 Consolidated Readiness Review.
- DB-DES-034 — Controlled Recovery Preflight and Manifest Contract.
- Current master ORM sources listed in §2.



## 9. Addendum — service/write-path reconciliation

DB-DES-055، candidateهای این سند را با service/writer code تطبیق داد. شواهد قطعی write-path شامل company-period ownership در CODAL، readiness gate، current-version transition و append-only/supersession در report writer، active exact-scope approval resolution، YTD/fiscal alignment محدود به BANK periodic، share correction identity، Market date/key/value admission و FX positive-rate/date validation است.

این‌ها admission policy برای مسیرهای جدیدند و به‌تنهایی invariant سراسری برای تمام داده‌های تاریخی نیستند. خصوصاً current-version partial unique فقط حداکثر یک نسخه جاری را تضمین می‌کند؛ market ingestion رابطه ریاضی OHLC را صریحاً enforce نمی‌کند؛ و ingestion audit شمارنده‌ها semantics متفاوت per-source دارند. G2 همچنان OPEN است. جزئیات و مرزهای استنتاج در DB-DES-055 آمده‌اند.
