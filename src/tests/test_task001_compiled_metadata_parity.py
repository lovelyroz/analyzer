"""Task 001 compiled ORM metadata vs migrated SQLite schema parity.

All three databases are disposable files under tmp_path:
- metadata: Base.metadata.create_all()
- clean: the registered clean migration lineage
- historical_v9: the supported historical-v9 continuation fixture

This test never reads the configured application database.
"""
import json
import re

from sqlalchemy import create_engine, inspect, text

from src.core.database import Base
from src.migrations import runner as migration_runner
from src.migrations.runner import MigrationRunner


def _upgrade_historical_v9(engine, monkeypatch):
    migrations = tuple(migration_runner._migration_list())
    monkeypatch.setattr(
        migration_runner, "_migration_list", lambda: migrations[:8]
    )
    assert MigrationRunner(engine).upgrade() == 8

    # Reproduce the documented pre-existing v9 baseline marker. The two
    # source-metadata columns belong to the historical v9 baseline contract.
    with engine.begin() as connection:
        connection.exec_driver_sql(
            "ALTER TABLE raw_financial_facts "
            "ADD COLUMN source_sheet VARCHAR(200)"
        )
        connection.exec_driver_sql(
            "ALTER TABLE raw_financial_facts "
            "ADD COLUMN source_column_header VARCHAR(200)"
        )
        connection.execute(text(
            "INSERT INTO schema_migrations(version,name,applied_at) "
            "VALUES (9,'codal_excel_source_metadata','2026-11-07 11:15:36')"
        ))

    monkeypatch.setattr(
        migration_runner, "_migration_list", lambda: migrations
    )
    assert MigrationRunner(engine).upgrade() == 31


def _foreign_key_signature(inspector, table_name):
    result = set()
    for fk in inspector.get_foreign_keys(table_name):
        result.add((
            tuple(fk.get("constrained_columns") or ()),
            fk.get("referred_table"),
            tuple(fk.get("referred_columns") or ()),
            (fk.get("options") or {}).get("ondelete", "").upper() or None,
        ))
    return result


def _metadata_foreign_key_signature(table):
    result = set()
    for constraint in table.foreign_key_constraints:
        elements = tuple(constraint.elements)
        if not elements:
            continue
        result.add((
            tuple(element.parent.name for element in elements),
            elements[0].column.table.name,
            tuple(element.column.name for element in elements),
            (elements[0].ondelete or "").upper() or None,
        ))
    return result


def _assert_metadata_shape_matches(engine, lineage, allow_historical_v9_columns=False):
    inspector = inspect(engine)
    physical_tables = set(inspector.get_table_names()) - {"schema_migrations"}
    metadata_tables = set(Base.metadata.tables)

    assert physical_tables == metadata_tables, (
        f"{lineage}: table inventory differs; "
        f"missing={sorted(metadata_tables - physical_tables)}, "
        f"unexpected={sorted(physical_tables - metadata_tables)}"
    )

    for table_name, table in Base.metadata.tables.items():
        physical_columns = {
            column["name"] for column in inspector.get_columns(table_name)
        }
        metadata_columns = {column.name for column in table.columns}
        if allow_historical_v9_columns and table_name == "raw_financial_facts":
            # These two columns are part of the documented pre-existing v9
            # baseline and are intentionally not replayed/removed by the
            # historical continuation migrations.
            historical_only = {"source_sheet", "source_column_header"}
            assert historical_only.issubset(physical_columns)
            physical_columns -= historical_only
        assert physical_columns == metadata_columns, (
            f"{lineage}.{table_name}: column inventory differs; "
            f"missing={sorted(metadata_columns - physical_columns)}, "
            f"unexpected={sorted(physical_columns - metadata_columns)}"
        )

        physical_pk = tuple(
            inspector.get_pk_constraint(table_name).get("constrained_columns") or ()
        )
        metadata_pk = tuple(column.name for column in table.primary_key.columns)
        assert physical_pk == metadata_pk, (
            f"{lineage}.{table_name}: primary-key shape differs; "
            f"metadata={metadata_pk}, physical={physical_pk}"
        )

        physical_fks = _foreign_key_signature(inspector, table_name)
        metadata_fks = _metadata_foreign_key_signature(table)
        assert physical_fks == metadata_fks, (
            f"{lineage}.{table_name}: foreign-key shape differs; "
            f"missing={sorted(metadata_fks - physical_fks, key=repr)}, "
            f"unexpected={sorted(physical_fks - metadata_fks, key=repr)}"
        )



