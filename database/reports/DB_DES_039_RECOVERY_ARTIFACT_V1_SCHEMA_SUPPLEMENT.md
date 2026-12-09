# DB-DES-039 — V1 Recovery Artifact Schema Supplement

**تاریخ:** 2026-12-10  
**وضعیت:** DESIGN ONLY — schema supplement پیشنهادی؛ بدون مجوز پیاده‌سازی  
**دامنه:** تکمیل schema ساختاری سه Artifact در DB-DES-035 برای بستن blockerهای DB-DES-038  
**مراجع:** DB-DES-034، DB-DES-035، DB-DES-036 و Amendment 1 سند DB-DES-038

## 1. هدف و اثر هنجاری

DB-DES-035 envelope مشترک و فهرست مفاهیم payloadها را تعیین کرده بود، اما schema کامل nested، required/optional/nullability، قواعد Authorization و semantics انقضا را مشخص نکرده بود. این supplement یک پیشنهاد ساختاری V1 برای هر سه Artifact ارائه می‌کند؛ بازبینی §13 نشان می‌دهد چند زیرساختار هنوز برای پیاده‌سازی مستقل به تعریف دقیق‌تر نیاز دارند.

این سند در صورت تصویب و پس از بسته‌شدن موارد §13، برای schema نسخهٔ `1.0.0` مرجع جزئیات ساختاری خواهد بود. تا آن زمان، DB-DES-038 §14.2 تا §14.6 به‌طور کامل بسته‌شده تلقی نمی‌شوند. تا زمان تصویب مستقل مالک، این سند DESIGN ONLY است و نباید به‌عنوان مجوز کدنویسی یا Recovery تفسیر شود.

**قاعدهٔ تفسیر:** «required» یعنی کلید باید وجود داشته باشد؛ «nullable» یعنی مقدار `null` صریحاً مجاز است؛ «optional» یعنی کلید می‌تواند حذف شود. مگر آنکه خلافش ذکر شود، تمام objectها closed-world هستند و فیلد ناشناخته را رد می‌کنند. آرایه‌ها ترتیب خود را حفظ می‌کنند، مگر آنکه در §7 صریحاً set-like و دارای sort key اعلام شده باشند.

## 2. قواعد مشترک و envelope

### 2.1 Envelope دقیق

هر Artifact دقیقاً این کلیدهای سطح بالا را دارد:

| Field | Type | Required | Constraint |
|---|---|---:|---|
| `artifact_type` | string enum | بله | یکی از سه مقدار جدول زیر |
| `schema_version` | string | بله | دقیقاً `1.0.0` |
| `artifact_id` | string | بله | شناسهٔ immutable، 1..128 کاراکتر، بدون whitespace ابتدا/انتها |
| `created_at_utc` | string | بله | RFC 3339 UTC با پسوند literal `Z` |
| `producer` | object | بله | مطابق §2.2 |
| `payload` | object | بله | schema وابسته به artifact_type |
| `integrity` | object | بله | مطابق §2.3 |

| Artifact | مقدار دقیق `artifact_type` |
|---|---|
| Manifest | `recovery_manifest` |
| Report | `preflight_report` |
| Authorization | `recovery_authorization` |

Envelope و تمام nested objectهای امنیتی closed-world هستند. هیچ extension دلخواهی در V1 وجود ندارد. افزودن فیلد، تغییر نوع یا تغییر semantics مستلزم نسخهٔ schema جدید است؛ این تصمیم از سیاست کلی versioning در DB-DES-035 محدودتر و برای V1 قطعی است.

### 2.2 Producer object

| Field | Type | Required | Constraint |
|---|---|---:|---|
| `tool_name` | string | بله | 1..128؛ شناسهٔ ابزار، نه مسیر اجرایی |
| `tool_version` | string | بله | نسخهٔ قابل‌ردیابی، 1..64 |
| `build_id` | string | بله | شناسهٔ build immutable، 1..128 |
| `build_sha256` | string | بله | 64 حرف lowercase hex |
| `source_revision` | string/null | بله | full source-control revision یا null در صورت عدم وجود |
| `runtime_id` | string/null | بله | شناسهٔ runtime/build environment یا null |

Producer provenance توصیفی است؛ هیچ‌یک از این فیلدها به‌تنهایی امضای دیجیتال یا اثبات هویت producer نیست.

### 2.3 Integrity object

| Field | Type | Required | Constraint |
|---|---|---:|---|
| `algorithm` | string | بله | دقیقاً `SHA-256` |
| `canonicalization` | string | بله | دقیقاً `RFC8785-JCS` |
| `canonicalization_version` | string | بله | دقیقاً `1` |
| `digest_scope` | string | بله | دقیقاً `ENVELOPE_WITHOUT_TOP_LEVEL_INTEGRITY` |
| `digest` | string | بله | 64 حرف lowercase hex |

Digest برابر است با SHA-256 روی domain prefix مختص نوع Artifact، سپس JCS UTF-8 bytes از کل envelope پس از حذف فقط عضو top-level به نام `integrity`. هیچ عضو دیگری حذف نمی‌شود. فرمول و prefixها عین DB-DES-035 §3.3 هستند. Integrity nested یا payload-only جایگزین این قاعده نیست.

### 2.4 انواع پایه

- تمام شناسه‌ها و enumها non-empty string هستند؛ مقادیر whitespace-only ممنوع‌اند.
- timestampها UTC و با `Z` هستند؛ offset غیرصفر، زمان محلی و زمان فاقد timezone رد می‌شوند.
- integerها در بازهٔ امن JSON و مطابق قید همان فیلد هستند؛ Boolean integer محسوب نمی‌شود.
- float، exponent-form عددی، NaN و Infinity ممنوع‌اند.
- digestهای SHA-256 دقیقاً 64 کاراکتر lowercase hex هستند.
- رشتهٔ خالی، صفر و null معنای متفاوت دارند؛ coercion ممنوع است.
- Unicode normalization انجام نمی‌شود.
- تمام enumها case-sensitive هستند.

## 3. Recovery Manifest payload

کلیدهای payload دقیقاً عبارت‌اند از:

| Field | Type | Required | Constraint |
|---|---|---:|---|
| `manifest_id` | string | بله | immutable ID، 1..128 |
| `manifest_version` | string | بله | semantic version |
| `status` | enum | بله | `DRAFT`, `REVIEWED`, `APPROVED_FOR_MATCHING`, `RETIRED` |
| `target_lineage` | string | بله | شناسهٔ دقیق lineage تعریف‌شده در registry مستقل lineage؛ مقدار آزاد یا حدسی ممنوع؛ registry و مقادیر مجاز هنوز باید تصویب شوند |
| `source_evidence` | array | بله | حداقل 1 عنصر |
| `sqlite_compatibility` | object | بله | طبق §3.2 |
| `canonicalization` | object | بله | طبق §3.3 |
| `expected_inventory` | object | بله | طبق §3.4 |
| `data_invariants` | array | بله | خالی مجاز |
| `integrity_baseline` | object | بله | طبق §3.5 |
| `postconditions` | array | بله | خالی فقط با دلیل ثبت‌شده |
| `recovery_scope` | object | بله | طبق §3.6 |
| `backup_restore` | object | بله | طبق §3.7 |
| `verifier_requirement` | object | بله | طبق §3.8 |
| `approval_policy` | object | بله | طبق §3.9 |

### 3.1 Source evidence

هر عضو `source_evidence[]` دقیقاً شامل:

| Field | Type | Required | Constraint |
|---|---|---:|---|
| `evidence_id` | string | بله | یکتا درون Manifest |
| `kind` | enum | بله | `source_control_commit`, `release_artifact`, `schema_snapshot`, `owner_attestation`, `other_traceable_artifact` |
| `locator` | string | بله | شناسهٔ قابل بازیابی؛ نه صرفاً مسیر محلی |
| `sha256` | string | بله | SHA-256 lowercase |
| `captured_at_utc` | string | بله | RFC3339 UTC Z |
| `provenance_note` | string | بله | 1..2048 |

تکرار `evidence_id` ممنوع است. Manifest باید حداقل یک evidence مستقل داشته باشد. evidence ساخته‌شده صرفاً از snapshot ناشناخته lineage تاریخی را اثبات نمی‌کند.

### 3.2 SQLite compatibility

| Field | Type | Required | Constraint |
|---|---|---:|---|
| `minimum_version` | string | بله | نسخهٔ SQLite |
| `maximum_version` | string/null | بله | null یعنی سقف تعریف نشده |
| `required_compile_options` | string[] | بله | set-like؛ unique و مرتب lexicographically |
| `forbidden_compile_options` | string[] | بله | set-like؛ unique و مرتب lexicographically |
| `required_capabilities` | string[] | بله | set-like؛ unique و مرتب lexicographically |

نام capability باید از شناسه‌های تعریف‌شده در capability profile verifier باشد؛ رشتهٔ ناشناخته در این آرایه رد می‌شود.

### 3.3 Canonicalization profile

| Field | Type | Required | Constraint |
|---|---|---:|---|
| `profile_id` | string | بله | شناسهٔ immutable |
| `profile_version` | string | بله | نسخه |
| `algorithm` | string | بله | برای Artifact: `RFC8785-JCS` |
| `inventory_algorithm` | string | بله | شناسهٔ canonical inventory versioned |
| `object_digest_algorithm` | string | بله | `SHA-256` |
| `object_domain_prefix` | string | بله | دقیقاً `ANALYZER-SQLITE-OBJECT-V1\n` در V1 |

### 3.4 Expected inventory

`expected_inventory` دقیقاً شامل `objects` و `unknown_object_policy` است.

- `objects`: آرایهٔ object descriptor؛ حداقل یک مورد.
- `unknown_object_policy`: فقط `REJECT_UNLESS_EXPLICITLY_LISTED`.

هر descriptor:

| Field | Type | Required | Constraint |
|---|---|---:|---|
| `object_type` | enum | بله | `table`, `index`, `trigger`, `view`, `sequence` |
| `object_name` | string | بله | نام دقیق SQLite object |
| `attached_to` | string/null | بله | برای trigger نام جدول؛ برای بقیه null مگر منبع آن را تعریف کند |
| `requiredness` | enum | بله | `REQUIRED`, `OPTIONAL`, `FORBIDDEN` |
| `canonical_definition` | object/null | بله | برای REQUIRED/OPTIONAL object، object؛ برای FORBIDDEN، null |
| `definition_sha256` | string/null | بله | برای تعریف مورد انتظار SHA-256؛ برای FORBIDDEN، null |
| `variance_policy` | enum | بله | `EXACT_ONLY`, `ALLOWLISTED_VARIANCE` |
| `allowed_variances` | array | بله | خالی در EXACT_ONLY؛ در غیر این صورت bounded entries |

هر variance entry دقیقاً شامل `variance_id`, `field_path`, `expected_value`, `allowed_values`, `rationale` است. `allowed_values` حداقل یک مقدار typed دارد. wildcard، regex آزاد و variance روی هویت object مجاز نیست.

