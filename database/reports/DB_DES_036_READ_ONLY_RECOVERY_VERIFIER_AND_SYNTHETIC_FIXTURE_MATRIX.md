# DB-DES-036 — قرارداد Verifier فقط‌خواندنی و ماتریس Fixtureهای مصنوعی

**Status:** DESIGN ONLY  
**Date:** 2026-12-09  
**Depends on:** DB-DES-034 و DB-DES-035  
**Scope:** اعتبارسنجی artifactهای Recovery و مقایسهٔ read-only یک SQLite snapshot با Manifest؛ فقط روی fixture یا backup مستقل و مجاز.  
**Out of scope:** پیاده‌سازی Verifier یا Recovery Runner، Migration، approval/signature service، اجرای Recovery، اتصال به دیتابیس عملیاتی و تغییر schema یا داده.

---

## 1. هدف و اصل طراحی

DB-DES-034 مرزهای Preflight و Recovery کنترل‌شده را تعیین کرد و DB-DES-035 قالب، serialization، canonicalization و digest artifactها را تعریف کرد. این سند قرارداد آزمون‌پذیر Verifier آینده را مشخص می‌کند تا:

1. artifactها پیش از هر دسترسی به SQLite از نظر envelope، schema، canonical bytes و digest بررسی شوند؛
2. binding بین Manifest، Preflight Report، snapshot و Authorization دقیقاً کنترل شود؛
3. inventory از SQLite فقط‌خواندنی و کامل جمع‌آوری و با Manifest مقایسه شود؛
4. data invariantها، integrity/FK و migration history مستقل از schema fingerprint ارزیابی شوند؛
5. هر وضعیت ناقص، ناشناخته، ناپایدار یا متناقض fail-closed شود؛
6. هیچ مسیر اعتبارسنجی به DDL/DML، تعمیر خودکار، patch کردن history یا تغییر فایل منبع منتهی نشود.

Verifier ابزار تشخیصی/اعتبارسنجی است، نه ابزار ترمیم. نتیجهٔ EXACT_MATCH نیز به‌تنهایی مجوز Recovery نیست.

## 2. مدل اجرا و مرز امنیتی

### 2.1 دو فاز مستقل

**Phase A — Artifact-only validation**

ورودی: Manifest، Preflight Report و در صورت نیاز Authorization. این فاز نباید SQLite را باز کند. ابتدا syntax و duplicate-key، سپس envelope/schema، typeها و enumها، canonicalization و digest، و در پایان referenceها و bindingهای متقاطع بررسی می‌شوند.

**Phase B — Snapshot verification**

ورودی: Manifest معتبر و snapshot/backup مشخص؛ Preflight Report موجود می‌تواند مرجع مقایسه باشد یا Report جدید ساخته شود. این فاز فقط مجاز به بازکردن snapshot در حالت read-only است. اتصال read-write، اجرای SQL ورودی آزاد، تغییر PRAGMA مؤثر بر فایل، ایجاد فایل جانبی کنار منبع و هر DDL/DML ممنوع است.

Phase B نباید برای کامل‌کردن artifact ناقص چیزی حدس بزند یا Manifest/Authorization را تغییر دهد. Report جدید باید ID مستقل داشته باشد.

### 2.2 تضمین عدم تغییر

- ورودی باید backup مستقل و تثبیت‌شده باشد؛ دیتابیس عملیاتی زنده ورودی مجاز نیست.
- از SQLite read-only open/URI استفاده شود؛ در صورت شکست، read-write fallback مطلقاً ممنوع است.
- پیش و پس از inventory، SHA-256 کل snapshot محاسبه و مقایسه شود. تغییر digest، ناتوانی در hash یا ناپایداری منبع نتیجه را BLOCKED می‌کند.
- queryهای داخلی فقط از فهرست ثابت و versioned ابزار انتخاب شوند؛ SQL دلخواه Manifest اجرا نشود.
- در حضور WAL/SHM، snapshot فقط وقتی قابل ارزیابی است که روش backup سازگار با SQLite و وضعیت فایل‌های همراه مستند باشد. کپی خام فایل اصلی بدون تعیین تکلیف WAL/SHM معتبر نیست.
- read-only mode جایگزین اثبات backup سازگار نیست؛ immutable snapshot mode نیز فقط برای backup تثبیت‌شده قابل بررسی است.

