(analyzer) PS D:\winprojects\analyzer> @'
>> import sqlite3
>>
>> db = sqlite3.connect("tehran_stock.db")
>>
>> for table in ("market_daily", "fx_rates"):
>>     print(f"\n===== {table} =====")
>>     rows = db.execute("""
>>         SELECT name, sql
>>         FROM sqlite_master
>>         WHERE type = 'trigger' AND tbl_name = ?
>>         ORDER BY name
>>     """, (table,)).fetchall()
>>
>>     if not rows:
>>         print("NO TRIGGERS FOUND")
>>     for name, sql in rows:
>>         print(f"\n{name}")
>>         print(sql)
>>
>> db.close()
>> '@ | .\.venv\Scripts\python.exe -

===== market_daily =====

trg_market_daily_correction_required
CREATE TRIGGER trg_market_daily_correction_required BEFORE UPDATE ON market_daily WHEN json_object('adjusted_close',CAST(OLD.adjusted_close AS TEXT),'close_price',CAST(OLD.close_price AS TEXT),'high_price',CAST(OLD.high_price AS TEXT),'low_price',CAST(OLD.low_price AS TEXT),'open_price',CAST(OLD.open_price AS TEXT),'source',CAST(OLD.source AS TEXT),'source_jalali_date',CAST(OLD.source_jalali_date AS TEXT),'source_name',CAST(OLD.source_name AS TEXT),'source_ticker',CAST(OLD.source_ticker AS TEXT),'trade_count',CAST(OLD.trade_count AS TEXT),'value',CAST(OLD.value AS TEXT),'volume',CAST(OLD.volume AS TEXT))!=json_object('adjusted_close',CAST(NEW.adjusted_close AS TEXT),'close_price',CAST(NEW.close_price AS TEXT),'high_price',CAST(NEW.high_price AS TEXT),'low_price',CAST(NEW.low_price AS TEXT),'open_price',CAST(NEW.open_price AS TEXT),'source',CAST(NEW.source AS TEXT),'source_jalali_date',CAST(NEW.source_jalali_date AS TEXT),'source_name',CAST(NEW.source_name AS TEXT),'source_ticker',CAST(NEW.source_ticker AS TEXT),'trade_count',CAST(NEW.trade_count AS TEXT),'value',CAST(NEW.value AS TEXT),'volume',CAST(NEW.volume AS TEXT)) AND NOT EXISTS (SELECT 1 FROM market_daily_corrections c WHERE c.market_data_id=OLD.market_data_id AND c.prior_payload_json=json_object('adjusted_close',CAST(OLD.adjusted_close AS TEXT),'close_price',CAST(OLD.close_price AS TEXT),'high_price',CAST(OLD.high_price AS TEXT),'low_price',CAST(OLD.low_price AS TEXT),'open_price',CAST(OLD.open_price AS TEXT),'source',CAST(OLD.source AS TEXT),'source_jalali_date',CAST(OLD.source_jalali_date AS TEXT),'source_name',CAST(OLD.source_name AS TEXT),'source_ticker',CAST(OLD.source_ticker AS TEXT),'trade_count',CAST(OLD.trade_count AS TEXT),'value',CAST(OLD.value AS TEXT),'volume',CAST(OLD.volume AS TEXT)) AND c.corrected_payload_json=json_object('adjusted_close',CAST(NEW.adjusted_close AS TEXT),'close_price',CAST(NEW.close_price AS TEXT),'high_price',CAST(NEW.high_price AS TEXT),'low_price',CAST(NEW.low_price AS TEXT),'open_price',CAST(NEW.open_price AS TEXT),'source',CAST(NEW.source AS TEXT),'source_jalali_date',CAST(NEW.source_jalali_date AS TEXT),'source_name',CAST(NEW.source_name AS TEXT),'source_ticker',CAST(NEW.source_ticker AS TEXT),'trade_count',CAST(NEW.trade_count AS TEXT),'value',CAST(NEW.value AS TEXT),'volume',CAST(NEW.volume AS TEXT))) BEGIN SELECT RAISE(ABORT,'MARKET_CORRECTION_REQUIRED'); END

trg_market_daily_identity_immutable
CREATE TRIGGER trg_market_daily_identity_immutable BEFORE UPDATE ON market_daily WHEN OLD.market_data_id!=NEW.market_data_id OR OLD.company_id!=NEW.company_id OR OLD.trade_date IS NOT NEW.trade_date OR OLD.jalali_year IS NOT NEW.jalali_year OR OLD.jalali_month IS NOT NEW.jalali_month OR OLD.jalali_day IS NOT NEW.jalali_day BEGIN SELECT RAISE(ABORT,'MARKET_ECONOMIC_KEY_IMMUTABLE'); END

