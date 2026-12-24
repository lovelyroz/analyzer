# Agent Report
# N2 — تحویل فنی و گیت‌های مالک (2026-12-24)

## 1. Delivery disposition

- **N2 delivery:** `N2 DELIVERY CLOSED — OWNER GATES REMAIN`؛ تمام شکاف‌های قابل‌اقدام در این بازبینی رفع یا با دلیل به گیت دقیق مالک تبدیل شدند.
- **Formal acceptance:** `NOT BASELINED / OPEN`. مخرج رسمی کامل AC برای این موج احراز نشده و هیچ Task یا Candidate به DONE/Approved ارتقا نیافته است.
- **Source revision بررسی‌شده:** `9636bf5a147d2413ead61f7f132618a389cc0280` (HEAD هنگام شروع بررسی؛ تغییرات prompt/reply محلی خارج از این revision بودند).
- تغییرات بدون commit باقی مانده‌اند.

## 2. Task-by-task matrix

| Task | Outcome | Source reviewed | Changes made | Tests added/updated | Remaining owner gates | Delivery status |
|---|---|---|---|---|---|---|
| 007 | DB-DES-002، هویت Metric/Dimension و Mapping | مدل‌های `normalized.py` و `canonical.py`، Excel catalog mapping، approval/admission/writer و مصرف‌کنندهٔ Stage 5 | اصلاح مستقل ندارد؛ قرارداد فعلی fail-closed است و هیچ هویت معنایی حدس زده نشد | هیچ‌کدام؛ تست‌های موجود در بستهٔ مالک | N2-007-01 | آمادهٔ تحویل با گیت مالک |
| 009 | DB-DES-004، قرارداد Market/FX/Share | مدل‌ها، adapter/validator/query/correction، API/UI و Migration source | اصلاح قرارداد کدی لازم نبود | هیچ‌کدام | N2-FEED-01، N2-FEED-02 | آمادهٔ تحویل با گیت مالک |
| 021 | DB-STD-001، انواع ورودی | مسیر API/UI، profile resolution، adapterها، سرویس‌ها و مدل‌ها | هیچ ورودی بدون profile جدیدی فعال نشد | هیچ‌کدام | N2-FEED-01، N2-FEED-02 | آمادهٔ تحویل با گیت مالک |
| 022 | DB-STD-002، گزارش فعالیت ماهانه BANK | قرارداد ماهانه و مسیرهای پذیرش معنایی/تست‌های موجود | هیچ Metric/Dimension کاندیدی Approved نشد | هیچ‌کدام | N2-022-01 و N2-007-01 | آمادهٔ تحویل با گیت مالک |
| 023 | DB-STD-003، گزارش مالی دوره‌ای BANK | دیکشنری ساختاری §9.379، Template/Matcher و مسیرهای canonical | تفکیک 17 Header ساختاری از Metric حفظ شد | هیچ‌کدام | N2-023-01، N2-023-02، N2-023-03، N2-007-01 | آمادهٔ تحویل با گیت مالک |
| 025 | DB-STD-005، Feedهای غیرصورت‌مالی | Feed Profile lifecycle/fingerprint، ingestion، audit و callerهای API/UI | هیچ feed واقعی فعال نشد | هیچ‌کدام | N2-FEED-01، N2-FEED-02 | آمادهٔ تحویل با گیت مالک |
| 035 | DB-ING-008، atomic Market/FX ingestion | shared atomic helpers، Market/FX services، مدل‌ها، Migration source و تست‌های focused | هیچ نقص agent-actionable تازه‌ای پیدا نشد؛ schema/migration تغییر نکرد | هیچ‌کدام | N2-035-01 | آمادهٔ تحویل با گیت مالک |
| 037 | DB-IMPL-003، canonical ShareHistory و Stage 5 | مدل/service/PIT/weighted query، Stage 5، shares API، client و application shell | توضیح نادرست دربارهٔ نبودن application shell در docstring اصلاح شد | هیچ‌کدام | تست مالک این اجرای N2 هنوز اجرا نشده؛ پذیرش Task 019 همچنان در N3 است | آمادهٔ تحویل؛ پذیرش N3 مستقل است |

## 3. Actual code changes

