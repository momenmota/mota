from __future__ import annotations

from datetime import datetime, timezone
from uuid import uuid4

from pydantic import BaseModel, ConfigDict, Field


class JusticeBaseModel(BaseModel):
    """
    Base model used by all JusticeOS models.
    """

    model_config = ConfigDict(
        extra="forbid",
        validate_assignment=True,
        arbitrary_types_allowed=True,
    )

    id: str = Field(default_factory=lambda: str(uuid4()))

    created_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc)
    )