Canonical definition بر اساس نوع object:

- **table:** `columns[]`, `constraints[]`, `without_rowid`, `strict`, `raw_sql`. هر column شامل `ordinal`, `name`, `declared_type`, `not_null`, `default_sql` (nullable), `primary_key_ordinal`, `hidden_code`, `collation` (nullable), `generated_kind` (enum: `NONE`, `VIRTUAL`, `STORED`). ترتیب columns حفظ می‌شود. هر constraint شامل `ordinal`, `kind` (`CHECK`, `UNIQUE`, `PRIMARY_KEY`, `FOREIGN_KEY`), `raw_sql` (nullable), `columns[]` (ترتیب‌دار) و `details` (typed object وابسته به kind) است.
- **index:** `unique`, `origin`, `partial`, `key_terms[]`, `auxiliary_terms[]`, `where_sql` (nullable), `raw_sql`. هر term شامل `ordinal`, `term_kind` (`COLUMN`, `EXPRESSION`), `name` (nullable), `expression_sql` (nullable), `collation` (nullable), `descending`, `is_key`. ترتیب key terms حفظ می‌شود.
- **trigger:** `attached_table`, `timing`, `event`, `when_sql` (nullable), `body_sql`, `raw_sql`.
- **view:** `raw_sql` و `select_sql` (عین متن قابل مشاهده؛ semantic rewrite ممنوع).
- **sequence:** `table_name`, `sequence_value` (integer غیرمنفی).

برای هر نوع، کلیدهای تعریف‌شده closed-world هستند. اگر parser نتواند ساختار معنایی را بدون ابهام استخراج کند، raw evidence حفظ می‌شود اما نتیجهٔ semantic equivalence باید INDETERMINATE باشد؛ raw SQL با regex بازنویسی نمی‌شود.

مجموعهٔ descriptorها تنها set-like array صریح در این supplement است و باید با tuple `(object_type, object_name)` مرتب شود. تکرار tuple ممنوع است. ترتیب داخلی ستون‌ها، constraintها، index terms و آرایه‌های معنایی حفظ می‌شود.

### 3.5 Data invariants و integrity baseline

هر data invariant شامل:

| Field | Type | Required | Constraint |
|---|---|---:|---|
| `invariant_id` | string | بله | unique در Manifest |
| `query_id` | string | بله | شناسهٔ ثابت در allowlist verifier |
| `query_version` | string | بله | نسخهٔ query |
| `read_only` | boolean | بله | دقیقاً true |
| `parameters` | object | بله | typed، بدون SQL executable |
| `expected_result` | object | بله | schema وابسته به query_id |
| `comparator` | enum | بله | `EXACT`, `EQUALS`, `COUNT_EQUALS`, `SET_EQUALS` |
| `tolerance` | integer/null | بله | null برای EXACT؛ integer غیرمنفی در صورت پشتیبانی query |
| `description` | string | بله | 1..1024 |

`integrity_baseline` شامل `integrity_check_expected` (دقیقاً آرایهٔ تک‌عضوی [`ok`])، `foreign_key_check_expected` (آرایهٔ خالی)، `comparison_policy` (فقط `EXACT`) و `baseline_id` است. این فیلدها انتظارهای Manifest هستند؛ تفسیر خروجی واقعی در Report ثبت می‌شود.

### 3.6 Postconditions و recovery scope

هر postcondition شامل `postcondition_id`, `check_id`, `parameters`, `expected_result`, `description` است. `postcondition_id` در Manifest یکتا است؛ آرایه ترتیب معنایی دارد و مرتب نمی‌شود.

`recovery_scope` دقیقاً شامل:
- `target_lineage`: برابر lineage اصلی Manifest؛
- `operations[]`: حداقل یک ordered step؛
- `forbidden_operations[]`: set-like enum unique و مرتب‌شده.

هر operation step شامل `operation_id`, `operation_type`, `target_objects[]`, `inputs`, `preconditions[]`, `postconditions[]`, `description` است. operation ID یکتا؛ ترتیب steps الزاماً حفظ می‌شود. `operation_type` باید از allowlist نسخه‌دار ابزار recovery باشد و V1 هیچ type اجرایی را از طریق Milestone A dispatch نمی‌کند. forbidden values حداقل شامل `INFER_MIGRATION_HISTORY`, `INSERT_SYNTHETIC_HISTORY`, `DELETE_UNKNOWN_OBJECT`, `OVERWRITE_SOURCE_BACKUP` است.

### 3.7 Backup/restore

| Field | Type | Required | Constraint |
|---|---|---:|---|
| `backup_method_id` | string | بله | روش versioned و allowlisted |
| `wal_policy` | enum | بله | `SQLITE_CONSISTENT_SNAPSHOT_REQUIRED` |
| `backup_retention` | string | بله | policy شناسه‌دار |
| `restore_method_id` | string | بله | روش versioned و allowlisted |
| `rollback_required` | boolean | بله | در V1 دقیقاً true |
| `source_backup_immutable` | boolean | بله | در V1 دقیقاً true |

### 3.8 Verifier requirement

| Field | Type | Required | Constraint |
|---|---|---:|---|
| `verifier_id` | string | بله | شناسهٔ verifier |
| `minimum_version` | string | بله | نسخه |
| `accepted_build_sha256` | string[] | بله | حداقل یک SHA-256؛ unique و مرتب |
| `capability_profile_id` | string | بله | شناسهٔ profile نسخه‌دار |

### 3.9 Approval policy

| Field | Type | Required | Constraint |
|---|---|---:|---|
| `required_approver_count` | integer | بله | حداقل 1 |
| `allowed_identity_schemes` | string[] | بله | حداقل یک scheme؛ unique و مرتب |
| `variance_approval_required` | boolean | بله | در V1 دقیقاً true |
| `approval_scope` | enum | بله | `EXACT_SNAPSHOT_AND_OPERATION_SET` |

این policy صرفاً معیار لازم برای artifact Authorization است؛ وجود Manifest با status برابر APPROVED_FOR_MATCHING به معنی approval اجرای Recovery نیست.

## 4. Preflight Report payload

Payload دقیقاً شامل این فیلدهاست:

| Field | Type | Required | Constraint |
|---|---|---:|---|
| `preflight_id` | string | بله | immutable ID |
| `snapshot` | object | بله | §4.1 |
| `environment` | object | بله | §4.2 |
| `manifest_reference` | object | بله | §4.3 |
| `observed_inventory` | object | بله | §4.4 |
| `schema_fingerprint` | object | بله | §4.5 |
| `object_results` | array | بله | خالی فقط اگر inventory صفر و علت ثبت شده باشد |
| `data_invariant_results` | array | بله | خالی مجاز |
| `integrity_results` | object | بله | §4.6 |
| `history_observation` | object | بله | §4.7 |
| `limitations` | array | بله | خالی مجاز |
| `match_result` | enum | بله | §4.8 |
| `recommendation` | object | بله | §4.9 |
| `authorization_reference` | object/null | بله | null در preflight اولیه |

### 4.1 Snapshot

| Field | Type | Required | Constraint |
|---|---|---:|---|
| `snapshot_id` | string | بله | immutable |
| `source_locator` | string | بله | locator؛ نه هویت مستقل |
| `backup_artifact_id` | string | بله | artifact identity |
| `byte_length` | integer | بله | غیرمنفی |
| `sha256_before` | string | بله | SHA-256 |
| `sha256_after` | string | بله | SHA-256؛ باید با before برابر باشد |
| `stabilized_at_utc` | string | بله | RFC3339 UTC Z |
| `backup_method_id` | string | بله | مطابق allowlist |
| `wal_sidecar_state` | enum | بله | `NOT_APPLICABLE`, `COORDINATED_SET_INCLUDED`, `CHECKPOINTED_BY_APPROVED_METHOD`, `UNKNOWN` |
| `snapshot_consistency_evidence_id` | string | بله | reference به evidence ثبت‌شده |

### 4.2 Environment

| Field | Type | Required | Constraint |
|---|---|---:|---|
| `os_name` | string | بله | non-empty |
| `os_version` | string | بله | non-empty |
| `runtime_name` | string | بله | non-empty |
| `runtime_version` | string | بله | non-empty |
| `sqlite_version` | string | بله | non-empty |
| `sqlite_source_id` | string/null | بله | null فقط اگر runtime ارائه نمی‌کند |
| `sqlite_compile_options` | string[] | بله | set-like unique lexicographic |
| `verifier_id` | string | بله | شناسهٔ verifier |
| `verifier_version` | string | بله | نسخه |
| `verifier_build_sha256` | string | بله | SHA-256 |
| `capability_profile_id` | string | بله | profile نسخه‌دار |
| `capability_results` | array | بله | هر capability دقیقاً یک بار |

هر capability result شامل `capability_id`, `available` (boolean), `evidence` (string/null) است. آرایه بر اساس capability_id مرتب و unique است.

### 4.3 Manifest reference

دقیقاً شامل `manifest_id`, `manifest_version`, `artifact_id`, `artifact_sha256` است. تمام مقادیر باید با Manifest ارائه‌شده و digest آن برابر باشند.

### 4.4 Observed inventory

شامل `raw_capture` (object)، `canonical_objects[]` و `capture_complete` (boolean) است. raw_capture opaque JSON object ولی closed-world برای schema verifier نیست؛ آن صرفاً evidence خام است و در هیچ query یا command تفسیر نمی‌شود. canonical_objects هر یک شامل `object_type`, `object_name`, `object_sha256`, `canonical_definition` است. آرایه بر اساس `(object_type, object_name)` مرتب و unique است. اگر capture_complete false باشد، EXACT_MATCH ممنوع است.

### 4.5 Schema fingerprint

شامل `algorithm` (دقیقاً SHA-256)، `canonicalizer_id`, `canonicalizer_version`, `object_count` (integer غیرمنفی)، `root_sha256` و `complete` (boolean) است. complete=false مانع EXACT_MATCH است.

### 4.6 Integrity results

شامل `integrity_check` و `foreign_key_check` و `baseline_comparison` است. هر check شامل `status` (`PASS`, `FAIL`, `ERROR`, `NOT_RUN`)، `rows` (array typed)، `diagnostic_code` (string/null) است. baseline_comparison یکی از `EXACT`, `DIFFERENT`, `UNAVAILABLE` است. ERROR/NOT_RUN/UNAVAILABLE مانع EXACT_MATCH است؛ FAIL/DIFFERENT mismatch است.

### 4.7 History observation

