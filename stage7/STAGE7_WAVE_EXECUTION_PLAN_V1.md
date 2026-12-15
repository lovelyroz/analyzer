# Stage 7 — Wave Execution Plan V1

**Authority:** Master Packet تنها مرجع رسمی Task identity/status/Outcome/AC/dependency است. این سند فقط ترتیب اجرای Taskهای موجود را پیشنهاد می‌کند.  
**Baseline:** داشبورد مبنا 53 Task: 36 DONE / 3 PARTIAL / 5 OPEN / 9 BLOCKED؛ پیش از شروع هر Wave باید refresh شود.

## 1. اصول تخصیص
- موج‌ها با dependency و مرز تغییر کد تعیین می‌شوند، نه صرفاً شباهت موضوعی.
- Taskهای DONE فقط carry-forward یا reconciliation-only هستند.
- Taskهای BLOCKED بدون رفع blocker یا تصمیم مالک وارد implementation نمی‌شوند.
- S3 یک زنجیرهٔ وابسته است و اجرای آن مرحله‌ای است؛ شکستن پرامپت فقط وقتی انجام می‌شود که مرز کد/قرارداد مستقل و قابل تحویل وجود داشته باشد.
- تعداد promptها از پیش هدف نیست؛ کیفیت مرزها و جلوگیری از کار موازی متعارض اولویت دارد.

## 2. موج‌ها

| Wave | عنوان | Task/موضوع | Gate شروع | خروجی |
|---|---|---|---|---|
| S0 | Owner decisions & contract freeze | OD-01 تا OD-06 | بدون gate | پاسخ مالک مستند؛ بدون تغییر کد |
| S1 | Parameter materiality/version enforcement — **COMPLETED 2026-12-15** | Task 029، فقط AC مربوط به versioning مؤثر | OD-06 resolved | پیاده‌سازی تأیید شد؛ مالک 148 passed در 3.31s؛ regression دستکاری مستقیم `_data` نیز پوشش داده شد؛ معیار version enforcement بسته؛ عدم ادعای vintage/persistence |
| S2 | Evidence/status reconciliation — **COMPLETED 2026-12-14** | Task 027، 021 و بررسی 053-10 | دسترسی به Master Packet و شواهد جاری | تطبیق انجام شد؛ 027 BLOCKED، 021 OPEN، 053-10 DONE؛ جزئیات در گزارش S2 |
| S3-A | EPS identity & period contract | Task 023 و dependencyهای مربوط | OD-01 + آمادگی Database | قرارداد EPS بدون حدس هویت/period/TTM |
| S3-B | Candidate contract & temporal pairing | Task 024، 022 و پیوند Task 052 | OD-01 و OD-02 + خروجی S3-A + پیش‌نیازهای Database | candidate contract، temporal pairing، availability و fallback |
| S3-C | P/E integration & verification | Taskهای valuation وابسته و OA1.5/Task 030 در حد AC رسمی | S3-B پذیرفته‌شده؛ داده و contract آماده | implementation/test محدود به AC؛ OA1.5 فقط با شواهد بسته می‌شود |
| S4 | Parameter evidence audit & runtime controls | Task 029، ACهای evidence date، vintage، calibration و Benchmark provenance | OD-03 + دسترسی به evidence واقعی | وضعیت هر AC جداگانه: PASS / NOT EVIDENCED / BLOCKED |
| S5 | Production path & architecture gap | Task 020، 032، 036 و EXIT-004 / Task 043 | OD-05 | یا مسیر واقعی با تست معتبر؛ یا شکاف، اثر و تصمیم مالک ثبت‌شده |
| S6 | Engine final review & Stage exit | Task 038، 033، 037، 034 و معیارهای خروج مرتبط | S3 تا S5 reconciled؛ dependencyها تعیین تکلیف | بازنگری نهایی engine و گزارش خروج؛ Stage 7 تا احراز معیارها OPEN می‌ماند |

## 2.1 وضعیت جاری اجرا — 2026-12-15

- S2 reconciliation انجام شده و گزارش آن در `stage7/reports/S2_EVIDENCE_STATUS_RECONCILIATION_V1.md` ثبت است.
- S1 / Task 029 version enforcement در 2026-12-15 اجرا و با نتیجهٔ مالک **148 passed / 0 failed در 3.31s** پس از regression دستکاری مستقیم `_data` تطبیق داده شد؛ معیار version enforcement بسته شد، اما Task 029 با 4/8 معیار همچنان PARTIAL است.
- OD-06 resolved با تصمیم فنی delegated Option B؛ OD-01 تا OD-05 همچنان Pending هستند.
- **S3-A discovery refresh انجام شد؛ Delivery هنوز BLOCKED است.** seed فقط EPS عمومی `PER_SHARE_IRR` دارد؛ canonical EPS mapping/row تأییدشده در دیتابیس محلی نیست، canonical tables خالی‌اند و TTM runtime-only است بدون aggregation contract مشخص Stage 7. OD-01 هنوز آمادهٔ تصمیم نیست. S3-B نیز به OD-01 و OD-02 و evidence واقعی availability بازار وابسته است؛ S4 به OD-03 و evidence واقعی نیاز دارد.
- ترتیب سایر موج‌ها و gateهایشان بدون تغییر باقی می‌ماند.

