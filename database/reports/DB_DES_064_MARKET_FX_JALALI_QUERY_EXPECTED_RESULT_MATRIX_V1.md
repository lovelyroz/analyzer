# DB-DES-064 — Market/FX Jalali Query Expected-Result Matrix V1

تاریخ: 2026-12-21  
وضعیت: DESIGN SUPPLEMENT — SYNTHETIC EXPECTATIONS; NOT IMPLEMENTATION OR REGISTRY APPROVAL  
مراجع: DB-DES-060، DB-DES-061، DB-DES-062، DB-DES-063، DB-DES-041 §5

## 1. هدف و رابطه با اسناد قبلی

این سند F-01 تا F-04 بازبینی DB-DES-063 را در سطح قرارداد طراحی پاسخ می‌دهد. این سند مکمل DB-DES-062 است و آن را به‌صورت خاموش بازنویسی نمی‌کند. هر پیاده‌سازی آینده باید این supplement و نسخهٔ اصلی قرارداد را با هم رعایت کند؛ پیش از implementation، نسخهٔ یکپارچه و immutable قرارداد باید صادر شود.

هیچ SQL اجرا نشده، هیچ تستی اجرا نشده و هیچ database/backup/WAL/SHM باز نشده است. این سند فقط expected resultهای مصنوعی را تثبیت می‌کند.

## 2. اصلاح قطعی Result semantics (رفع F-01)

Predicate قرارداد فقط ردیف‌هایی را انتخاب می‌کند که حداقل یکی از سه Jalali component آن‌ها non-NULL باشد. بنابراین:
- ردیف all-NULL اصلاً وارد result stream نمی‌شود.
- `not_applicable_count` از table result حذف می‌شود؛ مقدار صفرِ ساختگی نیز گزارش نمی‌شود.
- `rows_scanned` دقیقاً تعداد ردیف‌های انتخاب‌شده و طبقه‌بندی‌شده است، نه تعداد کل ردیف‌های جدول.
- برای هر جدول: `rows_scanned = compliant_count + len(violations)`.
- ردیف‌های all-NULL و Gregorian-only FX در این query coverage ندارند؛ PASS دربارهٔ آن‌ها ادعایی نمی‌کند.
- `table_result` دقیقاً شامل `table_name`, `rows_scanned`, `compliant_count`, `violations[]` و `selection_scope` است؛ مقدار selection_scope برابر `NON_NULL_JALALI_TUPLE_ONLY`.

## 3. اصلاح type semantics (رفع F-02)

### 3.1 Declared schema در برابر runtime storage class

- نبود table/column یا declared column type ناسازگار با قرارداد schema → `BLOCKED`؛ query اجرا نمی‌شود.
- وجود ردیف با component دارای SQLite runtime storage class غیر INTEGER (TEXT یا REAL) → `VIOLATION` با reason code `JALALI_COMPONENT_TYPE_INVALID`.
- هیچ cast، parse یا coercion انجام نمی‌شود.
- مقادیر خام JSON scalar در violation حفظ می‌شوند؛ مقدار BLOB که در result contract قابل نمایش lossless نیست، `ERROR` می‌دهد و result ناقص منتشر نمی‌شود.
- SQLite برای Boolean storage class مستقل ندارد؛ مقدارهای TRUE/FALSE به INTEGER 1/0 تبدیل می‌شوند و از روی storage class به‌طور قابل‌اعتماد از integer قابل تفکیک نیستند. بنابراین قرارداد ادعای تشخیص Boolean مستقل در SQLite نمی‌کند. مقدار 0 در جایگاه ماه/روز با `JALALI_DATE_INVALID` رد می‌شود؛ مقدار 1 از نظر ذخیره‌سازی integer است و طبق قواعد تاریخ ارزیابی می‌شود.

### 3.2 Reason code precedence

برای هر row فقط یک violation record تولید می‌شود:
1. اگر هر component non-NULL دارای storage class غیر INTEGER باشد: `JALALI_COMPONENT_TYPE_INVALID`.
2. در غیر این صورت اگر حداقل یک component NULL باشد: `JALALI_TUPLE_INCOMPLETE`.
3. در غیر این صورت اگر تقویم جلالی tuple را نامعتبر بداند: `JALALI_DATE_INVALID`.
4. در غیر این صورت row برابر COMPLIANT است.

