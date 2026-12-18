"""Transactional repository operations for approved, versioned Feed Profiles.

Actor identifiers are injected by the host application. This module does not
pretend to authenticate an operator; production approval must pass the actor
from the host's authenticated principal.
"""
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Any, Mapping

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from src.authentication import AuthenticatedPrincipal, require_permission_actor
from src.ingestion.approval_catalog import resolve_approval
from src.ingestion.feed_profile_contract import (
    FeedProfileContractError,
    canonical_config_json,
    config_sha256,
    validate_config_digest,
    validate_fx_config,
    validate_market_config,
    validate_profile_key,
)
from src.models.entity import Company
from src.models.feed_profile import (
    FeedProfile,
    FeedProfileFxConfig,
    FeedProfileMarketConfig,
    FeedProfileVersion,
)


class FeedProfileRepositoryError(ValueError):
    def __init__(self, code: str):
        self.code = code
        super().__init__(code)


@dataclass(frozen=True)
class ResolvedFeedProfile:
    feed_profile_id: int
    feed_profile_version_id: int
    domain: str
    profile_key: str
    version_number: int
    config_sha256: str
    approval_ref: str
    config: Mapping[str, Any]


def _actor(value: str, code: str) -> str:
    if not isinstance(value, str) or not value.strip() or len(value.strip()) > 120:
        raise FeedProfileRepositoryError(code)
    return value.strip()


def _now_utc_naive() -> datetime:
    return datetime.now(timezone.utc).replace(tzinfo=None)


def _validated_config(domain: str, config: Mapping[str, Any]) -> dict[str, Any]:
    try:
        if domain == "MARKET":
            return validate_market_config(config)
        if domain == "FX":
            return validate_fx_config(config)
    except FeedProfileContractError as exc:
        raise FeedProfileRepositoryError(exc.code) from None
    raise FeedProfileRepositoryError("FEED_PROFILE_DOMAIN_UNSUPPORTED")


def _assert_typed_config(domain: str, subtype: Any, config: Mapping[str, Any]) -> None:
    if domain == "MARKET":
        expected = {
            "company_id": config["company_id"],
            "ticker": config["ticker"],
            "market_identity": config["market_identity"],
            "source_identity": config["source_identity"],
            "calendar": config["calendar"],
        }
    else:
        expected = {
            "source_identity": config["source_identity"],
            "rate_type": config["rate_type"],
            "currency_from": config["currency_from"],
            "currency_to": config["currency_to"],
            "quote_side": config["quote_side"],
            "input_unit": config["input_unit"],
            "canonical_unit": config["canonical_unit"],
            "multiplier": config["multiplier"],
            "calendar": config["calendar"],
        }
    if any(getattr(subtype, key) != value for key, value in expected.items()):
        raise FeedProfileRepositoryError("FEED_PROFILE_TYPED_CONFIG_MISMATCH")


def _scope(profile: FeedProfile, version: FeedProfileVersion) -> dict[str, str]:
    return {
        "config_sha256": version.config_sha256,
        "domain": profile.domain,
        "feed_profile_id": str(profile.feed_profile_id),
        "version_number": str(version.version_number),
    }


def create_profile(
    session: Session, *, domain: str, profile_key: str, actor: AuthenticatedPrincipal,
    company_id: int | None = None,
) -> FeedProfile:
    if domain not in {"MARKET", "FX"}:
        raise FeedProfileRepositoryError("FEED_PROFILE_DOMAIN_UNSUPPORTED")
    if domain == "MARKET" and (type(company_id) is not int or company_id <= 0):
        raise FeedProfileRepositoryError("FEED_PROFILE_MARKET_COMPANY_REQUIRED")
    if domain == "FX" and company_id is not None:
        raise FeedProfileRepositoryError("FEED_PROFILE_FX_COMPANY_FORBIDDEN")
    if domain == "MARKET" and session.get(Company, company_id) is None:
        raise FeedProfileRepositoryError("FEED_PROFILE_COMPANY_NOT_FOUND")
    try:
        profile_key = validate_profile_key(profile_key)
    except FeedProfileContractError as exc:
        raise FeedProfileRepositoryError(exc.code) from None
    actor_id = require_permission_actor(session, actor, permission="feed_profile.manage")
    profile = FeedProfile(
        domain=domain, profile_key=profile_key, company_id=company_id,
        created_by=actor_id
    )
    session.add(profile)
    session.flush()
    return profile


