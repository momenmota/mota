from engines.knowledge.knowledge_loader import KnowledgeLoader


class KnowledgeCache:

    _cache = None

    @classmethod
    def load(cls):

        if cls._cache is None:

            cls._cache = KnowledgeLoader().load_all()

        return cls._cache

    @classmethod
    def get(cls):

        return cls.load()