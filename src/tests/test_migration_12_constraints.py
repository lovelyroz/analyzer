"""Migration 12 SQLite guards; tests use disposable databases only."""

import pytest
from sqlalchemy import create_engine, inspect, text
from sqlalchemy.exc import DBAPIError, IntegrityError

from src.migrations import runner as migration_runner
from src.migrations.runner import MigrationRunner


@pytest.fixture
def migrated_db(tmp_path):
    engine = create_engine(f"sqlite:///{tmp_path / 'migration12.sqlite'}")
    assert MigrationRunner(engine).upgrade() == 29
    yield engine
    engine.dispose()



def test_historical_share_effective_date_may_precede_software_onboarding(migrated_db):
    with migrated_db.begin() as connection:
        connection.execute(text(
            "INSERT INTO company_software_lifecycle "
            "(company_id,software_use_start_jalali_year,software_use_start_jalali_month,"
            "software_use_start_jalali_day) VALUES (901,1405,9,28)"
        ))
        connection.execute(text(
            "INSERT INTO canonical_share_observations "
            "(company_id,shares_outstanding,effective_jalali_year,effective_jalali_month,"
            "effective_jalali_day,recorded_by,change_reason) "
            "VALUES (901,1000000,1404,8,20,'test-operator','Historical legal baseline')"
        ))
        row = connection.execute(text(
            "SELECT effective_jalali_year,effective_jalali_month,effective_jalali_day "
            "FROM canonical_share_observations WHERE company_id=901"
        )).one()
        assert tuple(row) == (1404, 8, 20)


def test_historical_share_guard_still_requires_lifecycle_row(migrated_db):
    with pytest.raises(DBAPIError, match="COMPANY_SOFTWARE_USE_START_REQUIRED"):
        with migrated_db.begin() as connection:
            connection.execute(text(
                "INSERT INTO canonical_share_observations "
                "(company_id,shares_outstanding,effective_jalali_year,effective_jalali_month,"
                "effective_jalali_day,recorded_by,change_reason) "
                "VALUES (902,1000000,1404,8,20,'test-operator','Missing lifecycle')"
            ))


def _migration_prefix(monkeypatch, count):
    migrations = tuple(migration_runner._migration_list())
    monkeypatch.setattr(migration_runner, "_migration_list", lambda: migrations[:count])
    return migrations


@pytest.mark.parametrize("source_column,other_column", [
    ("normalized_fact_id", "derived_input_fact_id"),
    ("derived_input_fact_id", "normalized_fact_id"),
])
def test_migration12_partial_indexes_enforce_both_source_branches(
    migrated_db, source_column, other_column,
):
    with migrated_db.begin() as connection:
        connection.execute(text(
            f"INSERT INTO derived_financial_fact_inputs "
            f"(derived_fact_id,{source_column},{other_column},input_role) VALUES "
            "(10,20,NULL,'REVENUE')"
        ))
        with connection.begin_nested():
            with pytest.raises(IntegrityError):
                connection.execute(text(
                    f"INSERT INTO derived_financial_fact_inputs "
                    f"(derived_fact_id,{source_column},{other_column},input_role) VALUES "
                    "(10,20,NULL,'REVENUE')"
                ))
        # Different source IDs and the other valid branch remain accepted.
        connection.execute(text(
            f"INSERT INTO derived_financial_fact_inputs "
            f"(derived_fact_id,{source_column},{other_column},input_role) VALUES "
            "(10,21,NULL,'REVENUE')"
        ))
        connection.execute(text(
            f"INSERT INTO derived_financial_fact_inputs "
            f"(derived_fact_id,{other_column},{source_column},input_role) VALUES "
            "(10,30,NULL,'REVENUE')"
        ))


@pytest.mark.parametrize("source_column", ["normalized_fact_id", "derived_input_fact_id"])
def test_migration12_fails_closed_on_preexisting_duplicate_inputs(
    tmp_path, monkeypatch, source_column,
):
    engine = create_engine(f"sqlite:///{tmp_path / (source_column + '.sqlite')}")
    migrations = _migration_prefix(monkeypatch, 11)
    assert MigrationRunner(engine).upgrade() == 11
    other = "derived_input_fact_id" if source_column == "normalized_fact_id" else "normalized_fact_id"
    with engine.begin() as connection:
        # Recreate the pre-migration-12 schema state; active ORM metadata
        # already declares the partial unique indexes installed by migration 12.
        connection.exec_driver_sql("DROP INDEX IF EXISTS uq_derived_input_normalized_source_role")
        connection.exec_driver_sql("DROP INDEX IF EXISTS uq_derived_input_derived_source_role")
        connection.execute(text(
            f"INSERT INTO derived_financial_fact_inputs "
            f"(derived_fact_id,{source_column},{other},input_role) VALUES "
            "(10,20,NULL,'INPUT'),(10,20,NULL,'INPUT')"
        ))
    monkeypatch.setattr(migration_runner, "_migration_list", lambda: migrations)
    with pytest.raises(RuntimeError, match="duplicate existing inputs"):
        MigrationRunner(engine).upgrade()
    with engine.connect() as connection:
        assert connection.execute(text("SELECT COUNT(*) FROM derived_financial_fact_inputs")).scalar_one() == 2
        assert connection.execute(text("SELECT COUNT(*) FROM schema_migrations WHERE version=12")).scalar_one() == 0
    assert not ({"uq_derived_input_normalized_source_role", "uq_derived_input_derived_source_role"}
                & {index["name"] for index in inspect(engine).get_indexes("derived_financial_fact_inputs")})
    engine.dispose()


