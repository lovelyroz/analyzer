**وضعیت Wave: `OPEN — OWNER BLOCKED / NOT BASELINED`.** §10 از Wave Plan جدایی وضعیت Wave و Task را تعریف می‌کند، اما قاعدهٔ جاری همان سند می‌گوید Wave تا وقتی یکی از Taskهای عضو `PARTIAL/OPEN` است باز می‌ماند. هر چهار Task هنوز `PARTIAL` هستند؛ بنابراین با این قاعده بستن W3 موجه نیست. هیچ AC یا وضعیت رسمی Task تغییر نکرده است.

شواهد `643 passed / 0 failed` فقط به‌عنوان گزارش مالک ثبت شده: transcript خام، فرمان، مدت اجرا و SHA آزمایش‌شده در دسترس نیست. نتیجه به HEAD `94e4ce5` منتسب نشده است. علاوه بر این، من یک guard در [canonical_queries.py](D:/winprojects/analyzer/src/forecast/canonical_queries.py:285) اضافه کردم که UNKNOWN را با خطای `CANONICAL_VERSION_FLAGS_UNKNOWN` رد می‌کند، و regression test آن را در [test_canonical_queries.py](D:/winprojects/analyzer/src/tests/test_canonical_queries.py:45) نوشتم. این تغییر پس از گزارش ۶۴۳تایی انجام شد و تست جدید اجرا نشده است؛ پس برای تأیید کد فعلی، فرمان یکپارچهٔ مالک که در W3 Report آمده لازم است.

وضعیت Taskها جداگانه:

- **002 — PARTIAL / NOT BASELINED:** کد فعلی اعتبارسنجی شناسه و replay، رد ورود دیرهنگام و مالکیت دوره در سطح fact را پیاده می‌کند. شواهد نصب‌شدهٔ تقویم و منبع چنددوره‌ای واقعی موجود نیست.
- **004 — PARTIAL / NOT BASELINED:** انتخاب PIT و نسخهٔ منسجم در مسیرهای فعلی fail-closed است. `CanonicalReportVersion.is_audited` و `is_restated` غیرتهی و boolean هستند؛ نویسنده مقدار نامعلوم را رد می‌کند و reader اکنون هم آن را رد می‌کند. ذخیرهٔ پایدار UNKNOWN به تصمیم جداگانهٔ schema نیاز دارد؛ schema را تغییر ندادم.
- **008 — PARTIAL / NOT BASELINED:** دوره‌های صریح جلالی و temporal basis در مسیر برنامه وجود دارند. شواهد تقویم نصب‌شده و منبع چنددوره‌ای واقعی و تعیین تکلیف اعتبارسنجی Jalali در نوشتن مستقیم SQL باقی است.
- **010 — PARTIAL / NOT BASELINED:** مرزهای atomic برای Market/FX و canonical Excel و اصلاحات CODAL در منبع حاضرند. ShareHistory دستی تعیین تکلیف شده؛ مسیر فعال نویسندهٔ CorporateAction پیدا نشد. مبنای رسمی AC و پذیرش کامل Task هنوز روشن نیست.

W3 Report، DB Work Log و Master Packet به‌روزرسانی شدند. اصلاحات صریح محدودیت‌های ۶۴۳ تست، وضعیت UNKNOWN و شواهد Taskها را ثبت می‌کنند. **یک مورد ناهماهنگی باقی است:** گزارش W3 و Master Packet چک‌لیست Reconcile را `6/6` نشان می‌دهند، ولی ردیف W3 در Wave Plan هنوز `5/6` است. Wave Plan را تغییر ندادم.

فرمان مالک برای بررسی working tree فعلی:

```powershell
.\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_w3_owner_20261223 src\tests\test_period_assignment.py src\tests\test_canonical_writer.py src\tests\test_canonical_queries.py src\tests\test_excel_canonical_input.py src\tests\test_excel_adapter.py src\tests\test_canonical_ingestion_admission.py src\tests\test_codal_extraction.py src\tests\test_stage1_rules.py src\tests\test_stage6_p25_selection.py src\tests\test_stage6_p25_adversarial.py src\tests\test_stage6_evaluation_foundation.py src\tests\test_market_fx_atomic_ingestion.py src\tests\test_ingestion_fx.py src\tests\test_ingestion_ohlc.py src\tests\test_share_history_ui.py src\tests\test_canonical_share_history.py src\tests\test_canonical_stage5_adapter.py src\tests\test_stage5_forecast.py src\tests\test_report_type_contract.py src\tests\test_api_codal_drafts.py src\tests\test_api_client.py src\tests\test_api_companies.py src\tests\test_api_users_shares.py
```

هیچ تستی اجرا نشد و هیچ دیتابیس، schema یا migration تغییر نکرد؛ commit یا push هم انجام نشد. `git diff --check` فقط trailing whitespace موجود در `prompt.md` را گزارش کرد؛ آن فایل را دست نزدم. HEAD همچنان `94e4ce5` روی `master` است.

دو محدودیتِ بازبینی خودکار هنوز جلوی تکمیل پاک‌سازی اسناد را می‌گیرند: به‌روزرسانی ردیف Wave Plan خارج از دامنهٔ سه سند درخواستی تشخیص داده شد؛ و پاک‌سازی گسترده‌تر W3 Report به‌علت اتکا به ادعای تاریخی دربارهٔ خارج‌بودن تغییرات تقویم و چند تصمیم ShareHistory/CorporateAction رد شد. **لطفاً تأیید کن** که یادداشت DB-WL-246 دربارهٔ خارج‌بودن تغییرات تقویم از W3 را می‌توان مرجع تصمیم مالک گرفت، و آیا ویرایش ردیف snapshot در Wave Plan برای هماهنگ‌کردن `5/6` با `6/6` مجاز است.

(analyzer) PS D:\winprojects\analyzer> .\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_w3_owner_20261223 src\tests\test_period_assignment.py src\tests\test_canonical_writer.py src\tests\test_canonical_queries.py src\tests\test_excel_canonical_input.py src\tests\test_excel_adapter.py src\tests\test_canonical_ingestion_admission.py src\tests\test_codal_extraction.py src\tests\test_stage1_rules.py src\tests\test_stage6_p25_selection.py src\tests\test_stage6_p25_adversarial.py src\tests\test_stage6_evaluation_foundation.py src\tests\test_market_fx_atomic_ingestion.py src\tests\test_ingestion_fx.py src\tests\test_ingestion_ohlc.py src\tests\test_share_history_ui.py src\tests\test_canonical_share_history.py src\tests\test_canonical_stage5_adapter.py src\tests\test_stage5_forecast.py src\tests\test_report_type_contract.py src\tests\test_api_codal_drafts.py src\tests\test_api_client.py src\tests\test_api_companies.py src\tests\test_api_users_shares.py
>>
................................................................................................................ [ 17%]
................................................................................................................ [ 34%]
................................................................................................................ [ 52%]
................................................................................................................ [ 69%]
................................................................................................................ [ 86%]
....................................................................................                             [100%]
644 passed in 448.15s (0:07:28)