# Stage 7 — Task Checklist Register V1

**Authority:** این فایل فقط نمای ردیابی است. Master Packet تنها مرجع رسمی Outcome، AC، dependency و status است. پیش از freeze هر Wave، متن AC باید عیناً از Master Packet نقل شود.

## چک‌لیست مشترک هر Task
- [ ] شناسه، عنوان و status رسمی در Master Packet تأیید شد.
- [ ] Outcome و تمام ACها عیناً استخراج شد.
- [ ] هر AC به evidence و روش verification مشخص متصل شد.
- [ ] dependency، shared resource و owner-only input مشخص شد.
- [ ] محدودهٔ مجاز، non-goals و ریسک regression تثبیت شد.
- [ ] تغییرات کامل و diff بازبینی شد.
- [ ] تست با فرمان دقیق توسط مالک اجرا شد، در صورت الزام.
- [ ] نتیجهٔ هر AC جداگانه PASS / PARTIAL / NOT EVIDENCED / BLOCKED شد.
- [ ] پیشنهاد status با Master Packet تطبیق داده شد.
- [ ] تغییر status فقط در Master Packet و با evidence مجاز اعمال شد.

## ردیابی موضوعی (خلاصه؛ جایگزین AC رسمی نیست)

| Task | شناسه | وضعیت مبنا | Wave | یادداشت کنترلی |
|---|---|---|---|---|
| 020 | S7 production path | مطابق Master Packet | S5 | شکاف ثبت‌شده به‌تنهایی Task را DONE نمی‌کند |
| 021 | Stage 7 related task | مطابق Master Packet | S2 | فقط reconciliation مگر AC باز اجرای جدید بخواهد |
| 022 | S7 dependency | BLOCKED در مبنای قبلی؛ refresh لازم | S3-B | dependency candidate contract |
| 023 | EPS identity/period | BLOCKED در مبنای قبلی؛ refresh لازم | S3-A | OD-01 |
| 024 | integrated candidate selection | BLOCKED در مبنای قبلی؛ refresh لازم | S3-B | OD-01/02، temporal pairing و fallback |
| 027 | legacy-input guard reconciliation | BLOCKED در مبنای قبلی؛ refresh لازم | S2 | guard پس از S7-IMPLEMENT-065 فقط candidate evidence |
| 029 | S7-T007 | PARTIAL 3/8 | S1 + S4 | پنج AC باز؛ هر AC جداگانه ردیابی شود |
| 030 | S7-T008 | PARTIAL 6/8 | S3-C + S6 | D1–D8 محفوظ؛ OA1.5 و D6 محدودیت دارند |
| 031 | S7-T009 | DONE | carry-forward | audit DONE ≠ production E2E |
| 032 | S7-T010 | BLOCKED در مبنای قبلی؛ refresh لازم | S5 | E2E واقعی مستقل |
| 033 | S7-T011 | OPEN/طبق Master Packet refresh شود | S6 | engine review dependency-aware |
| 034 | S7-T012 | OPEN در مبنای قبلی؛ refresh لازم | S6 | Stage approval |
| 036 | S7-PLAN-002 | BLOCKED در مبنای قبلی؛ refresh لازم | S5 | E2E/production path |
| 037 | S7-PLAN-003 | DONE/طبق Master Packet refresh شود | S6 | فقط در scope رسمی خود |
| 038 | S7-PLAN-004 | PARTIAL 4/5 در مبنای قبلی | S6 | final engine review باقی |

**هشدار:** وضعیت‌های جدول بالا baseline مستندشده در بازبینی قبلی‌اند، نه جایگزین refresh. هر اختلاف باید با Master Packet جاری حل شود. برای Taskهایی که وضعیت در این جدول مشخص نشده، از Master Packet بخوانید؛ status حدس زده نشود.

## Task 029 — پنج AC باز
- [ ] Runtime validation برای evidence تاریخ effective_from و جلوگیری از backdating.
- [ ] الزام نسخهٔ immutable مدل برای تغییرات مؤثر پارامتر.
- [ ] vintageهای تاریخی اصیل.
- [ ] شواهد calibration/validation.
- [ ] provenance و validation/linkage زمانی Benchmark P/E.

این فهرست خلاصه است؛ عبارت دقیق AC فقط از Master Packet نقل شود. تعریف material تابع OD-06 است. OD-03 فقط معیار پذیرش evidence را تعیین می‌کند و وجود evidence را اثبات نمی‌کند.

## Task 030 — دو AC باز
- [ ] تعیین تکلیف معتبر Driverها/فرمول‌های sector-specific در D6، در صورت تصویب و وجود شواهد.
- [ ] پیاده‌سازی و اثبات OA1.5 برای انتخاب آخرین مجموعهٔ کامل و معتبر و fallback.

D1–D5 در قرارداد Task 030 deferred/inactive هستند؛ شناسه‌های تصمیم مالک جدید با OD-01 تا OD-06 نوشته شوند تا collision رخ ندهد.

## Reconciliation guardها
- [ ] Task 027: تطبیق دقیق AC با guard رد `historical_pe_values` و تست‌های پس از S7-IMPLEMENT-065؛ اجرای تست توسط مالک و خروجی ثبت شود.
- [ ] Task 053 / 053-10: cross-reference شواهد DONE؛ بدون بازگشایی.
- [ ] Task 031: audit DONE؛ از آن به‌عنوان evidence برای E2E استفاده نشود.
- [ ] EXIT-004: اگر مسیر واقعی اثبات نشد، شکاف + اثر + تصمیم لازم مالک ثبت شود؛ این فقط معیار خروج 043 را پوشش می‌دهد، نه Taskهای E2E مستقل.