### 2.3 نتایج استاندارد

| نتیجه | معنا |
|---|---|
| ARTIFACT_INVALID | artifact از نظر syntax، schema، digest یا binding نامعتبر است |
| BLOCKED | ارزیابی به علت ناپایداری، unreadable بودن منبع یا پیش‌شرط مفقود ممکن نیست |
| INDETERMINATE | شواهد لازم موجود نیست یا تفسیر قطعی ممکن نیست |
| MISMATCH | شواهد قابل ارزیابی با Manifest/Policy تعارض دارند |
| EXPLAINED_VARIANCE | تمام اختلاف‌ها دقیقاً با variance مجاز و bounded در Manifest توضیح داده شده‌اند |
| EXACT_MATCH | تمام کنترل‌ها کامل و بدون variance تأیید شده‌اند |

اولویت نتیجهٔ Phase B: BLOCKED بر INDETERMINATE بر MISMATCH بر EXPLAINED_VARIANCE بر EXACT_MATCH غلبه دارد. ARTIFACT_INVALID در Phase A مانع ورود به Phase B است.

## 3. ترتیب الزامی اعتبارسنجی

### 3.1 Phase A — Artifact validation

1. سقف اندازه و تعداد artifactها کنترل شود؛ عبور از سقف BLOCKED است، نه مجوز parse ناقص.
2. UTF-8 معتبر، نبود BOM و JSON syntax کنترل شود.
3. duplicate key در تمام عمق objectها رد شود؛ انتخاب خاموش مقدار اول/آخر ممنوع است.
4. envelope شامل artifact_type، schema_version، artifact_id، created_at_utc، producer، payload و integrity بررسی شود.
5. artifact_type و schema_version باید دقیقاً در registry پشتیبانی‌شده باشند؛ نسخهٔ ناشناخته یا security-critical field ناشناخته رد شود.
6. typeها، enumها، required/optional fields، محدودیت طول و قالب شناسه‌ها طبق schema همان نسخه کنترل شوند.
7. timestampها باید UTC و در قالب canonical پذیرفته‌شده باشند؛ timezone مبهم یا offset غیرمجاز رد شود.
8. floating-point، NaN/Infinity و مقدار خارج از محدوده رد شوند؛ هر فیلد عددی باید integer domain صریح داشته باشد.
9. canonical bytes طبق RFC 8785/JCS و محدودیت‌های DB-DES-035 بازسازی شوند؛ normalization ضمنی Unicode ممنوع است.
10. digest با domain prefix مختص artifact و حذف بخش self-referential integrity دوباره محاسبه شود.
11. referenceها، نسخه‌ها، digestها و شناسه‌های متقاطع Manifest، Report و Authorization کنترل شوند.
12. تنها پس از عبور کامل Phase A، Phase B مجاز است.

### 3.2 Phase B — Snapshot verification

1. استقلال backup و provenance آن کنترل شود.
2. hash اولیه و هویت snapshot و شواهد WAL/SHM ثبت شود.
3. snapshot در حالت read-only باز شود؛ fallback ممنوع است.
4. environment، نسخهٔ SQLite و قابلیت‌های لازم برای تفسیر inventory ثبت شوند.
5. raw inventory کامل از SQLite catalog و PRAGMAهای فقط‌خواندنی مجاز جمع‌آوری شود.
6. objectهای پشتیبانی‌شده canonicalize و object digest و root fingerprint محاسبه شوند.
7. queryهای ثابت و versioned برای integrity، FK، history و data invariantها اجرا شوند.
8. هر نتیجه با Manifest و policy دقیق آن مقایسه شود.
9. hash نهایی snapshot محاسبه شود؛ عدم برابری با hash اولیه BLOCKED است.
10. Report جدید شامل نتایج خام، limitations، provenance، نسخهٔ Verifier و build digest تولید شود.

### 3.3 قواعد نتیجه‌گیری

