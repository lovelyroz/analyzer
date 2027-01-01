from __future__ import annotations

from pydantic import BaseModel, ConfigDict, Field


class LoginRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    username: str = Field(min_length=1, max_length=128)
    password: str = Field(min_length=1, max_length=1024)


class PrincipalResponse(BaseModel):
    user_id: int
    username: str
    display_name: str
    role: str


class LoginResponse(PrincipalResponse):
    session_token: str
    token_type: str = "bearer"


class StatusResponse(BaseModel):
    status: str



class IndustryResponse(BaseModel):
    industry_id: int
    industry_code: str
    industry_name: str
    parent_industry_id: int | None = None


class CompanyResponse(BaseModel):
    company_id: int
    ticker: str
    company_name: str
    industry_id: int
    industry_code: str
    industry_name: str
    codal_symbol: str | None = None
    national_id: str | None = None
    is_active: bool


class CompanyRegistrationRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    ticker: str = Field(min_length=1, max_length=50)
    company_name: str = Field(min_length=1, max_length=200)
    industry_id: int = Field(gt=0)
    codal_symbol: str = Field(min_length=1, max_length=50)
    national_id: str | None = Field(default=None, max_length=20)
    fiscal_year_start_month: int = Field(ge=1, le=12)
    initial_shares_outstanding: int = Field(ge=0)
    initial_share_effective_jalali_date: tuple[int, int, int]
    software_use_start_jalali_date: tuple[int, int, int]


class FiscalCalendarResponse(BaseModel):
    company_id: int
    fiscal_year_start_month: int | None = None
    source_identity: str | None = None


class FiscalCalendarUpdateRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    fiscal_year_start_month: int = Field(ge=1, le=12)
class UserCreateRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    username: str = Field(min_length=3, max_length=80)
    display_name: str = Field(min_length=1, max_length=120)
    password: str = Field(min_length=12, max_length=256)
    role: str = Field(pattern=r"^(ADMIN|MARKET_APPROVER|VIEWER)$")


class UserResponse(BaseModel):
    user_id: int
    username: str
    display_name: str
    role: str
    is_active: bool


class ShareObservationCreateRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    shares_outstanding: int = Field(ge=0, le=9_223_372_036_854_775_807)
    effective_jalali_date: tuple[int, int, int]
    change_reason: str = Field(min_length=1, max_length=500)
    supersedes_observation_id: int | None = Field(default=None, gt=0)


class ShareObservationResponse(BaseModel):
    share_observation_id: int
    company_id: int
    shares_outstanding: int
    effective_jalali_date: tuple[int, int, int]
    recorded_at_utc: str
    recorded_by: str | None = None
    change_reason: str | None = None
    supersedes_observation_id: int | None = None


class SoftwareUseStartUpdateRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    start_jalali_date: tuple[int, int, int]


class SoftwareUseStartResponse(BaseModel):
    company_id: int
    start_jalali_date: tuple[int, int, int] | None = None


class CompanyCsvRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    source: str = Field(min_length=1, max_length=1_048_576)


class CompanyCsvCommitRequest(CompanyCsvRequest):
    source_sha256: str = Field(pattern=r"^[0-9a-f]{64}$")


class CompanyCsvIssueResponse(BaseModel):
    line_number: int
    code: str
    detail: str


class CompanyCsvPreviewResponse(BaseModel):
    can_import: bool
    source_sha256: str
    rows: list[dict[str, object]]
    issues: list[CompanyCsvIssueResponse]


class CompanyCsvCommitResponse(BaseModel):
    company_ids: list[int]


class IngestionResultResponse(BaseModel):
    ingestion_id: int
    status: str
    records_found: int
    records_inserted: int
    records_failed: int
    records_duplicated: int = 0
    records_invalid: int = 0
    source_sha256: str
    source_byte_length: int


class OwnCredentialsUpdateRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    current_password: str = Field(min_length=1, max_length=256)
    new_password: str = Field(min_length=1, max_length=256)


class UserUpdateRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    username: str = Field(min_length=3, max_length=80)
    display_name: str = Field(min_length=1, max_length=120)
    role: str = Field(pattern=r"^(ADMIN|MARKET_APPROVER|VIEWER)$")
    new_password: str | None = Field(default=None, min_length=1, max_length=256)



class MarketExtractionRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    initial_start_date: str = Field(pattern=r"^\d{4}-\d{2}-\d{2}$")


class MarketExtractionSymbolResponse(BaseModel):
    company_id: int
    ticker: str
    start_date: str
    end_date: str
    classification: str
    rows_downloaded: int
    zero_trade_observations: list[tuple[int, int, int]] = Field(default_factory=list)
    persistence_status: str
    detail: str | None = None


class MarketExtractionRunResponse(BaseModel):
    run_id: int
    industry_id: int
    start_date: str
    end_date: str
    extraction_status: str
    persistence_status: str
    symbols_expected: int
    symbols_resolved: int
    rows_downloaded: int
    rows_inserted: int
    rows_duplicated: int
    industry_watermark_advanced: bool
    detail: str | None = None
    industry_name: str | None = None
    csv_content: str | None = None
    symbols: list[MarketExtractionSymbolResponse] = Field(default_factory=list)


class MarketExtractionCsvSaveRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    saved: bool
