from engines.knowledge.knowledge_manager import KnowledgeManager


def test_manager():

    manager = KnowledgeManager()

    roles = manager.roles()

    assert "suspect" in roles

    assert "المتهم" in roles["suspect"]