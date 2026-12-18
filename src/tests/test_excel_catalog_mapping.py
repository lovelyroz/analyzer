from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from src.ingestion.approval_catalog import canonical_scope_json
from src.ingestion.excel.canonical_input import DurationBasis, JalaliPeriod, TemporalType
from src.ingestion.excel.catalog_mapping import CatalogMappingError, build_catalog_backed_specs
from src.models.canonical import CanonicalApproval


def _session():
    engine = create_engine("sqlite:///:memory:")
    CanonicalApproval.__table__.create(engine)
    return engine, sessionmaker(bind=engine)


def _add(session, kind, identity, scope, ref=None, active=True):
    session.add(CanonicalApproval(
        approval_ref=ref or f"approval:{kind}:{identity}",
        approval_kind=kind,
        external_identity=identity,
        scope_json=canonical_scope_json(scope),
        is_active=active,
    ))
    session.flush()


def _seed(session):
    _add(session, "company", "parsian", {"industry_code": "BANK"})
    _add(session, "report_type", "PERIODIC_FINANCIAL", {"company_id": "parsian"})
    _add(session, "report_version", "parsian-q1-v1", {
        "company_id": "parsian",
        "report_type_id": "PERIODIC_FINANCIAL",
        "report_version_id": "parsian-q1-v1",
    })
    _add(session, "metric", "metric-cash", {"industry_code": "BANK"})
    _add(session, "source_unit", "RIAL", {"metric_id": "metric-cash"})
    _add(session, "source_currency", "IRR", {"metric_id": "metric-cash"})
    _add(session, "source_scale", "MILLION", {"metric_id": "metric-cash"})
    _add(session, "period_mapping", "FY1404-YTD", {
        "report_type_id": "PERIODIC_FINANCIAL",
        "temporal_type": "DURATION",
        "duration_basis": "YTD",
    })
    _add(session, "source_label", "cash-label", {
        "report_type_id": "PERIODIC_FINANCIAL",
        "template_id": "bank-template",
        "template_version": "v4",
        "template_sha256": "a" * 64,
    })
    _add(session, "source_header", "amount-header", {
        "report_type_id": "PERIODIC_FINANCIAL",
        "template_id": "bank-template",
        "template_version": "v4",
        "template_sha256": "a" * 64,
    })


def _build(session, selections=None):
    return build_catalog_backed_specs(
        session,
        company_id="parsian",
        report_type_id="PERIODIC_FINANCIAL",
        report_version_id="parsian-q1-v1",
        industry_code="BANK",
        template_id="bank-template",
        template_version="v4",
        template_sha256="a" * 64,
        period=JalaliPeriod(
            TemporalType.DURATION, (1404, 1, 1), (1404, 3, 31), DurationBasis.YTD,
        ),
        selections_by_coordinate=selections or {
            "D17": {
                "metric": "metric-cash",
                "source_unit": "RIAL",
                "source_currency": "IRR",
                "source_scale": "MILLION",
                "period_mapping": "FY1404-YTD",
                "source_label": "cash-label",
                "source_header": "amount-header",
            },
        },
    )


def test_builds_canonical_specs_only_from_exact_scope_active_approvals():
    engine, factory = _session()
    try:
        with factory() as session:
            _seed(session)
            specs = _build(session)
            spec = specs["D17"]
            assert spec.company.identity == "parsian"
            assert spec.report_type.identity == "PERIODIC_FINANCIAL"
            assert spec.report_version.identity == "parsian-q1-v1"
            assert spec.metric.identity == "metric-cash"
            assert spec.source_unit.identity == "RIAL"
            assert spec.source_currency.identity == "IRR"
            assert spec.source_scale.identity == "MILLION"
            assert spec.period_mapping.identity == "FY1404-YTD"
            assert spec.source_label.identity == "cash-label"
            assert spec.source_header.identity == "amount-header"
            assert spec.period.duration_basis is DurationBasis.YTD
            assert spec.metric.approval_ref == "approval:metric:metric-cash"
    finally:
        engine.dispose()


