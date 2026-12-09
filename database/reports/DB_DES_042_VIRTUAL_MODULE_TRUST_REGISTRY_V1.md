# DB-DES-042 — Virtual Module Trust Registry V1: Evidence Review and Gate Status

تاریخ: 2026-12-10  
وضعیت: DESIGN EVIDENCE REGISTER — G3 BLOCKED; NO MODULE APPROVED  
دامنه: ثبت وضعیت شواهد لازم برای شناسایی، اعتماد و safe-read ماژول‌های SQLite virtual table در Recovery Verifier  
مراجع: DB-DES-034 تا DB-DES-041، به‌ویژه DB-DES-037 §5–§8 و DB-DES-039 §14.2 و §14.11

## 1. نتیجهٔ اجرایی

اسناد موجود نیاز به تفکیک virtual table و shadow table، ثبت module identity و جلوگیری از بارگذاری extension را به‌روشنی مشخص می‌کنند؛ اما هیچ‌یک فهرست واقعی و تأییدشده‌ای از ماژول‌های مورد اعتماد، هویت implementationهای آن‌ها، نسخه/منشأ build، مدرک registration یا safe-read profile قابل اجرا ارائه نمی‌کند.

نتیجه:

- هیچ module name، implementation، version، binary hash، registration source یا safe-read profile در این سند به‌عنوان trusted ثبت نمی‌شود.
- هیچ allowlist اجرایی یا query permission برای virtual table ایجاد نمی‌شود.
- module/extension ناشناخته یا فاقد identity evidence باید fail-closed بماند.
- ثبت catalog evidence خام می‌تواند مستقل از اجرای query داده‌ای ادامه یابد؛ اما نبود safe-read profile معتبر مانع query روی virtual table و مانع ادعای EXACT_MATCH است.
- **G3: BLOCKED — TRUST IDENTITY AND SAFE-READ EVIDENCE MISSING.**

این سند evidence register و closure contract است؛ نه registry اجرایی، نه تأیید مالک و نه مجوز بارگذاری یا اجرای module.

## 2. تفکیک مفاهیم

### 2.1 Virtual-table declaration

وجود دستور `CREATE VIRTUAL TABLE` در `sqlite_schema` باید به‌عنوان dependency مستقل ثبت شود. حداقل raw evidence عبارت است از نام object، module name، module arguments خام و متن کامل DDL. این declaration فقط نشان می‌دهد schema به یک module وابسته است؛ هویت implementation یا قابل اعتماد بودن آن را اثبات نمی‌کند.

### 2.2 Module implementation identity

نام module به‌تنهایی identity نیست. دو build متفاوت ممکن است نام registration یکسان داشته باشند، در حالی که کد، نسخه، منشأ یا رفتار متفاوتی دارند. هویت مورد نیاز باید implementation واقعی و مسیر registration را به build مشخص bind کند.

### 2.3 Shadow-table classification

Shadow table بخشی از ساختار داخلی یک virtual-table module است و نباید به‌عنوان business table عادی طبقه‌بندی یا canonicalize شود. تشخیص آن باید همراه با owner virtual table و منبع classification حفظ شود. نام‌گذاری یا الگوی ظاهری به‌تنهایی evidence مالکیت نیست.

### 2.4 Safe-read profile

Read-only بودن اتصال SQLite به‌تنهایی اثبات نمی‌کند callbackهای یک virtual-table module فاقد side effect هستند. Safe-read profile باید برای implementation مشخص، عملیات مجاز و رفتارهای ممنوع را تعریف و با evidence مستقل پشتیبانی کند. تا آن زمان هیچ data query روی virtual table مجاز نیست.

## 3. Evidence review

