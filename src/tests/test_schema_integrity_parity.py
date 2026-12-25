"""Task 013 direct-SQL integrity parity tests.

Every database is a disposable SQLite file under tmp_path. No application database is opened.
"""
import pytest
from sqlalchemy import create_engine, text
from sqlalchemy.exc import DBAPIError
from sqlalchemy.orm import Session

from src.migrations import runner as migration_runner
from src.migrations.runner import MigrationRunner
from src.models.canonical import CanonicalApproval


@pytest.fixture
def nullable_guard_db(tmp_path):
    engine = create_engine(f"sqlite:///{tmp_path / 'nullable_guards.sqlite'}")
    with engine.begin() as connection:
        connection.exec_driver_sql(
            "CREATE TABLE canonical_financial_periods "
            "(id INTEGER PRIMARY KEY, temporal_type TEXT, months_length INTEGER)"
        )
        connection.exec_driver_sql(
            "CREATE TABLE canonical_financial_facts "
            "(id INTEGER PRIMARY KEY, temporal_type TEXT, duration_basis TEXT, "
            "value_state TEXT, value_integer INTEGER)"
        )
        connection.exec_driver_sql(
            "CREATE TABLE company_table_template "
            "(template_id TEXT PRIMARY KEY, scope_type TEXT, industry_code TEXT)"
        )
        connection.exec_driver_sql(
            "CREATE TABLE company_table_template_version "
            "(id INTEGER PRIMARY KEY, status TEXT, approved_by TEXT, retired_by TEXT)"
        )
    migration_runner._apply_nullable_integrity_guards(engine)
    yield engine
    engine.dispose()


NULL_CASES = (
    ("instant-months",
     "INSERT INTO canonical_financial_periods VALUES (1,'INSTANT',0)",
     "UPDATE canonical_financial_periods SET months_length=NULL WHERE id=1",
     "INSERT INTO canonical_financial_periods VALUES (2,'INSTANT',NULL)"),
    ("duration-basis",
     "INSERT INTO canonical_financial_facts VALUES (1,'DURATION','YTD','REPORTED_VALUE',5)",
     "UPDATE canonical_financial_facts SET duration_basis=NULL WHERE id=1",
     "INSERT INTO canonical_financial_facts VALUES (2,'DURATION',NULL,'REPORTED_VALUE',5)"),
    ("zero-fallback-value",
     "INSERT INTO canonical_financial_facts VALUES (1,'INSTANT',NULL,'REPORTED_VALUE',5)",
     "UPDATE canonical_financial_facts SET value_state='ZERO_FALLBACK',value_integer=NULL WHERE id=1",
     "INSERT INTO canonical_financial_facts VALUES (2,'INSTANT',NULL,'ZERO_FALLBACK',NULL)"),
    ("industry-code",
     "INSERT INTO company_table_template VALUES ('one','COMPANY',NULL)",
     "UPDATE company_table_template SET scope_type='INDUSTRY',industry_code=NULL WHERE template_id='one'",
     "INSERT INTO company_table_template VALUES ('two','INDUSTRY',NULL)"),
    ("approved-actor",
     "INSERT INTO company_table_template_version VALUES (1,'DRAFT',NULL,NULL)",
     "UPDATE company_table_template_version SET status='APPROVED',approved_by=NULL WHERE id=1",
     "INSERT INTO company_table_template_version VALUES (2,'APPROVED',NULL,NULL)"),
    ("retired-actor",
     "INSERT INTO company_table_template_version VALUES (1,'DRAFT',NULL,NULL)",
     "UPDATE company_table_template_version SET status='RETIRED',retired_by=NULL WHERE id=1",
     "INSERT INTO company_table_template_version VALUES (2,'RETIRED',NULL,NULL)"),
)


@pytest.mark.parametrize("case,seed_sql,update_sql,insert_sql", NULL_CASES,
                         ids=[case[0] for case in NULL_CASES])
def test_nullable_integrity_guards_reject_direct_sql_insert_and_update(
    nullable_guard_db, case, seed_sql, update_sql, insert_sql
):
    with nullable_guard_db.begin() as connection:
        connection.exec_driver_sql(seed_sql)
        with pytest.raises(DBAPIError):
            connection.exec_driver_sql(update_sql)
        with pytest.raises(DBAPIError):
            connection.exec_driver_sql(insert_sql)


