from __future__ import annotations

from pydantic import Field

from core.models.base import JusticeBaseModel
from core.models.event import Event
from core.models.entity import Entity
from core.models.fact import Fact
from core.models.evidence import Evidence
from core.models.timeline import Timeline


class Case(JusticeBaseModel):
    # معلومات القضية
    case_number: str = ""
    title: str = ""
    description: str = ""
    status: str = "NEW"

    # المحتويات
    entities: list[Entity] = Field(default_factory=list)
    events: list[Event] = Field(default_factory=list)
    facts: list[Fact] = Field(default_factory=list)
    evidences: list[Evidence] = Field(default_factory=list)

    # الخط الزمني
    timeline: Timeline | None = None

    # بيانات إضافية
    metadata: dict = Field(default_factory=dict)

    @property
    def entity_count(self) -> int:
        return len(self.entities)

    @property
    def event_count(self) -> int:
        return len(self.events)

    @property
    def fact_count(self) -> int:
        return len(self.facts)

    @property
    def evidence_count(self) -> int:
        return len(self.evidences)