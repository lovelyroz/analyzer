# Stage 7 — Consolidated S4/S5 Execution Wave
Repository: `analyzer`  
Branch: `master`

## هدف موج

کارهای مستقل و قابل پیشبرد باقی‌مانده را در یک موج اجرا کن. کارهای قبلی را تکرار نکن. هرجا وابستگی واقعی به تصمیم مالک، داده یا قرارداد مفقود وجود دارد، فقط همان بخش را BLOCKED نگه دار و شواهد دقیق مانع را ثبت کن.

**این موج نباید به بازبینی یا استخراج مجدد فایل `excel/parsian_periodic.xlsx` برگردد.** استخراج‌های قبلی و ساخت دیتابیس خارج از محدودهٔ این موج‌اند. هیچ workbook جدیدی درخواست نکن.

## اسناد مرجع و قواعد

ابتدا این سه سند را کامل بخوان:

1. `stage7/STAGE7_MASTER_WORKING_PACKET.md`
2. `stage7/STAGE7_WAVE_EXECUTION_PLAN_V1.md`
3. `stage7/STAGE7_WAVE_REPORT.md`

همچنین `WORKFLOW_RULES.md` و قرارداد فنی `07_Stage7_Valuation.md` را بررسی کن.

Master Packet مرجع یگانهٔ Task identity، AC و status است. هیچ AC یا تصمیم مالک را تغییر نده. شواهد قبلی و نتایج تست مالک را دوباره اجرا یا بازنویسی نکن.

## بخش اول — Task 029 / S7-T007: معیارهای باز

چهار معیار باز Task 029 را جداگانه بررسی کن:

1. Runtime validation برای evidence تاریخ `effective_from` و جلوگیری از backdating.
2. وجود و اعتبار historical vintages واقعی.
3. Calibration/validation evidence.
4. Temporal provenance، validation و linkage برای Benchmark P/E.

فایل‌های اصلی:
- `src/valuation/parameters.py`
- `src/valuation/engine.py`
- `src/valuation/__init__.py`
- `src/tests/test_stage7_valuation.py`
- فایل‌ها و قراردادهای مرتبط با benchmark و historical observations.

برای هر معیار:
- AC رسمی و dependency را از Master Packet استخراج کن.
- implementation فعلی، callerها و تست‌های واقعی را بررسی کن.
- مشخص کن نقص implementation وجود دارد یا فقط evidence خارجی/مالک مفقود است.
- اگر نقص روشن و قابل اثباتی در کد، تحت قراردادهای مصوب موجود است، اصلاح و regression test اضافه کن.
- برای vintage، calibration یا benchmark تاریخی، دادهٔ مصنوعی را جایگزین evidence واقعی نکن.
- OD-03 را خودسرانه تصمیم‌گیری نکن؛ فقط شواهد لازم برای تصمیم را مشخص کن.
- ادعای full PIT یا persistence ایجاد نکن.

Task 029 فقط در صورت احراز تمام دامنهٔ رسمی می‌تواند DONE شود؛ سبز بودن تست‌ها به‌تنهایی کافی نیست.

## بخش دوم — S5 / مسیر تولیدی تا Stage 9

موضوعات مرتبط را با وضعیت فعلی سورس بررسی کن:

- `020 · S7-TEST-004`
- `032 · S7-T010`
- `036 · S7-PLAN-002`
- `043 · S7-EXIT-004`
- `OD-05`

هدف، تعیین وضعیت واقعی مسیر production از Stage 3/4/5/7/8 تا Stage 9 است.

بررسی کن:
- آیا application entrypoint یا coordinator واقعی وجود دارد؟
- آیا caller تولیدی Stage 5 به Stage 7 متصل است؟
- Session ownership و transaction lifecycle در مسیر واقعی مشخص است؟
- آیا Stage 8 و Stage 9 در همان execution path واقعی فراخوانی می‌شوند؟
- آیا خروجی Stage 9 توسط caller واقعی مصرف می‌شود؟
- چه تستی از مسیر واقعی استفاده می‌کند و کدام تست فقط service integration یا fixture مصنوعی است؟

Audit DONE قبلی Task 031 را تکرار نکن؛ فقط تغییر یا شاهد جدید را بررسی کن.

**ممنوع:**
- ساخت orchestrator یا caller مصنوعی برای سبزکردن تست.
- استفاده از mock یا دادهٔ fixture به‌عنوان اثبات E2E واقعی.
- ادعای production readiness بدون شاهد.
- تغییر قرارداد مالکیت Session یا transaction بدون تصمیم معتبر.

اگر مسیر واقعی وجود ندارد، شکاف را با فایل‌ها، callerهای بررسی‌شده، اثر فنی و تصمیم لازم مالک ثبت کن. Taskهای E2E مستقل را صرفاً با ثبت gap، DONE نکن.

## بخش سوم — کارهای وابسته و قابل carry-forward

این موارد را فقط از نظر dependency و وضعیت جاری تطبیق بده؛ implementation آن‌ها را دور نزن:

- `OD-01 / S3-A`: نتیجهٔ فعلی PARTIALLY READY است؛ implementation همچنان BLOCKED. فایل Parsian را دوباره بازبینی نکن.
- `OD-02`: تصمیم publication/availability و temporal semantics قیمت بازار هنوز pending است.
- `S3-B`: تا رفع dependencyهای OD-01، OD-02 و قراردادهای لازم، BLOCKED بماند.
- `022–027 / S7-T013 تا S7-T018`: فقط کار مستقل و مجاز را از کار وابسته جدا کن. هیچ historical P/E از دادهٔ فاقد provenance تولید نکن.
- `030 / S7-T008`: OA1.5 و Driverهای sector-specific را بدون قرارداد و dependency معتبر پیاده‌سازی نکن.
- `021 / S7-TEST-005`: اگر AC رسمی و مستقل در Master Packet موجود نیست، آن را جعل یا بازتعریف نکن؛ OPEN باقی بماند و ابهام ثبت شود.
- `038 / S7-PLAN-004` و `033 / S7-T011`: بازنگری نهایی Engine را تا تعیین تکلیف dependencyهای رسمی جلو نبر.

Taskهای DONE و operationهای DONE را بازگشایی نکن.

## بخش چهارم — اصلاح خرابی encoding اسناد

Agent قبلی گزارش کرده که بخشی از متن فارسی در سه سند مدیریتی به `????` تبدیل شده است.

در همین موج این مشکل را اصلاح کن:

- `stage7/STAGE7_MASTER_WORKING_PACKET.md`
- `stage7/STAGE7_WAVE_EXECUTION_PLAN_V1.md`
- `stage7/STAGE7_WAVE_REPORT.md`

الزامات:
1. ابتدا محتوای فعلی هر سه فایل را با UTF-8 بخوان.
2. محل‌های خراب را دقیق شناسایی کن.
3. متن معتبر را از شواهد تاریخی و نسخه‌های قابل اتکای موجود بازیابی کن؛ متن سالم را بازنویسی نکن.
4. هیچ تاریخچه، Task، AC، تصمیم یا شاهدی را حذف نکن.
5. هر سه فایل را UTF-8 واقعی ذخیره کن.
6. بعد از نوشتن، هر سه فایل را دوباره fetch/read کن و صحت متن فارسی و نبود `????` در بخش‌های اصلاح‌شده را بررسی کن.
7. تغییرات را محدود و قابل بازبینی نگه دار.

فایل مدیریت چهارمی ایجاد نکن.

## بخش پنجم — گزارش و به‌روزرسانی موج

فقط همین سه سند مدیریتی را به‌روزرسانی کن.

در Wave Report ثبت کن:
- Wave ID و عنوان واقعی موج.
- Task IDهای بررسی‌شده و status قبل/بعد.
- فایل‌ها و callerهای بررسی‌شده.
- تغییرات کد و تست، در صورت وجود.
- ACهای اثبات‌شده، باز و BLOCKED.
- شواهد جدید و owner-only evidence موردنیاز.
- نتیجهٔ بررسی production path.
- اصلاح encoding و روش verification.
- مواردی که عمداً به‌دلیل dependency اجرا نشدند.

در Master Packet فقط status یا evidence معیارهایی را تغییر بده که واقعاً اثبات شده‌اند.

در Wave Plan:
- dependencyهای واقعی را حفظ کن.
- وضعیت S3-B و S3-C را با gateهایشان مشخص نگه دار.
- موج بعدی را بر اساس خروجی واقعی این موج تنظیم کن.
- هیچ موجی را صرفاً با تغییر نام، تکمیل‌شده معرفی نکن.

بخش موج فعال Wave Report را پس از ثبت نتیجه reset کن.

## محدودیت اجرای مالک

- pytest اجرا نکن.
- migration اجرا نکن.
- به دیتابیس عملیاتی متصل نشو و آن را تغییر نده.
- Git command، push یا merge اجرا نکن.
- اگر کد تغییر کرد، یک فرمان PowerShell تجمیع‌شده برای تست‌های مرتبط ارائه بده.
- اگر تستی اجرا نشده، صریحاً اجرا‌نشده ثبت کن.

## قالب تحویل

در پایان دقیقاً این موارد را گزارش کن:

1. Wave ID و دامنهٔ نهایی.
2. فهرست Taskها با status قبل و بعد.
3. تغییرات کد و فایل‌ها.
4. ACهای اثبات‌شده با مسیر تست/شاهد.
5. ACهای باز یا BLOCKED و dependency دقیق.
6. نتیجهٔ S5 و وضعیت واقعی production path.
7. وضعیت OD-01، OD-02، OD-03 و OD-05 بدون اختراع تصمیم.
8. نتیجهٔ اصلاح encoding و verification سه سند.
9. فرمان واحد PowerShell برای owner verification، در صورت نیاز.
10. دقیقاً یک پیشنهاد برای قدم بعدی.

**DONE را فقط با evidence اعلام کن.** گزارش مستنداتی، تست اجرا‌نشده یا نبودن خطا در یک audit به‌تنهایی معیار پذیرش را نمی‌بندد.