def _normalize_sql(value):
    if value is None:
        return None
    normalized = " ".join(str(value).split()).casefold()
    # SQLite stores boolean partial-index predicates as integer literals.
    normalized = re.sub(r"\bis\s+true\b", "is 1", normalized)
    normalized = re.sub(r"\bis\s+false\b", "is 0", normalized)
    return normalized

def _normalize_server_default(value):
    """Normalize SQLite's quoted numeric DEFAULT representation."""
    normalized = _normalize_sql(value)
    if normalized is None:
        return None
    return re.sub(r"^'(-?\d+)'$", r"\1", normalized)


def _normalize_index_predicate(value, table_name):
    """Normalize SQLite's optional table qualification in index predicates."""
    normalized = _normalize_sql(value)
    if normalized is None:
        return None
    # SQLite may return an unqualified predicate while SQLAlchemy compiles
    # the same predicate with its table name. Remove only this table's
    # identifier qualifier; retain the predicate expression itself.
    return re.sub(
        rf"\b{re.escape(table_name.casefold())}\s*\.\s*",
        "",
        normalized,
    )


def _sqlite_constraint_inventory(engine, allow_historical_v9_columns=False):
    """Capture SQLite-enforced schema objects beyond ORM table shape.

    This deliberately compares the two supported migration lineages with each
    other. Migration-owned triggers and indexes can be stricter than ORM
    metadata, so this is not mislabeled as ORM-vs-DDL equivalence.
    """
    inspector = inspect(engine)
    inventory = {}
    for table_name in sorted(
        set(inspector.get_table_names()) - {"schema_migrations"}
    ):
        columns = inspector.get_columns(table_name)
        if allow_historical_v9_columns and table_name == "raw_financial_facts":
            # Keep the known v9 baseline delta out of the common-lineage
            # comparison; it is separately asserted by the metadata parity test.
            columns = [
                column for column in columns
                if column["name"] not in {"source_sheet", "source_column_header"}
            ]
        inventory[(table_name, "columns")] = tuple(sorted(
            (
                column["name"],
                str(column["type"]).upper(),
                bool(column.get("nullable", True)),
                _normalize_sql(column.get("default")),
            )
            for column in columns
        ))
        inventory[(table_name, "checks")] = tuple(sorted([
            (
                item.get("name"),
                _normalize_sql(item.get("sqltext")),
            )
            for item in inspector.get_check_constraints(table_name)
        ], key=repr))
        inventory[(table_name, "unique")] = tuple(sorted([
            (
                item.get("name"),
                tuple(item.get("column_names") or ()),
            )
            for item in inspector.get_unique_constraints(table_name)
        ], key=repr))
        inventory[(table_name, "indexes")] = tuple(sorted([
            (
                item.get("name"),
                bool(item.get("unique")),
                tuple(item.get("column_names") or ()),
                _normalize_sql(item.get("dialect_options", {}).get("sqlite_where")),
            )
            for item in inspector.get_indexes(table_name)
        ], key=repr))
        inventory[(table_name, "primary_key")] = tuple(
            inspector.get_pk_constraint(table_name).get("constrained_columns") or ()
        )
        inventory[(table_name, "foreign_keys")] = tuple(sorted(
            _foreign_key_signature(inspector, table_name), key=repr
        ))

    with engine.connect() as connection:
        objects = connection.execute(text(
            "SELECT type, name, tbl_name, sql FROM sqlite_master "
            "WHERE type IN ('trigger','view') AND name NOT LIKE 'sqlite_%' "
            "ORDER BY type, name"
        )).all()
    inventory[("__database__", "triggers_views")] = tuple(
        (kind, name, table_name, _normalize_sql(sql))
        for kind, name, table_name, sql in objects
    )
    return inventory