def test_nullable_integrity_guards_are_idempotent_and_allow_valid_rows(nullable_guard_db):
    migration_runner._apply_nullable_integrity_guards(nullable_guard_db)
    with nullable_guard_db.begin() as connection:
        connection.exec_driver_sql(
            "INSERT INTO canonical_financial_periods VALUES (10,'INSTANT',0)"
        )
        connection.exec_driver_sql(
            "INSERT INTO canonical_financial_facts VALUES (10,'DURATION','YTD','REPORTED_VALUE',10)"
        )
        connection.exec_driver_sql(
            "INSERT INTO company_table_template VALUES ('company','COMPANY',NULL)"
        )
        connection.exec_driver_sql(
            "INSERT INTO company_table_template_version VALUES (10,'DRAFT',NULL,NULL)"
        )
    with nullable_guard_db.connect() as connection:
        count = connection.execute(text(
            "SELECT COUNT(*) FROM sqlite_master WHERE type='trigger' AND name LIKE 'trg_f02_%'"
        )).scalar_one()
    assert count == 12


def test_nullable_integrity_preflight_installs_no_partial_guards(tmp_path):
    engine = create_engine(f"sqlite:///{tmp_path / 'preflight.sqlite'}")
    with engine.begin() as connection:
        connection.exec_driver_sql(
            "CREATE TABLE canonical_financial_periods "
            "(id INTEGER PRIMARY KEY, temporal_type TEXT, months_length INTEGER)"
        )
        connection.exec_driver_sql(
            "CREATE TABLE canonical_financial_facts "
            "(id INTEGER PRIMARY KEY, temporal_type TEXT, duration_basis TEXT, "
            "value_state TEXT, value_integer INTEGER)"
        )
        connection.exec_driver_sql(
            "CREATE TABLE company_table_template "
            "(template_id TEXT PRIMARY KEY, scope_type TEXT, industry_code TEXT)"
        )
        connection.exec_driver_sql(
            "CREATE TABLE company_table_template_version "
            "(id INTEGER PRIMARY KEY, status TEXT, approved_by TEXT, retired_by TEXT)"
        )
        connection.exec_driver_sql(
            "INSERT INTO canonical_financial_periods VALUES (1,'INSTANT',NULL)"
        )
    with pytest.raises(RuntimeError, match="existing INSTANT_MONTHS_LENGTH violation"):
        migration_runner._apply_nullable_integrity_guards(engine)
    with engine.connect() as connection:
        count = connection.execute(text(
            "SELECT COUNT(*) FROM sqlite_master WHERE type='trigger' AND name LIKE 'trg_f02_%'"
        )).scalar_one()
    assert count == 0
    engine.dispose()


def test_canonical_approval_database_defaults_match_metadata_and_both_migrations(
    tmp_path, monkeypatch
):
    metadata_engine = create_engine(f"sqlite:///{tmp_path / 'metadata.sqlite'}")
    CanonicalApproval.__table__.create(metadata_engine)
    clean_engine = create_engine(f"sqlite:///{tmp_path / 'clean.sqlite'}")
    assert MigrationRunner(clean_engine).upgrade() == 29
    historical_engine = create_engine(f"sqlite:///{tmp_path / 'historical.sqlite'}")
    _upgrade_historical_v9_for_f02(historical_engine, monkeypatch)

    engines = (metadata_engine, clean_engine, historical_engine)
    statement = (
        "INSERT INTO canonical_approvals "
        "(approval_ref,approval_kind,external_identity) "
        "VALUES ('default-parity','template','template:1')"
    )
    for engine in engines:
        with engine.begin() as connection:
            connection.exec_driver_sql(statement)
        with Session(engine) as session:
            session.add(CanonicalApproval(
                approval_ref="orm-default-parity",
                approval_kind="template",
                external_identity="template:orm",
            ))
            session.flush()
            session.commit()

    observed = []
    for engine in engines:
        with engine.connect() as connection:
            observed.append(tuple(connection.execute(text(
                "SELECT is_active,scope_json FROM canonical_approvals "
                "WHERE approval_ref='default-parity'"
            )).one()))
            assert tuple(connection.execute(text(
                "SELECT is_active,scope_json FROM canonical_approvals "
                "WHERE approval_ref='orm-default-parity'"
            )).one()) == (1, "{}")
    assert observed == [(1, "{}"), (1, "{}"), (1, "{}")]

    for engine in engines:
        engine.dispose()