def test_migration12_checks_existing_dates_before_installing_guards(tmp_path, monkeypatch):
    engine = create_engine(f"sqlite:///{tmp_path / 'old-invalid-date.sqlite'}")
    migrations = _migration_prefix(monkeypatch, 11)
    assert MigrationRunner(engine).upgrade() == 11
    with engine.begin() as connection:
        connection.execute(text(
            "INSERT INTO market_daily(company_id,jalali_year,jalali_month,jalali_day) "
            "VALUES (1,1404,7,31)"
        ))
    monkeypatch.setattr(migration_runner, "_migration_list", lambda: migrations)
    with pytest.raises(RuntimeError, match="invalid or incomplete Jalali date data in market_daily"):
        MigrationRunner(engine).upgrade()
    with engine.connect() as connection:
        assert connection.execute(text("SELECT jalali_day FROM market_daily")).scalar_one() == 31
        assert connection.execute(text("SELECT COUNT(*) FROM schema_migrations WHERE version=12")).scalar_one() == 0
    engine.dispose()


@pytest.mark.parametrize("year,month,day", [
    (1404, 1, 31), (1404, 6, 31), (1404, 7, 30), (1404, 11, 30),
    (1403, 12, 30), (1404, 12, 29), (1405, 12, 29),
    (1406, 12, 29), (1407, 12, 29), (9377, 12, 30),
])
def test_migration12_accepts_real_jalali_dates(migrated_db, year, month, day):
    with migrated_db.begin() as connection:
        connection.execute(text(
            "INSERT INTO market_daily(company_id,jalali_year,jalali_month,jalali_day) "
            "VALUES (:id,:year,:month,:day)"
        ), {"id": year * 100 + month, "year": year, "month": month, "day": day})


@pytest.mark.parametrize("year,month,day", [
    (1404, 7, 31), (1404, 11, 31), (1405, 12, 30),
    (0, 1, 1), (9378, 1, 1), (1404, 0, 1), (1404, 13, 1),
    (1404, 1, 0), (1404, 1, 32),
])
def test_direct_sql_rejects_invalid_market_date(migrated_db, year, month, day):
    with pytest.raises(DBAPIError):
        with migrated_db.begin() as connection:
            connection.execute(text(
                "INSERT INTO market_daily(company_id,jalali_year,jalali_month,jalali_day) "
                "VALUES (1,:year,:month,:day)"
            ), {"year": year, "month": month, "day": day})


def test_jdatetime_leap_year_rule_matches_sqlite_for_entire_supported_range(migrated_db):
    import jdatetime

    # Compare the actual Migration 12 SQLite predicate with jdatetime for every
    # supported year, rather than duplicating the calendar rule in this test.
    year_expression = migration_runner._sqlite_jalali_date_valid(
        ":year", "12", "30"
    )
    with migrated_db.connect() as connection:
        for year in range(1, 9378):
            accepted_by_library = True
            try:
                jdatetime.date(year, 12, 30)
            except ValueError:
                accepted_by_library = False

            accepted_by_sqlite = bool(connection.execute(
                text(f"SELECT {year_expression}"),
                {"year": year},
            ).scalar_one())

            assert accepted_by_sqlite == accepted_by_library, (
                f"Jalali leap-year mismatch for {year}: "
                f"jdatetime={accepted_by_library}, SQLite={accepted_by_sqlite}"
            )

    # Explicitly prove the supported upper boundary and reject values outside it.
    with migrated_db.begin() as connection:
        connection.execute(text(
            "INSERT INTO market_daily(company_id,jalali_year,jalali_month,jalali_day) "
            "VALUES (30001,9377,12,30)"
        ))
        for year in (0, 9378):
            with pytest.raises(DBAPIError):
                connection.execute(text(
                    "INSERT INTO market_daily(company_id,jalali_year,jalali_month,jalali_day) "
                    "VALUES (:id,:year,1,1)"
                ), {"id": 30000 + year, "year": year})


