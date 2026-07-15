from pydantic import Field
from core.models.base import JusticeBaseModel


class GraphNode(JusticeBaseModel):

    id: str

    label: str

    type: str

    metadata: dict = Field(default_factory=dict)