def _upgrade_historical_v9(engine, monkeypatch):
    migrations = tuple(migration_runner._migration_list())
    monkeypatch.setattr(migration_runner, "_migration_list", lambda: migrations[:8])
    assert MigrationRunner(engine).upgrade() == 8
    with engine.begin() as connection:
        connection.exec_driver_sql(
            "ALTER TABLE raw_financial_facts ADD COLUMN source_sheet VARCHAR(200)"
        )
        connection.exec_driver_sql(
            "ALTER TABLE raw_financial_facts ADD COLUMN source_column_header VARCHAR(200)"
        )
        connection.execute(text(
            "INSERT INTO schema_migrations(version,name,applied_at) "
            "VALUES (9,'codal_excel_source_metadata','2026-11-07 11:15:36')"
        ))
    monkeypatch.setattr(migration_runner, "_migration_list", lambda: migrations)
    assert MigrationRunner(engine).upgrade() == 30


@pytest.mark.parametrize("lineage", ["clean", "historical_v9"])
@pytest.mark.parametrize("table", ["market_daily", "fx_rates"])
def test_jalali_guards_reject_invalid_direct_sql_insert_and_update(
    tmp_path, monkeypatch, lineage, table
):
    engine = create_engine(f"sqlite:///{tmp_path / f'{lineage}_{table}.sqlite'}")
    if lineage == "clean":
        assert MigrationRunner(engine).upgrade() == 29
    else:
        _upgrade_historical_v9(engine, monkeypatch)

    with engine.begin() as connection:
        if table == "market_daily":
            connection.exec_driver_sql(
                "INSERT INTO market_daily(company_id,jalali_year,jalali_month,jalali_day) "
                "VALUES (8001,1404,1,1)"
            )
            update_sql = (
                "UPDATE market_daily SET jalali_month=7,jalali_day=31 WHERE company_id=8001"
            )
            insert_sql = (
                "INSERT INTO market_daily(company_id,jalali_year,jalali_month,jalali_day) "
                "VALUES (8002,1404,7,31)"
            )
            valid_sql = (
                "INSERT INTO market_daily(company_id,jalali_year,jalali_month,jalali_day) "
                "VALUES (8003,1403,12,30)"
            )
            impossible_sql = (
                "INSERT INTO market_daily(company_id,jalali_year,jalali_month,jalali_day) "
                "VALUES (8004,1404,12,30)"
            )
            partial_update_sql = (
                "UPDATE market_daily SET jalali_month=NULL WHERE company_id=8001"
            )
            partial_insert_sql = (
                "INSERT INTO market_daily(company_id,jalali_year,jalali_month,jalali_day) "
                "VALUES (8005,1404,1,NULL)"
            )
        else:
            connection.exec_driver_sql(
                "INSERT INTO fx_rates(jalali_year,jalali_month,jalali_day,currency_from,currency_to,rate,rate_type) "
                "VALUES (1404,1,1,'USD','IRR',1,'FREE_MARKET')"
            )
            update_sql = (
                "UPDATE fx_rates SET jalali_month=7,jalali_day=31 WHERE fx_rate_id=1"
            )
            insert_sql = (
                "INSERT INTO fx_rates(jalali_year,jalali_month,jalali_day,currency_from,currency_to,rate,rate_type) "
                "VALUES (1404,7,31,'USD','IRR',1,'FREE_MARKET')"
            )
            valid_sql = (
                "INSERT INTO fx_rates(jalali_year,jalali_month,jalali_day,currency_from,currency_to,rate,rate_type) "
                "VALUES (1403,12,30,'EUR','IRR',1,'FREE_MARKET')"
            )
            impossible_sql = (
                "INSERT INTO fx_rates(jalali_year,jalali_month,jalali_day,currency_from,currency_to,rate,rate_type) "
                "VALUES (1404,12,30,'EUR','USD',1,'FREE_MARKET')"
            )
            partial_update_sql = (
                "UPDATE fx_rates SET jalali_month=NULL WHERE fx_rate_id=1"
            )
            partial_insert_sql = (
                "INSERT INTO fx_rates(jalali_year,jalali_month,jalali_day,currency_from,currency_to,rate,rate_type) "
                "VALUES (1404,1,NULL,'EUR','USD',1,'FREE_MARKET')"
            )
        with pytest.raises(DBAPIError):
            connection.exec_driver_sql(update_sql)
        with pytest.raises(DBAPIError):
            connection.exec_driver_sql(insert_sql)
        connection.exec_driver_sql(valid_sql)
        with pytest.raises(DBAPIError):
            connection.exec_driver_sql(impossible_sql)
        with pytest.raises(DBAPIError):
            connection.exec_driver_sql(partial_update_sql)
        with pytest.raises(DBAPIError):
            connection.exec_driver_sql(partial_insert_sql)
    engine.dispose()


