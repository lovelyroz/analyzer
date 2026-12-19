"""Forward-only retrofit tests for the three Migration-2 SQLite FK gaps."""

import pytest
from sqlalchemy import create_engine, event, inspect, text
from sqlalchemy.exc import IntegrityError

from src.migrations import runner as migration_runner
from src.migrations.runner import Migration, MigrationRunner


def _fk_rows(connection, table):
    return connection.exec_driver_sql(f'PRAGMA foreign_key_list("{table}")').mappings().all()


def _assert_industry_seed_history_schema(connection):
    inspector = inspect(connection)
    columns = {column["name"] for column in inspector.get_columns("industry_catalog_seed_history")}
    assert columns == {"seed_version", "catalog_name", "definition_sha256", "applied_at"}
    assert inspector.get_pk_constraint("industry_catalog_seed_history")["constrained_columns"] == [
        "seed_version"
    ]
    checks = " ".join(
        item.get("sqltext", "")
        for item in inspector.get_check_constraints("industry_catalog_seed_history")
    )
    assert "seed_version > 0" in checks
    assert "length(definition_sha256) = 64" in checks
    trigger_names = set(connection.exec_driver_sql(
        "SELECT name FROM sqlite_master WHERE type='trigger' "
        "AND name LIKE 'trg_industry_catalog_seed_history_%'"
    ).scalars())
    assert trigger_names == {
        "trg_industry_catalog_seed_history_no_update",
        "trg_industry_catalog_seed_history_no_delete",
        "trg_industry_catalog_seed_history_monotonic_insert",
    }


def test_retrofit_adds_exact_foreign_keys_and_preserves_rows_objects_and_actions(tmp_path):
    engine = create_engine(f"sqlite:///{tmp_path / 'fk_retrofit.sqlite'}")
    with engine.begin() as connection:
        connection.exec_driver_sql(
            "CREATE TABLE financial_metrics (metric_id INTEGER PRIMARY KEY AUTOINCREMENT, "
            "metric_code TEXT NOT NULL, parent_metric_id INTEGER, extension_note TEXT)"
        )
        connection.exec_driver_sql(
            "CREATE TABLE raw_financial_facts (raw_fact_id INTEGER PRIMARY KEY)"
        )
        connection.exec_driver_sql(
            "CREATE TABLE mapping_decisions (mapping_decision_id INTEGER PRIMARY KEY)"
        )
        connection.exec_driver_sql(
            "CREATE TABLE normalized_financial_facts (fact_id INTEGER PRIMARY KEY AUTOINCREMENT, "
            "raw_fact_id INTEGER, mapping_decision_id INTEGER, extension_note TEXT)"
        )
        connection.exec_driver_sql(
            "CREATE INDEX ix_financial_metrics_extension ON financial_metrics(extension_note)"
        )
        connection.exec_driver_sql(
            "CREATE INDEX ix_normalized_extension ON normalized_financial_facts(extension_note)"
        )
        connection.exec_driver_sql(
            "CREATE TRIGGER trg_financial_metrics_audit AFTER UPDATE ON financial_metrics "
            "BEGIN SELECT 1; END"
        )
        connection.exec_driver_sql(
            "CREATE TRIGGER trg_normalized_audit AFTER UPDATE ON normalized_financial_facts "
            "BEGIN SELECT 1; END"
        )
        connection.exec_driver_sql(
            "CREATE VIEW v_metric_extension AS "
            "SELECT metric_id,extension_note FROM financial_metrics"
        )
        connection.exec_driver_sql(
            "CREATE TABLE schema_migrations (version INTEGER PRIMARY KEY, "
            "name TEXT NOT NULL, applied_at DATETIME NOT NULL)"
        )
        connection.exec_driver_sql(
            "INSERT INTO financial_metrics VALUES (10,'PARENT',NULL,'keep-parent')"
        )
        connection.exec_driver_sql(
            "INSERT INTO financial_metrics VALUES (11,'CHILD',10,'keep-child')"
        )
        connection.exec_driver_sql("INSERT INTO raw_financial_facts VALUES (20)")
        connection.exec_driver_sql("INSERT INTO mapping_decisions VALUES (30)")
        connection.exec_driver_sql(
            "INSERT INTO normalized_financial_facts VALUES (40,20,30,'keep-fact')"
        )
        connection.exec_driver_sql(
            "UPDATE sqlite_sequence SET seq=500 WHERE name='financial_metrics'"
        )
        connection.exec_driver_sql(
            "UPDATE sqlite_sequence SET seq=600 WHERE name='normalized_financial_facts'"
        )

    with engine.connect() as connection:
        connection.connection.driver_connection.execute("PRAGMA foreign_keys=ON")
        connection.commit()
    migration_runner._execute_connection_migration(
        engine,
        Migration(
            77, "test_fk_retrofit",
            apply_connection=migration_runner._apply_migration_2_foreign_key_retrofit_connection,
            sqlite_foreign_keys_off=True,
        ),
    )

    with engine.connect() as connection:
        assert connection.exec_driver_sql(
            "SELECT metric_id,metric_code,parent_metric_id,extension_note "
            "FROM financial_metrics ORDER BY metric_id"
        ).all() == [
            (10, "PARENT", None, "keep-parent"),
            (11, "CHILD", 10, "keep-child"),
        ]
        assert connection.exec_driver_sql(
            "SELECT fact_id,raw_fact_id,mapping_decision_id,extension_note "
            "FROM normalized_financial_facts"
        ).all() == [(40, 20, 30, "keep-fact")]
        assert {
            "ix_financial_metrics_extension",
            "ix_normalized_extension",
        }.issubset({
            row[0] for row in connection.exec_driver_sql(
                "SELECT name FROM sqlite_master WHERE type='index'"
            )
        })
        assert {
            "trg_financial_metrics_audit",
            "trg_normalized_audit",
        }.issubset({
            row[0] for row in connection.exec_driver_sql(
                "SELECT name FROM sqlite_master WHERE type='trigger'"
            )
        })
        assert connection.exec_driver_sql("PRAGMA foreign_key_check").all() == []
        assert connection.exec_driver_sql(
            "SELECT metric_id,extension_note FROM v_metric_extension ORDER BY metric_id"
        ).all() == [(10, "keep-parent"), (11, "keep-child")]
        assert connection.exec_driver_sql("PRAGMA foreign_keys").scalar_one() == 1
        assert connection.exec_driver_sql(
            "SELECT version,name FROM schema_migrations"
        ).all() == [(77, "test_fk_retrofit")]
        sequences = dict(connection.exec_driver_sql(
            "SELECT name,seq FROM sqlite_sequence WHERE name IN "
            "('financial_metrics','normalized_financial_facts')"
        ).all())
        assert sequences == {"financial_metrics": 500, "normalized_financial_facts": 600}
        assert any(
            row["from"] == "parent_metric_id"
            and row["table"] == "financial_metrics"
            and row["on_delete"].upper() == "SET NULL"
            for row in _fk_rows(connection, "financial_metrics")
        )
        for column, target in (
            ("raw_fact_id", "raw_financial_facts"),
            ("mapping_decision_id", "mapping_decisions"),
        ):
            assert any(
                row["from"] == column and row["table"] == target
                and row["on_delete"].upper() == "NO ACTION"
                for row in _fk_rows(connection, "normalized_financial_facts")
            )

        connection.exec_driver_sql("DELETE FROM financial_metrics WHERE metric_id=10")
        assert connection.exec_driver_sql(
            "SELECT parent_metric_id FROM financial_metrics WHERE metric_id=11"
        ).scalar_one() is None
        with pytest.raises(IntegrityError):
            connection.exec_driver_sql("DELETE FROM raw_financial_facts WHERE raw_fact_id=20")
    engine.dispose()


