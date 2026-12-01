(analyzer) PS D:\winprojects\analyzer> Get-FileHash .\tehran_stock.db -Algorithm SHA256

Algorithm       Hash                                                                   Path
---------       ----                                                                   ----
SHA256          B404232E77D9C73EA5FCADCADF6919FBFAEC5247D862B7AC7DEB7A1605E1B5A8       D:\winprojects\analyzer\tehra...


(analyzer) PS D:\winprojects\analyzer> Get-FileHash .\tehran_stock_incident_20261201.db -Algorithm SHA256

Algorithm       Hash                                                                   Path
---------       ----                                                                   ----
SHA256          5A33E1E00FB4AA51E4C287D9454C05A43DB6A63F4041CE0556413C375D54D524       D:\winprojects\analyzer\tehra...


(analyzer) PS D:\winprojects\analyzer> python -c "import sqlite3; c=sqlite3.connect('file:tehran_stock.db?mode=ro',uri=True); print('TABLES:'); print(*c.execute(\"SELECT name FROM sqlite_master WHERE type='table' ORDER BY name\").fetchall(),sep='\n'); print('MIGRATIONS:'); print(c.execute('SELECT * FROM schema_migrations ORDER BY version').fetchall()); print('INTEGRITY:',c.execute('PRAGMA integrity_check').fetchone()[0]); c.close()"
  File "<string>", line 1
    import sqlite3; c=sqlite3.connect('file:tehran_stock.db?mode=ro',uri=True); print('TABLES:'); print(*c.execute(" SELECT name FROM sqlite_master WHERE type=table ORDER BY name\).fetchall(),sep='\n');
                                                                                                                   ^
SyntaxError: unterminated string literal (detected at line 1)