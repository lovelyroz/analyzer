"""FX persistence entry points."""

from __future__ import annotations

from src.core.service_operation_logging import service_operation

import logging
from pathlib import Path
from typing import Optional, Sequence, Union

from sqlalchemy.orm import Session

from src.authentication import AuthenticatedPrincipal

from src.ingestion.fx.adapter import load_fx_xlsx_inputs
from src.ingestion.service import FxIngestionResult, FxRateInput, ingest_fx_rates
from src.ingestion.feed_profile_repository import resolve_profile

_logger = logging.getLogger("analyzer.ingestion.fx")


@service_operation("ingestion.fx.ingestion.ingest_fx_xlsx")
def ingest_fx_xlsx(
    session: Session,
    path: Union[str, Path],
    *,
    rate_type: str,
    rates_in_toman: bool = False,
    source_label: Optional[str] = None,
    principal: AuthenticatedPrincipal | None = None,
) -> FxIngestionResult:
    """Adapter + core: XLSX → FxRateInput[] → fx_rates."""
    label = source_label or f"XLSX_{rate_type}"
    inputs = load_fx_xlsx_inputs(
        path,
        rate_type=rate_type,
        rates_in_toman=rates_in_toman,
        source_label=label,
    )
    return ingest_fx_rates(session, inputs, source_label=label, principal=principal)


@service_operation("ingestion.fx.ingestion.ingest_fx_xlsx_for_profile")
def ingest_fx_xlsx_for_profile(
    session: Session,
    path: Union[str, Path],
    *,
    profile_key: str,
    version_number: int,
    principal: AuthenticatedPrincipal | None = None,
) -> FxIngestionResult:
    """V1 FX admission path: type, USD/IRR, sell side and unit come from profile."""
    from src.ingestion.fx.adapter import parse_fx_xlsx

    profile = resolve_profile(
        session, domain="FX", profile_key=profile_key,
        version_number=version_number,
    )
    config = profile.config
    try:
        parsed = parse_fx_xlsx(
            path,
            rate_type=config["rate_type"],
            source_label=config["source_identity"],
        )
    except Exception:
        _logger.warning(
            "fx_workbook_parse_failed operation=ingestion.fx.ingest_fx_xlsx_for_profile "
            "failure_code=FX_WORKBOOK_READ_FAILED"
        )
        return ingest_fx_rates(
            session, [], source_label=config["source_identity"],
            _prevalidation_errors=("FX_WORKBOOK_READ_FAILED",),
            _records_found=0,
            _feed_profile_version_id=profile.feed_profile_version_id,
            principal=principal,
        )

    if parsed["conversion_factor"] != str(config["multiplier"]):
        parsed["errors"].append("FX_PROFILE_CONVERSION_MISMATCH")
    for item in parsed["inputs"]:
        if (
            item.rate_type != config["rate_type"]
            or item.currency_from != config["currency_from"]
            or item.currency_to != config["currency_to"]
            or item.source != config["source_identity"]
        ):
            parsed["errors"].append("FX_PROFILE_INPUT_MISMATCH")
            break

    identical_duplicates = sum("identical duplicate" in error for error in parsed["errors"])
    hard_errors = tuple(
        error for error in parsed["errors"]
        if "identical duplicate" not in error
    )
    return ingest_fx_rates(
        session,
        parsed["inputs"],
        source_label=config["source_identity"],
        _prevalidation_errors=hard_errors,
        _records_found=parsed["records_found"],
        _parser_duplicate_count=identical_duplicates,
        _feed_profile_version_id=profile.feed_profile_version_id,
        principal=principal,
    )


__all__ = [
    "FxRateInput", "FxIngestionResult", "ingest_fx_rates",
    "ingest_fx_xlsx", "ingest_fx_xlsx_for_profile",
]
