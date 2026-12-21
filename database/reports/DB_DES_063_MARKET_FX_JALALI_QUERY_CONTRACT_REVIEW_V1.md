# DB-DES-063 — Review of Market/FX Jalali Query Contract V1

تاریخ: 2026-12-21  
وضعیت: INDEPENDENT DESIGN REVIEW — BLOCKED FOR ADMISSION  
مبنای بررسی: DB-DES-062 (commit 2911299112f0baa0282ec15eb5fa4a1fb2018a89)

## 1. دامنه

این بازبینی فقط سازگاری داخلی قرارداد DB-DES-062، شفافیت طبقه‌بندی و کفایت معیارهای تست مصنوعی را بررسی می‌کند. هیچ دیتابیس عملیاتی یا backup باز نشده؛ SQL اجرا نشده؛ کد، schema، migration یا داده تغییر نکرده است.

## 2. یافته‌های لازم‌الاصلاح

### F-01 — شمارش NOT_APPLICABLE در result envelope

Predicate قرارداد فقط ردیف‌هایی را انتخاب می‌کند که حداقل یکی از سه جزء Jalali غیرNULL باشد. بنابراین در خروجی query، ردیف all-NULL وجود ندارد و not_applicable_count الزاماً صفر است. در عین حال طبقه‌بندی all-NULL به NOT_APPLICABLE تعریف شده است.

**اصلاح لازم:** معنای شمارش‌ها را صریح کنید. یکی از دو گزینه باید انتخاب شود:
- خروجی query فقط ردیف‌های دارای حداقل یک جزء غیرNULL را طبقه‌بندی کند؛ در این حالت not_applicable_count حذف یا به‌طور ثابت صفر و خارج از شمارش rows_scanned تعریف شود؛ یا
- query تمام ردیف‌ها را بخواند و all-NULLها را نیز بشمارد.

برای حفظ کمینه‌بودن scan، گزینه اول ترجیح دارد؛ اما نباید all-NULL را هم‌زمان به‌عنوان طبقه‌بندی خروجی و ردیف حذف‌شده معرفی کرد.

### F-02 — نوع runtime اجزای تاریخ و reason code

قرارداد می‌گوید Boolean، float، رشته و coercion ضمنی پذیرفته نیست؛ اما reason_codeهای تعریف‌شده فقط tuple ناقص و تاریخ نامعتبر را پوشش می‌دهند. همچنین وضعیت نهایی برای fixture دارای نوع نامعتبر بین ERROR و BLOCKED باز گذاشته شده است.

**اصلاح لازم:** مرز را مشخص کنید:
- ناسازگاری declared schema/type با capability قرارداد → BLOCKED؛
- مقدار runtime غیر integer واقعی در یک ردیف → VIOLATION با reason code مستقل، یا ERROR فقط اگر adapter نتواند مقدار را به‌صورت lossless تشخیص دهد.

پیشنهاد: reason code مستقل `JALALI_COMPONENT_TYPE_INVALID` و status برابر VIOLATION، مشروط به اینکه مقدار خام بدون coercion قابل تشخیص باشد. Boolean باید جداگانه رد شود، چون در Python زیرکلاس int است.

### F-03 — پوشش expected-result برای ۱۴ گروه تست

گروه‌های تست فعلی، سناریوها را نام می‌برند اما expected result دقیق و قابل مقایسه برای همه موارد ارائه نمی‌کنند؛ به‌ویژه type-invalid، schema capability failure، truncated result و duplicate key.

**اصلاح لازم:** برای هر case یک ورودی fixture و expected envelope دقیق ثبت شود؛ status، شمارش‌ها، violation tupleها و reason codeها باید مشخص باشند. تست comparator نباید صرفاً count را مقایسه کند.

### F-04 — comparator و admission

DB-DES-062، `EXACT_VIOLATION_SET` را فقط به‌صورت پیشنهاد مطرح می‌کند و تأیید آن را به allowlist در DB-DES-039 موکول کرده است. در این بازبینی، محتوای allowlist منبع به‌طور مستقل در دسترس و قابل تأیید نبود.

**Disposition:** comparator تأیید نشده باقی می‌ماند. هیچ نام comparator جایگزینی حدس زده یا به allowlist نسبت داده نمی‌شود. پیش از promotion باید متن authoritative DB-DES-039 و نسخه/شناسه دقیق comparator با سند تطبیق داده شود.

### F-05 — read-only proof

شرح تست read-only در DB-DES-062 معیار هدف را بیان می‌کند، نه شواهد اجرای واقعی. باید در harness مصنوعی اثبات شود که query فقط از statement ثابت استفاده می‌کند، DDL/DML و ATTACH رد می‌شوند و ورودی caller نمی‌تواند SQL یا path دلخواه تزریق کند.

**Disposition:** تا ارائه شواهد runtime، read-only proof باز است.

## 3. تصمیم بازبینی

- DB-DES-062 برای ادامه طراحی مناسب است، اما برای promotion به Registry اجرایی آماده نیست.
- F-01 تا F-03 باید در نسخه بعدی قرارداد با expected outputs صریح اصلاح شوند.
- F-04 نیازمند تطبیق مستقیم با allowlist authoritative DB-DES-039 است.
- F-05 نیازمند harness و تست مصنوعی read-only است.
- این بازبینی هیچ query اجرایی یا Registry entry تصویب نمی‌کند.

## 4. گیت

- G2: OPEN.
- Query admission: NOT APPROVED.
- Phase B: NOT READY.
- Historical-v9 v28 forward-upgrade: HOLD.
- هیچ Taskی بر اساس این بازبینی DONE اعلام نمی‌شود.