def _upgrade_historical_v9_for_f02(engine, monkeypatch):
    migrations = tuple(migration_runner._migration_list())
    monkeypatch.setattr(migration_runner, "_migration_list", lambda: migrations[:8])
    assert MigrationRunner(engine).upgrade() == 8
    with engine.begin() as connection:
        connection.exec_driver_sql(
            "ALTER TABLE raw_financial_facts ADD COLUMN source_sheet VARCHAR(200)"
        )
        connection.exec_driver_sql(
            "ALTER TABLE raw_financial_facts ADD COLUMN source_column_header VARCHAR(200)"
        )
        connection.execute(text(
            "INSERT INTO schema_migrations(version,name,applied_at) "
            "VALUES (9,'codal_excel_source_metadata','2026-11-07 11:15:36')"
        ))
    monkeypatch.setattr(migration_runner, "_migration_list", lambda: migrations)
    assert MigrationRunner(engine).upgrade() == 30


@pytest.fixture(params=("metadata", "clean", "historical_v9"))
def f02_lineage_engine(request, tmp_path, monkeypatch):
    from src.core.database import Base

    engine = create_engine(f"sqlite:///{tmp_path / f'f02_{request.param}.sqlite'}")
    if request.param == "metadata":
        Base.metadata.create_all(engine)
        migration_runner._apply_nullable_integrity_guards(engine)
    elif request.param == "clean":
        assert MigrationRunner(engine).upgrade() == 29
    else:
        _upgrade_historical_v9_for_f02(engine, monkeypatch)

    # Migration 16 validates every canonical fact against its FinancialMetric.
    # Seed the metric identities required by the direct-SQL test rows on all
    # three schema lineages (metadata, clean install, and historical-v9).
    with engine.begin() as connection:
        for metric_id in range(1, 5):
            connection.execute(text(
                "INSERT INTO financial_metrics "
                "(metric_id,metric_code,metric_name,category,value_type,flow_or_stock,sign_convention,is_derived) "
                "VALUES (:id,:code,:name,'TEST','CURRENCY_IRR','FLOW','NATURAL',0)"
            ), {
                "id": metric_id,
                "code": f"F02_TEST_{metric_id}",
                "name": f"F02 test {metric_id}",
            })

    migration_runner._apply_nullable_integrity_guards(engine)
    yield engine
    engine.dispose()