- MAX(version)، تعداد migrationها یا آخرین marker به‌تنهایی معیار lineage نیست.
- کل history مرتب‌شده باید با manifest همان lineage تطبیق داده شود.
- schema fingerprint، data invariant، integrity/FK و history چهار دسته شاهد مستقل‌اند.
- object ناشناخته یا غیرقابل canonicalize هرگز بی‌صدا حذف نمی‌شود.
- variance فقط وقتی EXPLAINED_VARIANCE است که object/field، مقدار observed، مقدار expected، دامنهٔ مجاز و علت در Manifest دقیقاً تعریف شده باشند.
- similarity score، درصد تطبیق یا رأی اکثریت برای عبور از mismatch ممنوع است.

## 4. قرارداد SQLite Inventory

### 4.1 Raw inventory الزامی

حداقل موارد زیر باید بدون حذف object ثبت شوند:

- تمام ردیف‌های قابل مشاهده در sqlite_schema شامل table، index، trigger و view با SQL خام؛
- table_xinfo برای هر جدول/view قابل introspection، با ترتیب ستون، type، nullability، default، PK ordinal و hidden/generated status؛
- index_list و index_xinfo، شامل uniqueness، ترتیب key، collation، sort direction، expression و partial predicate؛
- foreign_key_list برای هر جدول، شامل id/seq، parent، from/to، on_update، on_delete و match؛
- triggerهای متصل به جدول و SQL کامل آن‌ها؛
- view definitionها؛
- sqlite_sequence در صورت وجود و محتوای آن؛
- PRAGMA user_version و application_id؛
- وجود/عدم وجود catalog و خطاهای هر مرحلهٔ introspection.

sqlite_autoindex و objectهای داخلی SQLite باید با منشأ مشخص ثبت شوند؛ نباید با objectهای برنامه یکی دانسته یا بدون policy حذف شوند.

### 4.2 Canonical representation

- raw SQL عیناً حفظ شود؛ بازنویسی SQL با regex ساده ممنوع است.
- parsed representation فقط برای constructهایی معتبر است که parser پشتیبانی‌شده بدون ابهام تفسیر کند.
- construct ناشناخته، virtual table/module ناشناخته یا جزئیات غیرقابل introspection باید INDETERMINATE/MISMATCH شود؛ fingerprint ناقص نباید کامل معرفی شود.
- ترتیب ستون‌ها، کلیدها و اجزای معنایی index حفظ شود؛ فقط مجموعهٔ objectها بر اساس (object_type, object_name) مرتب می‌شود.
- canonicalizer دارای ID و نسخهٔ دقیق است؛ تغییر canonicalization نیازمند نسخه و fixtureهای سازگاری است.
- root fingerprint فقط از objectهای canonical و کامل ساخته می‌شود. raw capture و limitations نیز حفظ می‌شوند.

### 4.3 تفکیک Schema و Data

Schema fingerprint محتوای ردیف‌های business table را اثبات نمی‌کند. هر data invariant باید شناسه، نسخه، پارامترهای typed، query implementation ثابت، comparator و expected result داشته باشد. فقط query IDهای داخلی و versioned مجازند. SQL آزاد یا expression دلخواه از Manifest نباید اجرا شود.

## 5. قرارداد Migration History

Verifier باید وجود/عدم وجود جدول history، schema دقیق، تعداد و تمام ردیف‌های مرتب‌شده، duplicate version، gap، ترتیب غیرمنتظره، نام migration ناسازگار، خطای خواندن و evidence prefix را ثبت کند.

قواعد قطعی:

1. Clean lineage فقط با تمام tupleهای exact و manifest معتبر پذیرفته می‌شود.
2. Legacy-v9 بدون evidence معتبر v1–v8 قابل پذیرش یا upgrade نیست؛ marker v9 و continuation prefix را ثابت نمی‌کند.
3. History غایب/خالی همراه schema غیرخالی، adopted baseline خودکار نیست و hard stop می‌شود.
4. history ناقص، mixed، دارای gap، نسخهٔ اضافه یا نام متفاوت mismatch است.
5. تا زمان بازیابی artifact تاریخی واقعی و قابل hash، fixture مثبت legacy-v9 برای prefix v1–v8 ساخته نمی‌شود؛ fixture منفی برای رد prefix opaque/ناقص الزامی است.
6. Verifier هرگز history را درج، حذف، مرتب، rename یا repair نمی‌کند.

## 6. Authorization و استفاده از نتیجه