def test_clean_and_historical_v9_lineages_have_matching_constraint_inventory(
    tmp_path, monkeypatch
):
    """Compare final SQLite constraints/indexes/defaults/triggers across lineages."""
    clean_engine = create_engine(
        f"sqlite:///{tmp_path / 'task001_constraints_clean.sqlite'}"
    )
    historical_engine = create_engine(
        f"sqlite:///{tmp_path / 'task001_constraints_historical_v9.sqlite'}"
    )
    try:
        assert MigrationRunner(clean_engine).upgrade() == 30
        _upgrade_historical_v9(historical_engine, monkeypatch)
        clean = _sqlite_constraint_inventory(clean_engine)
        historical = _sqlite_constraint_inventory(
            historical_engine, allow_historical_v9_columns=True
        )
        assert clean == historical, (
            f"clean v28 and historical-v9 v29 SQLite constraint inventories differ; "
            f"clean-only={sorted(set(clean.items()) - set(historical.items()), key=repr)}, "
            f"historical-only={sorted(set(historical.items()) - set(clean.items()), key=repr)}"
        )
    finally:
        clean_engine.dispose()
        historical_engine.dispose()


def test_compiled_base_metadata_matches_clean_migration_lineage(tmp_path):
    engine = create_engine(f"sqlite:///{tmp_path / 'task001_clean.sqlite'}")
    try:
        assert MigrationRunner(engine).upgrade() == 30
        _assert_metadata_shape_matches(engine, "clean")
    finally:
        engine.dispose()


def test_compiled_base_metadata_matches_historical_v9_continuation(
    tmp_path, monkeypatch
):
    engine = create_engine(f"sqlite:///{tmp_path / 'task001_historical_v9.sqlite'}")
    try:
        _upgrade_historical_v9(engine, monkeypatch)
        _assert_metadata_shape_matches(
            engine, "historical_v9", allow_historical_v9_columns=True
        )
    finally:
        engine.dispose()


def test_compiled_base_metadata_table_shape_is_self_consistent(tmp_path):
    engine = create_engine(f"sqlite:///{tmp_path / 'task001_metadata.sqlite'}")
    try:
        Base.metadata.create_all(engine)
        _assert_metadata_shape_matches(engine, "metadata")
    finally:
        engine.dispose()


def _metadata_orm_contract_inventory():
    """Return ORM-declared constraints, indexes, and server defaults.

    Client-side Column.default values are intentionally excluded: they are
    Python-side behavior, not a database DDL default.
    """
    inventory = {}
    for table_name, table in sorted(Base.metadata.tables.items()):
        # SQLite enforces CHECK expressions but its reflection API does not
        # reliably retain constraint names. Compare the executable expression;
        # names remain metadata labels, not runtime enforcement semantics.
        inventory[(table_name, "checks")] = tuple(sorted([
            (
                None,
                _normalize_sql(constraint.sqltext),
            )
            for constraint in table.constraints
            if constraint.__class__.__name__ == "CheckConstraint"
        ], key=repr))
        inventory[(table_name, "unique_constraints")] = tuple(sorted([
            (
                constraint.name,
                tuple(column.name for column in constraint.columns),
            )
            for constraint in table.constraints
            if constraint.__class__.__name__ == "UniqueConstraint"
        ], key=repr))
        inventory[(table_name, "indexes")] = tuple(sorted([
            (
                index.name,
                bool(index.unique),
                tuple(expression.name for expression in index.expressions),
                _normalize_index_predicate(
                    index.dialect_options.get("sqlite", {}).get("where"),
                    table_name,
                ),
            )
            for index in table.indexes
        ], key=repr))
        inventory[(table_name, "server_defaults")] = tuple(sorted([
            (
                column.name,
                _normalize_server_default(
                    str(column.server_default.arg)
                    if column.server_default is not None else None
                ),
            )
            for column in table.columns
            if column.server_default is not None
        ], key=repr))
    return inventory