F02_BEHAVIOR_CASES = (
    (
        "instant-months",
        "trg_f02_instant_months_length_insert",
        "INSERT INTO canonical_financial_periods "
        "(period_id,company_id,temporal_type,start_year,start_month,start_day,"
        "end_year,end_month,end_day,months_length) "
        "VALUES (1,1,'INSTANT',1404,1,1,1404,1,1,0)",
        "UPDATE canonical_financial_periods SET months_length=NULL WHERE period_id=1",
        "INSERT INTO canonical_financial_periods "
        "(period_id,company_id,temporal_type,start_year,start_month,start_day,"
        "end_year,end_month,end_day,months_length) "
        "VALUES (2,1,'INSTANT',1404,1,2,1404,1,2,NULL)",
    ),
    (
        "duration-basis",
        "trg_f02_duration_basis_insert",
        "INSERT INTO canonical_financial_facts "
        "(fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,"
        "duration_basis,value_integer,value_state,value_origin,source_unit,source_currency,source_scale,"
        "scenario,value_conversion_policy) "
        "VALUES (1,1,1,1,1,'DURATION','YTD',5,'REPORTED_VALUE','SOURCE_REPORTED','UNIT','IRR','1',"
        "'ACTUAL','BANK_MONETARY_MILLION_RIAL_TO_RIAL_V1')",
        "UPDATE canonical_financial_facts SET duration_basis=NULL WHERE fact_id=1",
        "INSERT INTO canonical_financial_facts "
        "(fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,"
        "duration_basis,value_integer,value_state,value_origin,source_unit,source_currency,source_scale,"
        "scenario,value_conversion_policy) "
        "VALUES (2,2,2,2,2,'DURATION',NULL,5,'REPORTED_VALUE','SOURCE_REPORTED','UNIT','IRR','1',"
        "'ACTUAL','BANK_MONETARY_MILLION_RIAL_TO_RIAL_V1')",
    ),
    (
        "zero-fallback-value",
        "trg_f02_zero_fallback_value_insert",
        "INSERT INTO canonical_financial_facts "
        "(fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,"
        "duration_basis,value_integer,value_state,value_origin,source_unit,source_currency,source_scale,"
        "scenario,value_conversion_policy) "
        "VALUES (1,1,1,1,1,'INSTANT',NULL,0,'ZERO_FALLBACK','ZERO_FALLBACK','UNIT','IRR','1',"
        "'ACTUAL','BANK_MONETARY_MILLION_RIAL_TO_RIAL_V1')",
        "UPDATE canonical_financial_facts SET value_integer=NULL WHERE fact_id=1",
        "INSERT INTO canonical_financial_facts "
        "(fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,"
        "duration_basis,value_integer,value_state,value_origin,source_unit,source_currency,source_scale,"
        "scenario,value_conversion_policy) "
        "VALUES (2,2,2,2,2,'INSTANT',NULL,NULL,'ZERO_FALLBACK','ZERO_FALLBACK','UNIT','IRR','1',"
        "'ACTUAL','BANK_MONETARY_MILLION_RIAL_TO_RIAL_V1')",
    ),
    (
        "industry-code",
        "trg_f02_industry_scope_code_insert",
        "INSERT INTO company_table_template "
        "(template_id,scope_type,company_id,industry_code,report_type_id,created_at,created_by) "
        "VALUES ('seed','COMPANY',1,NULL,'R',CURRENT_TIMESTAMP,'test')",
        "UPDATE company_table_template SET scope_type='INDUSTRY' WHERE template_id='seed'",
        "INSERT INTO company_table_template "
        "(template_id,scope_type,company_id,industry_code,report_type_id,created_at,created_by) "
        "VALUES ('bad','INDUSTRY',NULL,NULL,'R',CURRENT_TIMESTAMP,'test')",
    ),
    (
        "approved-actor",
        "trg_f02_approved_actor_insert",
        "INSERT INTO company_table_template_version "
        "(template_version_id,template_id,version_number,version_label,status,source_workbook_sha256,"
        "template_sha256,template_schema_version,created_at,created_by) "
        f"VALUES (1,'T',1,'v1','DRAFT','{'a' * 64}','{'b' * 64}',1,CURRENT_TIMESTAMP,'test')",
        "UPDATE company_table_template_version SET status='APPROVED',approved_at=CURRENT_TIMESTAMP,"
        "approval_ref='approval',approved_by=NULL WHERE template_version_id=1",
        "INSERT INTO company_table_template_version "
        "(template_version_id,template_id,version_number,version_label,status,source_workbook_sha256,"
        "template_sha256,template_schema_version,created_at,created_by,approved_at,approval_ref,approved_by) "
        f"VALUES (2,'T2',1,'v1','APPROVED','{'a' * 64}','{'b' * 64}',1,CURRENT_TIMESTAMP,'test',"
        "CURRENT_TIMESTAMP,'approval',NULL)",
    ),
    (
        "retired-actor",
        "trg_f02_retired_actor_insert",
        "INSERT INTO company_table_template_version "
        "(template_version_id,template_id,version_number,version_label,status,source_workbook_sha256,"
        "template_sha256,template_schema_version,created_at,created_by) "
        f"VALUES (1,'T',1,'v1','DRAFT','{'a' * 64}','{'b' * 64}',1,CURRENT_TIMESTAMP,'test')",
        "UPDATE company_table_template_version SET status='RETIRED',retired_at=CURRENT_TIMESTAMP,"
        "retired_by=NULL WHERE template_version_id=1",
        "INSERT INTO company_table_template_version "
        "(template_version_id,template_id,version_number,version_label,status,source_workbook_sha256,"
        "template_sha256,template_schema_version,created_at,created_by,retired_at,retired_by) "
        f"VALUES (2,'T2',1,'v1','RETIRED','{'a' * 64}','{'b' * 64}',1,CURRENT_TIMESTAMP,'test',"
        "CURRENT_TIMESTAMP,NULL)",
    ),
)


