# DB-DES-043 — Canonical Parser Profiles & Backup/WAL Registry: Consolidated Evidence Review

تاریخ: 2026-12-10  
وضعیت: DESIGN EVIDENCE REGISTER — G4 BLOCKED; G5 BLOCKED  
دامنه: بررسی یکپارچهٔ دو Gate وابسته به قابلیت تفسیر schema و اثبات snapshot سازگار برای Recovery Verifier  
مراجع: DB-DES-034 تا DB-DES-042، به‌ویژه DB-DES-036 §2–§4، DB-DES-037 §2–§7 و DB-DES-039 §14.2–§14.4، §14.9 و §14.11

## 1. نتیجهٔ اجرایی

G4 و G5 دو ورودی مستقل اما مرتبط برای Phase B هستند:

- G4 تعیین می‌کند کدام ساختارهای SQLite را می‌توان با parser و نسخهٔ مشخص، بدون ابهام تفسیر و canonicalize کرد.
- G5 تعیین می‌کند snapshot ورودی با چه روش versioned و evidenceدار تهیه شده و در حضور WAL/SHM کدام اعضا و شواهد سازگاری باید به‌عنوان یک backup set ثبت شوند.

قراردادهای لازم برای fail-closed بودن و شکل داده‌ها تا حد زیادی توصیف شده‌اند، اما هیچ parser implementation/profile واقعی و تأییدشده و هیچ backup method/WAL registry عملیاتی و تأییدشده در منابع بررسی‌شده وجود ندارد.

نتیجه:
- G4: **BLOCKED — PARSER IMPLEMENTATION, VERSION AND GRAMMAR-COVERAGE EVIDENCE MISSING.**
- G5: **BLOCKED — APPROVED BACKUP METHOD, WAL POLICY AND CONSISTENCY EVIDENCE MISSING.**
- هیچ parser، canonicalizer، backup method، WAL policy یا SQLite capability به‌عنوان allowlisted ثبت نمی‌شود.
- هیچ کد، JSON Schema اجرایی، test vector، fixture اجرایی، verifier، Runner، migration یا database تغییر نمی‌کند.
- بسته‌شدن یکی از دو Gate، دیگری را خودکار نمی‌بندد.

## 2. شواهد مشترک و مرزبندی Gateها

| منبع | شواهد مثبت | شکاف باقی‌مانده |
|---|---|---|
| DB-DES-034 | inventory کامل، حفظ object ناشناخته، عدم repair و fail-closed | parser profile و backup method واقعی ندارد |
| DB-DES-035 | serialization/canonicalization artifact و digestهای domain-separated | parser SQLite و snapshot capture method را تعیین نمی‌کند |
| DB-DES-036 §2.2 و §4 | snapshot مستقل، read-only، حفظ raw SQL، parser versioned، منع SQL آزاد و عدم fingerprint ناقص | parser identity/grammar coverage و backup method registry واقعی ندارد |
| DB-DES-037 §2 | محدودیت WAL/read-only، sidecarها، immutable semantics و لزوم snapshot مستقل | روش مصوب runtime و evidence موردی snapshot تعیین نشده |
| DB-DES-037 §4 | PRAGMA/capability versioning و محدودیت metadata index | capability profile واقعی و parser مکمل مشخص نیست |
| DB-DES-039 §14.2–§14.4 | taxonomy و canonical shape برای objectها و شرط INDETERMINATE در parser مبهم | parser واقعی و پشتیبانی grammar به نسخهٔ مشخص bind نشده |
| DB-DES-039 §14.9 | backup set با MAIN_DB/WAL/SHM، member digest و set-manifest digest | roleهای لازم برای هر روش، consistency evidence و روش‌های مجاز به registry وابسته‌اند |
| DB-DES-039 §14.11 | G4 و G5 را به‌عنوان Gate مستقل اعلام می‌کند | هیچ entry تأییدشده‌ای برای هیچ‌یک ندارد |

