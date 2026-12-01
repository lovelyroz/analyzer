(analyzer) PS D:\winprojects\analyzer> & .\.venv\Scripts\python.exe .\src\scripts\audit_legacy_numeric_storage.py --show-fractional-records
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
FRACTIONAL_RAW_FACT_RECORDS=8
FRACTIONAL_RAW_FACT raw_fact_id=246 | value=146383.28 | source_sheet=Recovered_Sheet1 | source_column_header=دوره ۶ ماهه منتهی به ۱۴۰۵/۰۳/۳۱ | تعداد فروش | source_row=540 | report_version_id=1 | period_id=1
FRACTIONAL_RAW_FACT raw_fact_id=264 | value=135203.39 | source_sheet=Recovered_Sheet1 | source_column_header=دوره ۶ ماهه منتهی به ۱۴۰۵/۰۳/۳۱ | تعداد فروش | source_row=543 | report_version_id=1 | period_id=1
FRACTIONAL_RAW_FACT raw_fact_id=270 | value=282515.67 | source_sheet=Recovered_Sheet1 | source_column_header=دوره ۶ ماهه منتهی به ۱۴۰۵/۰۳/۳۱ | تعداد فروش | source_row=545 | report_version_id=1 | period_id=1
FRACTIONAL_RAW_FACT raw_fact_id=288 | value=282515.67 | source_sheet=Recovered_Sheet1 | source_column_header=دوره ۶ ماهه منتهی به ۱۴۰۵/۰۳/۳۱ | تعداد فروش | source_row=553 | report_version_id=1 | period_id=1
FRACTIONAL_RAW_FACT raw_fact_id=450 | value=95235.25 | source_sheet=Recovered_Sheet1 | source_column_header=دوره یک ماهه منتهی به ۱۴۰۵/۰۷/۳۰ | تعداد فروش | source_row=14 | report_version_id=2 | period_id=2
FRACTIONAL_RAW_FACT raw_fact_id=454 | value=506.36 | source_sheet=Recovered_Sheet1 | source_column_header=دوره یک ماهه منتهی به ۱۴۰۵/۰۷/۳۰ | تعداد فروش | source_row=15 | report_version_id=2 | period_id=2
FRACTIONAL_RAW_FACT raw_fact_id=459 | value=42711.06 | source_sheet=Recovered_Sheet1 | source_column_header=دوره یک ماهه منتهی به ۱۴۰۵/۰۷/۳۰ | تعداد فروش | source_row=17 | report_version_id=2 | period_id=2
FRACTIONAL_RAW_FACT raw_fact_id=466 | value=138452.67 | source_sheet=Recovered_Sheet1 | source_column_header=دوره یک ماهه منتهی به ۱۴۰۵/۰۷/۳۰ | تعداد فروش | source_row=20 | report_version_id=2 | period_id=2