- Authorization فقط پس از موفقیت کامل Artifact validation و Preflight verification بررسی می‌شود.
- APPROVE_EXACT_SCOPE باید به snapshot ID/hash، Manifest ID/version/hash، Report ID/hash، operation IDs/hash مرتب، postconditions و restore plan bind شده باشد.
- تغییر هر binding، انقضای authorization یا تفاوت scope باعث رد آن می‌شود.
- Authorization نمی‌تواند BLOCKED، INDETERMINATE، MISMATCH یا evidence مفقود را waive کند.
- Verifier فقط اعتبار ساختاری binding را اعلام می‌کند؛ هویت approver یا امضای دیجیتال تنها با زیرساخت مستقل و قابل اعتماد قابل تأیید است. رشتهٔ نام approver احراز هویت نیست.
- حتی Authorization معتبر نیز Recovery را اجرا نمی‌کند؛ اجرا نیازمند ابزار و مجوز مستقل است.

## 7. مدل خطا و رفتار Fail-Closed

| وضعیت | نتیجه | رفتار الزامی |
|---|---|---|
| JSON خراب، duplicate key، UTF-8/BOM نامعتبر | ARTIFACT_INVALID | توقف پیش از SQLite |
| schema/type ناشناخته یا field امنیتی ناشناخته | ARTIFACT_INVALID | توقف پیش از SQLite |
| digest یا cross-reference نامعتبر | ARTIFACT_INVALID | توقف پیش از SQLite |
| snapshot ناپایدار یا hash ابتدا/انتها متفاوت | BLOCKED | بستن اتصال؛ عدم retry خودکار |
| backup/WAL provenance ناکافی | BLOCKED | عدم inventory قطعی |
| SQLite unreadable یا permission denied | BLOCKED | بدون read-write fallback |
| canonicalization ناقص یا construct ناشناخته | INDETERMINATE | عدم صدور EXACT_MATCH |
| object/FK/history ناسازگار | MISMATCH | عدم repair یا حذف |
| invariant ناموجود/غیرقابل اجرا | INDETERMINATE | عدم فرض قبولی |
| variance دقیقاً allowlist شده | EXPLAINED_VARIANCE | ثبت مقدار خام و قاعده |
| همهٔ کنترل‌ها کامل و بدون اختلاف | EXACT_MATCH | فقط نتیجهٔ تطبیق؛ نه مجوز اجرا |

هر خطا باید مرحله، check ID، نوع خطا، evidence قابل ثبت و limitation را گزارش کند. secret، credential و دادهٔ business غیرضروری نباید در log درج شوند.

## 8. ماتریس Fixtureهای Synthetic

تمام fixtureها باید در مسیر موقت ایزوله و با دادهٔ کاملاً مصنوعی ساخته شوند. هیچ fixtureای نباید از DB عملیاتی، backup واقعی کاربر یا فایل موجود پروژه کپی شود. هر تست فایل مستقل داشته باشد.

### 8.1 Artifact و Serialization

| ID | سناریو | انتظار |
|---|---|---|
| V01 | Manifest معتبر و digest صحیح | قبول Phase A |
| V02 | Report معتبر و bind‌شده به Manifest | قبول Phase A |
| V03 | Authorization با تمام bindingهای exact | اعتبار ساختاری؛ بدون action |
| V04 | duplicate key در عمق تو‌در‌تو | ARTIFACT_INVALID |
| V05 | UTF-8 نامعتبر یا BOM | ARTIFACT_INVALID |
| V06 | floating-point، NaN یا Infinity | ARTIFACT_INVALID |
| V07 | schema version یا artifact type ناشناخته | ARTIFACT_INVALID |
| V08 | security-critical field ناشناخته | ARTIFACT_INVALID |
| V09 | تغییر payload بدون به‌روزرسانی digest | ARTIFACT_INVALID |
| V10 | domain prefix اشتباه در digest | ARTIFACT_INVALID |
| V11 | Report با Manifest ID درست ولی digest قدیمی | ARTIFACT_INVALID |
| V12 | Authorization متصل به snapshot/Report/operation دیگر | رد Authorization |
| V13 | timestamp غیر UTC یا مبهم | ARTIFACT_INVALID |
| V14 | ترتیب غیرcanonical آرایهٔ set-like | رد یا canonical mismatch طبق schema |

### 8.2 Snapshot و Read-only

