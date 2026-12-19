# Stage 7 — Wave Execution Plan

**مرجعیت:** Master Packet تنها مرجع Task identity/status/Outcome/AC/dependency است. این سند برنامهٔ اجرا و gateها را تعیین می‌کند؛ حق بازتعریف Task یا AC ندارد.  
**آخرین بازنگری:** 2026-12-19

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
| S3-A | EPS identity & period contract | Task 023 و وابستگی‌ها | OD-01 + canonical source readiness | **PARTIALLY READY؛ implementation BLOCKED**؛ workbook برای تحلیل تأیید شده و A41 فقط candidate است؛ تأیید معنای EPS، source/publication/version، attribution، مبنای دوره و بازه، و سیاست TTM همچنان لازم است |
| S5-FU | Owner Decision Readiness & Independent Progress | Task 029 / OD-03; production path / OD-05; independent work scan | Documentary evidence and owner decisions | **REVIEW COMPLETED 2026-12-19**; four Task 029 criteria remain open; OD-05 options prepared for owner decision; no qualifying independent task found; no code or tests changed; statuses unchanged |



| S3-B | Candidate contract & temporal pairing | Task 024، 022 و Task 052 | OD-01 و OD-02 + S3-A + market availability evidence | WAITING؛ temporal pairing، candidate completeness و fallback |
| S3-C | P/E integration & verification | Taskهای valuation وابسته و OA1.5/Task 030 در حد AC رسمی | S3-B پذیرفته‌شده؛ داده و contract آماده | WAITING؛ implementation/test محدود به AC |
| S4 | ممیزی شواهد پارامتر و کنترل‌های زمانی | Task 029؛ evidence date، vintage، calibration و provenance benchmark | OD-03 + evidence واقعی | **ممیزی ایستا تکمیل شد 2026-12-15**؛ چهار معیار باقی‌مانده اثبات نشدند و Task 029 روی PARTIAL (4/8) می‌ماند؛ بدون تغییر کد یا اجرای تست |
| S5 | مسیر تولیدی و شکاف معماری | Task 020، 032، 036 و EXIT-004 / Task 043 | OD-05 | **ممیزی مسیر تکمیل شد 2026-12-15**؛ مسیر واقعی تا Stage 9 اثبات نشد؛ Taskهای 020/032/036 BLOCKED و 043 OPEN می‌مانند تا تصمیم OD-05؛ بدون تغییر کد یا اجرای تست |
| S6 | Engine final review & Stage exit | Task 038، 033، 037، 034 و معیارهای خروج | S3 تا S5 reconciled؛ dependencies تعیین تکلیف | WAITING؛ Stage 7 تا احراز تمام gateها OPEN می‌ماند |

## تصمیم‌ها و gateهای مالک

| ID | موضوع | وضعیت | اثر |
|---|---|---|---|
| OD-01 | هویت EPS، مبنای دوره و TTM برای candidate A41 | **PARTIALLY READY؛ implementation BLOCKED** | هویت workbook برای تحلیل روشن است؛ A41 mapping مصوب نیست. تعریف metric، attribution، مبنای دوره و بازه، lineage انتشار/نسخه و قاعدهٔ TTM حل‌نشده‌اند؛ اختلاف hash تاریخی فقط در سابقه حفظ می‌شود |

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
- **Current checkpoint (2026-12-19):** S5-FU is complete as a documentary review only. Do not repeat its audit without new source evidence, code changes, or an owner decision. No new Wave ID is assigned until a dependency-cleared Task or an owner-approved OD-03/OD-05 path is available.
- After S5-FU, OD-03 still requires an approved evidence-acceptance contract and authentic vintage, calibration, and benchmark artifacts; Task 029 remains PARTIAL (4/8).
- OD-05 still requires the owner's choice between paths A/B and a decision on Session/transaction ownership and the Stage 9 result destination; Tasks 020/032/036 remain BLOCKED and Task 043 remains OPEN.

- Task 027 همچنان BLOCKED؛ guardهای legacy fail-closed، محاسبهٔ historical P/E از raw EPS/market observations را اثبات نمی‌کنند.
- Task 021 همچنان OPEN؛ AC مستقل باید از Master Packet استخراج شود و صرف reconciliation آن را نمی‌بندد.
- Task 053 و operation 053-10 DONE؛ بدون regression مستند بازگشایی نشوند.
- Task 031 DONE برای audit معماری است، نه E2E.
- نبود OD لازم، دادهٔ EPS/market معتبر، period/availability contract یا evidence واقعی، موج وابسته را متوقف می‌کند.
- ثبت شکاف EXIT-004 فقط می‌تواند معیار مربوط به gap را satisfy کند؛ Taskهای E2E مستقل باز می‌مانند.
- W1 یک موج مستقل Database است و خارج از برنامهٔ اجرایی Stage 7 محسوب می‌شود.
