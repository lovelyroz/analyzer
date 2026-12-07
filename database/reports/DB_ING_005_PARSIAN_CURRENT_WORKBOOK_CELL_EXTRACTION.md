# DB-ING-005 ? Parsian Current Workbook Cell Extraction

Status: **EXTRACTION COMPLETE ? CANDIDATE ONLY / NOT APPROVED**

- Workbook SHA-256: `55266751a5ae60666ebce05f1ed4ee1c4df94a4f78fa0c764aa4a0dc4325db85`; size: 34,450 bytes.
- Worksheet: `Recovered_Sheet1` (ordinal 1), used range `A1:L411`, merged ranges: 101.
- Independently extracted: 17 tables, 15 partitions, 459 owned cells, 60 contiguous spans.
- All 89 gray-positive owned cells with empty values are listed in JSON; all owned cells match the audit gray category.
- The 60 ranges match the companion DB-ING-004 structural mapping table. The implementation gap report does not contain that table.
- Header paths preserve ordered literal evidence; semantic interpretation and partition inheritance remain unresolved where the workbook does not prove them.
- No final TemplateVersion or approval was produced. Tasks 016 and 033 remain PARTIAL.

The XLSX was opened using openpyxl and was never saved or modified. Full cell-level evidence, including formula, value, type, fill, merged-cell relationships, 459 ownership records and span comparison is in the companion JSON.

| ID | Title cell ? actual text | Header candidate | Per-column ordered text evidence |
|---|---|---|---|
| T01 | A8 ? صورت سود و زیان | A10:D11 | A: شرح > شرح; B: دوره منتهي به ۱۴۰۳/۰۶/۳۱ > حسابرسی نشده; C: تجدید ارائه شده ۱۴۰۲/۰۶/۳۱ > حسابرسی شده; D: تجدید ارائه شده ۱۴۰۲/۱۲/۲۹ > حسابرسی شده |
| T02 | A58 ? صورت سود و زیان جامع | A60:D61 | A: شرح > شرح; B: دوره منتهي به ۱۴۰۳/۰۶/۳۱ > حسابرسی نشده; C: تجدید ارائه شده ۱۴۰۲/۰۶/۳۱ > حسابرسی شده; D: تجدید ارائه شده ۱۴۰۲/۱۲/۲۹ > حسابرسی شده |
| T03 | A77 ? صورت وضعیت مالی | A79:C80 | A: شرح > شرح; B: دوره منتهي به ۱۴۰۳/۰۶/۳۱ > حسابرسی نشده; C: تجدید ارائه شده ۱۴۰۲/۱۲/۲۹ > حسابرسی شده |
| T04 | A128 ? صورت تغییرات در حقوق مالکانه | A130:L130 | A: شرح; B: سرمایه; C: افزایش سرمایه در جریان; D: صرف سهام; E: صرف سهام خزانه; F: اندوخته قانونی; G: سایر اندوخته‌ها; H: مازاد تجدید ارزیابی دارایی‌ها; I: تفاوت تسعیر ارز عملیات خارجی; J: سود انباشته; K: سهام خزانه; L: جمع کل |
| T05 | A174 ? صورت جریان های نقدی | A176:D177 | A: شرح > شرح; B: دوره منتهي به ۱۴۰۳/۰۶/۳۱ > حسابرسی نشده; C: تجدید ارائه شده۱۴۰۲/۰۶/۳۱ > حسابرسی شده; D: تجدید ارائه شده۱۴۰۲/۱۲/۲۹ > حسابرسی شده |
| T06 | A236 ? مانده تسهیلات اعطایی و ذخیره مطالبات مشکوک الوصول: | A238:I239 | A: شرح > شرح; B: در تاریخ ۱۴۰۲/۱۲/۲۹ > جاری; C: در تاریخ ۱۴۰۳/۰۶/۳۱ > جاری; D: در تاریخ ۱۴۰۲/۱۲/۲۹ > سررسید گذشته; E: در تاریخ ۱۴۰۳/۰۶/۳۱ > سررسید گذشته; F: در تاریخ ۱۴۰۲/۱۲/۲۹ > معوق; G: در تاریخ ۱۴۰۳/۰۶/۳۱ > معوق; H: در تاریخ ۱۴۰۲/۱۲/۲۹ > مشکوک الوصول; I: در تاریخ ۱۴۰۳/۰۶/۳۱ > مشکوک الوصول |
| T07 | A264 ? مانده سپرده های دریافتی از مشتریان : | A266:C267 | A: شرح > شرح; B: مانده سپرده ها > در تاریخ ۱۴۰۲/۱۲/۲۹; C: مانده سپرده ها > در تاریخ ۱۴۰۳/۰۶/۳۱ |
| T08 | A277 ? اقلام زیر خط: | A279:B279 | A: شرح; B: ۱۴۰۳/۰۶/۳۱ |
| T09 | A300 ? اطلاعات حق الوکاله و کفایت سرمایه | A302:C302 | A: شرح; B: سال مالی منتهی به۱۴۰۲/۱۲/۲۹; C: دوره ۶ ماهه منتهی به ۱۴۰۳/۰۶/۳۱ |
| T10 | A311 ? درآمد حاصل از تسهيلات اعطايي و سپرده گذاري | A313:D313 | A: شرح; B: سال مالی منتهی به ۱۴۰۲/۱۲/۲۹; C: متوسط نرخ سود سال مالی منتهی به ۱۴۰۲/۱۲/۲۹ (درصد); D: دوره ۶ ماهه منتهی به ۱۴۰۳/۰۶/۳۱ |
| T11 | A334 ? خالص سود (زیان) سرمایه گذاری‌ ها | A336:C336 | A: شرح; B: سال مالی منتهی به۱۴۰۲/۱۲/۲۹; C: دوره ۶ ماهه منتهی به ۱۴۰۳/۰۶/۳۱ |
| T12 | A351 ? وضعیت شرکتهای سرمایه پذیر: | A353:I354 | A: نام شرکت > نام شرکت; B: نام شرکت > نام شرکت; C: سال مالي منتهي به ۱۴۰۲/۱۲/۲۹ > درصد مالکيت; D: سال مالي منتهي به ۱۴۰۲/۱۲/۲۹ > بهاي تمام شده; E: سال مالي منتهي به ۱۴۰۲/۱۲/۲۹ > سال مالي شرکت سرمايه پذير; F: سال مالي منتهي به ۱۴۰۲/۱۲/۲۹ > درآمد سرمايه گذاري; G: دوره ۶ ماهه منتهي به ۱۴۰۳/۰۶/۳۱ > درصد مالکيت; H: دوره ۶ ماهه منتهي به ۱۴۰۳/۰۶/۳۱ > بهاي تمام شده; I: دوره ۶ ماهه منتهي به ۱۴۰۳/۰۶/۳۱ > درآمد سرمايه گذاري |
| T13 | A359 ? ساير درآمدها و هزینه های عملياتي: | A361:C361 | A: شرح; B: ۱۴۰۲/۱۲/۲۹; C: ۱۴۰۳/۰۶/۳۱ |
| T14 | A374 ? خالص ساير درآمدها و هزینه ها: | A376:C376 | A: خالص ساير درآمدها و هزينه ها; B: ۱۴۰۲/۱۲/۲۹; C: ۱۴۰۳/۰۶/۳۱ |
| T15 | A384 ? هزینه های اداری و عمومی: | A386:C386 | A: هزينه هاي اداري و عمومي; B: ۱۴۰۲/۱۲/۲۹; C: ۱۴۰۳/۰۶/۳۱ |
| T16 | A393 ? هزینه مالی: | A395:C395 | A: هزينه‌هاي مالي; B: ۱۴۰۲/۱۲/۲۹; C: ۱۴۰۳/۰۶/۳۱ |
| T17 | A403 ? برنامه شرکت در خصوص تقسیم سود | A404:E404 | A: مبلغ سود (زيان) انباشته پايان سال مالي گذشته; B: سود سهام پيشنهادي هيئت مديره در سال مالي گذشته; C: مبلغ سود (زيان) خالص سال مالي گذشته; D: سود سهام مصوب مجمع سال مالي گذشته; E: پيشنهاد هيئت مديره درخصوص درصد تقسيم سود سال مالي جاري |