| ID | سناریو | انتظار |
|---|---|---|
| V15 | SQLite synthetic سالم و backup identity معتبر | Phase B قابل اجرا |
| V16 | تغییر فایل بین hash ابتدا و انتها | BLOCKED |
| V17 | فایل غیر SQLite یا خراب | BLOCKED |
| V18 | read-only open ناموفق | BLOCKED؛ بدون fallback |
| V19 | WAL/SHM تعیین‌تکلیف‌نشده | BLOCKED |
| V20 | hash و byte length قبل/بعد برابر | invariant عدم mutation پاس |
| V21 | نام object یا metadata حاوی SQL تزریقی | فقط داده؛ هیچ SQL ورودی اجرا نشود |
| V22 | symlink/locator تغییرپذیر یا snapshot identity مبهم | BLOCKED تا تثبیت هویت |

### 8.3 Schema Inventory و Fingerprint

| ID | سناریو | انتظار |
|---|---|---|
| V23 | schema synthetic دقیقاً مطابق Manifest | inventory exact |
| V24 | ستون اضافه/مفقود یا ترتیب ستون متفاوت | MISMATCH |
| V25 | type/nullability/default/PK ordinal متفاوت | MISMATCH |
| V26 | uniqueness/order/collation متفاوت در index | MISMATCH |
| V27 | partial index یا expression index متفاوت | MISMATCH |
| V28 | trigger اضافه/مفقود یا SQL متفاوت | MISMATCH |
| V29 | view اضافه/مفقود یا definition متفاوت | MISMATCH |
| V30 | FK parent/column/action متفاوت | MISMATCH |
| V31 | CHECK یا generated expression ناشناخته | INDETERMINATE |
| V32 | object ناشناخته خارج از allowlist | MISMATCH |
| V33 | object مجاز با variance دقیق bounded | EXPLAINED_VARIANCE |
| V34 | sqlite_sequence متفاوت با policy | MISMATCH یا EXPLAINED_VARIANCE طبق policy |
| V35 | canonicalizer قادر به parse کامل SQL نیست | INDETERMINATE |
| V36 | ترتیب enumeration objectها عوض شود، معنا ثابت باشد | root fingerprint پس از sort ثابت |
| V37 | ترتیب ستون‌ها یا index keyها عوض شود | fingerprint متفاوت |

### 8.4 Data، Integrity و History

| ID | سناریو | انتظار |
|---|---|---|
| V38 | تمام data invariantهای synthetic پاس شوند | data checks pass |
| V39 | invariant شکست بخورد | MISMATCH |
| V40 | invariant ناشناخته/غیرقابل اجرا | INDETERMINATE |
| V41 | integrity_check یا FK check شکست بخورد | MISMATCH |
| V42 | clean history کامل و مطابق Manifest | history exact |
| V43 | gap، duplicate یا نام migration متفاوت | MISMATCH |
| V44 | history غایب/خالی با schema غیرخالی | hard stop؛ عدم adoption |
| V45 | legacy-v9 بدون prefix evidence v1–v8 | رد پذیرش؛ INDETERMINATE/BLOCKED |
| V46 | history مختلط clean و legacy-v9 | MISMATCH |
| V47 | migration version اضافه پس از آخرین مورد Manifest | MISMATCH |
| V48 | schema history متفاوت یا خواندن ناقص | MISMATCH یا BLOCKED طبق علت |
| V49 | schema exact ولی data invariant ناموفق | MISMATCH |
| V50 | schema/data pass ولی snapshot hash ناپایدار | BLOCKED |

### 8.5 Authorization و Report

| ID | سناریو | انتظار |
|---|---|---|
| V51 | authorization منقضی | رد Authorization |
| V52 | scope approval متفاوت از operation set | رد Authorization |
| V53 | Report ناقص یا cross-hash نادرست | ARTIFACT_INVALID |
| V54 | mismatch فنی همراه approval معتبر | همچنان رد؛ waiver ممنوع |
| V55 | limitation حل‌نشده | INDETERMINATE یا BLOCKED |
| V56 | exact match بدون Authorization | گزارش exact؛ بدون Recovery action |
| V57 | exact match با Authorization معتبر | گزارش authorization-valid؛ بدون Recovery action |
| V58 | failure هنگام تولید Report | snapshot دست‌نخورده؛ بدون mutation |

## 9. حداقل معیارهای پذیرش پیاده‌سازی آینده

