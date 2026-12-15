# Stage 7 — S0 Owner Decision Contract V1

**Status:** OD-06 resolved by delegated technical decision on 2026-12-15; OD-01 through OD-05 remain pending.  
**Purpose:** گردآوری تصمیم‌های لازم برای بازکردن موج‌های وابسته؛ این سند خود قرارداد فنی مصوب یا evidence نیست.

## قواعد پاسخ
- برای هر OD گزینهٔ انتخابی، rationale و محدودیت‌ها ثبت شود.
- گزینهٔ «فعلاً تصمیم نمی‌گیرم / نیاز به evidence بیشتر» مجاز است و باید موج وابسته را BLOCKED نگه دارد.
- هیچ مقدار مالی، فرمول، period basis، source یا threshold از روی حدس انتخاب نشود.
- تصمیم مالک فقط policy/contract را تعیین می‌کند؛ وجود داده یا تحقق runtime behavior باید جداگانه اثبات شود.
- D1–D8 نام‌های موجود Task 030 هستند؛ از OD-01 تا OD-06 برای این بسته استفاده شود.

## OD-01 — EPS identity و period contract
**پرسش:** برای EPS مورد استفاده در valuation، کدام identity و period semantics معتبر است؟
- A. انتخاب از قرارداد/منبع canonical موجود، پس از ارائهٔ شناسه‌ها و تعریف دقیق آن.
- B. تصویب قرارداد تکمیلی EPS شامل نوع EPS، دوره، مبنای گزارش، comparative، TTM و قواعد restatement؛ فقط پس از ارائهٔ گزینه‌های واقعی و شواهد Database.
- C. تصمیم deferred تا تکمیل شواهد/داده.

**باید پیش از انتخاب ارائه شود:** گزینه‌های واقعی fact key/source، تعریف period basis، نحوهٔ تشخیص TTM، تاریخ انتشار/دسترسی، رفتار comparative و اثر restatement. هیچ‌کدام نباید توسط ایجنت ساخته یا حدس زده شود.

**اثر:** S3-A و سپس S3-B باز می‌شوند. عدم تصمیم، Task 023/024 و زنجیرهٔ وابسته را blocked نگه می‌دارد.

## OD-02 — publication/availability قیمت بازار
**پرسش:** تاریخ مؤثر و زمان قابل‌دسترسی بودن قیمت بازار برای محاسبات تاریخی چگونه تعریف شود؟
- A. استفاده از timestampهای واقعی source، با تفکیک market date و observed/available-at.
- B. قرارداد تکمیلی پس از بررسی قابلیت‌های واقعی provider و schema.
- C. deferred تا وجود evidence کافی.

**باید ارائه شود:** فیلدهای موجود، timezone/calendar، زمان انتشار/دریافت، اصلاحات بعدی، market session و رفتار missing/stale data. صرف market date برای ادعای PIT کافی نیست.

**اثر:** S3-B و temporal linkage در S4. بدون evidence از availability نباید full PIT ادعا شود.

## OD-03 — معیار پذیرش evidence تاریخی
**پرسش:** چه شواهدی برای پذیرش effective date، vintage تاریخی، calibration/validation و provenance کافی است؟
- A. فقط artefactهای source-origin با lineage، timestamp، version و قابلیت بازتولید.
- B. ترکیب artefactهای source-origin و ثبت‌های داخلی قابل‌ممیزی، با تفکیک سطح اطمینان.
- C. عدم پذیرش ادعای historical evidence تا ارائهٔ مدارک قوی‌تر؛ معیارها deferred می‌مانند.

**باید تعیین شود:** حداقل metadata، زنجیرهٔ نگهداری، شناسهٔ منبع، تاریخ ایجاد/دریافت، version، روش بازتولید، reviewer و معیار رد.

**مرز غیرقابل مذاکره:** انتخاب A یا B وجود vintage/calibration را ثابت نمی‌کند. S4 باید مخزن و منابع واقعی را بررسی کند. اگر artefact وجود نداشت، AC باز می‌ماند.

## OD-04 — D6 sector-specific drivers/formulas
**پرسش:** آیا برای D6 در V1 فرمول یا Driver sector-specific تصویب می‌شود؟
- A. حفظ وضعیت deferred/inactive تا ارائهٔ evidence و تصویب رسمی.
- B. تصویب موردی فقط برای sector/driver مشخص، پس از ارائهٔ منبع، فرمول، دامنه، تست و اثرات.
- C. عدم ورود این فرمول‌ها به V1 و ثبت تصمیم صریح برای scope آینده.

**باید ارائه شود:** فهرست sectorها و driverهای واقعی، منبع داده، تعریف فرمول، واحدها، edge caseها، تست و تأیید مالک. فرمول بانکی/هلدینگ یا هر صنعت دیگری حدس زده نشود.

**اثر:** Task 030 و S6. D1–D8 در Master Packet تغییر نام نمی‌کنند.

## OD-05 — مسیر تولید تا Stage 9 و EXIT-004
**پرسش:** مسیر تولیدی واقعی ساخته/اثبات شود یا شکاف معماری به‌صورت صریح ثبت گردد؟
- A. پیگیری implementation coordinator/entrypoint/caller و سپس تست E2E با ورودی واقعی upstream.
- B. عدم ساخت مسیر در این مرحله؛ ثبت دقیق شکاف، اثر عملیاتی، مالک تصمیم، اقدام لازم و محدودیت استفاده.
- C. تصمیم deferred تا discovery بیشتر.