@pytest.mark.parametrize(
    ("source_table", "source_column", "target_table", "target_column", "orphan_value"),
    [
        ("financial_metrics", "parent_metric_id", "financial_metrics", "metric_id", 999),
        ("normalized_financial_facts", "raw_fact_id", "raw_financial_facts", "raw_fact_id", 998),
        ("normalized_financial_facts", "mapping_decision_id", "mapping_decisions", "mapping_decision_id", 997),
    ],
)
def test_retrofit_orphan_preflight_fails_before_any_rebuild(
    tmp_path, source_table, source_column, target_table, target_column, orphan_value
):
    engine = create_engine(f"sqlite:///{tmp_path / 'orphan.sqlite'}")
    with engine.begin() as connection:
        connection.exec_driver_sql(
            "CREATE TABLE financial_metrics (metric_id INTEGER PRIMARY KEY, parent_metric_id INTEGER)"
        )
        connection.exec_driver_sql(
            "CREATE TABLE raw_financial_facts (raw_fact_id INTEGER PRIMARY KEY)"
        )
        connection.exec_driver_sql(
            "CREATE TABLE mapping_decisions (mapping_decision_id INTEGER PRIMARY KEY)"
        )
        connection.exec_driver_sql(
            "CREATE TABLE normalized_financial_facts (fact_id INTEGER PRIMARY KEY, "
            "raw_fact_id INTEGER, mapping_decision_id INTEGER)"
        )
        connection.exec_driver_sql(
            f'INSERT INTO "{source_table}" ("{source_column}") VALUES (?)',
            (orphan_value,),
        )
    with engine.connect() as connection:
        raw = connection.connection.driver_connection
        raw.execute("PRAGMA foreign_keys=OFF")
        transaction = connection.begin()
        with pytest.raises(RuntimeError, match="MIGRATION_20_FK_RETROFIT_ORPHAN"):
            migration_runner._apply_migration_2_foreign_key_retrofit_connection(connection)
        transaction.rollback()
        raw.execute("PRAGMA foreign_keys=ON")
        assert connection.exec_driver_sql(
            "SELECT 1 FROM sqlite_master WHERE name LIKE '__db_mig_003_%'"
        ).first() is None
        assert not any(
            row["from"] == source_column and row["table"] == target_table
            for row in _fk_rows(connection, source_table)
        )
    engine.dispose()


