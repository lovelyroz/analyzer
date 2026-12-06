کار Task 027 را در workspace انجام دادم. محاسبهٔ وزن سهام در حالت Canonical دیگر برای تعیین بازه، `FinancialPeriod` را نمی‌خواند؛ بازه را از دو تاریخ Jalali صریح می‌گیرد. اگر تاریخی جاافتاده، نامعتبر یا بازه وارونه باشد، نتیجه با وضعیت `UNAVAILABLE` و علت مشخص برمی‌گردد و به Legacy fallback نمی‌کند.

در `generate_forecast()`، حالت Canonical اکنون این دو آرگومان را می‌پذیرد: `canonical_target_period_start_jalali` و `canonical_target_period_end_jalali`. `forecast_period_id` همچنان برای شناسهٔ Forecast استفاده می‌شود، اما دیگر مبنای محاسبهٔ سهام نیست. رفتار Legacy تغییر نکرده است: این آرگومان‌ها فقط در شاخهٔ اختیاری Canonical مصرف می‌شوند و شاخهٔ Legacy همان خواننده‌ها و محاسبات قبلی را نگه می‌دارد.

فایل‌های تغییرکرده:

- [canonical_adapter.py](/D:/winprojects/analyzer/src/forecast/canonical_adapter.py)
- [service.py](/D:/winprojects/analyzer/src/forecast/service.py)
- [test_canonical_share_history.py](/D:/winprojects/analyzer/src/tests/test_canonical_share_history.py)
- [test_canonical_stage5_adapter.py](/D:/winprojects/analyzer/src/tests/test_canonical_stage5_adapter.py)
- [test_canonical_writer.py](/D:/winprojects/analyzer/src/tests/test_canonical_writer.py)

تست‌های جدید یا به‌روزشده شامل `test_canonical_weighted_shares_ignore_mismatched_legacy_period`، `test_canonical_weighted_shares_fail_closed_when_target_dates_are_missing`، `test_canonical_weighted_shares_fail_closed_for_invalid_jalali_dates` و `test_canonical_weighted_shares_fail_closed_when_start_follows_end` هستند. تست‌های وزن‌دهی و provenance موجود و تست یکپارچهٔ فراخوانی Service نیز به تاریخ‌های صریح منتقل شدند.

تست‌ها اجرا نشدند، طبق محدودیت `PROMPT.md`. Callerهای Canonical باید تاریخ شروع و پایان Jalali هدف را ارسال کنند؛ در نبود آن‌ها، مقدار سهام قابل استفاده نخواهد بود.