شامل `table_present` (boolean)، `table_schema_sql` (string/null)، `row_count` (integer غیرمنفی/null)، `rows[]`، `read_status` (`READ`, `ABSENT`, `ERROR`)، `classification` (enum: `EMPTY_DATABASE`, `KNOWN_CLEAN`, `KNOWN_LEGACY_V9`, `HISTORY_ABSENT_SCHEMA_PRESENT`, `HISTORY_PARTIAL_OR_MALFORMED`, `UNKNOWN_SCHEMA`, `UNREADABLE_OR_UNSTABLE`)، `legacy_prefix_evidence_ids[]` و `diagnostic_code` (string/null) است. هر row دقیقاً `version` (integer غیرمنفی) و `migration_name` (string) دارد. rows بر اساس version صعودی ثبت می‌شوند و نباید duplicate version داشته باشند؛ duplicate واقعی باید در report به‌صورت limitation/error حفظ شود و با دستکاری حذف نشود. در این حالت schema باید با representation raw_rows جداگانه در limitation ثبت شود؛ ردیف‌ها نباید از دست بروند.

### 4.8 Match result

فقط یکی از `EXACT_MATCH`, `EXPLAINED_VARIANCE`, `MISMATCH`, `INDETERMINATE`, `BLOCKED`. اولویت قطعی: BLOCKED > INDETERMINATE > MISMATCH > EXPLAINED_VARIANCE > EXACT_MATCH. هیچ Authorization نمی‌تواند این نتیجه را override کند.

### 4.9 Recommendation و limitations

Recommendation شامل `action` (`NO_ACTION`, `REVIEW_REQUIRED`, `STOP`)، `summary` (1..2048) و `proposed_operation_ids[]` (ordered) است. این فیلد توصیه است و هیچ operation را اجرا نمی‌کند.

هر limitation شامل `limitation_id`, `severity` (`INFO`, `WARNING`, `BLOCKING`), `check_id`, `diagnostic_code`, `description` است. فهرست limitations ترتیب ثبت را حفظ می‌کند.

## 5. Recovery Authorization payload

### 5.1 تصمیم و هویت

| Field | Type | Required | Constraint |
|---|---|---:|---|
| `authorization_id` | string | بله | immutable |
| `authorization_version` | string | بله | semantic version |
| `decision` | enum | بله | `APPROVE_EXACT_SCOPE`, `REJECT` |
| `approver_identity` | object | بله | §5.2 |
| `approved_at_utc` | string | بله | RFC3339 UTC Z |
| `expires_at_utc` | string | بله | RFC3339 UTC Z؛ غیرقابل null |
| `identity_evidence` | object | بله | §5.3 |

### 5.2 Approver identity

| Field | Type | Required | Constraint |
|---|---|---:|---|
| `identity_scheme` | string | بله | باید در Manifest approval_policy مجاز باشد |
| `subject_id` | string | بله | شناسهٔ پایدار در authority مربوط |
| `issuer` | string | بله | نام/شناسهٔ authority |
| `display_name` | string/null | بله | صرفاً نمایشی |

این object claim هویتی است و در Milestone A احراز نمی‌شود. رشتهٔ نام یا subject_id امضای معتبر نیست.

### 5.3 Identity evidence

شامل `evidence_type` (`SIGNED_ATTESTATION_REFERENCE`, `AUDIT_RECORD_REFERENCE`, `MANUAL_ATTESTATION_REFERENCE`)، `evidence_locator` (string)، `evidence_sha256` (SHA-256)، `verification_profile_id` (string) است. این ساختار reference قابل ممیزی را ثبت می‌کند؛ verifier مربوط به Milestone A صحت signature، identity یا authority را بررسی نمی‌کند.

### 5.4 Snapshot و artifact bindings

Authorization payload همچنین دقیقاً شامل:

- `snapshot_binding`: `snapshot_id`, `backup_sha256`.
- `manifest_binding`: `manifest_id`, `manifest_version`, `manifest_artifact_id`, `manifest_sha256`.
- `preflight_binding`: `preflight_id`, `report_artifact_id`, `report_sha256`, `match_result`.
- `operation_binding`: `operation_ids[]`, `operation_set_sha256`.
- `postcondition_binding`: `postcondition_ids[]`, `postcondition_set_sha256`.
- `restore_plan_binding`: `restore_plan_id`, `restore_plan_sha256`.
- `target_lineage`: برابر Manifest target_lineage.
- `approved_variance_ids[]`: set-like unique و مرتب؛ فقط برای EXPLAINED_VARIANCE مجاز و باید دقیقاً با varianceهای مجاز scope برابر باشد.
- `decision_rationale`: string، 1..2048.

تمام binding objectها required و closed-world هستند. شناسه‌ها و hashها باید با Manifest و Report مشخص برابر باشند. `match_result` در Authorization باید عین Report باشد. برای `APPROVE_EXACT_SCOPE`، match_result فقط EXACT_MATCH یا EXPLAINED_VARIANCE مجاز است؛ برای REJECT هر نتیجه‌ای مجاز است.

### 5.5 Digest composition و order semantics

سه digest ترکیبی به شکل زیر تعریف می‌شوند؛ همگی SHA-256 lowercase hex روی JCS UTF-8 bytes:

1. `operation_set_sha256`: hash از آرایهٔ کامل operation step objects از Manifest، با ترتیب اصلی و بدون projection یا حذف توضیحات.
2. `postcondition_set_sha256`: hash از آرایهٔ کامل postcondition objects از Manifest، با ترتیب اصلی.
3. `restore_plan_sha256`: hash از object کامل backup_restore در Manifest.

برای این سه digest، domain prefixهای ثابت:
- `ANALYZER-RECOVERY-OPERATIONS-V1\n`
- `ANALYZER-RECOVERY-POSTCONDITIONS-V1\n`
- `ANALYZER-RECOVERY-RESTORE-PLAN-V1\n`

`operation_ids[]` و `postcondition_ids[]` باید دقیقاً ترتیب متناظر در Manifest را حفظ کنند. هر reordering، حذف، اضافه یا تغییر محتوا digest را عوض می‌کند. این digestهای ترکیبی صرفاً binding ساختاری‌اند؛ اجرای operation یا صحت restore plan را ثابت نمی‌کنند.

### 5.6 Expiry semantics

`expires_at_utc` اجباری و غیر-null است. Authorization از لحظهٔ `now_utc >= expires_at_utc` منقضی است. شرط `now_utc < expires_at_utc` لازم است. `approved_at_utc < expires_at_utc` الزامی است. بررسی زمان فقط با reference instant صریح UTC ورودی انجام می‌شود؛ system clock در core validator خوانده نمی‌شود. این قاعده برای جلوگیری از ابهام expiry انتخاب شده و جایگزین هر برداشت ضمنی از DB-DES-035 است.

## 6. Cross-artifact binding و مرحله‌بندی اعتبارسنجی

1. ابتدا syntax، UTF-8، duplicate keys، envelope، schema و digest هر Artifact جداگانه بررسی می‌شود.
2. Report فقط به Manifestی bind می‌شود که `manifest_id`, `manifest_version`, `artifact_id` و `artifact_sha256` آن دقیقاً برابر باشد.
3. Authorization فقط به snapshot، Manifest و Report با identity/hash دقیق bind می‌شود.
4. operation/postcondition/restore-plan digestها از اشیای کامل و ordered تعریف‌شده در §5.5 دوباره محاسبه می‌شوند.
5. Milestone A فقط نتیجهٔ ساختاری `VALID` یا `ARTIFACT_INVALID` می‌دهد. برای Authorization هیچ status با معنای approved/authorized/valid authorization صادر نمی‌کند؛ صرفاً `STRUCTURE_VALID_UNAUTHENTICATED` یا `STRUCTURE_INVALID` در check داخلی مجاز است.
6. ارزیابی نهایی Authorization تنها پس از قبولی Preflight و snapshot verification انجام می‌شود؛ هویت و signature نیازمند verifier مستقل و trusted است.
7. Authorization نمی‌تواند BLOCKED، INDETERMINATE، MISMATCH، evidence مفقود یا limitation blocking را waive کند.

## 7. Canonical ordering قطعی V1

فقط آرایه‌های زیر set-like هستند و باید unique و lexicographically مرتب شوند:

- Manifest `expected_inventory.objects`: tuple `(object_type, object_name)`.
- آرایه‌های string مربوط به compile options، capabilities، accepted build hashes، identity schemes و forbidden operations: ترتیب رشته‌ای UTF-8 bytewise.
- Authorization `approved_variance_ids`: ترتیب رشته‌ای UTF-8 bytewise.
- Report `canonical_objects`: tuple `(object_type, object_name)`.
- Report `capability_results`: `capability_id`.

تمام آرایه‌های دیگر ordered هستند و ترتیب معنایی آن‌ها حفظ می‌شود؛ به‌ویژه columns، constraints، index key/auxiliary terms، FK columns/ordinal، operations، preconditions، postconditions، history rows و limitations. آرایهٔ ناشناخته‌ای که در این فهرست نیست، خودکار sort نمی‌شود.

## 8. Result و محدودیت Milestone A

- Milestone A overall result فقط `VALID` یا `ARTIFACT_INVALID` است.
- اگر schema object در این supplement تعریف نشده یا parser نتواند آن را بدون ابهام validate کند، نتیجه نباید VALID باشد؛ check باید `UNSUPPORTED_SCHEMA_COMPONENT` گزارش کند و overall را ARTIFACT_INVALID نگه دارد تا schema تکمیل/نسخه‌بندی شود.
- اعتبار ساختاری Authorization به معنی authenticated identity، approval معتبر، authorization نهایی یا capability اجرای Recovery نیست.
- نتیجهٔ EXACT_MATCH و سایر match statusها فقط در فازهای بعدی قابل صدورند.

## 9. JCS conformance vectors و resource policy

پیش از پیاده‌سازی باید سه test vector مستقل برای Manifest، Report و Authorization تصویب شوند که شامل canonical input bytes، domain prefix و expected SHA-256 باشند. این سند مقادیر digest نمونه تولید نمی‌کند؛ vectorها باید با پیاده‌سازی مرجع RFC 8785 و محاسبهٔ مستقل cross-check شوند. هر تغییر در vectorها یا canonicalization profile نیازمند ثبت نسخه است.

محدودیت‌های byte size، nesting depth، تعداد آرایه‌ها و زمان مصرف CPU در schema منبع تعیین نشده‌اند. این مقادیر نباید در artifactها وارد شوند. پیاده‌سازی آینده باید آن‌ها را در validator profile نسخه‌دار به‌عنوان implementation policy تعریف کند و boundary test داشته باشد؛ این supplement عمداً مقدار عددی اختراع نمی‌کند.

## 10. اصلاحات لازم در اسناد وابسته

پس از تصویب این supplement:
- DB-DES-038 §14.2 تا §14.6 باید به DB-DES-039 ارجاع دهند و موارد بسته‌شده را blocker باز تلقی نکنند.
- V03 و V12 باید مطابق تفکیک structural validation و final authorization assessment تفسیر شوند.
- V14 باید فقط روی آرایه‌های فهرست‌شده در §7 اعمال شود.
- V51 expiry باید با قاعدهٔ §5.6 تست شود.
- V52 باید operation IDs و digest کامل ordered operation objects را مقایسه کند.
- V57 نباید در Milestone A «authorization-valid» گزارش کند؛ این سناریو متعلق به مرحلهٔ پس از snapshot verification و identity verification مستقل است.
- V01–V58 matrix تغییر نمی‌کند؛ این سند فقط schema و semantics لازم را تکمیل می‌کند.

