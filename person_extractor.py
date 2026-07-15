import re

from core.models.entity import Entity
from core.models.entity_list import EntityList
from core.models.token_list import TokenList
from engines.knowledge.knowledge_manager import KnowledgeManager


class PersonExtractor:

    NAME_PATTERN = re.compile(
        r"[اأإآء-ي]{2,}(?:\s+[اأإآء-ي]{2,}){1,3}"
    )

    def __init__(self):

        self.knowledge = KnowledgeManager()

        self.roles = self.knowledge.roles()

    def extract(self, tokens: TokenList):

        text = " ".join(token.text for token in tokens)

        entities = EntityList()

        # استخراج أسماء الأشخاص
        for match in self.NAME_PATTERN.finditer(text):

            entities.add(

                Entity(

                    text=match.group(),

                    label="PERSON",

                    start=match.start(),

                    end=match.end(),

                    confidence=0.75,

                    metadata={}
                )

            )

        # استخراج الأدوار القانونية
        for role_name, aliases in self.roles.items():

            for alias in aliases:

                start = text.find(alias)

                if start != -1:

                    entities.add(

                        Entity(

                            text=alias,

                            label="LEGAL_ROLE",

                            start=start,

                            end=start + len(alias),

                            confidence=1.0,

                            metadata={

                                "role": role_name

                            }

                        )

                    )

        return entities