**باید ارائه شود:** شواهد caller/entrypoint/session owner، مسیر Stage 3/5/8، orchestration و وضعیت UI. نبود هر مورد با محل جست‌وجو ثبت شود.

**اثر:** EXIT-004 اجازه می‌دهد معیار 043 با اثبات مسیر یا ثبت کامل شکاف/اثر/تصمیم لازم برآورده شود. مسیر B به معنی DONE شدن Taskهای 020/032/036 نیست و ادعای E2E ایجاد نمی‌کند.

## OD-06 — تعریف material برای پارامتر
**تصمیم فنی ثبت‌شده:** **گزینه B — نسخهٔ immutable جدید برای هر تغییر محاسباتی/مدلیِ بالقوه مؤثر.**  
**تاریخ:** 2026-12-15  
**مبنای اختیار:** مالک صریحاً تصمیم‌گیری فنی را به دستیار واگذار کرده است؛ این تصمیم به‌عنوان تصمیم فنی delegated ثبت می‌شود، نه ادعای اینکه مالک شخصاً گزینه B را انتخاب کرده است.

**قاعدهٔ اجرایی:**
- تغییر در مقدار، واحد، فرمول، دامنه/حدود، منبع/روش استخراج، یا بازهٔ اعتبار زمانی، هرگاه بتواند بر ورودی، انتخاب، وزن‌دهی، خروجی، هشدار یا تفسیر مدل اثر بگذارد، material است و باید نسخهٔ immutable جدید با `version_key` مستقل بسازد.
- تغییر metadata صرفاً توصیفی/اداری که هیچ اثر محاسباتی، انتخابی، کنترلی یا معنایی بر مصرف پارامتر ندارد، به‌تنهایی نسخهٔ محاسباتی جدید نمی‌سازد؛ باید در audit/change history قابل ردیابی بماند.
- هیچ tolerance عددی برای نادیده‌گرفتن تغییرات تصویب نشده است. برابری/تفاوت باید بر اساس canonical representation و semantics واقعی پارامتر تعیین شود، نه گردکردن یا آستانهٔ حدسی.
- تغییر مؤثر در effective interval یا منبع، حتی اگر مقدار عددی ثابت بماند، material است.
- fingerprint یا hash به‌تنهایی جایگزین ایجاد و نگهداری نسخهٔ immutable و audit trail نیست.
- اگر سامانه نتواند با اطمینان تشخیص دهد تغییر صرفاً metadata است، باید fail closed کند و نسخهٔ جدید بسازد یا تغییر را رد کند؛ نباید تغییر بالقوه مؤثر را بی‌صدا درجا اعمال کند.

**اثر:** Gate تصمیم OD-06 برای S1 برداشته می‌شود. S1 فقط معیار version enforcement در Task 029 را اجرا می‌کند؛ معیارهای evidence تاریخی، vintage، calibration و Benchmark P/E همچنان خارج از دامنه و باز می‌مانند.

## ثبت پاسخ مالک
| Decision ID | Selected option | Rationale / conditions | Evidence reviewed | Approval date |
|---|---|---|---|---|
| OD-01 | Pending | — | — | — |
| OD-02 | Pending | — | — | — |
| OD-03 | Pending | — | — | — |
| OD-04 | Pending | — | — | — |
| OD-05 | Pending | — | — | — |
| OD-06 | B — delegated technical decision; not a direct owner selection | Material means any change that can affect model inputs, parameter selection, controls, outputs, alerts, or interpretation. Changes to value, unit, formula/method, range/bounds/constraints, source/extraction method, or effective-time validity/interval require a new immutable version with an independent `version_key`. Purely descriptive/administrative metadata may change without a computational version only if it has no computational, selection, control, or semantic effect; it remains auditable. No numeric tolerance is approved. If metadata-only cannot be established, fail closed by versioning or rejecting mutation. A hash alone is insufficient. | Owner delegated technical choice; exact rule supplied in `prompt.md` dated 2026-12-15. No parameter taxonomy, tolerance, or runtime evidence is inferred. | 2026-12-15 |

## اثر تصمیم‌های باز
تا زمان ثبت تصمیم معتبر:
- S1 برای اجرای معیار version enforcement باز است؛ OD-06 طبق تصمیم delegated مورخ 2026-12-15 تعیین تکلیف شده است.
- S3-A منتظر OD-01 است.
- S3-B منتظر OD-01 و OD-02 و خروجی S3-A است.
- S4 برای معیارهای evidence منتظر OD-03 و artefactهای واقعی است.
- S5 منتظر OD-05 است.
- S6 منتظر خروجی S3 تا S5 و تصمیم OD-04 است.

OD-06 از 2026-12-15 با تصمیم فنی واگذارشدهٔ بالا از حالت Pending خارج شده است. این ثبت انتخاب مستقیم مالک را ادعا نمی‌کند. دامنهٔ S1 فقط همین قاعدهٔ version enforcement است؛ vintage تاریخی، calibration، اثبات تاریخ مؤثر و معیارهای دیگر Task 029 همچنان باز می‌مانند.

این سند پاسخ مالک را دریافت می‌کند؛ status رسمی Task فقط در Master Packet و پس از reconciliation تغییر می‌کند.
