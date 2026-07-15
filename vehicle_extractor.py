from core.models.entity import Entity
from core.models.entity_list import EntityList
from core.models.token_list import TokenList
from engines.knowledge.knowledge_manager import KnowledgeManager


class VehicleExtractor:

    def __init__(self):

        self.vehicles = KnowledgeManager().vehicles()

    def extract(self, tokens: TokenList):

        entities = EntityList()

        text = " ".join(token.text for token in tokens)

        for vehicle in self.vehicles:

            start = text.find(vehicle)

            if start == -1:
                continue

            entities.add(

                Entity(

                    text=vehicle,

                    label="VEHICLE",

                    start=start,

                    end=start + len(vehicle),

                    confidence=1.0

                )

            )

        return entities