def _physical_orm_contract_inventory(engine):
    """Return physical SQLite constraints/indexes/server defaults by table."""
    inspector = inspect(engine)
    inventory = {}
    for table_name in sorted(
        set(inspector.get_table_names()) - {"schema_migrations"}
    ):
        inventory[(table_name, "checks")] = tuple(sorted([
            (None, _normalize_sql(item.get("sqltext")))
            for item in inspector.get_check_constraints(table_name)
        ], key=repr))
        physical_unique_constraints = [
            (
                item.get("name"),
                tuple(item.get("column_names") or ()),
            )
            for item in inspector.get_unique_constraints(table_name)
        ]
        # SQLite represents unnamed table-level UNIQUE constraints as
        # sqlite_autoindex_* entries. SQLAlchemy's Inspector may omit those
        # entries from get_unique_constraints(), so recover origin='u' via
        # PRAGMA and compare them as unnamed logical constraints.
        with engine.connect() as connection:
            pragma_indexes = connection.exec_driver_sql(
                f'PRAGMA index_list("{table_name}")'
            ).all()
            for index_row in pragma_indexes:
                index_name = index_row[1]
                is_unique = bool(index_row[2])
                origin = index_row[3] if len(index_row) > 3 else None
                if not is_unique or origin != "u":
                    continue
                index_columns = connection.exec_driver_sql(
                    f'PRAGMA index_info("{index_name}")'
                ).all()
                column_names = tuple(
                    row[2] for row in index_columns if row[2] is not None
                )
                if not any(
                    existing_columns == column_names
                    for _, existing_columns in physical_unique_constraints
                ):
                    physical_unique_constraints.append((None, column_names))
        inventory[(table_name, "unique_constraints")] = tuple(sorted(
            physical_unique_constraints, key=repr
        ))
        inventory[(table_name, "indexes")] = tuple(sorted([
            (
                item.get("name"),
                bool(item.get("unique")),
                tuple(item.get("column_names") or ()),
                _normalize_index_predicate(
                    item.get("dialect_options", {}).get("sqlite_where"),
                    table_name,
                ),
            )
            for item in inspector.get_indexes(table_name)
        ], key=repr))
        inventory[(table_name, "server_defaults")] = tuple(sorted([
            (column["name"], _normalize_server_default(column.get("default")))
            for column in inspector.get_columns(table_name)
            if column.get("default") is not None
        ], key=repr))
    return inventory


def _orm_vs_physical_contract_diff(engine):
    """Produce a lossless, categorized ORM-vs-physical diff.

    No mismatch is suppressed or implicitly accepted here. Migration-only
    triggers are inventoried independently by _sqlite_constraint_inventory;
    a trigger is not silently treated as a physical CHECK constraint.
    """
    orm = _metadata_orm_contract_inventory()
    physical = _physical_orm_contract_inventory(engine)
    differences = []
    for key in sorted(set(orm) | set(physical), key=repr):
        orm_items = set(orm.get(key, ()))
        physical_items = set(physical.get(key, ()))
        if orm_items != physical_items:
            differences.append({
                "table": key[0],
                "contract": key[1],
                "orm_only": sorted(orm_items - physical_items, key=repr),
                "physical_only": sorted(physical_items - orm_items, key=repr),
                "disposition": "UNCLASSIFIED",
            })
    return {
        "orm_inventory": orm,
        "physical_inventory": physical,
        "differences": differences,
        "trigger_view_inventory": _sqlite_constraint_inventory(engine).get(
            ("__database__", "triggers_views"), ()
        ),
    }