def test_clean_and_historical_v9_lineages_include_distinct_retrofit_versions(tmp_path, monkeypatch):
    clean_migrations = tuple(migration_runner._migration_list())
    legacy_migrations = tuple(migration_runner._legacy_v9_recovery_migration_list())
    clean_engine = create_engine(f"sqlite:///{tmp_path / 'clean.sqlite'}")
    monkeypatch.setattr(migration_runner, "_migration_list", lambda: clean_migrations[:20])
    assert MigrationRunner(clean_engine).upgrade() == 20
    with clean_engine.connect() as connection:
        # The seed-history table is introduced after the FK retrofit.
        assert "industry_catalog_seed_history" not in inspect(connection).get_table_names()
        preexisting_guards = set(connection.exec_driver_sql(
            "SELECT name FROM sqlite_master WHERE type='trigger' "
            "AND name LIKE 'trg_industry_catalog_seed_history_%'"
        ).scalars())
        assert preexisting_guards == set()
    monkeypatch.setattr(migration_runner, "_migration_list", lambda: clean_migrations)
    assert MigrationRunner(clean_engine).upgrade() == 27
    with clean_engine.connect() as connection:
        assert connection.execute(text(
            "SELECT version,name FROM schema_migrations ORDER BY version"
        )).all()[19] == (20, "migration_2_foreign_key_retrofit")
    assert MigrationRunner(clean_engine).upgrade() == 27
    with clean_engine.connect() as connection:
        assert "industry_catalog_seed_history" in inspect(connection).get_table_names()
        _assert_industry_seed_history_schema(connection)
    clean_engine.dispose()

    legacy_engine = create_engine(f"sqlite:///{tmp_path / 'legacy.sqlite'}")
    monkeypatch.setattr(migration_runner, "_migration_list", lambda: clean_migrations[:8])
    assert MigrationRunner(legacy_engine).upgrade() == 8
    with legacy_engine.begin() as connection:
        connection.execute(text(
            "INSERT INTO schema_migrations(version,name,applied_at) "
            "VALUES (9,'codal_excel_source_metadata','2026-12-17 00:00:00')"
        ))
    monkeypatch.setattr(migration_runner, "_migration_list", lambda: clean_migrations)
    monkeypatch.setattr(
        migration_runner, "_legacy_v9_recovery_migration_list",
        lambda: legacy_migrations,
    )
    assert MigrationRunner(legacy_engine).upgrade() == 28
    with legacy_engine.connect() as connection:
        ledger = connection.execute(text(
            "SELECT version,name FROM schema_migrations ORDER BY version"
        )).all()
        assert ledger[21] == (
            22, "industry_catalog_seed_history_after_legacy_v9"
        )
        assert ledger[-1] == (
            28, "historical_share_effective_dates_before_onboarding_after_legacy_v9"
        )
        assert [row[0] for row in ledger] == list(range(1, 29))
        assert ledger[20] == (21, "migration_2_foreign_key_retrofit_after_legacy_v9")
        assert "industry_catalog_seed_history" in inspect(legacy_engine).get_table_names()
        _assert_industry_seed_history_schema(connection)
    assert MigrationRunner(legacy_engine).upgrade() == 28
    legacy_engine.dispose()



