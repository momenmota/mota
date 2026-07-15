from pydantic import Field

from core.models.base import JusticeBaseModel
from core.models.entity import Entity


class EntityList(JusticeBaseModel):

    entities: list[Entity] = Field(default_factory=list)

    def add(self, entity: Entity):

        self.entities.append(entity)

    def __iter__(self):

        return iter(self.entities)

    def __len__(self):

        return len(self.entities)