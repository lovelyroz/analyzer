# Stage 7 — S0 Owner Decision Contract V1

**Status:** Prepared for owner answers; no decision is assumed approved until the owner explicitly selects it.  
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
**پرسش:** کدام تغییر پارامتر از نظر مدل‌ریسک «material» است و باید نسخهٔ جدید immutable ایجاد کند؟
- A. فقط تغییرات مشخص‌شده در taxonomy مصوب، با تعریف پارامتر به پارامتر.
- B. هر تغییر در مقدار/واحد/فرمول/دامنه/منبع/اعتبار زمانی که خروجی مدل را تغییر دهد یا بتواند تغییر دهد.
- C. همهٔ تغییرات رکوردها، شامل metadata غیرمحاسباتی؛ فقط اگر مالک صریحاً چنین دامنهٔ وسیعی را می‌پذیرد.
- D. deferred تا inventory پارامترها و اثرشان ارائه شود.

**باید ارائه شود:** تعریف material، موارد metadata-only، tolerance مجاز (اگر وجود دارد)، تغییرات منبع/فرمول/واحد، effective date و ارتباط با version_key.

**اثر:** S1. fingerprint ثابت Genesis در تست به‌تنهایی enforcement runtime یا versioning همهٔ تغییرات material را ثابت نمی‌کند. انتخاب C به‌طور پیش‌فرض پذیرفته نیست.

## ثبت پاسخ مالک
| Decision ID | Selected option | Rationale / conditions | Evidence reviewed | Approval date |
|---|---|---|---|---|
| OD-01 | Pending | — | — | — |
| OD-02 | Pending | — | — | — |
| OD-03 | Pending | — | — | — |
| OD-04 | Pending | — | — | — |
| OD-05 | Pending | — | — | — |
| OD-06 | Pending | — | — | — |

## اثر تصمیم‌های باز
تا زمان ثبت تصمیم معتبر:
- S1 منتظر OD-06 است.
- S3-A منتظر OD-01 است.
- S3-B منتظر OD-01 و OD-02 و خروجی S3-A است.
- S4 برای معیارهای evidence منتظر OD-03 و artefactهای واقعی است.
- S5 منتظر OD-05 است.
- S6 منتظر خروجی S3 تا S5 و تصمیم OD-04 است.

این سند پاسخ مالک را دریافت می‌کند؛ status رسمی Task فقط در Master Packet و پس از reconciliation تغییر می‌کند.
