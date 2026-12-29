"""Formal, audited corrections for existing MarketDaily economic keys."""
from __future__ import annotations

from decimal import Decimal
from typing import Any, Protocol, runtime_checkable

from sqlalchemy import text
from sqlalchemy.orm import Session

from src.core.service_operation_logging import service_operation
from src.models.market import MarketDaily, MarketDailyCorrection


@runtime_checkable
class MarketCorrectionAuthorizer(Protocol):
    """Trusted host-authentication adapter for MarketDaily correction permission."""

    def authorize_market_correction(
        self, session: Session, *, market_data_id: int
    ) -> str:
        """Authorize the current principal and return its stable actor identifier.

        Implementations must derive identity from the authenticated host session,
        enforce the correction permission, and raise PermissionError on denial.
        They must never trust an actor name supplied by an untrusted caller.
        """


_NUMERIC_FIELDS = {
    "open_price", "high_price", "low_price", "close_price",
    "adjusted_close", "value",
}
_INTEGER_FIELDS = {"volume", "trade_count"}
_TEXT_FIELDS = {
    "source_jalali_date", "source_ticker", "source_name", "source",
}
_ALLOWED_FIELDS = _NUMERIC_FIELDS | _INTEGER_FIELDS | _TEXT_FIELDS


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


@service_operation("ingestion.market.correct_market_daily")
def correct_market_daily(
    session: Session,
    *,
    market_data_id: int,
    corrected_values: dict[str, Any],
    reason: str,
    authorizer: MarketCorrectionAuthorizer,
) -> MarketDailyCorrection:
    """Apply one explicit correction after host authorization.

    The host authorizer must bind the current authenticated principal to the
    correction permission. Actor identity is never accepted as a caller string.
    The operation commits atomically; economic identity fields are immutable.
    """
    if not isinstance(reason, str) or not reason.strip() or len(reason) > 500:
        raise ValueError("MARKET_CORRECTION_REASON_REQUIRED")
    if not isinstance(corrected_values, dict) or not corrected_values:
        raise ValueError("MARKET_CORRECTION_VALUES_REQUIRED")
    unknown = set(corrected_values) - _ALLOWED_FIELDS
    if unknown:
        raise ValueError("MARKET_CORRECTION_FIELD_NOT_ALLOWED:" + ",".join(sorted(unknown)))
    if not isinstance(authorizer, MarketCorrectionAuthorizer):
        raise TypeError("MARKET_CORRECTION_AUTHORIZER_REQUIRED")

    for name, value in corrected_values.items():
        if name in _NUMERIC_FIELDS:
            if value is None and name not in {"open_price", "high_price", "low_price", "adjusted_close"}:
                raise ValueError("MARKET_CORRECTION_REQUIRED_NUMERIC_FIELD")
            if value is not None:
                try:
                    number = Decimal(str(value))
                except Exception as exc:
                    raise ValueError("MARKET_CORRECTION_INVALID_NUMERIC_VALUE") from exc
                if not number.is_finite():
                    raise ValueError("MARKET_CORRECTION_INVALID_NUMERIC_VALUE")
                normalized = number.normalize()
                fractional_digits = max(0, -normalized.as_tuple().exponent)
                integer_digits = max(0, len(normalized.as_tuple().digits) + normalized.as_tuple().exponent)
                max_integer_digits = 22 if name == "value" else 16
                if fractional_digits > 2 or integer_digits > max_integer_digits:
                    raise ValueError("MARKET_CORRECTION_NUMERIC_PRECISION_EXCEEDED")
        elif name in _INTEGER_FIELDS:
            if type(value) is not int or not 0 <= value <= 2_147_483_647:
                raise ValueError("MARKET_CORRECTION_INVALID_INTEGER_VALUE")
        elif value is not None:
            max_length = {"source_jalali_date": 20, "source_ticker": 100,
                          "source_name": 200, "source": 100}[name]
            if not isinstance(value, str) or len(value) > max_length:
                raise ValueError("MARKET_CORRECTION_INVALID_SOURCE_VALUE")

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

        actor_id = authorizer.authorize_market_correction(
            session, market_data_id=market_data_id
        )
        if not isinstance(actor_id, str) or not actor_id.strip() or len(actor_id) > 120:
            raise PermissionError("MARKET_CORRECTION_AUTHENTICATED_ACTOR_REQUIRED")

        after = {name: getattr(row, name) for name in _ALLOWED_FIELDS}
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
            authorized_actor=actor_id.strip(),
        )
        session.add(correction)
        session.flush()

        for name, value in corrected_values.items():
            setattr(row, name, value)
        session.flush()
        session.refresh(correction)
        session.commit()
        return correction
    except Exception:
        session.rollback()
        raise
