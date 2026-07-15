from engines.parser.parser import Parser
from engines.entity.entity_extractor import EntityExtractor
from engines.events.event_extractor import EventExtractor
from engines.reasoning.fact_graph_builder import FactGraphBuilder
from engines.reasoning.contradiction_engine import ContradictionEngine


class CaseAnalyzer:

    def __init__(self):

        self.parser = Parser()

        self.entity_extractor = EntityExtractor()

        self.event_extractor = EventExtractor()

        self.graph_builder = FactGraphBuilder()

        self.contradiction_engine = ContradictionEngine()

    def analyze(self, text: str):

        token_lists = self.parser.parse(text)

        entities = []

        events = []

        for tokens in token_lists:

            entities.extend(

                self.entity_extractor.extract(tokens)

            )

            sentence = " ".join(

                token.text

                for token in tokens

            )

            extracted = self.event_extractor.extract(

                sentence

            )

            for event in extracted:

                events.append(event)

        graph = self.graph_builder.build(events)

        contradictions = self.contradiction_engine.detect([])

        return {

            "entities": entities,

            "events": events,

            "graph": graph,

            "contradictions": contradictions

        }