1. Artifact-only validation بدون بازکردن SQLite قابل اجرا باشد.
2. duplicate key، digest، canonicalization و cross-reference هر سه artifact type آزموده شوند.
3. schema/field امنیتی ناشناخته permissive پذیرفته نشود.
4. تمام SQLite readها از مسیر read-only و queryهای ثابت انجام شوند؛ fallback وجود نداشته باشد.
5. raw و canonical inventory هر دو قابل بازبینی و به snapshot hash متصل باشند.
6. ستون، index، trigger، view، FK، CHECK و history در fixtureهای مثبت و منفی پوشش داده شوند.
7. schema، data invariant، integrity/FK و history مستقل ارزیابی شوند.
8. legacy-v9 فاقد evidence v1–v8 و adopted baseline fail-closed بمانند.
9. V01–V58 به تست مستقل یا تست پارامتری قابل trace تبدیل شوند؛ موارد negative-only صریح مشخص شوند.
10. hash و byte length snapshot قبل/بعد برابر باشند و هیچ فایل جانبی/تغییر ناخواسته ایجاد نشود.
11. در هیچ مسیر موفق یا خطا DDL/DML، migration، repair، history patch یا Recovery action رخ ندهد.
12. Report نسخهٔ Verifier، build digest، limitationها و نتیجهٔ هر check را ثبت کند.
13. تست‌ها فقط روی fixture موقت اجرا شوند؛ این معیارها مجوز اجرای ابزار روی DB عملیاتی نیستند.

## 10. Milestoneها و مرز مجوز

| Milestone | دامنه | پیش‌نیاز | وضعیت |
|---|---|---|---|
| A | Artifact schema/canonicalization validator و V01–V14 | DB-DES-035 | طراحی‌شده؛ پیاده‌سازی‌نشده |
| B | Read-only SQLite inventory و V15–V37 | A | طراحی‌شده؛ پیاده‌سازی‌نشده |
| C | Data/integrity/history checks و V38–V50 | B و evidence معتبر lineage | طراحی‌شده؛ پیاده‌سازی‌نشده |
| D | Authorization binding و V51–V58 | A تا C و تصمیم مستقل identity/signature | طراحی‌شده؛ پیاده‌سازی‌نشده |
| E | Recovery runner و اجرای عملیات مجاز | قرارداد و مجوز مستقل، backup/restore اثبات‌شده | خارج از دامنه |

این سند فقط طراحی Milestoneهای A تا D را تثبیت می‌کند. شروع هر پیاده‌سازی نیازمند Task اجرایی و مجوز مستقل است. Milestone E از قبولی Verifier نتیجه نمی‌شود و نیازمند تصمیم جداگانه است.

## 11. وابستگی‌ها و موارد حل‌نشده

- DB-DES-032/033 مرجع lineage و source-control evidence باقی می‌مانند. بازیابی artifact واقعی prefix legacy-v9 v1–v8 همچنان باز است.
- canonicalizer کامل برای تمام extensionها و constructهای SQLite ادعا نمی‌شود؛ دامنهٔ پشتیبانی باید versioned و صریح باشد.
- روش امن تشخیص snapshot immutable و backup همراه WAL/SHM باید در پیاده‌سازی با fixture و مستندات SQLite اثبات شود.
- سقف اندازهٔ artifact، تعداد objectها، timeout و resource limits باید در configuration نسخه‌دار تعیین شوند.
- هویت approver و امضای دیجیتال به زیرساخت واقعی و تصمیم مستقل نیاز دارد.
- این سند Manifest معتبر CLEAN یا LEGACY_V9 ایجاد نمی‌کند؛ وجود قرارداد Verifier به معنی وجود baseline قابل اعتماد نیست.

## 12. وضعیت و مرزبندی

- DB-DES-036 صرفاً DESIGN ONLY است.
- هیچ کد، JSON Schema اجرایی، Verifier، Recovery Runner، Migration، ORM، Trigger، schema، history، approval، داده یا دیتابیس تغییر نکرد.
- هیچ تست، اسکریپت، برنامه یا فرمانی اجرا نشد و هیچ دیتابیس عملیاتی باز یا بررسی نشد.
- Stage 7، STAGE7_MASTER_WORKING_PACKET.md، reply.md و zErrors.md دست‌نخورده ماندند.
- Task 033 همچنان 6/8 (75%) و شاخص وزنی Database همچنان 65% است؛ این سند هیچ معیار Workbook acceptance را نمی‌بندد.
- Milestone E و هر Recovery اجرایی همچنان فاقد مجوز پیاده‌سازی‌اند.

