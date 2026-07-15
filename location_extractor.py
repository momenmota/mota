from core.models.entity import Entity
from core.models.entity_list import EntityList
from core.models.token_list import TokenList
from engines.knowledge.knowledge_manager import KnowledgeManager


class LocationExtractor:

    def __init__(self):

        self.locations = KnowledgeManager().locations()

    def extract(self, tokens: TokenList):

        entities = EntityList()

        text = " ".join(token.text for token in tokens)

        for location in self.locations:

            start = text.find(location)

            if start == -1:
                continue

            entities.add(

                Entity(

                    text=location,

                    label="LOCATION",

                    start=start,

                    end=start + len(location),

                    confidence=1.0

                )

            )

        return entities