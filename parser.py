from engines.parser.normalizer import ArabicNormalizer
from engines.parser.sentence_splitter import SentenceSplitter
from engines.parser.tokenizer import Tokenizer


class Parser:

    def __init__(self):

        self.normalizer = ArabicNormalizer()
        self.splitter = SentenceSplitter()
        self.tokenizer = Tokenizer()

    def parse(self, text: str):

        normalized = self.normalizer.normalize(text)

        sentences = self.splitter.split(normalized)

        return [
            self.tokenizer.tokenize(sentence)
            for sentence in sentences
        ]