## ??????????

| ID | Parent | Marker cell ? actual text | Bounds | Header |
|---|---|---|---|---|
| T01-P01 | T01 | A12 ? عملیات در حال تداوم:  | A12:D31 | UNRESOLVED inheritance |
| T01-P02 | T01 | A32 ? عملیات متوقف شده:  | A32:D34 | UNRESOLVED inheritance |
| T01-P03 | T01 | A35 ? سود (زیان)پایه هر سهم (ريال)  | A35:D42 | UNRESOLVED inheritance |
| T02-P01 | T02 | A63 ? سایر اقلام سود و زیان جامع:  | A63:D68 | UNRESOLVED inheritance |
| T03-P01 | T03 | A81 ? دارایی ها  | A81:C94 | UNRESOLVED inheritance |
| T03-P02 | T03 | A96 ? حقوق مالکانه  | A96:C107 | UNRESOLVED inheritance |
| T03-P03 | T03 | A108 ? بدهی‌ها  | A108:C119 | UNRESOLVED inheritance |
| T04-P01 | T04 | A152 ? تغییرات حقوق مالکانه در سال ۱۴۰۳/۰۶/۳۱  | A152:L165 | UNRESOLVED inheritance |
| T05-P01 | T05 | A178 ? جریان­های نقدی حاصل از فعاليت‌هاي عملياتي:  | A178:D181 | UNRESOLVED inheritance |
| T05-P02 | T05 | A182 ? فعاليت‌هاي سرمایه‌گذاری  | A182:D190 | UNRESOLVED inheritance |
| T05-P03 | T05 | A191 ? فعاليت‌هاي تأمين مالي  | A191:D213 | UNRESOLVED inheritance |
| T07-P01 | T07 | A268 ? سپرده های ریالی:  | A268:C275 | UNRESOLVED inheritance |
| T10-P01 | T10 | A314 ? درآمد تسهیلات اعطایی:  | A314:D332 | UNRESOLVED inheritance |
| T13-P01 | T13 | A362 ? ساير درآمدهاي عملياتي:  | A362:C365 | UNRESOLVED inheritance |
| T13-P02 | T13 | A366 ? ساير هزينه هاي عملياتي:  | A366:C367 | UNRESOLVED inheritance |

## ????? ??????

- ???? ???? ?????? ?? ?????????? header: 0? ???? ??????? ?????????: 19? ??? header ??????: 15.
- ?????? ? ???? ?????? ?? JSON ??? ???????.

JSON: `database/reports/parsian_current_workbook_cell_extraction.json`.
