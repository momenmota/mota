from pydantic import Field

from core.models.base import JusticeBaseModel
from core.models.legal_event import LegalEvent


class EventList(JusticeBaseModel):

    events: list[LegalEvent] = Field(default_factory=list)

    def add(self, event: LegalEvent):

        self.events.append(event)

    def __iter__(self):

        return iter(self.events)

    def __len__(self):

        return len(self.events)