from ai.providers.base_provider import BaseAIProvider


class OpenAIProvider(BaseAIProvider):

    def chat(self, prompt: str) -> str:

        return "stub"

    def extract_facts(self, text: str):

        return []

    def extract_entities(self, text: str):

        return []