تفکیک‌های الزامی:
1. Raw catalog capture با semantic parsing یکسان نیست.
2. توانایی بازکردن SQLite با اثبات snapshot سازگار یکسان نیست.
3. mode=ro به‌تنهایی اثبات نمی‌کند sidecar ساخته نمی‌شود یا backup از نظر WAL سازگار است.
4. immutable=1 فقط با evidence مستقل تغییرناپذیری snapshot قابل بررسی است؛ جایگزین روش backup یا consistency proof عمومی نیست.
5. موفقیت parser روی چند fixture محدود، پشتیبانی جامع grammar SQLite را اثبات نمی‌کند.
6. حتی G4 و G5 بسته‌شده نیز به‌تنهایی برای EXACT_MATCH کافی نیستند؛ سایر Gateها و شروط Phase B مستقل باقی می‌مانند.

## 3. G4 — Canonical Parser Profiles

### 3.1 قرارداد موجود

DB-DES-036 و DB-DES-039 مقرر می‌کنند:
- raw SQL مشاهده‌شده در sqlite_schema حفظ شود؛
- semantic canonicalization فقط برای constructهایی انجام شود که parser پشتیبانی‌شده و versioned بدون ابهام تفسیر می‌کند؛
- parser ناشناخته یا ambiguity نباید با regex rewrite، heuristic یا fallback خاموش به ساختار canonical تبدیل شود؛
- object taxonomy شامل table، index، trigger، view، sequence، virtual_table و shadow_table است؛
- constraintها، ترتیب columnها و key termها، index expression/predicate، trigger body و view SQL باید با semantics تعریف‌شده سازگار باشند؛
- نبود metadata یا capability لازم باید limitation و نتیجهٔ INDETERMINATE ایجاد کند، نه مقدار null حدسی یا fingerprint ناقص.

### 3.2 پوشش parser که باید اثبات شود

هر profile آینده باید به parser implementation، نسخه، build و grammar-support matrix bind شود. حداقل خانواده‌های زیر باید جداگانه ارزیابی شوند؛ این فهرست ادعای پشتیبانی فعلی یا فهرست کامل grammar SQLite نیست.

| خانواده | شواهد/رفتار لازم | رفتار در نبود پشتیبانی |
|---|---|---|
| CREATE TABLE | quoted identifiers، column/table constraints، composite PK/FK، CHECK، defaults، generated columns، STRICT و WITHOUT ROWID | raw capture؛ semantic result INDETERMINATE |
| Foreign-key semantics | column-pair order، actions، MATCH، DEFERRABLE و INITIALLY DEFERRED با DDL evidence | عدم استنتاج از PRAGMA ناقص؛ INDETERMINATE |
| CREATE INDEX | UNIQUE، ترتیب keyها، collation، ASC/DESC، expression و partial WHERE | raw SQL حفظ شود؛ semantic result INDETERMINATE |
| CREATE TRIGGER | timing، event، UPDATE OF، WHEN و body چندعبارتی | raw SQL حفظ شود؛ semantic result INDETERMINATE |
| CREATE VIEW | raw definition و SELECT body بدون semantic rewrite ناموجه | raw SQL حفظ شود؛ semantic result INDETERMINATE |
| Virtual/shadow objects | declaration، module arguments و ownership/classification evidence | بدون module trust؛ عدم data query و عدم EXACT_MATCH |
| Quoting/comments/escaping | شناسه‌ها و literalهای quoted، commentها و delimiterهای معتبر SQLite | parser error/INDETERMINATE؛ نه normalization حدسی |
| Version-dependent syntax | syntax وابسته به نسخه و قابلیت‌های runtime | profile mismatch یا INDETERMINATE |

### 3.3 حداقل قرارداد Parser Profile آینده

هر entry باید immutable/versioned باشد و حداقل این evidence را داشته باشد:
1. parser_profile_id پایدار و یکتا و نسخهٔ immutable؛
2. implementation، نسخه، source revision، build ID و build digest؛
3. منشأ implementation و زنجیرهٔ قابل ممیزی build؛
4. SQLite grammar target و نسخه‌های syntax پشتیبانی‌شده؛
5. matrix دقیق constructها و semantics پشتیبانی‌شده، با تفکیک parse-only از semantic canonicalization؛
6. قواعد صریح unsupported، ambiguous، malformed و version-mismatch؛
7. رابطهٔ parser profile با canonicalization algorithm/version در Manifest؛
8. test vectors مستقل مثبت و منفی برای هر grammar feature اعلام‌شده؛
9. regression vectors برای malformed DDL، quoting، nested expressions و ambiguity؛
10. محدودیت‌های شناخته‌شده و evidence اینکه unsupported construct به EXACT_MATCH ارتقا نمی‌یابد.