## 11. وضعیت و مرزبندی

- DB-DES-039 سند طراحی schema supplement است؛ JSON Schema اجرایی، validator، code، test، fixture اجرایی یا recovery tool تولید نشده است.
- هیچ migration، ORM، trigger، schema، history، داده یا دیتابیس تغییر نکرد.
- هیچ تست، اسکریپت، برنامه یا فرمانی اجرا نشد و هیچ دیتابیس عملیاتی باز یا بررسی نشد.
- Stage 7، `reply.md` و `zErrors.md` دست‌نخورده ماندند.
- شاخص Database همچنان 65%، Task 033 همچنان 6/8 (75%) و dashboard task count بدون تغییر است؛ این سند طراحی، معیار اجرایی یا Workbook acceptance را نمی‌بندد.
- Milestone A همچنان نیازمند Task اجرایی ثبت‌شده و دستور صریح مستقل مالک است؛ Milestones B–D و Recovery عملیاتی نیز مجوز جداگانه می‌خواهند.

## 12. تأیید GitHub

- Creation commit: `65fab6663d679e8db40f28bdbc4194f80206607a`.
- Verified final blob SHA: `85fa6aa95b0e9d9e52fd5bf0d2ff2f0f85658cc2`.


## 13. Amendment 1 — بازبینی سازگاری داخلی و موارد مسدودکنندهٔ باقی‌مانده (2026-12-10)

این amendment بر متن قبلی اولویت دارد. بازبینی DB-DES-039 در برابر DB-DES-035، DB-DES-036، DB-DES-037 و DB-DES-038 نشان داد سند از نظر جهت‌گیری مفید است، اما هنوز نباید به‌عنوان schema کاملاً machine-implementable یا بسته‌شدن تمام blockerهای DB-DES-038 معرفی شود.

### 13.1 اصلاحات انجام‌شده

1. ارجاع اشتباه `target_lineage` به §3.1 (که در واقع Source Evidence بود) حذف شد. این فیلد اکنون به registry مستقل lineage ارجاع می‌دهد؛ خود registry و enum نهایی هنوز باز هستند.
2. نمایش domain prefixها به یک backslash پیش از `n` اصلاح شد تا با قرارداد literal prefix در DB-DES-035 §3.3 یکسان باشد؛ پیاده‌سازی باید بایت‌های واقعی prefix را به‌صورت newline پایانی واحد تولید کند، نه دو کاراکتر backslash و n و نه دو backslash.
3. ادعای اینکه این سند به‌تنهایی تمام ابهام‌های DB-DES-038 §14.2 تا §14.6 را می‌بندد، محدود شد. موارد باز زیر صریحاً باقی می‌مانند.

### 13.2 موارد باز ساختاری — Manifest

- **Canonical object schemas:** در table constraint، فیلد `details` هنوز typed schema کامل برای CHECK/UNIQUE/PRIMARY_KEY/FOREIGN_KEY ندارد. جزئیات FK شامل parent table، parent columns، ON UPDATE/DELETE، MATCH، deferrability و ordinal mapping باید دقیق تعریف شود. همچنین type و allowed values برای `index.origin`، timing/event، sequence applicability و تعریف `attached_to` باید با SQLite catalog semantics هماهنگ شوند.
- **SQLite object taxonomy:** DB-DES-037 §14.4 الزام می‌کند virtual-table declaration، module name و shadow-table classification جداگانه ثبت شوند. enum فعلی `object_type` آن‌ها را مدل نمی‌کند. نباید virtual table یا shadow table را به‌زور table معمولی طبقه‌بندی کرد یا module ناشناخته را load کرد. باید descriptor و raw evidence جداگانه تعریف شود.
- **Sequence semantics:** `sequence` در این سند به‌عنوان object_type آمده، اما باید روشن شود آیا این یک synthetic inventory descriptor برای `sqlite_sequence` است یا schema object مستقل؛ همچنین رابطهٔ آن با AUTOINCREMENT table باید مشخص شود.
- **Variance typing:** `expected_value` و `allowed_values` به‌صورت generic typed values ذکر شده‌اند، اما JSON type algebra، null handling، equality semantics و field-path allowlist تعریف نشده است. تا آن زمان variance قابل پیاده‌سازی نیست.
- **Data invariant registry:** schema پارامترها و expected_result وابسته به `query_id` است، اما registry نسخه‌دار queryها، schema دقیق هر result و semantics comparator/tolerance ارائه نشده است. query ID ناشناخته باید unsupported تلقی شود، نه صرفاً string معتبر.

### 13.3 موارد باز ساختاری — Report

- `object_results[]` و `data_invariant_results[]` در payload الزامی‌اند اما schema عضوهایشان تعریف نشده است. هرکدام باید به Manifest item و observed object/query دقیق bind شوند و status، expected/actual typed evidence، diagnostic و variance reference داشته باشند.
- `integrity_results.*.rows[]` نوع دقیق rowها را ندارد؛ باید خروجی integrity_check و foreign_key_check جداگانه با ستون‌ها و ordering دقیق تعریف شود.
- `history_observation` تناقض دارد: `rows[]` duplicate version را ممنوع می‌کند، اما هم‌زمان می‌گوید duplicate واقعی باید بدون حذف حفظ شود. پیشنهاد قبلی `raw_rows` در schema اعلام نشده و قرار دادن raw_rows داخل limitation نیز schema closed-world را نقض می‌کند. باید یک representation صریح برای raw observation و یک parsed/classified view تعریف شود؛ هیچ ردیف واقعی نباید حذف یا deduplicate شود.
- `raw_capture` هم‌زمان «opaque» و «evidence خام» معرفی شده، اما raw byte preservation، JSON representation، duplicate-key handling و digest scope آن مشخص نیست. باید روشن شود raw capture، متن/bytes encoded است یا parsed JSON object. تا آن زمان، آن را به‌عنوان canonical evidence مستقل قابل hash تلقی نکنید.
- `authorization_reference` در Report فقط object/null معرفی شده و nested fields مشخص نیستند.
- قاعدهٔ «inventory صفر» برای خالی بودن `object_results` با Manifest که expected_inventory.objects را حداقل یک مورد می‌خواهد ناسازگار است؛ باید به inventory مشاهده‌شده یا تعریف دقیق منظور از inventory ارجاع داده شود.

### 13.4 Cross-artifact digest و bindingهای حل‌نشده

- `artifact_sha256`, `manifest_sha256` و `report_sha256` باید دقیقاً به یک مفهوم واحد اشاره کنند: پیشنهاد این بازبینی آن است که این‌ها مقدار `integrity.digest` باشند، نه hash فایل pretty-printed و نه raw file bytes. این پیشنهاد نیازمند تصویب و درج صریح در schema است.
- `backup_sha256` باید مشخص کند hash فایل اصلی snapshot است یا hash مجموعهٔ coordinated main/WAL/SHM؛ DB-DES-037 می‌گوید WAL sidecar set ممکن است بخشی از backup سازگار باشد، پس یک فیلد hash مبهم کافی نیست. snapshot binding باید به backup artifact identity و digest manifest آن مجموعه bind شود.
- operation/postcondition/restore-plan composite digestها در DB-DES-039 تعریف شده‌اند اما prefixهای آن‌ها در DB-DES-035 وجود ندارند. prefixهای پیشنهادی باید تصویب و به‌عنوان extension صریح قرارداد domain separation ثبت شوند. علاوه بر این، معنای دقیق JCS input (آرایه/آبجکت کامل بدون envelope) باید در vectorهای مستقل تثبیت شود.
- `restore_plan_id` در binding وجود دارد ولی در Manifest `backup_restore` چنین IDای تعریف نشده است؛ باید فیلد افزوده یا binding اصلاح شود.
- Authorization expiry semantics در این سند تصمیم طراحی تازه است. DB-DES-035 expiry field/condition را تعیین نکرده و DB-DES-038 صریحاً منع حدس‌زدن کرده بود؛ بنابراین `expires_at_utc` تا تصویب مالک فقط proposal است و blocker §14.5 را خودکار نمی‌بندد.

### 13.5 وضعیت و تفسیر پیاده‌سازی

- این Amendment صرفاً ناسازگاری‌ها را آشکار و دو خطای روشن ارجاع/نمایش prefix را اصلاح می‌کند؛ موارد باز بالا به معنی آن است که DB-DES-039 هنوز supplement نهایی و قابل پیاده‌سازی مستقل نیست.
- V03 در Milestone A فقط structural parse/digest را می‌آزماید؛ V57 final authorization validity را در Milestone A نمی‌آزماید.
- V14 فقط روی set-like arrays دارای sort key صریح در §7 اعمال می‌شود. هیچ array ناشناخته‌ای auto-sort نمی‌شود.
- DB-DES-038 §14.2–§14.6 تا تصویب و تکمیل موارد باز این amendment، به‌عنوان blockers باقی می‌مانند.
- هیچ کد، JSON Schema اجرایی، test vector، تست، fixture اجرایی، Migration، ORM، schema، history، داده یا دیتابیس در این بازبینی تغییر نکرد؛ هیچ تست یا فرمانی اجرا نشد و هیچ دیتابیس عملیاتی باز نشد.


## 14. Amendment 2 — تکمیل ساختارهای قابل‌تعیین و Decision Gateهای باقی‌مانده (2026-12-10)

این amendment بر بخش‌های قبلی و Amendment 1 اولویت دارد. هدف آن بستن تناقض‌های ساختاری با schemaهای صریح‌تر است، بدون ادعای تعیین مواردی که به registry، محیط اجرایی یا تصمیم مالک وابسته‌اند. هر جا منبع runtime یا parser versioned لازم است، فقدان آن باید به `INDETERMINATE` یا `BLOCKED` منجر شود؛ نه به مقدار حدسی.

### 14.1 مدل واحد برای typed JSON value

هرجا این سند از «typed value» استفاده می‌کند، منظور دقیقاً یکی از این شکل‌هاست:

- JSON null؛
- boolean؛
- integer با مقدار صحیح در بازهٔ safe integer؛
- string؛
- array از typed valueها؛
- object با کلیدهای string و valueهای typed.

JSON number غیرصحیح، exponent notation، NaN و Infinity در تمام artifactها ممنوع است. Objectهای typed-value درون schemaهای امنیتی همچنان closed-world نیستند فقط در نقاطی که صریحاً به‌عنوان value payload معرفی شده‌اند؛ آن‌ها دادهٔ opaque هستند و نباید به‌عنوان دستور، SQL، path یا expression اجرا شوند. Duplicate key در تمام سطوح ممنوع است.

### 14.2 Canonical SQLite object taxonomy

برای جلوگیری از طبقه‌بندی اشتباه، inventory descriptor دارای `object_type` از enum زیر است:

`table`, `index`, `trigger`, `view`, `sequence`, `virtual_table`, `shadow_table`.

قواعد:

1. `virtual_table` نمایندهٔ declaration متناظر با `CREATE VIRTUAL TABLE` در catalog است؛ descriptor دقیقاً `object_name`, `module_name`, `module_arguments_raw`, `create_sql_raw`, `module_identity` را دارد.
2. `module_identity` شامل `module_name`, `implementation_id` (nullable), `implementation_version` (nullable), `safe_read_profile_id` (nullable) و `trusted_registration_evidence_id` (nullable) است. نام module به‌تنهایی هویت یا ایمنی آن را ثابت نمی‌کند.
3. `shadow_table` یک catalog object مستقل با `object_name`, `owning_virtual_table`, `module_name`, `classification_source` (`TABLE_LIST`, `MODULE_DECLARATION`, `OWNER_EVIDENCE`), `raw_sql` (nullable) و `observed_columns` دارد. shadow table در inventory حفظ می‌شود اما هرگز به‌عنوان business table عادی canonicalize نمی‌شود.
4. `table_list` اگر در SQLite build موجود باشد، evidence طبقه‌بندی نوع table/view/shadow/virtual است. نبود capability موردنیاز، `capture_complete=false` و نتیجهٔ معنایی `INDETERMINATE` می‌دهد؛ fallback خاموش به table معمولی ممنوع است.
5. هیچ module یا extension برای تکمیل inventory بارگذاری نمی‌شود. در صورت نبود safe-read profile تأییدشده، catalog evidence می‌تواند ثبت شود، اما query داده‌ای روی virtual table اجرا نمی‌شود و `EXACT_MATCH` ممنوع است.
6. `sequence` صرفاً descriptor مصنوعی برای ردیف‌های `sqlite_sequence` است، نه object مستقل در `sqlite_schema`. هر ردیف شامل `table_name` و `sequence_value` غیرمنفی است و فقط برای جدول دارای AUTOINCREMENT ثبت می‌شود. وجود `sqlite_sequence` و ردیف‌هایش به‌عنوان metadata evidence ثبت می‌شود؛ نام‌گذاری آن به‌عنوان table عادی در expected inventory ممنوع است.

### 14.3 Canonical table constraints

در table canonical definition، `constraints[]` هر عضو را بر اساس نوع به یکی از شکل‌های زیر محدود می‌کند. `ordinal` ترتیب کشف در DDL/canonical parser است و هرگز مرتب‌سازی مجدد نمی‌شود.

- **CHECK:** `details = { expression_raw: string }`. Expression از DDL استخراج می‌شود؛ canonicalizer آن را ارزیابی یا ساده‌سازی نمی‌کند. برابری فقط با parser versioned و rule set صریح مجاز است؛ در غیر این صورت raw expression comparison و در صورت ambiguity، INDETERMINATE.
- **UNIQUE / PRIMARY_KEY:** `details = { conflict_clause: enum/null, key_terms: array }`. هر key term شامل `ordinal`, `column_name`, `collation` (nullable), `descending` است. ترتیب key terms حفظ می‌شود. برای table-level primary key، ترتیب و ordinal واقعی حفظ می‌شود؛ مقدارهای PRAGMA به‌تنهایی جایگزین DDL evidence نیستند.
- **FOREIGN_KEY:** `details = { parent_table, column_pairs[], on_update, on_delete, match_name, deferrable, initially_deferred }`. هر pair شامل `ordinal`, `child_column`, `parent_column` (nullable اگر parent column در DDL omitted باشد) است. actionها فقط `NO ACTION`, `RESTRICT`, `SET NULL`, `SET DEFAULT`, `CASCADE` هستند. `match_name` رشتهٔ ثبت‌شده در DDL است؛ مقدار null فقط وقتی مجاز است که DDL آن را مشخص نکرده باشد. `deferrable` و `initially_deferred` boolean هستند و باید از DDL parser استخراج شوند، نه از `foreign_key_list`. `PRAGMA foreign_key_list` metadata مکمل است و باید id/seq را برای حفظ گروه‌بندی و ترتیب ثبت کند.
- هر constraint همچنین `name` (nullable) و `raw_sql` (nullable) دارد. constraint نام‌گذاری‌شده و unnamed باید تمایز خود را حفظ کند.

Table-level options دقیقاً شامل `without_rowid` و `strict` (boolean) هستند. Column descriptor علاوه بر فیلدهای پیشین، `primary_key_ordinal` integer غیرمنفی، `hidden_code` integer، `generated_kind` enum و `default_sql` raw nullable را نگه می‌دارد. هر مقدار metadata که در نسخهٔ SQLite قابل مشاهده نیست null فرض نمی‌شود؛ باید با capability failure/limitation مشخص شود.

### 14.4 Index، trigger، view و raw DDL semantics

1. Index `origin` فقط یکی از `c` (CREATE INDEX)، `u` (UNIQUE constraint)، `pk` (PRIMARY KEY constraint) است، مطابق metadata `index_list`. مقادیر ناشناخته رد نمی‌شوند به‌عنوان یکی از این سه؛ نتیجه INDETERMINATE و raw output حفظ می‌شود.
2. هر index key term دقیقاً `seqno`, `cid`, `name`, `desc`, `collation`, `key` metadata خام را نگه می‌دارد. canonical semantic term علاوه بر آن `term_kind` و expression SQL را دارد. `cid=-2` به معنی expression marker و `cid=-1` rowid marker است؛ این اعداد نباید به ordinal یا column ID داخلی تبدیل شوند. key term و auxiliary term تفکیک می‌شوند.
3. متن اصلی `sqlite_schema.sql` برای index/trigger/view/virtual table به‌صورت raw text evidence حفظ می‌شود. متن raw برای canonicalization معنایی با whitespace/regex rewrite نمی‌شود.
4. Trigger descriptor: `attached_table`, `timing` (`BEFORE`, `AFTER`, `INSTEAD_OF`), `event` (`INSERT`, `UPDATE`, `DELETE`), `update_of_columns[]` (ordered)، `when_sql` (nullable)، `body_sql`، `raw_sql`. parser ناشناخته یا ambiguous موجب INDETERMINATE است.
5. View descriptor: `raw_sql` و `select_sql` هر دو required string؛ اگر view SQL در catalog null باشد، canonical definition قابل صدور نیست و result INDETERMINATE است.
6. `attached_to` فقط برای index/trigger معنی دارد: index به جدول، trigger به جدول یا view؛ برای سایر نوع‌ها null است. در virtual/shadow descriptor فیلدهای owner جداگانه استفاده می‌شوند.

### 14.5 Variance schema و field-path safety

Variance entry دقیقاً شامل `variance_id`, `field_path`, `value_type`, `expected_value`, `allowed_values[]`, `rationale` است.

- `value_type` یکی از `NULL`, `BOOLEAN`, `INTEGER`, `STRING` است؛ array/object variance در V1 مجاز نیست.
- `expected_value` و هر عضو `allowed_values` باید دقیقاً از همان type باشند؛ null فقط در type= NULL.
- `allowed_values` non-empty و unique است و باید شامل expected_value نباشد؛ expected value همان baseline است و allowed values فقط varianceهای مجازند.
- `field_path` از grammar محدود dot-separated identifier segments پیروی می‌کند؛ index array، wildcard، JSONPath، pointer و pathهای پویا ممنوع‌اند.
- هر path باید در allowlist نسخه‌دار canonicalization profile موجود باشد و به یکی از scalar fieldهای قابل variance اشاره کند؛ object identity، object type/name، operation IDs، digest، lineage، evidence, snapshot binding و security fields هرگز variance‌پذیر نیستند.
- comparator فقط type-aware exact equality است؛ coercion ممنوع است. مقایسهٔ case-insensitive یا numeric tolerance بدون schema query اختصاصی ممنوع است.

### 14.6 Versioned data-invariant query registry

هر `query_id` باید در registry مستقل و immutable با کلید `(query_id, query_version)` تعریف شده باشد. Registry entry شامل `query_id`, `query_version`, `statement_id`, `parameter_schema`, `result_schema`, `comparator_allowlist[]`, `read_only_proof_id`, `description` است.

- Artifact فقط `statement_id` را ارجاع می‌دهد؛ SQL text یا SQL fragment در Manifest ممنوع است.
- پارامترها مطابق JSON Schema versioned registry هستند؛ parameter نامعلوم، مفقود یا اضافه رد می‌شود.
- result schema دقیقاً column name، type، nullability و row ordering را مشخص می‌کند.
- query باید در build ثابت verifier از قبل ثبت شده باشد؛ query ناشناخته یا version ناسازگار `UNSUPPORTED_SCHEMA_COMPONENT` است.
- comparator/tolerance فقط مطابق registry entry مجاز است؛ در V1 tolerance عددی فقط برای queryای مجاز است که registry صریحاً آن را تعریف کند.
- تا زمان تصویب و ثبت registry واقعی queryهای موردنیاز، `data_invariants` باید خالی باشد؛ این به معنی گذراندن invariantها نیست و هیچ data invariant ادعایی تولید نمی‌شود.

### 14.7 Report result schemas

**Object result** هر عضو `object_results[]` دقیقاً شامل `object_type`, `object_name`, `expected_definition_sha256` (string/null)، `observed_definition_sha256` (string/null)، `status` (`MATCH`, `EXPLAINED_VARIANCE`, `MISMATCH`, `MISSING`, `UNEXPECTED`, `UNSUPPORTED`, `NOT_CHECKED`), `variance_ids[]`, `diagnostic_code` (string/null)، `evidence_ref` (string/null) است. برای هر descriptor مورد انتظار و هر observed object باید یک result متناظر وجود داشته باشد؛ pair تکراری ممنوع است. `NOT_CHECKED` فقط با limitation متناظر مجاز است.

**Data invariant result** هر عضو `data_invariant_results[]` دقیقاً شامل `invariant_id`, `query_id`, `query_version`, `status` (`PASS`, `FAIL`, `ERROR`, `NOT_RUN`, `UNSUPPORTED`), `expected_result_sha256` (string/null)، `actual_result_sha256` (string/null)، `row_count` (integer/null)، `diagnostic_code` (string/null)، `evidence_ref` (string/null) است. نتیجه باید با Manifest invariant یکتا bind شود. NOT_RUN/UNSUPPORTED مانع EXACT_MATCH است.

**Integrity rows**:
- `integrity_check.rows[]` آرایهٔ ordered از string است؛ مقدار موفقیت مورد انتظار دقیقاً `ok` است. خروجی غیر `ok` عیناً حفظ می‌شود.
- `foreign_key_check.rows[]` آرایهٔ ordered از object شامل `table` (string), `rowid` (integer/null), `parent` (string), `fkid` (integer غیرمنفی) است. هر row عیناً حفظ می‌شود؛ مرتب‌سازی یا deduplicate ممنوع.
- هر check علاوه بر rows شامل `status`, `diagnostic_code` و `executed_capability_id` است. NOT_RUN/ERROR هرگز PASS تفسیر نمی‌شود.

