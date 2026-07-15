from __future__ import annotations

from pydantic import BaseModel, Field

from core.models.event import Event


class Timeline(BaseModel):

    events: list[Event] = Field(default_factory=list)

    def sort(self):

        self.events.sort(

            key=lambda e: (

                e.absolute_datetime is None,

                e.absolute_datetime

            )

        )

        return self