@pytest.mark.parametrize("table,insert_sql,update_sql", [
    ("market_daily",
     "INSERT INTO market_daily(company_id,jalali_year,jalali_month,jalali_day) VALUES (501,1404,1,1)",
     "UPDATE market_daily SET jalali_month=7,jalali_day=31 WHERE company_id=501"),
    ("fx_rates",
     "INSERT INTO fx_rates(jalali_year,jalali_month,jalali_day,currency_from,currency_to,rate,rate_type) VALUES (1404,1,1,'USD','IRR',1,'FREE_MARKET')",
     "UPDATE fx_rates SET jalali_month=7,jalali_day=31 WHERE fx_rate_id=1"),
    ("canonical_financial_periods",
     "INSERT INTO canonical_financial_periods(company_id,temporal_type,start_year,start_month,start_day,end_year,end_month,end_day,months_length) VALUES (502,'INSTANT',1404,1,1,1404,1,1,0)",
     "UPDATE canonical_financial_periods SET start_month=7,start_day=31,end_month=7,end_day=31 WHERE period_id=1"),
    ("canonical_share_observations",
     "INSERT INTO canonical_share_observations(company_id,shares_outstanding,effective_jalali_year,effective_jalali_month,effective_jalali_day,recorded_by,change_reason) VALUES (503,10,1404,1,1,'test-operator','Jalali guard fixture')",
     "UPDATE canonical_share_observations SET effective_jalali_month=7,effective_jalali_day=31 WHERE share_observation_id=1"),
    ("company_software_lifecycle",
     "INSERT INTO company_software_lifecycle(company_id,software_use_start_jalali_year,software_use_start_jalali_month,software_use_start_jalali_day) VALUES (504,1404,1,1)",
     "UPDATE company_software_lifecycle SET software_use_start_jalali_month=7,software_use_start_jalali_day=31 WHERE company_id=504"),
])
def test_direct_sql_insert_and_update_guards_cover_each_jalali_table(
    migrated_db, table, insert_sql, update_sql,
):
    with migrated_db.begin() as connection:
        # A lifecycle row is mandatory for observations. The effective date is
        # independently checked by the Jalali INSERT/UPDATE guards.
        if table == "canonical_share_observations":
            connection.execute(text(
                "INSERT INTO company_software_lifecycle "
                "(company_id,software_use_start_jalali_year,"
                "software_use_start_jalali_month,software_use_start_jalali_day) "
                "VALUES (503,1403,1,1)"
            ))
        connection.execute(text(insert_sql))
        with pytest.raises(DBAPIError):
            connection.execute(text(update_sql))
    with migrated_db.begin() as connection:
        with pytest.raises(DBAPIError):
            connection.execute(text(insert_sql.replace("1404,1,1", "1404,7,31")))


def test_migration12_period_order_trigger_rejects_reversed_dates(migrated_db):
    with migrated_db.begin() as connection:
        with pytest.raises(DBAPIError):
            connection.execute(text(
                "INSERT INTO canonical_financial_periods "
                "(company_id,temporal_type,start_year,start_month,start_day,end_year,end_month,end_day,months_length) "
                "VALUES (1,'DURATION',1404,2,1,1404,1,1,1)"
            ))


def test_migration12_is_idempotent_and_preserves_prior_rows_and_schema(tmp_path, monkeypatch):
    engine = create_engine(f"sqlite:///{tmp_path / 'preservation.sqlite'}")
    migrations = _migration_prefix(monkeypatch, 11)
    assert MigrationRunner(engine).upgrade() == 11
    with engine.begin() as connection:
        connection.execute(text(
            "INSERT INTO market_daily(company_id,jalali_year,jalali_month,jalali_day) VALUES (601,1404,1,1)"
        ))
        before_objects = dict(connection.execute(text(
            "SELECT type || ':' || name, sql FROM sqlite_master "
            "WHERE sql IS NOT NULL AND name NOT LIKE 'sqlite_%'"
        )).all())
    monkeypatch.setattr(migration_runner, "_migration_list", lambda: migrations)
    assert MigrationRunner(engine).upgrade() == 29
    assert MigrationRunner(engine).upgrade() == 29
    with engine.connect() as connection:
        assert connection.execute(text("SELECT COUNT(*) FROM market_daily WHERE company_id=601")).scalar_one() == 1
        assert connection.execute(text("SELECT version FROM schema_migrations ORDER BY version")).scalars().all() == list(range(1, 30))
        after_objects = dict(connection.execute(text(
            "SELECT type || ':' || name, sql FROM sqlite_master "
            "WHERE sql IS NOT NULL AND name NOT LIKE 'sqlite_%'"
        )).all())
    assert all(
        after_objects.get(name) == ddl
        for name, ddl in before_objects.items()
        if name != "trigger:trg_share_observation_insert_guard"
    )
    assert "trigger:trg_share_observation_insert_guard" in after_objects
    assert "COMPANY_SOFTWARE_USE_START_REQUIRED" in after_objects[
        "trigger:trg_share_observation_insert_guard"
    ]
    with engine.connect() as connection:
        triggers = set(connection.execute(text(
            "SELECT name FROM sqlite_master WHERE type='trigger'"
        )).scalars())
    assert "trg_market_jalali_valid_insert" in triggers
    assert "trg_canonical_period_date_order_update" in triggers
    engine.dispose()