trg_market_jalali_identity_insert_complete
CREATE TRIGGER "trg_market_jalali_identity_insert_complete" BEFORE INSERT ON "market_daily" WHEN (NEW.jalali_year IS NULL AND (NEW.jalali_month IS NOT NULL OR NEW.jalali_day IS NOT NULL)) OR (NEW.jalali_month IS NULL AND (NEW.jalali_year IS NOT NULL OR NEW.jalali_day IS NOT NULL)) OR (NEW.jalali_day IS NULL AND (NEW.jalali_year IS NOT NULL OR NEW.jalali_month IS NOT NULL)) BEGIN SELECT RAISE(ABORT, 'JALALI_IDENTITY_INCOMPLETE'); END

trg_market_jalali_identity_update_complete
CREATE TRIGGER "trg_market_jalali_identity_update_complete" BEFORE UPDATE ON "market_daily" WHEN (NEW.jalali_year IS NULL AND (NEW.jalali_month IS NOT NULL OR NEW.jalali_day IS NOT NULL)) OR (NEW.jalali_month IS NULL AND (NEW.jalali_year IS NOT NULL OR NEW.jalali_day IS NOT NULL)) OR (NEW.jalali_day IS NULL AND (NEW.jalali_year IS NOT NULL OR NEW.jalali_month IS NOT NULL)) BEGIN SELECT RAISE(ABORT, 'JALALI_IDENTITY_INCOMPLETE'); END

trg_market_jalali_valid_insert
CREATE TRIGGER "trg_market_jalali_valid_insert" BEFORE INSERT ON "market_daily" WHEN NOT (NEW."jalali_year" IS NULL AND NEW."jalali_month" IS NULL AND NEW."jalali_day" IS NULL) AND NOT ((CASE WHEN typeof(NEW."jalali_year") = 'integer' AND NEW."jalali_year" BETWEEN 1 AND 9377 AND typeof(NEW."jalali_month") = 'integer' AND NEW."jalali_month" BETWEEN 1 AND 12 AND typeof(NEW."jalali_day") = 'integer' AND NEW."jalali_day" BETWEEN 1 AND 31 THEN CASE WHEN NEW."jalali_month" BETWEEN 1 AND 6 THEN 1 WHEN NEW."jalali_month" BETWEEN 7 AND 11 THEN CASE WHEN NEW."jalali_day" <= 30 THEN 1 ELSE 0 END WHEN NEW."jalali_month" = 12 THEN CASE WHEN NEW."jalali_day" <= 29 OR (NEW."jalali_day" = 30 AND ((NEW."jalali_year" % 33) IN (1,5,9,13,17,22,26,30))) THEN 1 ELSE 0 END ELSE 0 END ELSE 0 END) = 1) BEGIN SELECT RAISE(ABORT, 'INVALID_JALALI_DATE'); END

trg_market_jalali_valid_update
CREATE TRIGGER "trg_market_jalali_valid_update" BEFORE UPDATE ON "market_daily" WHEN NOT (NEW."jalali_year" IS NULL AND NEW."jalali_month" IS NULL AND NEW."jalali_day" IS NULL) AND NOT ((CASE WHEN typeof(NEW."jalali_year") = 'integer' AND NEW."jalali_year" BETWEEN 1 AND 9377 AND typeof(NEW."jalali_month") = 'integer' AND NEW."jalali_month" BETWEEN 1 AND 12 AND typeof(NEW."jalali_day") = 'integer' AND NEW."jalali_day" BETWEEN 1 AND 31 THEN CASE WHEN NEW."jalali_month" BETWEEN 1 AND 6 THEN 1 WHEN NEW."jalali_month" BETWEEN 7 AND 11 THEN CASE WHEN NEW."jalali_day" <= 30 THEN 1 ELSE 0 END WHEN NEW."jalali_month" = 12 THEN CASE WHEN NEW."jalali_day" <= 29 OR (NEW."jalali_day" = 30 AND ((NEW."jalali_year" % 33) IN (1,5,9,13,17,22,26,30))) THEN 1 ELSE 0 END ELSE 0 END ELSE 0 END) = 1) BEGIN SELECT RAISE(ABORT, 'INVALID_JALALI_DATE'); END

===== fx_rates =====

trg_fx_jalali_identity_insert_complete
CREATE TRIGGER "trg_fx_jalali_identity_insert_complete" BEFORE INSERT ON "fx_rates" WHEN (NEW.jalali_year IS NULL AND (NEW.jalali_month IS NOT NULL OR NEW.jalali_day IS NOT NULL)) OR (NEW.jalali_month IS NULL AND (NEW.jalali_year IS NOT NULL OR NEW.jalali_day IS NOT NULL)) OR (NEW.jalali_day IS NULL AND (NEW.jalali_year IS NOT NULL OR NEW.jalali_month IS NOT NULL)) BEGIN SELECT RAISE(ABORT, 'JALALI_IDENTITY_INCOMPLETE'); END