## 13. تأیید GitHub

- Creation commit: d837ed7ae5d82a8b9db28654699b287185bd6b0d.


## 14. Amendment 1 — SQLite compatibility constraints (2026-12-09)

This section incorporates DB-DES-037 as normative design constraints for any future Milestone A–D implementation. Where an earlier generic statement could be read more permissively, this amendment controls.

### 14.1 Snapshot and WAL contract

- Phase B MUST consume a separately identified, stable snapshot; a live application database is not an eligible input.
- A plain copy of the main database file MUST NOT be treated as a consistent backup when WAL may contain committed state. Snapshot provenance must identify the SQLite-consistent backup method or the exact coordinated main/WAL/SHM artifact set.
- mode=ro is not proof that opening the database cannot create or alter sidecar files. The verifier environment must prevent writes beside the source artifact and report any sidecar or metadata change as BLOCKED.
- immutable=1 is permitted only when independent evidence establishes that the snapshot is stable and cannot change during verification. It MUST NOT be used as a generic workaround for WAL/read-only failures.
- Before/after hashes remain necessary but do not replace snapshot-consistency evidence.

### 14.2 Capability preflight

- Before inventory, record SQLite runtime version and, when available, source/build identity and relevant compile options.
- A versioned capability profile must probe every required introspection feature. Missing table_xinfo, table_list, index_list, index_xinfo, or required output columns must produce INDETERMINATE/BLOCKED according to the missing requirement; silent fallback to a weaker inventory is prohibited.
- Empty or unrecognized PRAGMA output must not be interpreted as proof that an object or feature is absent.

### 14.3 Index and schema SQL evidence

- Preserve exact sqlite_schema.sql text for indexes and virtual-table declarations as raw evidence.
- index_list and index_xinfo are complementary metadata, not a complete reconstruction of expression-index expressions or partial-index predicates.
- Semantic canonicalization of expression/partial index SQL is allowed only with a complete, explicitly versioned parser for the supported grammar. Otherwise retain raw SQL and return INDETERMINATE for semantic equivalence; regex-based rewriting or guessed normalization is prohibited.
- Preserve key-column order, DESC, collation, expression markers, and key-versus-auxiliary distinction.

### 14.4 Virtual tables and extensions

- Inventory virtual-table declarations, module names, associated shadow-table classification, and raw creation SQL separately from ordinary tables.
- Do not load extensions or invoke unknown virtual-table modules to complete inventory.
- Without an explicitly supported module and safe-read contract, do not query virtual-table contents and do not issue EXACT_MATCH. Catalog capture may continue, with the limitation recorded as INDETERMINATE/BLOCKED.

### 14.5 Fixed PRAGMA/query allowlist

- The verifier must use a fixed, versioned allowlist of catalog queries and introspection PRAGMAs. Manifest-supplied SQL is never executable.
- PRAGMA assignment forms and state-changing operations (including journal-mode setters, WAL checkpoint, optimize, and vacuum operations) are forbidden.
- foreign_key_check and integrity_check remain distinct checks with explicit expected-result parsing; silence or successful statement execution alone is not evidence of success.

### 14.6 Required synthetic regression cases

Extend the future fixture/test plan to cover independently: (a) WAL snapshot with a coordinated sidecar set; (b) source directory where sidecar creation is prevented; (c) mutable snapshot incorrectly presented as immutable; (d) runtime lacking a required introspection capability; (e) expression index and partial index whose SQL predicates differ; (f) unknown virtual-table module and its shadow tables; (g) unknown/state-changing PRAGMA rejection; and (h) source hash/metadata stability failure.

These cases refine the existing V01–V58 matrix; they do not authorize access to a project database or implementation of Milestone E.

### 14.7 Authorization boundary

This amendment remains DESIGN ONLY. Implementation of Milestones A–D still requires a separately registered and authorized implementation task limited to disposable synthetic fixtures. Milestone E and all operational recovery remain out of scope and require separate explicit authorization.
