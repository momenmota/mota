from engines.knowledge.knowledge_cache import KnowledgeCache


class KnowledgeManager:

    def __init__(self):

        self.data = KnowledgeCache.get()

    def get(self, key: str):

        return self.data.get(key, {})

    def roles(self):

        return self.get("legal_roles/roles")

    def weapons(self):

        return self.get("entities/weapons")

    def vehicles(self):

        return self.get("entities/vehicles")

    def organizations(self):

        return self.get("entities/organizations")

    def locations(self):

        return self.get("entities/locations")

    def crimes(self):

        return self.get("criminal_code/crimes")

    def evidence(self):

        return self.get("evidence/evidence_types")

    def ontology(self):

        return self.get("ontology/entity_types")