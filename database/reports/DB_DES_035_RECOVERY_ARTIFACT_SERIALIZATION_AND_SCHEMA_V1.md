# DB-DES-035 — قرارداد Serialization و Schema نسخه‌دار برای Recovery Manifest و Preflight Report

تاریخ: 2026-12-09  
وضعیت: DESIGN ONLY — بدون مجوز پیاده‌سازی یا recovery  
محدوده: تعریف قرارداد دقیق داده، serialization، canonicalization، hash و اعتبارسنجی برای artifactهای DB-DES-034  
مراجع: DB-DES-029 تا DB-DES-034؛ به‌ویژه DB-DES-032، DB-DES-033 و DB-DES-034

## 1. هدف و مرز

DB-DES-034 محتوای لازم برای Recovery Manifest و Preflight Report را تعیین کرد، اما برای ساخت verifier مستقل هنوز قرارداد serialization کافی نبود. این سند شکل نسخه‌دار artifactها و قواعد تولید/اعتبارسنجی hash را مشخص می‌کند تا دو پیاده‌سازی مستقل، از ورودی یکسان به خروجی canonical و digest یکسان برسند.

این سند فقط قرارداد طراحی است. نه JSON Schema اجرایی تولید می‌کند، نه verifier یا recovery tool می‌سازد، نه manifest واقعی برای هیچ دیتابیس صادر می‌کند و نه مجوز تغییر history یا schema می‌دهد.

## 2. اصول پایه و نسخه‌بندی

سه artifact مستقل تعریف می‌شوند:

1. **Recovery Manifest**: انتظارهای از پیش تعیین‌شده و مبتنی بر evidence مستقل.
2. **Preflight Report**: مشاهدهٔ immutable از یک backup/snapshot و نتیجهٔ تطبیق آن با یک Manifest مشخص.
3. **Recovery Authorization**: تأیید مالک برای عملیات دقیق روی backup، Manifest و Report مشخص.

هر artifact باید این envelope مشترک را داشته باشد:

| فیلد | نوع | الزام | معنا |
|---|---|---|---|
| `artifact_type` | string | اجباری | یکی از `recovery_manifest`، `preflight_report`، `recovery_authorization` |
| `schema_version` | string | اجباری | نسخهٔ قرارداد ساختاری، فعلاً `1.0.0` |
| `artifact_id` | string | اجباری | شناسهٔ پایدار و یکتا؛ مستقل از filename |
| `created_at_utc` | string | اجباری | RFC 3339 UTC با پسوند `Z` |
| `producer` | object | اجباری | نام ابزار، نسخه و build identity |
| `payload` | object | اجباری | محتوای مختص artifact |
| `integrity` | object | اجباری | الگوریتم، canonicalization و digest |

قواعد نسخه:
- تغییر سازگارِ افزایشی که مصرف‌کنندهٔ قدیمی بتواند طبق سیاست صریح فیلد ناشناخته آن را تحمل کند، افزایش MINOR است.
- تغییر معنایی، حذف/تغییر نوع فیلد، تغییر canonicalization یا تغییر معنای hash، MAJOR جدید می‌خواهد.
- اصلاح متن/توضیح بدون تغییر قرارداد داده، PATCH است.
- مصرف‌کننده باید MAJOR ناشناخته را رد کند. در V1، فیلد ناشناخته در payloadهای امنیتی/تطبیقی به‌صورت پیش‌فرض رد می‌شود؛ فقط extension namespace صریح و allowlisted قابل قبول است.
- `artifact_type` و `schema_version` هیچ‌گاه از filename یا مسیر فایل استنتاج نمی‌شوند.

## 3. قواعد عمومی نوع و serialization

### 3.1 انواع

