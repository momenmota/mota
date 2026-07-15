from pydantic import Field

from core.models.base import JusticeBaseModel


class Fact(JusticeBaseModel):

    subject: str = ""

    predicate: str = ""

    object: str = ""

    time: str | None = None

    location: str | None = None

    confidence: float = 1.0

    source_text: str = ""

    metadata: dict = Field(default_factory=dict)