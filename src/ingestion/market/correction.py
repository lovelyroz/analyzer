"""Formal, audited corrections for existing MarketDaily economic keys."""
from __future__ import annotations

from datetime import datetime, timezone
from decimal import Decimal
from typing import Any

from sqlalchemy import text
from sqlalchemy.orm import Session

from src.models.market import MarketDaily, MarketDailyCorrection


_NUMERIC_FIELDS = {
    "open_price", "high_price", "low_price", "close_price",
    "adjusted_close", "value", "volume", "trade_count",
}
_TEXT_FIELDS = {
    "source_jalali_date", "source_ticker", "source_name", "source",
}
_ALLOWED_FIELDS = _NUMERIC_FIELDS | _TEXT_FIELDS


def _payload_expression(alias: str) -> str:
    fields = []
    for name in sorted(_ALLOWED_FIELDS):
        fields.extend((f"'{name}'", f"CAST({alias}.{name} AS TEXT)"))
    return "json_object(" + ",".join(fields) + ")"


def _payload_for_values(session: Session, values: dict[str, Any]) -> str:
    fields = []
    params: dict[str, Any] = {}
    for index, name in enumerate(sorted(_ALLOWED_FIELDS)):
        key = f"v{index}"
        value = values.get(name)
        fields.append(f"'{name}'")
        if name in _NUMERIC_FIELDS:
            fields.append(f"CAST(CAST(:{key} AS NUMERIC) AS TEXT)")
            if isinstance(value, Decimal):
                value = str(value)
        else:
            fields.append(f"CAST(:{key} AS TEXT)")
        params[key] = value
    return session.execute(
        text("SELECT json_object(" + ",".join(fields) + ")"),
        params,
    ).scalar_one()


def correct_market_daily(
    session: Session,
    *,
    market_data_id: int,
    corrected_values: dict[str, Any],
    reason: str,
    authorized_actor: str,
) -> MarketDailyCorrection:
    """Apply one explicit correction; caller supplies actor from its auth boundary.

    The operation commits atomically. Economic identity fields are never mutable.
    """
    if not isinstance(reason, str) or not reason.strip() or len(reason) > 500:
        raise ValueError("MARKET_CORRECTION_REASON_REQUIRED")
    if (not isinstance(authorized_actor, str) or not authorized_actor.strip()
            or len(authorized_actor) > 120):
        raise ValueError("MARKET_CORRECTION_AUTHORIZED_ACTOR_REQUIRED")
    if not isinstance(corrected_values, dict) or not corrected_values:
        raise ValueError("MARKET_CORRECTION_VALUES_REQUIRED")
    unknown = set(corrected_values) - _ALLOWED_FIELDS
    if unknown:
        raise ValueError("MARKET_CORRECTION_FIELD_NOT_ALLOWED:" + ",".join(sorted(unknown)))

    try:
        row = (
            session.query(MarketDaily)
            .filter(MarketDaily.market_data_id == market_data_id)
            .populate_existing()
            .with_for_update()
            .one_or_none()
        )
        if row is None:
            raise LookupError("MARKET_CORRECTION_TARGET_NOT_FOUND")

        before = {
            name: getattr(row, name) for name in _ALLOWED_FIELDS
        }
        after = dict(before)
        after.update(corrected_values)
        prior_json = session.execute(
            text("SELECT " + _payload_expression("m") +
                 " FROM market_daily m WHERE m.market_data_id=:market_data_id"),
            {"market_data_id": market_data_id},
        ).scalar_one()
        corrected_json = _payload_for_values(session, after)
        if prior_json == corrected_json:
            raise ValueError("MARKET_CORRECTION_NO_PAYLOAD_CHANGE")

        correction = MarketDailyCorrection(
            market_data_id=market_data_id,
            prior_payload_json=prior_json,
            corrected_payload_json=corrected_json,
            reason=reason.strip(),
            authorized_actor=authorized_actor.strip(),
            recorded_at=datetime.now(timezone.utc).replace(tzinfo=None),
        )
        session.add(correction)
        session.flush()

        for name, value in corrected_values.items():
            setattr(row, name, value)
        session.flush()
        session.commit()
        return correction
    except Exception:
        session.rollback()
        raise