- شناسه‌ها و enumها رشته‌اند؛ مقدار خالی یا whitespace-only ممنوع است.
- زمان‌ها رشتهٔ RFC 3339 در UTC و با `Z` هستند؛ timezone محلی و timestamp بدون offset ممنوع است.
- تعدادها، ordinalها و versionهای فیزیکی integer غیرمنفی‌اند؛ Boolean به‌جای integer پذیرفته نیست.
- اندازه‌ها بر حسب byte و integer هستند.
- digestها رشتهٔ lowercase hexadecimal با طول متناسب الگوریتم‌اند؛ برای SHA-256 دقیقاً 64 کاراکتر.
- مقدار ناموجود با `null` نمایش داده می‌شود؛ رشتهٔ خالی، `0` و `null` قابل جایگزینی با یکدیگر نیستند.
- floating-point، NaN و Infinity در artifactهای V1 ممنوع‌اند. مقادیر اندازه‌گیری/داده‌ای که لازم‌اند باید با نوع integer یا رشتهٔ decimal canonical و قرارداد مستقل تعریف شوند.
- مسیر فایل محلی، username یا متن آزاد به‌تنهایی هویت artifact یا evidence نیست؛ شناسه و digest لازم‌اند.

### 3.2 Canonical JSON

V1 از JSON UTF-8 و قواعد canonicalization مبتنی بر RFC 8785 (JCS) استفاده می‌کند، با محدودیت‌های دامنه‌ای این سند:
- ورودی ابتدا باید JSON معتبر و بدون کلید تکراری باشد؛ parser موظف است duplicate key را رد کند.
- UTF-8 معتبر الزامی است؛ BOM مجاز نیست.
- کلیدهای object طبق JCS مرتب می‌شوند؛ ترتیب آرایه‌ها حفظ می‌شود و هر آرایه‌ای که از نظر معنایی set است باید پیش از serialization با کلید مرتب‌سازی تعریف‌شده در این سند مرتب شود.
- Unicode stringها به‌صورت خودکار NFC/NFD نمی‌شوند؛ متن دقیق ثبت‌شده حفظ می‌شود. فیلدهای enum/identifier باید از alphabet تعریف‌شده استفاده کنند.
- عددهای JSON فقط integer امن و غیرمنفی/مجاز طبق schema هستند؛ floating-point ممنوع است.
- whitespace بیرونی یا indentation در digest دخیل نیست؛ digest روی UTF-8 canonical bytes محاسبه می‌شود.
- فایل نمایشی می‌تواند pretty-printed باشد؛ canonical bytes جداگانه از همان object ساخته می‌شود.

### 3.3 Hash و domain separation

- الگوریتم پایه: SHA-256.
- digest روی canonical bytes محاسبه می‌شود، نه روی نام فایل، timestamp فایل‌سیستم یا JSON pretty-printed.
- هر نوع artifact prefix ثابت domain دارد تا digestهای انواع مختلف قابل اشتباه نباشند:
  - Manifest: `ANALYZER-RECOVERY-MANIFEST-V1\n`
  - Preflight: `ANALYZER-PREFLIGHT-REPORT-V1\n`
  - Authorization: `ANALYZER-RECOVERY-AUTHORIZATION-V1\n`
- فرمول: `SHA256(UTF8(domain_prefix) || canonical_payload_bytes)`.
- شیء `integrity` از محاسبهٔ digest خودش حذف می‌شود؛ در غیر این صورت self-reference ایجاد می‌شود. الگوریتم و canonicalization در envelope باقی می‌مانند و بخشی از domain/versioning هستند.
- هر object در inventory نیز digest مستقل با domain اختصاصی `ANALYZER-SQLITE-OBJECT-V1\n` دارد.
- digest فقط تمامیت بایت‌های canonical را اثبات می‌کند؛ منشأ artifact، هویت سازنده، صحت snapshot یا اختیار مالک را به‌تنهایی اثبات نمی‌کند.

## 4. قرارداد Recovery Manifest V1

### 4.1 ساختار payload