def test_orm_vs_physical_contract_comparator_keeps_deltas_explicit(
    tmp_path, monkeypatch
):
    """Exercise both migration lineages without masking expected deltas."""
    engines = {
        "clean": create_engine(
            f"sqlite:///{tmp_path / 'task001_orm_ddl_clean.sqlite'}"
        ),
        "historical_v9": create_engine(
            f"sqlite:///{tmp_path / 'task001_orm_ddl_historical_v9.sqlite'}"
        ),
    }
    try:
        assert MigrationRunner(engines["clean"]).upgrade() == 30
        _upgrade_historical_v9(engines["historical_v9"], monkeypatch)

        for lineage, engine in engines.items():
            audit = _orm_vs_physical_contract_diff(engine)
            print(
                f"ORM_DDL_AUDIT[{lineage}]="
                + json.dumps({
                    "differences": audit["differences"],
                    "trigger_view_inventory": audit["trigger_view_inventory"],
                }, ensure_ascii=False, default=str, sort_keys=True)
            )

            # The comparator must report all contract dimensions independently.
            assert set(audit["orm_inventory"]) == set(
                audit["physical_inventory"]
            ), lineage
            assert audit["trigger_view_inventory"], lineage

            # The known SQLite representation differences are normalized
            # above; any remaining ORM/DDL delta is a real unresolved mismatch.
            assert not audit["differences"], (
                f"{lineage}: unresolved ORM/physical contract deltas: "
                f"{audit['differences']!r}"
            )

            # ORM server defaults are compared separately from client defaults.
            approval_defaults = dict(
                audit["orm_inventory"][("canonical_approvals", "server_defaults")]
            )
            assert "scope_json" in approval_defaults
            assert "is_active" in approval_defaults
    finally:
        for engine in engines.values():
            engine.dispose()


# Migration-owned SQLite triggers intentionally enforce cross-row and lifecycle
# rules that cannot be represented as ordinary SQLAlchemy column/table
# declarations. Keep this policy registry explicit: an unclassified trigger
# (or a newly introduced view) must fail the Task 001 audit rather than being
# silently accepted as an ORM/DDL difference.
_MIGRATION_TRIGGER_POLICY_BY_TABLE = {
    "fx_rates": (
        "DB-POL-FX-01",
        "FX rates must satisfy Jalali date identity completeness and valid "
        "rate/value constraints on insert and update.",
    ),
    "template_header_cell": (
        "DB-POL-TEMPLATE-10",
        "Template header-cell records may be inserted, updated or deleted only "
        "while their owning template is in draft state.",
    ),
    "template_worksheet": (
        "DB-POL-TEMPLATE-11",
        "Template worksheet records may be inserted, updated or deleted only "
        "while their owning template is in draft state.",
    ),
    "company_software_lifecycle": (
        "DB-POL-SHARE-01",
        "Company use-start identity is immutable and cannot be deleted.",
    ),
    "canonical_share_observations": (
        "DB-POL-SHARE-02",
        "Canonical share observations are append-only, date/supersession ordered, "
        "and manual entries require actor/reason audit fields.",
    ),
    "canonical_reports": (
        "DB-POL-TEMPLATE-01",
        "Canonical report/template ownership and report-type identity are guarded.",
    ),
    "company_table_template": (
        "DB-POL-TEMPLATE-02",
        "Template identity and company/industry scope are immutable and protected.",
    ),
    "canonical_report_types": (
        "DB-POL-TEMPLATE-03",
        "Canonical report-type identity and deletion/update lifecycle are guarded.",
    ),
    "company_table_template_version": (
        "DB-POL-TEMPLATE-04",
        "Template versions enforce immutable content, valid lifecycle transitions, "
        "approval and supersession rules.",
    ),
    "template_layout_node": (
        "DB-POL-TEMPLATE-05",
        "Template layout nodes enforce valid parent relationships and hierarchy.",
    ),
    "template_header_binding": (
        "DB-POL-TEMPLATE-06",
        "Header bindings enforce node ownership, identity and valid update/delete scope.",
    ),
    "template_extraction_span": (
        "DB-POL-TEMPLATE-07",
        "Extraction spans enforce parent bounds, non-overlap, body/slot constraints "
        "and cross-node consistency.",
    ),
    "template_node_range": (
        "DB-POL-TEMPLATE-08",
        "Template node ranges are guarded against invalid mutation and deletion.",
    ),
    "template_column_slot": (
        "DB-POL-TEMPLATE-09",
        "Template column-slot relationships are guarded against invalid mutation.",
    ),
    "canonical_financial_periods": (
        "DB-POL-CANONICAL-01",
        "Canonical period start/end dates must remain ordered.",
    ),
    "canonical_financial_facts": (
        "DB-POL-CANONICAL-02",
        "Canonical financial value-conversion policy is enforced at persistence.",
    ),
    "market_daily_corrections": (
        "DB-POL-MARKET-01",
        "Market correction audit records must be valid and immutable.",
    ),
    "market_daily": (
        "DB-POL-MARKET-02",
        "Market identity is immutable and corrections require the correction workflow.",
    ),
    "feed_profiles": (
        "DB-POL-FEED-01",
        "Feed profile identity is immutable and profile deletion is prohibited.",
    ),
    "feed_profile_versions": (
        "DB-POL-FEED-02",
        "Feed profile versions enforce insertion, status transition, approval, "
        "immutability and deletion rules.",
    ),
    "feed_profile_market_config": (
        "DB-POL-FEED-03",
        "Market feed configuration must be valid for its owning profile version.",
    ),
    "feed_profile_fx_config": (
        "DB-POL-FEED-04",
        "FX feed configuration must be valid for its owning profile version.",
    ),
    "ingestion_runs": (
        "DB-POL-FEED-05",
        "Ingestion runs must reference a valid approved feed profile/version.",
    ),
    "industry_catalog_seed_history": (
        "DB-POL-INDUSTRY-01",
        "Industry seed history is append-only and version/fingerprint monotonic.",
    ),
    "application_users": (
        "DB-POL-AUTH-01",
        "Password salts and creation timestamps are immutable; admin profile changes are permitted and users cannot be deleted.",
    ),
    "application_sessions": (
        "DB-POL-AUTH-02",
        "Application sessions enforce valid lifecycle transitions and cannot be deleted.",
    ),
}