def test_rejects_metric_approval_from_wrong_industry_scope():
    engine, factory = _session()
    try:
        with factory() as session:
            _seed(session)
            session.add(CanonicalApproval(
                approval_ref="wrong-scope",
                approval_kind="metric",
                external_identity="metric-other",
                scope_json=canonical_scope_json({"industry_code": "NONBANK"}),
                is_active=True,
            ))
            session.flush()
            try:
                _build(session, {"D17": {
                    "metric": "metric-other",
                    "source_unit": "RIAL",
                    "source_currency": "IRR",
                    "source_scale": "MILLION",
                    "period_mapping": "FY1404-YTD",
                }})
            except CatalogMappingError as exc:
                assert exc.code == "APPROVAL_MISSING"
                assert exc.coordinate == "D17"
            else:
                raise AssertionError("wrong-scope metric approval must fail closed")
    finally:
        engine.dispose()


def test_rejects_duplicate_active_metric_approvals_even_when_identity_matches():
    engine, factory = _session()
    try:
        with factory() as session:
            _seed(session)
            _add(session, "metric", "metric-cash", {"industry_code": "BANK"}, ref="duplicate-metric")
            try:
                _build(session)
            except CatalogMappingError as exc:
                assert exc.code == "APPROVAL_AMBIGUOUS"
                assert exc.coordinate == "D17"
            else:
                raise AssertionError("duplicate active metric approvals must fail closed")
    finally:
        engine.dispose()


def test_optional_source_label_and_header_are_not_fabricated():
    engine, factory = _session()
    try:
        with factory() as session:
            _seed(session)
            specs = _build(session, {"D17": {
                "metric": "metric-cash",
                "source_unit": "RIAL",
                "source_currency": "IRR",
                "source_scale": "MILLION",
                "period_mapping": "FY1404-YTD",
            }})
            assert specs["D17"].source_label is None
            assert specs["D17"].source_header is None
    finally:
        engine.dispose()


def test_rejects_period_mapping_approved_for_another_temporal_basis():
    engine, factory = _session()
    try:
        with factory() as session:
            _seed(session)
            session.add(CanonicalApproval(
                approval_ref="wrong-period-basis",
                approval_kind="period_mapping",
                external_identity="wrong-period",
                scope_json=canonical_scope_json({
                    "report_type_id": "PERIODIC_FINANCIAL",
                    "temporal_type": "INSTANT",
                    "duration_basis": "INSTANT",
                }),
                is_active=True,
            ))
            session.flush()
            try:
                _build(session, {"D17": {
                    "metric": "metric-cash",
                    "source_unit": "RIAL",
                    "source_currency": "IRR",
                    "source_scale": "MILLION",
                    "period_mapping": "wrong-period",
                }})
            except CatalogMappingError as exc:
                assert exc.code == "APPROVAL_MISSING"
                assert exc.coordinate == "D17"
            else:
                raise AssertionError("period mapping from a different temporal scope must fail")
    finally:
        engine.dispose()


def test_rejects_malformed_template_fingerprint_before_catalog_lookup():
    engine, factory = _session()
    try:
        with factory() as session:
            try:
                build_catalog_backed_specs(
                    session,
                    company_id="parsian",
                    report_type_id="PERIODIC_FINANCIAL",
                    report_version_id="parsian-q1-v1",
                    industry_code="BANK",
                    template_id="bank-template",
                    template_version="v4",
                    template_sha256="not-a-sha256",
                    period=JalaliPeriod(
                        TemporalType.DURATION, (1404, 1, 1), (1404, 3, 31), DurationBasis.YTD,
                    ),
                    selections_by_coordinate={"D17": {}},
                )
            except CatalogMappingError as exc:
                assert exc.code == "TEMPLATE_HASH_INVALID"
            else:
                raise AssertionError("malformed template fingerprint must fail")
    finally:
        engine.dispose()
