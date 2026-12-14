# Stage 7 — Wave Execution & Control Protocol V1

**Status:** Operational draft; owner approval applies to owner decisions and each Wave Contract.  
**Scope:** کنترل اجرای Taskهای موجود Stage 7؛ این پروتکل Task یا AC جدید ایجاد نمی‌کند.

## 1. مرجعیت و تقدم
1. قرارداد Stage 7 و تصمیم‌های معتبر مالک، outcome فنی مصوب را تعیین می‌کنند.
2. `STAGE7_MASTER_WORKING_PACKET.md` تنها مرجع رسمی Task ID، Outcome، Acceptance Criteria، dependency و status است.
3. Wave Contract محدودهٔ اجرایی و نگاشت AC به شواهد را مشخص می‌کند و حق تغییر AC را ندارد.
4. Wave Report تاریخچهٔ اجرا، خروجی آزمون، blocker و reconciliation را ثبت می‌کند.
5. Checklist Register صرفاً نمای ردیابی است.
6. Work Log و گزارش‌های ممیزی تاریخچه/شواهدند، نه مرجع مستقل وضعیت.
7. Task DONE یا تصمیم settled بدون دستور مالک یا شاهد بازتولیدپذیر regression بازگشایی نمی‌شود.

## 2. واحد اجرا: Wave
هر Wave مجموعه‌ای از Taskهای مرتبط است، اما هویت، AC و وضعیت هر Task مستقل می‌ماند. پیش از تخصیص باید dependency واقعی، فایل/قرارداد مشترک، منبع داده، مرز تغییرپذیر و امکان اجرای موازی بررسی شود. شباهت موضوعی به‌تنهایی دلیل ادغام نیست.

## 3. چرخهٔ اجباری هر Wave
### DISCOVERY — فقط خواندنی
- Master Packet، قرارداد معماری، Task-specific evidence و تصمیم‌های مالک را بخوان.
- شناسه و status هر Task را در همان لحظه تأیید کن.
- Outcome و AC را عیناً استخراج کن؛ paraphrase جای متن اصلی را نمی‌گیرد.
- dependency، shared resource، owner input، test owner و خطرهای regression را ثبت کن.
- کار را به مستقل، وابسته، blocked یا reconciliation-only طبقه‌بندی کن.

### CONTRACT — پیش از تغییر
- هدف، Taskها، ACهای دقیق، فایل‌های مجاز، non-goals و ترتیب را مشخص کن.
- برای هر AC: شاهد مورد انتظار، محل شاهد و روش verification بنویس.
- پیش‌نیاز تصمیم مالک را به گزینه‌های روشن تبدیل کن؛ جواب را حدس نزن.
- اگر قرارداد یا evidence لازم مفقود است، اجرا را متوقف و blocker ثبت کن.

### IMPLEMENTATION
- فقط در محدودهٔ Wave Contract تغییر ایجاد شود.
- تغییرات معماری، migration، schema یا قرارداد مشترک بدون مجوز صریح خارج از scope ممنوع است.
- تست جدید یا تغییر تست باید به AC مشخص متصل باشد.
- وضعیت رسمی Task در حین پیاده‌سازی تغییر نمی‌کند.

### OWNER VERIFICATION
- اجرای تست و پذیرش نهایی با مالک است.
- فرمان، محیط، نتیجه، تعداد pass/fail/skip و هر محدودیت باید دقیق ثبت شود.
- نتیجهٔ یک تست هدفمند به کل suite یا E2E تعمیم داده نشود.
- شکست قبلی بدون اجرای مجدد معتبر، مبنای ادعای رفع یا تکرار شکست نیست.

### RECONCILIATION
- هر AC را به شاهد صریح وصل کن.
- موارد بدون شاهد را باز نگه دار؛ مستندسازی policy جای runtime evidence را نمی‌گیرد.
- پیشنهاد تغییر status را با استدلال و شواهد به Master Packet منتقل کن؛ فقط پس از reconciliation مجاز است.
- Taskهای DONE را صرفاً برای مرتب‌سازی موج دوباره باز نکن.

## 4. قواعد ویژهٔ Stage 7
- D1–D8 همان شناسه‌های موجود در قرارداد Task 030 هستند. تصمیم‌های مالک این برنامه فقط با شناسه‌های OD-01 تا OD-06 نام‌گذاری می‌شوند.
- full PIT، vintage تاریخی، calibration، provenance یا E2E فقط با evidence واقعی ادعا می‌شود.
- Genesis و fingerprint تستی معادل تاریخچهٔ واقعی parameter vintage نیستند.
- material بودن پارامتر باید تعریف و تصویب شود؛ پیش‌فرض «همه material هستند» ممنوع است.
- ثبت شکاف معماری مطابق EXIT-004 می‌تواند خود معیار خروج 043 را برآورده کند، اگر شکاف، اثر و تصمیم لازم مالک صریح ثبت شده باشد؛ اما این موضوع Taskهای E2E مستقل را DONE نمی‌کند.
- ثبت شکاف به معنی اثبات زنجیره یا تکمیل Stage 7 نیست.
- انتخاب EPS/price candidate باید temporal pairing و fallback را پوشش دهد؛ داده یا فرمول مالی حدس زده نشود.
- Task 053 / 053-10 DONE است و فقط در صورت regression مستند قابل بازگشایی است.
- W1 را مالک اجرا می‌کند؛ ایجنت نباید نتیجهٔ اجرا نشده را فرض کند.

## 5. حداقل محتوای Wave Contract
1. Wave ID، نسخه، تاریخ و baseline Master Packet.
2. Task ID و status رسمی هنگام شروع.
3. Outcome و تمام ACها به نقل دقیق.
4. dependency و owner decisions.
5. in-scope / out-of-scope و فایل‌های مجاز.
6. جدول AC → implementation/evidence → verification.
7. تست‌ها، فرمان‌ها و مسئول اجرای آن‌ها.
8. معیار توقف، rollback و ریسک regression.
9. reconciliation نهایی و پیشنهاد status، بدون اعمال خودکار.

## 6. ممنوعیت‌ها
- ساخت Task ID یا AC موازی.
- استفادهٔ دوباره از D1–D5 برای تصمیم‌های مالک جدید.
- تغییر status بر اساس گزارش ایجنت بدون شاهد.
- ادعای full PIT یا E2E از روی تست unit/service محدود.
- ساخت vintage یا calibration مصنوعی و معرفی آن به‌عنوان historical evidence.
- تغییر فرمول، threshold، منبع داده، period basis یا sector mapping بدون تصمیم معتبر.
- اجرای تست توسط ایجنت برخلاف قاعدهٔ مالکیت تست.