| مسیر | نوع | الزام | شرح |
|---|---|---|---|
| `manifest_id` | string | اجباری | UUID یا شناسهٔ immutable |
| `manifest_version` | string | اجباری | نسخهٔ مستقل Manifest، مانند `1.0.0` |
| `status` | enum | اجباری | `DRAFT`، `REVIEWED`، `APPROVED_FOR_MATCHING`، `RETIRED` |
| `target_lineage` | enum | اجباری | lineage دقیق مورد ادعا؛ نه مقدار حدسی |
| `source_evidence[]` | object[] | اجباری، حداقل 1 | شواهد مستقل سازندهٔ Manifest |
| `sqlite_compatibility` | object | اجباری | نسخه/محدودهٔ SQLite و compile/runtime requirements |
| `canonicalization` | object | اجباری | الگوریتم، نسخه و قواعد inventory |
| `expected_inventory` | object | اجباری | اشیای مورد انتظار و policyهای تطبیق |
| `data_invariants[]` | object[] | اجباری؛ خالی مجاز | queryهای read-only و invariantهای داده |
| `integrity_baseline` | object | اجباری | انتظار integrity/FK و نحوهٔ مقایسه |
| `postconditions[]` | object[] | اجباری؛ خالی فقط با توجیه | شروط بعد از recovery آینده |
| `recovery_scope` | object | اجباری | عملیات مجاز/ممنوع و محدودهٔ تغییر |
| `backup_restore` | object | اجباری | روش تهیه، نگهداری و بازیابی backup |
| `verifier_requirement` | object | اجباری | هویت/نسخه و digest ابزار verifier |
| `approval_policy` | object | اجباری | حداقل شرایط approval مستقل |

### 4.2 Source Evidence

هر evidence object باید شامل این موارد باشد:
- `evidence_id`: شناسهٔ یکتا درون Manifest؛
- `kind`: یکی از `source_control_commit`، `release_artifact`، `schema_snapshot`، `owner_attestation` یا `other_traceable_artifact`؛
- `locator`: شناسهٔ قابل بازیابی (برای Git commit، full commit SHA؛ برای artifact، URI/شناسهٔ مخزن)؛
- `sha256`: digest محتوای دقیق evidence؛
- `captured_at_utc`: زمان ثبت؛
- `provenance_note`: توضیح کوتاه منشأ و زنجیرهٔ نگهداری.

Evidence باید مستقل از دیتابیس ناشناخته باشد. Manifestی که تنها از روی همان snapshot ساخته شده باشد، مجاز به ادعای lineage تاریخی نیست.

### 4.3 Lineage

`target_lineage` فقط یکی از شناسه‌های versioned و صریح باشد، مانند:
- `CLEAN_V1`
- `LEGACY_V9_V1` فقط وقتی prefix v1–v8 با evidence معتبر بازیابی شده باشد.
- `CONTROLLED_RECOVERY_<stable-id>` برای recovery مستقل که lineage تاریخی CLEAN/LEGACY_V9 را اثبات نمی‌کند.

`ADOPTED_BASELINE`، `UNKNOWN` و `LEGACY_V9` بدون prefix اثبات‌شده نباید به‌عنوان lineage قابل upgrade تعریف شوند. Manifest برای legacy-v9 تا زمان evidence معتبر v1–v8 نمی‌تواند به وضعیت `APPROVED_FOR_MATCHING` برسد.

### 4.4 Expected Inventory

هر object به‌صورت رکورد typed ثبت شود:

| فیلد | نوع | شرح |
|---|---|---|
| `object_type` | enum | `table`، `index`، `trigger`، `view`، `sequence` |
| `object_name` | string | نام دقیق SQLite object |
| `attached_to` | string/null | جدول متصل؛ برای trigger الزامی |
| `requiredness` | enum | `REQUIRED`، `OPTIONAL`، `FORBIDDEN` |
| `canonical_definition` | object | representation ساختاری typed |
| `definition_sha256` | string | digest canonical definition |
| `variance_policy` | enum | `EXACT_ONLY`، `ALLOWLISTED_VARIANCE` |
| `allowed_variances[]` | object[] | موارد دقیق مجاز؛ فقط در حالت allowlist |

Canonical definition باید بر اساس object_type تفکیک شود:
- table: ترتیب ستون‌ها، type، nullability، default، PK ordinal، hidden/generated، CHECK، collation و table options؛
- index: unique، ترتیب key columns، expression، collation، sort order و partial predicate؛
- trigger: attached table، timing، event، WHEN و SQL body کامل؛
- view: SQL definition کامل؛
- sequence: مقدار ثبت‌شدهٔ sequence برای جدول متناظر.

