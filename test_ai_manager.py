from ai.orchestrator.ai_manager import AIManager
from ai.providers.openai_provider import OpenAIProvider


def test_ai_manager():

    provider = OpenAIProvider()

    manager = AIManager(provider)

    assert manager.chat("Hello") == "stub"

    assert manager.extract_facts("test") == []

    assert manager.extract_entities("test") == []