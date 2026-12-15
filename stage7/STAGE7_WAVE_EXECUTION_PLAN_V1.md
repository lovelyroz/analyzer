# Stage 7 — Wave Execution Plan

**مرجعیت:** Master Packet تنها مرجع Task identity/status/Outcome/AC/dependency است. این سند برنامهٔ اجرا و gateها را تعیین می‌کند؛ حق بازتعریف Task یا AC ندارد.  
**آخرین بازنگری:** 2026-12-15

## قواعد تخصیص و اجرا
- موج‌ها بر اساس dependency واقعی، مرز تغییر کد/قرارداد و امکان اثبات مستقل تعریف می‌شوند.
- پیش از هر موج، Master Packet و قرارداد معماری جاری خوانده و Task/AC/status/dependency به‌روز استخراج می‌شوند.
- یک موج = یک prompt جامع agent + یک اجرای نهایی مالک + حداکثر یک prompt اصلاحی.
- agent باید inspection، implementation، regression/integration coverage و گزارش evidence را در همان prompt انجام دهد؛ کار جزئی مستنداتی موج مستقل نمی‌سازد.
- تست‌ها را مالک اجرا می‌کند. فرمان‌ها باید دقیق و قابل کپی باشند؛ تست‌های موازی فقط با isolation اثبات‌شده.
- Taskهای DONE فقط carry-forward یا reconciliation-only هستند. Taskهای BLOCKED وارد implementation نمی‌شوند تا gate واقعی رفع شود.
- گزارش اجرا در [Wave Report](STAGE7_WAVE_REPORT.md) ثبت می‌شود؛ status رسمی فقط در Master Packet تغییر می‌کند.

## موج‌ها

| Wave | عنوان | Task/موضوع | Gate شروع | خروجی / وضعیت |
|---|---|---|---|---|
| S0 | Discovery & owner decisions | OD-01 تا OD-06 | شواهد منبع و اختیار تصمیم | Discovery انجام شد؛ OD-06 حل‌شده، OD-01 تا OD-05 به‌جز آن همچنان pending/blocked مطابق evidence |
| S1 | Parameter materiality/version enforcement | Task 029، فقط معیار version enforcement | OD-06 resolved | **COMPLETED 2026-12-15**؛ owner 148 passed در 3.31s؛ Task 029 = PARTIAL 4/8 |
| S2 | Evidence/status reconciliation | Task 027، 021 و operation 053-10 | Master Packet و evidence جاری | **COMPLETED 2026-12-14**؛ 027 BLOCKED، 021 OPEN، 053-10 DONE |
| S3-A | EPS identity & period contract | Task 023 ? dependencies | OD-01 + canonical source readiness | **PARTIALLY READY? implementation BLOCKED**? ?????? ?????? artifact ???????? ????? ??: A35/A40 basic EPS ?? ????? ???????? ???????? A41 net EPS candidate ?? ???? ????/???? B/C/D ????????? ????/??/??? ????/??/??? ????/??/?? ?????? B ???????????? ? C/D ???????????/??????????????????. attribution? YTD/standalone ? start date? source/report-version/publication ? TTM policy ???????????? hash??? ????? blocker ?????? |
| S3-B | Candidate contract & temporal pairing | Task 024، 022 و Task 052 | OD-01 و OD-02 + S3-A + market availability evidence | WAITING؛ temporal pairing، candidate completeness و fallback |
| S3-C | P/E integration & verification | Taskهای valuation وابسته و OA1.5/Task 030 در حد AC رسمی | S3-B پذیرفته‌شده؛ داده و contract آماده | WAITING؛ implementation/test محدود به AC |
| S4 | Parameter evidence audit & runtime controls | Task 029، evidence date، vintage، calibration و Benchmark provenance | OD-03 + evidence واقعی | WAITING؛ هر AC جداگانه PASS / NOT EVIDENCED / BLOCKED |
| S5 | Production path & architecture gap | Task 020، 032، 036 و EXIT-004 / Task 043 | OD-05 | WAITING؛ مسیر واقعی با تست معتبر یا شکاف و اثر/تصمیم مالک |
| S6 | Engine final review & Stage exit | Task 038، 033، 037، 034 و معیارهای خروج | S3 تا S5 reconciled؛ dependencies تعیین تکلیف | WAITING؛ Stage 7 تا احراز تمام gateها OPEN می‌ماند |