این precedence باعث می‌شود یک row چند بار شمرده نشود.

## 4. Comparator (رفع F-04 در سطح enum)

DB-DES-041 §5، enumهای مجاز را `EXACT`, `EQUALS`, `COUNT_EQUALS`, `SET_EQUALS` فهرست می‌کند. برای این query، comparator انتخاب‌شده `SET_EQUALS` است؛ نه `EXACT_VIOLATION_SET` که در DB-DES-062 صرفاً نام پیشنهادی بود.

Equality روی set دقیق tupleهای:
`(table_name, row_key, reason_code, year, month, day)`
اعمال می‌شود. هیچ tolerance یا normalization مجاز نیست. ترتیب خروجی جداگانه با assertion مستقل بررسی می‌شود: row_key صعودی در هر جدول. بنابراین دو خروجی با set یکسان ولی ترتیب متفاوت comparator-wise برابرند، اما تست deterministic ordering باید جداگانه fail شود.

این تطبیق enum با فهرست DB-DES-041 انجام شده است؛ پیش از Registry admission همچنان باید cross-reference دقیق DB-DES-039 §3.5 و نسخهٔ نهایی schema supplement در یک review نهایی ثبت شود.

## 5. Shared envelope

تمام fixtureها از این envelope استفاده می‌کنند:

```json
{
  "query_id": "G2.MARKET_FX.JALALI_TUPLE_CURRENT_STATE",
  "query_version": "1.0.0-draft.1",
  "scope": "SYNTHETIC_CURRENT_STATE",
  "status": "PASS",
  "tables": [
    {
      "table_name": "market_daily",
      "selection_scope": "NON_NULL_JALALI_TUPLE_ONLY",
      "rows_scanned": 0,
      "compliant_count": 0,
      "violations": []
    },
    {
      "table_name": "fx_rates",
      "selection_scope": "NON_NULL_JALALI_TUPLE_ONLY",
      "rows_scanned": 0,
      "compliant_count": 0,
      "violations": []
    }
  ],
  "total_violations": 0,
  "evidence_class": "SYNTHETIC_ONLY"
}
```

Violation object دقیقاً دارای `row_key`, `reason_code`, `year`, `month`, `day` است. year/month/day مقدار خام scalar هستند و به integer تبدیل نمی‌شوند. جدول بدون scan کامل، یا نتیجهٔ جزئی در failure، به‌عنوان PASS منتشر نمی‌شود.

## 6. Expected-result matrix — 14 مستقل regression cases

در جدول زیر `M` یعنی `market_daily` و `F` یعنی `fx_rates`. هر case باید fixture مستقل و envelope کامل دو جدولی داشته باشد. در هر موردی که شمارش ذکر نشده، مقدار صفر و violations آرایهٔ خالی است.

