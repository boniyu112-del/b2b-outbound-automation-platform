import re
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, field_validator


LeadStatus = Literal[
    "new",
    "qualified",
    "contacted",
    "replied",
    "meeting",
    "disqualified",
]


class LeadCreate(BaseModel):
    company_name: str = Field(min_length=1, max_length=200)
    contact_name: str = Field(min_length=1, max_length=150)
    email: str = Field(min_length=5, max_length=254)
    website: str | None = None
    industry: str | None = None
    company_size: str | None = None
    status: LeadStatus = "new"
    source: str | None = None

    @field_validator("email")
    @classmethod
    def validate_email(cls, value: str) -> str:
        value = value.strip().lower()
        if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", value):
            raise ValueError("Invalid email format")
        return value

    @field_validator("company_name", "contact_name")
    @classmethod
    def validate_names(cls, value: str) -> str:
        value = value.strip()
        if not value:
            raise ValueError("Field cannot be blank")
        return value


class LeadUpdate(BaseModel):
    company_name: str | None = Field(default=None, max_length=200)
    contact_name: str | None = Field(default=None, max_length=150)
    email: str | None = Field(default=None, max_length=254)
    website: str | None = None
    industry: str | None = None
    company_size: str | None = None
    status: LeadStatus | None = None
    source: str | None = None

    @field_validator("email")
    @classmethod
    def validate_email(cls, value):
        if value is None:
            return value
        value = value.strip().lower()
        if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", value):
            raise ValueError("Invalid email format")
        return value


class LeadRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    company_name: str
    contact_name: str
    email: str
    website: str | None
    industry: str | None
    company_size: str | None
    status: str
    source: str | None
    created_at: object
