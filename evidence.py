from typing import Optional
from pydantic import Field, model_validator

from core.base.base_model import JusticeBaseModel


class Evidence(JusticeBaseModel):

    title: str

    related_to: Optional[str] = None

    # الجديد
    evidence_type: str = "UNKNOWN"

    value: str = ""

    metadata: dict = Field(default_factory=dict)

    @model_validator(mode="after")
    def defaults(self):

        if not self.value:
            self.value = self.title

        return self