from pydantic import Field

from core.models.base import JusticeBaseModel


class LegalEvent(JusticeBaseModel):

    verb: str = Field(default="")

    subject: str = Field(default="")

    object: str = Field(default="")

    location: str | None = None

    time: str | None = None

    sentence: str = ""

    confidence: float = 1.0