trg_fx_jalali_identity_update_complete
CREATE TRIGGER "trg_fx_jalali_identity_update_complete" BEFORE UPDATE ON "fx_rates" WHEN (NEW.jalali_year IS NULL AND (NEW.jalali_month IS NOT NULL OR NEW.jalali_day IS NOT NULL)) OR (NEW.jalali_month IS NULL AND (NEW.jalali_year IS NOT NULL OR NEW.jalali_day IS NOT NULL)) OR (NEW.jalali_day IS NULL AND (NEW.jalali_year IS NOT NULL OR NEW.jalali_month IS NOT NULL)) BEGIN SELECT RAISE(ABORT, 'JALALI_IDENTITY_INCOMPLETE'); END

trg_fx_jalali_valid_insert
CREATE TRIGGER "trg_fx_jalali_valid_insert" BEFORE INSERT ON "fx_rates" WHEN NOT (NEW."jalali_year" IS NULL AND NEW."jalali_month" IS NULL AND NEW."jalali_day" IS NULL) AND NOT ((CASE WHEN typeof(NEW."jalali_year") = 'integer' AND NEW."jalali_year" BETWEEN 1 AND 9377 AND typeof(NEW."jalali_month") = 'integer' AND NEW."jalali_month" BETWEEN 1 AND 12 AND typeof(NEW."jalali_day") = 'integer' AND NEW."jalali_day" BETWEEN 1 AND 31 THEN CASE WHEN NEW."jalali_month" BETWEEN 1 AND 6 THEN 1 WHEN NEW."jalali_month" BETWEEN 7 AND 11 THEN CASE WHEN NEW."jalali_day" <= 30 THEN 1 ELSE 0 END WHEN NEW."jalali_month" = 12 THEN CASE WHEN NEW."jalali_day" <= 29 OR (NEW."jalali_day" = 30 AND ((NEW."jalali_year" % 33) IN (1,5,9,13,17,22,26,30))) THEN 1 ELSE 0 END ELSE 0 END ELSE 0 END) = 1) BEGIN SELECT RAISE(ABORT, 'INVALID_JALALI_DATE'); END

trg_fx_jalali_valid_update
CREATE TRIGGER "trg_fx_jalali_valid_update" BEFORE UPDATE ON "fx_rates" WHEN NOT (NEW."jalali_year" IS NULL AND NEW."jalali_month" IS NULL AND NEW."jalali_day" IS NULL) AND NOT ((CASE WHEN typeof(NEW."jalali_year") = 'integer' AND NEW."jalali_year" BETWEEN 1 AND 9377 AND typeof(NEW."jalali_month") = 'integer' AND NEW."jalali_month" BETWEEN 1 AND 12 AND typeof(NEW."jalali_day") = 'integer' AND NEW."jalali_day" BETWEEN 1 AND 31 THEN CASE WHEN NEW."jalali_month" BETWEEN 1 AND 6 THEN 1 WHEN NEW."jalali_month" BETWEEN 7 AND 11 THEN CASE WHEN NEW."jalali_day" <= 30 THEN 1 ELSE 0 END WHEN NEW."jalali_month" = 12 THEN CASE WHEN NEW."jalali_day" <= 29 OR (NEW."jalali_day" = 30 AND ((NEW."jalali_year" % 33) IN (1,5,9,13,17,22,26,30))) THEN 1 ELSE 0 END ELSE 0 END ELSE 0 END) = 1) BEGIN SELECT RAISE(ABORT, 'INVALID_JALALI_DATE'); END

(analyzer) PS D:\winprojects\analyzer> @'
>> import sqlite3
>>
>> db = sqlite3.connect("tehran_stock.db")
>>
>> for table in ("market_daily", "fx_rates"):
>>     print(f"\n===== {table} =====")
>>     rows = db.execute(
>>         "SELECT name, sql FROM sqlite_master "
>>         "WHERE type='trigger' AND tbl_name=? ORDER BY name",
>>         (table,)
>>     ).fetchall()
>>
>>     if not rows:
>>         print("NO TRIGGERS FOUND")
>>
>>     for name, sql in rows:
>>         print(f"\n{name}")
>>         print(sql)
>>
>> db.close()
>> '@ | .\.venv\Scripts\python.exe -

===== market_daily =====