- `src/ui/share_history.py`: docstring اکنون می‌گوید application shell واقعی صفحه را در منوی مدیریت ثبت می‌کند. پیش از تغییر، توضیح stale ادعا می‌کرد shell یا navigation host وجود ندارد؛ `src/ui/application.py` اکنون `register_share_history_menu_action` را برای مدیر ثبت می‌کند. رفتار runtime تغییر نکرده و callerهای موجود دست‌نخورده‌اند.
- `database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md`: §9.380 افزوده شد تا source crosswalk، وضعیت Candidate/Approved، owner gates و N2 disposition جاری را ثبت کند. وضعیت رسمی Taskها و AC تغییر نکرد.
- `database/WAVE_EXECUTION_PLAN_V1.md`: وضعیت N2 به‌صورت Delivery بسته با گیت‌های مالک ثبت شد؛ Formal acceptance جدا و NOT BASELINED / OPEN باقی است.
- `database/DB_WORK_LOG.md`: DB-WL-283 اقدامات واقعی این اجرا را ثبت می‌کند.
- `reply.md`: همین handoff.

قبل/بعد: UI ShareHistory قبلاً عملاً از shell منوی مدیر قابل‌دسترسی بود اما docstring خلاف آن را می‌گفت؛ اکنون توضیح با caller واقعی برابر است. هیچ مسیر ingestion، داده، schema یا migration تغییر نکرد.

## 4. Contract reconciliation

- **Metric/Dimension:** Raw Header، Standard Header، Label/Category، Metric، Dimension و Mapping/Approval هویت‌های جدا دارند. مسیر canonical از انتخاب صریح و approvalهای scoped استفاده می‌کند و ambiguous/missing mapping را می‌بندد. هیچ Metric ID یا Mapping تولیدی ساخته نشد.
- **BANK Monthly:** 18 Metric و 7 Dimension دفتر Candidate باقی می‌مانند. Taxonomy ماهانه به periodic تعمیم داده نشد. موارد A28/A29، طبقه‌بندی هزینه مالی، علامت سود/زیان، FX/NOP، Net Change/Gross Turnover، implicit adjustment و coverage منتظر مدرک/تصمیم مالک‌اند.
- **BANK Periodic:** 17 عنوان §9.379 فقط Standard Header ساختاری‌اند. Parsian نسخه‌های 1–3 یک lineage workbook محسوب می‌شوند؛ به‌تنهایی نمونه‌های مستقل 3/9/12ماهه نیستند. هیچ Canonical Metric ID از روی Header یا Geometry ساخته نشد.
- **MarketDaily:** profile جاری allowlist و company/ticker binding را سمت سرور resolve می‌کند؛ `Value` مستقل از `Close × Volume` می‌ماند. Publication/availability و business revision/correction واقعی هنوز کامل نیستند.
- **FXRate:** V1 profile فقط `EXCHANGE_CENTER` با Rial و ضریب 1، و `FREE_MARKET` با Toman و تبدیل دقیق ×10 به Rial را می‌پذیرد. generic DTO persistence انواع legacy را برای سازگاری نگه می‌دارد؛ مسیر V1 بدون profile معتبر وارد نمی‌شود.
- **Feed Profiles:** نسخه و fingerprint پیکربندی، source identity و اتصال IngestionRun به نسخهٔ profile در مسیر جاری وجود دارد. Hash فایل به‌جای business revision استفاده نشده است.
- **ShareHistory:** مقدار کل سهام دستی، شرکت‌محور، تاریخ مؤثر جلالی و append-only است؛ correction به مشاهدهٔ قبلی پیوند می‌خورد. CorporateAction legacy به معنی feed فعال V1 نیست.
- **Atomic ingestion:** source مسیر پایدار STARTED/FAILED، رد کل batch در خطای سخت، rollback داده، جلوگیری از overwrite در conflict، و قیود unique جلالی را نشان می‌دهد. نصب migration روی هدف واقعی از source قابل‌استنتاج نیست.
- **Stage 5:** Canonical mode ورودی‌های مالی و سهام canonical می‌خواند و Legacy fallback ندارد؛ weighted share مقدار runtime با پوشش کل بازه و provenance است. Legacy mode مسیر قدیمی را حفظ می‌کند. پذیرش نهایی Task 019 خارج از N2 است.

## 5. Test evidence

