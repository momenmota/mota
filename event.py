from __future__ import annotations

from datetime import datetime
from uuid import uuid4

from pydantic import BaseModel, Field


class Event(BaseModel):

    id: str = Field(default_factory=lambda: str(uuid4()))

    title: str = ""

    verb: str = ""

    subject: str = ""

    object: str = ""

    location: str | None = None

    absolute_datetime: datetime | None = None

    relative_time: str | None = None

    source_sentence: str = ""

    confidence: float = 1.0

    metadata: dict = Field(default_factory=dict)

    def has_time(self) -> bool:

        return self.absolute_datetime is not None

    def has_location(self) -> bool:

        return self.location is not None

    def is_confident(self) -> bool:

        return self.confidence >= 0.75