### 3.4 طبقه‌بندی تحلیلی پیشنهادی

برای جلوگیری از اشتباه گرفتن raw capture با semantic equivalence، ارزیابی آینده می‌تواند سه سطح را جدا کند:
- RAW_CAPTURE_ONLY: متن/metadata خام حفظ شده، اما semantic equivalence ادعا نمی‌شود.
- STRUCTURE_PARSED: syntax و ساختار استخراج شده، اما تمام semantics لازم برای canonical equality اثبات نشده است.
- SEMANTIC_CANONICALIZATION_SUPPORTED: parser و profile دقیقاً construct را پوشش می‌دهند و test evidence متناظر موجود است.

این عناوین صرفاً مدل تحلیلی پیشنهادی‌اند؛ enum اجرایی یا فیلد جدید Manifest نیستند. فقط سطح سوم می‌تواند برای canonical comparison معنایی در نظر گرفته شود؛ سطوح دیگر به‌تنهایی مجوز EXACT_MATCH نیستند.

### 3.5 معیار بستن G4

G4 فقط وقتی قابل بستن است که:
- parser implementation واقعی و دقیقاً version/build-pinned معرفی شده باشد؛
- grammar coverage برای تمام constructهای مجاز در profile ثبت شده باشد؛
- parse-only و semantic-canonicalization capability جدا شده باشند؛
- parser profile به canonicalizer و SQLite runtime/capability profile سازگار bind شود؛
- unsupported/ambiguous/version-mismatched constructs fail-closed باشند؛
- test vectors مستقل و قابل بازتولید برای هر feature اعلام‌شده وجود داشته باشند؛
- evidence منبع/build و مالک تأییدکنندهٔ profile موجود باشد؛
- هیچ regex fallback یا raw-SQL normalization پنهان برای بستن شکاف parser استفاده نشود.

**وضعیت G4: BLOCKED — PARSER IMPLEMENTATION, VERSION AND GRAMMAR-COVERAGE EVIDENCE MISSING.**

## 4. G5 — Backup Method / WAL Registry

### 4.1 قرارداد موجود

DB-DES-036 و DB-DES-037 مقرر می‌کنند:
- ورودی Phase B باید snapshot مستقل و پایدار باشد؛ دیتابیس عملیاتی زنده ورودی مجاز نیست.
- کپی سادهٔ فایل اصلی در حضور WAL به‌تنهایی snapshot سازگار محسوب نمی‌شود.
- وضعیت MAIN_DB، WAL و SHM باید طبق روش backup ثبت و قابل توضیح باشد.
- read-only open و hash قبل/بعد، کنترل‌های لازم‌اند اما جایگزین consistency evidence نیستند.
- immutable=1 فقط با evidence مستقل تغییرناپذیری snapshot مجاز است.
- backup source نباید overwrite شود؛ recovery آینده فقط روی working copy تأییدشده انجام می‌شود.
- DB-DES-039 §14.9 ساختار backup set را تعریف کرده است: backup_set_id، members[]، set_manifest_sha256 و consistency_evidence_id؛ هر member نیز role، logical name، byte length، digest و present status دارد.
- روش تعیین roleهای لازم و sidecar policy به backup-method registry نسخه‌دار واگذار شده است.

### 4.2 روش‌هایی که هنوز نباید انتخاب‌شده تلقی شوند

مکانیزم‌های SQLite یا filesystem ممکن است در طراحی‌های آتی به‌عنوان candidate بررسی شوند؛ اما هیچ‌کدام از منابع بررسی‌شده انتخاب، تأیید یا برای محیط پروژه qualify نشده‌اند.

| Candidate class | سؤال qualification | وضعیت فعلی |
|---|---|---|
| SQLite Online Backup API | نسخه/runtime، capture سازگار، transaction/concurrency behavior، خروجی مستقل و evidence قابل ثبت | بررسی/تأیید نشده |
| SQLite VACUUM INTO | محدودیت نسخه، semantics snapshot، رفتار runtime و شواهد صحت خروجی | بررسی/تأیید نشده |
| Filesystem-level coordinated snapshot/copy | تضمین اتمیک بودن مجموعهٔ MAIN_DB/WAL/SHM و هماهنگی با writer/checkpoint | بررسی/تأیید نشده |
| Copy of main DB only | آیا WAL وجود دارد یا ممکن است وجود داشته باشد؟ چه evidenceای استقلال و کامل بودن فایل را ثابت می‌کند؟ | به‌تنهایی قابل قبول فرض نمی‌شود |