trg_market_daily_correction_required
CREATE TRIGGER trg_market_daily_correction_required BEFORE UPDATE ON market_daily WHEN json_object('adjusted_close',CAST(OLD.adjusted_close AS TEXT),'close_price',CAST(OLD.close_price AS TEXT),'high_price',CAST(OLD.high_price AS TEXT),'low_price',CAST(OLD.low_price AS TEXT),'open_price',CAST(OLD.open_price AS TEXT),'source',CAST(OLD.source AS TEXT),'source_jalali_date',CAST(OLD.source_jalali_date AS TEXT),'source_name',CAST(OLD.source_name AS TEXT),'source_ticker',CAST(OLD.source_ticker AS TEXT),'trade_count',CAST(OLD.trade_count AS TEXT),'value',CAST(OLD.value AS TEXT),'volume',CAST(OLD.volume AS TEXT))!=json_object('adjusted_close',CAST(NEW.adjusted_close AS TEXT),'close_price',CAST(NEW.close_price AS TEXT),'high_price',CAST(NEW.high_price AS TEXT),'low_price',CAST(NEW.low_price AS TEXT),'open_price',CAST(NEW.open_price AS TEXT),'source',CAST(NEW.source AS TEXT),'source_jalali_date',CAST(NEW.source_jalali_date AS TEXT),'source_name',CAST(NEW.source_name AS TEXT),'source_ticker',CAST(NEW.source_ticker AS TEXT),'trade_count',CAST(NEW.trade_count AS TEXT),'value',CAST(NEW.value AS TEXT),'volume',CAST(NEW.volume AS TEXT)) AND NOT EXISTS (SELECT 1 FROM market_daily_corrections c WHERE c.market_data_id=OLD.market_data_id AND c.prior_payload_json=json_object('adjusted_close',CAST(OLD.adjusted_close AS TEXT),'close_price',CAST(OLD.close_price AS TEXT),'high_price',CAST(OLD.high_price AS TEXT),'low_price',CAST(OLD.low_price AS TEXT),'open_price',CAST(OLD.open_price AS TEXT),'source',CAST(OLD.source AS TEXT),'source_jalali_date',CAST(OLD.source_jalali_date AS TEXT),'source_name',CAST(OLD.source_name AS TEXT),'source_ticker',CAST(OLD.source_ticker AS TEXT),'trade_count',CAST(OLD.trade_count AS TEXT),'value',CAST(OLD.value AS TEXT),'volume',CAST(OLD.volume AS TEXT)) AND c.corrected_payload_json=json_object('adjusted_close',CAST(NEW.adjusted_close AS TEXT),'close_price',CAST(NEW.close_price AS TEXT),'high_price',CAST(NEW.high_price AS TEXT),'low_price',CAST(NEW.low_price AS TEXT),'open_price',CAST(NEW.open_price AS TEXT),'source',CAST(NEW.source AS TEXT),'source_jalali_date',CAST(NEW.source_jalali_date AS TEXT),'source_name',CAST(NEW.source_name AS TEXT),'source_ticker',CAST(NEW.source_ticker AS TEXT),'trade_count',CAST(NEW.trade_count AS TEXT),'value',CAST(NEW.value AS TEXT),'volume',CAST(NEW.volume AS TEXT))) BEGIN SELECT RAISE(ABORT,'MARKET_CORRECTION_REQUIRED'); END

trg_market_daily_identity_immutable
CREATE TRIGGER trg_market_daily_identity_immutable BEFORE UPDATE ON market_daily WHEN OLD.market_data_id!=NEW.market_data_id OR OLD.company_id!=NEW.company_id OR OLD.trade_date IS NOT NEW.trade_date OR OLD.jalali_year IS NOT NEW.jalali_year OR OLD.jalali_month IS NOT NEW.jalali_month OR OLD.jalali_day IS NOT NEW.jalali_day BEGIN SELECT RAISE(ABORT,'MARKET_ECONOMIC_KEY_IMMUTABLE'); END

trg_market_jalali_identity_insert_complete
CREATE TRIGGER "trg_market_jalali_identity_insert_complete" BEFORE INSERT ON "market_daily" WHEN (NEW.jalali_year IS NULL AND (NEW.jalali_month IS NOT NULL OR NEW.jalali_day IS NOT NULL)) OR (NEW.jalali_month IS NULL AND (NEW.jalali_year IS NOT NULL OR NEW.jalali_day IS NOT NULL)) OR (NEW.jalali_day IS NULL AND (NEW.jalali_year IS NOT NULL OR NEW.jalali_month IS NOT NULL)) BEGIN SELECT RAISE(ABORT, 'JALALI_IDENTITY_INCOMPLETE'); END

trg_market_jalali_identity_update_complete
CREATE TRIGGER "trg_market_jalali_identity_update_complete" BEFORE UPDATE ON "market_daily" WHEN (NEW.jalali_year IS NULL AND (NEW.jalali_month IS NOT NULL OR NEW.jalali_day IS NOT NULL)) OR (NEW.jalali_month IS NULL AND (NEW.jalali_year IS NOT NULL OR NEW.jalali_day IS NOT NULL)) OR (NEW.jalali_day IS NULL AND (NEW.jalali_year IS NOT NULL OR NEW.jalali_month IS NOT NULL)) BEGIN SELECT RAISE(ABORT, 'JALALI_IDENTITY_INCOMPLETE'); END

