# scripts/seed_data.py
import hashlib
import json

from sqlalchemy import inspect, text

from src.core.database import SessionLocal
from src.core.logging_config import configure_logging, install_exception_hooks
from src.core.service_operation_logging import service_operation

from src.models.entity import Industry, IndustryCatalogSeedHistory
from src.models.normalized import FinancialMetric

# صنایع ۷‌گانه قفل‌شده V1
# Bump this identifier only through an explicitly reviewed catalog change.
INDUSTRY_CATALOG_SEED_VERSION = 1
LOCKED_V1_INDUSTRIES = [
    {"industry_code": "BANK", "industry_name": "بانک‌ها و موسسات اعتباری"},
    {"industry_code": "INVESTMENT", "industry_name": "سرمایه‌گذاری و هلدینگ"},
    {"industry_code": "PETROCHEMICAL", "industry_name": "محصولات شیمیایی و پتروشیمی"},
    {"industry_code": "METALS", "industry_name": "فلزات اساسی و استخراج کانی‌های فلزی"},
    {"industry_code": "CEMENT", "industry_name": "سیمان، آهک و گچ"},
    {"industry_code": "FOOD", "industry_name": "محصولات غذایی و آشامیدنی"},
    {"industry_code": "PHARMACEUTICAL", "industry_name": "مواد و محصولات دارویی"},
]

# متریک‌های پایه مالی (پایه ریالی IRR)
BASE_FINANCIAL_METRICS = [
    {"metric_code": "REVENUE", "metric_name": "درآمد عملیاتی / فروش", "category": "INCOME_STATEMENT", "flow_or_stock": "FLOW", "value_type": "CURRENCY_IRR"},
    {"metric_code": "OPERATING_PROFIT", "metric_name": "سود (زیان) عملیاتی", "category": "INCOME_STATEMENT", "flow_or_stock": "FLOW", "value_type": "CURRENCY_IRR"},
    {"metric_code": "NET_PROFIT", "metric_name": "سود (زیان) خالص", "category": "INCOME_STATEMENT", "flow_or_stock": "FLOW", "value_type": "CURRENCY_IRR"},
    {"metric_code": "EPS", "metric_name": "سود (زیان) هر سهم", "category": "INCOME_STATEMENT", "flow_or_stock": "FLOW", "value_type": "PER_SHARE_IRR"},
    {"metric_code": "TOTAL_ASSETS", "metric_name": "جمع دارایی‌ها", "category": "BALANCE_SHEET", "flow_or_stock": "STOCK", "value_type": "CURRENCY_IRR"},
    {"metric_code": "TOTAL_LIABILITIES", "metric_name": "جمع بدهی‌ها", "category": "BALANCE_SHEET", "flow_or_stock": "STOCK", "value_type": "CURRENCY_IRR"},
    {"metric_code": "TOTAL_EQUITY", "metric_name": "جمع حقوق مالکانه", "category": "BALANCE_SHEET", "flow_or_stock": "STOCK", "value_type": "CURRENCY_IRR"},
    {"metric_code": "OPERATING_CASH_FLOW", "metric_name": "جریان نقد حاصل از عملیات", "category": "CASH_FLOW", "flow_or_stock": "FLOW", "value_type": "CURRENCY_IRR"},
]


def _industry_seed_definition_sha256() -> str:
    payload = json.dumps(
        {
            "seed_version": INDUSTRY_CATALOG_SEED_VERSION,
            "catalog_name": "INDUSTRY",
            "industries": sorted(
                LOCKED_V1_INDUSTRIES,
                key=lambda item: item["industry_code"],
            ),
        },
        ensure_ascii=False,
        sort_keys=True,
        separators=(",", ":"),
    ).encode("utf-8")
    return hashlib.sha256(payload).hexdigest()


def _require_industry_seed_history_migration(db) -> None:
    """Refuse seed execution until the registered migration installed its guards."""
    bind = db.get_bind()
    if not inspect(bind).has_table("industry_catalog_seed_history"):
        raise RuntimeError("INDUSTRY_SEED_HISTORY_MIGRATION_REQUIRED")

    required_triggers = {
        "trg_industry_catalog_seed_history_no_update",
        "trg_industry_catalog_seed_history_no_delete",
        "trg_industry_catalog_seed_history_monotonic_insert",
    }
    trigger_rows = db.execute(text(
        "SELECT name, sql FROM sqlite_master WHERE type='trigger' "
        "AND name LIKE 'trg_industry_catalog_seed_history_%'"
    )).all()
    trigger_definitions = {
        name: " ".join((definition or "").upper().split())
        for name, definition in trigger_rows
    }
    expected_fragments = {
        "trg_industry_catalog_seed_history_no_update": (
            "BEFORE UPDATE ON INDUSTRY_CATALOG_SEED_HISTORY",
            "INDUSTRY_SEED_HISTORY_IMMUTABLE",
        ),
        "trg_industry_catalog_seed_history_no_delete": (
            "BEFORE DELETE ON INDUSTRY_CATALOG_SEED_HISTORY",
            "INDUSTRY_SEED_HISTORY_IMMUTABLE",
        ),
        "trg_industry_catalog_seed_history_monotonic_insert": (
            "BEFORE INSERT ON INDUSTRY_CATALOG_SEED_HISTORY",
            "NEW.SEED_VERSION",
            "INDUSTRY_SEED_HISTORY_NON_MONOTONIC",
        ),
    }
    if set(trigger_definitions) != required_triggers or any(
        not all(fragment in trigger_definitions[name] for fragment in fragments)
        for name, fragments in expected_fragments.items()
    ):
        raise RuntimeError("INDUSTRY_SEED_HISTORY_MIGRATION_REQUIRED")