**Authorization reference** در Report یا null است یا object دقیق شامل `authorization_id`, `artifact_id`, `artifact_sha256`, `decision`, `received_at_utc` است. این reference فقط association است و در Preflight اولیه باید null باشد. وجود آن به معنی اعتبار Authorization نیست.

### 14.8 History observation بدون حذف duplicate

برای رفع تناقض قبلی، `history_observation` شامل دو آرایهٔ مستقل است:

- `raw_rows[]`: هر ردیف مشاهده‌شده با ترتیب دقیق query result، شامل `row_ordinal` (صفرمبنا)، `version_value` (typed value)، `migration_name_value` (typed value)، `raw_row_sha256` (SHA-256 canonical typed row)؛ duplicateها حفظ می‌شوند.
- `parsed_rows[]`: projection فقط برای ردیف‌هایی که بدون ابهام parse شده‌اند؛ شامل `raw_row_ordinal`, `version` (integer غیرمنفی), `migration_name` (string). هیچ rowی حذف یا deduplicate نمی‌شود.

`read_status` و `classification` قبلی حفظ می‌شوند. اگر duplicate version، malformed row یا parse ambiguity رخ دهد، raw_rows همچنان کامل می‌ماند، parsed_rows فقط موارد parseشده را نشان می‌دهد و classification باید `HISTORY_PARTIAL_OR_MALFORMED` یا `UNKNOWN_SCHEMA` باشد. ترتیب raw_rows ترتیب واقعی دریافت از SQLite است؛ چون query بدون ORDER BY ترتیب تضمین‌شده ندارد، verifier باید query history را با ORDER BY روی کلیدهای خامِ تعریف‌شده اجرا کند یا `ordering_deterministic=false` ثبت کند. در هیچ حالت، sort پسینی نباید جای ترتیب query واقعی را پنهان کند.

### 14.9 Raw capture و snapshot backup set

**Raw capture** به‌جای object مبهم، یک descriptor صریح است: `encoding` (دقیقاً `UTF-8`)، `media_type` (دقیقاً `application/json`)، `canonical_json` (object)، `raw_capture_sha256` (SHA-256 روی JCS bytes)، `capture_complete` (boolean)، `capture_method_id` (شناسهٔ allowlisted). این representation raw SQLite bytes نیست؛ evidence خام catalog/query output در قالب JSON typed است. Duplicate key در JSON ورودی ممنوع است. اگر raw bytes اصلی SQLite لازم باشد، باید به‌عنوان backup artifact مستقل با file-set manifest ثبت شود، نه در raw_capture.

**Snapshot backup set** شامل `backup_set_id`, `members[]`, `set_manifest_sha256`, `consistency_evidence_id` است. هر member شامل `role` (`MAIN_DB`, `WAL`, `SHM`, `OTHER_REQUIRED_SIDEcar`), `logical_name`, `byte_length`, `sha256` و `present` است. هر role حداکثر یک بار؛ MAIN_DB دقیقاً یک بار و present=true. absent sidecar نیز با present=false ثبت می‌شود؛ member absent نباید byte_length/hash داشته باشد. برای present member هر دو الزامی‌اند. مجموعهٔ اعضا با role مرتب و unique است. set_manifest_sha256 از JCS object شامل backup_set_id و اعضای کامل مرتب‌شده محاسبه می‌شود؛ consistency_evidence_id به evidence روش snapshot هماهنگ اشاره می‌کند. هر تغییر در هر member، set digest را تغییر می‌دهد.

Snapshot Report باید به `backup_set_id` و `set_manifest_sha256` bind شود. `sha256_before` و `sha256_after` فقط hash MAIN_DB را نشان می‌دهند و نباید به‌جای digest کل set استفاده شوند. WAL/SHM sidecarها بخشی از set هستند اگر در consistency evidence اعلام شوند؛ تصمیم اینکه کدام sidecarها برای یک روش backup لازم‌اند متعلق به backup_method registry نسخه‌دار است.

### 14.10 Digest و bindingهای cross-artifact

1. در تمام فیلدهای `artifact_sha256`, `manifest_sha256`, `report_sha256` منظور مقدار `integrity.digest` همان envelope است، نه hash فایل pretty-printed و نه raw file bytes.
2. `backup_sha256` در Authorization حذف می‌شود و به دو فیلد `backup_set_id` و `backup_set_manifest_sha256` تبدیل می‌شود؛ این دو دقیقاً به Snapshot backup set §14.9 bind می‌شوند.
3. `restore_plan_id` به Manifest `backup_restore` افزوده می‌شود و در آن object required است؛ مقدار باید immutable و یکتا باشد.
4. Composite digestهای operation/postcondition/restore-plan در §5.5 همچنان proposal هستند؛ prefixهای آن‌ها در DB-DES-035 وجود ندارند. تا تصویب prefixها و test vectorهای independent، این digestها نباید در validator به‌عنوان قرارداد نهایی hard-code شوند.
5. برای سه Artifact envelope digest، domain prefix و digest scope عین DB-DES-035 §3.3 است؛ هرگونه تغییر باید با نسخه‌بندی مستقل انجام شود.

### 14.11 Decision Gates — نیازمند تصویب مالک یا registry مستقل

موارد زیر با schema نویسی بیشتر حل نمی‌شوند و باید تصمیم صریح داشته باشند:

| Gate | موضوع | آنچه پیش از implementation باید تصویب/ارائه شود |
|---|---|---|
| G1 | Lineage registry | مقادیر دقیق lineage و evidence requirements؛ از جمله clean/legacy-v9 و ممنوعیت استنتاج lineage |
| G2 | Data invariant registry | query_id/version، read-only proof، parameter/result schema واقعی |
| G3 | Virtual module trust | module allowlist، trusted implementation identity و safe-read profile؛ بدون آن virtual table باعث INDETERMINATE/BLOCKED است |
| G4 | Canonical parser profiles | نسخه و پشتیبانی parser برای DDL، CHECK/partial/expression indexes و trigger/view SQL |
| G5 | Backup method registry | روش‌های سازگار WAL، roleهای لازم، sidecar policy و evidence سازگاری snapshot |
| G6 | Authorization trust | identity scheme واقعی، issuer/trust root، signature/attestation verification و revocation policy |
| G7 | Expiry policy | آیا expiry اجباری است، clock authority، skew/grace و semantics؛ §5.6 فقط proposal است تا تصویب |
| G8 | Composite digest domain | تأیید سه prefix و JCS input دقیق برای operation/postcondition/restore plan |
| G9 | Resource limits | byte/depth/item/CPU limits به‌عنوان validator policy نسخه‌دار |
| G10 | Object taxonomy support | قابلیت‌های لازم SQLite و رفتار نسخه‌های فاقد table_list/table_xinfo/index_xinfo |

هیچ Gateای با placeholder، مقدار نمونه یا حدس پیاده‌سازی بسته تلقی نمی‌شود.

### 14.12 اثر بر DB-DES-038 و نتیجهٔ بازبینی

- DB-DES-038 §14.2 تا §14.6 فقط در بخش‌هایی که ساختار اکنون صریحاً در §14.2 تا §14.10 تعریف شده قابل بازنگری‌اند؛ Gateهای §14.11 باز می‌مانند.
- Milestone A مجاز نیست unsupported query/module/parser/lineage را به VALID تبدیل کند. اگر Artifact شامل componentی خارج از registry پشتیبانی‌شده باشد، overall `ARTIFACT_INVALID` یا status محافظه‌کارانهٔ تعریف‌شده در DB-DES-038 گزارش می‌شود؛ هیچ partial-validity نباید به معنای authorization تلقی شود.
- Authorization structural digest validation از identity/authority/expiry evaluation جداست. تصمیم REJECT همیشه REJECT باقی می‌ماند؛ تصمیم APPROVE تا بسته‌شدن Gateهای لازم و preflight/snapshot verification، از نظر اجرا غیرقابل اتکا است.
- این Amendment طراحی است؛ هیچ JSON Schema اجرایی، کد، تست vector، fixture اجرایی یا registry عملیاتی ایجاد نمی‌کند.


## 15. Amendment 3 — ارجاع به Lineage Registry نسخه‌دار (2026-12-10)

برای بستن ابهام G1، Registry مستقل `database/reports/DB_DES_040_LINEAGE_REGISTRY_V1.md` ایجاد شد. این Registry شناسه‌ها و وضعیت evidence را از operational eligibility جدا می‌کند.

- `CLEAN_V1`: زوج‌های دقیق v1–v17 مطابق DB-DES-032 ثبت شده‌اند؛ این تکمیل طراحی به معنی approval یا تطبیق یک snapshot واقعی نیست.
- `LEGACY_V9_V1`: marker v9 و continuation v10–v18 ثبت شده‌اند؛ evidence v1–v8 همچنان مفقود است و matching مثبت BLOCKED می‌ماند.
- `ADOPTED_BASELINE`: target lineage مجاز برای upgrade خودکار نیست؛ فقط candidate برای Recovery کنترل‌شده است.
- `UNKNOWN_OR_MIXED`: target lineage نیست و fail-closed می‌ماند.
- `CONTROLLED_RECOVERY_<stable-id>`: فقط برای Recovery مستقل و پس از ایجاد provenance/approval مخصوص همان مورد قابل تخصیص است.

**نتیجه G1:** ساختار Registry و طبقه‌بندی evidence در سطح طراحی تعریف شد؛ G1 به‌طور کامل بسته نیست. G1-LEGACY-PREFIX تا بازیابی evidence تاریخی واقعی v1–v8 BLOCKED باقی می‌ماند و CLEAN نیز برای matching عملیاتی به source artifact، snapshot، schema inventory و approval مستقل نیاز دارد.

این amendment هیچ enum اجرایی را در JSON Schema پیاده‌سازی نمی‌کند و هیچ Runner، test، fixture اجرایی، migration یا database را تغییر نمی‌دهد.


## 16. Amendment 4 — G2 Data Invariant Query Registry Evidence Review (2026-12-10)

برای Decision Gate G2، سند مستقل `database/reports/DB_DES_041_DATA_INVARIANT_QUERY_REGISTRY_V1.md` ایجاد شد. این سند شواهد موجود را از queryهای اجرایی تفکیک می‌کند.

- DB-DES-034 فقط خانواده‌های مفهومی cardinality، NULL، duplicate، orphan و key-domain را نام می‌برد؛ query، جدول/کلید، predicate، پارامتر یا expected result مشخصی ارائه نمی‌کند.
- DB-DES-035 و DB-DES-039 ساختار هر Manifest data invariant و comparatorهای مجاز را تعریف می‌کنند، اما query registry و schemaهای وابسته به query_id را ندارند.
- DB-DES-036 و DB-DES-037 الزام fixed/versioned internal allowlist و منع SQL آزاد را بیان می‌کنند، اما محتوای allowlist و read-only proof برای business data invariantها را تعیین نمی‌کنند.
- SQLite integrity_check و foreign_key_check، checkهای مستقل integrity هستند و نباید به‌عنوان business data_invariants ثبت شوند. Migration-history/catalog reads نیز verifier introspection هستند، نه business invariants.
- هیچ query_id اجرایی، SQL، پارامتر، expected result، comparator یا tolerance حدس زده یا ثبت نشده است. تا ایجاد Registry واقعی و تأییدشده، Manifest.data_invariants باید خالی بماند؛ خالی بودن آن PASS نیست و نبود coverage باید limitation/INDETERMINATE باقی بماند.

