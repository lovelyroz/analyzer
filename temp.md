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


(analyzer) PS D:\winprojects\analyzer> Write-Host "`n===== SQLITE FUNCTION REGISTRATION ====="
>> Select-String -Path .\src\core\database.py,.\src\migrations\runner.py `
>>   -Pattern "create_function|sqlite_jalali_date_valid|event.listen|connect" `
>>   -Context 3,5
>>
>> Write-Host "`n===== INSTALLED TRIGGER DEFINITIONS ====="
>> @'
>> import sqlite3
>>
>> db = sqlite3.connect("tehran_stock.db")
>>
>> for table in ("market_daily", "fx_rates"):
>>     print(f"\n===== {table} =====")
>>     rows = db.execute("""
>>         SELECT name, sql FROM sqlite_master
>>         WHERE type='trigger' AND tbl_name=?
>>           AND name LIKE '%jalali%'
>>         ORDER BY name
>>     """, (table,)).fetchall()
>>
>>     for name, sql in rows:
>>         print(f"\n--- {name} ---")
>>         print(sql)
>>
>> db.close()
>> '@ | .\.venv\Scripts\python.exe -

===== SQLITE FUNCTION REGISTRATION =====

  src\core\database.py:6:
  src\core\database.py:7:engine = create_engine(
  src\core\database.py:8:    DATABASE_URL,
> src\core\database.py:9:    connect_args={"check_same_thread": False}
  src\core\database.py:10:)
  src\core\database.py:11:
  src\core\database.py:12:# فعال‌سازی کلیدهای خارجی در SQLite
> src\core\database.py:13:@event.listens_for(engine, "connect")
> src\core\database.py:14:def set_sqlite_pragma(dbapi_connection, connection_record):
> src\core\database.py:15:    cursor = dbapi_connection.cursor()
  src\core\database.py:16:    cursor.execute("PRAGMA foreign_keys=ON")
  src\core\database.py:17:    cursor.close()
  src\core\database.py:18:
  src\core\database.py:19:SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
  src\core\database.py:20:Base = declarative_base()
  src\migrations\runner.py:5:from typing import Callable, Iterable
  src\migrations\runner.py:6:
  src\migrations\runner.py:7:from sqlalchemy import DateTime, bindparam, inspect, text
> src\migrations\runner.py:8:from sqlalchemy.engine import Connection, Engine
  src\migrations\runner.py:9:
  src\migrations\runner.py:10:from src.core.database import Base
  src\migrations\runner.py:11:
  src\migrations\runner.py:12:# Import all models before metadata-based bootstrap or table creation.
  src\migrations\runner.py:13:from src.models.audit import IngestionRun  # noqa: F401
  src\migrations\runner.py:47:    version: int
  src\migrations\runner.py:48:    name: str
  src\migrations\runner.py:49:    apply: Callable[[Engine], None] | None = None
> src\migrations\runner.py:50:    apply_connection: Callable[[Connection], None] | None = None
  src\migrations\runner.py:51:    sqlite_foreign_keys_off: bool = False
  src\migrations\runner.py:52:
  src\migrations\runner.py:53:
  src\migrations\runner.py:54:MIGRATION_TABLE = "schema_migrations"
  src\migrations\runner.py:55:
  src\migrations\runner.py:66:
  src\migrations\runner.py:67:
  src\migrations\runner.py:68:def _ensure_migration_table(engine: Engine) -> None:
> src\migrations\runner.py:69:    with engine.begin() as connection:
> src\migrations\runner.py:70:        connection.execute(text(
  src\migrations\runner.py:71:            "CREATE TABLE IF NOT EXISTS schema_migrations ("
  src\migrations\runner.py:72:            "version INTEGER PRIMARY KEY, "
  src\migrations\runner.py:73:            "name VARCHAR(200) NOT NULL, "
  src\migrations\runner.py:74:            "applied_at DATETIME NOT NULL)"
  src\migrations\runner.py:75:        ))
  src\migrations\runner.py:112:        return
  src\migrations\runner.py:113:    columns = {column["name"] for column in inspect(engine).get_columns(table_name)}
  src\migrations\runner.py:114:    if column_name not in columns:
> src\migrations\runner.py:115:        with engine.begin() as connection:
> src\migrations\runner.py:116:            connection.execute(text(f"ALTER TABLE {table_name} ADD COLUMN {column_name}
{definition}"))
  src\migrations\runner.py:117:
  src\migrations\runner.py:118:
  src\migrations\runner.py:119:def _apply_mapping_and_derived_schema(engine: Engine) -> None:
  src\migrations\runner.py:120:    _add_column_if_missing(engine, "financial_metrics", "statement_type", "VARCHAR(30)")
  src\migrations\runner.py:121:    _add_column_if_missing(engine, "financial_metrics", "parent_metric_id", "INTEGER")
  src\migrations\runner.py:139:
  src\migrations\runner.py:140:
  src\migrations\runner.py:141:def _apply_report_current_version_index(engine: Engine) -> None:
> src\migrations\runner.py:142:    with engine.connect() as connection:
> src\migrations\runner.py:143:        duplicate_count = connection.execute(text(
  src\migrations\runner.py:144:            "SELECT COUNT(*) FROM ("
  src\migrations\runner.py:145:            "SELECT report_id FROM report_versions "
  src\migrations\runner.py:146:            "WHERE is_current_version = 1 "
  src\migrations\runner.py:147:            "GROUP BY report_id HAVING COUNT(*) > 1"
  src\migrations\runner.py:148:            ")"
  src\migrations\runner.py:153:            "existing data contains multiple current versions. Resolve the data
explicitly before migration 4."
  src\migrations\runner.py:154:        )
  src\migrations\runner.py:155:
> src\migrations\runner.py:156:    with engine.begin() as connection:
> src\migrations\runner.py:157:        connection.execute(text(
  src\migrations\runner.py:158:            "CREATE UNIQUE INDEX IF NOT EXISTS uq_report_current_version "
  src\migrations\runner.py:159:            "ON report_versions(report_id) WHERE is_current_version = 1"
  src\migrations\runner.py:160:        ))
  src\migrations\runner.py:161:
  src\migrations\runner.py:162:
  src\migrations\runner.py:191:
  src\migrations\runner.py:192:def _apply_remove_forecast_output_persistence(engine: Engine) -> None:
  src\migrations\runner.py:193:    """CHANGE-008: remove output storage while preserving input-side schema."""
> src\migrations\runner.py:194:    with engine.begin() as connection:
> src\migrations\runner.py:195:        connection.execute(text("DROP TABLE IF EXISTS forecast_input_refs"))
> src\migrations\runner.py:196:        connection.execute(text("DROP TABLE IF EXISTS forecast_versions"))
  src\migrations\runner.py:197:
  src\migrations\runner.py:198:
  src\migrations\runner.py:199:_FORECAST_OUTPUT_TABLES = frozenset({
  src\migrations\runner.py:200:    "forecast_input_refs",
  src\migrations\runner.py:201:    "forecast_versions",
  src\migrations\runner.py:206:    return '"' + identifier.replace('"', '""') + '"'
  src\migrations\runner.py:207:
  src\migrations\runner.py:208:
> src\migrations\runner.py:209:def _sqlite_statement_table_accesses(connection, statement: str) -> tuple[set[str],
set[str]]:
  src\migrations\runner.py:210:    """Return tables read and written while SQLite compiles a statement."""
> src\migrations\runner.py:211:    dbapi_connection = connection.connection.driver_connection
  src\migrations\runner.py:212:    tables_read: set[str] = set()
  src\migrations\runner.py:213:    tables_written: set[str] = set()
  src\migrations\runner.py:214:
  src\migrations\runner.py:215:    def _authorize(action, arg1, _arg2, _database, _source):
  src\migrations\runner.py:216:        if not arg1:
  src\migrations\runner.py:225:            tables_written.add(arg1)
  src\migrations\runner.py:226:        return sqlite3.SQLITE_OK
  src\migrations\runner.py:227:
> src\migrations\runner.py:228:    dbapi_connection.set_authorizer(_authorize)
  src\migrations\runner.py:229:    try:
> src\migrations\runner.py:230:        cursor = dbapi_connection.cursor()
  src\migrations\runner.py:231:        try:
  src\migrations\runner.py:232:            cursor.execute("EXPLAIN " + statement).fetchall()
  src\migrations\runner.py:233:        finally:
  src\migrations\runner.py:234:            cursor.close()
  src\migrations\runner.py:235:    finally:
> src\migrations\runner.py:236:        dbapi_connection.set_authorizer(None)
  src\migrations\runner.py:237:    return tables_read, tables_written
  src\migrations\runner.py:238:
  src\migrations\runner.py:239:
> src\migrations\runner.py:240:def _sqlite_view_and_trigger_dependencies(connection) -> None:
  src\migrations\runner.py:241:    """Fail closed when a view or trigger depends on a Forecast output table."""
> src\migrations\runner.py:242:    inspector = inspect(connection)
  src\migrations\runner.py:243:    for view_name in inspector.get_view_names():
  src\migrations\runner.py:244:        definition = inspector.get_view_definition(view_name)
  src\migrations\runner.py:245:        if definition is None:
  src\migrations\runner.py:246:            raise RuntimeError(
  src\migrations\runner.py:247:                "FORECAST_OUTPUT_DROP_UNKNOWN_VIEW: "
  src\migrations\runner.py:249:            )
  src\migrations\runner.py:250:        try:
  src\migrations\runner.py:251:            reads, _writes = _sqlite_statement_table_accesses(
> src\migrations\runner.py:252:                connection,
  src\migrations\runner.py:253:                f"SELECT * FROM {_quote_sqlite_identifier(view_name)}",
  src\migrations\runner.py:254:            )
  src\migrations\runner.py:255:        except Exception as exc:
  src\migrations\runner.py:256:            raise RuntimeError(
  src\migrations\runner.py:257:                "FORECAST_OUTPUT_DROP_VIEW_INSPECTION_FAILED: "
  src\migrations\runner.py:265:                "no Forecast table was dropped."
  src\migrations\runner.py:266:            )
  src\migrations\runner.py:267:
> src\migrations\runner.py:268:    triggers = connection.exec_driver_sql(
  src\migrations\runner.py:269:        "SELECT name, tbl_name FROM sqlite_master "
  src\migrations\runner.py:270:        "WHERE type = 'trigger' AND name NOT LIKE 'sqlite_%'"
  src\migrations\runner.py:271:    ).mappings().all()
  src\migrations\runner.py:272:    tables = set(inspector.get_table_names())
  src\migrations\runner.py:273:    for trigger in triggers:
  src\migrations\runner.py:310:            )
  src\migrations\runner.py:311:        try:
  src\migrations\runner.py:312:            accesses = [
> src\migrations\runner.py:313:                _sqlite_statement_table_accesses(connection, statement)
  src\migrations\runner.py:314:                for statement in statements
  src\migrations\runner.py:315:            ]
  src\migrations\runner.py:316:            reads = set().union(*(item[0] for item in accesses))
  src\migrations\runner.py:317:            writes = set().union(*(item[1] for item in accesses))
  src\migrations\runner.py:318:        except Exception as exc:
  src\migrations\runner.py:342:            )
  src\migrations\runner.py:343:        return
  src\migrations\runner.py:344:
> src\migrations\runner.py:345:    with engine.connect() as connection:
  src\migrations\runner.py:346:        # Take a write reservation before dependency inspection. The checks and
  src\migrations\runner.py:347:        # both DDL statements then share one transaction; any failure rolls back.
> src\migrations\runner.py:348:        connection.exec_driver_sql("BEGIN IMMEDIATE")
  src\migrations\runner.py:349:        try:
> src\migrations\runner.py:350:            tables = set(inspect(connection).get_table_names())
  src\migrations\runner.py:351:            present = tables & _FORECAST_OUTPUT_TABLES
  src\migrations\runner.py:352:            if not present:
> src\migrations\runner.py:353:                connection.commit()
  src\migrations\runner.py:354:                return
  src\migrations\runner.py:355:
> src\migrations\runner.py:356:            inspector = inspect(connection)
  src\migrations\runner.py:357:            try:
  src\migrations\runner.py:358:                for table_name in sorted(tables):
  src\migrations\runner.py:359:                    for foreign_key in inspector.get_foreign_keys(table_name):
  src\migrations\runner.py:360:                        referred_table = foreign_key.get("referred_table")
  src\migrations\runner.py:361:                        if not referred_table:
  src\migrations\runner.py:372:                                f"table {table_name!r} references {referred_table!r}; "
  src\migrations\runner.py:373:                                "no Forecast table was dropped."
  src\migrations\runner.py:374:                            )
> src\migrations\runner.py:375:                _sqlite_view_and_trigger_dependencies(connection)
  src\migrations\runner.py:376:            except RuntimeError:
  src\migrations\runner.py:377:                raise
  src\migrations\runner.py:378:            except Exception as exc:
  src\migrations\runner.py:379:                raise RuntimeError(
  src\migrations\runner.py:380:                    "FORECAST_OUTPUT_DROP_DEPENDENCY_INSPECTION_FAILED: "
  src\migrations\runner.py:383:                ) from exc
  src\migrations\runner.py:384:
  src\migrations\runner.py:385:            # Child first: forecast_input_refs references forecast_versions.
> src\migrations\runner.py:386:            connection.exec_driver_sql(
  src\migrations\runner.py:387:                'DROP TABLE IF EXISTS "forecast_input_refs"'
  src\migrations\runner.py:388:            )
> src\migrations\runner.py:389:            connection.exec_driver_sql(
  src\migrations\runner.py:390:                'DROP TABLE IF EXISTS "forecast_versions"'
  src\migrations\runner.py:391:            )
> src\migrations\runner.py:392:            connection.commit()
  src\migrations\runner.py:393:        except Exception:
> src\migrations\runner.py:394:            connection.rollback()
  src\migrations\runner.py:395:            raise
  src\migrations\runner.py:396:
  src\migrations\runner.py:397:
  src\migrations\runner.py:398:def _apply_canonical_jalali_excel_schema(engine: Engine) -> None:
  src\migrations\runner.py:399:    """CHANGE-009: additive canonical write store; never reinterpret legacy dates.
  src\migrations\runner.py:402:    migration. The runner checks that history before invoking this migration.
  src\migrations\runner.py:403:    """
  src\migrations\runner.py:404:    if "companies" in set(inspect(engine).get_table_names()):
> src\migrations\runner.py:405:        with engine.connect() as connection:
> src\migrations\runner.py:406:            duplicate_tickers = connection.execute(text(
  src\migrations\runner.py:407:                "SELECT COUNT(*) FROM (SELECT ticker FROM companies GROUP BY ticker
HAVING COUNT(*) > 1)"
  src\migrations\runner.py:408:            )).scalar_one()
> src\migrations\runner.py:409:            duplicate_symbols = connection.execute(text(
  src\migrations\runner.py:410:                "SELECT COUNT(*) FROM (SELECT codal_symbol FROM companies WHERE
codal_symbol IS NOT NULL GROUP BY codal_symbol HAVING COUNT(*) > 1)"
  src\migrations\runner.py:411:            )).scalar_one()
  src\migrations\runner.py:412:        if duplicate_tickers or duplicate_symbols:
  src\migrations\runner.py:413:            raise RuntimeError(
  src\migrations\runner.py:414:                "Cannot enforce unique company symbols: duplicate legacy values require
explicit resolution."
  src\migrations\runner.py:415:            )
> src\migrations\runner.py:416:        with engine.begin() as connection:
> src\migrations\runner.py:417:            connection.execute(text(
  src\migrations\runner.py:418:                "CREATE UNIQUE INDEX IF NOT EXISTS uq_company_ticker ON
companies(ticker)"
  src\migrations\runner.py:419:            ))
> src\migrations\runner.py:420:            connection.execute(text(
  src\migrations\runner.py:421:                "CREATE UNIQUE INDEX IF NOT EXISTS uq_company_codal_symbol "
  src\migrations\runner.py:422:                "ON companies(codal_symbol) WHERE codal_symbol IS NOT NULL"
  src\migrations\runner.py:423:            ))
> src\migrations\runner.py:424:    with engine.begin() as connection:
> src\migrations\runner.py:425:        connection.execute(text(
  src\migrations\runner.py:426:            "CREATE TABLE IF NOT EXISTS canonical_approvals ("
  src\migrations\runner.py:427:            "approval_id INTEGER PRIMARY KEY, approval_ref VARCHAR(200) NOT NULL
UNIQUE, "
  src\migrations\runner.py:428:            "approval_kind VARCHAR(40) NOT NULL, external_identity VARCHAR(200) NOT
NULL, "
  src\migrations\runner.py:429:            "is_active BOOLEAN NOT NULL DEFAULT 1, "
  src\migrations\runner.py:430:            "CONSTRAINT uq_canonical_approval_identity UNIQUE(approval_kind,
external_identity, approval_ref))"
  src\migrations\runner.py:440:    Base.metadata.create_all(bind=engine, tables=[Base.metadata.tables[name] for name
in tables])
  src\migrations\runner.py:441:
  src\migrations\runner.py:442:
> src\migrations\runner.py:443:def _sqlite_rebuild_rate_type_check(connection, table_name: str) -> None:
  src\migrations\runner.py:444:    """Rebuild one FX table without discarding rows or caller-created objects."""
> src\migrations\runner.py:445:    row = connection.execute(text(
  src\migrations\runner.py:446:        "SELECT sql FROM sqlite_master WHERE type='table' AND name=:name"
  src\migrations\runner.py:447:    ), {"name": table_name}).first()
  src\migrations\runner.py:448:    if row is None or not row[0] or "EXCHANGE_CENTER" in row[0]:
  src\migrations\runner.py:449:        return
  src\migrations\runner.py:450:    if table_name not in {"fx_rates", "fx_conversion_rules"}:
  src\migrations\runner.py:451:        raise RuntimeError("Migration 10 encountered an unsupported FX table.")