@pytest.mark.parametrize(
    "case,trigger_name,seed_sql,update_sql,insert_sql",
    F02_BEHAVIOR_CASES,
    ids=[case[0] for case in F02_BEHAVIOR_CASES],
)
def test_f02_null_variants_are_rejected_on_full_supported_schemas(
    f02_lineage_engine, case, trigger_name, seed_sql, update_sql, insert_sql
):
    with f02_lineage_engine.connect() as connection:
        trigger_exists = connection.execute(text(
            "SELECT 1 FROM sqlite_master WHERE type='trigger' AND name=:name"
        ), {"name": trigger_name}).first()
    assert trigger_exists is not None
    update_trigger = trigger_name.replace("_insert", "_update")
    with f02_lineage_engine.connect() as connection:
        assert connection.execute(text(
            "SELECT 1 FROM sqlite_master WHERE type='trigger' AND name=:name"
        ), {"name": update_trigger}).first() is not None

    with f02_lineage_engine.begin() as connection:
        connection.exec_driver_sql(seed_sql)

    # Remove only unrelated lifecycle/identity guards in this disposable
    # fixture so the UPDATE rejection is attributable to the F-02 trigger.
    unrelated_guards = {
        "industry-code": ("trg_template_identity_immutable",),
        "approved-actor": (
            "trg_template_version_immutable",
            "trg_template_version_lifecycle_transition",
            "trg_template_version_approval_guard",
        ),
        "retired-actor": (
            "trg_template_version_immutable",
            "trg_template_version_lifecycle_transition",
            "trg_template_version_approval_guard",
        ),
    }.get(case, ())
    if unrelated_guards:
        with f02_lineage_engine.begin() as connection:
            for trigger in unrelated_guards:
                connection.exec_driver_sql(f'DROP TRIGGER IF EXISTS "{trigger}"')

    expected_error = {
        "instant-months": "F02_INSTANT_MONTHS_LENGTH_REQUIRED",
        "duration-basis": "F02_DURATION_BASIS_REQUIRED",
        "zero-fallback-value": "F02_ZERO_FALLBACK_VALUE_REQUIRED",
        "industry-code": "F02_INDUSTRY_SCOPE_CODE_REQUIRED",
        "approved-actor": "F02_APPROVED_ACTOR_REQUIRED",
        "retired-actor": "F02_RETIRED_ACTOR_REQUIRED",
    }[case]
    with pytest.raises(DBAPIError, match=expected_error):
        with f02_lineage_engine.begin() as connection:
            connection.exec_driver_sql(update_sql)

    with pytest.raises(DBAPIError, match=expected_error):
        with f02_lineage_engine.begin() as connection:
            connection.exec_driver_sql(insert_sql)