| Case | Synthetic input | Expected status | Exact expected result |
|---|---|---|---|
| C01 | M row 1: (NULL,NULL,NULL) | PASS | M: scanned=0, compliant=0, violations=[]; F: scanned=0, compliant=0, violations=[]; total=0 |
| C02 | F row 1: Gregorian rate_date present, Jalali=(NULL,NULL,NULL) | PASS | M: 0/0/[]; F: 0/0/[]; total=0 |
| C03 | M row 11: (1403,NULL,NULL) | VIOLATION | M: scanned=1, compliant=0, violations=[(11,JALALI_TUPLE_INCOMPLETE,1403,NULL,NULL)]; F: 0/0/[]; total=1 |
| C04 | F row 21: (1403,12,NULL) | VIOLATION | M: 0/0/[]; F: scanned=1, compliant=0, violations=[(21,JALALI_TUPLE_INCOMPLETE,1403,12,NULL)]; total=1 |
| C05 | M rows 12:(1403,1,1), 13:(1403,12,30) | PASS | M: scanned=2, compliant=2, violations=[]; F: 0/0/[]; total=0 |
| C06 | F rows 22:(1402,1,1), 23:(1403,12,30) | PASS | M: 0/0/[]; F: scanned=2, compliant=2, violations=[]; total=0 |
| C07 | M rows 31:(1403,0,10), 32:(1403,13,1), 33:(1403,1,0), 34:(1403,1,32) | VIOLATION | M: scanned=4, compliant=0, violations=[(31,JALALI_DATE_INVALID,1403,0,10),(32,JALALI_DATE_INVALID,1403,13,1),(33,JALALI_DATE_INVALID,1403,1,0),(34,JALALI_DATE_INVALID,1403,1,32)]; F: 0/0/[]; total=4 |
| C08 | M row 41: (1402,12,30), non-leap Esfand 30 | VIOLATION | M: scanned=1, compliant=0, violations=[(41,JALALI_DATE_INVALID,1402,12,30)]; F: 0/0/[]; total=1 |
| C09 | M row 42: (1403,12,30), leap Esfand 30 | PASS | M: scanned=1, compliant=1, violations=[]; F: 0/0/[]; total=0 |
| C10 | M row 51: (TEXT "1403x", INTEGER 1, INTEGER 1) | VIOLATION | M: scanned=1, compliant=0, violations=[(51,JALALI_COMPONENT_TYPE_INVALID,"1403x",1,1)]; F: 0/0/[]; total=1 |
| C11 | Missing table/column or incompatible declared schema type | BLOCKED | tables=[]; total=0; no partial scan result; failure reason recorded by harness diagnostic outside the query result |
| C12 | Query exception, truncated output, duplicate row key, or non-serializable BLOB component | ERROR | tables=[]; total=0; no partial scan result |
| C13 | M rows inserted in order keys 9,2,5, each with an incomplete tuple | VIOLATION | M: scanned=3, compliant=0, violations ordered exactly [(2,JALALI_TUPLE_INCOMPLETE,1403,NULL,NULL),(5,JALALI_TUPLE_INCOMPLETE,1403,NULL,NULL),(9,JALALI_TUPLE_INCOMPLETE,1403,NULL,NULL)]; F: 0/0/[]; total=3 |
| C14 | DDL/DML attempt, ATTACH, arbitrary SQL, or caller-supplied path | BLOCKED | tables=[]; total=0; rejection occurs before any operational path or caller SQL is used |

Notation `M: 0/0/[]` means rows_scanned=0, compliant_count=0, violations=[]. The exact envelope fields and two table entries remain mandatory for PASS/VIOLATION cases; BLOCKED/ERROR use tables=[] to prevent partial evidence being mistaken for a complete scan.

## 7. Harness requirements

- Each case creates a fresh private in-memory SQLite database.
- No project DB, operational DB, backup, snapshot, WAL/SHM or owner-supplied path is permitted.
- The harness must verify the declared schema before executing the fixed query.
- Row ordering is checked independently from SET_EQUALS comparator.
- Duplicate row keys, truncated fetches and serialization failures fail closed.
- Read-only proof must be runtime-tested, not inferred from the written contract. DDL/DML, ATTACH and caller-supplied SQL/path are rejected.
- Calendar validity must use the project’s authoritative Jalali validator or an independently proven equivalent; this document does not implement or execute it.

## 8. Remaining admission blockers

- F-01: RESOLVED IN DESIGN — not_applicable_count removed from selected-row result contract.
- F-02: RESOLVED IN DESIGN — declared schema mismatch is BLOCKED; runtime non-integer storage class is VIOLATION; SQLite Boolean limitation stated.
- F-03: RESOLVED IN DESIGN — all 14 cases have explicit status/count/violation expectations.
- F-04: PARTIALLY RESOLVED — SET_EQUALS is present in DB-DES-041 §5; final DB-DES-039 §3.5 cross-reference remains required.
- F-05: OPEN — read-only proof requires an actual synthetic harness and focused tests.

## 9. Gate disposition

- DB-DES-062 remains draft until consolidated into a new immutable contract version.
- Query implementation: NOT AUTHORIZED by this design supplement.
- Registry admission: NOT APPROVED.
- G2: OPEN.
- Phase B: NOT READY.
- Historical-v9 v28 forward upgrade: HOLD; no v29 allocation or execution.
- No operational database, backup, WAL/SHM or snapshot accessed.
- No SQL or test executed; no code, schema, migration or data changed.