ترتیب ستون‌ها و کلیدها معنایی است و نباید مرتب‌سازی الفبایی شود. مجموعهٔ objectها با tuple مرتب‌سازی `(object_type, object_name)` مرتب می‌شود. ترتیب FKهای یک جدول با ordinal و sequence منبع حفظ می‌شود. هیچ SQLی با regex ساده normalize یا از نظر معنایی بازنویسی نمی‌شود؛ raw SQL و parsed representation هر دو نگهداری می‌شوند.

Object ناشناخته فقط وقتی مجاز است که در allowlist Manifest با نام/نوع/hash یا قاعدهٔ دقیق bounded تعریف شده باشد. wildcard کلی برای trigger/index/view ناشناخته مجاز نیست.

### 4.5 Data invariants و Scope

هر invariant باید دارای `invariant_id`، query identifier/version، read_only=true، پارامترهای صریح، خروجی مورد انتظار، مقایسه‌گر، حد مجاز و توضیح باشد. SQL آزادِ دریافت‌شده از ورودی غیرقابل اعتماد نباید بدون allowlist و review اجرا شود.

Recovery scope باید فهرست عملیات را به شکل ordered typed steps تعریف کند؛ هر step شامل `operation_id`، نوع عملیات، objectهای هدف، ورودی‌های لازم، preconditions و postconditions است. `forbidden_operations` صریحاً شامل حدس history، درج نسخهٔ ساختگی، حذف object ناشناخته و تغییر backup اصلی است.

## 5. قرارداد Preflight Report V1

### 5.1 ساختار payload

| مسیر | نوع | الزام | شرح |
|---|---|---|---|
| `preflight_id` | string | اجباری | شناسهٔ immutable |
| `snapshot` | object | اجباری | هویت backup و hashهای قبل/بعد |
| `environment` | object | اجباری | OS/runtime/Python/SQLite/verifier |
| `manifest_reference` | object | اجباری | ID، version و digest Manifest |
| `observed_inventory` | object | اجباری | inventory خام و canonical snapshot |
| `schema_fingerprint` | object | اجباری | الگوریتم، canonicalizer و root digest |
| `object_results[]` | object[] | اجباری | نتیجهٔ هر object |
| `data_invariant_results[]` | object[] | اجباری؛ خالی مجاز | نتیجهٔ queryهای read-only |
| `integrity_results` | object | اجباری | integrity/FK و baseline comparison |
| `history_observation` | object | اجباری | ردیف‌های کامل history، بدون تفسیر پنهان |
| `limitations[]` | object[] | اجباری؛ خالی مجاز | خطاها، evidence مفقود و محدودیت‌ها |
| `match_result` | enum | اجباری | `EXACT_MATCH`، `EXPLAINED_VARIANCE`، `MISMATCH`، `INDETERMINATE`، `BLOCKED` |
| `recommendation` | object | اجباری | پیشنهاد فنی؛ بدون اجرای عملیات |
| `authorization_reference` | object/null | اجباری | در preflight اولیه null |

### 5.2 Snapshot identity

`snapshot` باید `snapshot_id`، منبع منطقی، backup artifact ID، اندازهٔ byte، SHA-256 قبل از inventory، SHA-256 پس از inventory، زمان تثبیت و روش backup را داشته باشد. هر دو digest باید برابر باشند؛ عدم برابری نتیجه را `BLOCKED` می‌کند.

مسیر محلی صرفاً locator است و هویت snapshot محسوب نمی‌شود. برای WAL، روش SQLite-aware و شناسهٔ snapshot سازگار باید ثبت شود؛ وجود یا عدم وجود WAL/SHM و نحوهٔ ادغام آن‌ها در backup مستند می‌شود.

### 5.3 Inventory و Fingerprint

`observed_inventory` باید هم `raw_capture` و هم `canonical_objects` را ثبت کند. raw capture برای ممیزی نگهداری می‌شود؛ canonical objects برای مقایسه و hash است. هیچ objectی صرفاً به علت خارج بودن از namespace برنامه حذف نمی‌شود.

Root fingerprint از فهرست مرتب‌شدهٔ `(object_type, object_name, object_digest)` ساخته می‌شود. digest هر object از canonical typed definition آن و domain prefix مربوط ساخته می‌شود. این fingerprint با data invariantها یکی نیست.

