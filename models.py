from __future__ import annotations

from datetime import datetime
from typing import Optional

from pydantic import Field

from core.models.base import JusticeBaseModel


class TimelineEvent(JusticeBaseModel):
    """
    حدث واحد داخل الخط الزمني للقضية.
    """

    title: str

    description: str = ""

    actor: Optional[str] = None

    action: Optional[str] = None

    target: Optional[str] = None

    location: Optional[str] = None

    absolute_datetime: Optional[datetime] = None

    relative_expression: Optional[str] = None

    original_text: str = ""

    confidence: float = 1.0

    metadata: dict = Field(default_factory=dict)


class Timeline(JusticeBaseModel):
    """
    الخط الزمني الكامل للقضية.
    """

    events: list[TimelineEvent] = Field(default_factory=list)

    def add(self, event: TimelineEvent):
        self.events.append(event)

    def sort(self):
        self.events.sort(
            key=lambda e: (
                e.absolute_datetime is None,
                e.absolute_datetime
            )
        )

    def __len__(self):
        return len(self.events)

    def __iter__(self):
        return iter(self.events)