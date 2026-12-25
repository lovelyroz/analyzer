from sqlalchemy import create_engine, select
from sqlalchemy.orm import Session, sessionmaker

from src.companies.csv_import import (
    CSV_COLUMNS,
    preview_company_csv,
    register_company_csv_batch,
)
from src.migrations.runner import MigrationRunner
from src.models.canonical_share import CanonicalShareObservation
from src.models.entity import Company, Industry


def _csv(rows):
    return ",".join(CSV_COLUMNS) + "\n" + "\n".join(",".join(row) for row in rows) + "\n"


def _setup():
    engine = create_engine("sqlite:///:memory:")
    assert MigrationRunner(engine).upgrade() == 29
    factory = sessionmaker(bind=engine, expire_on_commit=False)
    with factory() as session:
        session.add(Industry(industry_code="BANK", industry_name="Bank"))
        session.commit()
    return engine, factory


def _row(ticker, codal):
    return [
        ticker, f"{ticker} Bank", codal, "", "BANK", "1", "1000000",
        "1404/01/01", "1404/01/01", "operator",
    ]


def test_company_csv_requires_exact_current_registration_contract():
    engine, factory = _setup()
    try:
        with factory() as session:
            preview = preview_company_csv(session, "ticker,company_name\nABC,Alpha\n")
        assert preview.rows == ()
        assert preview.issues[0].code == "CSV_HEADER_MISMATCH"
    finally:
        engine.dispose()


def test_company_csv_preview_rejects_duplicate_and_unknown_industry_rows():
    engine, factory = _setup()
    try:
        source = _csv([_row("AAA", "codal-a"), _row("AAA", "codal-b")])
        with factory() as session:
            preview = preview_company_csv(session, source)
        assert not preview.can_import
        assert any(issue.code == "CSV_DUPLICATE_TICKER" for issue in preview.issues)
    finally:
        engine.dispose()


def test_company_csv_batch_registers_all_canonical_onboarding_records():
    engine, factory = _setup()
    try:
        with factory() as session:
            preview = preview_company_csv(
                session, _csv([_row("AAA", "codal-a"), _row("BBB", "codal-b")]),
            )
            assert preview.can_import
            ids = register_company_csv_batch(session, preview)
            session.commit()
            assert len(ids) == 2
        with Session(engine) as verify:
            companies = verify.scalars(select(Company).order_by(Company.ticker)).all()
            assert [row.ticker for row in companies] == ["AAA", "BBB"]
            observations = verify.scalars(select(CanonicalShareObservation)).all()
            assert len(observations) == 2
            assert all(row.shares_outstanding == 1000000 for row in observations)
    finally:
        engine.dispose()


def test_company_csv_preview_rejects_existing_company_conflicts_without_overwrite():
    engine, factory = _setup()
    try:
        with factory() as session:
            preview = preview_company_csv(session, _csv([_row("AAA", "codal-a")]))
            register_company_csv_batch(session, preview)
            session.commit()
            conflicting = preview_company_csv(session, _csv([_row("AAA", "codal-other")]))
            assert not conflicting.can_import
            assert conflicting.issues[0].code == "EXISTING_COMPANY_CONFLICT_TICKER"
            assert session.scalar(select(Company).where(Company.ticker == "AAA")).codal_symbol == "codal-a"
    finally:
        engine.dispose()


def test_company_csv_batch_rolls_back_every_row_when_a_registration_fails(monkeypatch):
    from src.companies import csv_import

    engine, factory = _setup()
    real_register = csv_import.register_company
    calls = {"count": 0}

    def fail_on_second(session, **kwargs):
        calls["count"] += 1
        if calls["count"] == 2:
            raise RuntimeError("SIMULATED_BATCH_FAILURE")
        return real_register(session, **kwargs)

    monkeypatch.setattr(csv_import, "register_company", fail_on_second)
    try:
        with factory() as session:
            preview = preview_company_csv(
                session, _csv([_row("AAA", "codal-a"), _row("BBB", "codal-b")]),
            )
            assert preview.can_import
            try:
                register_company_csv_batch(session, preview)
            except RuntimeError as exc:
                assert str(exc) == "SIMULATED_BATCH_FAILURE"
            else:
                raise AssertionError("batch failure was not propagated")
        with Session(engine) as verify:
            assert verify.scalars(select(Company)).all() == []
            assert verify.scalars(select(CanonicalShareObservation)).all() == []
    finally:
        engine.dispose()