> src\migrations\runner.py:452:    references = connection.execute(text(
  src\migrations\runner.py:453:        "SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%'
AND name != :name"
  src\migrations\runner.py:454:    ), {"name": table_name}).scalars().all()
  src\migrations\runner.py:455:    for ref_table in references:
  src\migrations\runner.py:456:        escaped = ref_table.replace('"', '""')
  src\migrations\runner.py:457:        if any(str(item[2]).lower() == table_name.lower()
> src\migrations\runner.py:458:               for item in connection.exec_driver_sql(f'PRAGMA
foreign_key_list("{escaped}")').all()):
  src\migrations\runner.py:459:            raise RuntimeError(f"Migration 10 cannot rebuild {table_name}: another
table references it.")
  src\migrations\runner.py:460:
  src\migrations\runner.py:461:    temp_name = f"{table_name}__migration10"
> src\migrations\runner.py:462:    occupied = connection.execute(text(
  src\migrations\runner.py:463:        "SELECT 1 FROM sqlite_master WHERE name=:name LIMIT 1"
  src\migrations\runner.py:464:    ), {"name": temp_name}).first()
  src\migrations\runner.py:465:    if occupied:
  src\migrations\runner.py:466:        raise RuntimeError(f"Migration 10 stopped because reserved temporary name
{temp_name} already exists.")
> src\migrations\runner.py:467:    schema_objects = connection.execute(text(
  src\migrations\runner.py:468:        "SELECT sql FROM sqlite_master WHERE tbl_name=:name "
  src\migrations\runner.py:469:        "AND type IN ('index','trigger') AND sql IS NOT NULL ORDER BY type, name"
  src\migrations\runner.py:470:    ), {"name": table_name}).scalars().all()
  src\migrations\runner.py:471:    ddl = re.sub(
  src\migrations\runner.py:472:        rf"^CREATE TABLE\s+{re.escape(table_name)}\b",
  src\migrations\runner.py:481:    )
  src\migrations\runner.py:482:    if "EXCHANGE_CENTER" not in ddl:
  src\migrations\runner.py:483:        raise RuntimeError(f"Migration 10 could not locate the rate_type constraint on
{table_name}.")
> src\migrations\runner.py:484:    connection.exec_driver_sql(ddl)
> src\migrations\runner.py:485:    columns = [item[1] for item in connection.exec_driver_sql(f'PRAGMA
table_info("{table_name}")').all()]
  src\migrations\runner.py:486:    names = ", ".join(f'"{name}"' for name in columns)
> src\migrations\runner.py:487:    connection.exec_driver_sql(f'INSERT INTO "{temp_name}" ({names}) SELECT {names}
FROM "{table_name}"')
> src\migrations\runner.py:488:    connection.exec_driver_sql(f'DROP TABLE "{table_name}"')
> src\migrations\runner.py:489:    connection.exec_driver_sql(f'ALTER TABLE "{temp_name}" RENAME TO "{table_name}"')
  src\migrations\runner.py:490:    for sql in schema_objects:
> src\migrations\runner.py:491:        connection.exec_driver_sql(sql)
  src\migrations\runner.py:492:
  src\migrations\runner.py:493:
  src\migrations\runner.py:494:def _apply_market_fx_approval_scope_schema(engine: Engine) -> None:
  src\migrations\runner.py:495:    """CHANGE-010: EXCHANGE_CENTER, Jalali natural keys, and approval scopes."""
  src\migrations\runner.py:496:    if engine.dialect.name != "sqlite":
  src\migrations\runner.py:500:    if not required.issubset(tables):
  src\migrations\runner.py:501:        raise RuntimeError("Migration 10 requires the completed v9 canonical/Market/FX
schema.")
  src\migrations\runner.py:502:
> src\migrations\runner.py:503:    with engine.begin() as connection:
> src\migrations\runner.py:504:        duplicate_market = connection.execute(text(
  src\migrations\runner.py:505:            "SELECT COUNT(*) FROM (SELECT company_id, jalali_year, jalali_month,
jalali_day "
  src\migrations\runner.py:506:            "FROM market_daily WHERE jalali_year IS NOT NULL AND jalali_month IS NOT
NULL AND jalali_day IS NOT NULL "
  src\migrations\runner.py:507:            "GROUP BY company_id, jalali_year, jalali_month, jalali_day HAVING COUNT(*)
> 1)"
  src\migrations\runner.py:508:        )).scalar_one()
> src\migrations\runner.py:509:        duplicate_fx = connection.execute(text(
  src\migrations\runner.py:510:            "SELECT COUNT(*) FROM (SELECT jalali_year, jalali_month, jalali_day,
currency_from, currency_to, rate_type "
  src\migrations\runner.py:511:            "FROM fx_rates WHERE jalali_year IS NOT NULL AND jalali_month IS NOT NULL
AND jalali_day IS NOT NULL "
  src\migrations\runner.py:512:            "GROUP BY jalali_year, jalali_month, jalali_day, currency_from,
currency_to, rate_type HAVING COUNT(*) > 1)"
  src\migrations\runner.py:513:        )).scalar_one()
  src\migrations\runner.py:514:        if duplicate_market or duplicate_fx:
  src\migrations\runner.py:515:            raise RuntimeError("Cannot enforce Jalali uniqueness: duplicate MarketDaily
or FX natural keys exist.")
  src\migrations\runner.py:516:        for table_name in ("market_daily", "fx_rates"):
> src\migrations\runner.py:517:            partial = connection.execute(text(
  src\migrations\runner.py:518:                f'SELECT COUNT(*) FROM "{table_name}" WHERE '
  src\migrations\runner.py:519:                "(jalali_year IS NOT NULL OR jalali_month IS NOT NULL OR jalali_day IS
NOT NULL) AND "
  src\migrations\runner.py:520:                "(jalali_year IS NULL OR jalali_month IS NULL OR jalali_day IS NULL)"
  src\migrations\runner.py:521:            )).scalar_one()
  src\migrations\runner.py:522:            if partial:
  src\migrations\runner.py:523:                raise RuntimeError(f"Cannot enforce Jalali identity completeness:
partial date exists in {table_name}.")
  src\migrations\runner.py:524:
> src\migrations\runner.py:525:        _sqlite_rebuild_rate_type_check(connection, "fx_rates")
> src\migrations\runner.py:526:        _sqlite_rebuild_rate_type_check(connection, "fx_conversion_rules")
> src\migrations\runner.py:527:        approval_columns = {item["name"] for item in
inspect(connection).get_columns("canonical_approvals")}
  src\migrations\runner.py:528:        if "scope_json" not in approval_columns:
> src\migrations\runner.py:529:            connection.exec_driver_sql("ALTER TABLE canonical_approvals ADD COLUMN
scope_json TEXT NOT NULL DEFAULT '{}'")
> src\migrations\runner.py:530:        provenance_columns = {item["name"] for item in
inspect(connection).get_columns("canonical_fact_provenance")}
  src\migrations\runner.py:531:        if "source_token" not in provenance_columns:
> src\migrations\runner.py:532:            connection.exec_driver_sql("ALTER TABLE canonical_fact_provenance ADD
COLUMN source_token TEXT NULL")
  src\migrations\runner.py:533:
> src\migrations\runner.py:534:        connection.exec_driver_sql(
  src\migrations\runner.py:535:            "CREATE UNIQUE INDEX IF NOT EXISTS uq_market_daily_jalali_identity "
  src\migrations\runner.py:536:            "ON market_daily(company_id, jalali_year, jalali_month, jalali_day) "
  src\migrations\runner.py:537:            "WHERE jalali_year IS NOT NULL AND jalali_month IS NOT NULL AND jalali_day
IS NOT NULL"
  src\migrations\runner.py:538:        )
> src\migrations\runner.py:539:        connection.exec_driver_sql(
  src\migrations\runner.py:540:            "CREATE UNIQUE INDEX IF NOT EXISTS uq_fx_jalali_identity "
  src\migrations\runner.py:541:            "ON fx_rates(jalali_year, jalali_month, jalali_day, currency_from,
currency_to, rate_type) "
  src\migrations\runner.py:542:            "WHERE jalali_year IS NOT NULL AND jalali_month IS NOT NULL AND jalali_day
IS NOT NULL"
  src\migrations\runner.py:543:        )
  src\migrations\runner.py:544:        for table_name, prefix in (("market_daily", "market"), ("fx_rates", "fx")):
  src\migrations\runner.py:545:            for operation in ("INSERT", "UPDATE"):
  src\migrations\runner.py:546:                trigger = f"trg_{prefix}_jalali_identity_{operation.lower()}_complete"
> src\migrations\runner.py:547:                connection.exec_driver_sql(
  src\migrations\runner.py:548:                    f'CREATE TRIGGER IF NOT EXISTS "{trigger}" BEFORE {operation} ON
"{table_name}" '
  src\migrations\runner.py:549:                    "WHEN (NEW.jalali_year IS NULL AND (NEW.jalali_month IS NOT NULL OR
NEW.jalali_day IS NOT NULL)) "
  src\migrations\runner.py:550:                    "OR (NEW.jalali_month IS NULL AND (NEW.jalali_year IS NOT NULL OR
NEW.jalali_day IS NOT NULL)) "
  src\migrations\runner.py:551:                    "OR (NEW.jalali_day IS NULL AND (NEW.jalali_year IS NOT NULL OR
NEW.jalali_month IS NOT NULL)) "
  src\migrations\runner.py:552:                    "BEGIN SELECT RAISE(ABORT, 'JALALI_IDENTITY_INCOMPLETE'); END"
  src\migrations\runner.py:559:        Base.metadata.tables["canonical_share_observations"],
  src\migrations\runner.py:560:        Base.metadata.tables["company_software_lifecycle"],
  src\migrations\runner.py:561:    ])
> src\migrations\runner.py:562:    with engine.begin() as connection:
> src\migrations\runner.py:563:        connection.exec_driver_sql(
  src\migrations\runner.py:564:            "CREATE TRIGGER IF NOT EXISTS trg_company_use_start_immutable "
  src\migrations\runner.py:565:            "BEFORE UPDATE ON company_software_lifecycle "
  src\migrations\runner.py:566:            "WHEN EXISTS (SELECT 1 FROM canonical_share_observations "
  src\migrations\runner.py:567:            "WHERE company_id = OLD.company_id) "
  src\migrations\runner.py:568:            "BEGIN SELECT RAISE(ABORT, 'COMPANY_SOFTWARE_USE_START_LOCKED'); END"
  src\migrations\runner.py:569:        )
> src\migrations\runner.py:570:        connection.exec_driver_sql(
  src\migrations\runner.py:571:            "CREATE TRIGGER IF NOT EXISTS trg_company_use_start_no_delete "
  src\migrations\runner.py:572:            "BEFORE DELETE ON company_software_lifecycle "
  src\migrations\runner.py:573:            "WHEN EXISTS (SELECT 1 FROM canonical_share_observations "
  src\migrations\runner.py:574:            "WHERE company_id = OLD.company_id) "
  src\migrations\runner.py:575:            "BEGIN SELECT RAISE(ABORT, 'COMPANY_SOFTWARE_USE_START_LOCKED'); END"
  src\migrations\runner.py:576:        )
  src\migrations\runner.py:577:        for operation in ("UPDATE", "DELETE"):
> src\migrations\runner.py:578:            connection.exec_driver_sql(
  src\migrations\runner.py:579:                f"CREATE TRIGGER IF NOT EXISTS
trg_share_observations_no_{operation.lower()} "
  src\migrations\runner.py:580:                f"BEFORE {operation} ON canonical_share_observations "
  src\migrations\runner.py:581:                "BEGIN SELECT RAISE(ABORT, 'SHARE_OBSERVATIONS_APPEND_ONLY'); END"
  src\migrations\runner.py:582:            )
> src\migrations\runner.py:583:        connection.exec_driver_sql(
  src\migrations\runner.py:584:            "CREATE TRIGGER IF NOT EXISTS trg_share_observation_insert_guard "
  src\migrations\runner.py:585:            "BEFORE INSERT ON canonical_share_observations "
  src\migrations\runner.py:586:            "WHEN NOT EXISTS (SELECT 1 FROM company_software_lifecycle AS lifecycle "
  src\migrations\runner.py:587:            "WHERE lifecycle.company_id = NEW.company_id "
  src\migrations\runner.py:588:            "AND (NEW.effective_jalali_year > lifecycle.software_use_start_jalali_year
OR "
  src\migrations\runner.py:593:            "NEW.effective_jalali_day >= lifecycle.software_use_start_jalali_day))) "
  src\migrations\runner.py:594:            "BEGIN SELECT RAISE(ABORT, 'SHARE_EFFECTIVE_DATE_BEFORE_SOFTWARE_USE'); END"
  src\migrations\runner.py:595:        )
> src\migrations\runner.py:596:        connection.exec_driver_sql(
  src\migrations\runner.py:597:            "CREATE TRIGGER IF NOT EXISTS trg_share_observation_supersedes_guard "
  src\migrations\runner.py:598:            "BEFORE INSERT ON canonical_share_observations "
  src\migrations\runner.py:599:            "WHEN NEW.supersedes_observation_id IS NOT NULL AND ("
  src\migrations\runner.py:600:            "NOT EXISTS (SELECT 1 FROM canonical_share_observations AS previous "
  src\migrations\runner.py:601:            "WHERE previous.share_observation_id = NEW.supersedes_observation_id "
  src\migrations\runner.py:623:              TemplateLayoutNode.__table__, TemplateNodeRange.__table__,
  src\migrations\runner.py:624:              TemplateHeaderBinding.__table__, TemplateHeaderCell.__table__,
  src\migrations\runner.py:625:              TemplateColumnSlot.__table__, TemplateExtractionSpan.__table__]
> src\migrations\runner.py:626:    with engine.begin() as connection:
  src\migrations\runner.py:627:        # sqlite3's legacy transaction mode does not implicitly BEGIN for DDL.
  src\migrations\runner.py:628:        # Start the physical transaction before the first schema statement.
> src\migrations\runner.py:629:        connection.exec_driver_sql("BEGIN IMMEDIATE")
> src\migrations\runner.py:630:        existing = {row[0] for row in connection.exec_driver_sql(
  src\migrations\runner.py:631:            "SELECT name FROM sqlite_master WHERE type='table'").all()}
  src\migrations\runner.py:632:        if "canonical_reports" in existing:
> src\migrations\runner.py:633:            invalid = connection.exec_driver_sql(
  src\migrations\runner.py:634:                "SELECT DISTINCT report_type_id FROM canonical_reports "
  src\migrations\runner.py:635:                "WHERE report_type_id NOT IN ('MONTHLY_ACTIVITY','PERIODIC_FINANCIAL')
LIMIT 1"
  src\migrations\runner.py:636:            ).first()
  src\migrations\runner.py:637:            if invalid:
  src\migrations\runner.py:638:                raise RuntimeError("TEMPLATE_CATALOG_PREFLIGHT_UNSUPPORTED_REPORT_TYPE")
> src\migrations\runner.py:639:        Base.metadata.create_all(bind=connection, tables=tables)
> src\migrations\runner.py:640:        connection.exec_driver_sql(
  src\migrations\runner.py:641:            "INSERT OR IGNORE INTO canonical_report_types(report_type_id,display_name)
VALUES "
  src\migrations\runner.py:642:            "('MONTHLY_ACTIVITY','Monthly activity'),('PERIODIC_FINANCIAL','Periodic
financial')"
  src\migrations\runner.py:643:        )
> src\migrations\runner.py:644:        columns = {row[1] for row in connection.exec_driver_sql(
  src\migrations\runner.py:645:            "PRAGMA table_info(canonical_report_versions)").all()}
  src\migrations\runner.py:646:        if "template_version_id" not in columns:
> src\migrations\runner.py:647:            connection.exec_driver_sql(
  src\migrations\runner.py:648:                "ALTER TABLE canonical_report_versions ADD COLUMN template_version_id
INTEGER "
  src\migrations\runner.py:649:                "REFERENCES company_table_template_version(template_version_id) ON
DELETE RESTRICT"
  src\migrations\runner.py:650:            )
  src\migrations\runner.py:651:        for operation in ("INSERT", "UPDATE"):
> src\migrations\runner.py:652:            connection.exec_driver_sql(
  src\migrations\runner.py:653:                f"CREATE TRIGGER IF NOT EXISTS
trg_canonical_report_type_{operation.lower()} "
  src\migrations\runner.py:654:                f"BEFORE {operation} ON canonical_reports WHEN NOT EXISTS "
  src\migrations\runner.py:655:                "(SELECT 1 FROM canonical_report_types WHERE
report_type_id=NEW.report_type_id) "
  src\migrations\runner.py:656:                "BEGIN SELECT RAISE(ABORT, 'CANONICAL_REPORT_TYPE_UNSUPPORTED'); END"
  src\migrations\runner.py:657:            )
> src\migrations\runner.py:658:        connection.exec_driver_sql(
  src\migrations\runner.py:659:            "CREATE TRIGGER IF NOT EXISTS trg_template_identity_immutable "
  src\migrations\runner.py:660:            "BEFORE UPDATE ON company_table_template BEGIN SELECT
RAISE(ABORT,'TEMPLATE_IDENTITY_IMMUTABLE'); END"
  src\migrations\runner.py:661:        )
> src\migrations\runner.py:662:        connection.exec_driver_sql(
  src\migrations\runner.py:663:            "CREATE TRIGGER IF NOT EXISTS trg_template_identity_delete_guard "
  src\migrations\runner.py:664:            "BEFORE DELETE ON company_table_template BEGIN SELECT
RAISE(ABORT,'TEMPLATE_IDENTITY_IMMUTABLE'); END"
  src\migrations\runner.py:665:        )
> src\migrations\runner.py:666:        connection.exec_driver_sql(
  src\migrations\runner.py:667:            "CREATE TRIGGER IF NOT EXISTS trg_canonical_report_type_delete_guard "
  src\migrations\runner.py:668:            "BEFORE DELETE ON canonical_report_types BEGIN SELECT
RAISE(ABORT,'CANONICAL_REPORT_TYPE_IMMUTABLE'); END"
  src\migrations\runner.py:669:        )
> src\migrations\runner.py:670:        connection.exec_driver_sql(
  src\migrations\runner.py:671:            "CREATE TRIGGER IF NOT EXISTS trg_canonical_report_type_update_guard "
  src\migrations\runner.py:672:            "BEFORE UPDATE ON canonical_report_types BEGIN SELECT
RAISE(ABORT,'CANONICAL_REPORT_TYPE_IMMUTABLE'); END"
  src\migrations\runner.py:673:        )
> src\migrations\runner.py:674:        connection.exec_driver_sql(
  src\migrations\runner.py:675:            "CREATE TRIGGER IF NOT EXISTS trg_template_version_delete_guard "
  src\migrations\runner.py:676:            "BEFORE DELETE ON company_table_template_version BEGIN SELECT
RAISE(ABORT,'TEMPLATE_VERSION_IMMUTABLE'); END"
  src\migrations\runner.py:677:        )
> src\migrations\runner.py:678:        connection.exec_driver_sql(
  src\migrations\runner.py:679:            "CREATE TRIGGER IF NOT EXISTS trg_template_version_immutable "
  src\migrations\runner.py:680:            "BEFORE UPDATE ON company_table_template_version WHEN "
  src\migrations\runner.py:681:            "OLD.template_id!=NEW.template_id OR OLD.version_number!=NEW.version_number
OR "
  src\migrations\runner.py:682:            "OLD.version_label!=NEW.version_label OR
OLD.source_workbook_sha256!=NEW.source_workbook_sha256 OR "
  src\migrations\runner.py:683:            "OLD.template_sha256!=NEW.template_sha256 OR
OLD.template_schema_version!=NEW.template_schema_version OR "
  src\migrations\runner.py:687:            "(OLD.status='RETIRED' AND (OLD.retired_at IS NOT NEW.retired_at OR
OLD.retired_by IS NOT NEW.retired_by)) "
  src\migrations\runner.py:688:            "BEGIN SELECT RAISE(ABORT,'TEMPLATE_VERSION_IMMUTABLE'); END"
  src\migrations\runner.py:689:        )
> src\migrations\runner.py:690:        connection.exec_driver_sql(
  src\migrations\runner.py:691:            "CREATE TRIGGER IF NOT EXISTS trg_template_version_lifecycle_transition "
  src\migrations\runner.py:692:            "BEFORE UPDATE ON company_table_template_version WHEN NOT "
  src\migrations\runner.py:693:            "((OLD.status='DRAFT' AND NEW.status IN ('APPROVED','RETIRED')) OR "
  src\migrations\runner.py:694:            "(OLD.status='APPROVED' AND NEW.status='RETIRED')) "
  src\migrations\runner.py:695:            "BEGIN SELECT RAISE(ABORT,'TEMPLATE_LIFECYCLE_TRANSITION_INVALID'); END"
  src\migrations\runner.py:696:        )
> src\migrations\runner.py:697:        connection.exec_driver_sql(
  src\migrations\runner.py:698:            "CREATE TRIGGER IF NOT EXISTS trg_template_version_approval_guard "
  src\migrations\runner.py:699:            "BEFORE UPDATE ON company_table_template_version WHEN OLD.status='DRAFT'
AND NEW.status='APPROVED' AND NOT EXISTS ("
  src\migrations\runner.py:700:            "SELECT 1 FROM canonical_approvals a JOIN company_table_template t ON
t.template_id=NEW.template_id "
  src\migrations\runner.py:701:            "JOIN companies c ON c.company_id=t.company_id "
  src\migrations\runner.py:702:            "JOIN canonical_identity_bindings b ON b.internal_id=c.company_id AND
b.identity_kind='company' AND b.is_active=1 "
  src\migrations\runner.py:710:            "AND
lower(json_extract(a.scope_json,'$.template_sha256'))=lower(NEW.template_sha256)) "
  src\migrations\runner.py:711:            "BEGIN SELECT RAISE(ABORT,'TEMPLATE_APPROVAL_INVALID'); END"
  src\migrations\runner.py:712:        )
> src\migrations\runner.py:713:        connection.exec_driver_sql(
  src\migrations\runner.py:714:            "CREATE TRIGGER IF NOT EXISTS trg_template_supersedes_insert_guard "
  src\migrations\runner.py:715:            "BEFORE INSERT ON company_table_template_version WHEN "
  src\migrations\runner.py:716:            "(NOT EXISTS (SELECT 1 FROM company_table_template_version p WHERE
p.template_id=NEW.template_id) AND "
  src\migrations\runner.py:717:            "(NEW.version_number!=1 OR NEW.supersedes_version_id IS NOT NULL)) OR "
  src\migrations\runner.py:718:            "(EXISTS (SELECT 1 FROM company_table_template_version p WHERE
p.template_id=NEW.template_id) AND "
  src\migrations\runner.py:723:            "BEGIN SELECT RAISE(ABORT,'TEMPLATE_SUPERSESSION_INVALID'); END"
  src\migrations\runner.py:724:        )
  src\migrations\runner.py:725:        for operation in ("INSERT", "UPDATE"):
> src\migrations\runner.py:726:            connection.exec_driver_sql(
  src\migrations\runner.py:727:                f"CREATE TRIGGER IF NOT EXISTS
trg_template_node_parent_{operation.lower()} "
  src\migrations\runner.py:728:                f"BEFORE {operation} ON template_layout_node WHEN NEW.parent_node_id IS
NOT NULL AND NOT EXISTS ("
  src\migrations\runner.py:729:                "SELECT 1 FROM template_layout_node p WHERE
p.node_id=NEW.parent_node_id "
  src\migrations\runner.py:730:                "AND p.worksheet_id=NEW.worksheet_id AND
p.template_version_id=NEW.template_version_id "
  src\migrations\runner.py:731:                "AND p.node_kind='TABLE' AND NEW.node_kind='SUBTABLE' "
  src\migrations\runner.py:734:                "BEGIN SELECT RAISE(ABORT,'TEMPLATE_NODE_PARENT_INVALID'); END"
  src\migrations\runner.py:735:            )
  src\migrations\runner.py:736:        for operation in ("INSERT", "UPDATE"):
> src\migrations\runner.py:737:            connection.exec_driver_sql(
  src\migrations\runner.py:738:                f"CREATE TRIGGER IF NOT EXISTS
trg_template_header_binding_{operation.lower()} "
  src\migrations\runner.py:739:                f"BEFORE {operation} ON template_header_binding WHEN
NEW.binding_mode='INHERIT' AND (NOT EXISTS ("
  src\migrations\runner.py:740:                "SELECT 1 FROM template_layout_node n JOIN template_layout_node p "
  src\migrations\runner.py:741:                "ON p.node_id=n.parent_node_id WHERE n.node_id=NEW.node_id "
  src\migrations\runner.py:742:                "AND n.node_kind='SUBTABLE' AND p.node_kind='TABLE' "
  src\migrations\runner.py:750:            ("template_column_slot", "1=1"),
  src\migrations\runner.py:751:        ):
  src\migrations\runner.py:752:            for operation in ("INSERT", "UPDATE"):
> src\migrations\runner.py:753:                connection.exec_driver_sql(
  src\migrations\runner.py:754:                    f"CREATE TRIGGER IF NOT EXISTS
trg_{table}_no_local_inherited_{operation.lower()} "
  src\migrations\runner.py:755:                    f"BEFORE {operation} ON {table} WHEN {condition} AND EXISTS ("
  src\migrations\runner.py:756:                    "SELECT 1 FROM template_header_binding b WHERE
b.node_id=NEW.node_id "
  src\migrations\runner.py:757:                    "AND b.binding_mode='INHERIT') "
  src\migrations\runner.py:758:                    "BEGIN SELECT RAISE(ABORT,'TEMPLATE_HEADER_INHERITANCE_INVALID');
END"
  src\migrations\runner.py:772:                when = f"EXISTS ({predicate})"
  src\migrations\runner.py:773:                if operation == "UPDATE":
  src\migrations\runner.py:774:                    when += f" OR EXISTS ({lookup.replace('NEW.', 'OLD.')})"
> src\migrations\runner.py:775:                connection.exec_driver_sql(
  src\migrations\runner.py:776:                    f"CREATE TRIGGER IF NOT EXISTS
trg_{table}_draft_only_{operation.lower()} "
  src\migrations\runner.py:777:                    f"BEFORE {operation} ON {table} WHEN {when} "
  src\migrations\runner.py:778:                    f"BEGIN SELECT RAISE(ABORT,'TEMPLATE_LAYOUT_IMMUTABLE'); END"
  src\migrations\runner.py:779:                )
  src\migrations\runner.py:780:
  src\migrations\runner.py:783:    """Forward-only guard additions for databases that already applied catalog DDL."""
  src\migrations\runner.py:784:    if engine.dialect.name != "sqlite":
  src\migrations\runner.py:785:        raise RuntimeError("Template catalog migration currently supports SQLite only.")
> src\migrations\runner.py:786:    with engine.begin() as connection:
> src\migrations\runner.py:787:        connection.exec_driver_sql("BEGIN IMMEDIATE")
> src\migrations\runner.py:788:        tables = {row[0] for row in connection.exec_driver_sql(
  src\migrations\runner.py:789:            "SELECT name FROM sqlite_master WHERE type='table'").all()}
  src\migrations\runner.py:790:        required = {"company_table_template_version", "template_layout_node",
"template_node_range",
  src\migrations\runner.py:791:                    "template_header_binding", "template_column_slot",
"template_extraction_span"}
  src\migrations\runner.py:792:        if not required.issubset(tables):
  src\migrations\runner.py:793:            raise RuntimeError("TEMPLATE_CATALOG_SCHEMA_INCOMPLETE")
  src\migrations\runner.py:794:        # Rebuild this trigger in the forward migration so previously applied
  src\migrations\runner.py:795:        # catalog migrations also receive the retired-version audit guard.
> src\migrations\runner.py:796:        connection.exec_driver_sql("DROP TRIGGER IF EXISTS
trg_template_version_immutable")
> src\migrations\runner.py:797:        connection.exec_driver_sql(
  src\migrations\runner.py:798:            "CREATE TRIGGER trg_template_version_immutable BEFORE UPDATE ON
company_table_template_version WHEN "
  src\migrations\runner.py:799:            "OLD.template_id!=NEW.template_id OR OLD.version_number!=NEW.version_number
OR "
  src\migrations\runner.py:800:            "OLD.version_label!=NEW.version_label OR
OLD.source_workbook_sha256!=NEW.source_workbook_sha256 OR "
  src\migrations\runner.py:801:            "OLD.template_sha256!=NEW.template_sha256 OR
OLD.template_schema_version!=NEW.template_schema_version OR "
  src\migrations\runner.py:802:            "OLD.created_at!=NEW.created_at OR OLD.created_by!=NEW.created_by OR "
  src\migrations\runner.py:806:            "BEGIN SELECT RAISE(ABORT,'TEMPLATE_VERSION_IMMUTABLE'); END"
  src\migrations\runner.py:807:        )
  src\migrations\runner.py:808:        for operation in ("INSERT", "UPDATE"):
> src\migrations\runner.py:809:            connection.exec_driver_sql(
  src\migrations\runner.py:810:                f"CREATE TRIGGER IF NOT EXISTS
trg_template_node_parent_{operation.lower()} "
  src\migrations\runner.py:811:                f"BEFORE {operation} ON template_layout_node WHEN NEW.parent_node_id IS
NOT NULL AND NOT EXISTS ("
  src\migrations\runner.py:812:                "SELECT 1 FROM template_layout_node p WHERE
p.node_id=NEW.parent_node_id "
  src\migrations\runner.py:813:                "AND p.worksheet_id=NEW.worksheet_id AND
p.template_version_id=NEW.template_version_id "
  src\migrations\runner.py:814:                "AND p.node_kind='TABLE' AND NEW.node_kind='SUBTABLE' "
  src\migrations\runner.py:816:                "AND NEW.min_column>=p.min_column AND NEW.max_column<=p.max_column) "
  src\migrations\runner.py:817:                "BEGIN SELECT RAISE(ABORT,'TEMPLATE_NODE_PARENT_INVALID'); END"
  src\migrations\runner.py:818:            )
> src\migrations\runner.py:819:            connection.exec_driver_sql(
  src\migrations\runner.py:820:                f"CREATE TRIGGER IF NOT EXISTS
trg_template_header_binding_{operation.lower()} "
  src\migrations\runner.py:821:                f"BEFORE {operation} ON template_header_binding WHEN
NEW.binding_mode='INHERIT' AND (NOT EXISTS ("
  src\migrations\runner.py:822:                "SELECT 1 FROM template_layout_node n JOIN template_layout_node p "
  src\migrations\runner.py:823:                "ON p.node_id=n.parent_node_id WHERE n.node_id=NEW.node_id "
  src\migrations\runner.py:824:                "AND n.node_kind='SUBTABLE' AND p.node_kind='TABLE' AND
NEW.source_node_id=p.node_id) OR "
  src\migrations\runner.py:829:        for table, condition in (("template_node_range", "NEW.range_role='HEADER'"),
  src\migrations\runner.py:830:                                 ("template_column_slot", "1=1")):
  src\migrations\runner.py:831:            for operation in ("INSERT", "UPDATE"):
> src\migrations\runner.py:832:                connection.exec_driver_sql(
  src\migrations\runner.py:833:                    f"CREATE TRIGGER IF NOT EXISTS
trg_{table}_no_local_inherited_{operation.lower()} "
  src\migrations\runner.py:834:                    f"BEFORE {operation} ON {table} WHEN {condition} AND EXISTS ("
  src\migrations\runner.py:835:                    "SELECT 1 FROM template_header_binding b WHERE
b.node_id=NEW.node_id AND b.binding_mode='INHERIT') "
  src\migrations\runner.py:836:                    "BEGIN SELECT RAISE(ABORT,'TEMPLATE_HEADER_INHERITANCE_INVALID');
END"
  src\migrations\runner.py:837:                )
  src\migrations\runner.py:854:            "BEGIN SELECT RAISE(ABORT,'TEMPLATE_SPAN_OVERLAP'); END",
  src\migrations\runner.py:855:        )
  src\migrations\runner.py:856:        for statement in ddl:
> src\migrations\runner.py:857:            connection.exec_driver_sql(statement)
  src\migrations\runner.py:858:        for operation in ("INSERT", "UPDATE"):
> src\migrations\runner.py:859:            connection.exec_driver_sql(
  src\migrations\runner.py:860:                f"CREATE TRIGGER IF NOT EXISTS
trg_template_span_body_{operation.lower()} "
  src\migrations\runner.py:861:                f"BEFORE {operation} ON template_extraction_span WHEN NOT EXISTS ("
  src\migrations\runner.py:862:                "SELECT 1 FROM template_node_range r WHERE r.node_id=NEW.node_id AND
r.range_role='BODY' "
  src\migrations\runner.py:863:                "AND r.min_row<=NEW.start_row AND r.max_row>=NEW.end_row "
  src\migrations\runner.py:864:                "AND r.min_column<=NEW.source_column_index AND
r.max_column>=NEW.source_column_index) "
  src\migrations\runner.py:865:                "BEGIN SELECT RAISE(ABORT,'TEMPLATE_SPAN_BODY_INVALID'); END"
  src\migrations\runner.py:866:            )
> src\migrations\runner.py:867:            connection.exec_driver_sql(
  src\migrations\runner.py:868:                f"CREATE TRIGGER IF NOT EXISTS
trg_template_span_slot_{operation.lower()} "
  src\migrations\runner.py:869:                f"BEFORE {operation} ON template_extraction_span WHEN NOT EXISTS ("
  src\migrations\runner.py:870:                "SELECT 1 FROM template_header_binding b JOIN template_layout_node n ON
n.node_id=b.node_id "
  src\migrations\runner.py:871:                "JOIN template_column_slot c ON c.node_id=CASE WHEN
b.binding_mode='INHERIT' "
  src\migrations\runner.py:872:                "THEN b.source_node_id ELSE b.node_id END "
  src\migrations\runner.py:883:        raise RuntimeError("Template catalog migration currently supports SQLite only.")
  src\migrations\runner.py:884:    required = {"template_layout_node", "template_node_range",
"template_header_binding",
  src\migrations\runner.py:885:                "template_column_slot", "template_extraction_span"}
> src\migrations\runner.py:886:    with engine.begin() as connection:
> src\migrations\runner.py:887:        connection.exec_driver_sql("BEGIN IMMEDIATE")
> src\migrations\runner.py:888:        tables = {row[0] for row in connection.exec_driver_sql(
  src\migrations\runner.py:889:            "SELECT name FROM sqlite_master WHERE type='table'").all()}
  src\migrations\runner.py:890:        if not required.issubset(tables):
  src\migrations\runner.py:891:            raise RuntimeError("TEMPLATE_CATALOG_SCHEMA_INCOMPLETE")
  src\migrations\runner.py:892:
  src\migrations\runner.py:893:        for operation in ("INSERT", "UPDATE"):
  src\migrations\runner.py:894:            exclude = "" if operation == "INSERT" else "AND s.span_id!=OLD.span_id "
> src\migrations\runner.py:895:            connection.exec_driver_sql(
  src\migrations\runner.py:896:                f"CREATE TRIGGER IF NOT EXISTS
trg_template_span_cross_node_{operation.lower()} "
  src\migrations\runner.py:897:                f"BEFORE {operation} ON template_extraction_span WHEN EXISTS ("
  src\migrations\runner.py:898:                "SELECT 1 FROM template_extraction_span s "
  src\migrations\runner.py:899:                "JOIN template_layout_node existing_node ON
existing_node.node_id=s.node_id "
  src\migrations\runner.py:900:                "JOIN template_layout_node new_node ON new_node.node_id=NEW.node_id "
  src\migrations\runner.py:905:                "BEGIN SELECT RAISE(ABORT,'TEMPLATE_SPAN_OWNERSHIP_OVERLAP'); END"
  src\migrations\runner.py:906:            )
  src\migrations\runner.py:907:
> src\migrations\runner.py:908:        connection.exec_driver_sql(
  src\migrations\runner.py:909:            "CREATE TRIGGER IF NOT EXISTS trg_template_body_range_update_guard "
  src\migrations\runner.py:910:            "BEFORE UPDATE ON template_node_range WHEN OLD.range_role='BODY' AND EXISTS
("
  src\migrations\runner.py:911:            "SELECT 1 FROM template_extraction_span s WHERE s.node_id=OLD.node_id AND
NOT ("
  src\migrations\runner.py:912:            "(NEW.range_role='BODY' AND NEW.node_id=s.node_id AND
NEW.min_row<=s.start_row AND NEW.max_row>=s.end_row "
  src\migrations\runner.py:913:            "AND NEW.min_column<=s.source_column_index AND
NEW.max_column>=s.source_column_index) OR EXISTS ("
  src\migrations\runner.py:916:            "AND r.min_column<=s.source_column_index AND
r.max_column>=s.source_column_index))) "
  src\migrations\runner.py:917:            "BEGIN SELECT RAISE(ABORT,'TEMPLATE_SPAN_BODY_INVALID'); END"
  src\migrations\runner.py:918:        )
> src\migrations\runner.py:919:        connection.exec_driver_sql(
  src\migrations\runner.py:920:            "CREATE TRIGGER IF NOT EXISTS trg_template_body_range_delete_guard "
  src\migrations\runner.py:921:            "BEFORE DELETE ON template_node_range WHEN OLD.range_role='BODY' AND EXISTS
("
  src\migrations\runner.py:922:            "SELECT 1 FROM template_extraction_span s WHERE s.node_id=OLD.node_id AND
NOT EXISTS ("
  src\migrations\runner.py:923:            "SELECT 1 FROM template_node_range r WHERE r.range_id!=OLD.range_id AND
r.node_id=s.node_id "
  src\migrations\runner.py:924:            "AND r.range_role='BODY' AND r.min_row<=s.start_row AND
r.max_row>=s.end_row "
  src\migrations\runner.py:934:                        else "EXISTS (SELECT 1 FROM template_column_slot replacement
WHERE replacement.node_id=OLD.node_id "
  src\migrations\runner.py:935:                             "AND
replacement.source_column_index=OLD.source_column_index "
  src\migrations\runner.py:936:                             "AND replacement.column_slot_id!=OLD.column_slot_id)")
> src\migrations\runner.py:937:            connection.exec_driver_sql(
  src\migrations\runner.py:938:                f"CREATE TRIGGER IF NOT EXISTS
trg_template_slot_span_{operation.lower()}_guard "
  src\migrations\runner.py:939:                f"BEFORE {operation} ON template_column_slot WHEN EXISTS ("
  src\migrations\runner.py:940:                "SELECT 1 FROM template_extraction_span s WHERE
s.source_column_index=OLD.source_column_index AND ("
  src\migrations\runner.py:941:                "s.node_id=OLD.node_id OR EXISTS (SELECT 1 FROM template_header_binding
b "
  src\migrations\runner.py:942:                "JOIN template_layout_node child ON child.node_id=b.node_id "
  src\migrations\runner.py:945:                "BEGIN SELECT RAISE(ABORT,'TEMPLATE_SPAN_SLOT_INVALID'); END"
  src\migrations\runner.py:946:            )
  src\migrations\runner.py:947:
> src\migrations\runner.py:948:        connection.exec_driver_sql(
  src\migrations\runner.py:949:            "CREATE TRIGGER IF NOT EXISTS trg_template_header_binding_update_guard "
  src\migrations\runner.py:950:            "BEFORE UPDATE ON template_header_binding WHEN EXISTS ("
  src\migrations\runner.py:951:            "SELECT 1 FROM template_extraction_span s JOIN template_layout_node n ON
n.node_id=NEW.node_id "
  src\migrations\runner.py:952:            "WHERE s.node_id=NEW.node_id AND NOT ("
  src\migrations\runner.py:953:            "(NEW.binding_mode='OWN' AND NEW.source_node_id IS NULL AND EXISTS ("
  src\migrations\runner.py:956:            "SELECT 1 FROM template_column_slot c WHERE c.node_id=NEW.source_node_id
AND c.source_column_index=s.source_column_index)))) "
  src\migrations\runner.py:957:            "BEGIN SELECT RAISE(ABORT,'TEMPLATE_SPAN_SLOT_INVALID'); END"
  src\migrations\runner.py:958:        )
> src\migrations\runner.py:959:        connection.exec_driver_sql(
  src\migrations\runner.py:960:            "CREATE TRIGGER IF NOT EXISTS trg_template_header_binding_delete_guard "
  src\migrations\runner.py:961:            "BEFORE DELETE ON template_header_binding WHEN EXISTS ("
  src\migrations\runner.py:962:            "SELECT 1 FROM template_extraction_span s WHERE s.node_id=OLD.node_id) "
  src\migrations\runner.py:963:            "BEGIN SELECT RAISE(ABORT,'TEMPLATE_SPAN_SLOT_INVALID'); END"
  src\migrations\runner.py:964:        )
  src\migrations\runner.py:968:def _apply_shared_bank_template_scope(engine: Engine) -> None:
  src\migrations\runner.py:969:    """Compatibility entry point for direct migration tests and maintenance callers.
  src\migrations\runner.py:970:
> src\migrations\runner.py:971:    Production MigrationRunner uses the connection-native callback so schema
  src\migrations\runner.py:972:    changes and the migration ledger share one transaction.
  src\migrations\runner.py:973:    """
  src\migrations\runner.py:974:    if engine.dialect.name != "sqlite":
  src\migrations\runner.py:975:        raise RuntimeError("Shared BANK template scope migration supports SQLite only.")
> src\migrations\runner.py:976:    with engine.connect() as connection:
> src\migrations\runner.py:977:        raw_dbapi = connection.connection.driver_connection
  src\migrations\runner.py:978:        original_foreign_keys = int(
  src\migrations\runner.py:979:            raw_dbapi.execute("PRAGMA foreign_keys").fetchone()[0]
  src\migrations\runner.py:980:        )
  src\migrations\runner.py:981:        raw_dbapi.execute("PRAGMA foreign_keys=OFF")
> src\migrations\runner.py:982:        transaction = connection.begin()
  src\migrations\runner.py:983:        try:
> src\migrations\runner.py:984:            connection.exec_driver_sql("BEGIN IMMEDIATE")
> src\migrations\runner.py:985:            _apply_shared_bank_template_scope_connection(connection)
  src\migrations\runner.py:986:            transaction.commit()
  src\migrations\runner.py:987:        except Exception:
  src\migrations\runner.py:988:            if transaction.is_active:
  src\migrations\runner.py:989:                transaction.rollback()
  src\migrations\runner.py:990:            raise
  src\migrations\runner.py:994:            )
  src\migrations\runner.py:995:
  src\migrations\runner.py:996:
> src\migrations\runner.py:997:def _apply_shared_bank_template_scope_connection(connection: Connection) -> None:
  src\migrations\runner.py:998:    """Rebuild the template root inside the migration's outer transaction."""
> src\migrations\runner.py:999:    if connection.dialect.name != "sqlite":
  src\migrations\runner.py:1000:        raise RuntimeError("Shared BANK template scope migration supports SQLite
only.")
  src\migrations\runner.py:1001:
> src\migrations\runner.py:1002:    raw = connection.connection.driver_connection
  src\migrations\runner.py:1003:    cursor = raw.cursor()
  src\migrations\runner.py:1004:    try:
  src\migrations\runner.py:1005:        # Existing databases may contain unrelated historical FK violations.
  src\migrations\runner.py:1006:        # This migration must not introduce additional violations while rebuilding
> src\migrations\runner.py:1007:        # the template root, but it must preserve the connection's FK setting.
  src\migrations\runner.py:1008:        prior_fk_violations = {
  src\migrations\runner.py:1009:            tuple(row) for row in cursor.execute("PRAGMA foreign_key_check").fetchall()
  src\migrations\runner.py:1010:        }
  src\migrations\runner.py:1011:        tables = {row[0] for row in cursor.execute(
  src\migrations\runner.py:1012:            "SELECT name FROM sqlite_master WHERE type='table'").fetchall()}
  src\migrations\runner.py:1242:_JALALI_LEAP_REMAINDERS = "1,5,9,13,17,22,26,30"
  src\migrations\runner.py:1243:
  src\migrations\runner.py:1244:
> src\migrations\runner.py:1245:def _sqlite_jalali_date_valid(year: str, month: str, day: str) -> str:
  src\migrations\runner.py:1246:    """SQLite expression matching jdatetime 6.1.1 date validation."""
  src\migrations\runner.py:1247:    leap = f"(({year} % 33) IN ({_JALALI_LEAP_REMAINDERS}))"
  src\migrations\runner.py:1248:    return (
  src\migrations\runner.py:1249:        "(CASE "
  src\migrations\runner.py:1250:        f"WHEN typeof({year}) = 'integer' AND {year} BETWEEN 1 AND 9377 "
  src\migrations\runner.py:1303:        ("company_software_lifecycle", ("software_use_start_jalali_year",
"software_use_start_jalali_month", "software_use_start_jalali_day"), False),
  src\migrations\runner.py:1304:    )
  src\migrations\runner.py:1305:
> src\migrations\runner.py:1306:    with engine.begin() as connection:
  src\migrations\runner.py:1307:        for source_column in ("normalized_fact_id", "derived_input_fact_id"):
  src\migrations\runner.py:1308:            role = source_column
> src\migrations\runner.py:1309:            duplicates = connection.execute(text(
  src\migrations\runner.py:1310:                "SELECT 1 FROM derived_financial_fact_inputs "
  src\migrations\runner.py:1311:                f"WHERE {source_column} IS NOT NULL GROUP BY derived_fact_id,
{source_column}, input_role "
  src\migrations\runner.py:1312:                "HAVING COUNT(*) > 1 LIMIT 1"
  src\migrations\runner.py:1313:            )).first()
  src\migrations\runner.py:1314:            if duplicates:
  src\migrations\runner.py:1319:
  src\migrations\runner.py:1320:        for table, columns, optional in date_specs:
  src\migrations\runner.py:1321:            year, month, day = columns
> src\migrations\runner.py:1322:            valid = _sqlite_jalali_date_valid(f'"{year}"', f'"{month}"', f'"{day}"')
  src\migrations\runner.py:1323:            if optional:
  src\migrations\runner.py:1324:                incomplete = (
  src\migrations\runner.py:1325:                    f'("{year}" IS NULL OR "{month}" IS NULL OR "{day}" IS NULL) AND '
  src\migrations\runner.py:1326:                    f'NOT ("{year}" IS NULL AND "{month}" IS NULL AND "{day}" IS NULL)'
  src\migrations\runner.py:1327:                )
  src\migrations\runner.py:1329:                where = f'("{year}" IS NOT NULL OR "{month}" IS NOT NULL OR "{day}" IS
NOT NULL) AND {invalid}'
  src\migrations\runner.py:1330:            else:
  src\migrations\runner.py:1331:                where = f"NOT {valid}"
> src\migrations\runner.py:1332:            if connection.execute(text(f'SELECT 1 FROM "{table}" WHERE {where} LIMIT
1')).first():
  src\migrations\runner.py:1333:                raise RuntimeError(
  src\migrations\runner.py:1334:                    f"Migration 12 found invalid or incomplete Jalali date data in
{table}; "
  src\migrations\runner.py:1335:                    "resolve it explicitly before migration; no rows were changed."
  src\migrations\runner.py:1336:                )
  src\migrations\runner.py:1337:
> src\migrations\runner.py:1338:        periods = connection.execute(text(
  src\migrations\runner.py:1339:            "SELECT 1 FROM canonical_financial_periods WHERE "
  src\migrations\runner.py:1340:            "(start_year, start_month, start_day) > (end_year, end_month, end_day)
LIMIT 1"
  src\migrations\runner.py:1341:        )).first()
  src\migrations\runner.py:1342:        if periods:
  src\migrations\runner.py:1343:            raise RuntimeError(
  src\migrations\runner.py:1345:                "no rows were changed."
  src\migrations\runner.py:1346:            )
  src\migrations\runner.py:1347:
> src\migrations\runner.py:1348:        connection.exec_driver_sql(
  src\migrations\runner.py:1349:            "CREATE UNIQUE INDEX IF NOT EXISTS uq_derived_input_normalized_source_role
"
  src\migrations\runner.py:1350:            "ON derived_financial_fact_inputs(derived_fact_id, normalized_fact_id,
input_role) "
  src\migrations\runner.py:1351:            "WHERE normalized_fact_id IS NOT NULL"
  src\migrations\runner.py:1352:        )
> src\migrations\runner.py:1353:        connection.exec_driver_sql(
  src\migrations\runner.py:1354:            "CREATE UNIQUE INDEX IF NOT EXISTS uq_derived_input_derived_source_role "
  src\migrations\runner.py:1355:            "ON derived_financial_fact_inputs(derived_fact_id, derived_input_fact_id,
input_role) "
  src\migrations\runner.py:1356:            "WHERE derived_input_fact_id IS NOT NULL"
  src\migrations\runner.py:1357:        )
  src\migrations\runner.py:1358:
  src\migrations\runner.py:1366:            ("company_software_lifecycle", "software_use_start",
("software_use_start_jalali_year", "software_use_start_jalali_month", "software_use_start_jalali_day")),
  src\migrations\runner.py:1367:        ):
  src\migrations\runner.py:1368:            y, m, d = (f'NEW."{column}"' for column in cols)
> src\migrations\runner.py:1369:            valid = _sqlite_jalali_date_valid(y, m, d)
  src\migrations\runner.py:1370:            trigger_when = f"NOT ({valid})"
  src\migrations\runner.py:1371:            if table in {"market_daily", "fx_rates"}:
  src\migrations\runner.py:1372:                trigger_when = (
  src\migrations\runner.py:1373:                    f"NOT ({y} IS NULL AND {m} IS NULL AND {d} IS NULL) AND NOT
({valid})"
  src\migrations\runner.py:1374:                )
  src\migrations\runner.py:1375:            for operation in ("INSERT", "UPDATE"):
  src\migrations\runner.py:1376:                trigger = f"trg_{prefix}_jalali_valid_{operation.lower()}"
> src\migrations\runner.py:1377:                connection.exec_driver_sql(
  src\migrations\runner.py:1378:                    f'CREATE TRIGGER IF NOT EXISTS "{trigger}" BEFORE {operation} ON
"{table}" '
  src\migrations\runner.py:1379:                    f"WHEN {trigger_when} BEGIN SELECT RAISE(ABORT,
'INVALID_JALALI_DATE'); END"
  src\migrations\runner.py:1380:                )
  src\migrations\runner.py:1381:
> src\migrations\runner.py:1382:        connection.exec_driver_sql(
  src\migrations\runner.py:1383:            "CREATE TRIGGER IF NOT EXISTS trg_canonical_period_date_order_insert "
  src\migrations\runner.py:1384:            "BEFORE INSERT ON canonical_financial_periods WHEN "
  src\migrations\runner.py:1385:            "(NEW.start_year, NEW.start_month, NEW.start_day) > (NEW.end_year,
NEW.end_month, NEW.end_day) "
  src\migrations\runner.py:1386:            "BEGIN SELECT RAISE(ABORT, 'INVALID_JALALI_PERIOD_ORDER'); END"
  src\migrations\runner.py:1387:        )
