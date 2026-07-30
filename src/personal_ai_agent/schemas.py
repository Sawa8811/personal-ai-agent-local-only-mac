from datetime import datetime
from typing import Any

from pydantic import BaseModel, ConfigDict, Field, field_validator


class HomeEventCreate(BaseModel):
    event: str
    source: str = "apple_home_shortcut"
    metadata: dict[str, Any] = Field(default_factory=dict)

    @field_validator("event", "source")
    @classmethod
    def require_non_empty(cls, value: str) -> str:
        stripped = value.strip()
        if not stripped:
            raise ValueError("must not be empty")
        return stripped


class HomeEventRead(BaseModel):
    id: int
    event: str
    source: str
    metadata: dict[str, Any]
    occurred_at: datetime

    model_config = ConfigDict(from_attributes=True)


class HomeEventList(BaseModel):
    items: list[HomeEventRead]


class HealthRead(BaseModel):
    status: str
