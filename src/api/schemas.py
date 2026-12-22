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
