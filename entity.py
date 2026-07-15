from typing import Optional
from pydantic import Field, model_validator

from core.base.base_model import JusticeBaseModel


class Entity(JusticeBaseModel):

    # الجديد
    name: str = ""
    entity_type: str = ""

    # القديم
    text: str = ""
    label: str = ""

    start: int = 0
    end: int = 0

    confidence: float = 1.0

    metadata: dict = Field(default_factory=dict)

    @model_validator(mode="after")
    def sync_fields(self):

        if not self.name and self.text:
            self.name = self.text

        if not self.text and self.name:
            self.text = self.name

        if not self.entity_type and self.label:
            self.entity_type = self.label

        if not self.label and self.entity_type:
            self.label = self.entity_type

        return self