trg_market_jalali_valid_insert
CREATE TRIGGER "trg_market_jalali_valid_insert" BEFORE INSERT ON "market_daily" WHEN NOT (NEW."jalali_year" IS NULL AND NEW."jalali_month" IS NULL AND NEW."jalali_day" IS NULL) AND NOT ((CASE WHEN typeof(NEW."jalali_year") = 'integer' AND NEW."jalali_year" BETWEEN 1 AND 9377 AND typeof(NEW."jalali_month") = 'integer' AND NEW."jalali_month" BETWEEN 1 AND 12 AND typeof(NEW."jalali_day") = 'integer' AND NEW."jalali_day" BETWEEN 1 AND 31 THEN CASE WHEN NEW."jalali_month" BETWEEN 1 AND 6 THEN 1 WHEN NEW."jalali_month" BETWEEN 7 AND 11 THEN CASE WHEN NEW."jalali_day" <= 30 THEN 1 ELSE 0 END WHEN NEW."jalali_month" = 12 THEN CASE WHEN NEW."jalali_day" <= 29 OR (NEW."jalali_day" = 30 AND ((NEW."jalali_year" % 33) IN (1,5,9,13,17,22,26,30))) THEN 1 ELSE 0 END ELSE 0 END ELSE 0 END) = 1) BEGIN SELECT RAISE(ABORT, 'INVALID_JALALI_DATE'); END

trg_market_jalali_valid_update
CREATE TRIGGER "trg_market_jalali_valid_update" BEFORE UPDATE ON "market_daily" WHEN NOT (NEW."jalali_year" IS NULL AND NEW."jalali_month" IS NULL AND NEW."jalali_day" IS NULL) AND NOT ((CASE WHEN typeof(NEW."jalali_year") = 'integer' AND NEW."jalali_year" BETWEEN 1 AND 9377 AND typeof(NEW."jalali_month") = 'integer' AND NEW."jalali_month" BETWEEN 1 AND 12 AND typeof(NEW."jalali_day") = 'integer' AND NEW."jalali_day" BETWEEN 1 AND 31 THEN CASE WHEN NEW."jalali_month" BETWEEN 1 AND 6 THEN 1 WHEN NEW."jalali_month" BETWEEN 7 AND 11 THEN CASE WHEN NEW."jalali_day" <= 30 THEN 1 ELSE 0 END WHEN NEW."jalali_month" = 12 THEN CASE WHEN NEW."jalali_day" <= 29 OR (NEW."jalali_day" = 30 AND ((NEW."jalali_year" % 33) IN (1,5,9,13,17,22,26,30))) THEN 1 ELSE 0 END ELSE 0 END ELSE 0 END) = 1) BEGIN SELECT RAISE(ABORT, 'INVALID_JALALI_DATE'); END

===== fx_rates =====

trg_fx_jalali_identity_insert_complete
CREATE TRIGGER "trg_fx_jalali_identity_insert_complete" BEFORE INSERT ON "fx_rates" WHEN (NEW.jalali_year IS NULL AND (NEW.jalali_month IS NOT NULL OR NEW.jalali_day IS NOT NULL)) OR (NEW.jalali_month IS NULL AND (NEW.jalali_year IS NOT NULL OR NEW.jalali_day IS NOT NULL)) OR (NEW.jalali_day IS NULL AND (NEW.jalali_year IS NOT NULL OR NEW.jalali_month IS NOT NULL)) BEGIN SELECT RAISE(ABORT, 'JALALI_IDENTITY_INCOMPLETE'); END

trg_fx_jalali_identity_update_complete
CREATE TRIGGER "trg_fx_jalali_identity_update_complete" BEFORE UPDATE ON "fx_rates" WHEN (NEW.jalali_year IS NULL AND (NEW.jalali_month IS NOT NULL OR NEW.jalali_day IS NOT NULL)) OR (NEW.jalali_month IS NULL AND (NEW.jalali_year IS NOT NULL OR NEW.jalali_day IS NOT NULL)) OR (NEW.jalali_day IS NULL AND (NEW.jalali_year IS NOT NULL OR NEW.jalali_month IS NOT NULL)) BEGIN SELECT RAISE(ABORT, 'JALALI_IDENTITY_INCOMPLETE'); END

trg_fx_jalali_valid_insert
CREATE TRIGGER "trg_fx_jalali_valid_insert" BEFORE INSERT ON "fx_rates" WHEN NOT (NEW."jalali_year" IS NULL AND NEW."jalali_month" IS NULL AND NEW."jalali_day" IS NULL) AND NOT ((CASE WHEN typeof(NEW."jalali_year") = 'integer' AND NEW."jalali_year" BETWEEN 1 AND 9377 AND typeof(NEW."jalali_month") = 'integer' AND NEW."jalali_month" BETWEEN 1 AND 12 AND typeof(NEW."jalali_day") = 'integer' AND NEW."jalali_day" BETWEEN 1 AND 31 THEN CASE WHEN NEW."jalali_month" BETWEEN 1 AND 6 THEN 1 WHEN NEW."jalali_month" BETWEEN 7 AND 11 THEN CASE WHEN NEW."jalali_day" <= 30 THEN 1 ELSE 0 END WHEN NEW."jalali_month" = 12 THEN CASE WHEN NEW."jalali_day" <= 29 OR (NEW."jalali_day" = 30 AND ((NEW."jalali_year" % 33) IN (1,5,9,13,17,22,26,30))) THEN 1 ELSE 0 END ELSE 0 END ELSE 0 END) = 1) BEGIN SELECT RAISE(ABORT, 'INVALID_JALALI_DATE'); END