> src\migrations\runner.py:1388:        connection.exec_driver_sql(
  src\migrations\runner.py:1389:            "CREATE TRIGGER IF NOT EXISTS trg_canonical_period_date_order_update "
  src\migrations\runner.py:1390:            "BEFORE UPDATE ON canonical_financial_periods WHEN "
  src\migrations\runner.py:1391:            "(NEW.start_year, NEW.start_month, NEW.start_day) > (NEW.end_year,
NEW.end_month, NEW.end_day) "
  src\migrations\runner.py:1392:            "BEGIN SELECT RAISE(ABORT, 'INVALID_JALALI_PERIOD_ORDER'); END"
  src\migrations\runner.py:1393:        )
  src\migrations\runner.py:1415:    monetary = "BANK_MONETARY_MILLION_RIAL_TO_RIAL_V1"
  src\migrations\runner.py:1416:    non_monetary = "BANK_NON_MONETARY_NO_SCALE_V1"
  src\migrations\runner.py:1417:    non_monetary_types =
"'PER_SHARE_IRR','PERCENTAGE','SHARES','SHARE_COUNT','COUNT','TRADE_COUNT'"
> src\migrations\runner.py:1418:    with engine.begin() as connection:
  src\migrations\runner.py:1419:        for operation in ("INSERT", "UPDATE"):
  src\migrations\runner.py:1420:            trigger = f"trg_canonical_fact_conversion_policy_{operation.lower()}"
> src\migrations\runner.py:1421:            connection.exec_driver_sql(
  src\migrations\runner.py:1422:                f'CREATE TRIGGER IF NOT EXISTS "{trigger}" BEFORE {operation} '
  src\migrations\runner.py:1423:                "ON canonical_financial_facts WHEN NOT EXISTS ("
  src\migrations\runner.py:1424:                "SELECT 1 FROM financial_metrics m WHERE m.metric_id=NEW.metric_id AND
("
  src\migrations\runner.py:1425:                f"(m.value_type='CURRENCY_IRR' AND
NEW.value_conversion_policy='{monetary}') OR "
  src\migrations\runner.py:1426:                f"(m.value_type IN ({non_monetary_types}) AND
NEW.value_conversion_policy='{non_monetary}'))"
  src\migrations\runner.py:1489:    def normalized_sql(value: str) -> str:
  src\migrations\runner.py:1490:        return " ".join(value.strip().rstrip(";").split()).casefold()
  src\migrations\runner.py:1491:
> src\migrations\runner.py:1492:    with engine.begin() as connection:
  src\migrations\runner.py:1493:        # A pre-existing object with a migration-owned name must be the exact
  src\migrations\runner.py:1494:        # guard this migration owns. IF NOT EXISTS alone would silently accept
  src\migrations\runner.py:1495:        # a stale or hostile trigger and report success with an absent guard.
> src\migrations\runner.py:1496:        existing = dict(connection.execute(text(
  src\migrations\runner.py:1497:            "SELECT name, sql FROM sqlite_master WHERE type='trigger' "
  src\migrations\runner.py:1498:            "AND name LIKE 'trg_f02_%'"
  src\migrations\runner.py:1499:        )).all())
  src\migrations\runner.py:1500:        for name, ddl in expected_triggers.items():
  src\migrations\runner.py:1501:            if name in existing and normalized_sql(existing[name]) !=
normalized_sql(ddl):
  src\migrations\runner.py:1505:                )
  src\migrations\runner.py:1506:
  src\migrations\runner.py:1507:        for table, predicate, code in violations:
> src\migrations\runner.py:1508:            if connection.execute(
  src\migrations\runner.py:1509:                text(f'SELECT 1 FROM "{table}" WHERE {predicate} LIMIT 1')
  src\migrations\runner.py:1510:            ).first():
  src\migrations\runner.py:1511:                raise RuntimeError(
  src\migrations\runner.py:1512:                    f"NULL integrity migration found existing {code} violation in
{table}; "
  src\migrations\runner.py:1513:                    "resolve it explicitly; no rows were changed or guards installed."
  src\migrations\runner.py:1515:
  src\migrations\runner.py:1516:        for name, ddl in expected_triggers.items():
  src\migrations\runner.py:1517:            if name not in existing:
> src\migrations\runner.py:1518:                connection.exec_driver_sql(ddl)
  src\migrations\runner.py:1519:
  src\migrations\runner.py:1520:
> src\migrations\runner.py:1521:def _add_column_if_missing_on_connection(
> src\migrations\runner.py:1522:    connection: Connection, table_name: str, column_name: str, definition: str
  src\migrations\runner.py:1523:) -> None:
> src\migrations\runner.py:1524:    inspector = inspect(connection)
  src\migrations\runner.py:1525:    if table_name not in set(inspector.get_table_names()):
  src\migrations\runner.py:1526:        return
  src\migrations\runner.py:1527:    columns = {column["name"] for column in inspector.get_columns(table_name)}
  src\migrations\runner.py:1528:    if column_name not in columns:
> src\migrations\runner.py:1529:        connection.execute(
  src\migrations\runner.py:1530:            text(f"ALTER TABLE {table_name} ADD COLUMN {column_name} {definition}")
  src\migrations\runner.py:1531:        )
  src\migrations\runner.py:1532:
  src\migrations\runner.py:1533:
> src\migrations\runner.py:1534:def _apply_baseline_connection(connection: Connection) -> None:
  src\migrations\runner.py:1535:    # Keep the v1 bootstrap frozen: canonical tables belong to migration 9.
  src\migrations\runner.py:1536:    canonical_tables = {
  src\migrations\runner.py:1537:        "canonical_approvals", "canonical_identity_bindings", "canonical_reports",
  src\migrations\runner.py:1538:        "canonical_company_fiscal_calendars", "canonical_ingestion_audits",
  src\migrations\runner.py:1539:        "canonical_report_versions", "canonical_financial_periods",
  src\migrations\runner.py:1550:        "feed_profile_market_config", "feed_profile_fx_config",
  src\migrations\runner.py:1551:    }
  src\migrations\runner.py:1552:    Base.metadata.create_all(
> src\migrations\runner.py:1553:        bind=connection,
  src\migrations\runner.py:1554:        tables=[
  src\migrations\runner.py:1555:            table for table in Base.metadata.sorted_tables
  src\migrations\runner.py:1556:            if table.name not in canonical_tables
  src\migrations\runner.py:1557:        ],
  src\migrations\runner.py:1558:    )
  src\migrations\runner.py:1559:
  src\migrations\runner.py:1560:
> src\migrations\runner.py:1561:def _apply_mapping_and_derived_schema_connection(connection: Connection) -> None:
  src\migrations\runner.py:1562:    for table_name, column_name, definition in (
  src\migrations\runner.py:1563:        ("financial_metrics", "statement_type", "VARCHAR(30)"),
  src\migrations\runner.py:1564:        ("financial_metrics", "parent_metric_id", "INTEGER"),
  src\migrations\runner.py:1565:        ("financial_metrics", "sign_convention", "VARCHAR(20) NOT NULL DEFAULT
'NATURAL'"),
  src\migrations\runner.py:1566:        ("financial_metrics", "is_derived", "BOOLEAN NOT NULL DEFAULT 0"),
  src\migrations\runner.py:1567:        ("normalized_financial_facts", "raw_fact_id", "INTEGER"),
  src\migrations\runner.py:1568:        ("normalized_financial_facts", "mapping_decision_id", "INTEGER"),
  src\migrations\runner.py:1569:    ):
> src\migrations\runner.py:1570:        _add_column_if_missing_on_connection(
> src\migrations\runner.py:1571:            connection, table_name, column_name, definition
  src\migrations\runner.py:1572:        )
> src\migrations\runner.py:1573:    Base.metadata.create_all(bind=connection, tables=[
  src\migrations\runner.py:1574:        Base.metadata.tables["mapping_rules"],
  src\migrations\runner.py:1575:        Base.metadata.tables["mapping_decisions"],
  src\migrations\runner.py:1576:        Base.metadata.tables["derived_financial_facts"],
  src\migrations\runner.py:1577:        Base.metadata.tables["derived_financial_fact_inputs"],
  src\migrations\runner.py:1578:    ])
  src\migrations\runner.py:1579:
  src\migrations\runner.py:1580:
> src\migrations\runner.py:1581:def _apply_normalized_provenance_schema_connection(connection: Connection) -> None:
> src\migrations\runner.py:1582:    Base.metadata.create_all(bind=connection, tables=[
  src\migrations\runner.py:1583:        Base.metadata.tables["normalized_financial_fact_inputs"],
  src\migrations\runner.py:1584:    ])
  src\migrations\runner.py:1585:
  src\migrations\runner.py:1586:
> src\migrations\runner.py:1587:def _apply_report_current_version_index_connection(connection: Connection) -> None:
> src\migrations\runner.py:1588:    duplicate_count = connection.execute(text(
  src\migrations\runner.py:1589:        "SELECT COUNT(*) FROM ("
  src\migrations\runner.py:1590:        "SELECT report_id FROM report_versions "
  src\migrations\runner.py:1591:        "WHERE is_current_version = 1 "
  src\migrations\runner.py:1592:        "GROUP BY report_id HAVING COUNT(*) > 1"
  src\migrations\runner.py:1593:        ")"
  src\migrations\runner.py:1597:            "Cannot enforce one current ReportVersion per report: "
  src\migrations\runner.py:1598:            "existing data contains multiple current versions. Resolve the data
explicitly before migration 4."
  src\migrations\runner.py:1599:        )
> src\migrations\runner.py:1600:    connection.execute(text(
  src\migrations\runner.py:1601:        "CREATE UNIQUE INDEX IF NOT EXISTS uq_report_current_version "
  src\migrations\runner.py:1602:        "ON report_versions(report_id) WHERE is_current_version = 1"
  src\migrations\runner.py:1603:    ))
  src\migrations\runner.py:1604:
  src\migrations\runner.py:1605:
> src\migrations\runner.py:1606:def _apply_market_daily_jalali_components_connection(connection: Connection) -> None:
  src\migrations\runner.py:1607:    for column_name in ("jalali_year", "jalali_month", "jalali_day"):
> src\migrations\runner.py:1608:        _add_column_if_missing_on_connection(
> src\migrations\runner.py:1609:            connection, "market_daily", column_name, "INTEGER"
  src\migrations\runner.py:1610:        )
  src\migrations\runner.py:1611:
  src\migrations\runner.py:1612:
> src\migrations\runner.py:1613:def _apply_fx_rates_jalali_components_connection(connection: Connection) -> None:
  src\migrations\runner.py:1614:    for column_name in ("jalali_year", "jalali_month", "jalali_day"):
> src\migrations\runner.py:1615:        _add_column_if_missing_on_connection(
> src\migrations\runner.py:1616:            connection, "fx_rates", column_name, "INTEGER"
  src\migrations\runner.py:1617:        )
  src\migrations\runner.py:1618:
  src\migrations\runner.py:1619:
> src\migrations\runner.py:1620:def _apply_forecast_version_repository_connection(connection: Connection) -> None:
> src\migrations\runner.py:1621:    LegacyForecastBase.metadata.create_all(bind=connection, tables=[
  src\migrations\runner.py:1622:        LegacyForecastBase.metadata.tables["forecast_versions"],
  src\migrations\runner.py:1623:        LegacyForecastBase.metadata.tables["forecast_input_refs"],
  src\migrations\runner.py:1624:    ])
  src\migrations\runner.py:1625:
  src\migrations\runner.py:1626:
> src\migrations\runner.py:1627:def _apply_remove_forecast_output_persistence_connection(connection: Connection) ->
None:
> src\migrations\runner.py:1628:    connection.execute(text("DROP TABLE IF EXISTS forecast_input_refs"))
> src\migrations\runner.py:1629:    connection.execute(text("DROP TABLE IF EXISTS forecast_versions"))
  src\migrations\runner.py:1630:
  src\migrations\runner.py:1631:
> src\migrations\runner.py:1632:def _apply_canonical_share_history_connection(connection: Connection) -> None:
  src\migrations\runner.py:1633:    """CHANGE-011: manual append-only total-share history and use-start date."""
> src\migrations\runner.py:1634:    Base.metadata.create_all(bind=connection, tables=[
  src\migrations\runner.py:1635:        Base.metadata.tables["canonical_share_observations"],
  src\migrations\runner.py:1636:        Base.metadata.tables["company_software_lifecycle"],
  src\migrations\runner.py:1637:    ])
  src\migrations\runner.py:1638:    if True:
> src\migrations\runner.py:1639:        connection.exec_driver_sql(
  src\migrations\runner.py:1640:            "CREATE TRIGGER IF NOT EXISTS trg_company_use_start_immutable "
  src\migrations\runner.py:1641:            "BEFORE UPDATE ON company_software_lifecycle "
  src\migrations\runner.py:1642:            "WHEN EXISTS (SELECT 1 FROM canonical_share_observations "
  src\migrations\runner.py:1643:            "WHERE company_id = OLD.company_id) "
  src\migrations\runner.py:1644:            "BEGIN SELECT RAISE(ABORT, 'COMPANY_SOFTWARE_USE_START_LOCKED'); END"
  src\migrations\runner.py:1645:        )
> src\migrations\runner.py:1646:        connection.exec_driver_sql(
  src\migrations\runner.py:1647:            "CREATE TRIGGER IF NOT EXISTS trg_company_use_start_no_delete "
  src\migrations\runner.py:1648:            "BEFORE DELETE ON company_software_lifecycle "
  src\migrations\runner.py:1649:            "WHEN EXISTS (SELECT 1 FROM canonical_share_observations "
  src\migrations\runner.py:1650:            "WHERE company_id = OLD.company_id) "
  src\migrations\runner.py:1651:            "BEGIN SELECT RAISE(ABORT, 'COMPANY_SOFTWARE_USE_START_LOCKED'); END"
  src\migrations\runner.py:1652:        )
  src\migrations\runner.py:1653:        for operation in ("UPDATE", "DELETE"):
> src\migrations\runner.py:1654:            connection.exec_driver_sql(
  src\migrations\runner.py:1655:                f"CREATE TRIGGER IF NOT EXISTS
trg_share_observations_no_{operation.lower()} "
  src\migrations\runner.py:1656:                f"BEFORE {operation} ON canonical_share_observations "
  src\migrations\runner.py:1657:                "BEGIN SELECT RAISE(ABORT, 'SHARE_OBSERVATIONS_APPEND_ONLY'); END"
  src\migrations\runner.py:1658:            )
> src\migrations\runner.py:1659:        connection.exec_driver_sql(
  src\migrations\runner.py:1660:            "CREATE TRIGGER IF NOT EXISTS trg_share_observation_insert_guard "
  src\migrations\runner.py:1661:            "BEFORE INSERT ON canonical_share_observations "
  src\migrations\runner.py:1662:            "WHEN NOT EXISTS (SELECT 1 FROM company_software_lifecycle AS lifecycle "
  src\migrations\runner.py:1663:            "WHERE lifecycle.company_id = NEW.company_id "
  src\migrations\runner.py:1664:            "AND (NEW.effective_jalali_year > lifecycle.software_use_start_jalali_year
OR "
  src\migrations\runner.py:1669:            "NEW.effective_jalali_day >= lifecycle.software_use_start_jalali_day))) "
  src\migrations\runner.py:1670:            "BEGIN SELECT RAISE(ABORT, 'SHARE_EFFECTIVE_DATE_BEFORE_SOFTWARE_USE');
END"
  src\migrations\runner.py:1671:        )
> src\migrations\runner.py:1672:        connection.exec_driver_sql(
  src\migrations\runner.py:1673:            "CREATE TRIGGER IF NOT EXISTS trg_share_observation_supersedes_guard "
  src\migrations\runner.py:1674:            "BEFORE INSERT ON canonical_share_observations "
  src\migrations\runner.py:1675:            "WHEN NEW.supersedes_observation_id IS NOT NULL AND ("
  src\migrations\runner.py:1676:            "NOT EXISTS (SELECT 1 FROM canonical_share_observations AS previous "
  src\migrations\runner.py:1677:            "WHERE previous.share_observation_id = NEW.supersedes_observation_id "
  src\migrations\runner.py:1684:            "BEGIN SELECT RAISE(ABORT, 'SHARE_SUPERSESSION_IDENTITY_MISMATCH'); END"
  src\migrations\runner.py:1685:        )
  src\migrations\runner.py:1686:
> src\migrations\runner.py:1687:def _apply_template_catalog_guard_hardening_connection(connection: Connection) -> None:
  src\migrations\runner.py:1688:    """Forward-only guard additions for databases that already applied catalog DDL."""
> src\migrations\runner.py:1689:    if connection.dialect.name != "sqlite":
  src\migrations\runner.py:1690:        raise RuntimeError("Template catalog migration currently supports SQLite
only.")
  src\migrations\runner.py:1691:    if True:
> src\migrations\runner.py:1692:        tables = {row[0] for row in connection.exec_driver_sql(
  src\migrations\runner.py:1693:            "SELECT name FROM sqlite_master WHERE type='table'").all()}
  src\migrations\runner.py:1694:        required = {"company_table_template_version", "template_layout_node",
"template_node_range",
  src\migrations\runner.py:1695:                    "template_header_binding", "template_column_slot",
"template_extraction_span"}
  src\migrations\runner.py:1696:        if not required.issubset(tables):
  src\migrations\runner.py:1697:            raise RuntimeError("TEMPLATE_CATALOG_SCHEMA_INCOMPLETE")
  src\migrations\runner.py:1698:        # Rebuild this trigger in the forward migration so previously applied
  src\migrations\runner.py:1699:        # catalog migrations also receive the retired-version audit guard.
> src\migrations\runner.py:1700:        connection.exec_driver_sql("DROP TRIGGER IF EXISTS
trg_template_version_immutable")
> src\migrations\runner.py:1701:        connection.exec_driver_sql(
  src\migrations\runner.py:1702:            "CREATE TRIGGER trg_template_version_immutable BEFORE UPDATE ON
company_table_template_version WHEN "
  src\migrations\runner.py:1703:            "OLD.template_id!=NEW.template_id OR
OLD.version_number!=NEW.version_number OR "
  src\migrations\runner.py:1704:            "OLD.version_label!=NEW.version_label OR
OLD.source_workbook_sha256!=NEW.source_workbook_sha256 OR "
  src\migrations\runner.py:1705:            "OLD.template_sha256!=NEW.template_sha256 OR
OLD.template_schema_version!=NEW.template_schema_version OR "
  src\migrations\runner.py:1706:            "OLD.created_at!=NEW.created_at OR OLD.created_by!=NEW.created_by OR "
  src\migrations\runner.py:1710:            "BEGIN SELECT RAISE(ABORT,'TEMPLATE_VERSION_IMMUTABLE'); END"
  src\migrations\runner.py:1711:        )
  src\migrations\runner.py:1712:        for operation in ("INSERT", "UPDATE"):
> src\migrations\runner.py:1713:            connection.exec_driver_sql(
  src\migrations\runner.py:1714:                f"CREATE TRIGGER IF NOT EXISTS
trg_template_node_parent_{operation.lower()} "
  src\migrations\runner.py:1715:                f"BEFORE {operation} ON template_layout_node WHEN NEW.parent_node_id
IS NOT NULL AND NOT EXISTS ("
  src\migrations\runner.py:1716:                "SELECT 1 FROM template_layout_node p WHERE
p.node_id=NEW.parent_node_id "
  src\migrations\runner.py:1717:                "AND p.worksheet_id=NEW.worksheet_id AND
p.template_version_id=NEW.template_version_id "
  src\migrations\runner.py:1718:                "AND p.node_kind='TABLE' AND NEW.node_kind='SUBTABLE' "
  src\migrations\runner.py:1720:                "AND NEW.min_column>=p.min_column AND NEW.max_column<=p.max_column) "
  src\migrations\runner.py:1721:                "BEGIN SELECT RAISE(ABORT,'TEMPLATE_NODE_PARENT_INVALID'); END"
  src\migrations\runner.py:1722:            )
> src\migrations\runner.py:1723:            connection.exec_driver_sql(
  src\migrations\runner.py:1724:                f"CREATE TRIGGER IF NOT EXISTS
trg_template_header_binding_{operation.lower()} "
  src\migrations\runner.py:1725:                f"BEFORE {operation} ON template_header_binding WHEN
NEW.binding_mode='INHERIT' AND (NOT EXISTS ("
  src\migrations\runner.py:1726:                "SELECT 1 FROM template_layout_node n JOIN template_layout_node p "
  src\migrations\runner.py:1727:                "ON p.node_id=n.parent_node_id WHERE n.node_id=NEW.node_id "
  src\migrations\runner.py:1728:                "AND n.node_kind='SUBTABLE' AND p.node_kind='TABLE' AND
NEW.source_node_id=p.node_id) OR "
  src\migrations\runner.py:1733:        for table, condition in (("template_node_range", "NEW.range_role='HEADER'"),
  src\migrations\runner.py:1734:                                 ("template_column_slot", "1=1")):
  src\migrations\runner.py:1735:            for operation in ("INSERT", "UPDATE"):
> src\migrations\runner.py:1736:                connection.exec_driver_sql(
  src\migrations\runner.py:1737:                    f"CREATE TRIGGER IF NOT EXISTS
trg_{table}_no_local_inherited_{operation.lower()} "
  src\migrations\runner.py:1738:                    f"BEFORE {operation} ON {table} WHEN {condition} AND EXISTS ("
  src\migrations\runner.py:1739:                    "SELECT 1 FROM template_header_binding b WHERE
b.node_id=NEW.node_id AND b.binding_mode='INHERIT') "
  src\migrations\runner.py:1740:                    "BEGIN SELECT RAISE(ABORT,'TEMPLATE_HEADER_INHERITANCE_INVALID');
END"
  src\migrations\runner.py:1741:                )
  src\migrations\runner.py:1758:            "BEGIN SELECT RAISE(ABORT,'TEMPLATE_SPAN_OVERLAP'); END",
  src\migrations\runner.py:1759:        )
  src\migrations\runner.py:1760:        for statement in ddl:
> src\migrations\runner.py:1761:            connection.exec_driver_sql(statement)
  src\migrations\runner.py:1762:        for operation in ("INSERT", "UPDATE"):
> src\migrations\runner.py:1763:            connection.exec_driver_sql(
  src\migrations\runner.py:1764:                f"CREATE TRIGGER IF NOT EXISTS
trg_template_span_body_{operation.lower()} "
  src\migrations\runner.py:1765:                f"BEFORE {operation} ON template_extraction_span WHEN NOT EXISTS ("
  src\migrations\runner.py:1766:                "SELECT 1 FROM template_node_range r WHERE r.node_id=NEW.node_id AND
r.range_role='BODY' "
  src\migrations\runner.py:1767:                "AND r.min_row<=NEW.start_row AND r.max_row>=NEW.end_row "
  src\migrations\runner.py:1768:                "AND r.min_column<=NEW.source_column_index AND
r.max_column>=NEW.source_column_index) "
  src\migrations\runner.py:1769:                "BEGIN SELECT RAISE(ABORT,'TEMPLATE_SPAN_BODY_INVALID'); END"
  src\migrations\runner.py:1770:            )
> src\migrations\runner.py:1771:            connection.exec_driver_sql(
  src\migrations\runner.py:1772:                f"CREATE TRIGGER IF NOT EXISTS
trg_template_span_slot_{operation.lower()} "
  src\migrations\runner.py:1773:                f"BEFORE {operation} ON template_extraction_span WHEN NOT EXISTS ("
  src\migrations\runner.py:1774:                "SELECT 1 FROM template_header_binding b JOIN template_layout_node n
ON n.node_id=b.node_id "
  src\migrations\runner.py:1775:                "JOIN template_column_slot c ON c.node_id=CASE WHEN
b.binding_mode='INHERIT' "
  src\migrations\runner.py:1776:                "THEN b.source_node_id ELSE b.node_id END "
  src\migrations\runner.py:1780:                "BEGIN SELECT RAISE(ABORT,'TEMPLATE_SPAN_SLOT_INVALID'); END"
  src\migrations\runner.py:1781:            )
  src\migrations\runner.py:1782:
> src\migrations\runner.py:1783:def _apply_template_catalog_mutation_hardening_connection(connection: Connection) ->
None:
  src\migrations\runner.py:1784:    """Protect persisted extraction ownership when its ranges or slots change."""
> src\migrations\runner.py:1785:    if connection.dialect.name != "sqlite":
  src\migrations\runner.py:1786:        raise RuntimeError("Template catalog migration currently supports SQLite
only.")
  src\migrations\runner.py:1787:    required = {"template_layout_node", "template_node_range",
"template_header_binding",
  src\migrations\runner.py:1788:                "template_column_slot", "template_extraction_span"}
  src\migrations\runner.py:1789:    if True:
> src\migrations\runner.py:1790:        tables = {row[0] for row in connection.exec_driver_sql(
  src\migrations\runner.py:1791:            "SELECT name FROM sqlite_master WHERE type='table'").all()}
  src\migrations\runner.py:1792:        if not required.issubset(tables):
  src\migrations\runner.py:1793:            raise RuntimeError("TEMPLATE_CATALOG_SCHEMA_INCOMPLETE")
  src\migrations\runner.py:1794:
  src\migrations\runner.py:1795:        for operation in ("INSERT", "UPDATE"):
  src\migrations\runner.py:1796:            exclude = "" if operation == "INSERT" else "AND s.span_id!=OLD.span_id "
> src\migrations\runner.py:1797:            connection.exec_driver_sql(
  src\migrations\runner.py:1798:                f"CREATE TRIGGER IF NOT EXISTS
trg_template_span_cross_node_{operation.lower()} "
  src\migrations\runner.py:1799:                f"BEFORE {operation} ON template_extraction_span WHEN EXISTS ("
  src\migrations\runner.py:1800:                "SELECT 1 FROM template_extraction_span s "
  src\migrations\runner.py:1801:                "JOIN template_layout_node existing_node ON
existing_node.node_id=s.node_id "
  src\migrations\runner.py:1802:                "JOIN template_layout_node new_node ON new_node.node_id=NEW.node_id "
  src\migrations\runner.py:1807:                "BEGIN SELECT RAISE(ABORT,'TEMPLATE_SPAN_OWNERSHIP_OVERLAP'); END"
  src\migrations\runner.py:1808:            )
  src\migrations\runner.py:1809:
> src\migrations\runner.py:1810:        connection.exec_driver_sql(
  src\migrations\runner.py:1811:            "CREATE TRIGGER IF NOT EXISTS trg_template_body_range_update_guard "
  src\migrations\runner.py:1812:            "BEFORE UPDATE ON template_node_range WHEN OLD.range_role='BODY' AND
EXISTS ("
  src\migrations\runner.py:1813:            "SELECT 1 FROM template_extraction_span s WHERE s.node_id=OLD.node_id AND
NOT ("
  src\migrations\runner.py:1814:            "(NEW.range_role='BODY' AND NEW.node_id=s.node_id AND
NEW.min_row<=s.start_row AND NEW.max_row>=s.end_row "
  src\migrations\runner.py:1815:            "AND NEW.min_column<=s.source_column_index AND
NEW.max_column>=s.source_column_index) OR EXISTS ("
  src\migrations\runner.py:1818:            "AND r.min_column<=s.source_column_index AND
r.max_column>=s.source_column_index))) "
  src\migrations\runner.py:1819:            "BEGIN SELECT RAISE(ABORT,'TEMPLATE_SPAN_BODY_INVALID'); END"
  src\migrations\runner.py:1820:        )
> src\migrations\runner.py:1821:        connection.exec_driver_sql(
  src\migrations\runner.py:1822:            "CREATE TRIGGER IF NOT EXISTS trg_template_body_range_delete_guard "
  src\migrations\runner.py:1823:            "BEFORE DELETE ON template_node_range WHEN OLD.range_role='BODY' AND
EXISTS ("
  src\migrations\runner.py:1824:            "SELECT 1 FROM template_extraction_span s WHERE s.node_id=OLD.node_id AND
NOT EXISTS ("
  src\migrations\runner.py:1825:            "SELECT 1 FROM template_node_range r WHERE r.range_id!=OLD.range_id AND
r.node_id=s.node_id "
  src\migrations\runner.py:1826:            "AND r.range_role='BODY' AND r.min_row<=s.start_row AND
r.max_row>=s.end_row "
  src\migrations\runner.py:1836:                        else "EXISTS (SELECT 1 FROM template_column_slot replacement
WHERE replacement.node_id=OLD.node_id "
  src\migrations\runner.py:1837:                             "AND
replacement.source_column_index=OLD.source_column_index "
  src\migrations\runner.py:1838:                             "AND replacement.column_slot_id!=OLD.column_slot_id)")
> src\migrations\runner.py:1839:            connection.exec_driver_sql(
  src\migrations\runner.py:1840:                f"CREATE TRIGGER IF NOT EXISTS
trg_template_slot_span_{operation.lower()}_guard "
  src\migrations\runner.py:1841:                f"BEFORE {operation} ON template_column_slot WHEN EXISTS ("
  src\migrations\runner.py:1842:                "SELECT 1 FROM template_extraction_span s WHERE
s.source_column_index=OLD.source_column_index AND ("
  src\migrations\runner.py:1843:                "s.node_id=OLD.node_id OR EXISTS (SELECT 1 FROM
template_header_binding b "
  src\migrations\runner.py:1844:                "JOIN template_layout_node child ON child.node_id=b.node_id "
  src\migrations\runner.py:1847:                "BEGIN SELECT RAISE(ABORT,'TEMPLATE_SPAN_SLOT_INVALID'); END"
  src\migrations\runner.py:1848:            )
  src\migrations\runner.py:1849:
> src\migrations\runner.py:1850:        connection.exec_driver_sql(
  src\migrations\runner.py:1851:            "CREATE TRIGGER IF NOT EXISTS trg_template_header_binding_update_guard "
  src\migrations\runner.py:1852:            "BEFORE UPDATE ON template_header_binding WHEN EXISTS ("
  src\migrations\runner.py:1853:            "SELECT 1 FROM template_extraction_span s JOIN template_layout_node n ON
n.node_id=NEW.node_id "
  src\migrations\runner.py:1854:            "WHERE s.node_id=NEW.node_id AND NOT ("
  src\migrations\runner.py:1855:            "(NEW.binding_mode='OWN' AND NEW.source_node_id IS NULL AND EXISTS ("
  src\migrations\runner.py:1858:            "SELECT 1 FROM template_column_slot c WHERE c.node_id=NEW.source_node_id
AND c.source_column_index=s.source_column_index)))) "
  src\migrations\runner.py:1859:            "BEGIN SELECT RAISE(ABORT,'TEMPLATE_SPAN_SLOT_INVALID'); END"
  src\migrations\runner.py:1860:        )
> src\migrations\runner.py:1861:        connection.exec_driver_sql(
  src\migrations\runner.py:1862:            "CREATE TRIGGER IF NOT EXISTS trg_template_header_binding_delete_guard "
  src\migrations\runner.py:1863:            "BEFORE DELETE ON template_header_binding WHEN EXISTS ("
  src\migrations\runner.py:1864:            "SELECT 1 FROM template_extraction_span s WHERE s.node_id=OLD.node_id) "
  src\migrations\runner.py:1865:            "BEGIN SELECT RAISE(ABORT,'TEMPLATE_SPAN_SLOT_INVALID'); END"
  src\migrations\runner.py:1866:        )
  src\migrations\runner.py:1867:
> src\migrations\runner.py:1868:def _apply_canonical_jalali_excel_schema_connection(connection: Connection) -> None:
> src\migrations\runner.py:1869:    if "companies" in set(inspect(connection).get_table_names()):
> src\migrations\runner.py:1870:        duplicate_tickers = connection.execute(text(
  src\migrations\runner.py:1871:            "SELECT COUNT(*) FROM (SELECT ticker FROM companies GROUP BY ticker HAVING
COUNT(*) > 1)"
  src\migrations\runner.py:1872:        )).scalar_one()
> src\migrations\runner.py:1873:        duplicate_symbols = connection.execute(text(
  src\migrations\runner.py:1874:            "SELECT COUNT(*) FROM (SELECT codal_symbol FROM companies WHERE
codal_symbol IS NOT NULL GROUP BY codal_symbol HAVING COUNT(*) > 1)"
  src\migrations\runner.py:1875:        )).scalar_one()
  src\migrations\runner.py:1876:        if duplicate_tickers or duplicate_symbols:
  src\migrations\runner.py:1877:            raise RuntimeError("Cannot enforce unique company symbols: duplicate
legacy values require explicit resolution.")
> src\migrations\runner.py:1878:        connection.execute(text("CREATE UNIQUE INDEX IF NOT EXISTS uq_company_ticker
ON companies(ticker)"))
> src\migrations\runner.py:1879:        connection.execute(text("CREATE UNIQUE INDEX IF NOT EXISTS
uq_company_codal_symbol ON companies(codal_symbol) WHERE codal_symbol IS NOT NULL"))
> src\migrations\runner.py:1880:    connection.execute(text(
  src\migrations\runner.py:1881:        "CREATE TABLE IF NOT EXISTS canonical_approvals ("
  src\migrations\runner.py:1882:        "approval_id INTEGER PRIMARY KEY, approval_ref VARCHAR(200) NOT NULL UNIQUE, "
  src\migrations\runner.py:1883:        "approval_kind VARCHAR(40) NOT NULL, external_identity VARCHAR(200) NOT NULL, "
  src\migrations\runner.py:1884:        "is_active BOOLEAN NOT NULL DEFAULT 1, "
  src\migrations\runner.py:1885:        "CONSTRAINT uq_canonical_approval_identity UNIQUE(approval_kind,
external_identity, approval_ref))"
  src\migrations\runner.py:1890:        "canonical_financial_periods", "canonical_dimension_sets",
  src\migrations\runner.py:1891:        "canonical_dimension_members", "canonical_financial_facts",
"canonical_fact_provenance",
  src\migrations\runner.py:1892:    ]
> src\migrations\runner.py:1893:    Base.metadata.create_all(bind=connection, tables=[Base.metadata.tables[name] for
name in tables])
  src\migrations\runner.py:1894:
  src\migrations\runner.py:1895:
> src\migrations\runner.py:1896:def _apply_market_fx_approval_scope_schema_connection(connection: Connection) -> None:
  src\migrations\runner.py:1897:    """CHANGE-010: EXCHANGE_CENTER, Jalali natural keys, and approval scopes."""
> src\migrations\runner.py:1898:    if connection.dialect.name != "sqlite":
  src\migrations\runner.py:1899:        raise RuntimeError("Migration 10 currently supports the repository's SQLite
schema only.")
> src\migrations\runner.py:1900:    tables = set(inspect(connection).get_table_names())
  src\migrations\runner.py:1901:    required = {"market_daily", "fx_rates", "fx_conversion_rules",
"canonical_approvals", "canonical_fact_provenance"}
  src\migrations\runner.py:1902:    if not required.issubset(tables):
  src\migrations\runner.py:1903:        raise RuntimeError("Migration 10 requires the completed v9 canonical/Market/FX
schema.")
  src\migrations\runner.py:1904:
  src\migrations\runner.py:1905:    if True:
> src\migrations\runner.py:1906:        duplicate_market = connection.execute(text(
  src\migrations\runner.py:1907:            "SELECT COUNT(*) FROM (SELECT company_id, jalali_year, jalali_month,
jalali_day "
  src\migrations\runner.py:1908:            "FROM market_daily WHERE jalali_year IS NOT NULL AND jalali_month IS NOT
NULL AND jalali_day IS NOT NULL "
  src\migrations\runner.py:1909:            "GROUP BY company_id, jalali_year, jalali_month, jalali_day HAVING
COUNT(*) > 1)"
  src\migrations\runner.py:1910:        )).scalar_one()
> src\migrations\runner.py:1911:        duplicate_fx = connection.execute(text(
  src\migrations\runner.py:1912:            "SELECT COUNT(*) FROM (SELECT jalali_year, jalali_month, jalali_day,
currency_from, currency_to, rate_type "
  src\migrations\runner.py:1913:            "FROM fx_rates WHERE jalali_year IS NOT NULL AND jalali_month IS NOT NULL
AND jalali_day IS NOT NULL "
  src\migrations\runner.py:1914:            "GROUP BY jalali_year, jalali_month, jalali_day, currency_from,
currency_to, rate_type HAVING COUNT(*) > 1)"
  src\migrations\runner.py:1915:        )).scalar_one()
  src\migrations\runner.py:1916:        if duplicate_market or duplicate_fx:
  src\migrations\runner.py:1917:            raise RuntimeError("Cannot enforce Jalali uniqueness: duplicate
MarketDaily or FX natural keys exist.")
  src\migrations\runner.py:1918:        for table_name in ("market_daily", "fx_rates"):
> src\migrations\runner.py:1919:            partial = connection.execute(text(
  src\migrations\runner.py:1920:                f'SELECT COUNT(*) FROM "{table_name}" WHERE '
  src\migrations\runner.py:1921:                "(jalali_year IS NOT NULL OR jalali_month IS NOT NULL OR jalali_day IS
NOT NULL) AND "
  src\migrations\runner.py:1922:                "(jalali_year IS NULL OR jalali_month IS NULL OR jalali_day IS NULL)"
  src\migrations\runner.py:1923:            )).scalar_one()
  src\migrations\runner.py:1924:            if partial:
  src\migrations\runner.py:1925:                raise RuntimeError(f"Cannot enforce Jalali identity completeness:
partial date exists in {table_name}.")
  src\migrations\runner.py:1926:
> src\migrations\runner.py:1927:        _sqlite_rebuild_rate_type_check(connection, "fx_rates")
> src\migrations\runner.py:1928:        _sqlite_rebuild_rate_type_check(connection, "fx_conversion_rules")
> src\migrations\runner.py:1929:        approval_columns = {item["name"] for item in
inspect(connection).get_columns("canonical_approvals")}
  src\migrations\runner.py:1930:        if "scope_json" not in approval_columns:
> src\migrations\runner.py:1931:            connection.exec_driver_sql("ALTER TABLE canonical_approvals ADD COLUMN
scope_json TEXT NOT NULL DEFAULT '{}'")
> src\migrations\runner.py:1932:        provenance_columns = {item["name"] for item in
inspect(connection).get_columns("canonical_fact_provenance")}
  src\migrations\runner.py:1933:        if "source_token" not in provenance_columns:
> src\migrations\runner.py:1934:            connection.exec_driver_sql("ALTER TABLE canonical_fact_provenance ADD
COLUMN source_token TEXT NULL")
  src\migrations\runner.py:1935:
> src\migrations\runner.py:1936:        connection.exec_driver_sql(
  src\migrations\runner.py:1937:            "CREATE UNIQUE INDEX IF NOT EXISTS uq_market_daily_jalali_identity "
  src\migrations\runner.py:1938:            "ON market_daily(company_id, jalali_year, jalali_month, jalali_day) "
  src\migrations\runner.py:1939:            "WHERE jalali_year IS NOT NULL AND jalali_month IS NOT NULL AND jalali_day
IS NOT NULL"
  src\migrations\runner.py:1940:        )
> src\migrations\runner.py:1941:        connection.exec_driver_sql(
  src\migrations\runner.py:1942:            "CREATE UNIQUE INDEX IF NOT EXISTS uq_fx_jalali_identity "
  src\migrations\runner.py:1943:            "ON fx_rates(jalali_year, jalali_month, jalali_day, currency_from,
currency_to, rate_type) "
  src\migrations\runner.py:1944:            "WHERE jalali_year IS NOT NULL AND jalali_month IS NOT NULL AND jalali_day
IS NOT NULL"
  src\migrations\runner.py:1945:        )
  src\migrations\runner.py:1946:        for table_name, prefix in (("market_daily", "market"), ("fx_rates", "fx")):
  src\migrations\runner.py:1947:            for operation in ("INSERT", "UPDATE"):
  src\migrations\runner.py:1948:                trigger = f"trg_{prefix}_jalali_identity_{operation.lower()}_complete"
> src\migrations\runner.py:1949:                connection.exec_driver_sql(
  src\migrations\runner.py:1950:                    f'CREATE TRIGGER IF NOT EXISTS "{trigger}" BEFORE {operation} ON
"{table_name}" '
  src\migrations\runner.py:1951:                    "WHEN (NEW.jalali_year IS NULL AND (NEW.jalali_month IS NOT NULL
OR NEW.jalali_day IS NOT NULL)) "
  src\migrations\runner.py:1952:                    "OR (NEW.jalali_month IS NULL AND (NEW.jalali_year IS NOT NULL OR
NEW.jalali_day IS NOT NULL)) "
  src\migrations\runner.py:1953:                    "OR (NEW.jalali_day IS NULL AND (NEW.jalali_year IS NOT NULL OR
NEW.jalali_month IS NOT NULL)) "
  src\migrations\runner.py:1954:                    "BEGIN SELECT RAISE(ABORT, 'JALALI_IDENTITY_INCOMPLETE'); END"
  src\migrations\runner.py:1955:                )
  src\migrations\runner.py:1956:
  src\migrations\runner.py:1957:
> src\migrations\runner.py:1958:def _apply_valid_jalali_and_derived_input_guards_connection(connection: Connection) ->
None:
  src\migrations\runner.py:1959:    """CHANGE-012: enforce source-input uniqueness and real Jalali dates in SQLite."""
> src\migrations\runner.py:1960:    if connection.dialect.name != "sqlite":
  src\migrations\runner.py:1961:        raise RuntimeError("Migration 12 currently supports SQLite only.")
  src\migrations\runner.py:1962:
  src\migrations\runner.py:1963:    required = {
  src\migrations\runner.py:1964:        "derived_financial_fact_inputs": {
  src\migrations\runner.py:1965:            "derived_fact_id", "normalized_fact_id", "derived_input_fact_id",
"input_role",
  src\migrations\runner.py:1977:            "software_use_start_jalali_day",
  src\migrations\runner.py:1978:        },
  src\migrations\runner.py:1979:    }
> src\migrations\runner.py:1980:    inspector = inspect(connection)
  src\migrations\runner.py:1981:    tables = set(inspector.get_table_names())
  src\migrations\runner.py:1982:    missing_tables = set(required) - tables
  src\migrations\runner.py:1983:    if missing_tables:
  src\migrations\runner.py:1984:        raise RuntimeError(
  src\migrations\runner.py:1985:            "Migration 12 requires v11 tables; missing: " + ",
".join(sorted(missing_tables))
  src\migrations\runner.py:2004:    if True:
  src\migrations\runner.py:2005:        for source_column in ("normalized_fact_id", "derived_input_fact_id"):
  src\migrations\runner.py:2006:            role = source_column
> src\migrations\runner.py:2007:            duplicates = connection.execute(text(
  src\migrations\runner.py:2008:                "SELECT 1 FROM derived_financial_fact_inputs "
  src\migrations\runner.py:2009:                f"WHERE {source_column} IS NOT NULL GROUP BY derived_fact_id,
{source_column}, input_role "
  src\migrations\runner.py:2010:                "HAVING COUNT(*) > 1 LIMIT 1"
  src\migrations\runner.py:2011:            )).first()
  src\migrations\runner.py:2012:            if duplicates:
  src\migrations\runner.py:2017:
  src\migrations\runner.py:2018:        for table, columns, optional in date_specs:
  src\migrations\runner.py:2019:            year, month, day = columns
> src\migrations\runner.py:2020:            valid = _sqlite_jalali_date_valid(f'"{year}"', f'"{month}"', f'"{day}"')
  src\migrations\runner.py:2021:            if optional:
  src\migrations\runner.py:2022:                incomplete = (
  src\migrations\runner.py:2023:                    f'("{year}" IS NULL OR "{month}" IS NULL OR "{day}" IS NULL) AND '
  src\migrations\runner.py:2024:                    f'NOT ("{year}" IS NULL AND "{month}" IS NULL AND "{day}" IS NULL)'
  src\migrations\runner.py:2025:                )
  src\migrations\runner.py:2027:                where = f'("{year}" IS NOT NULL OR "{month}" IS NOT NULL OR "{day}" IS
NOT NULL) AND {invalid}'
  src\migrations\runner.py:2028:            else:
  src\migrations\runner.py:2029:                where = f"NOT {valid}"
> src\migrations\runner.py:2030:            if connection.execute(text(f'SELECT 1 FROM "{table}" WHERE {where} LIMIT
1')).first():
  src\migrations\runner.py:2031:                raise RuntimeError(
  src\migrations\runner.py:2032:                    f"Migration 12 found invalid or incomplete Jalali date data in
{table}; "
  src\migrations\runner.py:2033:                    "resolve it explicitly before migration; no rows were changed."
  src\migrations\runner.py:2034:                )
  src\migrations\runner.py:2035:
> src\migrations\runner.py:2036:        periods = connection.execute(text(
  src\migrations\runner.py:2037:            "SELECT 1 FROM canonical_financial_periods WHERE "
  src\migrations\runner.py:2038:            "(start_year, start_month, start_day) > (end_year, end_month, end_day)
LIMIT 1"
  src\migrations\runner.py:2039:        )).first()
  src\migrations\runner.py:2040:        if periods:
  src\migrations\runner.py:2041:            raise RuntimeError(
  src\migrations\runner.py:2043:                "no rows were changed."
  src\migrations\runner.py:2044:            )
  src\migrations\runner.py:2045:
> src\migrations\runner.py:2046:        connection.exec_driver_sql(
  src\migrations\runner.py:2047:            "CREATE UNIQUE INDEX IF NOT EXISTS uq_derived_input_normalized_source_role
"
  src\migrations\runner.py:2048:            "ON derived_financial_fact_inputs(derived_fact_id, normalized_fact_id,
input_role) "
  src\migrations\runner.py:2049:            "WHERE normalized_fact_id IS NOT NULL"
  src\migrations\runner.py:2050:        )
> src\migrations\runner.py:2051:        connection.exec_driver_sql(
  src\migrations\runner.py:2052:            "CREATE UNIQUE INDEX IF NOT EXISTS uq_derived_input_derived_source_role "
  src\migrations\runner.py:2053:            "ON derived_financial_fact_inputs(derived_fact_id, derived_input_fact_id,
input_role) "
  src\migrations\runner.py:2054:            "WHERE derived_input_fact_id IS NOT NULL"
  src\migrations\runner.py:2055:        )
  src\migrations\runner.py:2056:
  src\migrations\runner.py:2064:            ("company_software_lifecycle", "software_use_start",
("software_use_start_jalali_year", "software_use_start_jalali_month", "software_use_start_jalali_day")),
  src\migrations\runner.py:2065:        ):
  src\migrations\runner.py:2066:            y, m, d = (f'NEW."{column}"' for column in cols)
> src\migrations\runner.py:2067:            valid = _sqlite_jalali_date_valid(y, m, d)
  src\migrations\runner.py:2068:            trigger_when = f"NOT ({valid})"
  src\migrations\runner.py:2069:            if table in {"market_daily", "fx_rates"}:
  src\migrations\runner.py:2070:                trigger_when = (
  src\migrations\runner.py:2071:                    f"NOT ({y} IS NULL AND {m} IS NULL AND {d} IS NULL) AND NOT
({valid})"
  src\migrations\runner.py:2072:                )
  src\migrations\runner.py:2073:            for operation in ("INSERT", "UPDATE"):
  src\migrations\runner.py:2074:                trigger = f"trg_{prefix}_jalali_valid_{operation.lower()}"
> src\migrations\runner.py:2075:                connection.exec_driver_sql(
  src\migrations\runner.py:2076:                    f'CREATE TRIGGER IF NOT EXISTS "{trigger}" BEFORE {operation} ON
"{table}" '
  src\migrations\runner.py:2077:                    f"WHEN {trigger_when} BEGIN SELECT RAISE(ABORT,
'INVALID_JALALI_DATE'); END"
  src\migrations\runner.py:2078:                )
  src\migrations\runner.py:2079:
