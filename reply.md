(analyzer) PS D:\winprojects\analyzer> $h = (Get-PSReadLineOption).HistorySavePath
(analyzer) PS D:\winprojects\analyzer> Select-String -Path $h -Pattern "tehran_stock|migrate_db|init_db|cleanup_incomplete|drop_all|pytest|qlite" | Select-Object -Last 60

C:\Users\Papa\AppData\Roaming\Microsoft\Windows\PowerShell\PSReadLine\ConsoleHost_history.txt:4502:   pytest
src/tests/test_canonical_stage5_adapter.py src/tests/test_canonical_stage6_adapter.py
src/tests/test_canonical_queries.py src/tests/test_canonical_writer.py
C:\Users\Papa\AppData\Roaming\Microsoft\Windows\PowerShell\PSReadLine\ConsoleHost_history.txt:4504:pytest
src/tests/test_canonical_stage5_adapter.py src/tests/test_canonical_stage6_adapter.py
src/tests/test_canonical_queries.py src/tests/test_canonical_writer.py
C:\Users\Papa\AppData\Roaming\Microsoft\Windows\PowerShell\PSReadLine\ConsoleHost_history.txt:4506:pytest
src/tests/test_canonical_stage5_adapter.py src/tests/test_canonical_stage6_adapter.py
src/tests/test_canonical_queries.py src/tests/test_canonical_writer.py
C:\Users\Papa\AppData\Roaming\Microsoft\Windows\PowerShell\PSReadLine\ConsoleHost_history.txt:4508:pytest
src/tests/test_canonical_stage5_adapter.py src/tests/test_canonical_stage6_adapter.py
src/tests/test_canonical_queries.py src/tests/test_canonical_writer.py
C:\Users\Papa\AppData\Roaming\Microsoft\Windows\PowerShell\PSReadLine\ConsoleHost_history.txt:4510:pytest
src/tests/test_canonical_stage5_adapter.py src/tests/test_canonical_stage6_adapter.py
src/tests/test_canonical_queries.py src/tests/test_canonical_writer.py src/tests/test_stage5_forecast.py
src/tests/test_stage2_kpis.py
C:\Users\Papa\AppData\Roaming\Microsoft\Windows\PowerShell\PSReadLine\ConsoleHost_history.txt:4512:pytest
src/tests/test_canonical_stage5_adapter.py src/tests/test_canonical_stage6_adapter.py
src/tests/test_canonical_queries.py src/tests/test_canonical_writer.py src/tests/test_stage5_forecast.py
src/tests/test_stage2_kpis.py
C:\Users\Papa\AppData\Roaming\Microsoft\Windows\PowerShell\PSReadLine\ConsoleHost_history.txt:4514:pytest
src/tests/test_canonical_share_history.py src/tests/test_stage1_database_integrity.py
src/tests/test_task017_model_constraints.py src/tests/test_canonical_writer.py
C:\Users\Papa\AppData\Roaming\Microsoft\Windows\PowerShell\PSReadLine\ConsoleHost_history.txt:4518:pytest
src/tests/test_jalali_contract.py src/tests/test_canonical_share_history.py src/tests/test_canonical_stage5_adapter.py
src/tests/test_share_history_ui.py src/tests/test_stage1_database_integrity.py
src/tests/test_task017_model_constraints.py src/tests/test_canonical_writer.py src/tests/test_stage5_forecast.py
C:\Users\Papa\AppData\Roaming\Microsoft\Windows\PowerShell\PSReadLine\ConsoleHost_history.txt:4522:.\.venv\Scripts\pyth
on.exe -m pytest -q --basetemp .pytest_db_impl_003_20261129 src/tests/test_jalali_contract.py
src/tests/test_canonical_share_history.py src/tests/test_canonical_stage5_adapter.py
src/tests/test_share_history_ui.py src/tests/test_stage1_database_integrity.py
src/tests/test_task017_model_constraints.py src/tests/test_canonical_writer.py src/tests/test_stage5_forecast.py
C:\Users\Papa\AppData\Roaming\Microsoft\Windows\PowerShell\PSReadLine\ConsoleHost_history.txt:4526:.\.venv\Scripts\pyth
on.exe -m pytest -q --basetemp .pytest_db_impl_003_20261129 src/tests/test_jalali_contract.py
src/tests/test_canonical_share_history.py src/tests/test_canonical_stage5_adapter.py
src/tests/test_share_history_ui.py src/tests/test_stage1_database_integrity.py
src/tests/test_task017_model_constraints.py src/tests/test_canonical_writer.py src/tests/test_stage5_forecast.py
C:\Users\Papa\AppData\Roaming\Microsoft\Windows\PowerShell\PSReadLine\ConsoleHost_history.txt:4530:Test-Path
".\tehran_stock_before_migration9_cleanup_20261118_152253.db"
C:\Users\Papa\AppData\Roaming\Microsoft\Windows\PowerShell\PSReadLine\ConsoleHost_history.txt:4531:Get-Item
".\tehran_stock_before_migration9_cleanup_20261118_152253.db" | Format-List FullName,Length,LastWriteTime
C:\Users\Papa\AppData\Roaming\Microsoft\Windows\PowerShell\PSReadLine\ConsoleHost_history.txt:4533:Get-FileHash
".\tehran_stock_before_migration9_cleanup_20261118_152253.db" -Algorithm SHA256
C:\Users\Papa\AppData\Roaming\Microsoft\Windows\PowerShell\PSReadLine\ConsoleHost_history.txt:4535:Get-FileHash
".\tehran_stock.db" -Algorithm SHA256
C:\Users\Papa\AppData\Roaming\Microsoft\Windows\PowerShell\PSReadLine\ConsoleHost_history.txt:4537:.\.venv\Scripts\pyth
on.exe -c "import sqlite3; p='tehran_stock_before_migration9_cleanup_20261118_152253.db';
c=sqlite3.connect('file:'+p+'?mode=ro', uri=True); print('SQLite:',sqlite3.sqlite_version);
print('Integrity:',c.execute('PRAGMA integrity_check').fetchone()[0]); print('Migration ledger:',c.execute('SELECT
version,name FROM schema_migrations ORDER BY version').fetchall()); c.close()"
C:\Users\Papa\AppData\Roaming\Microsoft\Windows\PowerShell\PSReadLine\ConsoleHost_history.txt:4538:.\.venv\Scripts\pyth
on.exe -c "import sqlite3; p='tehran_stock_before_migration9_cleanup_20261118_152253.db';
c=sqlite3.connect('file:'+p+'?mode=ro',uri=True); print('Columns:',[(r[1],r[2]) for r in c.execute('PRAGMA
table_info(raw_financial_facts)')]); print('Rows:',c.execute('SELECT COUNT(*) FROM
raw_financial_facts').fetchone()[0]); print('source_sheet non-null:',c.execute('SELECT COUNT(*) FROM
raw_financial_facts WHERE source_sheet IS NOT NULL').fetchone()[0]); print('source_column_header
non-null:',c.execute('SELECT COUNT(*) FROM raw_financial_facts WHERE source_column_header IS NOT
NULL').fetchone()[0]); print('Distinct headers:',c.execute('SELECT COUNT(DISTINCT source_column_header) FROM
raw_financial_facts WHERE source_column_header IS NOT NULL').fetchone()[0]); c.close()"
C:\Users\Papa\AppData\Roaming\Microsoft\Windows\PowerShell\PSReadLine\ConsoleHost_history.txt:4540:.\.venv\Scripts\pyth
on.exe -c "import sqlite3;
a=sqlite3.connect('file:tehran_stock_before_migration9_cleanup_20261118_152253.db?mode=ro',uri=True);
b=sqlite3.connect('file:tehran_stock.db?mode=ro',uri=True); x={r[0] for r in a.execute('SELECT raw_fact_id FROM
raw_financial_facts')}; y={r[0] for r in b.execute('SELECT raw_fact_id FROM raw_financial_facts')}; print('Backup
IDs:',len(x)); print('Current IDs:',len(y)); print('Same IDs:',x==y); print('Only in backup:',len(x-y)); print('Only
in current:',len(y-x)); a.close(); b.close()"
C:\Users\Papa\AppData\Roaming\Microsoft\Windows\PowerShell\PSReadLine\ConsoleHost_history.txt:4542:.\.venv\Scripts\pyth
on.exe -c "import sqlite3;
a=sqlite3.connect('file:tehran_stock_before_migration9_cleanup_20261118_152253.db?mode=ro',uri=True);
b=sqlite3.connect('file:tehran_stock.db?mode=ro',uri=True); cols=[r[1] for r in a.execute('PRAGMA
table_info(raw_financial_facts)') if r[1] not in ('source_sheet','source_column_header')]; q='SELECT
'+','.join('\"'+c+'\"' for c in cols)+' FROM raw_financial_facts ORDER BY raw_fact_id'; x=a.execute(q).fetchall();
y=b.execute(q).fetchall(); print('Compared columns:',len(cols)); print('Backup rows:',len(x)); print('Current
rows:',len(y)); print('Identical shared data:',x==y); print('Differing rows:',sum(i!=j for i,j in zip(x,y)));
a.close(); b.close()"
C:\Users\Papa\AppData\Roaming\Microsoft\Windows\PowerShell\PSReadLine\ConsoleHost_history.txt:4544:.\.venv\Scripts\pyth
on.exe -c "import sqlite3;
a=sqlite3.connect('file:tehran_stock_before_migration9_cleanup_20261118_152253.db?mode=ro',uri=True);
b=sqlite3.connect('file:tehran_stock.db?mode=ro',uri=True); q='SELECT raw_fact_id,company_id,report_version_id,period_i
d,raw_item_name,raw_item_code,value,unit,currency,source_section,source_row,source_column FROM raw_financial_facts
ORDER BY raw_fact_id'; x=a.execute(q).fetchall(); y=b.execute(q).fetchall(); print('Compared columns: 12');
print('Backup rows:',len(x)); print('Current rows:',len(y)); print('Identical shared data:',x==y); print('Differing
rows:',sum(i!=j for i,j in zip(x,y))); a.close(); b.close()"
C:\Users\Papa\AppData\Roaming\Microsoft\Windows\PowerShell\PSReadLine\ConsoleHost_history.txt:4546:.\.venv\Scripts\pyth
on.exe -c "import sqlite3;
a=sqlite3.connect('file:tehran_stock_before_migration9_cleanup_20261118_152253.db?mode=ro',uri=True);
b=sqlite3.connect('file:tehran_stock.db?mode=ro',uri=True); q=\"SELECT type,name,tbl_name,sql FROM sqlite_master WHERE
name NOT LIKE 'sqlite_%' ORDER BY type,name\"; x=a.execute(q).fetchall(); y=b.execute(q).fetchall();
sx={(r[0],r[1]):r[3] for r in x}; sy={(r[0],r[1]):r[3] for r in y}; print('Backup objects:',len(x)); print('Current
objects:',len(y)); print('Only in backup:',sorted(set(sx)-set(sy))); print('Only in
current:',sorted(set(sy)-set(sx))); print('Changed definitions:',sorted(k for k in set(sx)&set(sy) if sx[k]!=sy[k]));
a.close(); b.close()"
C:\Users\Papa\AppData\Roaming\Microsoft\Windows\PowerShell\PSReadLine\ConsoleHost_history.txt:4548:.\.venv\Scripts\pyth
on.exe -c "import sqlite3;
a=sqlite3.connect('file:tehran_stock_before_migration9_cleanup_20261118_152253.db?mode=ro',uri=True);
b=sqlite3.connect('file:tehran_stock.db?mode=ro',uri=True); q='SELECT type,name,tbl_name,sql FROM sqlite_master ORDER
BY type,name'; x=a.execute(q).fetchall(); y=b.execute(q).fetchall(); sx={(r[0],r[1]):r[3] for r in x if not
r[1].startswith('sqlite_')}; sy={(r[0],r[1]):r[3] for r in y if not r[1].startswith('sqlite_')}; print('Backup
objects:',len(sx)); print('Current objects:',len(sy)); print('Only in backup:',sorted(set(sx)-set(sy))); print('Only
in current:',sorted(set(sy)-set(sx))); print('Changed definitions:',sorted(k for k in set(sx)&set(sy) if
sx[k]!=sy[k])); a.close(); b.close()"
C:\Users\Papa\AppData\Roaming\Microsoft\Windows\PowerShell\PSReadLine\ConsoleHost_history.txt:4549:.\.venv\Scripts\pyth
on.exe -c "import sqlite3;
a=sqlite3.connect('file:tehran_stock_before_migration9_cleanup_20261118_152253.db?mode=ro',uri=True);
b=sqlite3.connect('file:tehran_stock.db?mode=ro',uri=True); print('=== BACKUP TABLE ==='); print(a.execute('SELECT sql
FROM sqlite_master WHERE type=? AND name=?',('table','raw_financial_facts')).fetchone()[0]); print('=== CURRENT TABLE
==='); print(b.execute('SELECT sql FROM sqlite_master WHERE type=? AND
name=?',('table','raw_financial_facts')).fetchone()[0]); print('=== BACKUP FOREIGN KEYS ===',a.execute('PRAGMA
foreign_key_list(raw_financial_facts)').fetchall()); print('=== CURRENT FOREIGN KEYS ===',b.execute('PRAGMA
foreign_key_list(raw_financial_facts)').fetchall()); print('=== BACKUP INDEXES ===',a.execute('PRAGMA
index_list(raw_financial_facts)').fetchall()); print('=== CURRENT INDEXES ===',b.execute('PRAGMA
index_list(raw_financial_facts)').fetchall()); a.close(); b.close()"
C:\Users\Papa\AppData\Roaming\Microsoft\Windows\PowerShell\PSReadLine\ConsoleHost_history.txt:4555:configured_sqlite_ur
l: sqlite:///./tehran_stock.db
C:\Users\Papa\AppData\Roaming\Microsoft\Windows\PowerShell\PSReadLine\ConsoleHost_history.txt:4556:target_absolute_path
: D:\winprojects\analyzer\tehran_stock.db
C:\Users\Papa\AppData\Roaming\Microsoft\Windows\PowerShell\PSReadLine\ConsoleHost_history.txt:4558:target_sqlite_versio
n: 3.45.3
C:\Users\Papa\AppData\Roaming\Microsoft\Windows\PowerShell\PSReadLine\ConsoleHost_history.txt:4565:.\.venv\Scripts\pyth
on.exe -m pytest -q src/tests/test_share_history_ui.py src/tests/test_canonical_share_history.py
src/tests/test_jalali_contract.py
C:\Users\Papa\AppData\Roaming\Microsoft\Windows\PowerShell\PSReadLine\ConsoleHost_history.txt:4566:.\.venv\Scripts\pyth
on.exe -m pytest -q --basetemp .pytest_db_impl_003_20261129 src/tests/test_jalali_contract.py
src/tests/test_canonical_share_history.py src/tests/test_canonical_stage5_adapter.py
src/tests/test_share_history_ui.py src/tests/test_stage1_database_integrity.py
src/tests/test_task017_model_constraints.py src/tests/test_canonical_writer.py src/tests/test_stage5_forecast.py
C:\Users\Papa\AppData\Roaming\Microsoft\Windows\PowerShell\PSReadLine\ConsoleHost_history.txt:4567:.\.venv\Scripts\pyth
on.exe -m pytest -q src/tests/test_canonical_stage5_adapter.py src/tests/test_canonical_stage6_adapter.py
src/tests/test_canonical_queries.py src/tests/test_canonical_writer.py src/tests/test_stage5_forecast.py
src/tests/test_stage2_kpis.py
C:\Users\Papa\AppData\Roaming\Microsoft\Windows\PowerShell\PSReadLine\ConsoleHost_history.txt:4568:.\.venv\Scripts\pyth
on.exe -m pytest -q --basetemp .pytest_task017_20261120 src/tests/test_task017_model_constraints.py
src/tests/test_stage1_database_integrity.py
C:\Users\Papa\AppData\Roaming\Microsoft\Windows\PowerShell\PSReadLine\ConsoleHost_history.txt:4577:.\.venv\Scripts\pyth
on.exe -m pytest src/tests/test_migration_12_constraints.py -q
C:\Users\Papa\AppData\Roaming\Microsoft\Windows\PowerShell\PSReadLine\ConsoleHost_history.txt:4579:.\.venv\Scripts\pyth
on.exe -m pytest src/tests/test_migration_12_constraints.py -q
C:\Users\Papa\AppData\Roaming\Microsoft\Windows\PowerShell\PSReadLine\ConsoleHost_history.txt:4581:.\.venv\Scripts\pyth
on.exe -m pytest
C:\Users\Papa\AppData\Roaming\Microsoft\Windows\PowerShell\PSReadLine\ConsoleHost_history.txt:4592:.\.venv\Scripts\pyth
on.exe -m pytest src/tests/test_migration_12_constraints.py
C:\Users\Papa\AppData\Roaming\Microsoft\Windows\PowerShell\PSReadLine\ConsoleHost_history.txt:4593:.\.venv\Scripts\pyth
on.exe -m pytest src/tests/test_jalali_contract.py
C:\Users\Papa\AppData\Roaming\Microsoft\Windows\PowerShell\PSReadLine\ConsoleHost_history.txt:4594:.\.venv\Scripts\pyth
on.exe -m pytest src/tests/test_task017_model_constraints.py
C:\Users\Papa\AppData\Roaming\Microsoft\Windows\PowerShell\PSReadLine\ConsoleHost_history.txt:4595:.\.venv\Scripts\pyth
on.exe -m pytest src/tests/test_canonical_share_history.py
C:\Users\Papa\AppData\Roaming\Microsoft\Windows\PowerShell\PSReadLine\ConsoleHost_history.txt:4596:.\.venv\Scripts\pyth
on.exe -m pytest src/tests/test_share_history_ui.py
C:\Users\Papa\AppData\Roaming\Microsoft\Windows\PowerShell\PSReadLine\ConsoleHost_history.txt:4597:.\.venv\Scripts\pyth
on.exe -m pytest src/tests/test_canonical_queries.py
C:\Users\Papa\AppData\Roaming\Microsoft\Windows\PowerShell\PSReadLine\ConsoleHost_history.txt:4598:.\.venv\Scripts\pyth
on.exe -m pytest src/tests/test_canonical_writer.py
C:\Users\Papa\AppData\Roaming\Microsoft\Windows\PowerShell\PSReadLine\ConsoleHost_history.txt:4600:.\.venv\Scripts\pyth
on.exe -m pytest src/tests/test_canonical_stage5_adapter.py
C:\Users\Papa\AppData\Roaming\Microsoft\Windows\PowerShell\PSReadLine\ConsoleHost_history.txt:4601:.\.venv\Scripts\pyth
on.exe -m pytest src/tests/test_canonical_stage6_adapter.py -q
C:\Users\Papa\AppData\Roaming\Microsoft\Windows\PowerShell\PSReadLine\ConsoleHost_history.txt:4603:.\.venv\Scripts\pyth
on.exe -m pytest -q --basetemp .pytest_full_project_20261201
C:\Users\Papa\AppData\Roaming\Microsoft\Windows\PowerShell\PSReadLine\ConsoleHost_history.txt:4606:.\.venv\Scripts\pyth
on.exe -m pytest -q
C:\Users\Papa\AppData\Roaming\Microsoft\Windows\PowerShell\PSReadLine\ConsoleHost_history.txt:4614:Get-Item
.\tehran_stock_before_migration9_cleanup_20261118_152253.db |`
C:\Users\Papa\AppData\Roaming\Microsoft\Windows\PowerShell\PSReadLine\ConsoleHost_history.txt:4616:Get-FileHash
.\tehran_stock.db -Algorithm SHA256`
C:\Users\Papa\AppData\Roaming\Microsoft\Windows\PowerShell\PSReadLine\ConsoleHost_history.txt:4619:Get-Item
.\tehran_stock.db |`
C:\Users\Papa\AppData\Roaming\Microsoft\Windows\PowerShell\PSReadLine\ConsoleHost_history.txt:4622:Get-Item
.\tehran_stock.db | Select-Object FullName, Length, LastWriteTime
C:\Users\Papa\AppData\Roaming\Microsoft\Windows\PowerShell\PSReadLine\ConsoleHost_history.txt:4623:Get-FileHash
.\tehran_stock.db -Algorithm SHA256
C:\Users\Papa\AppData\Roaming\Microsoft\Windows\PowerShell\PSReadLine\ConsoleHost_history.txt:4624:Get-Item
.\tehran_stock_before_migration9_cleanup_20261118_152253.db | Select-Object FullName, Length, LastWriteTime
C:\Users\Papa\AppData\Roaming\Microsoft\Windows\PowerShell\PSReadLine\ConsoleHost_history.txt:4626:Get-FileHash
.\tehran_stock_before_migration9_cleanup_20261118_152253.db -Algorithm SHA256
C:\Users\Papa\AppData\Roaming\Microsoft\Windows\PowerShell\PSReadLine\ConsoleHost_history.txt:4629:import sqlite3
C:\Users\Papa\AppData\Roaming\Microsoft\Windows\PowerShell\PSReadLine\ConsoleHost_history.txt:4632:
Path("tehran_stock.db"),`
C:\Users\Papa\AppData\Roaming\Microsoft\Windows\PowerShell\PSReadLine\ConsoleHost_history.txt:4633:
Path("tehran_stock_before_migration9_cleanup_20261118_152253.db"),`
C:\Users\Papa\AppData\Roaming\Microsoft\Windows\PowerShell\PSReadLine\ConsoleHost_history.txt:4648:    conn =
sqlite3.connect(uri, uri=True)
C:\Users\Papa\AppData\Roaming\Microsoft\Windows\PowerShell\PSReadLine\ConsoleHost_history.txt:4655:            "SELECT
name FROM sqlite_master WHERE type='table'"`
C:\Users\Papa\AppData\Roaming\Microsoft\Windows\PowerShell\PSReadLine\ConsoleHost_history.txt:4682:Copy-Item
.\tehran_stock.db .\tehran_stock_incident_20261201.db
C:\Users\Papa\AppData\Roaming\Microsoft\Windows\PowerShell\PSReadLine\ConsoleHost_history.txt:4683:Get-FileHash
.\tehran_stock_incident_20261201.db -Algorithm SHA256`
C:\Users\Papa\AppData\Roaming\Microsoft\Windows\PowerShell\PSReadLine\ConsoleHost_history.txt:4684:Get-FileHash
.\tehran_stock.db -Algorithm SHA256
C:\Users\Papa\AppData\Roaming\Microsoft\Windows\PowerShell\PSReadLine\ConsoleHost_history.txt:4686:Select-String -Path
$h -Pattern "tehran_stock|migrate_db|init_db|cleanup_incomplete|drop_all|pytest|sqlite" |`
C:\Users\Papa\AppData\Roaming\Microsoft\Windows\PowerShell\PSReadLine\ConsoleHost_history.txt:4689:Select-String -Path
$h -Pattern "tehran_stock|migrate_db|init_db|cleanup_incomplete|drop_all|pytest|qlite" | Select-Object -Last 60