## تصمیم‌ها و gateهای مالک

| ID | موضوع | وضعیت | اثر |
|---|---|---|---|
| OD-01 | EPS identity? period basis? TTM ? ???? ????? A41 | **PARTIALLY READY; implementation blocked** | hash ? ??????? workbook ???????? ???????? ??????? ????? A41 basic net EPS ? IRR/share ????? ???????? ??????? ??? metric approval? attribution? duration basis/interval? source/publication/version linkage ? TTM rule ???????????. ???? C value ???? (?225) ??? ??? mapping proof ??????? extraction convention ???? ???? ?? ingest ????? S3-A/S3-B ?? ??? ??? gate?? ????? ???????? |
| OD-02 | publication/availability و temporal semantics قیمت بازار | PENDING | S3-B/S4 |
| OD-03 | معیار پذیرش evidence برای effective date، vintage، calibration و provenance | PENDING | S4؛ تصمیم به‌تنهایی evidence تولید نمی‌کند |
| OD-04 | Driverها و فرمول‌های sector-specific در D6؛ تصویب یا deferred رسمی | PENDING | S6 / Task 030 |
| OD-05 | مسیر تولیدی تا Stage 9: coordinator/caller یا ثبت شکاف با اثر و تصمیم لازم | PENDING | S5 / EXIT-004 |
| OD-06 | تعریف عملیاتی material برای parameter change | **RESOLVED 2026-12-15 — delegated technical decision, Option B** | S1 completed |

**OD-06 rule:** هر تغییری که بتواند بر model inputs، parameter selection، controls، outputs، alerts یا interpretation اثر بگذارد material است و نسخهٔ immutable جدید با `version_key` مستقل می‌خواهد. تغییر value، unit، formula/method، bounds/constraints، source/extraction یا effective-time interval همیشه material است، حتی اگر مقدار عددی ثابت بماند. metadata توصیفی فقط وقتی بدون نسخهٔ محاسباتی تغییر می‌کند که عدم اثر محاسباتی، انتخابی، کنترلی و معنایی روشن باشد؛ در غیر این صورت fail-closed. numeric tolerance تصویب نشده و hash به‌تنهایی enforcement نیست. این تصمیم با تفویض صریح اختیار فنی مالک اتخاذ شد، نه انتخاب مستقیم گزینه توسط مالک.

**نام‌گذاری:** D1–D8 شناسه‌های قرارداد موجود Task 030 هستند؛ OD-01 تا OD-06 شناسه‌های تصمیم این برنامه‌اند.

## نگاشت معیارهای باز Task 029

| معیار رسمی | موج | Gate |
|---|---|---|
| immutable version برای تغییر مادی پارامتر | S1 — بسته | OD-06 |
| runtime validation برای evidence تاریخ effective_from و anti-backdating | S4 | OD-03 + contract موجود |
| authentic historical vintages | S4 | OD-03 + منبع تاریخی واقعی |
| calibration/validation evidence | S4 | OD-03 + artefact واقعی |
| temporal Benchmark P/E provenance/validation/linkage | S4 (با interface خروجی S3-B) | OD-02 و OD-03؛ OD-01 فقط در صورت dependency محاسباتی مستند |

این نگاشت AC رسمی را تغییر نمی‌دهد. policy، owner approval یا fingerprint test به‌تنهایی runtime/vintage/calibration را نمی‌بندد.

## Carry-forward و gateهای توقف
- Task 027 همچنان BLOCKED؛ guardهای legacy fail-closed، محاسبهٔ historical P/E از raw EPS/market observations را اثبات نمی‌کنند.
- Task 021 همچنان OPEN؛ AC مستقل باید از Master Packet استخراج شود و صرف reconciliation آن را نمی‌بندد.
- Task 053 و operation 053-10 DONE؛ بدون regression مستند بازگشایی نشوند.
- Task 031 DONE برای audit معماری است، نه E2E.
- نبود OD لازم، دادهٔ EPS/market معتبر، period/availability contract یا evidence واقعی، موج وابسته را متوقف می‌کند.
- ثبت شکاف EXIT-004 فقط می‌تواند معیار مربوط به gap را satisfy کند؛ Taskهای E2E مستقل باز می‌مانند.
- W1 یک موج مستقل Database است و خارج از برنامهٔ اجرایی Stage 7 محسوب می‌شود.