هیچ تستی در این اجرا اجرا نشد و هیچ تستی اضافه یا ویرایش نشد؛ بنابراین نتیجهٔ این بسته `UNKNOWN / NOT RUN` است. خروجی قدیمی 636 تست N1 به این تغییرات N2 نسبت داده نمی‌شود.

Test map و دلیل شمول:

| Task / Contract | Source path | Existing test modules | Missing regression | Owner command |
|---|---|---|---|---|
| 007، 022، 023: هویت و پذیرش معنایی/ساختاری | `src/ingestion/excel/*`, `src/ingestion/canonical_*`, `src/ingestion/canonical_writer.py`, `src/models/canonical.py` | `test_approval_catalog.py`, `test_approval_gate.py`, `test_canonical_ingestion_admission.py`, `test_canonical_writer.py`, `test_excel_catalog_mapping.py`, `test_excel_canonical_input.py`, `test_excel_canonical_ingestion_integration.py`, `test_excel_template_matching.py`, `test_excel_template_catalog.py`, `test_template_catalog_repository.py`, `test_canonical_stage5_adapter.py` | هیچ regression اجرایی جدیدی از source بازبینی‌شده ثابت نشد؛ مدرک واقعی و تصمیم معنایی همچنان owner gate است | فرمان پایین |
| 009، 021، 025، 035: Market/FX/Profile/atomic | `src/ingestion/market/*`, `src/ingestion/fx/*`, `src/ingestion/common/*`, `src/api/routes/ingestion.py`, `src/models/market.py`, `src/models/fx.py`, `src/models/feed_profile.py`, `src/migrations/runner.py` | `test_feed_profile_contract.py`, `test_feed_profile_repository.py`, `test_feed_profile_migration.py`, `test_feed_profile_market_ingestion.py`, `test_feed_profile_fx_ingestion.py`, `test_market_fx_adapters.py`, `test_market_fx_preflight.py`, `test_market_fx_atomic_ingestion.py`, `test_market_daily_correction.py`, `test_market_history_query.py`, `test_market_fx_jalali_query.py`, `test_ingestion_ohlc.py`, `test_ingestion_fx.py` | هیچ شکاف agent-actionable جدیدی ثابت نشد؛ برای 035 شواهد installed-target لازم است | فرمان پایین |
| 009، 025، 037: ShareHistory و Stage 5 | `src/ingestion/share_history.py`, `src/forecast/canonical_queries.py`, `src/forecast/canonical_adapter.py`, `src/forecast/service.py`, `src/api/routes/shares.py`, `src/ui/share_history.py`, `src/ui/application.py` | `test_canonical_share_history.py`, `test_canonical_stage5_adapter.py`, `test_stage5_forecast.py`, `test_api_users_shares.py`, `test_share_history_ui.py`, `test_application_shell.py` | هیچ regression جدیدی ثابت نشد؛ اجرای مالک برای این pass هنوز انجام نشده | فرمان پایین |

فرمان واحد Serial برای مالک (PowerShell؛ اجرا نشده):

```powershell
.\.venv\Scripts\python.exe -m pytest -q `
  src\tests\test_approval_catalog.py `
  src\tests\test_approval_gate.py `
  src\tests\test_canonical_ingestion_admission.py `
  src\tests\test_canonical_writer.py `
  src\tests\test_excel_catalog_mapping.py `
  src\tests\test_excel_canonical_input.py `
.\.venv\Scripts\python.exe -m pytest -q `
  src\tests\test_excel_canonical_ingestion_integration.py `
  src\tests\test_excel_template_matching.py `
  src\tests\test_excel_template_catalog.py `
  src\tests\test_template_catalog_repository.py `
  src\tests\test_canonical_stage5_adapter.py `
  src\tests\test_feed_profile_contract.py `
.\.venv\Scripts\python.exe -m pytest -q `
  src\tests\test_feed_profile_repository.py `
  src\tests\test_feed_profile_migration.py `
  src\tests\test_feed_profile_market_ingestion.py `
  src\tests\test_feed_profile_fx_ingestion.py `
  src\tests\test_market_fx_adapters.py `
  src\tests\test_market_fx_preflight.py `
  src\tests\test_market_fx_atomic_ingestion.py `
.\.venv\Scripts\python.exe -m pytest -q `
  src\tests\test_market_daily_correction.py `
  src\tests\test_market_history_query.py `
  src\tests\test_market_fx_jalali_query.py `
  src\tests\test_ingestion_ohlc.py `
  src\tests\test_ingestion_fx.py `
.\.venv\Scripts\python.exe -m pytest -q `
  src\tests\test_canonical_share_history.py `
  src\tests\test_stage5_forecast.py `
  src\tests\test_api_users_shares.py `
  src\tests\test_share_history_ui.py `
  src\tests\test_application_shell.py