trg_fx_jalali_valid_update
CREATE TRIGGER "trg_fx_jalali_valid_update" BEFORE UPDATE ON "fx_rates" WHEN NOT (NEW."jalali_year" IS NULL AND NEW."jalali_month" IS NULL AND NEW."jalali_day" IS NULL) AND NOT ((CASE WHEN typeof(NEW."jalali_year") = 'integer' AND NEW."jalali_year" BETWEEN 1 AND 9377 AND typeof(NEW."jalali_month") = 'integer' AND NEW."jalali_month" BETWEEN 1 AND 12 AND typeof(NEW."jalali_day") = 'integer' AND NEW."jalali_day" BETWEEN 1 AND 31 THEN CASE WHEN NEW."jalali_month" BETWEEN 1 AND 6 THEN 1 WHEN NEW."jalali_month" BETWEEN 7 AND 11 THEN CASE WHEN NEW."jalali_day" <= 30 THEN 1 ELSE 0 END WHEN NEW."jalali_month" = 12 THEN CASE WHEN NEW."jalali_day" <= 29 OR (NEW."jalali_day" = 30 AND ((NEW."jalali_year" % 33) IN (1,5,9,13,17,22,26,30))) THEN 1 ELSE 0 END ELSE 0 END ELSE 0 END) = 1) BEGIN SELECT RAISE(ABORT, 'INVALID_JALALI_DATE'); END

(analyzer) PS D:\winprojects\analyzer> @'
>> import sqlite3
>>
>> db = sqlite3.connect("tehran_stock.db")
>>
>> for table in ("market_daily", "fx_rates"):
>>     print(f"\n========== {table} ==========")
>>     rows = db.execute("""
>>         SELECT name, sql
>>         FROM sqlite_master
>>         WHERE type = 'trigger'
>>           AND tbl_name = ?
>>         ORDER BY name
>>     """, (table,)).fetchall()
>>
>>     for name, sql in rows:
>>         print(f"\n--- {name} ---")
>>         print(sql)
>>
>> db.close()
>> '@ | .\.venv\Scripts\python.exe -

========== market_daily ==========

--- trg_market_daily_correction_required ---
CREATE TRIGGER trg_market_daily_correction_required BEFORE UPDATE ON market_daily WHEN json_object('adjusted_close',CAST(OLD.adjusted_close AS TEXT),'close_price',CAST(OLD.close_price AS TEXT),'high_price',CAST(OLD.high_price AS TEXT),'low_price',CAST(OLD.low_price AS TEXT),'open_price',CAST(OLD.open_price AS TEXT),'source',CAST(OLD.source AS TEXT),'source_jalali_date',CAST(OLD.source_jalali_date AS TEXT),'source_name',CAST(OLD.source_name AS TEXT),'source_ticker',CAST(OLD.source_ticker AS TEXT),'trade_count',CAST(OLD.trade_count AS TEXT),'value',CAST(OLD.value AS TEXT),'volume',CAST(OLD.volume AS TEXT))!=json_object('adjusted_close',CAST(NEW.adjusted_close AS TEXT),'close_price',CAST(NEW.close_price AS TEXT),'high_price',CAST(NEW.high_price AS TEXT),'low_price',CAST(NEW.low_price AS TEXT),'open_price',CAST(NEW.open_price AS TEXT),'source',CAST(NEW.source AS TEXT),'source_jalali_date',CAST(NEW.source_jalali_date AS TEXT),'source_name',CAST(NEW.source_name AS TEXT),'source_ticker',CAST(NEW.source_ticker AS TEXT),'trade_count',CAST(NEW.trade_count AS TEXT),'value',CAST(NEW.value AS TEXT),'volume',CAST(NEW.volume AS TEXT)) AND NOT EXISTS (SELECT 1 FROM market_daily_corrections c WHERE c.market_data_id=OLD.market_data_id AND c.prior_payload_json=json_object('adjusted_close',CAST(OLD.adjusted_close AS TEXT),'close_price',CAST(OLD.close_price AS TEXT),'high_price',CAST(OLD.high_price AS TEXT),'low_price',CAST(OLD.low_price AS TEXT),'open_price',CAST(OLD.open_price AS TEXT),'source',CAST(OLD.source AS TEXT),'source_jalali_date',CAST(OLD.source_jalali_date AS TEXT),'source_name',CAST(OLD.source_name AS TEXT),'source_ticker',CAST(OLD.source_ticker AS TEXT),'trade_count',CAST(OLD.trade_count AS TEXT),'value',CAST(OLD.value AS TEXT),'volume',CAST(OLD.volume AS TEXT)) AND c.corrected_payload_json=json_object('adjusted_close',CAST(NEW.adjusted_close AS TEXT),'close_price',CAST(NEW.close_price AS TEXT),'high_price',CAST(NEW.high_price AS TEXT),'low_price',CAST(NEW.low_price AS TEXT),'open_price',CAST(NEW.open_price AS TEXT),'source',CAST(NEW.source AS TEXT),'source_jalali_date',CAST(NEW.source_jalali_date AS TEXT),'source_name',CAST(NEW.source_name AS TEXT),'source_ticker',CAST(NEW.source_ticker AS TEXT),'trade_count',CAST(NEW.trade_count AS TEXT),'value',CAST(NEW.value AS TEXT),'volume',CAST(NEW.volume AS TEXT))) BEGIN SELECT RAISE(ABORT,'MARKET_CORRECTION_REQUIRED'); END

