from sqlalchemy import create_engine, inspect, text
from sqlalchemy.orm import sessionmaker

from src.authentication import authenticate, create_initial_admin
from src.core.database import Base
from src.ingestion.approval_catalog import canonical_scope_json
from src.ingestion.feed_profile_repository import approve_version, create_draft_version, create_profile
from src.migrations.runner import MigrationRunner
from src.models.audit import IngestionRun
from src.models.canonical import CanonicalApproval
from src.models.entity import Company, Industry
from src.models.feed_profile import FeedProfileVersion


def test_clean_migration_installs_feed_profile_catalog_and_nullable_run_binding():
    engine = create_engine("sqlite:///:memory:")
    try:
        assert MigrationRunner(engine).upgrade() == 29
        inspector = inspect(engine)
        tables = set(inspector.get_table_names())
        assert {
            "feed_profiles", "feed_profile_versions",
            "feed_profile_market_config", "feed_profile_fx_config",
        }.issubset(tables)
        run_columns = {column["name"] for column in inspector.get_columns("ingestion_runs")}
        assert "feed_profile_version_id" in run_columns
        fk = inspector.get_foreign_keys("ingestion_runs")
        assert any(
            item["referred_table"] == "feed_profile_versions"
            and item["constrained_columns"] == ["feed_profile_version_id"]
            and item["options"].get("ondelete") == "RESTRICT"
            for item in fk
        )
        with engine.connect() as connection:
            assert connection.execute(text("SELECT COUNT(*) FROM feed_profiles")).scalar_one() == 0
            assert connection.execute(text("PRAGMA foreign_key_check")).all() == []
    finally:
        engine.dispose()


def test_migration_guards_profile_approval_and_revoked_run_binding():
    engine = create_engine("sqlite:///:memory:")
    try:
        assert MigrationRunner(engine).upgrade() == 29
        factory = sessionmaker(bind=engine)
        with factory() as session:
            industry = Industry(industry_code="TEST", industry_name="Test")
            session.add(industry)
            session.flush()
            company = Company(
                ticker="SAMAN", codal_symbol="SAMAN",
                company_name="Saman", industry_id=industry.industry_id,
            )
            session.add(company)
            session.flush()
            create_initial_admin(
                session, username="migration.admin", display_name="Migration Admin",
                password="migration-admin-long-password",
            )
            session.commit()
            principal = authenticate(
                session, username="migration.admin",
                password="migration-admin-long-password",
            )
            profile = create_profile(
                session, domain="MARKET", profile_key="market.saman",
                actor=principal, company_id=company.company_id,
            )
            version = create_draft_version(
                session, feed_profile_id=profile.feed_profile_id,
                config={
                    "company_id": company.company_id,
                    "ticker": "SAMAN",
                    "market_identity": "IRX",
                    "calendar": "JALALI",
                    "source_identity": "SAMAN_MARKET_CSV",
                    "input_columns": [
                        "J-Date", "Open", "High", "Low", "Close",
                        "Volume", "Value", "No", "Ticker", "Name",
                    ],
                    "ignored_columns": ["Final", "Market"],
                },
                actor=principal,
            )
            scope = {
                "config_sha256": version.config_sha256,
                "domain": "MARKET",
                "feed_profile_id": str(profile.feed_profile_id),
                "version_number": str(version.version_number),
            }
            approval = CanonicalApproval(
                approval_ref="migration-feed-approval",
                approval_kind="feed_profile_version",
                external_identity=f"{profile.feed_profile_id}:{version.version_number}",
                scope_json=canonical_scope_json(scope),
                is_active=True,
            )
            session.add(approval)
            session.flush()
            approve_version(
                session, feed_profile_version_id=version.feed_profile_version_id,
                approval_ref=approval.approval_ref, actor=principal,
            )
            run = IngestionRun(
                source="OHLC", status="STARTED",
                feed_profile_version_id=version.feed_profile_version_id,
            )
            session.add(run)
            session.commit()
            assert run.feed_profile_version_id == version.feed_profile_version_id

            approval.is_active = False
            session.commit()
            session.add(IngestionRun(
                source="OHLC", status="STARTED",
                feed_profile_version_id=version.feed_profile_version_id,
            ))
            try:
                session.flush()
                raise AssertionError("revoked Feed Profile must not admit a new run")
            except Exception as exc:
                assert "INGESTION_FEED_PROFILE_NOT_APPROVED_OR_DOMAIN_MISMATCH" in str(exc)
                session.rollback()
    finally:
        engine.dispose()


def test_database_rejects_non_draft_version_insert():
    engine = create_engine("sqlite:///:memory:")
    try:
        assert MigrationRunner(engine).upgrade() == 29
        with engine.begin() as connection:
            connection.exec_driver_sql(
                "INSERT INTO feed_profiles(domain,profile_key,company_id,created_at,created_by) "
                "VALUES ('FX','blocked',NULL,'2026-12-18 00:00:00','test')"
            )
            profile_id = connection.exec_driver_sql(
                "SELECT feed_profile_id FROM feed_profiles WHERE profile_key='blocked'"
            ).scalar_one()
            try:
                connection.exec_driver_sql(
                    "INSERT INTO feed_profile_versions(feed_profile_id,version_number,"
                    "config_schema_version,config_sha256,status,created_at,created_by) "
                    "VALUES (?,1,1,?,'APPROVED','2026-12-18 00:00:00','test')",
                    (profile_id, "a" * 64),
                )
                raise AssertionError("version must be inserted as DRAFT")
            except Exception as exc:
                assert "FEED_PROFILE_VERSION_MUST_START_DRAFT" in str(exc)
    finally:
        engine.dispose()