def _validate_industry_seed_history(db) -> bool:
    """Validate persisted version history and return whether V1 is recorded."""
    rows = db.query(IndustryCatalogSeedHistory).order_by(
        IndustryCatalogSeedHistory.seed_version
    ).all()
    if rows and rows[-1].seed_version > INDUSTRY_CATALOG_SEED_VERSION:
        raise RuntimeError(
            "INDUSTRY_CATALOG_SEED_VERSION_AHEAD: database records a newer "
            f"seed version {rows[-1].seed_version} than code "
            f"{INDUSTRY_CATALOG_SEED_VERSION}"
        )

    versions = [row.seed_version for row in rows]
    if versions and versions != list(range(1, versions[-1] + 1)):
        raise RuntimeError(
            "INDUSTRY_CATALOG_SEED_HISTORY_GAP: persisted seed history is not contiguous"
        )

    current = next(
        (row for row in rows if row.seed_version == INDUSTRY_CATALOG_SEED_VERSION),
        None,
    )
    if current is None:
        return False

    expected_hash = _industry_seed_definition_sha256()
    if current.catalog_name != "INDUSTRY" or current.definition_sha256 != expected_hash:
        raise RuntimeError(
            "INDUSTRY_CATALOG_SEED_HISTORY_DRIFT: persisted version "
            f"{INDUSTRY_CATALOG_SEED_VERSION} does not match the approved definition"
        )
    return True


def _seed_locked_industries(db):
    """Insert missing V1 industries; reject drift in any existing approved code."""
    existing = {
        row.industry_code: row.industry_name
        for row in db.query(Industry).all()
    }
    expected = {
        item["industry_code"]: item["industry_name"]
        for item in LOCKED_V1_INDUSTRIES
    }

    unapproved_codes = sorted(set(existing) - set(expected))
    if unapproved_codes:
        raise RuntimeError(
            "INDUSTRY_CATALOG_SEED_UNAPPROVED_CODE: existing Industry codes "
            f"are outside the approved catalog: {unapproved_codes!r}"
        )

    drift = {
        code: {"existing": existing[code], "approved": expected[code]}
        for code in expected.keys() & existing.keys()
        if existing[code] != expected[code]
    }
    if drift:
        raise RuntimeError(
            "INDUSTRY_CATALOG_SEED_DRIFT: existing approved industry definitions "
            f"differ from seed version {INDUSTRY_CATALOG_SEED_VERSION}: {drift!r}"
        )

    for item in LOCKED_V1_INDUSTRIES:
        if item["industry_code"] not in existing:
            db.add(Industry(**item))


@service_operation("cli.seed_data.seed_initial_data")
def seed_initial_data():
    db = SessionLocal()
    try:
        # Validate the complete locked catalog before inserting any seed rows.
        _require_industry_seed_history_migration(db)
        version_recorded = _validate_industry_seed_history(db)
        _seed_locked_industries(db)
        if not version_recorded:
            db.add(IndustryCatalogSeedHistory(
                seed_version=INDUSTRY_CATALOG_SEED_VERSION,
                catalog_name="INDUSTRY",
                definition_sha256=_industry_seed_definition_sha256(),
            ))

        print("در حال ثبت متریک‌های پایه مالی...")
        for met in BASE_FINANCIAL_METRICS:
            exists = db.query(FinancialMetric).filter_by(metric_code=met["metric_code"]).first()
            if not exists:
                db.add(FinancialMetric(**met))

        db.commit()
        print("داده‌های اولیه با موفقیت در پایگاه داده ثبت شدند.")
    except Exception:
        db.rollback()
        raise
    finally:
        db.close()



def main() -> None:
    configure_logging("seed_data")
    install_exception_hooks("seed_data")
    try:
        seed_initial_data()
    except Exception:
        print("Seed operation failed. See logs/seed_data.log.")
        raise SystemExit(1)


if __name__ == "__main__":
    main()
