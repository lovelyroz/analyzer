(analyzer) PS D:\winprojects\analyzer> .\.venv\Scripts\python.exe -m pytest -q src\tests\test_inspect_company_industry_state.py
....                                                                                                             [100%]
4 passed in 0.88s
(analyzer) PS D:\winprojects\analyzer> .\.venv\Scripts\python.exe src\scripts\inspect_company_industry_state.py
{
  "database_path": "D:\\winprojects\\analyzer\\tehran_stock.db",
  "sqlite_version": "3.45.3",
  "query_only": true,
  "evidence": {
    "industry_catalog": {
      "approved_v1": [
        {
          "industry_code": "BANK",
          "industry_name": "بانک‌ها و موسسات اعتباری",
          "observed_row_count": 1,
          "observed_name_matches_approved": true
        },
        {
          "industry_code": "CEMENT",
          "industry_name": "سیمان، آهک و گچ",
          "observed_row_count": 1,
          "observed_name_matches_approved": true
        },
        {
          "industry_code": "FOOD",
          "industry_name": "محصولات غذایی و آشامیدنی",
          "observed_row_count": 1,
          "observed_name_matches_approved": true
        },
        {
          "industry_code": "INVESTMENT",
          "industry_name": "سرمایه‌گذاری و هلدینگ",
          "observed_row_count": 1,
          "observed_name_matches_approved": true
        },
        {
          "industry_code": "METALS",
          "industry_name": "فلزات اساسی و استخراج کانی‌های فلزی",
          "observed_row_count": 1,
          "observed_name_matches_approved": true
        },
        {
          "industry_code": "PETROCHEMICAL",
          "industry_name": "محصولات شیمیایی و پتروشیمی",
          "observed_row_count": 1,
          "observed_name_matches_approved": true
        },
        {
          "industry_code": "PHARMACEUTICAL",
          "industry_name": "مواد و محصولات دارویی",
          "observed_row_count": 1,
          "observed_name_matches_approved": true
        }
      ],
      "observed_code_name_counts": [
        {
          "industry_code": "BANK",
          "industry_name": "بانک‌ها و موسسات اعتباری",
          "row_count": 1
        },
        {
          "industry_code": "CEMENT",
          "industry_name": "سیمان، آهک و گچ",
          "row_count": 1
        },
        {
          "industry_code": "FOOD",
          "industry_name": "محصولات غذایی و آشامیدنی",
          "row_count": 1
        },
        {
          "industry_code": "INVESTMENT",
          "industry_name": "سرمایه‌گذاری و هلدینگ",
          "row_count": 1
        },
        {
          "industry_code": "METALS",
          "industry_name": "فلزات اساسی و استخراج کانی‌های فلزی",
          "row_count": 1
        },
        {
          "industry_code": "PETROCHEMICAL",
          "industry_name": "محصولات شیمیایی و پتروشیمی",
          "row_count": 1
        },
        {
          "industry_code": "PHARMACEUTICAL",
          "industry_name": "مواد و محصولات دارویی",
          "row_count": 1
        }
      ],
      "unexpected_codes": []
    },
    "company": {
      "row_count": 1,
      "blank_or_null_ticker_rows": 0,
      "ticker_duplicates": {
        "duplicate_value_groups": 0,
        "excess_rows": 0
      },
      "codal_symbol_duplicates": {
        "duplicate_value_groups": 0,
        "excess_rows": 0
      },
      "legacy_field_non_null_rows": {
        "national_id": 0,
        "status": 1,
        "is_active": 1,
        "created_at": 1
      }
    },
    "industry_hierarchy": {
      "parent_industry_id_non_null_rows": 0
    },
    "expected_company_indexes": {
      "uq_company_ticker": {
        "exists": true,
        "sql": "CREATE UNIQUE INDEX uq_company_ticker ON companies(ticker)"
      },
      "uq_company_codal_symbol": {
        "exists": true,
        "sql": "CREATE UNIQUE INDEX uq_company_codal_symbol ON companies(codal_symbol) WHERE codal_symbol IS NOT NULL"
      }
    },
    "deployment_scope": "NOT DETERMINED BY DATABASE SNAPSHOT; confirm whether seed_data.py is used only for development/bootstrap or also in deployed environments.",
    "privacy": "Aggregate counts and approved Industry catalog names only; no company-level names, tickers, national IDs, or row data emitted."
  }
}