--- trg_market_daily_identity_immutable ---
CREATE TRIGGER trg_market_daily_identity_immutable BEFORE UPDATE ON market_daily WHEN OLD.market_data_id!=NEW.market_data_id OR OLD.company_id!=NEW.company_id OR OLD.trade_date IS NOT NEW.trade_date OR OLD.jalali_year IS NOT NEW.jalali_year OR OLD.jalali_month IS NOT NEW.jalali_month OR OLD.jalali_day IS NOT NEW.jalali_day BEGIN SELECT RAISE(ABORT,'MARKET_ECONOMIC_KEY_IMMUTABLE'); END

--- trg_market_jalali_identity_insert_complete ---
CREATE TRIGGER "trg_market_jalali_identity_insert_complete" BEFORE INSERT ON "market_daily" WHEN (NEW.jalali_year IS NULL AND (NEW.jalali_month IS NOT NULL OR NEW.jalali_day IS NOT NULL)) OR (NEW.jalali_month IS NULL AND (NEW.jalali_year IS NOT NULL OR NEW.jalali_day IS NOT NULL)) OR (NEW.jalali_day IS NULL AND (NEW.jalali_year IS NOT NULL OR NEW.jalali_month IS NOT NULL)) BEGIN SELECT RAISE(ABORT, 'JALALI_IDENTITY_INCOMPLETE'); END

--- trg_market_jalali_identity_update_complete ---
CREATE TRIGGER "trg_market_jalali_identity_update_complete" BEFORE UPDATE ON "market_daily" WHEN (NEW.jalali_year IS NULL AND (NEW.jalali_month IS NOT NULL OR NEW.jalali_day IS NOT NULL)) OR (NEW.jalali_month IS NULL AND (NEW.jalali_year IS NOT NULL OR NEW.jalali_day IS NOT NULL)) OR (NEW.jalali_day IS NULL AND (NEW.jalali_year IS NOT NULL OR NEW.jalali_month IS NOT NULL)) BEGIN SELECT RAISE(ABORT, 'JALALI_IDENTITY_INCOMPLETE'); END

--- trg_market_jalali_valid_insert ---
CREATE TRIGGER "trg_market_jalali_valid_insert" BEFORE INSERT ON "market_daily" WHEN NOT (NEW."jalali_year" IS NULL AND NEW."jalali_month" IS NULL AND NEW."jalali_day" IS NULL) AND NOT ((CASE WHEN typeof(NEW."jalali_year") = 'integer' AND NEW."jalali_year" BETWEEN 1 AND 9377 AND typeof(NEW."jalali_month") = 'integer' AND NEW."jalali_month" BETWEEN 1 AND 12 AND typeof(NEW."jalali_day") = 'integer' AND NEW."jalali_day" BETWEEN 1 AND 31 THEN CASE WHEN NEW."jalali_month" BETWEEN 1 AND 6 THEN 1 WHEN NEW."jalali_month" BETWEEN 7 AND 11 THEN CASE WHEN NEW."jalali_day" <= 30 THEN 1 ELSE 0 END WHEN NEW."jalali_month" = 12 THEN CASE WHEN NEW."jalali_day" <= 29 OR (NEW."jalali_day" = 30 AND ((NEW."jalali_year" % 33) IN (1,5,9,13,17,22,26,30))) THEN 1 ELSE 0 END ELSE 0 END ELSE 0 END) = 1) BEGIN SELECT RAISE(ABORT, 'INVALID_JALALI_DATE'); END

--- trg_market_jalali_valid_update ---
CREATE TRIGGER "trg_market_jalali_valid_update" BEFORE UPDATE ON "market_daily" WHEN NOT (NEW."jalali_year" IS NULL AND NEW."jalali_month" IS NULL AND NEW."jalali_day" IS NULL) AND NOT ((CASE WHEN typeof(NEW."jalali_year") = 'integer' AND NEW."jalali_year" BETWEEN 1 AND 9377 AND typeof(NEW."jalali_month") = 'integer' AND NEW."jalali_month" BETWEEN 1 AND 12 AND typeof(NEW."jalali_day") = 'integer' AND NEW."jalali_day" BETWEEN 1 AND 31 THEN CASE WHEN NEW."jalali_month" BETWEEN 1 AND 6 THEN 1 WHEN NEW."jalali_month" BETWEEN 7 AND 11 THEN CASE WHEN NEW."jalali_day" <= 30 THEN 1 ELSE 0 END WHEN NEW."jalali_month" = 12 THEN CASE WHEN NEW."jalali_day" <= 29 OR (NEW."jalali_day" = 30 AND ((NEW."jalali_year" % 33) IN (1,5,9,13,17,22,26,30))) THEN 1 ELSE 0 END ELSE 0 END ELSE 0 END) = 1) BEGIN SELECT RAISE(ABORT, 'INVALID_JALALI_DATE'); END