**نتیجه G2:** BLOCKED — SPECIFICATION/EVIDENCE MISSING. سند DB-DES-041 فقط evidence review و closure criteria است و Registry اجرایی یا query allowlist ایجاد نمی‌کند.

هیچ کد، JSON Schema اجرایی، query، verifier، test، fixture اجرایی، migration، ORM، schema، history، داده یا دیتابیس تغییر نکرد. هیچ تست/فرمان اجرا نشد و هیچ دیتابیس عملیاتی باز یا بررسی نشد. Dashboard Database بدون تغییر است: 11 DONE / 26 PARTIAL / 0 OPEN، شاخص 65% و Task 033 برابر 6/8 (75%).


---

## 17. Amendment 5 — G3 Virtual Module Trust Registry Evidence Review

تاریخ: 2026-12-10  
وضعیت: DESIGN EVIDENCE REGISTER — G3 BLOCKED; NO MODULE APPROVED

برای Decision Gate G3، سند مستقل `database/reports/DB_DES_042_VIRTUAL_MODULE_TRUST_REGISTRY_V1.md` ایجاد شد.

### نتیجهٔ بررسی

- DB-DES-037 §5 الزام می‌کند virtual-table declaration، module name و SQL خام ثبت شوند؛ shadow tableها باید از business table عادی تفکیک شوند.
- DB-DES-037 بارگذاری module/extension برای تکمیل inventory را منع می‌کند و بدون safe-read contract مشخص، اجرای query داده‌ای روی virtual table را مجاز نمی‌داند.
- DB-DES-039 §14.2 ساختار لازم برای `module_identity` را پیشنهاد می‌کند: module name، implementation ID/version، safe-read profile ID و trusted-registration evidence ID؛ اما مقادیر واقعی این فیلدها را فراهم نمی‌کند.
- DB-DES-039 §14.11، G3 را صریحاً به module allowlist، trusted implementation identity و safe-read profile وابسته می‌کند.
- هیچ منبع بررسی‌شده module allowlist واقعی، implementation/build identity، binary/source provenance، registration evidence یا safe-read profile تأییدشده‌ای ارائه نمی‌دهد.
- نام module به‌تنهایی هویت implementation یا ایمنی callbackها را اثبات نمی‌کند؛ read-only SQLite connection نیز به‌تنهایی اثبات side-effect-free بودن module نیست.

### تصمیم G3

**G3: BLOCKED — TRUST IDENTITY AND SAFE-READ EVIDENCE MISSING.**

- هیچ module یا extension تأیید یا ثبت نمی‌شود.
- هیچ allowlist اجرایی و هیچ query permission برای virtual table ایجاد نمی‌شود.
- catalog evidence خام می‌تواند ثبت شود؛ اما بدون identity و safe-read profile معتبر، data query روی virtual table ممنوع و EXACT_MATCH غیرمجاز است.
- shadow-table ownership باید با evidence و classification source مشخص شود؛ حدس بر اساس نام یا prefix ممنوع است.
- بستن Gate نیازمند implementation identity/version/build، provenance، مسیر registration، policy بارگذاری، safe-read profile، shadow ownership evidence و regression vectors مستقل است.

### تغییرات و مرزبندی

- DB-DES-042 ایجاد شد؛ commit: `673929362ecf15891be8d82b31a9abc687fffe02`.
- DB-DES-042 پس از fetch تأیید شد؛ blob SHA: `8b0d484803f70dfb1e88ab82cd9fc6b50ca0bbd5`.
- هیچ Task اجرایی ثبت یا بسته نشد؛ Dashboard Database بدون تغییر: 11 DONE / 26 PARTIAL / 0 OPEN، شاخص 65% و Task 033 برابر 6/8 (75%).
- هیچ کد، JSON Schema اجرایی، module allowlist، query، verifier، test، fixture اجرایی، migration، ORM، schema، history، data یا database تغییر نکرد. هیچ test/command اجرا نشد و هیچ دیتابیس عملیاتی باز یا بررسی نشد. Stage 7، `reply.md` و `zErrors.md` دست‌نخورده ماندند.


---

## 18. Amendment 6 — G4 Canonical Parser Profiles و G5 Backup/WAL Registry Evidence Review (2026-12-10)

برای بررسی تجمیعی دو Gate مستقل G4 و G5، سند مستقل database/reports/DB_DES_043_CANONICAL_PARSER_AND_BACKUP_WAL_REGISTRY_EVIDENCE_REVIEW_V1.md ایجاد شد.

### یافته‌های G4 — Canonical Parser Profiles

- DB-DES-036 و DB-DES-039 حفظ raw SQL و canonicalization معنایی را از هم جدا می‌کنند؛ semantic comparison فقط با parser versioned و بدون ambiguity مجاز است.
- قراردادها taxonomy و ساختارهای canonical مربوط به table/constraint، index expression و partial predicate، trigger، view، virtual table و shadow table را توصیف می‌کنند.
- منابع بررسی‌شده parser implementation واقعی، نسخه/build pin‌شده، grammar coverage matrix، source/build provenance یا test vectors مستقل ارائه نمی‌کنند.
- بنابراین هیچ parser profile یا canonicalizer تأیید/allowlist نشد.
- **G4: BLOCKED — PARSER IMPLEMENTATION, VERSION AND GRAMMAR-COVERAGE EVIDENCE MISSING.**
- raw capture از semantic equivalence جدا می‌ماند؛ unsupported/ambiguous construct نباید با regex، heuristic یا fallback خاموش canonicalize شود و نتیجهٔ semantic باید INDETERMINATE بماند.

### یافته‌های G5 — Backup Method / WAL Registry

- DB-DES-036 و DB-DES-037 snapshot مستقل و سازگار را لازم می‌دانند؛ کپی سادهٔ MAIN_DB در حضور WAL به‌تنهایی کافی نیست.
- mode=ro و hash قبل/بعد به‌تنهایی consistency اولیهٔ WAL set را اثبات نمی‌کنند؛ immutable=1 نیز فقط با evidence مستقل immutability قابل بررسی است.
- DB-DES-039 §14.9 ساختار backup set و member digestها را تعیین می‌کند، اما method registry، role policy وابسته به روش، consistency evidence واقعی و restore qualification را ارائه نمی‌دهد.
- مکانیزم‌های SQLite Online Backup API، VACUUM INTO و filesystem coordinated snapshot فقط candidateهای بررسی‌اند؛ هیچ‌کدام انتخاب یا تأیید نشدند.
- **G5: BLOCKED — APPROVED BACKUP METHOD, WAL POLICY AND CONSISTENCY EVIDENCE MISSING.**
- هیچ backup method، WAL/SHM policy یا restore method تأیید/allowlist نشد.

### وابستگی‌ها و تصمیم بعدی

- G4 و G5 مستقل‌اند؛ بسته‌شدن یکی دیگری را نمی‌بندد.
- G3 module trust و G10 SQLite capability matrix همچنان مستقل‌اند؛ G1/G2 و G6–G9 نیز مستقل باقی می‌مانند.
- بستن G4 نیازمند parser implementation/version/build، grammar coverage، unsupported behavior و test vectors معتبر است.
- بستن G5 نیازمند backup method واقعی و version-pinned برای runtime هدف، WAL/SHM role policy، consistency evidence قابل verify، restore qualification و approval است.
- DB-DES-043 یک evidence review تجمیعی است، نه registry اجرایی و نه مجوز پیاده‌سازی.

### تغییرات و مرزبندی

- DB-DES-043 creation commit: a0e19ae0f551af50689d0b295409fe82f7394e6d.
- هیچ کد، JSON Schema اجرایی، parser، canonicalizer، backup method، WAL policy، test vector اجرایی، test، fixture اجرایی، verifier، Runner، migration، ORM، schema، history، data یا database تغییر نکرد.
- هیچ تست/اسکریپت/برنامه/فرمانی اجرا نشد و هیچ دیتابیس عملیاتی باز یا بررسی نشد.
- هیچ Task اجرایی ثبت یا بسته نشد؛ Database Dashboard بدون تغییر: 11 DONE / 26 PARTIAL / 0 OPEN، شاخص وزنی 65% و Task 033 برابر 6/8 (75%).
- Stage 7، reply.md و zErrors.md دست‌نخورده ماندند.


---

## 19. Amendment 7 — G6 Authorization Trust و G7 Expiry/Trusted-Time Evidence Review (2026-12-10)

برای بررسی تجمیعی دو Gate امنیت Authorization، سند مستقل DB-DES-044 ایجاد شد:
database/reports/DB_DES_044_AUTHORIZATION_TRUST_AND_EXPIRY_POLICY_EVIDENCE_REVIEW_V1.md

### یافته‌های G6 — Authorization Trust

- DB-DES-034 تفکیک Observation، Manifest matching و owner Authorization را مقرر می‌کند؛ قبولی مراحل فنی، مجوز Recovery نیست.
- DB-DES-035 §6 وجود approver identity و روش هویت/امضای قابل ممیزی طبق policy سازمانی را لازم می‌داند، اما identity scheme، issuer، trust root یا signature infrastructure را انتخاب نمی‌کند.
- DB-DES-036 §6 می‌گوید هویت approver و امضای دیجیتال فقط با زیرساخت مستقل و قابل اعتماد قابل تأیید است.
- DB-DES-038 Milestone A را از identity verification، signature verification، key management و اثبات authority خارج می‌کند.
- هیچ issuer/trust root، identity namespace، signature/attestation profile، role-to-scope mapping، revocation source یا key lifecycle policy واقعی و تأییدشده در منابع بررسی‌شده وجود ندارد.
- **G6: BLOCKED — TRUSTED ISSUER/IDENTITY, CRYPTOGRAPHIC PROFILE AND REVOCATION EVIDENCE MISSING.**

### یافته‌های G7 — Expiry و Trusted Time

- منابع مفهوم expiry/expiry condition و رد Authorization منقضی را مطرح می‌کنند، اما field inventory و semantics کامل و machine-implementable ندارند.
- DB-DES-038 فقط اجازهٔ expiry evaluation را در صورت وجود field و semantics دقیقاً تعریف‌شده در schema supplement مصوب می‌دهد؛ reference instant باید ورودی صریح UTC باشد و clock ضمنی ممنوع است.
- clock authority، evidence قالب/منشأ زمان، uncertainty، skew، grace و boundary semantics تصویب نشده‌اند.
- created_at_utc و approved_at_utc ادعاهای داخل Artifact هستند و trusted clock evidence محسوب نمی‌شوند.
- **G7: BLOCKED — EXPIRY FIELD SEMANTICS, TRUSTED CLOCK AUTHORITY AND SKEW/GRACE POLICY MISSING.**