def test_migration_owned_triggers_have_explicit_policy_dispositions(
    tmp_path, monkeypatch
):
    """Require every physical trigger in both lineages to map to an approved policy."""
    engines = {
        "clean": create_engine(
            f"sqlite:///{tmp_path / 'task001_trigger_policy_clean.sqlite'}"
        ),
        "historical_v9": create_engine(
            f"sqlite:///{tmp_path / 'task001_trigger_policy_historical_v9.sqlite'}"
        ),
    }
    try:
        assert MigrationRunner(engines["clean"]).upgrade() == 30
        _upgrade_historical_v9(engines["historical_v9"], monkeypatch)

        for lineage, engine in engines.items():
            objects = _sqlite_constraint_inventory(engine)[
                ("__database__", "triggers_views")
            ]
            unclassified = [
                (kind, name, table_name)
                for kind, name, table_name, _sql in objects
                if kind != "trigger" or table_name not in _MIGRATION_TRIGGER_POLICY_BY_TABLE
            ]
            assert not unclassified, (
                f"{lineage}: migration-owned objects need explicit policy IDs: "
                f"{unclassified!r}"
            )

            policy_ids = {
                _MIGRATION_TRIGGER_POLICY_BY_TABLE[table_name][0]
                for _kind, _name, table_name, _sql in objects
            }
            expected_policy_ids = {
                policy_id
                for policy_id, _description in _MIGRATION_TRIGGER_POLICY_BY_TABLE.values()
            }
            assert policy_ids == expected_policy_ids, (
                f"{lineage}: trigger policy coverage changed; "
                f"missing={sorted(expected_policy_ids - policy_ids)}, "
                f"unexpected={sorted(policy_ids - expected_policy_ids)}"
            )
    finally:
        for engine in engines.values():
            engine.dispose()