========== fx_rates ==========

--- trg_fx_jalali_identity_insert_complete ---
CREATE TRIGGER "trg_fx_jalali_identity_insert_complete" BEFORE INSERT ON "fx_rates" WHEN (NEW.jalali_year IS NULL AND (NEW.jalali_month IS NOT NULL OR NEW.jalali_day IS NOT NULL)) OR (NEW.jalali_month IS NULL AND (NEW.jalali_year IS NOT NULL OR NEW.jalali_day IS NOT NULL)) OR (NEW.jalali_day IS NULL AND (NEW.jalali_year IS NOT NULL OR NEW.jalali_month IS NOT NULL)) BEGIN SELECT RAISE(ABORT, 'JALALI_IDENTITY_INCOMPLETE'); END

--- trg_fx_jalali_identity_update_complete ---
CREATE TRIGGER "trg_fx_jalali_identity_update_complete" BEFORE UPDATE ON "fx_rates" WHEN (NEW.jalali_year IS NULL AND (NEW.jalali_month IS NOT NULL OR NEW.jalali_day IS NOT NULL)) OR (NEW.jalali_month IS NULL AND (NEW.jalali_year IS NOT NULL OR NEW.jalali_day IS NOT NULL)) OR (NEW.jalali_day IS NULL AND (NEW.jalali_year IS NOT NULL OR NEW.jalali_month IS NOT NULL)) BEGIN SELECT RAISE(ABORT, 'JALALI_IDENTITY_INCOMPLETE'); END

--- trg_fx_jalali_valid_insert ---
CREATE TRIGGER "trg_fx_jalali_valid_insert" BEFORE INSERT ON "fx_rates" WHEN NOT (NEW."jalali_year" IS NULL AND NEW."jalali_month" IS NULL AND NEW."jalali_day" IS NULL) AND NOT ((CASE WHEN typeof(NEW."jalali_year") = 'integer' AND NEW."jalali_year" BETWEEN 1 AND 9377 AND typeof(NEW."jalali_month") = 'integer' AND NEW."jalali_month" BETWEEN 1 AND 12 AND typeof(NEW."jalali_day") = 'integer' AND NEW."jalali_day" BETWEEN 1 AND 31 THEN CASE WHEN NEW."jalali_month" BETWEEN 1 AND 6 THEN 1 WHEN NEW."jalali_month" BETWEEN 7 AND 11 THEN CASE WHEN NEW."jalali_day" <= 30 THEN 1 ELSE 0 END WHEN NEW."jalali_month" = 12 THEN CASE WHEN NEW."jalali_day" <= 29 OR (NEW."jalali_day" = 30 AND ((NEW."jalali_year" % 33) IN (1,5,9,13,17,22,26,30))) THEN 1 ELSE 0 END ELSE 0 END ELSE 0 END) = 1) BEGIN SELECT RAISE(ABORT, 'INVALID_JALALI_DATE'); END

--- trg_fx_jalali_valid_update ---
CREATE TRIGGER "trg_fx_jalali_valid_update" BEFORE UPDATE ON "fx_rates" WHEN NOT (NEW."jalali_year" IS NULL AND NEW."jalali_month" IS NULL AND NEW."jalali_day" IS NULL) AND NOT ((CASE WHEN typeof(NEW."jalali_year") = 'integer' AND NEW."jalali_year" BETWEEN 1 AND 9377 AND typeof(NEW."jalali_month") = 'integer' AND NEW."jalali_month" BETWEEN 1 AND 12 AND typeof(NEW."jalali_day") = 'integer' AND NEW."jalali_day" BETWEEN 1 AND 31 THEN CASE WHEN NEW."jalali_month" BETWEEN 1 AND 6 THEN 1 WHEN NEW."jalali_month" BETWEEN 7 AND 11 THEN CASE WHEN NEW."jalali_day" <= 30 THEN 1 ELSE 0 END WHEN NEW."jalali_month" = 12 THEN CASE WHEN NEW."jalali_day" <= 29 OR (NEW."jalali_day" = 30 AND ((NEW."jalali_year" % 33) IN (1,5,9,13,17,22,26,30))) THEN 1 ELSE 0 END ELSE 0 END ELSE 0 END) = 1) BEGIN SELECT RAISE(ABORT, 'INVALID_JALALI_DATE'); END