### معیارهای بستن و وابستگی

- G6 نیازمند identity/issuer واقعی، trust root و custody، signature/attestation profile با exact signed bytes، role/scope authorization، revocation/freshness و key lifecycle است.
- G7 نیازمند تصمیم mandatory expiry، schema دقیق، trusted clock evidence، uncertainty/skew/grace، boundary rules و رفتار fail-closed برای clock unavailable/untrusted است.
- G6 و G7 مستقل گزارش می‌شوند؛ قبولی یکی، دیگری را نمی‌بندد. Authorization نهایی فقط پس از عبور هر دو Gate و تمام technical/binding prerequisites می‌تواند از نظر trust/time ارزیابی شود.
- DB-DES-044 evidence review و closure checklist است؛ schema اجرایی یا policy registry ایجاد نمی‌کند.

### مرزبندی

- DB-DES-044 ایجاد شد؛ creation commit: b16f84f886c985d15905b978bec4fad54cbac40b.
- هیچ identity provider، issuer، key، certificate، signature algorithm، attestation format، revocation source، clock authority، expiry duration، skew یا grace انتخاب/allowlist نشد.
- هیچ کد، schema اجرایی، signature verifier، trust store، clock adapter، test، fixture، Recovery Runner، migration، ORM، schema، history، داده یا database تغییر نکرد.
- هیچ test/script/application/command اجرا نشد و هیچ دیتابیس عملیاتی باز یا بررسی نشد.
- هیچ Task اجرایی ثبت یا بسته نشد؛ Dashboard بدون تغییر: 11 DONE / 26 PARTIAL / 0 OPEN، شاخص وزنی 65% و Task 033 برابر 6/8 (75%).
- Stage 7، reply.md و zErrors.md دست‌نخورده ماندند.


## 15. Amendment 8 — ثبت نتیجهٔ بازبینی G8/G9 (2026-12-10)

این amendment نتیجهٔ evidence review تجمیعی DB-DES-045 را ثبت می‌کند. این ثبت به معنی تصویب prefix، vector یا resource policy نیست.

### 15.1 G8 — Composite Digest Domains

- §5.5 سه ورودی پیشنهادی را مشخص می‌کند: آرایهٔ کامل و ordered عملیات، آرایهٔ کامل و ordered postconditionها، و object کامل `backup_restore`.
- prefixهای پیشنهادی عملیات، postcondition و restore plan در §5.5 آمده‌اند، اما DB-DES-035 §3.3 فقط prefixهای سه envelope را تعریف می‌کند.
- DB-DES-039 §14.11 تصویب prefixهای ترکیبی و JCS input دقیق را Gate مستقل می‌داند.
- سه vector مستقل شامل canonical UTF-8 bytes، prefix bytes و expected SHA-256 و cross-check پیاده‌سازی دوم در منابع بررسی‌شده موجود نیست.
- **G8: BLOCKED** تا تصویب صریح سه prefix و JCS input و ارائهٔ سه vector مستقل و negative mutation/order vectors.
- prefixهای envelope و قواعد digest آن‌ها بدون تغییر باقی می‌مانند؛ هیچ composite prefix در این amendment تصویب یا hard-code نمی‌شود.

### 15.2 G9 — Resource Limits

- DB-DES-038 §4 و DB-DES-039 §9/§14.11 تعریف limits در validator profile نسخه‌دار و boundary tests را لازم می‌دانند.
- ابعاد byte size، nesting depth، item count و CPU/resource budget ذکر شده‌اند، اما numeric bounds و measurement semantics تصویب‌شده وجود ندارند.
- سیاست CPU باید با deterministic و side-effect-free بودن core سازگار باشد؛ منبع موجود انتخابی میان deterministic work budget و outer execution guard انجام نداده است.
- **G9: BLOCKED** تا ارائهٔ validator profile نسخه‌دار با مقادیر عددی، تعریف شمارش، per-artifact/aggregate semantics، failure diagnostics، CPU policy و boundary evidence.
- هیچ حد عددی، پیش‌فرض اجرایی یا مقدار نمونه در این amendment ساخته نمی‌شود.

### 15.3 وضعیت و مرزبندی

- سند تجمیعی: `database/reports/DB_DES_045_COMPOSITE_DIGEST_AND_RESOURCE_LIMITS_EVIDENCE_REVIEW_V1.md`.
- G8 و G9 مستقل‌اند؛ بسته‌شدن یکی دیگری را نمی‌بندد.
- DB-DES-045 فقط evidence review و closure checklist است؛ نه approval و نه implementation contract جدید.
- هیچ کد، JSON Schema اجرایی، digest vector، resource profile، validator، test، fixture، migration، ORM، schema، history، data یا database تغییر نکرد؛ هیچ تست/فرمان اجرا نشد و دیتابیس عملیاتی باز نشد.


## 15. Amendment 9 — G10 SQLite Capability Support Matrix Evidence Review (2026-12-10)

بازبینی G10 در سند مستقل زیر ثبت شد:

`database/reports/DB_DES_046_SQLITE_CAPABILITY_SUPPORT_MATRIX_EVIDENCE_REVIEW_V1.md`

### یافته‌های قطعی

- DB-DES-037 §3 و §8 نیاز به capability preflight و ثبت نسخه/build را مشخص می‌کند، اما محدودهٔ پشتیبانی SQLite را تصویب نمی‌کند.
- DB-DES-039 §14.2–§14.4 به `table_list` برای طبقه‌بندی table/view/virtual/shadow، به `table_xinfo` برای hidden/generated columns و به `index_xinfo` برای metadata کامل index نیاز دارد؛ raw `sqlite_schema.sql` همچنان برای expression/partial definitions لازم است.
- مستندات رسمی SQLite، `table_xinfo` را از 3.26.0 و `table_list` را از 3.37.0 معرفی می‌کنند. نسخه‌های فاقد این قابلیت‌ها نمی‌توانند inventory کامل مطابق taxonomy فعلی صادر کنند؛ fallback خاموش به `table_info` یا `index_info` مجاز نیست.
- `requirements.txt` نسخهٔ Python/SQLite را pin نمی‌کند؛ `src/core/database.py` نیز SQLite runtime/build را تثبیت نمی‌کند.
- SQLite 3.45.3 فقط به‌عنوان مشاهدهٔ تاریخیِ گزارش‌شده توسط مالک در DB-AUD-010 ثبت شده است؛ این مقدار runtime فعلی Verifier یا build identity آن را اثبات نمی‌کند.
- هیچ runtime probe، compile-option capture، source ID یا capability test در این بازبینی اجرا نشد.

### وضعیت G10

- **G10: BLOCKED — APPROVED SUPPORT RANGE, VERSIONED CAPABILITY PROFILE AND CURRENT RUNTIME/BUILD PROVENANCE MISSING.**
- 3.37.0 فقط candidate فنی برای minimum version در صورت الزام کامل virtual/shadow taxonomy است؛ این حداقل نسخه تصویب نشده است.
- بستن G10 به support range مصوب، capability profile نسخه‌دار با probe/result schema و failure semantics، provenance runtime/build واقعی و fixtureهای مثبت/منفی cross-version نیاز دارد.
- G10 مستقل از G1–G9 است؛ بسته‌شدن آن سایر Gateها را نمی‌بندد.

### مرزبندی

- DB-DES-046 evidence review و closure checklist است، نه capability registry اجرایی یا مجوز پیاده‌سازی.
- هیچ کد، profile، schema، test، fixture، migration، ORM، database، history یا data تغییر نکرد؛ هیچ تست/فرمان یا اتصال SQLite اجرا نشد.
- هیچ Task بسته نشد و Dashboard تغییر نکرد.


## 20. Amendment 10 — Milestone A G8/G9 Decision Packet and Schema Reconciliation (2026-12-10)

سند تصمیم‌گیری فنی زیر ایجاد شد:

`database/reports/DB_DES_048_MILESTONE_A_DECISION_PACKET_G8_G9_SCHEMA_CLOSURE_V1.md`

### پیشنهادهای فنی آمادهٔ تصمیم مالک

- **G8:** پیشنهاد می‌شود سه prefix و JCS input دقیق DB-DES-039 §5.5 بدون wrapper، projection، حذف field یا sort اضافی تصویب شوند. ترتیب operation و postcondition حفظ می‌شود؛ restore digest کل object مربوط به `backup_restore` را پوشش می‌دهد. سه vector مستقل و cross-check دومرحله‌ای فقط پس از تصویب shape تولید خواهند شد.
- **G9:** پیشنهاد اولیهٔ عددی و count semantics در DB-DES-048 §3 ثبت شد؛ شامل per-artifact و aggregate limits، عمق، node/item/member/string/canonical-output bounds و diagnostic IDs. این اعداد صرفاً پیشنهاد هستند و source-mandated یا owner-approved نیستند.
- **CPU/time:** پیشنهاد می‌شود core قطعی و بدون clock بماند؛ محدودیت زمانی process در supervisor بیرونی اعمال شود. توقف supervisor نباید VALID یا ARTIFACT_INVALID جعلی تولید کند. اگر مالک deterministic work-unit داخل core بخواهد، الگوریتم شمارش باید جداگانه تصویب شود.
- **Schema:** DB-DES-039 Amendment 2 به‌عنوان منبع precedence ساختاری پیشنهاد شده است؛ reconciliation checklist در DB-DES-048 §4.1 باید قبل از freeze تکمیل شود. نبود registryهای G1–G7/G10 مجوز ساخت placeholder یا ادعای semantic support نیست.

### وضعیت تصمیم‌ها

- G8 همچنان **BLOCKED / OWNER DECISION REQUIRED** است.
- G9 همچنان **BLOCKED / OWNER DECISION REQUIRED** است.
- Schema همچنان **NOT FROZEN** است.
- Milestone A implementation **NOT AUTHORIZED** باقی می‌ماند تا تصمیم مالک و ثبت Task مستقل.
- G1–G7 و G10 و آمادگی Phase B/Recovery مستقل و بدون تغییر باقی می‌مانند.

### تغییرات و مرزبندی

- DB-DES-048 ایجاد شد؛ creation commit: `6353ebae0cea209a0ca8a9c1d44eabd76b1f105a`؛ verified blob SHA: `d3a054f810e6157072362d2ddb60ffe1b2916200`.
- این Amendment تصمیم مالک را جعل یا جایگزین نمی‌کند و هیچ Task یا Gate را نمی‌بندد.
- هیچ کد، JSON Schema اجرایی، validator، canonicalizer، profile، test، fixture، migration، ORM، database، history یا data تغییر نکرد؛ هیچ تست/فرمان یا اتصال SQLite اجرا نشد.
