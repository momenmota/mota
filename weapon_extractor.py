from core.models.entity import Entity
from core.models.entity_list import EntityList
from core.models.token_list import TokenList
from engines.knowledge.knowledge_manager import KnowledgeManager


class WeaponExtractor:

    def __init__(self):

        self.weapons = KnowledgeManager().weapons()

    def extract(self, tokens: TokenList):

        entities = EntityList()

        text = " ".join(token.text for token in tokens)

        for weapon in self.weapons:

            start = text.find(weapon)

            if start == -1:
                continue

            entities.add(

                Entity(

                    text=weapon,

                    label="WEAPON",

                    start=start,

                    end=start + len(weapon),

                    confidence=1.0

                )

            )

        return entities