| منبع | آنچه اثبات می‌کند | آنچه اثبات نمی‌کند |
|---|---|---|
| DB-DES-034 §5.1–§5.3 | inventory باید objectهای ناشناخته را حفظ کند؛ data checks فقط read-only و manifest-defined باشند | فهرست moduleها، implementation identity یا safe-read profile |
| DB-DES-036 §2.2 و §4.2 | snapshot read-only، fixed query allowlist و رفتار fail-closed برای construct ناشناخته؛ virtual construct ناشناخته نباید بی‌صدا canonicalize شود | module allowlist یا اثبات رفتار هر module |
| DB-DES-037 §5 | ثبت virtual-table declaration، module name و SQL خام؛ ثبت نوع virtual/shadow با `table_list` در صورت پشتیبانی؛ عدم بارگذاری extension؛ منع query داده‌ای بدون safe-read contract | moduleهای مورد اعتماد، hash/version implementation، trusted registration evidence یا safe-read contract مشخص |
| DB-DES-037 §8 | parser و extensionهای ناشناخته باید fail-closed بمانند | پشتیبانی از هر extension مشخص |
| DB-DES-038 §14.2–§14.6 | Milestone A نباید component یا قابلیت نامشخص را معتبر فرض کند | مجوز ساخت trust registry یا اجرای module |
| DB-DES-039 §14.2 | ساختار descriptor شامل module name، implementation ID/version، safe-read profile ID و trusted-registration evidence ID؛ shadow ownership و classification source | مقادیر واقعی و قابل تأیید برای این فیلدها |
| DB-DES-039 §14.11 G3 | صریحاً module allowlist، trusted implementation identity و safe-read profile را به‌عنوان Gate مستقل تعیین می‌کند | هیچ entry اجرایی یا مدرک اعتماد |
| DB-DES-040 و DB-DES-041 | registryهای lineage و data invariant به‌تنهایی جایگزین module trust evidence نیستند | هویت یا مجوز module |

## 4. Registry state — V1 evidence-gated

در این نسخه، هیچ ماژولی ثبت یا تأیید نمی‌شود. جدول زیر وضعیت ثبت را نشان می‌دهد، نه allowlist.

| Registry dimension | وضعیت | نتیجه |
|---|---|---|
| Trusted module names | NOT ESTABLISHED | هیچ نامی مجاز نیست |
| Implementation identity | NOT ESTABLISHED | نام module کافی نیست |
| Implementation version/build | NOT ESTABLISHED | نسخه یا build قابل اعتماد ثبت نشده |
| Binary/source provenance | NOT ESTABLISHED | منشأ و digest معتبر وجود ندارد |
| Trusted registration evidence | NOT ESTABLISHED | مسیر registration اثبات نشده |
| Safe-read profiles | NOT ESTABLISHED | اجرای query داده‌ای ممنوع |
| Shadow-table ownership evidence | NOT ESTABLISHED AS A TRUST REGISTRY | طبقه‌بندی موردی باید raw و محدودیت‌دار باقی بماند |
| Extension-loading policy | PROHIBITED | هیچ extension برای تکمیل inventory بارگذاری نشود |

هیچ ردیف placeholder یا نمونهٔ فرضی به‌عنوان entry مجاز تلقی نمی‌شود.

## 5. حداقل قرارداد evidence برای هر entry آینده

هر entry آینده باید immutable و versioned باشد و حداقل این شواهد را داشته باشد:

1. `module_id` پایدار و یکتا و `registry_version`؛
2. نام دقیق registration/module و namespace آن؛
3. implementation identity که نام module را به کد واقعی bind کند؛
4. implementation version و build identity؛ در صورت binary بودن، digest artifact دقیق؛ در صورت built-in بودن، SQLite source/build identity و compile configuration مرتبط؛
5. منشأ قابل ممیزی کد/build و chain-of-custody یا trusted release evidence؛
6. مسیر registration در connection و اثبات اینکه module از مسیر تأییدشده آمده است؛
7. وضعیت extension loading و اثبات اینکه verifier هیچ load دلخواهی انجام نمی‌دهد؛
8. safe-read profile با فهرست دقیق عملیات/خواندن‌های مجاز، callbackها و اثرات جانبی ممنوع؛
9. محدودیت‌های module arguments و نحوهٔ برخورد با ورودی‌های ناشناخته؛
10. الزامات نسخه و capabilityهای SQLite؛
11. regression vectors مستقل برای ثبت صحیح، identity mismatch، نسخهٔ ناشناخته، registration غیرمجاز، read failure و رفتار side-effect؛
12. شواهد مالک/منبع تأییدکننده و approval صریح برای استفاده در verifier.

اگر یک فیلد برای implementation خاص قابل اعمال نیست، باید با دلیل و schema rule صریح ثبت شود؛ مقدار null به‌تنهایی جایگزین evidence نیست.

## 6. Shadow-table classification contract

برای هر shadow table مشاهده‌شده باید:

- نام object و raw catalog evidence حفظ شود؛
- owner virtual table به‌صورت قابل اثبات ثبت شود؛
- module name و classification source ثبت شوند؛
- اگر `table_list` در build موجود است، خروجی خام آن حفظ شود؛
- اگر classification فقط از declaration یا owner evidence حاصل شده، همان منشأ صریحاً ثبت شود؛
- owner مبهم، module ناشناخته یا capability لازمِ در دسترس‌نبودنی باعث `capture_complete=false` و نتیجهٔ INDETERMINATE/BLOCKED شود؛
- shadow table هرگز به business table عادی تبدیل نشود و query عمومی business روی آن اجرا نشود.