> src\migrations\runner.py:2080:        connection.exec_driver_sql(
  src\migrations\runner.py:2081:            "CREATE TRIGGER IF NOT EXISTS trg_canonical_period_date_order_insert "
  src\migrations\runner.py:2082:            "BEFORE INSERT ON canonical_financial_periods WHEN "
  src\migrations\runner.py:2083:            "(NEW.start_year, NEW.start_month, NEW.start_day) > (NEW.end_year,
NEW.end_month, NEW.end_day) "
  src\migrations\runner.py:2084:            "BEGIN SELECT RAISE(ABORT, 'INVALID_JALALI_PERIOD_ORDER'); END"
  src\migrations\runner.py:2085:        )
> src\migrations\runner.py:2086:        connection.exec_driver_sql(
  src\migrations\runner.py:2087:            "CREATE TRIGGER IF NOT EXISTS trg_canonical_period_date_order_update "
  src\migrations\runner.py:2088:            "BEFORE UPDATE ON canonical_financial_periods WHEN "
  src\migrations\runner.py:2089:            "(NEW.start_year, NEW.start_month, NEW.start_day) > (NEW.end_year,
NEW.end_month, NEW.end_day) "
  src\migrations\runner.py:2090:            "BEGIN SELECT RAISE(ABORT, 'INVALID_JALALI_PERIOD_ORDER'); END"
  src\migrations\runner.py:2091:        )
  src\migrations\runner.py:2092:
  src\migrations\runner.py:2093:
> src\migrations\runner.py:2094:def _apply_company_report_template_catalog_connection(connection: Connection) -> None:
  src\migrations\runner.py:2095:    """Add the normalized, BANK-only Excel template catalog atomically."""
> src\migrations\runner.py:2096:    if connection.dialect.name != "sqlite":
  src\migrations\runner.py:2097:        raise RuntimeError("Template catalog migration currently supports SQLite
only.")
  src\migrations\runner.py:2098:    from src.models.template_catalog import (
  src\migrations\runner.py:2099:        CanonicalReportType, CompanyTableTemplate, CompanyTableTemplateVersion,
  src\migrations\runner.py:2100:        TemplateWorksheet, TemplateLayoutNode, TemplateNodeRange,
  src\migrations\runner.py:2101:        TemplateHeaderBinding, TemplateHeaderCell, TemplateColumnSlot,
TemplateExtractionSpan,
  src\migrations\runner.py:2109:        # sqlite3's legacy transaction mode does not implicitly BEGIN for DDL.
  src\migrations\runner.py:2110:        # Start the physical transaction before the first schema statement.
  src\migrations\runner.py:2111:        # Outer migration owns the transaction.
> src\migrations\runner.py:2112:        existing = {row[0] for row in connection.exec_driver_sql(
  src\migrations\runner.py:2113:            "SELECT name FROM sqlite_master WHERE type='table'").all()}
  src\migrations\runner.py:2114:        if "canonical_reports" in existing:
> src\migrations\runner.py:2115:            invalid = connection.exec_driver_sql(
  src\migrations\runner.py:2116:                "SELECT DISTINCT report_type_id FROM canonical_reports "
  src\migrations\runner.py:2117:                "WHERE report_type_id NOT IN ('MONTHLY_ACTIVITY','PERIODIC_FINANCIAL')
LIMIT 1"
  src\migrations\runner.py:2118:            ).first()
  src\migrations\runner.py:2119:            if invalid:
  src\migrations\runner.py:2120:                raise
RuntimeError("TEMPLATE_CATALOG_PREFLIGHT_UNSUPPORTED_REPORT_TYPE")
> src\migrations\runner.py:2121:        Base.metadata.create_all(bind=connection, tables=tables)
> src\migrations\runner.py:2122:        connection.exec_driver_sql(
  src\migrations\runner.py:2123:            "INSERT OR IGNORE INTO canonical_report_types(report_type_id,display_name)
VALUES "
  src\migrations\runner.py:2124:            "('MONTHLY_ACTIVITY','Monthly activity'),('PERIODIC_FINANCIAL','Periodic
financial')"
  src\migrations\runner.py:2125:        )
> src\migrations\runner.py:2126:        columns = {row[1] for row in connection.exec_driver_sql(
  src\migrations\runner.py:2127:            "PRAGMA table_info(canonical_report_versions)").all()}
  src\migrations\runner.py:2128:        if "template_version_id" not in columns:
> src\migrations\runner.py:2129:            connection.exec_driver_sql(
  src\migrations\runner.py:2130:                "ALTER TABLE canonical_report_versions ADD COLUMN template_version_id
INTEGER "
  src\migrations\runner.py:2131:                "REFERENCES company_table_template_version(template_version_id) ON
DELETE RESTRICT"
  src\migrations\runner.py:2132:            )
  src\migrations\runner.py:2133:        for operation in ("INSERT", "UPDATE"):
> src\migrations\runner.py:2134:            connection.exec_driver_sql(
  src\migrations\runner.py:2135:                f"CREATE TRIGGER IF NOT EXISTS
trg_canonical_report_type_{operation.lower()} "
  src\migrations\runner.py:2136:                f"BEFORE {operation} ON canonical_reports WHEN NOT EXISTS "
  src\migrations\runner.py:2137:                "(SELECT 1 FROM canonical_report_types WHERE
report_type_id=NEW.report_type_id) "
  src\migrations\runner.py:2138:                "BEGIN SELECT RAISE(ABORT, 'CANONICAL_REPORT_TYPE_UNSUPPORTED'); END"
  src\migrations\runner.py:2139:            )
> src\migrations\runner.py:2140:        connection.exec_driver_sql(
  src\migrations\runner.py:2141:            "CREATE TRIGGER IF NOT EXISTS trg_template_identity_immutable "
  src\migrations\runner.py:2142:            "BEFORE UPDATE ON company_table_template BEGIN SELECT
RAISE(ABORT,'TEMPLATE_IDENTITY_IMMUTABLE'); END"
  src\migrations\runner.py:2143:        )
> src\migrations\runner.py:2144:        connection.exec_driver_sql(
  src\migrations\runner.py:2145:            "CREATE TRIGGER IF NOT EXISTS trg_template_identity_delete_guard "
  src\migrations\runner.py:2146:            "BEFORE DELETE ON company_table_template BEGIN SELECT
RAISE(ABORT,'TEMPLATE_IDENTITY_IMMUTABLE'); END"
  src\migrations\runner.py:2147:        )
> src\migrations\runner.py:2148:        connection.exec_driver_sql(
  src\migrations\runner.py:2149:            "CREATE TRIGGER IF NOT EXISTS trg_canonical_report_type_delete_guard "
  src\migrations\runner.py:2150:            "BEFORE DELETE ON canonical_report_types BEGIN SELECT
RAISE(ABORT,'CANONICAL_REPORT_TYPE_IMMUTABLE'); END"
  src\migrations\runner.py:2151:        )
> src\migrations\runner.py:2152:        connection.exec_driver_sql(
  src\migrations\runner.py:2153:            "CREATE TRIGGER IF NOT EXISTS trg_canonical_report_type_update_guard "
  src\migrations\runner.py:2154:            "BEFORE UPDATE ON canonical_report_types BEGIN SELECT
RAISE(ABORT,'CANONICAL_REPORT_TYPE_IMMUTABLE'); END"
  src\migrations\runner.py:2155:        )
> src\migrations\runner.py:2156:        connection.exec_driver_sql(
  src\migrations\runner.py:2157:            "CREATE TRIGGER IF NOT EXISTS trg_template_version_delete_guard "
  src\migrations\runner.py:2158:            "BEFORE DELETE ON company_table_template_version BEGIN SELECT
RAISE(ABORT,'TEMPLATE_VERSION_IMMUTABLE'); END"
  src\migrations\runner.py:2159:        )
> src\migrations\runner.py:2160:        connection.exec_driver_sql(
  src\migrations\runner.py:2161:            "CREATE TRIGGER IF NOT EXISTS trg_template_version_immutable "
  src\migrations\runner.py:2162:            "BEFORE UPDATE ON company_table_template_version WHEN "
  src\migrations\runner.py:2163:            "OLD.template_id!=NEW.template_id OR
OLD.version_number!=NEW.version_number OR "
  src\migrations\runner.py:2164:            "OLD.version_label!=NEW.version_label OR
OLD.source_workbook_sha256!=NEW.source_workbook_sha256 OR "
  src\migrations\runner.py:2165:            "OLD.template_sha256!=NEW.template_sha256 OR
OLD.template_schema_version!=NEW.template_schema_version OR "
  src\migrations\runner.py:2169:            "(OLD.status='RETIRED' AND (OLD.retired_at IS NOT NEW.retired_at OR
OLD.retired_by IS NOT NEW.retired_by)) "
  src\migrations\runner.py:2170:            "BEGIN SELECT RAISE(ABORT,'TEMPLATE_VERSION_IMMUTABLE'); END"
  src\migrations\runner.py:2171:        )
> src\migrations\runner.py:2172:        connection.exec_driver_sql(
  src\migrations\runner.py:2173:            "CREATE TRIGGER IF NOT EXISTS trg_template_version_lifecycle_transition "
  src\migrations\runner.py:2174:            "BEFORE UPDATE ON company_table_template_version WHEN NOT "
  src\migrations\runner.py:2175:            "((OLD.status='DRAFT' AND NEW.status IN ('APPROVED','RETIRED')) OR "
  src\migrations\runner.py:2176:            "(OLD.status='APPROVED' AND NEW.status='RETIRED')) "
  src\migrations\runner.py:2177:            "BEGIN SELECT RAISE(ABORT,'TEMPLATE_LIFECYCLE_TRANSITION_INVALID'); END"
  src\migrations\runner.py:2178:        )
> src\migrations\runner.py:2179:        connection.exec_driver_sql(
  src\migrations\runner.py:2180:            "CREATE TRIGGER IF NOT EXISTS trg_template_version_approval_guard "
  src\migrations\runner.py:2181:            "BEFORE UPDATE ON company_table_template_version WHEN OLD.status='DRAFT'
AND NEW.status='APPROVED' AND NOT EXISTS ("
  src\migrations\runner.py:2182:            "SELECT 1 FROM canonical_approvals a JOIN company_table_template t ON
t.template_id=NEW.template_id "
  src\migrations\runner.py:2183:            "JOIN companies c ON c.company_id=t.company_id "
  src\migrations\runner.py:2184:            "JOIN canonical_identity_bindings b ON b.internal_id=c.company_id AND
b.identity_kind='company' AND b.is_active=1 "
  src\migrations\runner.py:2192:            "AND
lower(json_extract(a.scope_json,'$.template_sha256'))=lower(NEW.template_sha256)) "
  src\migrations\runner.py:2193:            "BEGIN SELECT RAISE(ABORT,'TEMPLATE_APPROVAL_INVALID'); END"
  src\migrations\runner.py:2194:        )
> src\migrations\runner.py:2195:        connection.exec_driver_sql(
  src\migrations\runner.py:2196:            "CREATE TRIGGER IF NOT EXISTS trg_template_supersedes_insert_guard "
  src\migrations\runner.py:2197:            "BEFORE INSERT ON company_table_template_version WHEN "
  src\migrations\runner.py:2198:            "(NOT EXISTS (SELECT 1 FROM company_table_template_version p WHERE
p.template_id=NEW.template_id) AND "
  src\migrations\runner.py:2199:            "(NEW.version_number!=1 OR NEW.supersedes_version_id IS NOT NULL)) OR "
  src\migrations\runner.py:2200:            "(EXISTS (SELECT 1 FROM company_table_template_version p WHERE
p.template_id=NEW.template_id) AND "
  src\migrations\runner.py:2205:            "BEGIN SELECT RAISE(ABORT,'TEMPLATE_SUPERSESSION_INVALID'); END"
  src\migrations\runner.py:2206:        )
  src\migrations\runner.py:2207:        for operation in ("INSERT", "UPDATE"):