def create_draft_version(
    session: Session,
    *,
    feed_profile_id: int,
    config: Mapping[str, Any],
    actor: AuthenticatedPrincipal,
    supersedes_version_id: int | None = None,
) -> FeedProfileVersion:
    profile = session.get(FeedProfile, feed_profile_id)
    if profile is None:
        raise FeedProfileRepositoryError("FEED_PROFILE_NOT_FOUND")
    normalized = _validated_config(profile.domain, config)
    if profile.domain == "MARKET" and normalized["company_id"] != profile.company_id:
        raise FeedProfileRepositoryError("FEED_PROFILE_COMPANY_SCOPE_MISMATCH")
    actor_id = require_permission_actor(session, actor, permission="feed_profile.manage")

    if supersedes_version_id is not None:
        predecessor = session.get(FeedProfileVersion, supersedes_version_id)
        if (
            predecessor is None
            or predecessor.feed_profile_id != profile.feed_profile_id
            or predecessor.status not in {"APPROVED", "RETIRED"}
        ):
            raise FeedProfileRepositoryError("FEED_PROFILE_SUPERSESSION_INVALID")

    next_number = session.scalar(
        select(func.coalesce(func.max(FeedProfileVersion.version_number), 0))
        .where(FeedProfileVersion.feed_profile_id == profile.feed_profile_id)
    ) + 1
    serialized = canonical_config_json(normalized)
    version = FeedProfileVersion(
        feed_profile_id=profile.feed_profile_id,
        version_number=next_number,
        config_schema_version=1,
        config_sha256=config_sha256(normalized),
        status="DRAFT",
        supersedes_version_id=supersedes_version_id,
        created_by=actor_id,
    )
    session.add(version)
    session.flush()

    if profile.domain == "MARKET":
        session.add(FeedProfileMarketConfig(
            feed_profile_version_id=version.feed_profile_version_id,
            company_id=normalized["company_id"],
            ticker=normalized["ticker"],
            market_identity=normalized["market_identity"],
            source_identity=normalized["source_identity"],
            calendar=normalized["calendar"],
            config_json=serialized,
        ))
    else:
        session.add(FeedProfileFxConfig(
            feed_profile_version_id=version.feed_profile_version_id,
            source_identity=normalized["source_identity"],
            rate_type=normalized["rate_type"],
            currency_from=normalized["currency_from"],
            currency_to=normalized["currency_to"],
            quote_side=normalized["quote_side"],
            input_unit=normalized["input_unit"],
            canonical_unit=normalized["canonical_unit"],
            multiplier=normalized["multiplier"],
            calendar=normalized["calendar"],
            config_json=serialized,
        ))
    session.flush()
    return version


def approve_version(
    session: Session,
    *,
    feed_profile_version_id: int,
    approval_ref: str,
    actor: AuthenticatedPrincipal,
) -> FeedProfileVersion:
    version = session.get(FeedProfileVersion, feed_profile_version_id)
    if version is None:
        raise FeedProfileRepositoryError("FEED_PROFILE_VERSION_NOT_FOUND")
    if version.status != "DRAFT":
        raise FeedProfileRepositoryError("FEED_PROFILE_VERSION_NOT_DRAFT")
    profile = session.get(FeedProfile, version.feed_profile_id)
    if profile is None:
        raise FeedProfileRepositoryError("FEED_PROFILE_NOT_FOUND")

    if profile.domain == "MARKET":
        subtype = session.get(FeedProfileMarketConfig, version.feed_profile_version_id)
    else:
        subtype = session.get(FeedProfileFxConfig, version.feed_profile_version_id)
    if subtype is None:
        raise FeedProfileRepositoryError("FEED_PROFILE_CONFIG_MISSING")

    try:
        import json
        stored_config = json.loads(subtype.config_json)
        normalized = _validated_config(profile.domain, stored_config)
        _assert_typed_config(profile.domain, subtype, normalized)
        if profile.domain == "MARKET" and normalized["company_id"] != profile.company_id:
            raise FeedProfileRepositoryError("FEED_PROFILE_COMPANY_SCOPE_MISMATCH")
        validate_config_digest(normalized, version.config_sha256)
        if canonical_config_json(normalized) != subtype.config_json:
            raise FeedProfileRepositoryError("FEED_PROFILE_CONFIG_NOT_CANONICAL")
        approval = resolve_approval(
            session,
            approval_kind="feed_profile_version",
            external_identity=f"{profile.feed_profile_id}:{version.version_number}",
            expected_scope=_scope(profile, version),
            approval_ref=approval_ref,
        )
    except FeedProfileContractError as exc:
        raise FeedProfileRepositoryError(exc.code) from None

    actor_id = require_permission_actor(session, actor, permission="feed_profile.approve")
    approval_time = _now_utc_naive()
    active_version = session.scalar(select(FeedProfileVersion).where(
        FeedProfileVersion.feed_profile_id == profile.feed_profile_id,
        FeedProfileVersion.status == "APPROVED",
    ))
    if active_version is not None:
        if version.supersedes_version_id != active_version.feed_profile_version_id:
            raise FeedProfileRepositoryError("FEED_PROFILE_ACTIVE_VERSION_REQUIRES_SUPERSESSION")
        active_version.status = "RETIRED"
        active_version.retired_by = actor_id
        active_version.retired_at = approval_time
        session.flush()

    version.approval_ref = approval.approval_ref
    version.approved_by = actor_id
    version.approved_at = approval_time
    version.status = "APPROVED"
    session.flush()
    return version


