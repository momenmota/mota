from ai.providers.base_provider import BaseAIProvider


class AIManager:

    def __init__(self, provider: BaseAIProvider):

        self.provider = provider

    def chat(self, prompt: str):

        return self.provider.chat(prompt)

    def extract_facts(self, text: str):

        return self.provider.extract_facts(text)

    def extract_entities(self, text: str):

        return self.provider.extract_entities(text)