from __future__ import annotations

from typing import Any

from pydantic import Field

from core.enums.statement_type import StatementType
from core.models.base import JusticeBaseModel


class Statement(JusticeBaseModel):
    """
    Represents a verbal or written statement.
    """

    speaker_id: str

    statement_type: StatementType = StatementType.UNKNOWN

    text: str

    confidence: float = Field(
        default=1.0,
        ge=0.0,
        le=1.0
    )

    event_id: str | None = None

    metadata: dict[str, Any] = Field(default_factory=dict)