### 5.4 History observation

history به‌صورت آرایهٔ مرتب‌شدهٔ کامل از زوج `version` و `migration_name` ثبت می‌شود؛ به‌علاوهٔ وجود/عدم وجود جدول، ساختار جدول، تعداد ردیف‌ها و هر خطای خواندن. نتیجهٔ طبقه‌بندی lineage باید جداگانه ثبت شود و نباید جایگزین raw observation شود.

در مورد legacy-v9، گزارش باید صریحاً نشان دهد آیا evidence prefix v1–v8 وجود دارد؛ صرف v9 marker و continuation کافی نیست. در مورد history غایب/خالی با schema موجود، نتیجه باید hard stop باشد.

## 6. قرارداد Recovery Authorization V1

Authorization یک artifact مستقل است و نباید به‌صورت Boolean در Manifest یا Report درج شود. payload حداقل شامل:
- `authorization_id` و `authorization_version`؛
- `decision`: فقط `APPROVE_EXACT_SCOPE` یا `REJECT`؛
- `approver_identity` و `approved_at_utc`؛
- `snapshot_id` و SHA-256 backup؛
- Manifest ID/version/SHA-256؛
- Preflight ID/SHA-256؛
- فهرست دقیق ordered operation IDها و hash آن‌ها؛
- lineage/recovery target؛
- postcondition set/hash؛
- backup/restore plan ID/hash؛
- expiry یا شرط انقضا؛
- روش ثبت هویت/امضای قابل ممیزی طبق policy سازمانی.

تغییر در هر یک از bindingها، حتی اگر متن توضیحی باشد که در hash عملیات دخیل است، Authorization را نامعتبر می‌کند. Authorization هیچ‌گاه MISMATCH، INDETERMINATE، BLOCKED یا evidence مفقود را قابل قبول نمی‌کند. برای `EXPLAINED_VARIANCE`، varianceها باید تک‌به‌تک در scope و approval ذکر شوند.

این قرارداد روش احراز هویت یا زیرساخت امضای دیجیتال را انتخاب نمی‌کند؛ آن تصمیم باید پیش از پیاده‌سازی ابزار اجرایی و با توجه به قابلیت واقعی محیط گرفته شود. نام approver در یک رشتهٔ JSON به‌تنهایی امضای معتبر نیست.

## 7. قواعد اعتبارسنجی و رد

Verifier آینده باید به ترتیب:
1. envelope، artifact_type و schema_version را اعتبارسنجی کند؛
2. duplicate keys، UTF-8، انواع، enumها و timestampها را کنترل کند؛
3. canonical bytes و digest را دوباره محاسبه کند؛
4. سازگاری referenceها و hashهای متقاطع را کنترل کند؛
5. Manifest را از حیث evidence، lineage، وضعیت و policy بررسی کند؛
6. Report را به snapshot و Manifest دقیق bind کند؛
7. تمام object/data/integrity/history results را بررسی کند؛
8. نتیجه را طبق سخت‌گیرانه‌ترین finding تعیین کند؛
9. Authorization را فقط پس از قبولی مراحل پیشین بررسی کند.

ترتیب اولویت نتیجه: `BLOCKED` بر `INDETERMINATE` بر `MISMATCH` بر `EXPLAINED_VARIANCE` بر `EXACT_MATCH` غلبه دارد. نتیجهٔ بالاتر هرگز با رأی اکثریت یا امتیاز شباهت کنار زده نمی‌شود.

موارد رد قطعی:
- schema_version یا artifact_type ناشناخته؛
- digest نامعتبر یا mismatch؛
- duplicate JSON key؛
- unknown field در بخش امنیتی بدون extension allowlist؛
- source evidence فاقد digest/provenance؛
- hash snapshot قبل و بعد متفاوت؛
- inventory ناقص یا object ناشناخته؛
- history gap، نام ناسازگار، lineage مختلط یا prefix اثبات‌نشده؛
- query غیر read-only یا invariant بدون نسخه/شناسه؛
- approval متصل به artifact/snapshot/operation دیگری؛
- floating-point یا مقدار زمان غیر UTC؛
- هر attempt برای تعبیر Manifest ساخته‌شده از snapshot ناشناخته به‌عنوان اثبات lineage.