def test_company_csv_rejects_unverified_and_placeholder_values():
    engine, factory = _setup()
    try:
        row = _row("AAA", "codal-a")
        row[2] = "UNVERIFIED"
        with factory() as session:
            preview = preview_company_csv(session, _csv([row]))
        assert not preview.can_import
        assert preview.rows == ()
        assert preview.issues[0].code == "CSV_PLACEHOLDER_VALUE"
    finally:
        engine.dispose()


def test_company_csv_accepts_persian_digits_and_grouped_share_count():
    import csv
    import io

    engine, factory = _setup()
    try:
        row = _row("AAA", "codal-a")
        row[5] = "۱"
        row[6] = "۱,۲۵۰,۰۰۰"
        row[7] = "۱۴۰۴/۰۱/۰۱"
        row[8] = "۱۴۰۴/۰۱/۰۱"
        buffer = io.StringIO(newline="")
        writer = csv.writer(buffer)
        writer.writerow(CSV_COLUMNS)
        writer.writerow(row)
        with factory() as session:
            preview = preview_company_csv(session, buffer.getvalue())
        assert preview.can_import
        assert preview.rows[0].fiscal_year_start_month == 1
        assert preview.rows[0].initial_shares_outstanding == 1250000
        assert preview.rows[0].initial_share_effective_jalali_date == (1404, 1, 1)
    finally:
        engine.dispose()


def test_company_csv_rejects_header_only_file_and_extra_columns():
    engine, factory = _setup()
    try:
        with factory() as session:
            empty = preview_company_csv(session, ",".join(CSV_COLUMNS) + "\n")
            extra = preview_company_csv(
                session,
                ",".join(CSV_COLUMNS) + "\n" + ",".join(_row("AAA", "codal-a") + ["unexpected"]) + "\n",
            )
        assert empty.issues[0].code == "CSV_NO_DATA_ROWS"
        assert extra.issues[0].code == "CSV_EXTRA_COLUMNS"
        assert not extra.can_import
    finally:
        engine.dispose()


def test_company_csv_detects_case_insensitive_existing_ticker_conflict():
    engine, factory = _setup()
    try:
        with factory() as session:
            original = preview_company_csv(session, _csv([_row("AAA", "codal-a")]))
            register_company_csv_batch(session, original)
            session.commit()
            conflicting = preview_company_csv(session, _csv([_row("aaa", "codal-b")]))
        assert not conflicting.can_import
        assert conflicting.issues[0].code == "EXISTING_COMPANY_CONFLICT_TICKER"
    finally:
        engine.dispose()



def test_company_csv_rejects_placeholder_even_in_optional_national_id():
    engine, factory = _setup()
    try:
        row = _row("AAA", "codal-a")
        row[3] = "N/A"
        with factory() as session:
            preview = preview_company_csv(session, _csv([row]))
        assert not preview.can_import
        assert preview.issues[0].code == "CSV_PLACEHOLDER_VALUE"
    finally:
        engine.dispose()


def test_company_csv_accepts_historical_share_date_before_analyzer_start():
    engine, factory = _setup()
    try:
        row = _row("HIST", "codal-hist")
        row[7] = "1404/08/20"
        row[8] = "1405/09/28"
        with factory() as session:
            preview = preview_company_csv(session, _csv([row]))
            assert preview.can_import
            ids = register_company_csv_batch(session, preview)
            session.commit()
        with Session(engine) as verify:
            company = verify.scalar(select(Company).where(Company.ticker == "HIST"))
            observation = verify.scalar(select(CanonicalShareObservation).where(
                CanonicalShareObservation.company_id == company.company_id,
            ))
            assert (observation.effective_jalali_year, observation.effective_jalali_month,
                    observation.effective_jalali_day) == (1404, 8, 20)
            assert len(ids) == 1
    finally:
        engine.dispose()
