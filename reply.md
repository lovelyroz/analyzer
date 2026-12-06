# report of Task 026 — بستن شکاف یکپارچگی Canonical Forecast و بررسی مرز دوره سهام (G9 + G6)


تست یکپارچهٔ واقعی اضافه شد: مسیر SQL کاننیکال → Adapter → `generate_forecast()` را روی fixture دیتابیس موقت طی می‌کند. فقط مرز نهایی `ForecastEngine.generate_forecast` stub شده تا ورودی‌ها و provenance آن بررسی شوند؛ Queryها، انتخاب نسخه، Adapter، dispatch سرویس و خواندن تاریخچه سهام واقعی‌اند. تست، نسخهٔ قبل از cutoff، اولویت نسخهٔ حسابرسی‌شده/تجدیدنظرشده، حذف نسخهٔ آینده، tie حل‌نشده، ورودی ناقص، شرکت دیگر، `ZERO_FALLBACK`، نبود fact و حفظ مسیر پیش‌فرض Legacy را پوشش می‌دهد. تست اجرا نشده است.

**G6:** در مخزن، فراخوان production دیگری برای `generate_forecast()` پیدا نشد که تضمین کند `forecast_period_id` با دورهٔ Canonical متناظر است؛ شناسه فقط به سرویس داده می‌شود. محاسبهٔ سهم، `FinancialPeriod` همان شناسه را می‌خواند، تاریخ‌های Gregorian آن را با `jdatetime` به Jalali می‌برد و تعداد روزها را به‌صورت inclusive محاسبه می‌کند. تاریخ نامعتبر یا دورهٔ غایب، سهم وزنی را `UNAVAILABLE` می‌کند؛ دورهٔ اشتباهِ معتبر می‌تواند بی‌هشدار پنجرهٔ دیگری بسازد. تست جدید پنجرهٔ استخراج‌شده از ردیف Legacy را ثبت می‌کند، اما تضمین caller را ثابت نمی‌کند. API را تغییر ندادم؛ پیشنهاد حداقلی برای تصمیم بعدی، ورودی صریح بازهٔ هدف Jalali در حالت Canonical است، با حفظ ورودی فعلی برای Legacy. تبدیل باید از ابزار تقویمی مشترک انجام شود؛ ابزار فعلی سرویس مستقیماً از `jdatetime` استفاده می‌کند.

فایل‌های تغییرکرده:

- `src/tests/test_canonical_writer.py` — افزودن تست یکپارچه با دادهٔ مصنوعی و SQLite موقت.
- `src/forecast/canonical_adapter.py` — حفظ شناسهٔ نسخه، هویت منبع، revision و مختصات سلول در provenance.
- `src/forecast/service.py` — انتقال همین مراجع منبع به provenance مشتق‌شده.
- `src/forecast/canonical_queries.py` — به‌روزرسانی توضیح اولویت نسخه و خطای tie.

مالک پروژه این تست‌های متمرکز را اجرا کند:

- `src/tests/test_canonical_writer.py::test_generate_forecast_runs_real_canonical_query_adapter_and_service`
- `src/tests/test_canonical_writer.py::test_canonical_query_fails_closed_on_unresolved_version_tie`
- `src/tests/test_canonical_writer.py::test_pit_quality_order_prefers_audited_initial_over_later_unaudited_restatement`
- `src/tests/test_canonical_writer.py::test_correction_appends_a_report_version_and_pit_uses_publication_time`
- `src/tests/test_canonical_stage5_adapter.py::test_stage5_rejects_zero_fallback_and_preserves_reported_value_origin`
- `src/tests/test_canonical_stage5_adapter.py::test_stage5_keeps_latest_reported_null_period_missing_instead_of_using_older_quarter`
- `src/tests/test_canonical_stage5_adapter.py::test_stage5_rejects_cross_company_fact_rows`
- `src/tests/test_canonical_stage5_adapter.py::test_stage5_rejects_incomplete_or_ambiguous_metric_mapping`
- `src/tests/test_canonical_stage5_adapter.py::test_generate_forecast_canonical_opt_in_never_reads_legacy_financial_facts`
- `src/tests/test_canonical_stage5_adapter.py::test_generate_forecast_canonical_failure_does_not_fall_back_to_legacy`
- `src/tests/test_canonical_share_history.py::test_canonical_weighted_average_uses_half_open_jalali_day_weights_and_provenance`
- `src/tests/test_stage5_forecast.py::test_production_path_keeps_only_cutoff_eligible_runtime_provenance`

G1، نبود تبدیل واحد/ارز/مقیاس تأییدشده به IRR، و G2، نبود تأیید معنایی نگاشت Metricهای BANK به کلیدهای Forecast، همچنان مانع پذیرش production هستند؛ هیچ‌کدام را با دادهٔ fixture حل‌شده فرض نکردم.

هیچ تست، اسکریپت پروژه، فرمان برنامه یا lint اجرا نکردم؛ هیچ دیتابیس عملیاتی باز یا تغییر داده نشد، Migration یا Git operation انجام نشد و فایل محافظت‌شده یا master packetی تغییر نکرد.

