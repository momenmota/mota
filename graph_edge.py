from pydantic import Field
from core.models.base import JusticeBaseModel


class GraphEdge(JusticeBaseModel):

    source: str

    target: str

    relation: str

    weight: float = 1.0

    metadata: dict = Field(default_factory=dict)