F02_VALID_CONTROL_SQL = (
    "INSERT INTO canonical_financial_periods "
    "(period_id,company_id,temporal_type,start_year,start_month,start_day,"
    "end_year,end_month,end_day,months_length) "
    "VALUES (3,1,'INSTANT',1404,1,3,1404,1,3,0)",
    "INSERT INTO canonical_financial_facts "
    "(fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,"
    "duration_basis,value_integer,value_state,value_origin,source_unit,source_currency,source_scale,"
    "scenario,value_conversion_policy) "
    "VALUES (3,3,3,3,3,'DURATION','YTD',5,'REPORTED_VALUE','SOURCE_REPORTED','UNIT','IRR','1',"
    "'ACTUAL','BANK_MONETARY_MILLION_RIAL_TO_RIAL_V1')",
    "INSERT INTO canonical_financial_facts "
    "(fact_id,report_version_id,period_id,metric_id,dimension_set_id,temporal_type,"
    "duration_basis,value_integer,value_state,value_origin,source_unit,source_currency,source_scale,"
    "scenario,value_conversion_policy) "
    "VALUES (4,4,4,4,4,'INSTANT',NULL,0,'ZERO_FALLBACK','ZERO_FALLBACK','UNIT','IRR','1',"
    "'ACTUAL','BANK_MONETARY_MILLION_RIAL_TO_RIAL_V1')",
    "INSERT INTO company_table_template "
    "(template_id,scope_type,company_id,industry_code,report_type_id,created_at,created_by) "
    "VALUES ('valid-industry','INDUSTRY',NULL,'BANK','R',CURRENT_TIMESTAMP,'test')",
    "INSERT INTO company_table_template_version "
    "(template_version_id,template_id,version_number,version_label,status,source_workbook_sha256,"
    "template_sha256,template_schema_version,created_at,created_by,approved_at,approved_by,approval_ref) "
    f"VALUES (3,'T3',1,'v1','APPROVED','{'a' * 64}','{'b' * 64}',1,CURRENT_TIMESTAMP,'test',"
    "CURRENT_TIMESTAMP,'owner','approval')",
    "INSERT INTO company_table_template_version "
    "(template_version_id,template_id,version_number,version_label,status,source_workbook_sha256,"
    "template_sha256,template_schema_version,created_at,created_by,retired_at,retired_by) "
    f"VALUES (4,'T4',1,'v1','RETIRED','{'a' * 64}','{'b' * 64}',1,CURRENT_TIMESTAMP,'test',"
    "CURRENT_TIMESTAMP,'owner')",
)


@pytest.mark.parametrize("valid_sql", F02_VALID_CONTROL_SQL, ids=(
    "instant-control", "duration-control", "zero-fallback-control",
    "industry-control", "approved-control", "retired-control",
))
def test_f02_valid_controls_are_accepted_on_full_supported_schemas(
    f02_lineage_engine, valid_sql
):
    with f02_lineage_engine.begin() as connection:
        connection.exec_driver_sql(valid_sql)



def test_nullable_integrity_preflight_rejects_conflicting_reserved_trigger_without_partial_install(
    tmp_path,
):
    engine = create_engine(f"sqlite:///{tmp_path / 'trigger_collision.sqlite'}")
    with engine.begin() as connection:
        connection.exec_driver_sql(
            "CREATE TABLE canonical_financial_periods "
            "(id INTEGER PRIMARY KEY, temporal_type TEXT, months_length INTEGER)"
        )
        connection.exec_driver_sql(
            "CREATE TABLE canonical_financial_facts "
            "(id INTEGER PRIMARY KEY, temporal_type TEXT, duration_basis TEXT, "
            "value_state TEXT, value_integer INTEGER)"
        )
        connection.exec_driver_sql(
            "CREATE TABLE company_table_template "
            "(template_id TEXT PRIMARY KEY, scope_type TEXT, industry_code TEXT)"
        )
        connection.exec_driver_sql(
            "CREATE TABLE company_table_template_version "
            "(id INTEGER PRIMARY KEY, status TEXT, approved_by TEXT, retired_by TEXT)"
        )
        connection.exec_driver_sql(
            "CREATE TRIGGER trg_f02_instant_months_length_insert "
            "BEFORE INSERT ON canonical_financial_periods "
            "BEGIN SELECT RAISE(ABORT, 'UNRELATED_TRIGGER'); END"
        )

    with pytest.raises(RuntimeError, match="conflicting reserved trigger trg_f02_instant_months_length_insert"):
        migration_runner._apply_nullable_integrity_guards(engine)

    with engine.connect() as connection:
        triggers = set(connection.execute(text(
            "SELECT name FROM sqlite_master WHERE type='trigger'"
        )).scalars())
        assert triggers == {"trg_f02_instant_months_length_insert"}
    engine.dispose()