```

این مجموعه قراردادهای approval/admission و مسیرهای Excel مرتبط با 007/022/023، پروفایل و ورودی Market/FX و atomicity مربوط به 009/021/025/035، و ثبت دستی/PIT/weighted Stage 5/UI/API مربوط به 009/025/037 را می‌پوشاند. تست‌ها اثبات‌کنندهٔ تصمیم‌های واقعی بانک، نمونهٔ FREE_MARKET یا نصب schema روی هدف مالک نیستند.

## 6. Owner gates

| Gate ID | Task | Exact missing evidence/decision | Why owner-only | What action is required | What remains blocked |
|---|---|---|---|---|---|
| N2-007-01 | 007 | هویت‌های پایدار Metric/Dimension و قواعد row/column/context به‌همراه معنا، temporal basis، unit/currency/scale/sign و approval scope برای candidateها | معنای حسابداری و approval تولیدی از عنوان/شباهت یا geometry قابل حدس نیست | دفتر معنایی را با artifactهای منبع بازبینی و هویت‌ها و mappingهای دقیق را تأیید کنید | semantic mapping تولیدی و پذیرش معنایی Taskهای 016/033 |
| N2-022-01 | 022 | تصمیم/مدرک برای A28/A29، هزینه مالی عملیاتی/غیرعملیاتی، Sign/dual nature، FX در برابر NOP/rate date، net change/gross turnover، implicit adjustments و پوشش نمونه | تفسیر اقتصادی و قواعد گزارش به تصمیم و شواهد صاحب داده نیاز دارد | ردیف/Workbookهای لازم و تصمیم صریح هر مورد را فراهم و candidate register را reconcile کنید | استاندارد ماهانهٔ Approved و mapping وابسته |
| N2-023-01 | 023 | Workbook مستقل دوره‌های 3، 9 و 12 ماهه | چند revision از Parsian یک نمونهٔ مستقل دوره‌ای نیست | artifactهای مستقل و issuer/period/revision دقیق را بدهید | پذیرش خانوادهٔ دوره‌ها و drift validation |
| N2-023-02 | 023 | geometry/hash اصلاح‌شدهٔ Parsian، restatement bridge، supplementary/multi-level evidence و artifact لازم برای بازتولید defect صورت سود جامع | توصیف یا Candidate تاریخی، ساختار source جاری و defect را اثبات نمی‌کند | artifact/revision اصلی و مدرک اصلاح/بازبینی را فراهم کنید | geometry/ساختار حل‌شده و disposition defect |
| N2-023-03 | 023 | هویت authenticated منبع Postbank | مدرک رسمی issuer/source در evidence جاری موجود نیست | cover یا منبع رسمی معادل را فراهم کنید | شمول Postbank در استاندارد periodic |
| N2-FEED-01 | 009/021/025 | publication/availability و business revision/correction MarketDaily به‌علاوهٔ هویت artifact/source واقعی Saman | CSV hash و مقدار feed به‌تنهایی زمان انتشار یا revision تجاری را تعیین نمی‌کنند | artifact/provenance و قرارداد availability/correction را ارائه و انتخاب کنید | Market PIT/revision/correction acceptance |
| N2-FEED-02 | 009/021/025 | source/calendar/provenance authenticated برای Exchange Center و نمونهٔ واقعی FREE_MARKET با sell-side unit/scale/date | تست synthetic، منبع واقعی را اثبات نمی‌کند | artifact رسمی، تاریخ/انتشار و نمونهٔ FREE_MARKET را فراهم و mapping provenance را تأیید کنید | پذیرش منبع واقعی و فعال‌سازی FX feed |
| N2-035-01 | 035 | read-only inventory از lineage/قیود نصب‌شده روی هر target مقصود | migration source فقط تعریف lineage را ثابت می‌کند، نه وضعیت نصب هر target | مالک inspector فقط‌خواندنی موجود را برای هر target اجرا و خروجی sanitised ارائه کند؛ اجرای migration لازم نیست | ادعای نصب constraint و پذیرش target-specific |

## 7. N3 handoff

N3 می‌تواند از قرارداد server-side Feed Profile version، allowlist Market/FX V1، audit binding به profile نسخه‌دار، قرارداد دستی canonical ShareHistory، خواندن PIT و weighted-share runtime با provenance استفاده کند. برای Stage 5، canonical path و تست‌های موجود نشان می‌دهند در canonical mode fallback legacy انجام نمی‌شود؛ پذیرش Task 019 همچنان باید جداگانه انجام شود. N3 مجاز نیست 17 Header را Metric یا candidate mappingها را Approved فرض کند. پذیرش معنایی N3 تا رفع N2-007-01 و evidence دوره‌ای مربوط به 023 مسدود می‌ماند.

## 8. Safety and scope confirmation

- هیچ operational، backup، recovery database، WAL یا SHM باز نشد.
- هیچ migration اجرا نشد و schema/migration source تغییر نکرد.
- هیچ دادهٔ واقعی، Feed، Metric/Dimension mapping یا Approval تولیدی تغییر نکرد.
- هیچ commit ساخته نشد.
- تغییر کد تنها اصلاح docstring داخل Task 037 بود؛ اسناد فقط در سه فایل مجاز `database/` و در `reply.md` به‌روزرسانی شدند. فایل محلی `prompt.md` حفظ شد.
- تغییرات محلی پیشین حفظ شدند؛ فایل `reply.md` که پیش از اجرا خالی بود با handoff مورد درخواست پر شد.

============================================
# User Report

(analyzer) PS D:\winprojects\analyzer> .\.venv\Scripts\python.exe -m pytest -q `
>>   src\tests\test_approval_catalog.py `
>>   src\tests\test_approval_gate.py `
>>   src\tests\test_canonical_ingestion_admission.py `
>>   src\tests\test_canonical_writer.py `
>>   src\tests\test_excel_catalog_mapping.py `
>>   src\tests\test_excel_canonical_input.py
................................................................................................................ [ 77%]
.................................                                                                                [100%]
145 passed in 19.47s
(analyzer) PS D:\winprojects\analyzer> .\.venv\Scripts\python.exe -m pytest -q `
>>   src\tests\test_excel_canonical_ingestion_integration.py `
>>   src\tests\test_excel_template_matching.py `
>>   src\tests\test_excel_template_catalog.py `
>>   src\tests\test_template_catalog_repository.py `
>>   src\tests\test_canonical_stage5_adapter.py `
>>   src\tests\test_feed_profile_contract.py
.....................................................................................                            [100%]
85 passed in 7.82s
(analyzer) PS D:\winprojects\analyzer> .\.venv\Scripts\python.exe -m pytest -q `
>>   src\tests\test_feed_profile_repository.py `
>>   src\tests\test_feed_profile_migration.py `
>>   src\tests\test_feed_profile_market_ingestion.py `
>>   src\tests\test_feed_profile_fx_ingestion.py `
>>   src\tests\test_market_fx_adapters.py `
>>   src\tests\test_market_fx_preflight.py `
>>   src\tests\test_market_fx_atomic_ingestion.py
...................................................................                                              [100%]
67 passed in 28.12s
(analyzer) PS D:\winprojects\analyzer> .\.venv\Scripts\python.exe -m pytest -q `
>>   src\tests\test_market_daily_correction.py `
>>   src\tests\test_market_history_query.py `
>>   src\tests\test_market_fx_jalali_query.py `
>>   src\tests\test_ingestion_ohlc.py `
>>   src\tests\test_ingestion_fx.py
........................................................................                                         [100%]
72 passed in 3.64s
(analyzer) PS D:\winprojects\analyzer> .\.venv\Scripts\python.exe -m pytest -q `
>>   src\tests\test_canonical_share_history.py `
>>   src\tests\test_stage5_forecast.py `
>>   src\tests\test_api_users_shares.py `
>>   src\tests\test_share_history_ui.py `
>>   src\tests\test_application_shell.py
................................................................................................................ [ 31%]
................................................................................................................ [ 63%]
................................................................................................................ [ 95%]
................                                                                                                 [100%]
352 passed in 14.30s