def retire_version(
    session: Session, *, feed_profile_version_id: int, actor: AuthenticatedPrincipal,
) -> FeedProfileVersion:
    version = session.get(FeedProfileVersion, feed_profile_version_id)
    if version is None:
        raise FeedProfileRepositoryError("FEED_PROFILE_VERSION_NOT_FOUND")
    if version.status != "APPROVED":
        raise FeedProfileRepositoryError("FEED_PROFILE_VERSION_NOT_APPROVED")
    actor_id = require_permission_actor(session, actor, permission="feed_profile.approve")
    version.status = "RETIRED"
    version.retired_by = actor_id
    version.retired_at = _now_utc_naive()
    session.flush()
    return version


def resolve_profile(
    session: Session, *, domain: str, profile_key: str, version_number: int
) -> ResolvedFeedProfile:
    """Resolve an exact approved version; deliberately never selects 'latest'."""
    if type(version_number) is not int or version_number <= 0:
        raise FeedProfileRepositoryError("FEED_PROFILE_VERSION_REQUIRED")
    try:
        profile_key = validate_profile_key(profile_key)
    except FeedProfileContractError as exc:
        raise FeedProfileRepositoryError(exc.code) from None

    profile = session.scalar(select(FeedProfile).where(
        FeedProfile.domain == domain, FeedProfile.profile_key == profile_key
    ))
    if profile is None:
        raise FeedProfileRepositoryError("FEED_PROFILE_NOT_FOUND")
    version = session.scalar(select(FeedProfileVersion).where(
        FeedProfileVersion.feed_profile_id == profile.feed_profile_id,
        FeedProfileVersion.version_number == version_number,
    ))
    if version is None:
        raise FeedProfileRepositoryError("FEED_PROFILE_VERSION_NOT_FOUND")
    if version.status != "APPROVED" or not version.approval_ref:
        raise FeedProfileRepositoryError("FEED_PROFILE_VERSION_NOT_APPROVED")

    subtype = (
        session.get(FeedProfileMarketConfig, version.feed_profile_version_id)
        if domain == "MARKET"
        else session.get(FeedProfileFxConfig, version.feed_profile_version_id)
    )
    if subtype is None:
        raise FeedProfileRepositoryError("FEED_PROFILE_CONFIG_MISSING")

    import json
    try:
        config = _validated_config(domain, json.loads(subtype.config_json))
        _assert_typed_config(domain, subtype, config)
        if domain == "MARKET" and config["company_id"] != profile.company_id:
            raise FeedProfileRepositoryError("FEED_PROFILE_COMPANY_SCOPE_MISMATCH")
        validate_config_digest(config, version.config_sha256)
        if canonical_config_json(config) != subtype.config_json:
            raise FeedProfileRepositoryError("FEED_PROFILE_CONFIG_NOT_CANONICAL")
        approval = resolve_approval(
            session,
            approval_kind="feed_profile_version",
            external_identity=f"{profile.feed_profile_id}:{version.version_number}",
            expected_scope=_scope(profile, version),
            approval_ref=version.approval_ref,
        )
    except FeedProfileContractError as exc:
        raise FeedProfileRepositoryError(exc.code) from None

    return ResolvedFeedProfile(
        feed_profile_id=profile.feed_profile_id,
        feed_profile_version_id=version.feed_profile_version_id,
        domain=profile.domain,
        profile_key=profile.profile_key,
        version_number=version.version_number,
        config_sha256=version.config_sha256,
        approval_ref=approval.approval_ref,
        config=config,
    )