این جدول shortlist اجرایی یا توصیه به انتخاب یک روش نیست؛ فقط پرسش‌های qualification برای تصمیم آینده است. immutable=1 نیز روش backup محسوب نمی‌شود.

### 4.3 حداقل Registry Entry آینده

هر backup method باید immutable/versioned باشد و حداقل موارد زیر را ثبت کند:
1. backup_method_id و backup_method_version؛
2. implementation/tool identity، نسخه، build و source provenance؛
3. platform/runtime/SQLite compatibility و capability prerequisites؛
4. source state prerequisites و نحوهٔ کنترل writer/concurrent access؛
5. روش تولید snapshot و مدرک consistency آن؛
6. نقش‌های لازم و اختیاری backup set از میان MAIN_DB، WAL، SHM و سایر sidecarهای واقعاً لازم؛
7. semantics برای sidecar absent، present، unreadable یا unexpected؛
8. ترتیب capture، manifest کردن، hashing و تثبیت مجموعه؛
9. روش اثبات تعلق تمام memberها به یک snapshot واحد؛
10. قواعد retention، immutability، custody و جلوگیری از overwrite؛
11. restore method identity و آزمون مستقل restore روی مقصد موقت؛
12. test evidence برای WAL فعال، checkpoint، نبود sidecar، sidecar ناقص، قطع عملیات، تغییر هم‌زمان منبع و hash mismatch؛
13. failure mapping دقیق به BLOCKED/INDETERMINATE و ممنوعیت fallback خاموش؛
14. تأیید مالک/محیط برای استفاده از همان method/version در verifier.

### 4.4 Consistency Evidence و Backup Set

consistency_evidence_id نباید صرفاً شناسهٔ متنی بدون artifact قابل بازیابی باشد. Evidence باید به method/version و backup_set دقیق bind شود و نشان دهد:
- capture با روش ثبت‌شده انجام شده است؛
- memberهای لازم برای همان روش شناسایی و ثبت شده‌اند؛
- تمام memberها متعلق به یک snapshot سازگارند؛
- هیچ member لازم مفقود، جایگزین یا پس از capture تغییر نکرده است؛
- byte length و SHA-256 هر member و set-manifest digest دوباره قابل محاسبه‌اند؛
- منبع backup بعد از capture تغییر نکرده یا source consistency با روش منتخب مستقل اثبات شده است؛
- artifactهای اصلی immutable باقی مانده‌اند و restore روی working copy جدا انجام می‌شود.

صرف برابری hash قبل و بعد، سازگاری اولیهٔ WAL set را اثبات نمی‌کند؛ این کنترل فقط عدم تغییر مجموعهٔ hash‌شده در بازهٔ بررسی را پوشش می‌دهد.

### 4.5 Restore qualification

Registry باید backup method و restore method را به‌صورت pair سازگار معرفی کند. Restore qualification باید روی محیط و مقصد موقت مستقل انجام شود و حداقل موارد زیر را ثبت کند:
- backup set identity و digest؛
- restore implementation/version/build؛
- مقصد خالی و مستقل؛
- نتیجهٔ integrity/FK و قابلیت بازشدن snapshot بازیابی‌شده؛
- تطبیق digest/identity مورد انتظار طبق semantics همان روش؛
- عدم overwrite منبع و عدم اتصال به دیتابیس عملیاتی؛
- رفتار failure و rollback.

Restore test موفق، مجوز اجرای Recovery روی دیتابیس اصلی نیست و جایگزین authorization مستقل نمی‌شود.

### 4.6 معیار بستن G5

G5 فقط وقتی قابل بستن است که:
- حداقل یک backup method واقعی برای platform/runtime هدف انتخاب و version-pinned شده باشد؛
- WAL/SHM role policy همان روش دقیق و آزمون‌پذیر باشد؛
- consistency evidence قابل بازیابی و قابل verify به backup_set bind شود؛
- source immutability و عدم overwrite اثبات‌پذیر باشد؛
- restore method سازگار و qualification مستقل آن ثبت شده باشد؛
- failure modes و test vectors برای WAL/SHM و snapshot instability پوشش داده شوند؛
- Registry immutable/versioned و دارای provenance و approval باشد؛
- هیچ روش یا sidecar policy بر مبنای فرض، تجربهٔ عمومی یا mode=ro به‌تنهایی allowlist نشود.