def test_retrofit_rejects_unresolvable_view_before_rebuild(tmp_path):
    engine = create_engine(f"sqlite:///{tmp_path / 'bad_view.sqlite'}")
    with engine.begin() as connection:
        connection.exec_driver_sql(
            "CREATE TABLE financial_metrics (metric_id INTEGER PRIMARY KEY, parent_metric_id INTEGER)"
        )
        connection.exec_driver_sql(
            "CREATE TABLE raw_financial_facts (raw_fact_id INTEGER PRIMARY KEY)"
        )
        connection.exec_driver_sql(
            "CREATE TABLE mapping_decisions (mapping_decision_id INTEGER PRIMARY KEY)"
        )
        connection.exec_driver_sql(
            "CREATE TABLE normalized_financial_facts (fact_id INTEGER PRIMARY KEY, "
            "raw_fact_id INTEGER, mapping_decision_id INTEGER)"
        )
        connection.exec_driver_sql(
            "CREATE VIEW broken_dependency AS SELECT * FROM absent_dependency_table"
        )
    with engine.connect() as connection:
        raw = connection.connection.driver_connection
        raw.execute("PRAGMA foreign_keys=OFF")
        transaction = connection.begin()
        with pytest.raises(RuntimeError, match="MIGRATION_20_FK_RETROFIT_VIEW_UNRESOLVABLE"):
            migration_runner._apply_migration_2_foreign_key_retrofit_connection(connection)
        transaction.rollback()
        raw.execute("PRAGMA foreign_keys=ON")
        assert "financial_metrics" in inspect(connection).get_table_names()
        assert connection.exec_driver_sql(
            "SELECT 1 FROM sqlite_master WHERE name LIKE '__db_mig_003_%'"
        ).first() is None
        assert connection.exec_driver_sql(
            "SELECT name FROM sqlite_master WHERE type='view' AND name='broken_dependency'"
        ).scalar_one() == "broken_dependency"
    engine.dispose()



def test_retrofit_and_ledger_roll_back_together_on_interruption(tmp_path):
    engine = create_engine(f"sqlite:///{tmp_path / 'retrofit_rollback.sqlite'}")
    @event.listens_for(engine, "connect")
    def enable_foreign_keys(dbapi_connection, connection_record):
        dbapi_connection.execute("PRAGMA foreign_keys=ON")

    with engine.begin() as connection:
        connection.exec_driver_sql(
            "CREATE TABLE financial_metrics (metric_id INTEGER PRIMARY KEY, parent_metric_id INTEGER)"
        )
        connection.exec_driver_sql(
            "CREATE TABLE raw_financial_facts (raw_fact_id INTEGER PRIMARY KEY)"
        )
        connection.exec_driver_sql(
            "CREATE TABLE mapping_decisions (mapping_decision_id INTEGER PRIMARY KEY)"
        )
        connection.exec_driver_sql(
            "CREATE TABLE normalized_financial_facts (fact_id INTEGER PRIMARY KEY, "
            "raw_fact_id INTEGER, mapping_decision_id INTEGER)"
        )
        connection.exec_driver_sql(
            "CREATE TABLE schema_migrations (version INTEGER PRIMARY KEY, "
            "name TEXT NOT NULL, applied_at DATETIME NOT NULL)"
        )
        connection.exec_driver_sql("INSERT INTO financial_metrics VALUES (1,NULL)")
        connection.exec_driver_sql("INSERT INTO financial_metrics VALUES (2,1)")
        connection.exec_driver_sql("INSERT INTO raw_financial_facts VALUES (3)")
        connection.exec_driver_sql("INSERT INTO mapping_decisions VALUES (4)")
        connection.exec_driver_sql(
            "INSERT INTO normalized_financial_facts VALUES (5,3,4)"
        )

    def fail_after_rebuild(connection):
        migration_runner._apply_migration_2_foreign_key_retrofit_connection(connection)
        raise RuntimeError("SIMULATED_MIGRATION_INTERRUPTION")

    migration = Migration(
        99, "simulated_fk_retrofit_interruption",
        apply_connection=fail_after_rebuild,
        sqlite_foreign_keys_off=True,
    )
    with pytest.raises(RuntimeError, match="SIMULATED_MIGRATION_INTERRUPTION"):
        migration_runner._execute_connection_migration(engine, migration)

    with engine.connect() as connection:
        assert connection.exec_driver_sql(
            "SELECT metric_id,parent_metric_id FROM financial_metrics ORDER BY metric_id"
        ).all() == [(1, None), (2, 1)]
        assert connection.exec_driver_sql(
            "SELECT fact_id,raw_fact_id,mapping_decision_id FROM normalized_financial_facts"
        ).all() == [(5, 3, 4)]
        assert not any(
            row["from"] == "parent_metric_id"
            for row in _fk_rows(connection, "financial_metrics")
        )
        assert not any(
            row["from"] in {"raw_fact_id", "mapping_decision_id"}
            for row in _fk_rows(connection, "normalized_financial_facts")
        )
        assert connection.exec_driver_sql(
            "SELECT 1 FROM sqlite_master WHERE name LIKE '__db_mig_003_%'"
        ).first() is None
        assert connection.exec_driver_sql(
            "SELECT COUNT(*) FROM schema_migrations"
        ).scalar_one() == 0
        assert connection.exec_driver_sql("PRAGMA foreign_keys").scalar_one() == 1
    engine.dispose()
