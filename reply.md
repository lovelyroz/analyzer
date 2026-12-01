(analyzer) PS D:\winprojects\analyzer> & .\.venv\Scripts\python.exe .\src\scripts\audit_legacy_numeric_storage.py
DATABASE=D:\winprojects\analyzer\tehran_stock.db
SQLITE_INTEGRITY=ok
FOREIGN_KEY_VIOLATIONS=0
NUMERIC_COLUMN table=corporate_actions column=ratio declared=NUMERIC(18, 8) rows=0 storage=[empty] nulls=0 fractional_rows=0 real_fractional_rows=0
NUMERIC_COLUMN table=derived_financial_facts column=value_irr declared=NUMERIC(30, 4) rows=0 storage=[empty] nulls=0 fractional_rows=0 real_fractional_rows=0
NUMERIC_COLUMN table=fx_rates column=rate declared=NUMERIC(18, 4) rows=0 storage=[empty] nulls=0 fractional_rows=0 real_fractional_rows=0
NUMERIC_COLUMN table=mapping_decisions column=confidence declared=NUMERIC(5, 2) rows=0 storage=[empty] nulls=0 fractional_rows=0 real_fractional_rows=0
NUMERIC_COLUMN table=market_daily column=open_price declared=NUMERIC(18, 2) rows=0 storage=[empty] nulls=0 fractional_rows=0 real_fractional_rows=0
NUMERIC_COLUMN table=market_daily column=high_price declared=NUMERIC(18, 2) rows=0 storage=[empty] nulls=0 fractional_rows=0 real_fractional_rows=0
NUMERIC_COLUMN table=market_daily column=low_price declared=NUMERIC(18, 2) rows=0 storage=[empty] nulls=0 fractional_rows=0 real_fractional_rows=0
NUMERIC_COLUMN table=market_daily column=close_price declared=NUMERIC(18, 2) rows=0 storage=[empty] nulls=0 fractional_rows=0 real_fractional_rows=0
NUMERIC_COLUMN table=market_daily column=adjusted_close declared=NUMERIC(18, 2) rows=0 storage=[empty] nulls=0 fractional_rows=0 real_fractional_rows=0
NUMERIC_COLUMN table=market_daily column=value declared=NUMERIC(24, 2) rows=0 storage=[empty] nulls=0 fractional_rows=0 real_fractional_rows=0
NUMERIC_COLUMN table=normalized_financial_facts column=value_irr declared=NUMERIC(30, 4) rows=0 storage=[empty] nulls=0 fractional_rows=0 real_fractional_rows=0
NUMERIC_COLUMN table=raw_financial_facts column=value declared=NUMERIC(30, 4) rows=505 storage=[integer:497,real:8] nulls=0 fractional_rows=8 real_fractional_rows=8
NUMERIC_COLUMN table=share_count_history column=capital declared=NUMERIC(24, 2) rows=0 storage=[empty] nulls=0 fractional_rows=0 real_fractional_rows=0
TABLES_INSPECTED=33
DECLARED_NUMERIC_COLUMNS_INSPECTED=13
ROWS_IN_DECLARED_NUMERIC_COLUMNS=505
NOTE=Financial values are not printed; fractional counts are diagnostic only.
AUDIT_RESULT=PASS