## 8. نمونهٔ ساختاری حداقلی (غیرقابل استفاده برای Recovery واقعی)

نمونهٔ زیر فقط shape را نشان می‌دهد؛ مقادیر placeholder، evidence واقعی نیستند و digest آن محاسبه نشده است. این نمونه نباید به‌عنوان Manifest معتبر، matchable یا قابل approval استفاده شود:

```json
{
  "artifact_type": "recovery_manifest",
  "schema_version": "1.0.0",
  "artifact_id": "example-only-not-valid",
  "created_at_utc": "2026-12-09T00:00:00Z",
  "producer": {
    "name": "example-verifier",
    "version": "0.0.0",
    "build_sha256": "0000000000000000000000000000000000000000000000000000000000000000"
  },
  "payload": {
    "manifest_id": "example-only-not-valid",
    "manifest_version": "1.0.0",
    "status": "DRAFT",
    "target_lineage": "CLEAN_V1",
    "source_evidence": [],
    "sqlite_compatibility": {},
    "canonicalization": {
      "format": "RFC8785-JCS",
      "version": "1"
    },
    "expected_inventory": {
      "objects": [],
      "unknown_object_policy": "REJECT"
    },
    "data_invariants": [],
    "integrity_baseline": {},
    "postconditions": [],
    "recovery_scope": {
      "operations": [],
      "forbidden_operations": ["GUESS_MIGRATION_HISTORY", "MODIFY_ORIGINAL_BACKUP"]
    },
    "backup_restore": {},
    "verifier_requirement": {},
    "approval_policy": {}
  },
  "integrity": {
    "algorithm": "SHA-256",
    "canonicalization": "RFC8785-JCS",
    "digest": "0000000000000000000000000000000000000000000000000000000000000000"
  }
}
```

خالی بودن evidence، inventory و بخش‌های الزامی در این مثال عمدی است تا روشن باشد نمونه، fixture مثبت یا manifest عملیاتی نیست.

## 9. سازگاری با DB-DES-034 و گام بعدی

- DB-DES-034 همچنان مرجع policy و مراحل Preflight/Recovery است؛ DB-DES-035 فقط representation دقیق‌تر آن را تعریف می‌کند.
- این سند ادعای وجود Manifest معتبر برای CLEAN یا LEGACY_V9 نمی‌کند.
- بازیابی evidence legacy-v9 v1–v8 همچنان شرط مستقل است؛ قرارداد serialization آن مانع را برطرف نمی‌کند.
- هیچ artifact اجرایی، verifier، recovery runner، signature service یا JSON Schema runtime ایجاد نشده است.
- پیاده‌سازی آینده باید ابتدا schema validator و canonicalization را روی fixtureهای synthetic بسازد و test کند؛ سپس read-only inventory verifier را فقط روی SQLite fixture/backup مستقل توسعه دهد. این کار نیازمند Task اجرایی و مجوز مستقل است.
- هیچ recovery یا migration روی دیتابیس عملیاتی مجاز یا انجام‌شده نیست.

## 10. وضعیت و مرزبندی

- DB-DES-035 صرفاً DESIGN ONLY است.
- هیچ کد، Runner، Migration، ORM، Trigger، schema، history، approval، داده یا دیتابیس تغییر نکرد.
- هیچ تست، اسکریپت، برنامه یا فرمانی اجرا نشد.
- Stage 7، `STAGE7_MASTER_WORKING_PACKET.md`، `reply.md` و `zErrors.md` دست‌نخورده ماندند.
- Task 033 همچنان 6/8 (75%) و شاخص وزنی Database همچنان 65% است؛ این سند هیچ معیار Workbook acceptance را نمی‌بندد.
- Milestone C و recovery اجرایی همچنان فاقد مجوز پیاده‌سازی‌اند.

## 11. تأیید GitHub

- Creation commit: `d797fca356447d46effd6cc642e011e968183307`.
- Verification metadata commit: `f7fb7dd56d30fd099005330800a0e931e94fc49c`.
