from pydantic import Field

from core.models.base import JusticeBaseModel


class Token(JusticeBaseModel):
    text: str

    index: int

    start: int

    end: int

    lemma: str | None = None

    normalized: str | None = None

    metadata: dict = Field(default_factory=dict)