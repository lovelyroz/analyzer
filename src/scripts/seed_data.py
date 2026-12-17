# scripts/seed_data.py
from src.core.database import SessionLocal
from src.models.entity import Industry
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


def seed_initial_data():
    db = SessionLocal()
    try:
        # Validate the complete locked catalog before inserting any seed rows.
        _seed_locked_industries(db)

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



if __name__ == "__main__":
    seed_initial_data()
