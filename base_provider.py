from abc import ABC, abstractmethod


class BaseAIProvider(ABC):

    @abstractmethod
    def chat(self, prompt: str) -> str:
        pass

    @abstractmethod
    def extract_facts(self, text: str):
        pass

    @abstractmethod
    def extract_entities(self, text: str):
        pass