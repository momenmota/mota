from engines.knowledge.knowledge_loader import KnowledgeLoader


def test_loader():

    loader = KnowledgeLoader()

    roles = loader.load("legal_roles/roles.json")

    assert "suspect" in roles

    assert "المتهم" in roles["suspect"]