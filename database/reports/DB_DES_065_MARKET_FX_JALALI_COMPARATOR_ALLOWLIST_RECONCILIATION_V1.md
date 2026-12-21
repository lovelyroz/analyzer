# DB-DES-065 — Market/FX Jalali Comparator Allowlist Reconciliation V1

تاریخ: 2026-12-21  
وضعیت: DESIGN RECONCILIATION — F-04 RESOLVED AT CONTRACT LEVEL  
دامنه: تطبیق comparator انتخاب‌شده برای DB-DES-062/064 با allowlist authoritative در DB-DES-039 و DB-DES-041  
مراجع: DB-DES-039 §3.5 و §14.6؛ DB-DES-041 §5 و §7؛ DB-DES-062 §6؛ DB-DES-064 §4 و §8

## 1. نتیجه

Comparator انتخاب‌شده برای query مصنوعی Market/FX Jalali برابر **SET_EQUALS** است و از نظر enum با allowlist هر دو سند مرجع سازگار است:

- DB-DES-039 §3.5 فیلد Manifest comparator را به enum دقیق EXACT, EQUALS, COUNT_EQUALS, SET_EQUALS محدود می‌کند.
- DB-DES-041 §5 همین چهار enum را برای comparator data-invariant queryها مجاز می‌داند و تعریف دقیق semantics را به قرارداد query-specific واگذار می‌کند.
- DB-DES-039 §14.6 الزام می‌کند comparator/tolerance فقط مطابق registry entry همان query مجاز باشد؛ بنابراین ثبت query-specific semantics در قرارداد immutable لازم است.
- DB-DES-064 §4، SET_EQUALS را انتخاب کرده و equality را روی set دقیق tupleهای (table_name, row_key, reason_code, year, month, day) تعریف می‌کند.

هیچ تعارضی میان allowlist دو مرجع وجود ندارد. نام پیشنهادی EXACT_VIOLATION_SET در DB-DES-062 نباید استفاده شود؛ نام مجاز و canonical برابر SET_EQUALS است.

## 2. Semantics قطعی این query

1. مقایسه روی مجموعهٔ دقیق violation tupleها انجام می‌شود؛ ترتیب tupleها در برابری set دخالت ندارد.
2. هیچ normalization، coercion، fuzzy matching یا numeric tolerance مجاز نیست.
3. ترتیب خروجی یک شرط مستقل است: row_key صعودی در هر جدول. بنابراین خروجی با set یکسان ولی ترتیب اشتباه، از نظر comparator برابر است اما regression مربوط به deterministic ordering باید fail شود.
4. expected-result tests باید هم SET_EQUALS را برای membership/exact tuple equality بررسی کنند و هم ordering را با assertion جداگانه کنترل کنند.
5. tolerance برای این query برابر null/unsupported است؛ comparator عددی یا COUNT_EQUALS جایگزین SET_EQUALS نیست.
6. این comparator فقط برای query ID G2.MARKET_FX.JALALI_TUPLE_CURRENT_STATE و قرارداد consolidated آینده معتبر خواهد بود؛ به سایر queryها تعمیم داده نمی‌شود.

## 3. نتیجهٔ F-04

**F-04: RESOLVED AT CONTRACT LEVEL.**  
enum در allowlist تأیید شد و equality semantics به‌صورت query-specific در DB-DES-064 تعریف شده است. قرارداد immutable consolidated باید همین semantics را عیناً ثبت کند. این reconciliation به‌تنهایی Registry admission یا اجرای query را تأیید نمی‌کند.

## 4. محدودیت و گیت

- DB-DES-062 و DB-DES-064 بدون تغییر باقی می‌مانند.
- هنوز consolidated immutable query contract صادر نشده است.
- هیچ query implementation، SQL، Registry entry یا test اجرا/ایجاد نشده است.
- هیچ operational DB، backup، snapshot، WAL/SHM یا owner data باز نشده است.
- F-05 همچنان OPEN تا اجرای واقعی synthetic read-only harness و regression tests.
- G2 OPEN؛ Registry admission NOT APPROVED؛ Phase B NOT READY؛ historical-v9 v28 forward-upgrade HOLD.