**وضعیت G5: BLOCKED — APPROVED BACKUP METHOD, WAL POLICY AND CONSISTENCY EVIDENCE MISSING.**

## 5. تعامل G4 و G5 با سایر Gateها

| وابستگی | اثر |
|---|---|
| G3 Virtual Module Trust | parser کامل، نبود module identity/safe-read profile را جبران نمی‌کند |
| G4 Canonical Parser Profiles | نبود parser support برای construct مشاهده‌شده، semantic inventory را INDETERMINATE می‌کند |
| G5 Backup/WAL Registry | بدون snapshot consistency evidence، Phase B نباید نتیجهٔ قطعی بدهد |
| G10 SQLite Capability Matrix | parser profile باید با قابلیت‌های واقعی runtime هماهنگ باشد؛ نبود introspection لازم همچنان blocker است |
| G1 Lineage Registry | snapshot سالم، lineage تاریخی را به‌تنهایی اثبات نمی‌کند |
| G2 Data Invariant Registry | schema parsing و backup consistency، business data invariant coverage ایجاد نمی‌کنند |
| G6–G9 | trust/expiry/digest/resource policy مستقل باقی می‌مانند |

ترتیب مفهومی: ابتدا artifact و registryها اعتبارسنجی می‌شوند؛ سپس backup set و consistency evidence بررسی می‌شود؛ بعد snapshot مستقل read-only باز می‌شود؛ در ادامه capabilityها و parser profile برای هر object اعمال می‌شوند. هر مرحلهٔ ناقص باید limitation/status خود را حفظ کند و به مرحلهٔ بعدی به‌عنوان موفقیت ضمنی منتقل نشود.

## 6. Decision Register

| Gate | تصمیم/مدرک مورد نیاز | مالک تصمیم یا منبع evidence |
|---|---|---|
| G4 | تعیین parser implementation مجاز و نسخه/build | مالک فنی/منبع build قابل ممیزی |
| G4 | تصویب grammar coverage و رفتار unsupported/ambiguous | مالک قرارداد canonicalization |
| G4 | ارائهٔ test vectors و نتیجهٔ اجرای مستقل آن‌ها در مرحلهٔ مجاز | مسئول implementation و تست |
| G5 | انتخاب روش backup متناسب با Windows/runtime و SQLite target | مالک محیط/زیرساخت |
| G5 | تعیین WAL/SHM policy و consistency evidence دقیق | مالک backup/recovery |
| G5 | تعیین restore method و شواهد qualification مستقل | مالک recovery/زیرساخت |
| G4 + G5 | اتصال registry versionها به Manifest و verifier build | مالک قرارداد Recovery |

این سند هیچ‌یک از تصمیم‌های جدول را به‌جای مالک اتخاذ نمی‌کند.

## 7. وضعیت نهایی و مرزبندی

- **G4: BLOCKED — PARSER IMPLEMENTATION, VERSION AND GRAMMAR-COVERAGE EVIDENCE MISSING.**
- **G5: BLOCKED — APPROVED BACKUP METHOD, WAL POLICY AND CONSISTENCY EVIDENCE MISSING.**
- این سند evidence review و closure contract تجمیعی است؛ parser profile registry یا backup method registry اجرایی ایجاد نمی‌کند.
- هیچ parser، canonicalizer، backup method، WAL/SHM policy، SQLite capability یا restore method تأیید/allowlist نشد.
- هیچ کد، JSON Schema اجرایی، test vector اجرایی، test، fixture اجرایی، verifier، Recovery Runner، migration، ORM، schema، history، data یا database تغییر نکرد.
- هیچ test، script، application یا command اجرا نشد و هیچ دیتابیس عملیاتی باز یا بررسی نشد.
- Stage 7، reply.md و zErrors.md دست‌نخورده می‌مانند.
- هیچ Task اجرایی ثبت یا بسته نمی‌شود؛ Database Dashboard و درصد پیشرفت تغییر نمی‌کند.

## 8. Approval history

| Version | Date | Change | Approval |
|---|---|---|---|
| 1.0.0-draft | 2026-12-10 | Consolidated G4/G5 evidence review; no implementation entries | Not approved |