این قرارداد اجازه نمی‌دهد shadow tableها صرفاً با prefix نام یا حدس ساختاری به module نسبت داده شوند.

## 7. Safe-read و اجرای Verifier

- SQLite connection باید read-only و snapshot مستقل و تثبیت‌شده باشد؛ این شرط لازم است، اما به‌تنهایی کافی نیست.
- هیچ module یا extension جدیدی در زمان verifier load نشود.
- query روی virtual table فقط زمانی قابل بررسی است که module identity دقیقاً با entry تأییدشده match شود و safe-read profile همان implementation و نسخه را پوشش دهد.
- هر mismatch در identity، build، version، registration یا profile نتیجه را BLOCKED/INDETERMINATE می‌کند؛ fallback به module دیگری ممنوع است.
- queryهای مجاز باید از allowlist ثابت و versioned verifier انتخاب شوند؛ SQL آزاد Manifest مجاز نیست.
- اگر module ناشناخته باشد، catalog capture خام می‌تواند ادامه یابد، اما data query روی آن ممنوع و EXACT_MATCH ممنوع است.
- عدم مشاهدهٔ side effect در یک اجرای منفرد، به‌تنهایی اثبات safe-read عمومی نیست.

## 8. Result semantics

| وضعیت | نتیجهٔ لازم |
|---|---|
| Virtual table وجود ندارد و inventory/capability کامل است | این Gate برای آن snapshot قابل اعمال نیست؛ نتیجهٔ سایر Gateها مستقل می‌ماند |
| Virtual table شناخته شده، اما identity evidence ناقص است | INDETERMINATE؛ بدون data query |
| Module ناشناخته یا registration نامعتبر | BLOCKED یا MISMATCH طبق نوع evidence؛ بدون load/fallback |
| Shadow owner قابل اثبات نیست | INDETERMINATE؛ capture ناقص |
| Safe-read profile وجود ندارد یا با implementation/version نمی‌خواند | BLOCKED؛ بدون query داده‌ای |
| Identity، registration و profile دقیقاً match و evidence کامل است | فقط eligible for separately approved verifier query؛ نه مجوز recovery |
| Extension load لازم باشد تا inventory یا query انجام شود | ممنوع؛ BLOCKED |

نبود virtual table در یک snapshot، مجوز عمومی برای load یا trust کردن هیچ module دیگری ایجاد نمی‌کند.

## 9. G3 closure criteria

G3 فقط وقتی قابل بستن است که:

- scope واقعی moduleهای مورد نیاز با source evidence مستقل تعیین شده باشد؛
- هر module entry implementation identity و version/build قابل تأیید داشته باشد؛
- منشأ و مسیر registration در runtime verifier مشخص و قابل اثبات باشد؛
- policy صریح extension loading و compile-time/built-in module handling تصویب شده باشد؛
- safe-read profile برای همان implementation/version تعریف و review شده باشد؛
- shadow-table ownership/classification evidence و رفتار capability-missing کامل باشد؛
- regression vectors برای identity mismatch، unknown module، unauthorized registration، missing profile و read-only/side-effect boundary تعریف شده باشند؛
- registry immutable/versioned باشد و به Manifest/Report و verifier build متصل شود؛
- هیچ module name یا رفتار امنی بر اساس حدس، شهرت عمومی، وجود در یک build نامشخص یا نام shadow table تأیید نشده باشد.

## 10. وضعیت و مرزبندی

- DB-DES-042 فقط evidence register و closure criteria برای G3 است.
- **G3: BLOCKED — TRUST IDENTITY AND SAFE-READ EVIDENCE MISSING.**
- این سند هیچ module، extension، implementation، version، binary hash، registration path یا safe-read profile را تأیید نمی‌کند.
- هیچ allowlist اجرایی، JSON Schema اجرایی، query، verifier، test، fixture اجرایی، migration، ORM، schema، history، data یا database تغییر نکرد.
- هیچ test، script، application یا command اجرا نشد و هیچ دیتابیس عملیاتی باز یا بررسی نشد.
- Stage 7، `reply.md` و `zErrors.md` دست‌نخورده ماندند.
- هیچ Task اجرایی ثبت یا بسته نشد؛ dashboard Database بدون تغییر می‌ماند: 11 DONE / 26 PARTIAL / 0 OPEN، شاخص 65%؛ Task 033 برابر 6/8 (75%).

## 11. Approval history

| Version | Date | Change | Approval |
|---|---|---|---|
| 1.0.0-draft | 2026-12-10 | Evidence review; no trusted module entries | Not approved |
