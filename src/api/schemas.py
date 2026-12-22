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