## 3. تصمیم‌های مالک
| ID | موضوع | موج/اثر |
|---|---|---|
| OD-01 | هویت EPS، period basis، TTM و مرجع تأیید A41 | S3-A / S3-B |
| OD-02 | publication/availability و temporal semantics قیمت بازار | S3-B / S4 |
| OD-03 | معیار پذیرش evidence برای effective date، vintage، calibration و provenance | S4؛ تصمیم به‌تنهایی evidence تولید نمی‌کند |
| OD-04 | تعیین تکلیف Driverها و فرمول‌های sector-specific در D6؛ تصویب یا deferred رسمی | S6 / Task 030 |
| OD-05 | مسیر تولیدی تا Stage 9: ساخت coordinator/caller یا ثبت شکاف با اثر و تصمیم لازم | S5 / EXIT-004 |
| OD-06 | تعریف عملیاتی material برای parameter change و نحوهٔ تشخیص آن — **RESOLVED 2026-12-15 (delegated option B)** | S1 |

**نام‌گذاری:** D1–D8 محفوظ برای قرارداد موجود Task 030 است؛ OD-01 تا OD-06 شناسهٔ تصمیم‌های این برنامه‌اند.

## 4. نگاشت معیارهای باز Task 029
| معیار رسمی Task 029 | موج | تصمیم/پیش‌نیاز |
|---|---|---|
| الزام نسخهٔ immutable برای تغییر مؤثر پارامتر | S1 | OD-06 — resolved; apply delegated materiality rule |
| runtime validation برای evidence تاریخ effective_from و anti-backdating | S4 | OD-03 + contract موجود |
| vintageهای تاریخی اصیل | S4 | OD-03 + منبع تاریخی واقعی |
| شواهد calibration/validation | S4 | OD-03 + artefact واقعی |
| provenance و validation/linkage زمانی Benchmark P/E | S4 (با interface خروجی S3-B) | OD-02 و OD-03؛ OD-01 فقط اگر dependency محاسباتی EPS مستند شود |

این نگاشت، معیارهای رسمی را بازتعریف نمی‌کند. صرف policy، owner approval یا تست fingerprint به‌تنهایی معیار runtime/vintage/calibration را نمی‌بندد.

## 5. Reconciliation-only و carry-forward
- Task 027: guard مربوط به legacy `historical_pe_values` و تست‌های پس از S7-IMPLEMENT-065 candidate evidence است؛ فقط با تطبیق متن AC و خروجی تست مالک پیشنهاد تغییر status شود.
- Task 021: نوع کار و AC دقیق از Master Packet استخراج شود؛ در S2 صرفاً reconciliation انجام می‌شود مگر AC باز مشخصی اجرای جدید بخواهد.
- Task 053 و عملیات 053-10: DONE؛ فقط cross-reference شواهد، بدون بازگشایی.
- Task 031: DONE برای audit معماری؛ این وضعیت جایگزین تست E2E نیست.

## 6. W1 مستقل
W1 خارج از موج‌های پیاده‌سازی Stage 7 است و فقط به‌عنوان ورودی شواهد Database ثبت می‌شود. اجرای کامل فرمان W1 با مالک است. تا وقتی خروجی تازه ارائه نشده، failure قدیمی نه به‌عنوان failure جاری و نه به‌عنوان pass کامل ثبت شود.

## 7. Gateهای توقف
- نبود OD لازم → توقف موج وابسته؛ OD-06 برای S1 در 2026-12-15 با تصمیم فنی delegated گزینه B تعیین تکلیف شد.
- نبود دادهٔ معتبر EPS/market یا period/availability contract → توقف S3.
- نبود evidence واقعی → AC evidence باز می‌ماند؛ fixture مصنوعی به‌عنوان تاریخچه پذیرفته نیست.
- ثبت شکاف EXIT-004 → فقط معیار 043 را می‌تواند satisfy کند؛ Taskهای E2E مستقل باز می‌مانند.
- هر تغییر status فقط پس از reconciliation در Master Packet.
