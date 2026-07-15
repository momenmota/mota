from engines.parser.parser import Parser

from engines.entity.entity_extractor import EntityExtractor

from engines.events.event_extractor import EventExtractor

from engines.timeline.timeline_engine import TimelineEngine

from engines.reasoning.fact_graph_builder import FactGraphBuilder

from engines.reasoning.contradiction_engine import ContradictionEngine

from engines.evidence.evidence_linker import EvidenceLinker


class JusticePipeline:

    def __init__(self):

        self.parser = Parser()

        self.entities = EntityExtractor()

        self.events = EventExtractor()

        self.timeline = TimelineEngine()

        self.graph = FactGraphBuilder()

        self.contradictions = ContradictionEngine()

        self.evidence = EvidenceLinker()

    def run(self, text: str):

        sentences = self.parser.parse(text)

        all_entities = []

        all_events = []

        for tokens in sentences:

            all_entities.extend(

                self.entities.extract(tokens)

            )

            sentence = " ".join(

                token.text

                for token in tokens

            )

            all_events.extend(

                self.events.extract(sentence)

            )

        timeline = self.timeline.build(all_events)

        graph = self.graph.build(all_events)

        contradictions = self.contradictions.detect(graph)

        evidence = self.evidence.link(

            all_entities,

            []

        )

        return {

            "entities": all_entities,

            "events": all_events,

            "timeline": timeline,

            "graph": graph,

            "contradictions": contradictions,

            "evidence": evidence,

        }