> src\migrations\runner.py:2208:            connection.exec_driver_sql(
  src\migrations\runner.py:2209:                f"CREATE TRIGGER IF NOT EXISTS
trg_template_node_parent_{operation.lower()} "
  src\migrations\runner.py:2210:                f"BEFORE {operation} ON template_layout_node WHEN NEW.parent_node_id
IS NOT NULL AND NOT EXISTS ("
  src\migrations\runner.py:2211:                "SELECT 1 FROM template_layout_node p WHERE
p.node_id=NEW.parent_node_id "
  src\migrations\runner.py:2212:                "AND p.worksheet_id=NEW.worksheet_id AND
p.template_version_id=NEW.template_version_id "
  src\migrations\runner.py:2213:                "AND p.node_kind='TABLE' AND NEW.node_kind='SUBTABLE' "
  src\migrations\runner.py:2216:                "BEGIN SELECT RAISE(ABORT,'TEMPLATE_NODE_PARENT_INVALID'); END"
  src\migrations\runner.py:2217:            )
  src\migrations\runner.py:2218:        for operation in ("INSERT", "UPDATE"):
> src\migrations\runner.py:2219:            connection.exec_driver_sql(
  src\migrations\runner.py:2220:                f"CREATE TRIGGER IF NOT EXISTS
trg_template_header_binding_{operation.lower()} "
  src\migrations\runner.py:2221:                f"BEFORE {operation} ON template_header_binding WHEN
NEW.binding_mode='INHERIT' AND (NOT EXISTS ("
  src\migrations\runner.py:2222:                "SELECT 1 FROM template_layout_node n JOIN template_layout_node p "
  src\migrations\runner.py:2223:                "ON p.node_id=n.parent_node_id WHERE n.node_id=NEW.node_id "
  src\migrations\runner.py:2224:                "AND n.node_kind='SUBTABLE' AND p.node_kind='TABLE' "
  src\migrations\runner.py:2232:            ("template_column_slot", "1=1"),
  src\migrations\runner.py:2233:        ):
  src\migrations\runner.py:2234:            for operation in ("INSERT", "UPDATE"):
> src\migrations\runner.py:2235:                connection.exec_driver_sql(
  src\migrations\runner.py:2236:                    f"CREATE TRIGGER IF NOT EXISTS
trg_{table}_no_local_inherited_{operation.lower()} "
  src\migrations\runner.py:2237:                    f"BEFORE {operation} ON {table} WHEN {condition} AND EXISTS ("
  src\migrations\runner.py:2238:                    "SELECT 1 FROM template_header_binding b WHERE
b.node_id=NEW.node_id "
  src\migrations\runner.py:2239:                    "AND b.binding_mode='INHERIT') "
  src\migrations\runner.py:2240:                    "BEGIN SELECT RAISE(ABORT,'TEMPLATE_HEADER_INHERITANCE_INVALID');
END"
  src\migrations\runner.py:2254:                when = f"EXISTS ({predicate})"
  src\migrations\runner.py:2255:                if operation == "UPDATE":
  src\migrations\runner.py:2256:                    when += f" OR EXISTS ({lookup.replace('NEW.', 'OLD.')})"
> src\migrations\runner.py:2257:                connection.exec_driver_sql(
  src\migrations\runner.py:2258:                    f"CREATE TRIGGER IF NOT EXISTS
trg_{table}_draft_only_{operation.lower()} "
  src\migrations\runner.py:2259:                    f"BEFORE {operation} ON {table} WHEN {when} "
  src\migrations\runner.py:2260:                    f"BEGIN SELECT RAISE(ABORT,'TEMPLATE_LAYOUT_IMMUTABLE'); END"
  src\migrations\runner.py:2261:                )
  src\migrations\runner.py:2262:
  src\migrations\runner.py:2263:
> src\migrations\runner.py:2264:def _apply_canonical_value_conversion_policy_connection(connection: Connection) ->
None:
  src\migrations\runner.py:2265:    """CHANGE-016: persist the exact normalization policy used for each fact.
  src\migrations\runner.py:2266:
  src\migrations\runner.py:2267:    Existing canonical rows are intentionally left NULL: their stored values
  src\migrations\runner.py:2268:    cannot safely be inferred or rewritten. The Canonical Forecast reader
  src\migrations\runner.py:2269:    rejects those rows until they are explicitly re-ingested under this policy.
  src\migrations\runner.py:2270:    """
> src\migrations\runner.py:2271:    if connection.dialect.name != "sqlite":
  src\migrations\runner.py:2272:        raise RuntimeError("Migration 16 currently supports SQLite only.")
  src\migrations\runner.py:2273:    required = {"canonical_financial_facts", "financial_metrics"}
> src\migrations\runner.py:2274:    tables = set(inspect(connection).get_table_names())
  src\migrations\runner.py:2275:    if not required.issubset(tables):
  src\migrations\runner.py:2276:        raise RuntimeError("CANONICAL_VALUE_CONVERSION_SCHEMA_INCOMPLETE")
> src\migrations\runner.py:2277:    _add_column_if_missing_on_connection(
> src\migrations\runner.py:2278:        connection, "canonical_financial_facts", "value_conversion_policy",
  src\migrations\runner.py:2279:        "VARCHAR(60)",
  src\migrations\runner.py:2280:    )
  src\migrations\runner.py:2281:    # Preserve historical NULL markers, but prevent any new or updated fact
  src\migrations\runner.py:2282:    # from entering storage without a policy consistent with its Metric type.
  src\migrations\runner.py:2283:    monetary = "BANK_MONETARY_MILLION_RIAL_TO_RIAL_V1"
  src\migrations\runner.py:2286:    if True:
  src\migrations\runner.py:2287:        for operation in ("INSERT", "UPDATE"):
  src\migrations\runner.py:2288:            trigger = f"trg_canonical_fact_conversion_policy_{operation.lower()}"
> src\migrations\runner.py:2289:            connection.exec_driver_sql(
  src\migrations\runner.py:2290:                f'CREATE TRIGGER IF NOT EXISTS "{trigger}" BEFORE {operation} '
  src\migrations\runner.py:2291:                "ON canonical_financial_facts WHEN NOT EXISTS ("
  src\migrations\runner.py:2292:                "SELECT 1 FROM financial_metrics m WHERE m.metric_id=NEW.metric_id AND
("
  src\migrations\runner.py:2293:                f"(m.value_type='CURRENCY_IRR' AND
NEW.value_conversion_policy='{monetary}') OR "
  src\migrations\runner.py:2294:                f"(m.value_type IN ({non_monetary_types}) AND
NEW.value_conversion_policy='{non_monetary}'))"
  src\migrations\runner.py:2296:            )
  src\migrations\runner.py:2297:
  src\migrations\runner.py:2298:
> src\migrations\runner.py:2299:def _apply_nullable_integrity_guards_connection(connection: Connection) -> None:
  src\migrations\runner.py:2300:    """Reject the six nullable CHECK combinations that SQLite treats as UNKNOWN."""
> src\migrations\runner.py:2301:    if connection.dialect.name != "sqlite":
  src\migrations\runner.py:2302:        raise RuntimeError("Migration nullable_integrity_guards currently supports
SQLite only.")
  src\migrations\runner.py:2303:    violations = (
  src\migrations\runner.py:2304:        ("canonical_financial_periods", "temporal_type='INSTANT' AND months_length IS
NULL", "INSTANT_MONTHS_LENGTH"),
  src\migrations\runner.py:2305:        ("canonical_financial_facts", "temporal_type='DURATION' AND duration_basis IS
NULL", "DURATION_BASIS"),
  src\migrations\runner.py:2306:        ("canonical_financial_facts", "value_state='ZERO_FALLBACK' AND value_integer
IS NULL", "ZERO_FALLBACK_VALUE"),
  src\migrations\runner.py:2317:        ("company_table_template_version", ("NEW.status='RETIRED'", "NEW.retired_by IS
NULL"), "RETIRED_ACTOR"),
  src\migrations\runner.py:2318:    )
  src\migrations\runner.py:2319:    required = {table for table, _predicate, _code in violations}
> src\migrations\runner.py:2320:    inspector = inspect(connection)
  src\migrations\runner.py:2321:    tables = set(inspector.get_table_names())
  src\migrations\runner.py:2322:    missing = required - tables
  src\migrations\runner.py:2323:    if missing:
  src\migrations\runner.py:2324:        raise RuntimeError(
  src\migrations\runner.py:2325:            "NULL integrity migration requires tables: " + ", ".join(sorted(missing))
  src\migrations\runner.py:2361:        # A pre-existing object with a migration-owned name must be the exact
  src\migrations\runner.py:2362:        # guard this migration owns. IF NOT EXISTS alone would silently accept
  src\migrations\runner.py:2363:        # a stale or hostile trigger and report success with an absent guard.
> src\migrations\runner.py:2364:        existing = dict(connection.execute(text(
  src\migrations\runner.py:2365:            "SELECT name, sql FROM sqlite_master WHERE type='trigger' "
  src\migrations\runner.py:2366:            "AND name LIKE 'trg_f02_%'"
  src\migrations\runner.py:2367:        )).all())
  src\migrations\runner.py:2368:        for name, ddl in expected_triggers.items():
  src\migrations\runner.py:2369:            if name in existing and normalized_sql(existing[name]) !=
normalized_sql(ddl):
  src\migrations\runner.py:2373:                )
  src\migrations\runner.py:2374:
  src\migrations\runner.py:2375:        for table, predicate, code in violations:
> src\migrations\runner.py:2376:            if connection.execute(
  src\migrations\runner.py:2377:                text(f'SELECT 1 FROM "{table}" WHERE {predicate} LIMIT 1')
  src\migrations\runner.py:2378:            ).first():
  src\migrations\runner.py:2379:                raise RuntimeError(
  src\migrations\runner.py:2380:                    f"NULL integrity migration found existing {code} violation in
{table}; "
  src\migrations\runner.py:2381:                    "resolve it explicitly; no rows were changed or guards installed."
  src\migrations\runner.py:2383:
  src\migrations\runner.py:2384:        for name, ddl in expected_triggers.items():
  src\migrations\runner.py:2385:            if name not in existing:
> src\migrations\runner.py:2386:                connection.exec_driver_sql(ddl)
  src\migrations\runner.py:2387:
  src\migrations\runner.py:2388:
> src\migrations\runner.py:2389:def _apply_remove_forecast_output_persistence_final_connection(connection: Connection)
-> None:
> src\migrations\runner.py:2390:    if connection.dialect.name != "sqlite":
> src\migrations\runner.py:2391:        if set(inspect(connection).get_table_names()) & _FORECAST_OUTPUT_TABLES:
  src\migrations\runner.py:2392:            raise RuntimeError("FORECAST_OUTPUT_DROP_UNVERIFIED_DIALECT")
  src\migrations\runner.py:2393:        return
> src\migrations\runner.py:2394:    tables = set(inspect(connection).get_table_names())
  src\migrations\runner.py:2395:    if not tables & _FORECAST_OUTPUT_TABLES:
  src\migrations\runner.py:2396:        return
> src\migrations\runner.py:2397:    inspector = inspect(connection)
  src\migrations\runner.py:2398:    try:
  src\migrations\runner.py:2399:        for table_name in sorted(tables):
  src\migrations\runner.py:2400:            for foreign_key in inspector.get_foreign_keys(table_name):
  src\migrations\runner.py:2401:                referred_table = foreign_key.get("referred_table")
  src\migrations\runner.py:2402:                if not referred_table:
  src\migrations\runner.py:2403:                    raise RuntimeError("FORECAST_OUTPUT_DROP_UNKNOWN_FOREIGN_KEY")
  src\migrations\runner.py:2404:                if table_name not in _FORECAST_OUTPUT_TABLES and referred_table in
_FORECAST_OUTPUT_TABLES:
  src\migrations\runner.py:2405:                    raise RuntimeError("FORECAST_OUTPUT_DROP_EXTERNAL_FOREIGN_KEY")
> src\migrations\runner.py:2406:        _sqlite_view_and_trigger_dependencies(connection)
  src\migrations\runner.py:2407:    except RuntimeError:
  src\migrations\runner.py:2408:        raise
  src\migrations\runner.py:2409:    except Exception as exc:
  src\migrations\runner.py:2410:        raise RuntimeError("FORECAST_OUTPUT_DROP_DEPENDENCY_INSPECTION_FAILED") from
exc
> src\migrations\runner.py:2411:    connection.exec_driver_sql('DROP TABLE IF EXISTS "forecast_input_refs"')
> src\migrations\runner.py:2412:    connection.exec_driver_sql('DROP TABLE IF EXISTS "forecast_versions"')
  src\migrations\runner.py:2413:
  src\migrations\runner.py:2414:
  src\migrations\runner.py:2415:
  src\migrations\runner.py:2416:
> src\migrations\runner.py:2417:def _apply_migration_2_foreign_key_retrofit_connection(connection: Connection) -> None:
  src\migrations\runner.py:2418:    """Install Migration-2's three missing physical SQLite foreign keys."""
> src\migrations\runner.py:2419:    if connection.dialect.name != "sqlite":
  src\migrations\runner.py:2420:        raise RuntimeError("MIGRATION_20_FK_RETROFIT_REQUIRES_SQLITE")
  src\migrations\runner.py:2421:    expected = (
  src\migrations\runner.py:2422:        ("financial_metrics", "parent_metric_id", "financial_metrics", "metric_id",
"SET NULL"),
  src\migrations\runner.py:2423:        ("normalized_financial_facts", "raw_fact_id", "raw_financial_facts",
"raw_fact_id", "NO ACTION"),
  src\migrations\runner.py:2424:        ("normalized_financial_facts", "mapping_decision_id", "mapping_decisions",
"mapping_decision_id", "NO ACTION"),
  src\migrations\runner.py:2425:    )
> src\migrations\runner.py:2426:    inspector = inspect(connection)
  src\migrations\runner.py:2427:    tables = set(inspector.get_table_names())
  src\migrations\runner.py:2428:    required = {"financial_metrics", "normalized_financial_facts",
"raw_financial_facts", "mapping_decisions"}
  src\migrations\runner.py:2429:    if not required.issubset(tables):
  src\migrations\runner.py:2430:        raise RuntimeError("MIGRATION_20_FK_RETROFIT_SCHEMA_INCOMPLETE")
  src\migrations\runner.py:2431:    orphan_details = []
  src\migrations\runner.py:2434:        target_columns = {c["name"] for c in inspector.get_columns(target)}
  src\migrations\runner.py:2435:        if column not in source_columns or target_column not in target_columns:
  src\migrations\runner.py:2436:            raise RuntimeError(f"MIGRATION_20_FK_RETROFIT_COLUMN_MISSING:
{source}.{column}")
> src\migrations\runner.py:2437:        orphan = connection.exec_driver_sql(
  src\migrations\runner.py:2438:            f'SELECT s."{column}" FROM "{source}" s LEFT JOIN "{target}" t '
  src\migrations\runner.py:2439:            f'ON t."{target_column}"=s."{column}" '
  src\migrations\runner.py:2440:            f'WHERE s."{column}" IS NOT NULL AND t."{target_column}" IS NULL LIMIT 1'
  src\migrations\runner.py:2441:        ).first()
  src\migrations\runner.py:2442:        if orphan:
  src\migrations\runner.py:2449:        )
  src\migrations\runner.py:2450:
  src\migrations\runner.py:2451:    def foreign_keys(table):
> src\migrations\runner.py:2452:        return connection.exec_driver_sql(f'PRAGMA
foreign_key_list("{table}")').mappings().all()
  src\migrations\runner.py:2453:
  src\migrations\runner.py:2454:    missing = {}
  src\migrations\runner.py:2455:    for table in ("financial_metrics", "normalized_financial_facts"):
  src\migrations\runner.py:2456:        rows = foreign_keys(table)
  src\migrations\runner.py:2457:        missing[table] = []
  src\migrations\runner.py:2470:    if not any(missing.values()):
  src\migrations\runner.py:2471:        return
  src\migrations\runner.py:2472:
> src\migrations\runner.py:2473:    has_sequence = connection.exec_driver_sql(
  src\migrations\runner.py:2474:        "SELECT 1 FROM sqlite_master WHERE type='table' AND name='sqlite_sequence'"
  src\migrations\runner.py:2475:    ).first() is not None
  src\migrations\runner.py:2476:
  src\migrations\runner.py:2477:    snapshots = {}
  src\migrations\runner.py:2478:    for table in missing:
> src\migrations\runner.py:2479:        row = connection.exec_driver_sql(
  src\migrations\runner.py:2480:            "SELECT sql FROM sqlite_master WHERE type='table' AND name=?", (table,)
  src\migrations\runner.py:2481:        ).first()
  src\migrations\runner.py:2482:        if not row or not row[0]:
  src\migrations\runner.py:2483:            raise RuntimeError(f"MIGRATION_20_FK_RETROFIT_TABLE_SQL_UNAVAILABLE:
{table}")
> src\migrations\runner.py:2484:        objects = connection.exec_driver_sql(
  src\migrations\runner.py:2485:            "SELECT type,name,sql FROM sqlite_master WHERE tbl_name=? "
  src\migrations\runner.py:2486:            "AND type IN ('index','trigger') AND sql IS NOT NULL ORDER BY type,name",
  src\migrations\runner.py:2487:            (table,),
  src\migrations\runner.py:2488:        ).all()
  src\migrations\runner.py:2489:        sequence_value = None
  src\migrations\runner.py:2490:        if has_sequence:
> src\migrations\runner.py:2491:            sequence_value = connection.exec_driver_sql(
  src\migrations\runner.py:2492:                "SELECT seq FROM sqlite_sequence WHERE name=?", (table,)
  src\migrations\runner.py:2493:            ).scalar_one_or_none()
  src\migrations\runner.py:2494:        original_columns = tuple(
  src\migrations\runner.py:2495:            column["name"] for column in inspector.get_columns(table)
  src\migrations\runner.py:2496:        )
> src\migrations\runner.py:2497:        original_count = connection.exec_driver_sql(
  src\migrations\runner.py:2498:            f'SELECT COUNT(*) FROM "{table}"'
  src\migrations\runner.py:2499:        ).scalar_one()
  src\migrations\runner.py:2500:        snapshots[table] = (
  src\migrations\runner.py:2501:            row[0], objects, sequence_value, original_columns, original_count
  src\migrations\runner.py:2502:        )
  src\migrations\runner.py:2503:
  src\migrations\runner.py:2504:    views = {}
> src\migrations\runner.py:2505:    for name in inspect(connection).get_view_names():
> src\migrations\runner.py:2506:        row = connection.exec_driver_sql(
  src\migrations\runner.py:2507:            "SELECT sql FROM sqlite_master WHERE type='view' AND name=?", (name,)
  src\migrations\runner.py:2508:        ).first()
  src\migrations\runner.py:2509:        if not row or not row[0]:
  src\migrations\runner.py:2510:            raise RuntimeError(f"MIGRATION_20_FK_RETROFIT_UNKNOWN_VIEW: {name}")
  src\migrations\runner.py:2511:        views[name] = row[0]
  src\migrations\runner.py:2512:        try:
> src\migrations\runner.py:2513:            connection.exec_driver_sql(f'SELECT * FROM "{name}" LIMIT 0').all()
  src\migrations\runner.py:2514:        except Exception as exc:
  src\migrations\runner.py:2515:            raise RuntimeError(
  src\migrations\runner.py:2516:                f"MIGRATION_20_FK_RETROFIT_VIEW_UNRESOLVABLE: {name}; no schema
changes made."
  src\migrations\runner.py:2517:            ) from exc
  src\migrations\runner.py:2518:
  src\migrations\runner.py:2520:    # exact DDL, remove them before rebuilding either referenced table, then
  src\migrations\runner.py:2521:    # recreate them after both table names and schemas are restored.
  src\migrations\runner.py:2522:    for name in views:
> src\migrations\runner.py:2523:        connection.exec_driver_sql(
  src\migrations\runner.py:2524:            f'DROP VIEW {_quote_sqlite_identifier(name)}'
  src\migrations\runner.py:2525:        )
  src\migrations\runner.py:2526:
  src\migrations\runner.py:2527:    import re as _re
  src\migrations\runner.py:2528:    for table in ("financial_metrics", "normalized_financial_facts"):
  src\migrations\runner.py:2530:            continue
  src\migrations\runner.py:2531:        create_sql, objects, sequence_value, original_columns, original_count =
snapshots[table]
  src\migrations\runner.py:2532:        temp = "__db_mig_003_" + table + "_new"
> src\migrations\runner.py:2533:        if connection.exec_driver_sql("SELECT 1 FROM sqlite_master WHERE name=?",
(temp,)).first():
  src\migrations\runner.py:2534:            raise RuntimeError(f"MIGRATION_20_FK_RETROFIT_TEMP_OBJECT_EXISTS: {temp}")
  src\migrations\runner.py:2535:        pattern = _re.compile(
  src\migrations\runner.py:2536:            r'^(\s*CREATE\s+TABLE\s+(?:IF\s+NOT\s+EXISTS\s+)?)'
  src\migrations\runner.py:2537:            r'(?:"[^"]+"|\[[^]]+\]|[A-Za-z_][A-Za-z0-9_]*)',
  src\migrations\runner.py:2538:            _re.IGNORECASE,
  src\migrations\runner.py:2550:            for column, target, target_column, action in missing[table]
  src\migrations\runner.py:2551:        ]
  src\migrations\runner.py:2552:        rebuilt = rebuilt[:close] + ", " + ", ".join(clauses) + rebuilt[close:]
> src\migrations\runner.py:2553:        connection.exec_driver_sql(rebuilt)
  src\migrations\runner.py:2554:        cols = [
> src\migrations\runner.py:2555:            c["name"] for c in inspect(connection).get_columns(table)
  src\migrations\runner.py:2556:            if c.get("computed") is None and c.get("identity") is None
  src\migrations\runner.py:2557:        ]
  src\migrations\runner.py:2558:        if not cols:
  src\migrations\runner.py:2559:            raise RuntimeError(f"MIGRATION_20_FK_RETROFIT_NO_COPYABLE_COLUMNS:
{table}")
  src\migrations\runner.py:2560:        quoted = ", ".join(_quote_sqlite_identifier(c) for c in cols)
> src\migrations\runner.py:2561:        connection.exec_driver_sql(
  src\migrations\runner.py:2562:            f'INSERT INTO "{temp}" ({quoted}) SELECT {quoted} FROM "{table}"'
  src\migrations\runner.py:2563:        )
> src\migrations\runner.py:2564:        connection.exec_driver_sql(f'DROP TABLE "{table}"')
> src\migrations\runner.py:2565:        connection.exec_driver_sql(f'ALTER TABLE "{temp}" RENAME TO "{table}"')
  src\migrations\runner.py:2566:        for _kind, _name, ddl in objects:
> src\migrations\runner.py:2567:            connection.exec_driver_sql(ddl)
  src\migrations\runner.py:2568:        rebuilt_columns = tuple(
> src\migrations\runner.py:2569:            column["name"] for column in inspect(connection).get_columns(table)
  src\migrations\runner.py:2570:        )
> src\migrations\runner.py:2571:        rebuilt_count = connection.exec_driver_sql(
  src\migrations\runner.py:2572:            f'SELECT COUNT(*) FROM "{table}"'
  src\migrations\runner.py:2573:        ).scalar_one()
  src\migrations\runner.py:2574:        if rebuilt_columns != original_columns or rebuilt_count != original_count:
  src\migrations\runner.py:2575:            raise RuntimeError(
  src\migrations\runner.py:2576:                f"MIGRATION_20_FK_RETROFIT_PRESERVATION_CHECK_FAILED: {table}"
  src\migrations\runner.py:2577:            )
> src\migrations\runner.py:2578:        restored_objects = connection.exec_driver_sql(
  src\migrations\runner.py:2579:            "SELECT type,name,sql FROM sqlite_master WHERE tbl_name=? "
  src\migrations\runner.py:2580:            "AND type IN ('index','trigger') AND sql IS NOT NULL ORDER BY type,name",
  src\migrations\runner.py:2581:            (table,),
  src\migrations\runner.py:2582:        ).all()
  src\migrations\runner.py:2583:        if restored_objects != objects:
  src\migrations\runner.py:2585:                f"MIGRATION_20_FK_RETROFIT_OBJECT_PRESERVATION_FAILED: {table}"
  src\migrations\runner.py:2586:            )
  src\migrations\runner.py:2587:        if sequence_value is not None and has_sequence:
> src\migrations\runner.py:2588:            current_sequence = connection.exec_driver_sql(
  src\migrations\runner.py:2589:                "SELECT seq FROM sqlite_sequence WHERE name=?", (table,)
  src\migrations\runner.py:2590:            ).scalar_one_or_none()
  src\migrations\runner.py:2591:            preserved_sequence = max(int(sequence_value), int(current_sequence or 0))
> src\migrations\runner.py:2592:            updated_sequence = connection.exec_driver_sql(
  src\migrations\runner.py:2593:                "UPDATE sqlite_sequence SET seq=? WHERE name=?",
  src\migrations\runner.py:2594:                (preserved_sequence, table),
  src\migrations\runner.py:2595:            )
  src\migrations\runner.py:2596:            if updated_sequence.rowcount == 0:
> src\migrations\runner.py:2597:                connection.exec_driver_sql(
  src\migrations\runner.py:2598:                    "INSERT INTO sqlite_sequence(name,seq) VALUES (?,?)",
  src\migrations\runner.py:2599:                    (table, preserved_sequence),
  src\migrations\runner.py:2600:                )
  src\migrations\runner.py:2601:
  src\migrations\runner.py:2602:    for name, ddl in views.items():
> src\migrations\runner.py:2603:        connection.exec_driver_sql(ddl)
  src\migrations\runner.py:2604:
> src\migrations\runner.py:2605:    violations = connection.exec_driver_sql("PRAGMA foreign_key_check").all()
  src\migrations\runner.py:2606:    if violations:
  src\migrations\runner.py:2607:        raise RuntimeError(f"MIGRATION_20_FK_RETROFIT_FOREIGN_KEY_CHECK_FAILED:
{violations[:5]!r}")
  src\migrations\runner.py:2608:    for source, column, target, target_column, action in expected:
  src\migrations\runner.py:2609:        rows = [
  src\migrations\runner.py:2610:            r for r in foreign_keys(source)
  src\migrations\runner.py:2615:            raise RuntimeError(f"MIGRATION_20_FK_RETROFIT_VERIFICATION_FAILED:
{source}.{column}")
  src\migrations\runner.py:2616:    for name in views:
  src\migrations\runner.py:2617:        try:
> src\migrations\runner.py:2618:            connection.exec_driver_sql(f'SELECT * FROM "{name}" LIMIT 0').all()
  src\migrations\runner.py:2619:        except Exception as exc:
  src\migrations\runner.py:2620:            raise RuntimeError(f"MIGRATION_20_FK_RETROFIT_VIEW_INVALID: {name}") from
exc
  src\migrations\runner.py:2621:
  src\migrations\runner.py:2622:
> src\migrations\runner.py:2623:def _execute_connection_migration(engine: Engine, migration: Migration) -> None:
> src\migrations\runner.py:2624:    """Atomically apply one connection-native migration and record its ledger row.
  src\migrations\runner.py:2625:
  src\migrations\runner.py:2626:    SQLite's SQLAlchemy transaction is the logical transaction boundary; the
  src\migrations\runner.py:2627:    explicit BEGIN IMMEDIATE is the single physical DBAPI transaction start.
  src\migrations\runner.py:2628:    Foreign-key PRAGMA changes are made outside that transaction and are
> src\migrations\runner.py:2629:    restored and verified before the checked-out connection can return to pool.
  src\migrations\runner.py:2630:    """
> src\migrations\runner.py:2631:    if migration.apply_connection is None:
> src\migrations\runner.py:2632:        raise ValueError("MIGRATION_CONNECTION_CALLBACK_REQUIRED")
  src\migrations\runner.py:2633:
> src\migrations\runner.py:2634:    with engine.connect() as connection:
> src\migrations\runner.py:2635:        raw_dbapi = connection.connection.driver_connection
  src\migrations\runner.py:2636:        original_foreign_keys = None
  src\migrations\runner.py:2637:        if migration.sqlite_foreign_keys_off:
> src\migrations\runner.py:2638:            if connection.dialect.name != "sqlite":
  src\migrations\runner.py:2639:                raise RuntimeError("MIGRATION_FOREIGN_KEYS_TOGGLE_REQUIRES_SQLITE")
  src\migrations\runner.py:2640:            try:
  src\migrations\runner.py:2641:                original_foreign_keys = int(
  src\migrations\runner.py:2642:                    raw_dbapi.execute("PRAGMA foreign_keys").fetchone()[0]
  src\migrations\runner.py:2643:                )
  src\migrations\runner.py:2663:                                "MIGRATION_FOREIGN_KEYS_RESTORE_VERIFICATION_FAILED"
  src\migrations\runner.py:2664:                            )
  src\migrations\runner.py:2665:                    except Exception as cleanup_exc:
> src\migrations\runner.py:2666:                        connection.invalidate()
  src\migrations\runner.py:2667:                        exc.add_note(
  src\migrations\runner.py:2668:                            "Foreign-key PRAGMA cleanup also failed; "
> src\migrations\runner.py:2669:                            f"the DBAPI connection was invalidated: {cleanup_exc!r}"
  src\migrations\runner.py:2670:                        )
  src\migrations\runner.py:2671:                raise
  src\migrations\runner.py:2672:
  src\migrations\runner.py:2673:        transaction = None
  src\migrations\runner.py:2674:        primary_error = None
  src\migrations\runner.py:2679:        invalidated = False
  src\migrations\runner.py:2680:
  src\migrations\runner.py:2681:        try:
> src\migrations\runner.py:2682:            transaction = connection.begin()
> src\migrations\runner.py:2683:            if connection.dialect.name == "sqlite":
> src\migrations\runner.py:2684:                connection.exec_driver_sql("BEGIN IMMEDIATE")
  src\migrations\runner.py:2685:                if not bool(getattr(raw_dbapi, "in_transaction", True)):
  src\migrations\runner.py:2686:                    raise RuntimeError(
  src\migrations\runner.py:2687:                        "MIGRATION_SQLITE_BEGIN_IMMEDIATE_NOT_ACTIVE"
  src\migrations\runner.py:2688:                    )
> src\migrations\runner.py:2689:            migration.apply_connection(connection)
> src\migrations\runner.py:2690:            connection.execute(
  src\migrations\runner.py:2691:                _INSERT_MIGRATION,
  src\migrations\runner.py:2692:                {
  src\migrations\runner.py:2693:                    "version": migration.version,
  src\migrations\runner.py:2694:                    "name": migration.name,
  src\migrations\runner.py:2695:                    "applied_at": _utc_now_naive(),
  src\migrations\runner.py:2703:            primary_traceback = exc.__traceback__
  src\migrations\runner.py:2704:            if commit_attempted:
  src\migrations\runner.py:2705:                # A DBAPI commit exception can be raised after SQLite has
> src\migrations\runner.py:2706:                # committed. Never return this connection to the pool or claim
  src\migrations\runner.py:2707:                # that the migration definitely rolled back.
> src\migrations\runner.py:2708:                connection.invalidate()
  src\migrations\runner.py:2709:                invalidated = True
  src\migrations\runner.py:2710:                primary_error = RuntimeError(
> src\migrations\runner.py:2711:                    "MIGRATION_COMMIT_OUTCOME_UNKNOWN: connection invalidated; "
  src\migrations\runner.py:2712:                    "inspect schema_migrations before retrying."
  src\migrations\runner.py:2713:                )
  src\migrations\runner.py:2714:                primary_error.__cause__ = exc
  src\migrations\runner.py:2715:                primary_traceback = primary_error.__traceback__
  src\migrations\runner.py:2716:            elif transaction is not None and transaction.is_active:
  src\migrations\runner.py:2717:                try:
  src\migrations\runner.py:2718:                    transaction.rollback()
  src\migrations\runner.py:2719:                except Exception as rollback_exc:
> src\migrations\runner.py:2720:                    connection.invalidate()
  src\migrations\runner.py:2721:                    invalidated = True
  src\migrations\runner.py:2722:                    exc.add_note(
> src\migrations\runner.py:2723:                        "Rollback also failed; the DBAPI connection was "
  src\migrations\runner.py:2724:                        f"invalidated: {rollback_exc!r}"
  src\migrations\runner.py:2725:                    )
  src\migrations\runner.py:2726:
  src\migrations\runner.py:2727:        if original_foreign_keys is not None and not invalidated:
  src\migrations\runner.py:2728:            try:
  src\migrations\runner.py:2738:                    )
  src\migrations\runner.py:2739:            except Exception as exc:
  src\migrations\runner.py:2740:                cleanup_error = exc
> src\migrations\runner.py:2741:                connection.invalidate()
  src\migrations\runner.py:2742:                invalidated = True
  src\migrations\runner.py:2743:
  src\migrations\runner.py:2744:        if primary_error is not None:
  src\migrations\runner.py:2745:            if cleanup_error is not None:
  src\migrations\runner.py:2746:                primary_error.add_note(
  src\migrations\runner.py:2747:                    "Foreign-key PRAGMA restoration also failed; "
> src\migrations\runner.py:2748:                    f"the DBAPI connection was invalidated: {cleanup_error!r}"
  src\migrations\runner.py:2749:                )
  src\migrations\runner.py:2750:            raise primary_error.with_traceback(primary_traceback)
  src\migrations\runner.py:2751:
  src\migrations\runner.py:2752:        if cleanup_error is not None:
  src\migrations\runner.py:2753:            if committed:
  src\migrations\runner.py:2754:                raise RuntimeError(
  src\migrations\runner.py:2755:                    "MIGRATION_COMMITTED_CLEANUP_FAILED: migration and ledger "
> src\migrations\runner.py:2756:                    "row committed, but the connection was invalidated because "
  src\migrations\runner.py:2757:                    "foreign-key PRAGMA restoration could not be verified."
  src\migrations\runner.py:2758:                ) from cleanup_error
  src\migrations\runner.py:2759:            raise RuntimeError(
> src\migrations\runner.py:2760:                "MIGRATION_CLEANUP_FAILED: connection invalidated after "
  src\migrations\runner.py:2761:                "foreign-key PRAGMA restoration failure."
  src\migrations\runner.py:2762:            ) from cleanup_error
  src\migrations\runner.py:2763:
  src\migrations\runner.py:2764:
  src\migrations\runner.py:2765:
> src\migrations\runner.py:2766:def _apply_market_csv_source_columns_connection(connection: Connection) -> None:
  src\migrations\runner.py:2767:    """Persist all approved Market CSV fields except the explicitly ignored columns."""
> src\migrations\runner.py:2768:    if connection.dialect.name != "sqlite":
  src\migrations\runner.py:2769:        raise RuntimeError("MARKET_CSV_SOURCE_COLUMNS_UNSUPPORTED_DIALECT")
> src\migrations\runner.py:2770:    if "market_daily" not in set(inspect(connection).get_table_names()):
  src\migrations\runner.py:2771:        raise RuntimeError("MARKET_CSV_SOURCE_COLUMNS_SCHEMA_INCOMPLETE")
> src\migrations\runner.py:2772:    columns = {column["name"] for column in
inspect(connection).get_columns("market_daily")}
  src\migrations\runner.py:2773:    if "source_jalali_date" not in columns:
> src\migrations\runner.py:2774:        connection.exec_driver_sql("ALTER TABLE market_daily ADD COLUMN
source_jalali_date VARCHAR(20)")
  src\migrations\runner.py:2775:    if "source_ticker" not in columns:
> src\migrations\runner.py:2776:        connection.exec_driver_sql("ALTER TABLE market_daily ADD COLUMN source_ticker
VARCHAR(100)")
  src\migrations\runner.py:2777:    if "source_name" not in columns:
> src\migrations\runner.py:2778:        connection.exec_driver_sql("ALTER TABLE market_daily ADD COLUMN source_name
VARCHAR(200)")
> src\migrations\runner.py:2779:    actual = {column["name"] for column in
inspect(connection).get_columns("market_daily")}
  src\migrations\runner.py:2780:    if not {"open_price", "high_price", "low_price", "close_price", "volume", "value",
  src\migrations\runner.py:2781:            "trade_count", "source_jalali_date", "source_ticker", "source_name",
  src\migrations\runner.py:2782:            "jalali_year", "jalali_month",
  src\migrations\runner.py:2783:            "jalali_day"}.issubset(actual):
  src\migrations\runner.py:2784:        raise RuntimeError("MARKET_CSV_SOURCE_COLUMNS_SCHEMA_MISMATCH")
  src\migrations\runner.py:2785:
  src\migrations\runner.py:2786:
  src\migrations\runner.py:2787:
> src\migrations\runner.py:2788:def _apply_market_correction_workflow_connection(connection: Connection) -> None:
  src\migrations\runner.py:2789:    """Install append-only Market correction audit and exact-payload update guards."""
> src\migrations\runner.py:2790:    if connection.dialect.name != "sqlite":
  src\migrations\runner.py:2791:        raise RuntimeError("MARKET_CORRECTION_WORKFLOW_UNSUPPORTED_DIALECT")
> src\migrations\runner.py:2792:    if not {"market_daily",
"companies"}.issubset(set(inspect(connection).get_table_names())):
  src\migrations\runner.py:2793:        raise RuntimeError("MARKET_CORRECTION_PREREQUISITE_SCHEMA_INCOMPLETE")
> src\migrations\runner.py:2794:    Base.metadata.create_all(bind=connection, tables=[
  src\migrations\runner.py:2795:        Base.metadata.tables["market_daily_corrections"],
  src\migrations\runner.py:2796:    ])
  src\migrations\runner.py:2797:    payload_columns = tuple(sorted((
  src\migrations\runner.py:2798:        "open_price", "high_price", "low_price", "close_price", "adjusted_close",
  src\migrations\runner.py:2799:        "volume", "value", "trade_count", "source_jalali_date", "source_ticker",
  src\migrations\runner.py:2805:            pairs.extend((f"'{column}'", f"CAST({alias}.{column} AS TEXT)"))
  src\migrations\runner.py:2806:        return "json_object(" + ",".join(pairs) + ")"
  src\migrations\runner.py:2807:
> src\migrations\runner.py:2808:    connection.exec_driver_sql(
  src\migrations\runner.py:2809:        "CREATE TRIGGER IF NOT EXISTS trg_market_correction_audit_insert_guard "
  src\migrations\runner.py:2810:        "BEFORE INSERT ON market_daily_corrections WHEN "
  src\migrations\runner.py:2811:        "NEW.reason IS NULL OR length(trim(NEW.reason))=0 OR length(NEW.reason)>500 OR
"
  src\migrations\runner.py:2812:        "NEW.authorized_actor IS NULL OR length(trim(NEW.authorized_actor))=0 OR
length(NEW.authorized_actor)>120 OR "
  src\migrations\runner.py:2813:        "NEW.prior_payload_json IS NULL OR NEW.corrected_payload_json IS NULL OR "
  src\migrations\runner.py:2817:        f"AND NEW.prior_payload_json={payload('m')}) "
  src\migrations\runner.py:2818:        "BEGIN SELECT RAISE(ABORT,'MARKET_CORRECTION_AUDIT_INVALID'); END"
  src\migrations\runner.py:2819:    )
> src\migrations\runner.py:2820:    connection.exec_driver_sql(
  src\migrations\runner.py:2821:        "CREATE TRIGGER IF NOT EXISTS trg_market_daily_identity_immutable "
  src\migrations\runner.py:2822:        "BEFORE UPDATE ON market_daily WHEN "
  src\migrations\runner.py:2823:        "OLD.market_data_id!=NEW.market_data_id OR OLD.company_id!=NEW.company_id OR "
  src\migrations\runner.py:2824:        "OLD.trade_date IS NOT NEW.trade_date OR OLD.jalali_year IS NOT
NEW.jalali_year OR "
  src\migrations\runner.py:2825:        "OLD.jalali_month IS NOT NEW.jalali_month OR OLD.jalali_day IS NOT
NEW.jalali_day "
  src\migrations\runner.py:2826:        "BEGIN SELECT RAISE(ABORT,'MARKET_ECONOMIC_KEY_IMMUTABLE'); END"
  src\migrations\runner.py:2827:    )
> src\migrations\runner.py:2828:    connection.exec_driver_sql(
  src\migrations\runner.py:2829:        "CREATE TRIGGER IF NOT EXISTS trg_market_daily_correction_required "
  src\migrations\runner.py:2830:        "BEFORE UPDATE ON market_daily WHEN "
  src\migrations\runner.py:2831:        f"{payload('OLD')}!={payload('NEW')} AND NOT EXISTS ("
  src\migrations\runner.py:2832:        "SELECT 1 FROM market_daily_corrections c WHERE
c.market_data_id=OLD.market_data_id "
  src\migrations\runner.py:2833:        f"AND c.prior_payload_json={payload('OLD')} "
  src\migrations\runner.py:2835:        "BEGIN SELECT RAISE(ABORT,'MARKET_CORRECTION_REQUIRED'); END"
  src\migrations\runner.py:2836:    )
  src\migrations\runner.py:2837:    for operation in ("UPDATE", "DELETE"):
> src\migrations\runner.py:2838:        connection.exec_driver_sql(
  src\migrations\runner.py:2839:            f"CREATE TRIGGER IF NOT EXISTS
trg_market_daily_corrections_no_{operation.lower()} "
  src\migrations\runner.py:2840:            f"BEFORE {operation} ON market_daily_corrections "
  src\migrations\runner.py:2841:            "BEGIN SELECT RAISE(ABORT,'MARKET_CORRECTION_AUDIT_APPEND_ONLY'); END"
  src\migrations\runner.py:2842:        )
  src\migrations\runner.py:2843:    required = {"correction_id", "market_data_id", "prior_payload_json",
  src\migrations\runner.py:2844:                "corrected_payload_json", "reason", "authorized_actor", "recorded_at"}
> src\migrations\runner.py:2845:    actual = {column["name"] for column in inspect(connection).get_columns(
  src\migrations\runner.py:2846:        "market_daily_corrections"
  src\migrations\runner.py:2847:    )}
  src\migrations\runner.py:2848:    if not required.issubset(actual):
  src\migrations\runner.py:2849:        raise RuntimeError("MARKET_CORRECTION_SCHEMA_MISMATCH")
  src\migrations\runner.py:2850:
> src\migrations\runner.py:2851:def _apply_feed_profile_catalog_connection(connection: Connection) -> None:
  src\migrations\runner.py:2852:    """Create the immutable, approval-gated Feed Profile catalog (G-06)."""
> src\migrations\runner.py:2853:    if connection.dialect.name != "sqlite":
  src\migrations\runner.py:2854:        raise RuntimeError("FEED_PROFILE_MIGRATION_UNSUPPORTED_DIALECT")
  src\migrations\runner.py:2855:    required = {"companies", "canonical_approvals", "ingestion_runs"}
> src\migrations\runner.py:2856:    tables = set(inspect(connection).get_table_names())
  src\migrations\runner.py:2857:    if not required.issubset(tables):
  src\migrations\runner.py:2858:        raise RuntimeError("FEED_PROFILE_PREREQUISITE_SCHEMA_INCOMPLETE")
  src\migrations\runner.py:2859:
> src\migrations\runner.py:2860:    Base.metadata.create_all(bind=connection, tables=[
  src\migrations\runner.py:2861:        Base.metadata.tables["feed_profiles"],
  src\migrations\runner.py:2862:        Base.metadata.tables["feed_profile_versions"],
  src\migrations\runner.py:2863:        Base.metadata.tables["feed_profile_market_config"],
  src\migrations\runner.py:2864:        Base.metadata.tables["feed_profile_fx_config"],
  src\migrations\runner.py:2865:    ])
  src\migrations\runner.py:2866:
> src\migrations\runner.py:2867:    run_columns = {column["name"] for column in
inspect(connection).get_columns("ingestion_runs")}
  src\migrations\runner.py:2868:    if "feed_profile_version_id" not in run_columns:
> src\migrations\runner.py:2869:        connection.exec_driver_sql(
  src\migrations\runner.py:2870:            "ALTER TABLE ingestion_runs ADD COLUMN feed_profile_version_id INTEGER "
  src\migrations\runner.py:2871:            "REFERENCES feed_profile_versions(feed_profile_version_id) ON DELETE
RESTRICT"
  src\migrations\runner.py:2872:        )
  src\migrations\runner.py:2873:
  src\migrations\runner.py:2874:    trigger_ddl = (
  src\migrations\runner.py:2980:         "BEGIN SELECT
RAISE(ABORT,'INGESTION_FEED_PROFILE_NOT_APPROVED_OR_DOMAIN_MISMATCH'); END"),
  src\migrations\runner.py:2981:    )
  src\migrations\runner.py:2982:    for name, ddl in trigger_ddl:
> src\migrations\runner.py:2983:        existing = connection.exec_driver_sql(
  src\migrations\runner.py:2984:            "SELECT sql FROM sqlite_master WHERE type='trigger' AND name=?", (name,)
  src\migrations\runner.py:2985:        ).scalar_one_or_none()
  src\migrations\runner.py:2986:        if existing is not None:
  src\migrations\runner.py:2987:            normalize = lambda value: "
".join(value.strip().rstrip(";").split()).casefold()
  src\migrations\runner.py:2988:            if normalize(existing) != normalize(ddl):
  src\migrations\runner.py:2989:                raise RuntimeError("FEED_PROFILE_RESERVED_TRIGGER_CONFLICT:" + name)
  src\migrations\runner.py:2990:        else:
> src\migrations\runner.py:2991:            connection.exec_driver_sql(ddl)
  src\migrations\runner.py:2992:
  src\migrations\runner.py:2993:    # Validate that the nullable audit binding and all catalog tables match the
contract.
> src\migrations\runner.py:2994:    inspector = inspect(connection)
  src\migrations\runner.py:2995:    expected_columns = {
  src\migrations\runner.py:2996:        "feed_profiles": {"feed_profile_id", "domain", "profile_key", "company_id",
"created_at", "created_by"},
  src\migrations\runner.py:2997:        "feed_profile_versions": {"feed_profile_version_id", "feed_profile_id",
"version_number",
  src\migrations\runner.py:2998:            "config_schema_version", "config_sha256", "status", "approval_ref",
"approved_by",
  src\migrations\runner.py:2999:            "approved_at", "retired_by", "retired_at", "supersedes_version_id",
"created_at", "created_by"},
  src\migrations\runner.py:3008:        actual = {column["name"] for column in inspector.get_columns(table)}
  src\migrations\runner.py:3009:        if not expected.issubset(actual):
  src\migrations\runner.py:3010:            raise RuntimeError("FEED_PROFILE_SCHEMA_MISMATCH:" + table)
> src\migrations\runner.py:3011:    fk_rows = connection.exec_driver_sql(
  src\migrations\runner.py:3012:        "PRAGMA foreign_key_list(ingestion_runs)"
  src\migrations\runner.py:3013:    ).mappings().all()
  src\migrations\runner.py:3014:    if not any(row["from"] == "feed_profile_version_id"
  src\migrations\runner.py:3015:               and row["table"] == "feed_profile_versions"
  src\migrations\runner.py:3016:               and row["on_delete"].upper() == "RESTRICT" for row in fk_rows):
  src\migrations\runner.py:3017:        raise RuntimeError("FEED_PROFILE_INGESTION_RUN_FK_MISMATCH")
  src\migrations\runner.py:3018:
  src\migrations\runner.py:3019:
> src\migrations\runner.py:3020:def _apply_manual_share_observation_audit_connection(connection: Connection) -> None:
  src\migrations\runner.py:3021:    """Require operator-supplied identity and reason on new manual share rows."""
> src\migrations\runner.py:3022:    columns = {column["name"] for column in inspect(connection).get_columns(
  src\migrations\runner.py:3023:        "canonical_share_observations"
  src\migrations\runner.py:3024:    )}
  src\migrations\runner.py:3025:    if "recorded_by" not in columns:
> src\migrations\runner.py:3026:        connection.exec_driver_sql(
  src\migrations\runner.py:3027:            "ALTER TABLE canonical_share_observations ADD COLUMN recorded_by
VARCHAR(120)"
  src\migrations\runner.py:3028:        )
  src\migrations\runner.py:3029:    if "change_reason" not in columns:
> src\migrations\runner.py:3030:        connection.exec_driver_sql(
  src\migrations\runner.py:3031:            "ALTER TABLE canonical_share_observations ADD COLUMN change_reason
VARCHAR(500)"
  src\migrations\runner.py:3032:        )
> src\migrations\runner.py:3033:    connection.exec_driver_sql(
  src\migrations\runner.py:3034:        "CREATE TRIGGER IF NOT EXISTS trg_share_observation_manual_audit_required "
  src\migrations\runner.py:3035:        "BEFORE INSERT ON canonical_share_observations "
  src\migrations\runner.py:3036:        "WHEN NEW.recorded_by IS NULL OR length(trim(NEW.recorded_by)) = 0 "
  src\migrations\runner.py:3037:        "OR length(NEW.recorded_by) > 120 "
  src\migrations\runner.py:3038:        "OR NEW.change_reason IS NULL OR length(trim(NEW.change_reason)) = 0 "
  src\migrations\runner.py:3039:        "OR length(NEW.change_reason) > 500 "
  src\migrations\runner.py:3040:        "BEGIN SELECT RAISE(ABORT, 'SHARE_OBSERVATION_AUDIT_REQUIRED'); END"
  src\migrations\runner.py:3041:    )
> src\migrations\runner.py:3042:    columns = {column["name"] for column in inspect(connection).get_columns(
  src\migrations\runner.py:3043:        "canonical_share_observations"
  src\migrations\runner.py:3044:    )}
  src\migrations\runner.py:3045:    if not {"recorded_by", "change_reason"}.issubset(columns):
  src\migrations\runner.py:3046:        raise RuntimeError("SHARE_OBSERVATION_AUDIT_SCHEMA_MISMATCH")
> src\migrations\runner.py:3047:    trigger = connection.exec_driver_sql(
  src\migrations\runner.py:3048:        "SELECT sql FROM sqlite_master WHERE type='trigger' "
  src\migrations\runner.py:3049:        "AND name='trg_share_observation_manual_audit_required'"
  src\migrations\runner.py:3050:    ).scalar_one_or_none()
  src\migrations\runner.py:3051:    normalized = " ".join((trigger or "").upper().split())
  src\migrations\runner.py:3052:    if ("BEFORE INSERT ON CANONICAL_SHARE_OBSERVATIONS" not in normalized
  src\migrations\runner.py:3057:
  src\migrations\runner.py:3058:
  src\migrations\runner.py:3059:
> src\migrations\runner.py:3060:def _apply_historical_share_effective_dates_connection(connection: Connection) -> None:
  src\migrations\runner.py:3061:    """Allow legal share observations to predate Analyzer onboarding.
  src\migrations\runner.py:3062:
  src\migrations\runner.py:3063:    The lifecycle row remains mandatory. The software-use date is an onboarding
  src\migrations\runner.py:3064:    boundary, not a lower bound for historical effective dates. Date validity
  src\migrations\runner.py:3065:    and append-only/supersession rules remain enforced independently.
  src\migrations\runner.py:3066:    """
> src\migrations\runner.py:3067:    if connection.dialect.name != "sqlite":
  src\migrations\runner.py:3068:        raise RuntimeError("Historical share-date migration currently supports SQLite
only.")
  src\migrations\runner.py:3069:    trigger_name = "trg_share_observation_insert_guard"
> src\migrations\runner.py:3070:    connection.exec_driver_sql(f'DROP TRIGGER IF EXISTS "{trigger_name}"')
> src\migrations\runner.py:3071:    connection.exec_driver_sql(
  src\migrations\runner.py:3072:        f'CREATE TRIGGER "{trigger_name}" '
  src\migrations\runner.py:3073:        "BEFORE INSERT ON canonical_share_observations "
  src\migrations\runner.py:3074:        "WHEN NOT EXISTS (SELECT 1 FROM company_software_lifecycle "
  src\migrations\runner.py:3075:        "WHERE company_id = NEW.company_id) "
  src\migrations\runner.py:3076:        "BEGIN SELECT RAISE(ABORT, 'COMPANY_SOFTWARE_USE_START_REQUIRED'); END"
  src\migrations\runner.py:3077:    )
> src\migrations\runner.py:3078:    trigger = connection.exec_driver_sql(
  src\migrations\runner.py:3079:        "SELECT sql FROM sqlite_master WHERE type='trigger' AND name=?",
  src\migrations\runner.py:3080:        (trigger_name,),
  src\migrations\runner.py:3081:    ).scalar_one_or_none()
  src\migrations\runner.py:3082:    normalized = " ".join((trigger or "").upper().split())
  src\migrations\runner.py:3083:    if ("BEFORE INSERT ON CANONICAL_SHARE_OBSERVATIONS" not in normalized
  src\migrations\runner.py:3086:        raise RuntimeError("SHARE_EFFECTIVE_DATE_TRIGGER_MISMATCH")
  src\migrations\runner.py:3087:
  src\migrations\runner.py:3088:
> src\migrations\runner.py:3089:def _apply_industry_catalog_seed_history_connection(connection: Connection) -> None:
  src\migrations\runner.py:3090:    """Create append-only history for approved Industry catalog seed definitions."""
> src\migrations\runner.py:3091:    connection.execute(text(
  src\migrations\runner.py:3092:        "CREATE TABLE IF NOT EXISTS industry_catalog_seed_history ("
  src\migrations\runner.py:3093:        "seed_version INTEGER PRIMARY KEY CHECK (seed_version > 0), "
  src\migrations\runner.py:3094:        "catalog_name VARCHAR(100) NOT NULL, "
  src\migrations\runner.py:3095:        "definition_sha256 VARCHAR(64) NOT NULL "
  src\migrations\runner.py:3096:        "CHECK (length(definition_sha256) = 64), "
  src\migrations\runner.py:3097:        "applied_at DATETIME NOT NULL)"
  src\migrations\runner.py:3098:    ))
> src\migrations\runner.py:3099:    connection.execute(text(
  src\migrations\runner.py:3100:        "CREATE TRIGGER IF NOT EXISTS trg_industry_catalog_seed_history_no_update "
  src\migrations\runner.py:3101:        "BEFORE UPDATE ON industry_catalog_seed_history "
  src\migrations\runner.py:3102:        "BEGIN SELECT RAISE(ABORT, 'INDUSTRY_SEED_HISTORY_IMMUTABLE'); END"
  src\migrations\runner.py:3103:    ))
> src\migrations\runner.py:3104:    connection.execute(text(
  src\migrations\runner.py:3105:        "CREATE TRIGGER IF NOT EXISTS trg_industry_catalog_seed_history_no_delete "
  src\migrations\runner.py:3106:        "BEFORE DELETE ON industry_catalog_seed_history "
  src\migrations\runner.py:3107:        "BEGIN SELECT RAISE(ABORT, 'INDUSTRY_SEED_HISTORY_IMMUTABLE'); END"
  src\migrations\runner.py:3108:    ))
> src\migrations\runner.py:3109:    connection.execute(text(
  src\migrations\runner.py:3110:        "CREATE TRIGGER IF NOT EXISTS
trg_industry_catalog_seed_history_monotonic_insert "
  src\migrations\runner.py:3111:        "BEFORE INSERT ON industry_catalog_seed_history "
  src\migrations\runner.py:3112:        "WHEN NEW.seed_version <= COALESCE((SELECT MAX(seed_version) "
  src\migrations\runner.py:3113:        "FROM industry_catalog_seed_history), 0) "
  src\migrations\runner.py:3114:        "BEGIN SELECT RAISE(ABORT, 'INDUSTRY_SEED_HISTORY_NON_MONOTONIC'); END"
  src\migrations\runner.py:3115:    ))
> src\migrations\runner.py:3116:    inspector = inspect(connection)
  src\migrations\runner.py:3117:    columns = {column["name"] for column in
inspector.get_columns("industry_catalog_seed_history")}
  src\migrations\runner.py:3118:    required_columns = {"seed_version", "catalog_name", "definition_sha256",
"applied_at"}
  src\migrations\runner.py:3119:    if not required_columns.issubset(columns):
  src\migrations\runner.py:3120:        raise RuntimeError(
  src\migrations\runner.py:3121:            "INDUSTRY_SEED_HISTORY_SCHEMA_MISMATCH: required columns are missing"
  src\migrations\runner.py:3132:            "INDUSTRY_SEED_HISTORY_SCHEMA_MISMATCH: required version/hash checks or
primary key are missing"
  src\migrations\runner.py:3133:        )
  src\migrations\runner.py:3134:
> src\migrations\runner.py:3135:    trigger_rows = connection.execute(text(
  src\migrations\runner.py:3136:        "SELECT name, sql FROM sqlite_master WHERE type='trigger' "
  src\migrations\runner.py:3137:        "AND name IN ("
  src\migrations\runner.py:3138:        "'trg_industry_catalog_seed_history_no_update', "
  src\migrations\runner.py:3139:        "'trg_industry_catalog_seed_history_no_delete', "
  src\migrations\runner.py:3140:        "'trg_industry_catalog_seed_history_monotonic_insert'"
  src\migrations\runner.py:3166:
  src\migrations\runner.py:3167:
  src\migrations\runner.py:3168:
> src\migrations\runner.py:3169:def _apply_application_authentication_connection(connection: Connection) -> None:
  src\migrations\runner.py:3170:    """Create local desktop user accounts and revocable login sessions."""
> src\migrations\runner.py:3171:    if connection.dialect.name != "sqlite":
  src\migrations\runner.py:3172:        raise RuntimeError("APPLICATION_AUTH_UNSUPPORTED_DIALECT")
> src\migrations\runner.py:3173:    Base.metadata.create_all(bind=connection, tables=[
  src\migrations\runner.py:3174:        Base.metadata.tables["application_users"],
  src\migrations\runner.py:3175:        Base.metadata.tables["application_sessions"],
  src\migrations\runner.py:3176:    ])
> src\migrations\runner.py:3177:    user_columns = {column["name"] for column in
inspect(connection).get_columns("application_users")}
  src\migrations\runner.py:3178:    required_users = {
  src\migrations\runner.py:3179:        "user_id", "username", "display_name", "password_salt", "password_hash",
  src\migrations\runner.py:3180:        "role", "is_active", "failed_login_attempts", "locked_until",
  src\migrations\runner.py:3181:        "created_at", "updated_at", "last_login_at",
  src\migrations\runner.py:3182:    }
  src\migrations\runner.py:3183:    if not required_users.issubset(user_columns):
  src\migrations\runner.py:3184:        raise RuntimeError("APPLICATION_AUTH_SCHEMA_MISMATCH")
> src\migrations\runner.py:3185:    session_columns = {column["name"] for column in
inspect(connection).get_columns("application_sessions")}
  src\migrations\runner.py:3186:    required_sessions = {
  src\migrations\runner.py:3187:        "session_id", "user_id", "token_sha256", "created_at", "expires_at",
"revoked_at",
  src\migrations\runner.py:3188:    }
  src\migrations\runner.py:3189:    if not required_sessions.issubset(session_columns):
  src\migrations\runner.py:3190:        raise RuntimeError("APPLICATION_SESSION_SCHEMA_MISMATCH")
> src\migrations\runner.py:3191:    connection.exec_driver_sql(
  src\migrations\runner.py:3192:        "CREATE TRIGGER IF NOT EXISTS trg_application_user_identity_immutable "
  src\migrations\runner.py:3193:        "BEFORE UPDATE OF username, display_name, password_salt, created_at ON
application_users "
  src\migrations\runner.py:3194:        "BEGIN SELECT RAISE(ABORT,'APPLICATION_USER_IDENTITY_IMMUTABLE'); END"
  src\migrations\runner.py:3195:    )
> src\migrations\runner.py:3196:    connection.exec_driver_sql(
  src\migrations\runner.py:3197:        "CREATE TRIGGER IF NOT EXISTS trg_application_user_no_delete "
  src\migrations\runner.py:3198:        "BEFORE DELETE ON application_users "
  src\migrations\runner.py:3199:        "BEGIN SELECT RAISE(ABORT,'APPLICATION_USER_DELETE_FORBIDDEN'); END"
  src\migrations\runner.py:3200:    )
> src\migrations\runner.py:3201:    connection.exec_driver_sql(
  src\migrations\runner.py:3202:        "CREATE TRIGGER IF NOT EXISTS trg_application_session_update_guard "
  src\migrations\runner.py:3203:        "BEFORE UPDATE ON application_sessions WHEN "
  src\migrations\runner.py:3204:        "NEW.session_id!=OLD.session_id OR NEW.user_id!=OLD.user_id "
  src\migrations\runner.py:3205:        "OR NEW.token_sha256!=OLD.token_sha256 OR NEW.created_at!=OLD.created_at "
  src\migrations\runner.py:3206:        "OR NEW.expires_at!=OLD.expires_at OR OLD.revoked_at IS NOT NULL "
  src\migrations\runner.py:3207:        "OR NEW.revoked_at IS NULL "
  src\migrations\runner.py:3208:        "BEGIN SELECT RAISE(ABORT,'APPLICATION_SESSION_IMMUTABLE'); END"
  src\migrations\runner.py:3209:    )
> src\migrations\runner.py:3210:    connection.exec_driver_sql(
  src\migrations\runner.py:3211:        "CREATE TRIGGER IF NOT EXISTS trg_application_session_no_delete "
  src\migrations\runner.py:3212:        "BEFORE DELETE ON application_sessions "
  src\migrations\runner.py:3213:        "BEGIN SELECT RAISE(ABORT,'APPLICATION_SESSION_DELETE_FORBIDDEN'); END"
  src\migrations\runner.py:3214:    )
  src\migrations\runner.py:3215:
  src\migrations\runner.py:3217:def _migration_list() -> Iterable[Migration]:
  src\migrations\runner.py:3218:    """Current clean-install path. Historical v9 recovery uses a separate path."""
  src\migrations\runner.py:3219:    return (
> src\migrations\runner.py:3220:        Migration(1, "baseline_schema", apply_connection=_apply_baseline_connection),
> src\migrations\runner.py:3221:        Migration(2, "mapping_and_derived_schema",
apply_connection=_apply_mapping_and_derived_schema_connection),
> src\migrations\runner.py:3222:        Migration(3, "normalized_fact_multi_source_provenance",
apply_connection=_apply_normalized_provenance_schema_connection),
> src\migrations\runner.py:3223:        Migration(4, "one_current_report_version",
apply_connection=_apply_report_current_version_index_connection),
> src\migrations\runner.py:3224:        Migration(5, "market_daily_jalali_components",
apply_connection=_apply_market_daily_jalali_components_connection),
> src\migrations\runner.py:3225:        Migration(6, "fx_rates_jalali_components",
apply_connection=_apply_fx_rates_jalali_components_connection),
> src\migrations\runner.py:3226:        Migration(7, "forecast_version_repository",
apply_connection=_apply_forecast_version_repository_connection),
> src\migrations\runner.py:3227:        Migration(8, "remove_forecast_output_persistence",
apply_connection=_apply_remove_forecast_output_persistence_connection),
> src\migrations\runner.py:3228:        Migration(9, "canonical_jalali_excel_writer",
apply_connection=_apply_canonical_jalali_excel_schema_connection),
> src\migrations\runner.py:3229:        Migration(10, "market_fx_approval_scope_schema",
apply_connection=_apply_market_fx_approval_scope_schema_connection),
> src\migrations\runner.py:3230:        Migration(11, "canonical_share_history",
apply_connection=_apply_canonical_share_history_connection),
> src\migrations\runner.py:3231:        Migration(12, "valid_jalali_and_derived_input_guards",
apply_connection=_apply_valid_jalali_and_derived_input_guards_connection),
> src\migrations\runner.py:3232:        Migration(13, "company_report_template_catalog",
apply_connection=_apply_company_report_template_catalog_connection),
> src\migrations\runner.py:3233:        Migration(14, "template_catalog_guard_hardening",
apply_connection=_apply_template_catalog_guard_hardening_connection),
> src\migrations\runner.py:3234:        Migration(15, "template_catalog_mutation_hardening",
apply_connection=_apply_template_catalog_mutation_hardening_connection),
> src\migrations\runner.py:3235:        Migration(16, "canonical_value_conversion_policy",
apply_connection=_apply_canonical_value_conversion_policy_connection),
> src\migrations\runner.py:3236:        Migration(17, "shared_bank_template_scope",
apply_connection=_apply_shared_bank_template_scope_connection, sqlite_foreign_keys_off=True),
> src\migrations\runner.py:3237:        Migration(18, "forecast_output_persistence_removed_final",
apply_connection=_apply_remove_forecast_output_persistence_final_connection),
> src\migrations\runner.py:3238:        Migration(19, "nullable_check_integrity_guards",
apply_connection=_apply_nullable_integrity_guards_connection),
> src\migrations\runner.py:3239:        Migration(20, "migration_2_foreign_key_retrofit",
apply_connection=_apply_migration_2_foreign_key_retrofit_connection, sqlite_foreign_keys_off=True),
> src\migrations\runner.py:3240:        Migration(21, "industry_catalog_seed_history",
apply_connection=_apply_industry_catalog_seed_history_connection),
> src\migrations\runner.py:3241:        Migration(22, "manual_share_observation_audit",
apply_connection=_apply_manual_share_observation_audit_connection),
> src\migrations\runner.py:3242:        Migration(23, "versioned_feed_profile_catalog",
apply_connection=_apply_feed_profile_catalog_connection),
> src\migrations\runner.py:3243:        Migration(24, "market_csv_source_columns",
apply_connection=_apply_market_csv_source_columns_connection),
> src\migrations\runner.py:3244:        Migration(25, "market_daily_correction_workflow",
apply_connection=_apply_market_correction_workflow_connection),
> src\migrations\runner.py:3245:        Migration(26, "application_user_authentication",
apply_connection=_apply_application_authentication_connection),
> src\migrations\runner.py:3246:        Migration(27, "historical_share_effective_dates_before_onboarding",
apply_connection=_apply_historical_share_effective_dates_connection),
  src\migrations\runner.py:3247:    )
  src\migrations\runner.py:3248:
  src\migrations\runner.py:3249:
  src\migrations\runner.py:3250:def _legacy_v9_recovery_migration_list() -> tuple[Migration, ...]:
  src\migrations\runner.py:3251:    """Forward-only continuation for databases whose historical v9 was source
metadata."""
  src\migrations\runner.py:3252:    return (
> src\migrations\runner.py:3253:        Migration(10, "canonical_jalali_excel_writer_after_legacy_v9",
apply_connection=_apply_canonical_jalali_excel_schema_connection),
> src\migrations\runner.py:3254:        Migration(11, "market_fx_approval_scope_schema_after_legacy_v9",
apply_connection=_apply_market_fx_approval_scope_schema_connection),
> src\migrations\runner.py:3255:        Migration(12, "canonical_share_history_after_legacy_v9",
apply_connection=_apply_canonical_share_history_connection),
> src\migrations\runner.py:3256:        Migration(13, "valid_jalali_and_derived_input_guards_after_legacy_v9",
apply_connection=_apply_valid_jalali_and_derived_input_guards_connection),
> src\migrations\runner.py:3257:        Migration(14, "company_report_template_catalog_after_legacy_v9",
apply_connection=_apply_company_report_template_catalog_connection),
> src\migrations\runner.py:3258:        Migration(15, "template_catalog_guard_hardening_after_legacy_v9",
apply_connection=_apply_template_catalog_guard_hardening_connection),
> src\migrations\runner.py:3259:        Migration(16, "template_catalog_mutation_hardening_after_legacy_v9",
apply_connection=_apply_template_catalog_mutation_hardening_connection),
> src\migrations\runner.py:3260:        Migration(17, "canonical_value_conversion_policy_after_legacy_v9",
apply_connection=_apply_canonical_value_conversion_policy_connection),
> src\migrations\runner.py:3261:        Migration(18, "shared_bank_template_scope_after_legacy_v9",
apply_connection=_apply_shared_bank_template_scope_connection, sqlite_foreign_keys_off=True),
> src\migrations\runner.py:3262:        Migration(19, "forecast_output_persistence_removed_final_after_legacy_v9",
apply_connection=_apply_remove_forecast_output_persistence_final_connection),
> src\migrations\runner.py:3263:        Migration(20, "nullable_check_integrity_guards_after_legacy_v9",
apply_connection=_apply_nullable_integrity_guards_connection),
> src\migrations\runner.py:3264:        Migration(21, "migration_2_foreign_key_retrofit_after_legacy_v9",
apply_connection=_apply_migration_2_foreign_key_retrofit_connection, sqlite_foreign_keys_off=True),
> src\migrations\runner.py:3265:        Migration(22, "industry_catalog_seed_history_after_legacy_v9",
apply_connection=_apply_industry_catalog_seed_history_connection),
> src\migrations\runner.py:3266:        Migration(23, "manual_share_observation_audit_after_legacy_v9",
apply_connection=_apply_manual_share_observation_audit_connection),
> src\migrations\runner.py:3267:        Migration(24, "versioned_feed_profile_catalog_after_legacy_v9",
apply_connection=_apply_feed_profile_catalog_connection),
> src\migrations\runner.py:3268:        Migration(25, "market_csv_source_columns_after_legacy_v9",
apply_connection=_apply_market_csv_source_columns_connection),
> src\migrations\runner.py:3269:        Migration(26, "market_daily_correction_workflow_after_legacy_v9",
apply_connection=_apply_market_correction_workflow_connection),
> src\migrations\runner.py:3270:        Migration(27, "application_user_authentication_after_legacy_v9",
apply_connection=_apply_application_authentication_connection),
> src\migrations\runner.py:3271:        Migration(28,
"historical_share_effective_dates_before_onboarding_after_legacy_v9",
apply_connection=_apply_historical_share_effective_dates_connection),
  src\migrations\runner.py:3272:    )
  src\migrations\runner.py:3273:
  src\migrations\runner.py:3274:
  src\migrations\runner.py:3275:
  src\migrations\runner.py:3276:def _validate_migration_history_prefix(engine: Engine, *, current_version: int,
legacy_v9: bool) -> None:
  src\migrations\runner.py:3277:    """Require the recorded ledger to be the exact contiguous prefix of one lineage."""
> src\migrations\runner.py:3278:    with engine.connect() as connection:
> src\migrations\runner.py:3279:        rows = connection.execute(text(
  src\migrations\runner.py:3280:            "SELECT version, name FROM schema_migrations ORDER BY version"
  src\migrations\runner.py:3281:        )).all()
  src\migrations\runner.py:3282:
  src\migrations\runner.py:3283:    actual_versions = [int(version) for version, _name in rows]
  src\migrations\runner.py:3284:    if actual_versions != list(range(1, current_version + 1)):
  src\migrations\runner.py:3323:
  src\migrations\runner.py:3324:    def current_version(self) -> int:
  src\migrations\runner.py:3325:        _ensure_migration_table(self.engine)
> src\migrations\runner.py:3326:        with self.engine.connect() as connection:
> src\migrations\runner.py:3327:            value = connection.execute(text("SELECT MAX(version) FROM
schema_migrations")).scalar()
  src\migrations\runner.py:3328:        return int(value or 0)
  src\migrations\runner.py:3329:
  src\migrations\runner.py:3330:    def upgrade(self) -> int:
  src\migrations\runner.py:3331:        _ensure_migration_table(self.engine)
  src\migrations\runner.py:3332:        current = self.current_version()
  src\migrations\runner.py:3333:
> src\migrations\runner.py:3334:        with self.engine.connect() as connection:
> src\migrations\runner.py:3335:            v9_name = connection.execute(text(
  src\migrations\runner.py:3336:                "SELECT name FROM schema_migrations WHERE version = 9"
  src\migrations\runner.py:3337:            )).scalar_one_or_none() if current >= 9 else None
  src\migrations\runner.py:3338:
  src\migrations\runner.py:3339:        if current >= 9 and v9_name not in {
  src\migrations\runner.py:3340:            "canonical_jalali_excel_writer",
  src\migrations\runner.py:3357:        )
  src\migrations\runner.py:3358:
  src\migrations\runner.py:3359:        if current == 0 and _baseline_exists(self.engine):
> src\migrations\runner.py:3360:            with self.engine.begin() as connection:
> src\migrations\runner.py:3361:                connection.execute(
  src\migrations\runner.py:3362:                    _INSERT_MIGRATION,
  src\migrations\runner.py:3363:                    {"version": 1, "name": "legacy_baseline", "applied_at":
_utc_now_naive()},
  src\migrations\runner.py:3364:                )
  src\migrations\runner.py:3365:            current = 1
  src\migrations\runner.py:3366:
  src\migrations\runner.py:3367:        for migration in migrations:
  src\migrations\runner.py:3368:            if migration.version <= current:
  src\migrations\runner.py:3369:                continue
> src\migrations\runner.py:3370:            if migration.apply_connection is not None:
> src\migrations\runner.py:3371:                _execute_connection_migration(self.engine, migration)
  src\migrations\runner.py:3372:            else:
  src\migrations\runner.py:3373:                if migration.apply is None:
  src\migrations\runner.py:3374:                    raise RuntimeError("MIGRATION_CALLBACK_MISSING")
  src\migrations\runner.py:3375:                migration.apply(self.engine)
> src\migrations\runner.py:3376:                with self.engine.begin() as connection:
> src\migrations\runner.py:3377:                    connection.execute(
  src\migrations\runner.py:3378:                        _INSERT_MIGRATION,
  src\migrations\runner.py:3379:                        {"version": migration.version, "name": migration.name,
"applied_at": _utc_now_naive()},
  src\migrations\runner.py:3380:                    )
  src\migrations\runner.py:3381:            current = migration.version
  src\migrations\runner.py:3382:        return current

===== INSTALLED TRIGGER DEFINITIONS =====

===== market_daily =====

--- trg_market_jalali_identity_insert_complete ---
CREATE TRIGGER "trg_market_jalali_identity_insert_complete" BEFORE INSERT ON "market_daily" WHEN (NEW.jalali_year IS NULL AND (NEW.jalali_month IS NOT NULL OR NEW.jalali_day IS NOT NULL)) OR (NEW.jalali_month IS NULL AND (NEW.jalali_year IS NOT NULL OR NEW.jalali_day IS NOT NULL)) OR (NEW.jalali_day IS NULL AND (NEW.jalali_year IS NOT NULL OR NEW.jalali_month IS NOT NULL)) BEGIN SELECT RAISE(ABORT, 'JALALI_IDENTITY_INCOMPLETE'); END

--- trg_market_jalali_identity_update_complete ---
CREATE TRIGGER "trg_market_jalali_identity_update_complete" BEFORE UPDATE ON "market_daily" WHEN (NEW.jalali_year IS NULL AND (NEW.jalali_month IS NOT NULL OR NEW.jalali_day IS NOT NULL)) OR (NEW.jalali_month IS NULL AND (NEW.jalali_year IS NOT NULL OR NEW.jalali_day IS NOT NULL)) OR (NEW.jalali_day IS NULL AND (NEW.jalali_year IS NOT NULL OR NEW.jalali_month IS NOT NULL)) BEGIN SELECT RAISE(ABORT, 'JALALI_IDENTITY_INCOMPLETE'); END

--- trg_market_jalali_valid_insert ---
CREATE TRIGGER "trg_market_jalali_valid_insert" BEFORE INSERT ON "market_daily" WHEN NOT (NEW."jalali_year" IS NULL AND NEW."jalali_month" IS NULL AND NEW."jalali_day" IS NULL) AND NOT ((CASE WHEN typeof(NEW."jalali_year") = 'integer' AND NEW."jalali_year" BETWEEN 1 AND 9377 AND typeof(NEW."jalali_month") = 'integer' AND NEW."jalali_month" BETWEEN 1 AND 12 AND typeof(NEW."jalali_day") = 'integer' AND NEW."jalali_day" BETWEEN 1 AND 31 THEN CASE WHEN NEW."jalali_month" BETWEEN 1 AND 6 THEN 1 WHEN NEW."jalali_month" BETWEEN 7 AND 11 THEN CASE WHEN NEW."jalali_day" <= 30 THEN 1 ELSE 0 END WHEN NEW."jalali_month" = 12 THEN CASE WHEN NEW."jalali_day" <= 29 OR (NEW."jalali_day" = 30 AND ((NEW."jalali_year" % 33) IN (1,5,9,13,17,22,26,30))) THEN 1 ELSE 0 END ELSE 0 END ELSE 0 END) = 1) BEGIN SELECT RAISE(ABORT, 'INVALID_JALALI_DATE'); END

--- trg_market_jalali_valid_update ---
CREATE TRIGGER "trg_market_jalali_valid_update" BEFORE UPDATE ON "market_daily" WHEN NOT (NEW."jalali_year" IS NULL AND NEW."jalali_month" IS NULL AND NEW."jalali_day" IS NULL) AND NOT ((CASE WHEN typeof(NEW."jalali_year") = 'integer' AND NEW."jalali_year" BETWEEN 1 AND 9377 AND typeof(NEW."jalali_month") = 'integer' AND NEW."jalali_month" BETWEEN 1 AND 12 AND typeof(NEW."jalali_day") = 'integer' AND NEW."jalali_day" BETWEEN 1 AND 31 THEN CASE WHEN NEW."jalali_month" BETWEEN 1 AND 6 THEN 1 WHEN NEW."jalali_month" BETWEEN 7 AND 11 THEN CASE WHEN NEW."jalali_day" <= 30 THEN 1 ELSE 0 END WHEN NEW."jalali_month" = 12 THEN CASE WHEN NEW."jalali_day" <= 29 OR (NEW."jalali_day" = 30 AND ((NEW."jalali_year" % 33) IN (1,5,9,13,17,22,26,30))) THEN 1 ELSE 0 END ELSE 0 END ELSE 0 END) = 1) BEGIN SELECT RAISE(ABORT, 'INVALID_JALALI_DATE'); END

===== fx_rates =====

--- trg_fx_jalali_identity_insert_complete ---
CREATE TRIGGER "trg_fx_jalali_identity_insert_complete" BEFORE INSERT ON "fx_rates" WHEN (NEW.jalali_year IS NULL AND (NEW.jalali_month IS NOT NULL OR NEW.jalali_day IS NOT NULL)) OR (NEW.jalali_month IS NULL AND (NEW.jalali_year IS NOT NULL OR NEW.jalali_day IS NOT NULL)) OR (NEW.jalali_day IS NULL AND (NEW.jalali_year IS NOT NULL OR NEW.jalali_month IS NOT NULL)) BEGIN SELECT RAISE(ABORT, 'JALALI_IDENTITY_INCOMPLETE'); END

--- trg_fx_jalali_identity_update_complete ---
CREATE TRIGGER "trg_fx_jalali_identity_update_complete" BEFORE UPDATE ON "fx_rates" WHEN (NEW.jalali_year IS NULL AND (NEW.jalali_month IS NOT NULL OR NEW.jalali_day IS NOT NULL)) OR (NEW.jalali_month IS NULL AND (NEW.jalali_year IS NOT NULL OR NEW.jalali_day IS NOT NULL)) OR (NEW.jalali_day IS NULL AND (NEW.jalali_year IS NOT NULL OR NEW.jalali_month IS NOT NULL)) BEGIN SELECT RAISE(ABORT, 'JALALI_IDENTITY_INCOMPLETE'); END

--- trg_fx_jalali_valid_insert ---
CREATE TRIGGER "trg_fx_jalali_valid_insert" BEFORE INSERT ON "fx_rates" WHEN NOT (NEW."jalali_year" IS NULL AND NEW."jalali_month" IS NULL AND NEW."jalali_day" IS NULL) AND NOT ((CASE WHEN typeof(NEW."jalali_year") = 'integer' AND NEW."jalali_year" BETWEEN 1 AND 9377 AND typeof(NEW."jalali_month") = 'integer' AND NEW."jalali_month" BETWEEN 1 AND 12 AND typeof(NEW."jalali_day") = 'integer' AND NEW."jalali_day" BETWEEN 1 AND 31 THEN CASE WHEN NEW."jalali_month" BETWEEN 1 AND 6 THEN 1 WHEN NEW."jalali_month" BETWEEN 7 AND 11 THEN CASE WHEN NEW."jalali_day" <= 30 THEN 1 ELSE 0 END WHEN NEW."jalali_month" = 12 THEN CASE WHEN NEW."jalali_day" <= 29 OR (NEW."jalali_day" = 30 AND ((NEW."jalali_year" % 33) IN (1,5,9,13,17,22,26,30))) THEN 1 ELSE 0 END ELSE 0 END ELSE 0 END) = 1) BEGIN SELECT RAISE(ABORT, 'INVALID_JALALI_DATE'); END

--- trg_fx_jalali_valid_update ---
CREATE TRIGGER "trg_fx_jalali_valid_update" BEFORE UPDATE ON "fx_rates" WHEN NOT (NEW."jalali_year" IS NULL AND NEW."jalali_month" IS NULL AND NEW."jalali_day" IS NULL) AND NOT ((CASE WHEN typeof(NEW."jalali_year") = 'integer' AND NEW."jalali_year" BETWEEN 1 AND 9377 AND typeof(NEW."jalali_month") = 'integer' AND NEW."jalali_month" BETWEEN 1 AND 12 AND typeof(NEW."jalali_day") = 'integer' AND NEW."jalali_day" BETWEEN 1 AND 31 THEN CASE WHEN NEW."jalali_month" BETWEEN 1 AND 6 THEN 1 WHEN NEW."jalali_month" BETWEEN 7 AND 11 THEN CASE WHEN NEW."jalali_day" <= 30 THEN 1 ELSE 0 END WHEN NEW."jalali_month" = 12 THEN CASE WHEN NEW."jalali_day" <= 29 OR (NEW."jalali_day" = 30 AND ((NEW."jalali_year" % 33) IN (1,5,9,13,17,22,26,30))) THEN 1 ELSE 0 END ELSE 0 END ELSE 0 END) = 1) BEGIN SELECT RAISE(ABORT, 'INVALID_JALALI_DATE'); END

(analyzer) PS D:\winprojects\analyzer> Get-ChildItem .\src -Recurse -Filter *.py | Select-String -Pattern "_sqlite_jalali_date_valid" -Context 5,12

  src\migrations\runner.py:1240:
  src\migrations\runner.py:1241:
  src\migrations\runner.py:1242:_JALALI_LEAP_REMAINDERS = "1,5,9,13,17,22,26,30"
  src\migrations\runner.py:1243:
  src\migrations\runner.py:1244:
> src\migrations\runner.py:1245:def _sqlite_jalali_date_valid(year: str, month: str, day: str) -> str:
  src\migrations\runner.py:1246:    """SQLite expression matching jdatetime 6.1.1 date validation."""
  src\migrations\runner.py:1247:    leap = f"(({year} % 33) IN ({_JALALI_LEAP_REMAINDERS}))"
  src\migrations\runner.py:1248:    return (
  src\migrations\runner.py:1249:        "(CASE "
  src\migrations\runner.py:1250:        f"WHEN typeof({year}) = 'integer' AND {year} BETWEEN 1 AND 9377 "
  src\migrations\runner.py:1251:        f"AND typeof({month}) = 'integer' AND {month} BETWEEN 1 AND 12 "
  src\migrations\runner.py:1252:        f"AND typeof({day}) = 'integer' AND {day} BETWEEN 1 AND 31 THEN "
  src\migrations\runner.py:1253:        f"CASE WHEN {month} BETWEEN 1 AND 6 THEN 1 "
  src\migrations\runner.py:1254:        f"WHEN {month} BETWEEN 7 AND 11 THEN CASE WHEN {day} <= 30 THEN 1 ELSE 0 END "
  src\migrations\runner.py:1255:        f"WHEN {month} = 12 THEN CASE WHEN {day} <= 29 OR ({day} = 30 AND {leap}) THEN
1 ELSE 0 END "
  src\migrations\runner.py:1256:        "ELSE 0 END ELSE 0 END) = 1"
  src\migrations\runner.py:1257:    )
  src\migrations\runner.py:1317:                    "require explicit resolution; no rows were changed."
  src\migrations\runner.py:1318:                )
  src\migrations\runner.py:1319:
  src\migrations\runner.py:1320:        for table, columns, optional in date_specs:
  src\migrations\runner.py:1321:            year, month, day = columns
> src\migrations\runner.py:1322:            valid = _sqlite_jalali_date_valid(f'"{year}"', f'"{month}"', f'"{day}"')
  src\migrations\runner.py:1323:            if optional:
  src\migrations\runner.py:1324:                incomplete = (
  src\migrations\runner.py:1325:                    f'("{year}" IS NULL OR "{month}" IS NULL OR "{day}" IS NULL) AND '
  src\migrations\runner.py:1326:                    f'NOT ("{year}" IS NULL AND "{month}" IS NULL AND "{day}" IS NULL)'
  src\migrations\runner.py:1327:                )
  src\migrations\runner.py:1328:                invalid = f"({incomplete} OR NOT ({valid}))"
  src\migrations\runner.py:1329:                where = f'("{year}" IS NOT NULL OR "{month}" IS NOT NULL OR "{day}" IS
NOT NULL) AND {invalid}'
  src\migrations\runner.py:1330:            else:
  src\migrations\runner.py:1331:                where = f"NOT {valid}"
  src\migrations\runner.py:1332:            if connection.execute(text(f'SELECT 1 FROM "{table}" WHERE {where} LIMIT
1')).first():
  src\migrations\runner.py:1333:                raise RuntimeError(
  src\migrations\runner.py:1334:                    f"Migration 12 found invalid or incomplete Jalali date data in
{table}; "
  src\migrations\runner.py:1364:            ("canonical_financial_periods", "canonical_period_end", ("end_year",
"end_month", "end_day")),
  src\migrations\runner.py:1365:            ("canonical_share_observations", "share_effective",
("effective_jalali_year", "effective_jalali_month", "effective_jalali_day")),
  src\migrations\runner.py:1366:            ("company_software_lifecycle", "software_use_start",
("software_use_start_jalali_year", "software_use_start_jalali_month", "software_use_start_jalali_day")),
  src\migrations\runner.py:1367:        ):
  src\migrations\runner.py:1368:            y, m, d = (f'NEW."{column}"' for column in cols)
> src\migrations\runner.py:1369:            valid = _sqlite_jalali_date_valid(y, m, d)
  src\migrations\runner.py:1370:            trigger_when = f"NOT ({valid})"
  src\migrations\runner.py:1371:            if table in {"market_daily", "fx_rates"}:
  src\migrations\runner.py:1372:                trigger_when = (
  src\migrations\runner.py:1373:                    f"NOT ({y} IS NULL AND {m} IS NULL AND {d} IS NULL) AND NOT
({valid})"
  src\migrations\runner.py:1374:                )
  src\migrations\runner.py:1375:            for operation in ("INSERT", "UPDATE"):
  src\migrations\runner.py:1376:                trigger = f"trg_{prefix}_jalali_valid_{operation.lower()}"
  src\migrations\runner.py:1377:                connection.exec_driver_sql(
  src\migrations\runner.py:1378:                    f'CREATE TRIGGER IF NOT EXISTS "{trigger}" BEFORE {operation} ON
"{table}" '
  src\migrations\runner.py:1379:                    f"WHEN {trigger_when} BEGIN SELECT RAISE(ABORT,
'INVALID_JALALI_DATE'); END"
  src\migrations\runner.py:1380:                )
  src\migrations\runner.py:1381:
  src\migrations\runner.py:2015:                    "require explicit resolution; no rows were changed."
  src\migrations\runner.py:2016:                )
  src\migrations\runner.py:2017:
  src\migrations\runner.py:2018:        for table, columns, optional in date_specs:
  src\migrations\runner.py:2019:            year, month, day = columns
> src\migrations\runner.py:2020:            valid = _sqlite_jalali_date_valid(f'"{year}"', f'"{month}"', f'"{day}"')
  src\migrations\runner.py:2021:            if optional:
  src\migrations\runner.py:2022:                incomplete = (
  src\migrations\runner.py:2023:                    f'("{year}" IS NULL OR "{month}" IS NULL OR "{day}" IS NULL) AND '
  src\migrations\runner.py:2024:                    f'NOT ("{year}" IS NULL AND "{month}" IS NULL AND "{day}" IS NULL)'
  src\migrations\runner.py:2025:                )
  src\migrations\runner.py:2026:                invalid = f"({incomplete} OR NOT ({valid}))"
  src\migrations\runner.py:2027:                where = f'("{year}" IS NOT NULL OR "{month}" IS NOT NULL OR "{day}" IS
NOT NULL) AND {invalid}'
  src\migrations\runner.py:2028:            else:
  src\migrations\runner.py:2029:                where = f"NOT {valid}"
  src\migrations\runner.py:2030:            if connection.execute(text(f'SELECT 1 FROM "{table}" WHERE {where} LIMIT
1')).first():
  src\migrations\runner.py:2031:                raise RuntimeError(
  src\migrations\runner.py:2032:                    f"Migration 12 found invalid or incomplete Jalali date data in
{table}; "
  src\migrations\runner.py:2062:            ("canonical_financial_periods", "canonical_period_end", ("end_year",
"end_month", "end_day")),
  src\migrations\runner.py:2063:            ("canonical_share_observations", "share_effective",
("effective_jalali_year", "effective_jalali_month", "effective_jalali_day")),
  src\migrations\runner.py:2064:            ("company_software_lifecycle", "software_use_start",
("software_use_start_jalali_year", "software_use_start_jalali_month", "software_use_start_jalali_day")),
  src\migrations\runner.py:2065:        ):
  src\migrations\runner.py:2066:            y, m, d = (f'NEW."{column}"' for column in cols)
> src\migrations\runner.py:2067:            valid = _sqlite_jalali_date_valid(y, m, d)
  src\migrations\runner.py:2068:            trigger_when = f"NOT ({valid})"
  src\migrations\runner.py:2069:            if table in {"market_daily", "fx_rates"}:
  src\migrations\runner.py:2070:                trigger_when = (
  src\migrations\runner.py:2071:                    f"NOT ({y} IS NULL AND {m} IS NULL AND {d} IS NULL) AND NOT
({valid})"
  src\migrations\runner.py:2072:                )
  src\migrations\runner.py:2073:            for operation in ("INSERT", "UPDATE"):
  src\migrations\runner.py:2074:                trigger = f"trg_{prefix}_jalali_valid_{operation.lower()}"
  src\migrations\runner.py:2075:                connection.exec_driver_sql(
  src\migrations\runner.py:2076:                    f'CREATE TRIGGER IF NOT EXISTS "{trigger}" BEFORE {operation} ON
"{table}" '
  src\migrations\runner.py:2077:                    f"WHEN {trigger_when} BEGIN SELECT RAISE(ABORT,
'INVALID_JALALI_DATE'); END"
  src\migrations\runner.py:2078:                )
  src\migrations\runner.py:2079:
  src\tests\test_migration_12_constraints.py:164:def
test_jdatetime_leap_year_rule_matches_sqlite_for_entire_supported_range(migrated_db):
  src\tests\test_migration_12_constraints.py:165:    import jdatetime
  src\tests\test_migration_12_constraints.py:166:
  src\tests\test_migration_12_constraints.py:167:    # Compare the actual Migration 12 SQLite predicate with jdatetime
for every
  src\tests\test_migration_12_constraints.py:168:    # supported year, rather than duplicating the calendar rule in
this test.
> src\tests\test_migration_12_constraints.py:169:    year_expression = migration_runner._sqlite_jalali_date_valid(
  src\tests\test_migration_12_constraints.py:170:        ":year", "12", "30"
  src\tests\test_migration_12_constraints.py:171:    )
  src\tests\test_migration_12_constraints.py:172:    with migrated_db.connect() as connection:
  src\tests\test_migration_12_constraints.py:173:        for year in range(1, 9378):
  src\tests\test_migration_12_constraints.py:174:            accepted_by_library = True
  src\tests\test_migration_12_constraints.py:175:            try:
  src\tests\test_migration_12_constraints.py:176:                jdatetime.date(year, 12, 30)
  src\tests\test_migration_12_constraints.py:177:            except ValueError:
  src\tests\test_migration_12_constraints.py:178:                accepted_by_library = False
  src\tests\test_migration_12_constraints.py:179:
  src\tests\test_migration_12_constraints.py:180:            accepted_by_sqlite = bool(connection.execute(
  src\tests\test_migration_12_constraints.py:181:                text(f"SELECT {year_expression}"),